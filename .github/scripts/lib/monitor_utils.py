"""Shared utilities for CC monitor scripts.

Provides keyword extraction, doc scanning, coverage checking,
state management, and HTTP fetching used by changelog-compare,
community-monitor, and native-sources-monitor.
"""

import hashlib
import json
import re
import sys
import traceback
import unicodedata
import urllib.request
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import NoReturn
from urllib.parse import urlparse

# Noise words that match too broadly across docs.
# Changelog verbs (added, fixed, improved, removed, renamed) are included so
# "Bug fixes and reliability improvements" lines don't generate spurious matches.
DEFAULT_NOISE: set[str] = {
    "claude", "code", "with", "that", "this", "from", "have",
    "been", "will", "your", "more", "tool", "tools", "https",
    "github", "added", "fixed", "improved", "removed", "renamed",
    "support", "feature",
}


class SourceSkipped(Exception):
    """Raised by a ``fetch_fn`` when a source can't run (e.g. its credentials are unset).

    ``run_monitor`` names the source and the reason in the report instead of
    counting it as a source that returned nothing.
    """


def fatal(message: str, code: int = 2) -> NoReturn:
    """Print an error to stderr and exit with ``code`` (default 2)."""
    print(message, file=sys.stderr)
    sys.exit(code)


def run_main(main: Callable[[], int | bool | None], name: str) -> int:
    """Run a monitor's ``main`` under the exit-code contract: 0 nothing new, 1 new items, 2 error.

    Workflows read 1 as "new content", so an error must never exit 1.
    ``None`` maps to 0 and a bool to 0 or 1; an int passes through.
    """
    try:
        result = main()
        return 0 if result is None else int(result)
    except SystemExit as exc:
        if exc.code is None or isinstance(exc.code, int):
            raise
        # Reason: sys.exit("message") exits 1, which would read as "new items".
        fatal(f"::error::{name}: {exc.code}")
    except Exception as exc:  # noqa: BLE001
        traceback.print_exc()
        fatal(f"::error::{name} crashed: {type(exc).__name__}: {exc}")


def strip_html_noise(html: str) -> str:
    """Remove <script>/<style> blocks from HTML.

    Tolerant of case and whitespace/junk in tags (e.g. ``</script >``) so the
    regex can't be trivially defeated (CodeQL py/bad-tag-filter).
    """
    clean = re.sub(r"<script[^>]*>.*?</script[^>]*>", "", html, flags=re.DOTALL | re.IGNORECASE)
    clean = re.sub(r"<style[^>]*>.*?</style[^>]*>", "", clean, flags=re.DOTALL | re.IGNORECASE)
    return clean


def parse_iso(s: str) -> datetime | None:
    """Parse an ISO-8601 timestamp (tolerating a trailing ``Z``); None on failure."""
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def load_jsonl(path: Path) -> list[dict]:
    """Load a JSONL file into a list of dicts, skipping blank lines.

    Returns ``[]`` when the file does not exist.
    """
    if not path.exists():
        return []
    records: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            records.append(json.loads(line))
    return records


def extract_keywords(text: str, min_len: int = 4) -> set[str]:
    """Extract lowercase alphanumeric tokens of at least ``min_len`` chars."""
    return {w.lower() for w in re.findall(r"[A-Za-z0-9_/-]{%d,}" % min_len, text)}


def build_doc_keywords(docs_dir: Path) -> set[str]:
    """Build a keyword set from all markdown files under ``docs_dir``."""
    keywords: set[str] = set()
    for md_file in sorted(docs_dir.rglob("*.md")):
        text = md_file.read_text(encoding="utf-8", errors="replace")
        keywords.update(extract_keywords(text))
    return keywords


# Reason: first path segments of github.com that are site sections, not repo owners.
_GITHUB_NON_OWNERS = frozenset({
    "about", "account", "apps", "codespaces", "collections", "contact", "copilot", "customer-stories",
    "dashboard", "enterprise", "events", "explore", "features", "issues", "login", "marketplace", "new",
    "notifications", "orgs", "pricing", "pulls", "readme", "resources", "search", "security", "settings",
    "site", "solutions", "sponsors", "topics", "trending", "users",
})
# Reason: anchored on the host, so docs.github.com, raw.githubusercontent.com and bare
# "a/b" doc paths never count; the repo segment stops at the first character a repo
# name can't hold, and trailing dots and ".git" are stripped after the match. The
# optional third group is the next path segment (tree, blob, issues, ...).
_GITHUB_REPO_RE = re.compile(
    r"(?<![\w.-])(?:www\.)?github\.com/([A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)/([A-Za-z0-9_.-]+)"
    r"(?:/([A-Za-z0-9_.-]+))?",
    re.IGNORECASE,
)
_REPO_VIEWS = ("tree", "blob", "releases", "wiki")


def extract_repo_slugs(text: str, repo_pages_only: bool = False) -> set[str]:
    """Lowercase ``owner/repo`` slugs of every github.com repository URL in ``text``.

    With ``repo_pages_only``, a link counts only when it is the repository root or
    one of its ``_REPO_VIEWS`` pages (tree, blob, releases, wiki): citing one issue
    does not cover the repository.
    """
    slugs: set[str] = set()
    for owner, repo, view in _GITHUB_REPO_RE.findall(text or ""):
        # Reason: a sentence-final dot after a trailing slash is punctuation, not a path.
        view = view.rstrip(".")
        if repo_pages_only and view and view.lower() not in _REPO_VIEWS:
            continue
        repo = repo.rstrip(".")
        if repo.lower().endswith(".git"):
            repo = repo[:-4]
        if repo and owner.lower() not in _GITHUB_NON_OWNERS:
            slugs.add(f"{owner}/{repo}".lower())
    return slugs


def repo_slug(url: object) -> str:
    """The ``owner/repo`` slug when ``url`` is a repository root URL, else "".

    Only the root counts. Issue, pull request and discussion pages, and paths
    into a repository (a new plugin folder inside a cited monorepo), give "":
    they are leads of their own. Malformed or non-string input gives "".
    """
    if not isinstance(url, str):
        return ""
    try:
        parsed = urlparse(url)
    except ValueError:
        return ""
    if parsed.netloc.lower() not in ("github.com", "www.github.com"):
        return ""
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) != 2:
        return ""
    slugs = extract_repo_slugs(f"github.com/{parts[0]}/{parts[1]}")
    return next(iter(slugs)) if slugs else ""


def build_doc_slugs(docs_dir: Path, exclude: tuple[str, ...] = ("plans",)) -> set[str]:
    """Repository slugs cited in the markdown under ``docs_dir``.

    Only repository pages count (root and ``_REPO_VIEWS``). Top-level folders in
    ``exclude`` are skipped: plan rows name open leads, which are not covered yet.
    """
    slugs: set[str] = set()
    for md_file in sorted(docs_dir.rglob("*.md")):
        rel = md_file.relative_to(docs_dir).parts
        if rel and rel[0] in exclude:
            continue
        text = md_file.read_text(encoding="utf-8", errors="replace")
        slugs.update(extract_repo_slugs(text, repo_pages_only=True))
    return slugs


def _entry_words(entry: dict[str, str], noise: set[str] | None = None) -> set[str]:
    """Keywords of an entry's name and description, minus noise words."""
    entry_text = f"{entry.get('name', '')} {entry.get('description', '')}"
    return extract_keywords(entry_text) - (DEFAULT_NOISE if noise is None else noise)


def is_covered(
    entry: dict[str, str],
    doc_keywords: set[str],
    threshold: float = 0.4,
    noise: set[str] | None = None,
) -> bool:
    """Check if an entry's key terms appear in existing docs.

    Returns True when overlap exceeds ``threshold`` fraction of entry keywords
    (after removing noise words).
    """
    entry_words = _entry_words(entry, noise)

    if not entry_words:
        return True  # No meaningful keywords to match

    overlap = entry_words & doc_keywords
    return len(overlap) / len(entry_words) > threshold


def entry_fingerprint(entry: dict[str, str]) -> str:
    """Generate a stable 16-char hex fingerprint for an entry."""
    key = f"{entry.get('name', '')}|{entry.get('url', '')}".lower()
    return hashlib.sha256(key.encode()).hexdigest()[:16]


def load_state(state_file: Path) -> dict[str, list[str]]:
    """Load previously seen entry fingerprints per source."""
    if state_file.exists():
        text = state_file.read_text(encoding="utf-8")
        if text.strip():
            return json.loads(text)
    return {}


def save_state(state_file: Path, state: dict[str, list[str]]) -> None:
    """Save seen entry fingerprints."""
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state_file.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def build_report(
    source_results: list[dict],
    report_title: str,
    script_name: str,
    warnings: list[str] | None = None,
) -> tuple[str, bool]:
    """Build a markdown report of uncovered content.

    Args:
        source_results: List of per-source result dicts.
        report_title: H2 heading for the report.
        script_name: Script filename shown in the footer.
        warnings: Run-level warnings, listed under the source count.

    Returns:
        (report_text, has_new_content).
    """
    lines: list[str] = [
        f"## {report_title}",
        "",
        f"Sources checked: **{len(source_results)}**",
        "",
    ]

    if warnings:
        lines += [f"- Warning: {w}" for w in warnings] + [""]

    skipped = [r["name"] for r in source_results if r.get("skipped")]
    if skipped:
        lines += [f"Sources skipped: **{len(skipped)}** ({', '.join(skipped)})", ""]

    total_new = 0
    for result in source_results:
        total_new += len(result["new_entries"])
        lines += _render_source_section(result)

    lines += [
        "---",
        f"Total new uncovered entries: **{total_new}**",
        "",
        f"_Generated by `.github/scripts/{script_name}`_",
    ]

    gap = any(r.get("gap") for r in source_results)
    return "\n".join(lines).rstrip("\n"), total_new > 0 or gap


def _render_source_section(result: dict) -> list[str]:
    """Render one source's markdown section (header, counts, optional table)."""
    new_entries = result["new_entries"]
    if result.get("skipped"):
        return [
            f"### {result['name']}",
            "",
            f"- Source: {result['description']}",
            f"- Skipped: {result['skipped']}",
            "",
        ]
    lines = [
        f"### {result['name']}",
        "",
        f"- Source: {result['description']}",
        f"- Entries fetched: {result['total']}",
        f"- New uncovered: {len(new_entries)}",
        "",
    ]
    if result.get("gap"):
        lines[-1:-1] = [
            "- Warning: no previously seen entry is still listed; "
            "entries may have been missed since the last run",
        ]
    if new_entries:
        lines.append("| Entry | Section | Description |")
        lines.append("|-------|---------|-------------|")
        for entry in new_entries[:30]:
            name_col = _clean_table_cell(entry.get("name", ""), 60)
            heading = _clean_table_cell(entry.get("heading", ""), 40)
            desc = _clean_table_cell(entry.get("description", ""), 80)
            lines.append(f"| {name_col} | {heading} | {desc} |")
        lines.append("")
        if len(new_entries) > 30:
            lines.append(f"_... and {len(new_entries) - 30} more entries._")
            lines.append("")
    lines += _render_likely_covered(result.get("likely_covered", []))
    return lines


def _render_likely_covered(likely: list[dict]) -> list[str]:
    """Render the entries the word test hid as a collapsed table, capped at 30 rows."""
    if not likely:
        return []
    lines = [
        "<details>",
        f"<summary>Likely covered (hidden by the word test): {len(likely)}</summary>",
        "",
        "| Entry | Reason |",
        "|-------|--------|",
    ]
    for entry in likely[:30]:
        name = _clean_table_cell(entry.get("name", ""), 60) or "(no name)"
        lines.append(f"| {name} | {entry.get('reason', '')} |")
    lines.append("")
    if len(likely) > 30:
        lines += [f"_... and {len(likely) - 30} more._", ""]
    lines += ["</details>", ""]
    return lines


def neutralise_cell(text: object, max_len: int) -> str:
    """Neutralise third-party text for a markdown table cell.

    The result is wrapped in a code span, so GitHub renders no @-mentions,
    #-references, closing keywords, links or HTML inside it. Backticks are
    removed so the span cannot be closed early. Empty or non-text input gives "".
    """
    if not text or not isinstance(text, str):
        return ""
    text = text.replace("`", "").replace("|", "/").replace("<", "").replace(">", "")
    text = re.sub(r"\s+", " ", text)
    # Reason: control and format characters (e.g. U+202E) can reorder or hide text.
    text = "".join(ch for ch in text if unicodedata.category(ch) not in ("Cc", "Cf")).strip()
    if not text:
        return ""
    if len(text) > max_len:
        text = text[: max_len - 1] + "…"
    return f"`{text}`"


# Backticks, HTML tags, @-mentions and #-references (not "Pass@1" or "C#1": GitHub needs a
# non-word character before them; any non-ASCII one counts, to be safe), owner/repo#N and
# GH-N references, Markdown links, URLs, www. and e-mail autolinks.
_MARKUP_RE = re.compile(
    r"`|<[A-Za-z/!?]|(?<![A-Za-z0-9_])[@#]\w|[\w.-]/[\w.-]+#\d|\bGH-\d|\]\(|\]\[|https?://|//"
    r"|(?<![\w.])www\.|[\w.+-]@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"
)
# An arXiv id such as 2601.00001 or 2601.00001v2; anything else is not linked.
ARXIV_ID_RE = re.compile(r"\d{4}\.\d{4,5}(v\d+)?")


def has_markup(text: object) -> bool:
    """True when text holds anything :func:`neutralise_cell` would change the meaning of.

    That is markup GitHub would render (mentions, references, links, HTML, code
    spans) or control and format characters. Plain prose gives False.
    """
    if not text or not isinstance(text, str):
        return False
    if _MARKUP_RE.search(text):
        return True
    # Reason: tabs and line breaks are ordinary whitespace in extracted text, not markup.
    return any(unicodedata.category(ch) in ("Cc", "Cf") and ch not in "\t\n\r" for ch in text)


def neutralise_markup(text: object, max_len: int) -> str:
    """Third-party prose for a Markdown line: a code span only when it holds markup.

    Line breaks become spaces, so the text cannot start a heading, rule or table.
    Clean text keeps its wording. Empty or non-text input, or text that neutralises
    to nothing, gives "".
    """
    if not text or not isinstance(text, str):
        return ""
    if has_markup(text):
        return neutralise_cell(text, max_len)
    return re.sub(r"\s*[\r\n]\s*", " ", text).strip()


def _clean_table_cell(text: str, max_len: int) -> str:
    """Drop http(s) URLs, then neutralise the rest with :func:`neutralise_cell`."""
    return neutralise_cell(re.sub(r"https?://\S+", "", text or ""), max_len)


def _process_source(
    source: dict[str, str],
    fetch_fn: Callable[[dict[str, str]], list[dict[str, str]]],
    seen: set[str],
    doc_keywords: set[str],
    doc_slugs: set[str] | frozenset[str] = frozenset(),
) -> tuple[dict, list[str]]:
    """Fetch + filter one source.

    An entry that links a repository's main page is covered only when that repo
    is cited in the docs (``doc_slugs``). Any other entry falls back to the
    keyword-overlap test; the new entries it hides are returned under
    ``likely_covered`` with the reason, so the report can still list them.

    Returns ``(result_dict, fingerprints_of_all_fetched)``. Pure except for the
    injected ``fetch_fn`` (whose exceptions propagate to the caller).
    """
    entries = fetch_fn(source)
    fingerprints = [entry_fingerprint(e) for e in entries]
    # Reason: "seen-only" marks a fixed-length feed (the Claude changelog, whose short
    # titles always match doc keywords): report each entry once, and warn when no
    # entry seen last run is still listed, since entries may have rolled off unseen.
    # Other sources keep the keyword filter and get no gap check (cc-issues reads a
    # dated window and warns itself when its page cap cuts the window short).
    seen_only = source.get("coverage") == "seen-only"
    new_entries: list[dict[str, str]] = []
    likely_covered: list[dict[str, str]] = []
    for e, fp in zip(entries, fingerprints):
        if fp in seen:
            continue
        slug = repo_slug(e.get("url", ""))
        if seen_only or (slug and slug not in doc_slugs):
            new_entries.append(e)
        elif slug:
            continue  # Reason: the repo is cited in the docs, an exact match.
        elif is_covered(e, doc_keywords):
            reason = "its words appear in the docs" if _entry_words(e) else "no words to compare"
            likely_covered.append({**e, "reason": reason})
        else:
            new_entries.append(e)
    result = {
        "name": source["name"],
        "description": source["description"],
        "total": len(entries),
        "new_entries": new_entries,
        "likely_covered": likely_covered,
        "gap": seen_only and bool(seen) and bool(entries) and seen.isdisjoint(fingerprints),
    }
    return result, fingerprints


def run_monitor(
    sources: list[dict[str, str]],
    fetch_fn: Callable[[dict[str, str]], list[dict[str, str]]],
    docs_dir: Path,
    state_file: Path,
    report_title: str,
    script_name: str,
    slug_docs_dir: Path | None = None,
) -> None:
    """Shared monitor loop: fetch sources, filter, report, exit.

    Args:
        sources: Source definitions to poll.
        fetch_fn: Callable that fetches and extracts entries for a source.
        docs_dir: Directory of existing docs for coverage checking.
        state_file: Path to JSON state file.
        report_title: H2 heading for the report.
        script_name: Script filename for the report footer.
        slug_docs_dir: Directory searched for cited repositories; defaults to
            ``docs_dir``. The keyword test always reads ``docs_dir``.
    """
    doc_keywords = build_doc_keywords(docs_dir)
    slug_root = docs_dir if slug_docs_dir is None else slug_docs_dir
    doc_slugs = build_doc_slugs(slug_root)
    print(f"Doc keywords indexed: {len(doc_keywords)}; repos cited: {len(doc_slugs)}", file=sys.stderr)
    warnings: list[str] = []
    if not doc_slugs:
        # Reason: stderr, because the workflows redirect stdout into the committed report.
        msg = f"no repo links found under {slug_root}, so every repository link is listed"
        print(f"::warning::{msg}", file=sys.stderr)
        warnings.append(msg)

    state = load_state(state_file)
    source_results: list[dict] = []

    for source in sources:
        name = source["name"]
        print(f"Fetching {name}...", file=sys.stderr)

        try:
            result, fingerprints = _process_source(
                source, fetch_fn, set(state.get(name, [])), doc_keywords, doc_slugs
            )
        except SourceSkipped as e:
            # Reason: keep the source's previous state so enabling it later
            # doesn't re-report everything it already showed.
            print(f"WARNING: Skipping {name} — {e}", file=sys.stderr)
            source_results.append({
                "name": name,
                "description": source["description"],
                "total": 0,
                "new_entries": [],
                "skipped": str(e),
            })
            continue
        except Exception as e:
            print(f"WARNING: Failed to fetch {name}: {e}", file=sys.stderr)
            # Reason: name the exception type only; its message can carry URLs or
            # server text that doesn't belong in a committed report.
            source_results.append({
                "name": name,
                "description": source["description"],
                "total": 0,
                "new_entries": [],
                "skipped": f"fetch failed ({type(e).__name__})",
            })
            continue

        print(f"  Extracted {result['total']} entries", file=sys.stderr)
        print(f"  New uncovered: {len(result['new_entries'])}", file=sys.stderr)
        state[name] = fingerprints
        source_results.append(result)

    save_state(state_file, state)
    print(f"State saved to {state_file}", file=sys.stderr)

    report, has_new = build_report(source_results, report_title, script_name, warnings)
    print(report)

    # Reason: a run that fetched nothing (every source skipped, failed or empty) is an
    # outage, not "no new content"; exit 2 fails the job instead of merging an empty report.
    if sum(r["total"] for r in source_results) == 0:
        fatal("ERROR: no entries fetched from any source")

    sys.exit(1 if has_new else 0)


def fetch_text(
    url: str,
    headers: dict[str, str] | None = None,
    timeout: int = 30,
) -> str:
    """Fetch text content from a URL.

    Args:
        url: Target URL.
        headers: Optional HTTP headers (merged with default User-Agent).
        timeout: Request timeout in seconds.

    Returns:
        Response body as string.
    """
    default_headers = {"User-Agent": "cc-monitor/1.0"}
    if headers:
        default_headers.update(headers)
    req = urllib.request.Request(url, headers=default_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")
