#!/usr/bin/env python3
"""Record one sighting of a lead in the lead ledger.

The ledger (.github/state/lead-ledger.jsonl) holds each lead and its trajectory: field, kind and
status definitions are in lib/lead_ledger.py, with the parsing and update logic. A triage runs this
once per lead it works; a repeat sighting extends the lead's ``seen`` list.

Usage:
    python lead-ledger.py --url URL --kind KIND --by SOURCE [--stars N] [--status STATUS]
                          [--date YYYY-MM-DD] [--ledger PATH]

Exit codes:
    0 = sighting recorded; the lead's id is printed
    2 = ledger unreadable, invalid or not writable, or bad input (a date after today included);
        the file is left unchanged

A missing ledger file counts as empty and is created.
"""
import argparse
import os
import sys
from datetime import UTC, date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.lead_ledger import KINDS, STATUSES, dump_ledger, lead_id, parse_ledger, record

DEFAULT_LEDGER = Path(".github/state/lead-ledger.jsonl")


def main() -> int:
    """Entry point; returns the exit code."""
    parser = argparse.ArgumentParser(description="Record one sighting of a lead in the lead ledger.")
    parser.add_argument("--url", required=True)
    parser.add_argument("--kind", required=True, choices=KINDS)
    parser.add_argument("--by", required=True, help="the monitor or triage that saw the lead")
    parser.add_argument("--stars", type=int, default=None, help="repositories only")
    parser.add_argument("--status", choices=STATUSES, default=None)
    parser.add_argument("--date", type=date.fromisoformat, default=None, help="default: today (UTC)")
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    args = parser.parse_args()

    try:
        text = args.ledger.read_text(encoding="utf-8") if args.ledger.exists() else ""
    except (OSError, UnicodeDecodeError) as e:
        print(f"ERROR: cannot read {args.ledger}: {e}", file=sys.stderr)
        return 2
    entries, errors = parse_ledger(text)
    if errors:
        print(f"ERROR: {args.ledger} is invalid, nothing recorded:", file=sys.stderr)
        for err in errors:
            print(f"  {err}", file=sys.stderr)
        return 2
    today = datetime.now(UTC).date()
    if args.date and args.date > today:
        print(f"ERROR: --date {args.date} is after today ({today})", file=sys.stderr)
        return 2
    try:
        entries = record(entries, args.url, args.kind, args.by.strip(), args.date or today,
                         stars=args.stars, status=args.status)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    tmp = args.ledger.with_name(args.ledger.name + ".tmp")
    try:
        tmp.write_text(dump_ledger(entries), encoding="utf-8")
        os.replace(tmp, args.ledger)  # Reason: a failed write must not leave a half-written ledger.
    except OSError as e:
        tmp.unlink(missing_ok=True)
        print(f"ERROR: cannot write {args.ledger}: {e}", file=sys.stderr)
        return 2
    print(lead_id(args.url))
    return 0


if __name__ == "__main__":
    sys.exit(main())
