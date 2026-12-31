"""External URLs a change adds to Markdown files (plan 0024 N547).

PR link checks test only the http(s) URLs that the changed files have at the head and lacked at the
base, so a link that was already in those files (and may be blocked only from CI runners) does not
fail an unrelated PR. A URL copied in from an unchanged file still counts as added. The weekly
link-rot monitor still checks every link.

The caller lists changed Markdown files with ``git diff --no-renames --name-status -z`` and reads
each side's URLs with ``lychee --dump``; this module holds the parsing, the path excludes and the
set difference.
"""
import re
import tomllib
from collections.abc import Iterable

# Reason: T (type change) reads like M; renames and copies never appear with --no-renames
_BOTH = {"M", "T"}


def parse_name_status(text: str) -> tuple[list[str], list[str]]:
    """Split ``git diff --no-renames --name-status -z`` output into (base files, head files).

    A modified file is read on both sides, an added one at the head only, a deleted one at the base
    only. Without rename detection a moved file is a delete plus an add, so URLs that only moved
    between files cancel out in ``added``.
    """
    fields = text.split("\0")
    if fields and fields[-1] == "":
        fields.pop()
    if len(fields) % 2:
        raise ValueError(f"odd field count in name-status output: {fields!r}")
    base: list[str] = []
    head: list[str] = []
    for status, path in zip(fields[::2], fields[1::2], strict=True):
        if status in _BOTH:
            base.append(path)
            head.append(path)
        elif status == "A":
            head.append(path)
        elif status == "D":
            base.append(path)
        else:
            raise ValueError(f"unexpected git status {status!r} for {path!r}")
    return base, head


def exclude_paths(toml_text: str) -> list[str]:
    """Return the ``exclude_path`` regexes of a lychee.toml (empty when unset).

    lychee applies them only to paths it walks itself; URLs piped through stdin bypass them, so the
    caller drops excluded files before dumping.
    """
    return list(tomllib.loads(toml_text).get("exclude_path", []))


def drop_excluded(paths: Iterable[str], patterns: Iterable[str]) -> list[str]:
    """Return the paths that match none of the regexes (``re.search``, as lychee does)."""
    compiled = [re.compile(p) for p in patterns]
    return [p for p in paths if not any(c.search(p) for c in compiled)]


def _http(lines: Iterable[str]) -> set[str]:
    return {s for ln in lines if (s := ln.strip()).startswith(("http://", "https://"))}


def added(base_urls: Iterable[str], head_urls: Iterable[str]) -> list[str]:
    """Return the http(s) URLs in ``head_urls`` and not in ``base_urls``, sorted and unique."""
    return sorted(_http(head_urls) - _http(base_urls))
