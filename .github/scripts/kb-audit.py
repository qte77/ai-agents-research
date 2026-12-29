#!/usr/bin/env python3
"""Report-only KB hygiene audit (plan row N457); reads git-tracked Markdown and changes nothing.

Five checks that CI does not cover: near-duplicate paragraphs across docs, terms defined outside
their docs/glossary.md owner, overlong docs, volatile claims (old or missing read dates) and dead
relative links under .claude/. Pure logic lives in ``lib/kb_audit.py``.

Usage:
    python kb-audit.py [--root .] [--today YYYY-MM-DD] [--max-age-days N] [--max-words N]
                       [--jaccard X] [--shingle N] [--min-words N]

Exit codes:
    0 = report produced, with or without findings
    2 = bad arguments, unreadable repo or other internal error; no report
"""
import argparse
import os
import subprocess
import sys
from datetime import UTC, date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib import kb_audit as ka  # noqa: E402


def _positive(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return number


def _ratio(value: str) -> float:
    number = float(value)
    if not 0 < number <= 1:
        raise argparse.ArgumentTypeError("must be above 0 and at most 1")
    return number


def _tracked(root: Path, pathspec: str) -> list[str]:
    result = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", pathspec],
                            capture_output=True, check=True)
    return [p for p in result.stdout.decode("utf-8").split("\0") if p]


def _read(root: Path, paths: list[str]) -> dict[str, str]:
    return {p: (root / p).read_text(encoding="utf-8") for p in paths if not (root / p).is_symlink()}


def audit(args: argparse.Namespace) -> str:
    """Run the five checks on the repo at ``args.root`` and return the report."""
    root = args.root
    today = args.today or datetime.now(UTC).date()
    docs = _read(root, [p for p in _tracked(root, "docs") if ka.in_scope(p)])
    claude = _read(root, [p for p in _tracked(root, ".claude") if p.endswith(".md")])
    owners = ka.glossary_owners((root / ka.GLOSSARY).read_text(encoding="utf-8"))

    duplicates = ka.near_duplicates(docs, args.shingle, args.jaccard, args.min_words)
    return ka.render_report([
        ("Near-duplicate paragraphs", "near-duplicate pairs",
         [f"{a}:{la} ~ {b}:{lb} (Jaccard {score:.2f})" for score, a, la, b, lb in duplicates]),
        ("Defined outside the glossary owner", "outside definitions",
         [f"{p}:{line} defines {term}" for p, line, term in ka.outside_definitions(docs, owners)]),
        (f"Docs over {args.max_words} words", "overlong docs",
         [f"{p}: {count} words" for count, p in ka.overlong(docs, args.max_words)]),
        (f"Read dates older than {args.max_age_days} days on {today}", "stale reads",
         [f"{p}:{line} read {read}" for p, line, read in ka.stale_reads(docs, today, args.max_age_days)]),
        ("Figures without a read date", "undated figures",
         [f"{p}:{line} {figure}" for p, line, figure in ka.unmarked_figures(docs)]),
        ("Dead links under .claude/", "dead links",
         [f"{p}:{line} -> {target}"
          for p, line, target in ka.dead_links(claude, lambda rel: (root / rel).exists())]),
    ])


def main() -> int:
    """Entry point; returns the exit code (argparse itself exits 2 on bad arguments)."""
    parser = argparse.ArgumentParser(description="Report-only KB hygiene audit.")
    parser.add_argument("--root", type=Path, default=Path("."), help="repo root (default: .)")
    parser.add_argument("--today", type=date.fromisoformat, help="date to age read notes against")
    parser.add_argument("--max-age-days", type=int, default=90)
    parser.add_argument("--max-words", type=int, default=8000)
    parser.add_argument("--jaccard", type=_ratio, default=0.8)
    parser.add_argument("--shingle", type=_positive, default=8)
    parser.add_argument("--min-words", type=_positive, default=40)
    args = parser.parse_args()

    try:
        print(audit(args), flush=True)
    except BrokenPipeError:
        # Reason: the reader (e.g. head) left early; drop the rest so exit does not flush into it.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 0
    except Exception as e:  # Reason: any failure must exit 2, never look like a finished report.
        print(f"ERROR: audit of {args.root} failed: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
