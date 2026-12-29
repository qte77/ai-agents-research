"""Unit tests for lib/kb_audit.py and its CLI: the report-only KB hygiene audit (plan row N457)."""
import os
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


    def test_comment_opener_inside_code_hides_nothing(self):
        text = "a `<!--` b\nkeep\n```\n<!--\n```\nalso\n``x <!-- y``\nlast <!-- c --> tail"
        self.assertEqual(ka.body_lines(text),
                         ["a  b", "keep", "", "", "", "also", "", "last  tail"])
        self.assertEqual(ka.word_count("a `<!--` b\nc d\n<!-- gone -->"), 4)  # a b c d

    def test_fence_inside_a_comment_and_unclosed_comment(self):
        self.assertEqual(ka.body_lines("<!--\n```\n-->\nkeep"), ["", "", "", "keep"])
        self.assertEqual(ka.body_lines("a <!-- b\nkeep"), ["a <!-- b", "keep"])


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
        self.assertEqual(self.owners["agent loop"][1], {"docs/y/one.md", "docs/y/two.md"})
        self.assertIn("copilot", self.owners)
        self.assertNotIn("term", self.owners)

    def test_definition_shapes_outside_owner_are_flagged(self):
        text = ("**MCP** — a protocol\n- **Sandbox**: a box\n**Turn:** one step\n"
                "**Agent loop** is the cycle\n**Model Context Protocol (MCP)** - x\n")
        hits = ka.outside_definitions({"docs/z.md": text}, self.owners)
        self.assertEqual([(h[1], h[2]) for h in hits],
                         [(1, "MCP"), (2, "Sandbox"), (4, "Agent loop"), (5, "MCP")])

    def test_owner_mentions_longer_bold_text_and_code_are_not_flagged(self):
        docs = {"docs/x/o.md": "**MCP** — the owner",
                "docs/z.md": "**MCP server**: x\nUses **MCP**: y\n**MCP** servers\n```\n**MCP**: c\n```"}
        self.assertEqual(ka.outside_definitions(docs, self.owners), [])


    def test_single_word_fragments_of_a_comma_list_are_not_terms(self):
        rows = ("| Term | Expansion | Owner |\n|---|---|---|\n"
                "| Semantic, IPC, Agent identity, resume | — | [o](o.md) |\n| Sandbox | — | [s](s.md) |\n")
        self.assertEqual(set(ka.glossary_owners(rows)), {"ipc", "agent identity", "sandbox"})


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


    def test_nested_parentheses_keep_the_read_date(self):
        docs = {"docs/a.md": "5 stars (vendor page (docs), read 2025-01-01)\n\n1) x :( 6 stars (read 2025-01-02)"}
        self.assertEqual([h[2] for h in ka.stale_reads(docs, TODAY, 90)], ["2025-01-01", "2025-01-02"])
        self.assertEqual(ka.unmarked_figures(docs), [])

    def test_checked_dates_a_figure_and_goes_stale(self):
        docs = {"docs/a.md": "5 stars (checked 2025-01-01)"}
        self.assertEqual(ka.unmarked_figures(docs), [])
        self.assertEqual(ka.stale_reads(docs, TODAY, 90), [("docs/a.md", 1, "2025-01-01")])

    def test_table_lead_in_dates_every_row_of_that_table_only(self):
        text = ("Counts (read 2026-06-01):\n\n| a | 5 stars |\n|---|---|\n| b | 6 stars |\n\n"
                "| c | 7 stars |\n\nplain 8 stars\n\nOld (read 2026-06-01).\n\nbetween\n\n| d | 9 stars |")
        self.assertEqual([h[2] for h in ka.unmarked_figures({"docs/a.md": text})],
                         ["7 stars", "8 stars", "9 stars"])

    def test_a_dated_row_is_not_the_lead_in_of_the_next_table(self):
        docs = {"docs/a.md": "| a | $5 (read 2026-06-01) |\n\n| b | $6 |"}
        self.assertEqual(ka.unmarked_figures(docs), [("docs/a.md", 3, "$6")])

    def test_figures_after_reassess_colon_in_the_same_cell_are_thresholds(self):
        text = ("| a | 21 stars. Reassess: 1,000 stars, or a user | 30 stars |\n\n"
                "We reassess it at 40 stars")
        self.assertEqual([h[2] for h in ka.unmarked_figures({"docs/a.md": text})],
                         ["21 stars", "30 stars", "40 stars"])


class DeadLinkTest(unittest.TestCase):
    def test_only_missing_relative_targets(self):
        text = ("[a](ok.md#x) [b](gone.md) [c](https://e.com/x.md) [d](mailto:a) [e](#h)\n"
                "[f](../s/run.js) `[g](code.md)` [h](/abs.md)\n```\n[i](fenced.md)\n```\n[r]: ref-gone.md\n[`y`](gone2.md)")
        hits = ka.dead_links({".claude/k/SKILL.md": text}, {".claude/k/ok.md"}.__contains__)
        self.assertEqual([(h[1], h[2]) for h in hits],
                         [(1, "gone.md"), (2, "../s/run.js"), (6, "ref-gone.md"), (7, "gone2.md")])


    def test_links_after_a_longer_fence_and_images_are_checked(self):
        text = ("````\n```\n[a](in-code.md)\n````\n[b](after.md)\n![c](img.png)\n"
                "[![d](badge.svg)](linked.md)\n`<!--` [e](e.md) -->")
        hits = ka.dead_links({".claude/s.md": text}, lambda _: False)
        self.assertEqual(sorted((h[1], h[2]) for h in hits),
                         [(5, "after.md"), (6, "img.png"), (7, "badge.svg"), (7, "linked.md"), (8, "e.md")])

    def test_target_outside_the_repo_is_dead_even_if_it_exists(self):
        hits = ka.dead_links({".claude/s.md": "[a](../../x.md) [b](../..) [c](../ok.md)"}, lambda _: True)
        self.assertEqual([h[2] for h in hits], ["../../x.md", "../.."])


class CliTest(unittest.TestCase):
    def command(self, root, *args):
        return [sys.executable, str(SCRIPTS / "kb-audit.py"), "--root", str(root), *args]

    def run_cli(self, root, *args, **env):
        return subprocess.run(self.command(root, *args), capture_output=True, text=True, check=False,
                              env={**os.environ, **env})

    def make_repo(self, tmp, files):
        root = Path(tmp)
        for name, text in files.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        subprocess.run(["git", "-C", str(root), "add", "."], check=True)
        return root

    def test_every_check_is_wired_and_flags_change_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_repo(tmp, {
                "docs/glossary.md": GLOSSARY,
                "docs/a.md": f"{words(40)}\n\n**MCP**: again\n",
                "docs/b.md": f"{words(40)}\n\nx (read 2026-01-01)\n\n7 stars\n\n{words(30, 'z')}\n",
                ".claude/s.md": "[b](gone.md)\n",
            })
            out = self.run_cli(root, "--today", "2026-06-30", "--max-words", "60")
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertIn("Summary: 1 near-duplicate pairs, 1 outside definitions, 1 overlong docs, "
                          "1 stale reads, 1 undated figures, 1 dead links", out.stdout)
            for line in ("docs/a.md:1 ~ docs/b.md:1", "docs/a.md:3 defines MCP", "docs/b.md: 75 words"):
                self.assertIn(line, out.stdout)
            flags = self.run_cli(root, "--today", "2026-06-30", "--max-age-days", "999", "--min-words", "41")
            self.assertIn("Summary: 0 near-duplicate pairs, 1 outside definitions, 0 overlong docs, "
                          "0 stale reads", flags.stdout)

    def test_unencodable_report_is_exit_2_without_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_repo(tmp, {"docs/glossary.md": GLOSSARY, "docs/a.md": "12k\u2605\n"})
            out = self.run_cli(root, PYTHONIOENCODING="ascii")
            self.assertEqual(out.returncode, 2, out.stderr)
            self.assertNotIn("Traceback", out.stderr)
            self.assertIn("UnicodeEncodeError", out.stderr)

    def test_closed_pipe_is_quiet_exit_0(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.make_repo(tmp, {"docs/glossary.md": GLOSSARY})
            read_end, write_end = os.pipe()
            os.close(read_end)
            try:
                out = subprocess.run(self.command(root), stdout=write_end, stderr=subprocess.PIPE,
                                     text=True, check=False)
            finally:
                os.close(write_end)
            self.assertEqual((out.returncode, out.stderr), (0, ""))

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
