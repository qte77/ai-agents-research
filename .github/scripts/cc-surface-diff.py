#!/usr/bin/env python3
"""Report-only CC surface diff (plan row N526); reads saved vendor texts and the KB, changes nothing.

Compares a top-level ``claude --help`` dump with the CLI reference, the docs page list (``llms.txt``)
with the docs index, and the commands page (Markdown) with the tools inventory; with a CHANGELOG it
also lists vendor names that no changelog entry mentions. Pure logic lives in ``lib/cc_surface.py``.

Usage:
    python cc-surface-diff.py [--root .] [--help-dump FILE] [--pages FILE] [--commands FILE]
                              [--changelog FILE]

Exit codes:
    0 = report produced, with or without gaps
    2 = no input, unreadable file, or an input that parses to nothing (wrong file or a blocked page)
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib import cc_surface as cs  # noqa: E402


def fatal(message: str) -> None:
    print(f"cc-surface-diff: {message}", file=sys.stderr)
    sys.exit(2)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        fatal(f"cannot read {path}: {exc}")
    return ""  # unreachable; fatal exits


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--help-dump", type=Path, help="saved output of `claude --help`")
    parser.add_argument("--pages", type=Path, help="saved docs page list (llms.txt)")
    parser.add_argument("--commands", type=Path, help="saved commands page in Markdown")
    parser.add_argument("--changelog", type=Path, help="saved upstream CHANGELOG.md")
    args = parser.parse_args()
    if not (args.help_dump or args.pages or args.commands):
        fatal("give at least one of --help-dump, --pages, --commands")

    texts = {name: read(path) if path else None for name, path in
             (("help", args.help_dump), ("pages", args.pages), ("commands", args.commands),
              ("changelog", args.changelog))}
    if texts["help"] is not None:
        flags, commands = cs.parse_help(texts["help"])
        if not flags:
            fatal(f"no flags parsed from {args.help_dump}; is it `claude --help` output?")
        if not commands:
            fatal(f"no subcommands parsed from {args.help_dump}; is it the full top-level `claude --help`?")
    if texts["pages"] is not None and not cs.parse_page_list(texts["pages"]):
        fatal(f"no docs pages parsed from {args.pages}; is it llms.txt?")
    if texts["commands"] is not None and not cs.parse_slash_commands(texts["commands"]):
        fatal(f"no slash commands parsed from {args.commands}; is it the commands page in Markdown?")
    if texts["changelog"] is not None and not cs.looks_like_changelog(texts["changelog"]):
        fatal(f"no version headings in {args.changelog}; is it the upstream CHANGELOG.md?")

    kb = {rel: read(args.root / rel) for rel in (cs.CLI_REF_PATH, cs.TOOLS_PATH, cs.DOCS_INDEX_PATH)}
    sys.stdout.write(cs.build_report(
        help_text=texts["help"], pages_text=texts["pages"], commands_text=texts["commands"],
        changelog_text=texts["changelog"], cli_ref=kb[cs.CLI_REF_PATH], tools=kb[cs.TOOLS_PATH],
        docs_index=kb[cs.DOCS_INDEX_PATH]))


if __name__ == "__main__":
    main()
