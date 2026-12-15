#!/usr/bin/env python3
"""Weekly Kalshi AI-market watch over the public market-data API (plan 0023 N210).

Lists the series of the watched categories, keeps those with an AI tag, reads
each series' open markets and writes a markdown report: price moves, probable
first trades and new markets since the previous run, the most traded open markets, and the
settlement sources (from the API record) of the series shown. The previous run's prices are
read from the monitor's issue body and the new ones are appended to the report
as a hidden block, so the state travels with the issue. Pure logic lives in
lib/kalshi_watch.py. The API needs no key, so no credential is sent.

A run less than MIN_BASELINE_DAYS after the stored baseline (for example a manual
run the day after the scheduled one) reports against it but keeps it, so the next
weekly run still compares a week of moves; --force replaces it anyway. The workflow
passes --force on scheduled runs, so only manual runs keep a baseline.

Usage:
    python kalshi-watch.py --prev-body PATH --report PATH [--force]

Exit codes:
    0 = report written; no price moves, first trades or new markets (or first run)
    1 = report written with price moves, first trades and/or new markets (a run that
        keeps the baseline repeats them, and exits 1 again)
    2 = API error, rate limit after retries, no AI series or no open markets
        (fails the run)
"""
import argparse
import http.client
import json
import sys
import time
import urllib.error
import urllib.parse
from datetime import UTC, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.gh_trending import ISSUE_BODY_LIMIT
from lib.kalshi_watch import (
    CATEGORIES,
    MIN_BASELINE_DAYS,
    STATE_MAX_CHARS,
    compute_moves,
    first_trades,
    decode_state,
    keeps_baseline,
    market_row,
    new_markets,
    next_state_block,
    render_report,
    select_series,
)
from lib.monitor_utils import fatal, fetch_text

API = "https://external-api.kalshi.com/trade-api/v2"
RETRIES = 4
MAX_PAGES = 10
PAUSE = 0.25


def get_json(path: str, params: dict) -> dict:
    """GET an API path; back off and retry on 429, 5xx and network errors (the docs give no
    Retry-After); fail on any other error or after the last retry."""
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    for attempt in range(RETRIES + 1):
        try:
            data = json.loads(fetch_text(url, headers={"Accept": "application/json"}))
        except urllib.error.HTTPError as exc:
            if (exc.code == 429 or exc.code >= 500) and attempt < RETRIES:
                time.sleep(2 ** (attempt + 1))
                continue
            fatal(f"::error::Kalshi API returned {exc.code} for {path} after {attempt + 1} attempt(s)")
        except (OSError, http.client.HTTPException) as exc:
            # Reason: URLError, timeouts and dropped connections are OSError; retried like a 5xx.
            if attempt < RETRIES:
                time.sleep(2 ** (attempt + 1))
                continue
            fatal(f"::error::Kalshi API request failed ({exc}) for {path}")
        except ValueError as exc:
            fatal(f"::error::Kalshi API sent invalid JSON ({exc}) for {path}")
        if not isinstance(data, dict):
            fatal(f"::error::unexpected Kalshi API response for {path}")
        return data
    raise AssertionError("unreachable")


def open_markets(series_ticker: str, warnings: list[str]) -> list[dict]:
    records, cursor = [], ""
    for _ in range(MAX_PAGES):
        params = {"series_ticker": series_ticker, "status": "open", "limit": 1000}
        if cursor:
            params["cursor"] = cursor
        data = get_json("/markets", params)
        records += data.get("markets") or []
        cursor = data.get("cursor") or ""
        time.sleep(PAUSE)
        if not cursor:
            return records
    msg = f"`{series_ticker}` has more than {MAX_PAGES} pages of open markets; the rest were not read"
    print(f"::warning::{msg}")
    warnings.append(msg)
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--prev-body", type=Path, required=True, help="previous issue body (may be empty)")
    parser.add_argument("--report", type=Path, required=True, help="where to write the markdown report")
    parser.add_argument("--force", action="store_true",
                        help=f"replace the baseline even if it is under {MIN_BASELINE_DAYS} days old")
    args = parser.parse_args()

    today = datetime.now(UTC).date()
    prev_body = args.prev_body.read_text(encoding="utf-8") if args.prev_body.exists() else ""
    state = decode_state(prev_body)
    warnings: list[str] = []
    if prev_body.strip() and state is None:
        msg = "the previous issue body has no valid state block, so this run starts a new baseline"
        print(f"::warning::{msg}")
        warnings.append(msg)

    records = []
    for category in CATEGORIES:
        found = get_json("/series", {"category": category}).get("series") or []
        if not found:
            msg = f"category `{category}` returned no series"
            print(f"::warning::{msg}")
            warnings.append(msg)
        records += found
    series = select_series(records)
    if not series:
        fatal("::error::no series carry a watched AI tag; the tags or the API changed")

    rows, dropped = [], 0
    for s in series:
        for rec in open_markets(s["ticker"], warnings):
            row = market_row(rec, s["ticker"]) if isinstance(rec, dict) else None
            if row is None:
                dropped += 1
            else:
                rows.append(row)
    if not rows:
        fatal("::error::no open markets in any watched series")
    if dropped:
        msg = f"{dropped} market records had an invalid ticker, price or volume and were skipped"
        print(f"::warning::{msg}")
        warnings.append(msg)

    rows = list({r["ticker"]: r for r in rows}.values())
    prices = {r["ticker"]: r["price"] for r in rows}
    volume = {r["ticker"]: r["volume"] for r in rows}
    previous = state["prices"] if state else None
    moves = compute_moves(prices, previous) if previous is not None else []
    first = first_trades(prices, previous)
    new = new_markets(prices, previous)
    keep = keeps_baseline(state, today, args.force)
    if keep:
        msg = (f"the baseline of {state['date']} is under {MIN_BASELINE_DAYS} days old, so it was kept for the "
               "next weekly run (run with force to replace it)")
        print(f"::notice::{msg}")
        warnings.append(msg)

    report = render_report(today, series, rows, moves, new, state["date"] if state else None, warnings,
                           first=first)
    budget = min(STATE_MAX_CHARS, ISSUE_BODY_LIMIT - len(report) - 1024)
    if budget < 1000:
        fatal("::error::report leaves no room for the state block in the issue body")
    block, _, held, total = next_state_block(state, today, prices, volume, budget, args.force)
    if held < total:
        msg = (f"the state block holds {held} of {total} markets (issue body limit); the least traded "
               "were left out and may show as new markets next run")
        print(f"::warning::{msg}")
        report += f"\n- {msg}\n" if warnings else f"\n## Warnings\n\n- {msg}\n"
    args.report.write_text(report + "\n" + block + "\n", encoding="utf-8")
    print(f"series={len(series)} markets={len(rows)} moves={len(moves)} first={len(first)} new={len(new)} "
          f"baseline={state['date'] if state else 'none'} kept={keep}")
    return 1 if (moves or first or new) else 0


def run() -> int:
    """Run main(); any unexpected error exits 2, never 1 (which means "new items")."""
    try:
        return main()
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001
        fatal(f"::error::kalshi-watch crashed: {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    sys.exit(run())
