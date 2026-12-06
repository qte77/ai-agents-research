#!/usr/bin/env python3
"""Weekly GitHub trending monitor over the repository search API (plan 0023 N186).

GitHub's Trending page has no API; this runs two searches per topic (new repos
this week; younger repos ranked by stars gained since the last run) and writes
a markdown report. The previous run's star counts are read from the monitor's
issue body and the new counts are appended to the report as a hidden block,
so the state travels with the issue. Pure logic lives in lib/gh_trending.py.

Usage:
    GH_TOKEN=... python gh-trending-monitor.py --prev-body PATH --report PATH

Exit codes:
    0 = report written; nothing new this week and no star gains
    1 = report written with new repos and/or star gains
    2 = API error, missing token, or no search results at all (fails the run)
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.gh_trending import (
    TOPICS,
    build_queries,
    compute_gains,
    decode_state,
    encode_state,
    merge_items,
    render_report,
)
from lib.monitor_utils import fatal, fetch_text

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
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        fatal(f"::error::search failed ({exc}) for query: {query}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--prev-body", type=Path, required=True, help="previous issue body (may be empty)")
    parser.add_argument("--report", type=Path, required=True, help="where to write the markdown report")
    args = parser.parse_args()

    token = os.environ.get("GH_TOKEN", "")
    if not token:
        fatal("::error::GH_TOKEN is not set")

    today = datetime.now(UTC).date()
    prev_body = args.prev_body.read_text(encoding="utf-8") if args.prev_body.exists() else ""
    state = decode_state(prev_body)

    new_lists, rising_lists, warnings, total = [], [], [], 0
    for kind, topic, query in build_queries(today, TOPICS):
        data = search(query, token)
        items = data.get("items") or []
        total += len(items)
        if data.get("incomplete_results"):
            msg = f"incomplete results (search timed out) for `topic:{topic}` ({kind})"
            print(f"::warning::{msg}")
            warnings.append(msg)
        (new_lists if kind == "new" else rising_lists).append(items)

    if total == 0:
        fatal("::error::every search returned zero results; the query or the API changed")

    new_items = list(merge_items(new_lists).values())
    current = merge_items(rising_lists + new_lists)
    stars = {name: it["stargazers_count"] for name, it in current.items()}
    gains = compute_gains(stars, state["stars"]) if state else []

    report = render_report(today, new_items, gains, current, state["date"] if state else None, warnings)
    args.report.write_text(report + "\n" + encode_state(today, stars) + "\n", encoding="utf-8")
    print(f"new={len(new_items)} tracked={len(stars)} gains={len(gains)} baseline={state['date'] if state else 'none'}")
    return 1 if (new_items or gains) else 0


if __name__ == "__main__":
    sys.exit(main())
