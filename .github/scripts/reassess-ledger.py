#!/usr/bin/env python3
"""List the reassess-ledger entries that are due for a re-check.

The ledger (.github/state/reassess-ledger.jsonl) holds claims parked for later: field and state
definitions are in lib/reassess_ledger.py. Pure parsing and selection logic lives there too.

Usage:
    python reassess-ledger.py [--ledger PATH] [--today YYYY-MM-DD]

Exit codes:
    0 = valid ledger, nothing due (an empty ledger counts as valid)
    1 = valid ledger, at least one entry due; the report lists them
    2 = ledger missing, unreadable or invalid; nothing is reported
"""
import argparse
import sys
from datetime import UTC, date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.reassess_ledger import due_entries, parse_ledger, render_report

DEFAULT_LEDGER = Path(".github/state/reassess-ledger.jsonl")


def main() -> int:
    """Entry point; returns the exit code."""
    parser = argparse.ArgumentParser(description="List reassess-ledger entries that are due.")
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER)
    parser.add_argument("--today", type=date.fromisoformat, default=None)
    args = parser.parse_args()
    today = args.today or datetime.now(UTC).date()

    try:
        text = args.ledger.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print(f"ERROR: cannot read {args.ledger}: {e}", file=sys.stderr)
        return 2
    entries, errors = parse_ledger(text)
    if errors:
        for err in errors:
            print(f"ERROR: {args.ledger}: {err}", file=sys.stderr)
        return 2

    due = due_entries(entries, today)
    print(render_report(due, today, len(entries)))
    return 1 if due else 0


if __name__ == "__main__":
    sys.exit(main())
