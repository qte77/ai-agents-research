"""Pure logic for the weekly GitHub trending monitor (plan 0023 row N186).

GitHub's Trending page has no API, so the monitor approximates it with the
repository search API, one source at a time. A source is a topic
(``topic:llm``) or a keyword matched in the repo name or description
(``agent in:name,description``), which catches repos that set no topics:

- **new**: repos created in the last 7 days, most-starred first;
- **rising**: repos created in the last 180 days and pushed in the last 30,
  ranked by stars gained since the previous run. Star counts are kept as a
  JSON state block inside the monitor's own issue body, so no bot commit is
  needed between runs.

Repo names and descriptions come from third parties and end up in an issue
body, so every name is validated and every description is neutralised.
"""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from datetime import date, timedelta

from lib.monitor_utils import neutralise_cell

TOPICS = ["ai-agents", "agentic-ai", "llm", "mcp-server", "claude-code"]
# Reason: two queries per source; 9 sources = 18 searches, inside the authenticated
# search limit of 30 a minute (the monitor does not retry; a 403/429 fails the run).
KEYWORDS = ["agent", "llm", "mcp", "claude"]
NEW_DAYS = 7
RISING_CREATED_DAYS = 180
RISING_PUSHED_DAYS = 30
# Reason: a manual re-run within the week must not reset the baseline, or the
# next scheduled run would measure gains over a few days instead of a week.
MIN_REBASE_DAYS = 6
# Reason: GitHub rejects issue bodies over 65,536 characters; the state block shares
# the body with the report, so the caller passes whatever the report leaves free.
ISSUE_BODY_LIMIT = 65536
STATE_MAX_CHARS = 45000
TOP_N = 25

_FULL_NAME = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
_STATE_RE = re.compile(r"<!-- gh-trending-state: (\{.*?\}) -->", re.DOTALL)


def source_labels(topics: Sequence[str], keywords: Sequence[str]) -> list[str]:
    """Search qualifier per source: ``topic:<t>`` or ``<kw> in:name,description``."""
    return [f"topic:{t}" for t in topics] + [f"{kw} in:name,description" for kw in keywords]


def build_queries(today: date, topics: Sequence[str], keywords: Sequence[str] = ()) -> list[tuple[str, str, str]]:
    """Return ``(kind, source, query)`` tuples for the new and rising searches."""
    new_since = (today - timedelta(days=NEW_DAYS)).isoformat()
    created_since = (today - timedelta(days=RISING_CREATED_DAYS)).isoformat()
    pushed_since = (today - timedelta(days=RISING_PUSHED_DAYS)).isoformat()
    queries = []
    for source in source_labels(topics, keywords):
        queries.append(("new", source, f"{source} created:>={new_since}"))
        queries.append(("rising", source, f"{source} created:>={created_since} pushed:>={pushed_since}"))
    return queries


def is_safe_full_name(name: str) -> bool:
    """True for a plain ``owner/repo`` name (no markup, spaces or extra slashes)."""
    # Reason: names are interpolated into markdown links and URLs in the issue body.
    if not isinstance(name, str) or not _FULL_NAME.fullmatch(name):
        return False
    return not any(part in (".", "..") for part in name.split("/")) and ".." not in name


def clean_description(text: str | None, max_len: int = 100) -> str:
    """Neutralise a third-party description; see :func:`lib.monitor_utils.neutralise_cell`."""
    return neutralise_cell(text, max_len)


def merge_items(result_lists: list[list[dict]]) -> dict[str, dict]:
    """Merge search result pages by ``full_name``; later lists win.

    Forks, archived repos and names that fail :func:`is_safe_full_name` are dropped.
    """
    merged: dict[str, dict] = {}
    for items in result_lists:
        for it in items:
            name = it.get("full_name", "")
            count = it.get("stargazers_count")
            if not isinstance(count, int) or isinstance(count, bool):
                continue
            if it.get("fork") or it.get("archived") or not is_safe_full_name(name):
                continue
            merged[name] = it
    return merged


def encode_state(today: date, stars: dict[str, int], max_chars: int = STATE_MAX_CHARS) -> str:
    """Encode star counts as a hidden HTML comment of at most ``max_chars``.

    Every repo fetched is kept while it fits (at most 1,800 per run, fewer after
    overlap between sources); when they do not fit, the least-starred are dropped.
    """
    top, size = [], 80
    for name, count in sorted(stars.items(), key=lambda kv: (-kv[1], kv[0])):
        size += len(json.dumps(name)) + len(str(count)) + 2
        if size > max_chars:
            break
        top.append((name, count))
    payload = json.dumps({"date": today.isoformat(), "stars": dict(top)}, separators=(",", ":"), sort_keys=True)
    return f"<!-- gh-trending-state: {payload} -->"


def decode_state(body: str) -> dict | None:
    """Read the state block from an issue body; ``None`` if absent or invalid."""
    match = _STATE_RE.search(body or "")
    if not match:
        return None
    try:
        data = json.loads(match.group(1))
        when = date.fromisoformat(data["date"]).isoformat()
        raw = data["stars"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return None
    if not isinstance(raw, dict):
        return None
    stars = {
        k: v for k, v in raw.items()
        if is_safe_full_name(k) and isinstance(v, int) and not isinstance(v, bool) and v >= 0
    }
    return {"date": when, "stars": stars}


def next_baseline(today: date, state: dict | None, stars: dict[str, int]) -> tuple[date, dict[str, int]]:
    """Return the ``(date, stars)`` to store: today's counts, unless the stored
    baseline is younger than ``MIN_REBASE_DAYS``, in which case it is kept."""
    if state is not None:
        when = date.fromisoformat(state["date"])
        if (today - when).days < MIN_REBASE_DAYS:
            return when, state["stars"]
    return today, stars


def compute_gains(current: dict[str, int], previous: dict[str, int]) -> list[tuple[str, int]]:
    """Stars gained per repo present in both runs, positive gains only, largest first."""
    gains = [(name, now - previous[name]) for name, now in current.items() if name in previous]
    return sorted([g for g in gains if g[1] > 0], key=lambda g: (-g[1], g[0]))


COVERED_MARK = "(in docs)"


def _link(name: str, covered: set[str] | frozenset[str] = frozenset()) -> str:
    link = f"[{name}](https://github.com/{name})"
    return f"{link} {COVERED_MARK}" if name.lower() in covered else link


def _cap_note(top_n: int, total: int) -> list[str]:
    """Say how many rows a capped table leaves out, so a cut never reads as complete."""
    if total <= top_n:
        return []
    return ["", f"Showing {top_n} of {total}; the other {total - top_n} are left out."]


def render_report(
    today: date,
    new_items: list[dict],
    gains: list[tuple[str, int]],
    current: dict[str, dict],
    baseline_date: str | None,
    warnings: list[str],
    top_n: int = TOP_N,
    entry_bars: dict[str, int] | None = None,
    covered: set[str] | None = None,
) -> str:
    """Render the weekly markdown report (without the state block).

    ``covered`` holds lowercase ``owner/repo`` slugs already cited in docs/; their
    rows get :data:`COVERED_MARK`. Marking only: nothing is dropped.
    """
    covered = covered or set()
    lines = [
        (
            f"Weekly scan of GitHub repository search, run {today.isoformat()}. "
            f"Sources: {', '.join(f'`{s}`' for s in source_labels(TOPICS, KEYWORDS))}. "
            "Forks and archived repos are left out. These are leads to triage, not findings."
        ),
        "",
        f"## New this week (created in the last {NEW_DAYS} days, most stars first)",
        "",
        "| Repo | Stars | Language | Description |",
        "|---|---|---|---|",
    ]
    ranked = sorted(new_items, key=lambda it: (-it["stargazers_count"], it["full_name"]))[:top_n]
    for it in ranked:
        lines.append(
            f"| {_link(it['full_name'], covered)} | {it['stargazers_count']} | "
            f"{clean_description(it.get('language'), 20)} | {clean_description(it.get('description'))} |"
        )
    if not ranked:
        lines.append("| none | | | |")
    lines += _cap_note(top_n, len(new_items))
    lines += ["", f"## Rising (created in the last {RISING_CREATED_DAYS} days, pushed in the last {RISING_PUSHED_DAYS})", ""]
    if baseline_date is None:
        lines.append("No baseline yet: this run stores star counts, and the next run reports gains against them.")
    else:
        lines += [
            (
                f"Stars gained since {baseline_date} (the previous stored run). Only the 100 "
                "most-starred repos per source are tracked, so only repos tracked in both runs are compared."
            ),
            "",
            "| Repo | Gained | Stars | Created | Description |",
            "|---|---|---|---|---|",
        ]
        for name, gain in gains[:top_n]:
            it = current.get(name, {})
            lines.append(
                f"| {_link(name, covered)} | +{gain} | {it.get('stargazers_count', '')} | "
                f"{str(it.get('created_at', ''))[:10]} | {clean_description(it.get('description'))} |"
            )
        if not gains:
            lines.append("| none | | | | |")
        lines += _cap_note(top_n, len(gains))
    if entry_bars:
        bars = ", ".join(f"`{t}` {n}" for t, n in sorted(entry_bars.items()))
        lines += ["", f"Entry bar this run (fewest stars among a source's tracked repos): {bars}."]
    # Reason: decide from the names marked, not the text: a description may contain the mark.
    marked = any(it["full_name"].lower() in covered for it in ranked) or (
        baseline_date is not None and any(name.lower() in covered for name, _ in gains[:top_n])
    )
    if marked:
        lines += ["", f"{COVERED_MARK} marks a repo already cited in docs/ (plans left out)."]
    if warnings:
        lines += ["", "## Warnings", ""] + [f"- {w}" for w in warnings]
    return "\n".join(lines) + "\n"
