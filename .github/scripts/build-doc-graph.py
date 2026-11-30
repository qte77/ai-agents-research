#!/usr/bin/env python3
"""Build the doc graph JSON the Pages site loads (plan 0009 row G; plan 0015 G2).

Pure graph logic lives in ``lib/doc_graph.py``; this entry point reads the corpus
from ``--root`` and writes its slim site projection (docs with their topic hubs,
one edge per linked pair). ``docs/archive/`` is skipped.

Usage:
    python build-doc-graph.py [--root .] [--out ui/doc-graph.json]

Exit codes:
    0 = graph written
    1 = graph invalid against docs/schema/doc-graph.schema.json (problems on stderr, nothing written)
    2 = fatal error (no docs/ under --root)
"""

import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lib.doc_coverage import hub_filing  # noqa: E402
from lib.doc_graph import (  # noqa: E402
    SITE_SCHEMA_PATH, build_graph, load_corpus, parse_git_log, site_graph, to_json, validate_site_graph,
)


def git_dates(root: Path) -> dict[str, tuple[str, str]]:
    """First and last commit date per doc from one ``git log`` pass; empty when git or history is missing."""
    # Reason: --relative keeps paths relative to --root, which is how node ids are written.
    cmd = ["git", "-C", str(root), "-c", "core.quotepath=off", "log", "--relative", "--format=%cs",
           "--name-only", "--", "docs"]
    shallow = ["git", "-C", str(root), "rev-parse", "--is-shallow-repository"]
    try:
        # Reason: a shallow clone reports the tip commit's date for every file, which would be wrong.
        if subprocess.run(shallow, capture_output=True, text=True, check=True).stdout.strip() == "true":  # noqa: S603
            print("WARNING: shallow clone; docs without frontmatter dates stay undated", file=sys.stderr)
            return {}
        done = subprocess.run(cmd, capture_output=True, text=True, check=True)  # noqa: S603
    except (OSError, subprocess.CalledProcessError) as err:
        print(f"WARNING: no git dates ({err}); docs without frontmatter dates stay undated",
              file=sys.stderr)
        return {}
    return parse_git_log(done.stdout)


def main() -> None:
    """Entry point: build the site graph from the corpus and write it as JSON."""
    parser = argparse.ArgumentParser(description="Build the doc graph JSON for the Pages site.")
    parser.add_argument("--root", type=Path, default=Path("."),
                        help="Repo root containing docs/ (default: .)")
    parser.add_argument("--out", type=Path, default=Path("ui/doc-graph.json"),
                        help="Output JSON path (default: ui/doc-graph.json)")
    args = parser.parse_args()

    if not (args.root / "docs").is_dir():
        print(f"ERROR: no docs/ under {args.root}", file=sys.stderr)
        sys.exit(2)

    docs = load_corpus(args.root)
    graph = site_graph(build_graph(docs), hub_filing(docs), git_dates(args.root))
    problems = validate_site_graph(graph, json.loads(SITE_SCHEMA_PATH.read_text(encoding="utf-8")))
    if problems:
        print(f"ERROR: doc graph invalid ({len(problems)} problems), nothing written:", file=sys.stderr)
        for p in problems:
            print(f"  {p}", file=sys.stderr)
        sys.exit(1)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(to_json(graph), encoding="utf-8")
    # Reason: same count as the page's checkboxes, which leave the hubs themselves to their own boxes.
    counts = Counter(n["filing"] for n in graph["nodes"]
                     if not n["hubs"] and (n["bucket"] != "_topics" or n["id"] == "docs/_topics/README.md"))
    print(f"Wrote {args.out}: {len(graph['nodes'])} docs ({counts['unfiled']} unfiled, "
          f"{counts['exempt']} exempt, {counts['not-hub-content']} not hub content), "
          f"{len(graph['edges'])} linked pairs")


if __name__ == "__main__":
    main()
