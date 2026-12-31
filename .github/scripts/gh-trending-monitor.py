#!/usr/bin/env python3
"""Weekly GitHub trending monitor over the repository search API (plan 0023 N186).

GitHub's Trending page has no API; this runs two searches per source, a topic
or a keyword in the repo name or description (new repos
this week; younger repos ranked by stars gained since the last run) and writes
a markdown report. The previous run's star counts are read from the monitor's
issue body and the new counts are appended to the report as a hidden block,
so the state travels with the issue. Pure logic lives in lib/gh_trending.py.

Usage:
    GH_TOKEN=... python gh-trending-monitor.py --prev-body PATH --report PATH [--docs-dir docs]

Exit codes:
    0 = report written; nothing new this week and no star gains
    1 = report written with new repos and/or star gains
    2 = API error, missing token, or no search results at all (fails the run)
"""
import argparse
import http.client
import json
import os
import sys
import urllib.error
import urllib.parse
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.gh_trending import (
    ISSUE_BODY_LIMIT,
    KEYWORDS,
    STATE_MAX_CHARS,
    TOPICS,
    build_queries,
    compute_gains,
    decode_state,
    encode_state,
    merge_items,
    next_baseline,
    render_report,
)
from lib.monitor_utils import build_doc_slugs, fatal, fetch_text, run_main

API = "https://api.github.com/search/repositories"


def search(query: str, token: str) -> dict:
    params = urllib.parse.urlencode({"q": query, "sort": "stars", "order": "desc", "per_page": 100})
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    try:
        return json.loads(fetch_text(f"{API}?{params}", headers=headers))
    except urllib.error.HTTPError as exc:
        # Reason: 403/429 mean the search rate limit was hit; a partial report would
        # look like a quiet week, so the run fails instead.
        fatal(f"::error::search failed ({exc.code}) for query: {query}")
    except (OSError, http.client.HTTPException, ValueError) as exc:
        # Reason: URLError, timeouts and dropped connections are OSError; bad JSON is ValueError.
        fatal(f"::error::search failed ({exc}) for query: {query}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--prev-body", type=Path, required=True, help="previous issue body (may be empty)")
    parser.add_argument("--report", type=Path, required=True, help="where to write the markdown report")
    parser.add_argument("--docs-dir", type=Path, default=Path("docs"),
                        help="docs folder whose cited repos are marked as covered (default: docs)")
    args = parser.parse_args()

    token = os.environ.get("GH_TOKEN", "")
    if not token:
        fatal("::error::GH_TOKEN is not set")

    today = datetime.now(UTC).date()
    prev_body = args.prev_body.read_text(encoding="utf-8") if args.prev_body.exists() else ""
    state = decode_state(prev_body)

    new_lists, rising_lists, warnings, total = [], [], [], 0
    queries = build_queries(today, TOPICS, KEYWORDS)
    results = []
    for kind, source, query in queries:
        data = search(query, token)
        items = data.get("items") or []
        results.append(items)
        total += len(items)
        if not items:
            msg = f"no results for `{source}` ({kind}); that source is missing from this report"
            if kind == "rising":
                msg += " and its repos have no baseline for the next run"
            print(f"::warning::{msg}")
            warnings.append(msg)
        if data.get("incomplete_results"):
            msg = f"incomplete results (search timed out) for `{source}` ({kind})"
            if kind == "rising":
                msg += "; repos it missed have no baseline for the next run"
            print(f"::warning::{msg}")
            warnings.append(msg)
        (new_lists if kind == "new" else rising_lists).append(items)

    if total == 0:
        fatal("::error::every search returned zero results; the query or the API changed")

    new_items = list(merge_items(new_lists).values())
    current = merge_items(rising_lists + new_lists)
    bars = {}
    for (kind, source, _), items in zip(queries, results):
        if kind == "rising" and items:
            bars[source] = min(it["stargazers_count"] for it in items)
    stars = {name: it["stargazers_count"] for name, it in current.items()}
    gains = compute_gains(stars, state["stars"]) if state else []

    covered = build_doc_slugs(args.docs_dir) if args.docs_dir.is_dir() else set()
    if not covered:
        msg = f"no repo links found under {args.docs_dir}, so no repo is marked as covered"
        print(f"::warning::{msg}")
        warnings.append(msg)
    report = render_report(
        today, new_items, gains, current, state["date"] if state else None, warnings, entry_bars=bars,
        covered=covered,
    )
    budget = min(STATE_MAX_CHARS, ISSUE_BODY_LIMIT - len(report) - 1024)
    base_date, base_stars = next_baseline(today, state, stars)
    if base_date != today:
        print(f"keeping the {base_date} baseline (younger than a week)")
    state_block = encode_state(base_date, base_stars, budget)
    kept = len(decode_state(state_block)["stars"])
    if kept < len(base_stars):
        # Reason: the least-starred repos are cut first, and they are the young ones
        # whose gains next week's report exists to show; say so rather than go quiet.
        msg = (f"baseline holds {kept} of {len(base_stars)} repos (state size cap); "
               "the least-starred are not compared next week")
        print(f"::warning::{msg}")
        report += f"\nWarning: {msg}.\n"
    args.report.write_text(report + "\n" + state_block + "\n", encoding="utf-8")
    print(f"new={len(new_items)} tracked={len(stars)} gains={len(gains)} baseline={state['date'] if state else 'none'}")
    return 1 if (new_items or gains) else 0


def run() -> int:
    """Run main() under the shared exit-code contract (monitor_utils.run_main)."""
    return run_main(main, "gh-trending-monitor")


if __name__ == "__main__":
    sys.exit(run())
