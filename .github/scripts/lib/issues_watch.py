"""Pure logic for the weekly upstream issues report (plan 0024 N525).

Ranks issues opened in the last few days in the Claude Code and Agent SDK repositories
by reactions. Ranking by recent updates instead only repeats long-standing issues.
The report goes into a public issue, so every upstream title and reference is written
as code-span text: GitHub renders no link, @-mention, #-reference or HTML there, and a
plain-text reference leaves no cross-reference entry on the upstream issue.
"""
import http.client
import re
import unicodedata
import urllib.error
from collections.abc import Callable
from datetime import date, timedelta

from lib.gh_trending import clean_description, is_safe_full_name

REPOS = (
    "anthropics/claude-code",
    "anthropics/claude-agent-sdk-python",
    "anthropics/claude-agent-sdk-typescript",
)
WINDOW_DAYS = 8
TOP_N = 10

# Reason: owner rule, no mail addresses in published text; titles are third-party input.
# Reason: default-ignorable code points outside Cf render as nothing, so one placed
# inside an address would split it for the regex while the reader still sees it whole.
_IGNORABLE = re.compile(
    "[\u034f\u115f\u1160\u17b4\u17b5\u180b-\u180f\u3164\ufe00-\ufe0f\uffa0"
    "\U000e0100-\U000e01ef]"
)
_ADDRESS = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def build_query(repo: str, today: date, window_days: int = WINDOW_DAYS) -> str:
    """Search query for issues opened in ``repo`` within the window."""
    if not is_safe_full_name(repo):
        raise ValueError(f"unsafe repository name: {repo!r}")
    since = (today - timedelta(days=window_days)).isoformat()
    return f"repo:{repo} is:issue created:>={since}"


def clean_title(text: str | None, max_len: int = 100) -> str:
    """Neutralise an upstream title: redact addresses, then wrap it in a code span."""
    if isinstance(text, str):
        # Reason: fold lookalikes (fullwidth or small @) into ASCII, then drop what
        # clean_description drops, so nothing placed inside an address hides it from
        # the regex and then vanishes; surrogates would also break the UTF-8 write.
        text = re.sub(r"\s+", " ", unicodedata.normalize("NFKC", text))
        text = _IGNORABLE.sub("", text)
        text = "".join(
            ch for ch in text
            if ch not in "`<>" and unicodedata.category(ch) not in ("Cc", "Cf", "Cs")
        )
        text = _ADDRESS.sub("[address removed]", text)
    return clean_description(text, max_len=max_len) or "`(no title)`"


def issue_ref(repo: str, number: object) -> str | None:
    """``owner/repo#N`` as a code span, or None for anything not plainly safe."""
    if not is_safe_full_name(repo):
        return None
    # Reason: bool is an int subclass; a number must be a real positive int.
    if not isinstance(number, int) or isinstance(number, bool) or number < 1:
        return None
    return f"`{repo}#{number}`"


def pick_rows(items: list, top_n: int = TOP_N) -> list[dict]:
    """Keep well-formed issues (no pull requests), most reactions first, capped."""
    rows = []
    for item in items:
        if not isinstance(item, dict) or "pull_request" in item:
            continue
        number = item.get("number")
        if not isinstance(number, int) or isinstance(number, bool) or number < 1:
            continue
        reactions = item.get("reactions")
        count = reactions.get("total_count") if isinstance(reactions, dict) else 0
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            count = 0
        rows.append({"number": number, "reactions": count, "title": item.get("title")})
    rows.sort(key=lambda r: (r["reactions"], r["number"]), reverse=True)
    return rows[:top_n]


def collect_results(
    repos: tuple[str, ...], today: date, token: str, search: Callable[[str, str], object]
) -> dict[str, dict]:
    """Run one search per repo; a failed or malformed answer skips only that repo."""
    results: dict[str, dict] = {}
    for repo in repos:
        try:
            data = search(build_query(repo, today), token)
            if not isinstance(data, dict):
                raise ValueError("response is not an object")
            items, total = data.get("items"), data.get("total_count")
            if not isinstance(items, list) or not isinstance(total, int) or isinstance(total, bool):
                raise ValueError("unexpected response shape")
            results[repo] = {"total": total, "rows": pick_rows(items)}
        except urllib.error.HTTPError as exc:
            results[repo] = {"error": f"search failed ({exc.code})"}
        except (OSError, http.client.HTTPException, ValueError) as exc:
            # Reason: URLError and timeouts are OSError; bad JSON or shape is ValueError.
            results[repo] = {"error": f"search failed ({type(exc).__name__})"}
    return results


def run_verdict(results: dict) -> str | None:
    """None when the report is worth publishing, else the reason the run fails."""
    skipped = skipped_repos(results)
    if len(skipped) == len(results):
        return "every issue search failed"
    if any(r.get("rows") for r in results.values() if "error" not in r):
        return None
    if skipped:
        return f"no issues listed and search failed for {', '.join(skipped)}"
    # Reason: the Claude Code repo alone gets hundreds of issues a week, so no rows
    # at all means a broken query or response, not a quiet week.
    return "no issues listed in any repository; check the query"


def count_issues(results: dict) -> int:
    """Issues opened in the window across all repos that answered."""
    return sum(r.get("total", 0) for r in results.values() if "error" not in r)


def skipped_repos(results: dict) -> list[str]:
    """Repos whose search failed."""
    return [repo for repo, r in results.items() if "error" in r]


def render_report(today: date, results: dict, window_days: int = WINDOW_DAYS) -> str:
    """Markdown body for the report issue."""
    since = (today - timedelta(days=window_days)).isoformat()
    lines = [
        f"## Upstream issues watch, {today.isoformat()}",
        "",
        f"Issues opened since {since} in each repository, most reactions first.",
        "These are unverified leads: titles are upstream text, shown as code and not "
        "checked against first-party docs. References are plain text, not links.",
    ]
    for repo, result in results.items():
        lines += ["", f"### {repo}", ""]
        if "error" in result:
            lines.append(f"Skipped: {result['error']}")
            continue
        rows, total = result.get("rows", []), result.get("total", 0)
        if not rows:
            if total:
                lines.append(f"Search reported {total} issues but returned none.")
            else:
                lines.append("No issues opened in the window.")
            continue
        for row in rows:
            ref = issue_ref(repo, row["number"])
            if ref is None:
                continue
            lines.append(f"- {ref} · {row['reactions']} reactions · {clean_title(row['title'])}")
        if total > len(rows):
            lines += ["", f"Showing {len(rows)} of {total}; the other {total - len(rows)} are left out."]
    return "\n".join(lines) + "\n"
