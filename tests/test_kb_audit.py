"""Unit tests for lib/kb_audit.py and its CLI: the report-only KB hygiene audit (plan row N457)."""
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / ".github" / "scripts"
sys.path.insert(0, str(SCRIPTS))

from lib import kb_audit as ka  # noqa: E402

TODAY = date(2026, 6, 30)


def words(n: int, prefix: str = "w") -> str:
    return " ".join(f"{prefix}{i}" for i in range(n))


class ScopeTest(unittest.TestCase):
    def test_in_scope(self):
        self.assertTrue(ka.in_scope("docs/a/b.md"))
        self.assertTrue(ka.in_scope("docs/research/rxiv-agentic-papers.md"))
        for path in ("docs/research/rxiv-agentic-papers/2026-03.md", "docs/archive/x.md",
                     "docs/plans/0001.md", "docs/learnings/r.md", "README.md", "docs/a.json"):
            self.assertFalse(ka.in_scope(path), path)


class BodyLinesTest(unittest.TestCase):
    def test_blanks_non_prose_and_keeps_line_numbers(self):
        text = "---\nt: 1\n---\nkeep\n```\ncode\n```\n<!-- a\nb -->\n[r]: x.md\nx `$5` y"
        self.assertEqual(ka.body_lines(text),
                         ["", "", "", "keep", "", "", "", "", "", "", "x  y"])


class NearDuplicateTest(unittest.TestCase):
    def test_identical_paragraphs_in_two_docs_report_lines(self):
        docs = {"docs/a.md": f"# A\n\n{words(40)}\n", "docs/b.md": f"# B\n\nshort\n\n{words(40)}\n"}
        self.assertEqual(ka.near_duplicates(docs), [(1.0, "docs/a.md", 3, "docs/b.md", 5)])

    def test_min_words_edge(self):
        docs = {"docs/a.md": words(39), "docs/b.md": words(39)}
        self.assertEqual(ka.near_duplicates(docs), [])
        self.assertEqual(len(ka.near_duplicates(docs, min_words=39)), 1)

    def test_threshold_is_inclusive(self):
        # 47 and 39 shared-prefix words give 40 and 32 shingles: Jaccard is exactly 0.8.
        docs = {"docs/a.md": words(47), "docs/b.md": words(39)}
        self.assertEqual(len(ka.near_duplicates(docs, min_words=1)), 1)
        self.assertEqual(ka.near_duplicates(docs, min_words=1, threshold=0.81), [])

    def test_same_doc_repeats_and_different_text_are_ignored(self):
        docs = {"docs/a.md": f"{words(50)}\n\n{words(50)}", "docs/b.md": words(50, "z")}
        self.assertEqual(ka.near_duplicates(docs), [])

    def test_tables_code_ref_defs_and_frontmatter_are_skipped(self):
        noise = f"---\np: {words(50)}\n---\n| {words(50)} |\n\n```\n{words(50)}\n```\n[r]: {words(50)}\n"
        self.assertEqual(ka.near_duplicates({"docs/a.md": noise, "docs/b.md": noise}), [])

    def test_list_items_are_separate_paragraphs_and_link_targets_ignored(self):
        docs = {"docs/a.md": f"- other {words(5, 'q')}\n- [{words(45)}](one.md)",
                "docs/b.md": f"- [{words(45)}][ref]"}
        self.assertEqual(ka.near_duplicates(docs), [(1.0, "docs/a.md", 2, "docs/b.md", 1)])


GLOSSARY = """# Glossary

| Term | Expansion | Owner |
|---|---|---|
| MCP | Model Context Protocol | [o.md § MCP][mcp] |
| Sandbox | — | [same section][sb] (note) |
| Agent loop, turn | — | [one][loop] and [two](y/two.md#x) |
| Copilot (brand) | — | [c][mcp] |

[mcp]: x/o.md#mcp
[sb]: s.md
[loop]: y/one.md
"""


class GlossaryTest(unittest.TestCase):
    def setUp(self):
        self.owners = ka.glossary_owners(GLOSSARY)

    def test_owners_resolve_by_ref_label_and_inline_link(self):
        self.assertEqual(self.owners["mcp"][1], {"docs/x/o.md"})
        self.assertEqual(self.owners["model context protocol"][1], {"docs/x/o.md"})
        self.assertEqual(self.owners["sandbox"][1], {"docs/s.md"})
        self.assertEqual(self.owners["turn"][1], {"docs/y/one.md", "docs/y/two.md"})
        self.assertIn("copilot", self.owners)
        self.assertNotIn("term", self.owners)

    def test_definition_shapes_outside_owner_are_flagged(self):
        text = ("**MCP** — a protocol\n- **Sandbox**: a box\n**Turn:** one step\n"
                "**Agent loop** is the cycle\n**Model Context Protocol (MCP)** - x\n")
        hits = ka.outside_definitions({"docs/z.md": text}, self.owners)
        self.assertEqual([(h[1], h[2]) for h in hits],
                         [(1, "MCP"), (2, "Sandbox"), (3, "turn"), (4, "Agent loop"), (5, "MCP")])

    def test_owner_mentions_longer_bold_text_and_code_are_not_flagged(self):
        docs = {"docs/x/o.md": "**MCP** — the owner",
                "docs/z.md": "**MCP server**: x\nUses **MCP**: y\n**MCP** servers\n```\n**MCP**: c\n```"}
        self.assertEqual(ka.outside_definitions(docs, self.owners), [])


class OverlongTest(unittest.TestCase):
    def test_excludes_frontmatter_sources_and_ref_defs(self):
        text = f"---\na: b c\n---\none two\n## Sources\n\n| {words(9)} |\n[r]: x\n## Next\nthree"
        self.assertEqual(ka.word_count(text), 4)  # one two Next three

    def test_threshold_is_exclusive_and_sorted_longest_first(self):
        docs = {"docs/a.md": words(10), "docs/b.md": words(11), "docs/c.md": words(20)}
        self.assertEqual(ka.overlong(docs, 10), [(20, "docs/c.md"), (11, "docs/b.md")])


class VolatileTest(unittest.TestCase):
    def test_stale_read_edge_depends_on_today(self):
        docs = {"docs/a.md": "x (read 2026-04-01) y\n(read 2026-03-31, abstract page)"}
        self.assertEqual(ka.stale_reads(docs, TODAY, 90), [("docs/a.md", 2, "2026-03-31")])
        self.assertEqual(len(ka.stale_reads(docs, date(2026, 7, 1), 90)), 2)

    def test_latest_date_wins_wraps_and_bad_dates_are_ignored(self):
        docs = {"docs/a.md": "(read 2025-01-01, re-read 2026-06-01)\n(read YYYY-MM-DD) (read 2025-13-40)\n"
                             "tail (read\n2025-01-02)"}
        self.assertEqual(ka.stale_reads(docs, TODAY, 90), [("docs/a.md", 3, "2025-01-02")])

    def test_read_note_later_in_the_parenthesis_counts(self):
        docs = {"docs/a.md": "$5 ([page][p], read\n2025-01-02; x)\n\n(updated 2026-06-01, read 2025-01-03)"}
        self.assertEqual(ka.stale_reads(docs, TODAY, 90),
                         [("docs/a.md", 1, "2025-01-02"), ("docs/a.md", 4, "2025-01-03")])
        self.assertEqual(ka.unmarked_figures(docs), [])

    def test_read_outside_a_parenthesis_or_thread_is_not_a_note(self):
        docs = {"docs/a.md": "read 2025-01-01 $5\n\n(spread 2025-01-01)"}
        self.assertEqual(ka.stale_reads(docs, TODAY, 90), [])
        self.assertEqual(len(ka.unmarked_figures(docs)), 1)

    def test_figures_without_read_date_are_reported(self):
        text = "1,743 stars\n\n2.5M weekly downloads\n\ncosts $20/month\n\n| x | 12k★ |"
        hits = ka.unmarked_figures({"docs/a.md": text})
        self.assertEqual([h[1] for h in hits], [1, 3, 5, 7])
        self.assertEqual(hits[0][2], "1,743 stars")
        self.assertEqual(hits[2][2], "$20")

    def test_figures_with_read_date_code_or_plain_numbers_are_not(self):
        text = ("has 40 stars and\nmore (read 2026-01-01)\n\n`echo $1` and ${VAR}\n\n"
                "3 files, five-star, 5 start points")
        self.assertEqual(ka.unmarked_figures({"docs/a.md": text}), [])

    def test_read_date_does_not_cover_the_next_table_row(self):
        text = "| a | $5 (read 2026-06-01) |\n| b | $6 |"
        self.assertEqual(ka.unmarked_figures({"docs/a.md": text}), [("docs/a.md", 2, "$6")])


class DeadLinkTest(unittest.TestCase):
    def test_only_missing_relative_targets(self):
        text = ("[a](ok.md#x) [b](gone.md) [c](https://e.com/x.md) [d](mailto:a) [e](#h)\n"
                "[f](../s/run.js) `[g](code.md)` [h](/abs.md)\n```\n[i](fenced.md)\n```\n[r]: ref-gone.md\n[`y`](gone2.md)")
        hits = ka.dead_links({".claude/k/SKILL.md": text}, {".claude/k/ok.md"}.__contains__)
        self.assertEqual([(h[1], h[2]) for h in hits],
                         [(1, "gone.md"), (2, "../s/run.js"), (6, "ref-gone.md"), (7, "gone2.md")])


class CliTest(unittest.TestCase):
    def run_cli(self, root, *args):
        return subprocess.run([sys.executable, str(SCRIPTS / "kb-audit.py"), "--root", str(root), *args],
                              capture_output=True, text=True, check=False)

    def test_report_on_tracked_files_is_exit_0_and_today_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir()
            (root / ".claude").mkdir()
            (root / "docs" / "glossary.md").write_text(GLOSSARY, encoding="utf-8")
            (root / "docs" / "a.md").write_text("x (read 2026-01-01)\n", encoding="utf-8")
            (root / ".claude" / "s.md").write_text("[b](gone.md)\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(["git", "-C", str(root), "add", "."], check=True)
            (root / "docs" / "untracked.md").write_text("$5\n", encoding="utf-8")

            first = self.run_cli(root, "--today", "2026-06-30")
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertIn("docs/a.md:1", first.stdout)
            self.assertIn(".claude/s.md:1", first.stdout)
            self.assertNotIn("untracked", first.stdout)
            self.assertIn("Summary: 0 near-duplicate pairs, 0 outside definitions, 0 overlong docs, "
                          "1 stale reads, 0 undated figures, 1 dead links", first.stdout)
            self.assertEqual(first.stdout, self.run_cli(root, "--today", "2026-06-30").stdout)
            self.assertIn("0 stale reads", self.run_cli(root, "--today", "2026-01-02").stdout)

    def test_bad_args_and_unreadable_repo_are_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(self.run_cli(tmp).returncode, 2)
            self.assertEqual(self.run_cli(tmp, "--today", "soon").returncode, 2)
            self.assertEqual(self.run_cli(tmp, "--shingle", "0").returncode, 2)


if __name__ == "__main__":
    unittest.main()
