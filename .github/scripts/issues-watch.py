#!/usr/bin/env python3
"""Weekly upstream issues report for the Claude Code and Agent SDK repos (plan 0024 N525).

Runs one issue search per repository (issues opened in the last WINDOW_DAYS days,
sorted by reactions) and writes a markdown report for one report issue. Titles and
references are code-span text, so the report links nothing upstream. Pure logic lives
in lib/issues_watch.py.

Usage:
    GH_TOKEN=... python issues-watch.py --report PATH

Exit codes:
    0 = report written (a failed repository is a warning and is named in the report)
    2 = missing token, every search failed, or no issue listed at all (fails the step)
"""
import argparse
import json
import os
import sys
import urllib.parse
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.issues_watch import (
    REPOS,
    TOP_N,
    collect_results,
    count_issues,
    render_report,
    run_verdict,
    skipped_repos,
)
from lib.monitor_utils import fatal, fetch_text

API = "https://api.github.com/search/issues"


def search(query: str, token: str) -> dict:
    """One search page; raises on HTTP, network or JSON errors (collect_results catches them)."""
    params = urllib.parse.urlencode(
        {"q": query, "sort": "reactions", "order": "desc", "per_page": TOP_N}
    )
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    return json.loads(fetch_text(f"{API}?{params}", headers=headers))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        fatal("::error::GH_TOKEN is not set")
    today = datetime.now(UTC).date()

    results = collect_results(REPOS, today, token, search)
    skipped = skipped_repos(results)
    for repo in skipped:
        print(f"::warning::issues watch skipped {repo}: {results[repo]['error']}")
    verdict = run_verdict(results)
    if verdict:
        fatal(f"::error::{verdict}")

    args.report.write_text(render_report(today, results), encoding="utf-8")
    print(f"issues={count_issues(results)} skipped={len(skipped)}")
    return 0


def run() -> int:
    """Run main(); any unexpected error exits 2."""
    try:
        return main()
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001
        fatal(f"::error::issues-watch crashed: {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    sys.exit(run())
