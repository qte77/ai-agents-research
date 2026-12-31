#!/usr/bin/env python3
"""Print the external URLs that Markdown changes since BASE add, one per line (plan 0024 N547).

Reads each changed Markdown file at BASE and at HEAD with ``lychee --dump`` (so lychee.toml URL
excludes apply; files under its ``exclude_path`` are skipped here) and prints the http(s) URLs only
the HEAD side has. ``make check_links_changed`` checks just
these; logic and tests are in lib/added_urls.py.

Usage:
    python added-urls.py BASE

Exit codes:
    0 = URLs printed (none when nothing new was added)
    2 = git or lychee failed; nothing is printed, so the caller cannot check an empty list by mistake
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.added_urls import added, drop_excluded, exclude_paths, parse_name_status

DUMP = ["lychee", "--config", "lychee.toml", "--dump", "--default-extension", "md", "-"]


def _run(cmd: list[str], stdin: str | None = None) -> str:
    return subprocess.run(cmd, input=stdin, capture_output=True, text=True, check=True).stdout


def _urls(ref: str, paths: list[str]) -> list[str]:
    urls: list[str] = []
    for path in paths:
        urls += _run(DUMP, _run(["git", "show", f"{ref}:{path}"])).splitlines()
    return urls


def main(argv: list[str]) -> int:
    """Entry point; returns the exit code."""
    if len(argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    base = argv[0]
    try:
        status = _run(["git", "diff", "--no-renames", "--name-status", "-z", base, "HEAD", "--", "*.md"])
        skip = exclude_paths(Path("lychee.toml").read_text(encoding="utf-8"))
        base_files, head_files = (drop_excluded(f, skip) for f in parse_name_status(status))
        new = added(_urls(base, base_files), _urls("HEAD", head_files))
    except (subprocess.CalledProcessError, OSError, ValueError, re.error) as exc:  # tomllib errors are ValueError
        detail = getattr(exc, "stderr", "") or ""
        print(f"added-urls: {exc} {detail}".strip(), file=sys.stderr)
        return 2
    for url in new:
        print(url)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
