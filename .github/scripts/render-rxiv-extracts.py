#!/usr/bin/env python3
"""Print the Extracts section of the weekly arXiv triage report (N512).

Reads the eval's extracts.jsonl: one heading per paper, its arXiv link, and the
extracted summary, methods and findings. The text comes from third-party papers via
an LLM and lands in a PR body, where mentions and references notify. So a field that
holds markup becomes a code span, line breaks become spaces, and only an arXiv id
is linked.

Usage:
    python render-rxiv-extracts.py EXTRACTS_JSONL

Exit codes:
    0 = section printed
    2 = fatal error (unreadable file or bad JSON)
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.monitor_utils import ARXIV_ID_RE, fatal, neutralise_markup, run_main  # noqa: E402

# Cap for a paper text field that has to be neutralised.
MAX_FIELD_LEN = 1000
# Trailing heading punctuation fails MD026 (e.g. "... Get the Code!").
HEADING_TRAIL = ".,;:!。，；：！ "


def _safe(text: object) -> str:
    return neutralise_markup(text, MAX_FIELD_LEN)


def render(lines: list[str]) -> str:
    """Render the extracts as Markdown; a paper repeated in one week is shown once."""
    out: list[str] = []
    seen: set[str] = set()
    for line in lines:
        if not line.strip():
            continue
        d = json.loads(line)
        doi = str(d.get("doi") or "").strip()
        # Reason: the feed can repeat a paper in one week; a repeated heading fails MD024.
        ident = doi or str(d.get("title", ""))
        if ident in seen:
            continue
        seen.add(ident)
        ex = d.get("extracted")
        ex = ex if isinstance(ex, dict) else {}
        title = _safe(d.get("title")).rstrip(HEADING_TRAIL) or "(no title)"
        out += [f"### {title}", ""]
        if ARXIV_ID_RE.fullmatch(doi):
            out.append(f"- arxiv: <https://arxiv.org/abs/{doi}>")
        summary = _safe(ex.get("summary"))
        methods = [m for m in map(_safe, ex.get("methods") or []) if m]
        findings = [f for f in map(_safe, ex.get("key_findings") or []) if f]
        if summary:
            out.append(f"- summary: {summary}")
        if methods:
            out.append(f"- methods: {', '.join(methods)}")
        if findings:
            out.append(f"- findings: {'; '.join(findings)}")
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n" if out else ""


def main() -> None:
    if len(sys.argv) != 2:
        fatal("usage: render-rxiv-extracts.py EXTRACTS_JSONL")
    try:
        lines = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
        text = render(lines)
    except (OSError, ValueError) as exc:
        fatal(f"::error::render-rxiv-extracts: {exc}")
    sys.stdout.write(text)


if __name__ == "__main__":
    sys.exit(run_main(main, "render-rxiv-extracts"))
