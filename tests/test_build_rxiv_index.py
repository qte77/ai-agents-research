"""Tests for build-rxiv-index: MD012-clean rendering, fenced-extract recovery, monthly files.

The script filename is hyphenated (not a valid module name), so it is loaded via
importlib rather than imported. Run: python3 -m unittest discover -s tests
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

_SCRIPT = (
    Path(__file__).resolve().parents[1] / ".github" / "scripts" / "build-rxiv-index.py"
)
_spec = importlib.util.spec_from_file_location("build_rxiv_index", _SCRIPT)
build_rxiv_index = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_rxiv_index)


def _record(extracted, title="Some Paper", doi="2601.00001", year=2026, week=22):
    return {
        "title": title,
        "doi": doi,
        "extracted": extracted,
        "server": "arxiv",
        "year": year,
        "week": week,
    }


class RenderBlankLineTests(unittest.TestCase):
    def test_no_double_blank_after_empty_extracted(self):
        # A paper with no summary/methods/findings followed by another record must
        # not leave two blank lines between their headings (markdownlint MD012). #274.
        recs = [
            _record({}, title="Empty", doi="2601.00001"),
            _record({"summary": "x"}, title="Full", doi="2601.00002"),
        ]
        out = build_rxiv_index.render_month("2026-05", recs)
        self.assertNotIn("\n\n\n", out)

    def test_content_preserved(self):
        # The fix must not drop real content or headings.
        out = build_rxiv_index.render_month("2026-05", [_record({"summary": "abc"})])
        self.assertIn("- summary: abc", out)
        self.assertIn("### [Some Paper](https://arxiv.org/abs/2601.00001)", out)


class DoiLinkTests(unittest.TestCase):
    """Only an arXiv id becomes a link; anything else renders as a plain heading (N512)."""

    def test_arxiv_id_with_version_is_linked(self):
        out = build_rxiv_index.render_month("2026-05", [_record({}, doi="2601.00001v2")])
        self.assertIn("### [Some Paper](https://arxiv.org/abs/2601.00001v2)", out)

    def test_other_values_are_not_linked(self):
        for doi in ("javascript:alert(1)", "2601.00001)(x", "10.1145/3597503", "../../x", "2601.1"):
            with self.subTest(doi=doi):
                out = build_rxiv_index.render_month("2026-05", [_record({}, doi=doi)])
                self.assertNotIn("arxiv.org/abs", out)
                self.assertIn("### Some Paper", out)


class RiskyTextTests(unittest.TestCase):
    """Only paper text that holds markup becomes a code span; clean text is unchanged (N512)."""

    def test_risky_fields_are_neutralised(self):
        ex = {"summary": "ping @user, Fixes #1", "methods": ["ok", "[a](//e.example)"],
              "key_findings": ["fine", "<img src=x>"]}
        out = build_rxiv_index.render_month("2026-05", [_record(ex, title="<b>T</b>")])
        self.assertIn("### [`bT/b`](https://arxiv.org/abs/2601.00001)", out)
        self.assertIn("- summary: `ping @user, Fixes #1`", out)
        self.assertIn("- methods: ok, `[a](//e.example)`", out)
        self.assertIn("- findings: fine; `img src=x`", out)
        self.assertNotIn("<img", out)
        self.assertNotIn("<b>", out)

    def test_clean_fields_are_unchanged(self):
        ex = {"summary": "Agents reach 85% (e.g., GPT-4).", "methods": ["RL", "C# code"], "key_findings": ["a 50/50 split", "Pass@1 of 84%"]}
        out = build_rxiv_index.render_month("2026-05", [_record(ex, title="A | B")])
        self.assertIn("### [A \\| B](https://arxiv.org/abs/2601.00001)", out)
        self.assertIn("- summary: Agents reach 85% (e.g., GPT-4).", out)
        self.assertIn("- methods: RL, C# code", out)
        self.assertIn("- findings: a 50/50 split; Pass@1 of 84%", out)

    def test_line_breaks_cannot_start_new_blocks(self):
        ex = {"summary": "x\n\n---\n| a | b |", "methods": ["m\r# h"]}
        out = build_rxiv_index.render_month("2026-05", [_record(ex, title="Foo\n\n# Fake H1")])
        self.assertIn("### [Foo # Fake H1](https://arxiv.org/abs/2601.00001)", out)
        self.assertIn("- summary: x --- | a | b |", out)
        self.assertIn("- methods: m # h", out)
        self.assertNotIn("\n# Fake", out)

    def test_fields_with_nothing_left_are_dropped(self):
        ex = {"summary": "``", "methods": ["ok", "``"], "key_findings": ["` `"]}
        out = build_rxiv_index.render_month("2026-05", [_record(ex, title="``")])
        self.assertIn("### [(no title)](https://arxiv.org/abs/2601.00001)", out)
        self.assertNotIn("- summary:", out)
        self.assertIn("- methods: ok\n", out)
        self.assertNotIn("- findings:", out)


class RecoverFencedExtractTests(unittest.TestCase):
    """Since W26 the extraction model wraps its JSON in ```json fences; the action's
    parser then stores the reply under `_raw` with empty fields. The index recovers it."""

    def test_recovers_fields_from_fenced_raw(self):
        raw = '```json\n{"summary": "S", "methods": ["m1"], "key_findings": ["f1"]}\n```'
        ex = build_rxiv_index.recover_extracted({"summary": "", "methods": [], "_raw": raw})
        self.assertEqual(ex["summary"], "S")
        self.assertEqual(ex["methods"], ["m1"])
        self.assertEqual(ex["key_findings"], ["f1"])

    def test_keeps_parsed_fields_untouched(self):
        ex = {"summary": "already", "_raw": '```json\n{"summary": "other"}\n```'}
        self.assertEqual(build_rxiv_index.recover_extracted(ex)["summary"], "already")

    def test_truncated_raw_stays_empty(self):
        ex = {"summary": "", "_raw": '```json\n{"summary": "cut off'}
        self.assertEqual(build_rxiv_index.recover_extracted(ex)["summary"], "")

    def test_raw_newline_inside_string_tolerated(self):
        ex = {"summary": "", "_raw": '```json\n{"summary": "line one\nline two"}\n```'}
        self.assertEqual(build_rxiv_index.recover_extracted(ex)["summary"], "line one\nline two")

    def test_non_dict_json_ignored(self):
        ex = {"summary": "", "_raw": "```json\n[1, 2]\n```"}
        self.assertEqual(build_rxiv_index.recover_extracted(ex)["summary"], "")


class MonthlyFilesTests(unittest.TestCase):
    """Plan 0021 N161: one file per month plus a short index, so no single file grows weekly."""

    def test_month_follows_the_iso_weeks_thursday(self):
        # Reason: a week belongs to the month holding its Thursday, as ISO weeks do with years.
        self.assertEqual(build_rxiv_index.month_key(_record({}, year=2026, week=48)), "2026-11")
        self.assertEqual(build_rxiv_index.month_key(_record({}, year=2026, week=44)), "2026-10")  # Mon 10-26, Thu 10-29
        self.assertEqual(build_rxiv_index.month_key(_record({}, year=2026, week=40)), "2026-10")  # Mon 09-28, Thu 10-01
        self.assertEqual(build_rxiv_index.month_key(_record({}, year=0, week=0)), "unsorted")
        # A file name with an impossible ISO week must not crash the weekly run.
        self.assertEqual(build_rxiv_index.month_key(_record({}, year=2026, week=0)), "unsorted")
        self.assertEqual(build_rxiv_index.month_key(_record({}, year=2027, week=53)), "unsorted")

    def _write(self, records, week_count=3):
        d = Path(tempfile.mkdtemp())
        out = d / "research" / "rxiv-agentic-papers.md"
        build_rxiv_index.write_outputs(records, week_count, out)
        return out, out.parent / "rxiv-agentic-papers"

    def test_each_month_gets_its_own_file_and_the_index_links_them_newest_first(self):
        recs = [_record({"summary": "a"}, title="Nov", doi="2611.00001", week=48),
                _record({"summary": "b"}, title="Oct", doi="2610.00001", week=41),
                _record({"summary": "c"}, title="Oct2", doi="2610.00002", week=42)]
        out, months = self._write(recs)
        self.assertEqual(sorted(p.name for p in months.iterdir()), ["2026-10.md", "2026-11.md"])
        index = out.read_text(encoding="utf-8")
        self.assertIn("3 unique papers across 3 evaluated week(s)", index)
        self.assertIn("2026-11.md): 1 paper, week W48", index)
        self.assertIn("2026-10.md): 2 papers, weeks W41–W42", index)
        self.assertLess(index.index("rxiv-agentic-papers/2026-11.md"), index.index("rxiv-agentic-papers/2026-10.md"))
        self.assertNotIn("### ", index)  # entries live in the month files only
        oct_ = (months / "2026-10.md").read_text(encoding="utf-8")
        self.assertIn("## 2026 W42 (arxiv)", oct_)
        self.assertLess(oct_.index("W42"), oct_.index("W41"))
        self.assertNotIn("2611.00001", oct_)
        self.assertIn("../rxiv-agentic-papers.md", oct_)  # back link to the index

    def test_entries_are_the_same_as_one_file_would_hold(self):
        recs = [_record({"summary": f"s{i}", "methods": ["m"]}, title=f"P{i}", doi=f"26{i:02d}.0000{i}",
                        week=w) for i, w in enumerate((48, 47, 45, 40, 36, 31, 27, 22), start=1)]
        _, months = self._write(recs, 8)
        text = "".join(p.read_text(encoding="utf-8") for p in sorted(months.iterdir()))
        for r in recs:
            self.assertEqual(text.count(f"](https://arxiv.org/abs/{r['doi']})"), 1, r["doi"])
            self.assertIn(f"- summary: {r['extracted']['summary']}", text)

    def test_stale_month_files_are_removed(self):
        out, months = self._write([_record({}, week=48)])
        (months / "2026-01.md").write_text("old", encoding="utf-8")
        build_rxiv_index.write_outputs([_record({}, week=48)], 1, out)
        self.assertEqual([p.name for p in months.iterdir()], ["2026-11.md"])

    def test_outputs_have_no_double_blank_lines(self):
        out, months = self._write([_record({}, title="E", doi="2601.00001"), _record({"summary": "x"})])
        for p in [out, *months.iterdir()]:
            self.assertNotIn("\n\n\n", p.read_text(encoding="utf-8"), p.name)


if __name__ == "__main__":
    unittest.main()
