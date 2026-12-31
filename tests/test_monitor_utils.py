"""Unit tests for the shared monitor lib (.github/scripts/lib/monitor_utils.py).

Tests the module's pure logic only (the hyphenated entry scripts are thin IO
wrappers and are not imported here). Stdlib `unittest`, no deps.

Run: python3 -m unittest discover -s tests
"""
import contextlib
import io
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts" / "lib"))

import monitor_utils as mu  # noqa: E402


class ExtractKeywordsTests(unittest.TestCase):
    def test_lowercases_and_filters_short(self):
        kw = mu.extract_keywords("Hello Foo subagent x ab")
        self.assertIn("hello", kw)
        self.assertIn("subagent", kw)
        self.assertNotIn("foo", kw)  # 3 chars < min_len 4
        self.assertNotIn("ab", kw)

    def test_keeps_slash_hyphen_tokens(self):
        self.assertIn("a/b-c", mu.extract_keywords("token a/b-c here"))


class IsCoveredTests(unittest.TestCase):
    def test_covered_when_overlap_exceeds_threshold(self):
        docs = {"subagent", "orchestration", "spawning"}
        entry = {"name": "Subagent orchestration", "description": "spawning"}
        self.assertTrue(mu.is_covered(entry, docs))

    def test_uncovered_when_below_threshold(self):
        docs = {"unrelated", "words"}
        entry = {"name": "Subagent orchestration spawning", "description": ""}
        self.assertFalse(mu.is_covered(entry, docs))

    def test_empty_keywords_treated_as_covered(self):
        # Only noise words -> no meaningful keywords -> covered (skip).
        self.assertTrue(mu.is_covered({"name": "claude code", "description": ""}, set()))


class EntryFingerprintTests(unittest.TestCase):
    def test_stable_and_16_hex(self):
        fp = mu.entry_fingerprint({"name": "X", "url": "http://a"})
        self.assertEqual(len(fp), 16)
        self.assertEqual(fp, mu.entry_fingerprint({"name": "x", "url": "HTTP://A"}))  # case-insensitive

    def test_distinct_entries_differ(self):
        self.assertNotEqual(
            mu.entry_fingerprint({"name": "A", "url": "u"}),
            mu.entry_fingerprint({"name": "B", "url": "u"}),
        )


class NeutraliseCellTests(unittest.TestCase):
    """Third-party text in a table cell must not ping, link, close issues or render HTML (N512)."""

    CASES = [
        ("@user ping", "`@user ping`"),
        ("#1", "`#1`"),
        ("Fixes #1", "`Fixes #1`"),
        ("owner/repo#12", "`owner/repo#12`"),
        ("[x](javascript:alert(1))", "`[x](javascript:alert(1))`"),
        ("![i](https://e.example/p.png)", "`![i](https://e.example/p.png)`"),
        ("<img src=x onerror=y>", "`img src=x onerror=y`"),
        ("//evil.example/x", "`//evil.example/x`"),
        ("a`b", "`ab`"),
        ("a|b", "`a/b`"),
        ("a\n\tb", "`a b`"),
        ("ab\u202ecd\u200b\x00e", "`abcde`"),
    ]

    def test_table_of_inputs(self):
        for raw, expected in self.CASES:
            with self.subTest(raw=raw):
                self.assertEqual(mu.neutralise_cell(raw, 80), expected)

    def test_code_span_cannot_be_closed_early(self):
        out = mu.neutralise_cell("x` @user <b>hi</b> `y", 80)
        self.assertEqual(out.count("`"), 2)
        self.assertTrue(out.startswith("`") and out.endswith("`"))

    def test_over_length_is_clipped_with_an_ellipsis(self):
        out = mu.neutralise_cell("x" * 500, 20)
        self.assertEqual(out, "`" + "x" * 19 + "…`")

    def test_empty_or_non_text_gives_an_empty_cell(self):
        for raw in (None, "", "   ", " `` ", 42):
            with self.subTest(raw=raw):
                self.assertEqual(mu.neutralise_cell(raw, 20), "")


class HasMarkupTests(unittest.TestCase):
    def test_risky_text_is_flagged(self):
        for raw in ("@user", "see #1", "Fixes #12", "<b>x</b>", "x</p>", "(@user)", "a`b", "[x](y)", "[x][1]",
                    "https://e.example", "//e.example", "bell\x07", "rtl\u202ex",
                    "code at www.evil.example/x", "contact a.b@lab.example.org", "see owner/repo#12",
                    "GH-12 again", "\u4e2d@user", "caf\u00e9#1"):
            with self.subTest(raw=raw):
                self.assertTrue(mu.has_markup(raw))

    def test_plain_prose_is_not_flagged(self):
        for raw in ("LLM agents (e.g., GPT-4) reach 85% on SWE-bench; see Sec. 3.", "C# and F# code",
                    "a 50/50 split", "user@ host", "[1] cites prior work",
                    "Pass@1 of 84%", "a > b and c < d", "tab\there\nnext", "Acc@0.5 rises",
                    "the www-team page", "", None, 42):
            with self.subTest(raw=raw):
                self.assertFalse(mu.has_markup(raw))


class NeutraliseMarkupTests(unittest.TestCase):
    def test_clean_text_keeps_its_wording_on_one_line(self):
        self.assertEqual(mu.neutralise_markup("Foo\n\n# Fake H1\r\nend.\n", 50), "Foo # Fake H1 end.")

    def test_risky_text_becomes_a_code_span(self):
        self.assertEqual(mu.neutralise_markup("cc @someone,\nsee owner/repo#1", 50), "`cc @someone, see owner/repo#1`")

    def test_text_with_nothing_left_is_empty(self):
        for raw in ("``", "` `", "", None, 3):
            with self.subTest(raw=raw):
                self.assertEqual(mu.neutralise_markup(raw, 50), "")


class CleanTableCellTests(unittest.TestCase):
    def test_drops_urls_and_neutralises_the_rest(self):
        out = mu._clean_table_cell("see https://x.com/y  a|b\nc @u Fixes #2", 60)
        self.assertEqual(out, "`see a/b c @u Fixes #2`")

    def test_clips_without_breaking_the_code_span(self):
        out = mu._clean_table_cell("a|b " * 20, 6)
        self.assertEqual(out, "`a/b a…`")


class StripHtmlNoiseTests(unittest.TestCase):
    def test_strips_script_style_case_and_whitespace_insensitive(self):
        html = "<script>a</script >B<STYLE x>c</STYLE>D<script\n>e</script\t bar>F"
        self.assertEqual(mu.strip_html_noise(html), "BDF")


class LoadJsonlTests(unittest.TestCase):
    def test_reads_skipping_blank_lines(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.jsonl"
            p.write_text('{"a": 1}\n\n  \n{"a": 2}\n', encoding="utf-8")
            self.assertEqual(mu.load_jsonl(p), [{"a": 1}, {"a": 2}])

    def test_missing_file_returns_empty(self):
        self.assertEqual(mu.load_jsonl(Path("/nonexistent/x.jsonl")), [])


class ParseIsoTests(unittest.TestCase):
    def test_parses_trailing_z_as_utc(self):
        self.assertEqual(
            mu.parse_iso("2026-06-18T12:00:00Z"),
            datetime(2026, 6, 18, 12, 0, tzinfo=timezone.utc),
        )

    def test_empty_and_invalid_return_none(self):
        self.assertIsNone(mu.parse_iso(""))
        self.assertIsNone(mu.parse_iso("not-a-date"))


class FatalTests(unittest.TestCase):
    def test_exits_with_code(self):
        with self.assertRaises(SystemExit) as cm:
            mu.fatal("boom", code=2)
        self.assertEqual(cm.exception.code, 2)


class ProcessSourceTests(unittest.TestCase):
    def test_filters_seen_and_covered(self):
        source = {"name": "s", "description": "d"}
        entries = [
            {"name": "Fresh subagent topic", "url": "u1", "description": ""},  # new
            {"name": "Already seen", "url": "u2", "description": ""},          # seen
            {"name": "covered thing", "url": "u3", "description": ""},         # covered
        ]
        seen = {mu.entry_fingerprint(entries[1])}
        doc_keywords = {"covered", "thing"}
        result, fingerprints = mu._process_source(
            source, lambda _s: entries, seen, doc_keywords
        )
        self.assertEqual(result["total"], 3)
        self.assertEqual([e["name"] for e in result["new_entries"]], ["Fresh subagent topic"])
        self.assertEqual(len(fingerprints), 3)

    def test_seen_only_source_skips_keyword_coverage_but_not_seen(self):
        source = {"name": "s", "description": "d", "coverage": "seen-only"}
        entries = [
            {"name": "covered thing", "url": "u3", "description": ""},
            {"name": "Already seen", "url": "u2", "description": ""},
        ]
        seen = {mu.entry_fingerprint(entries[1])}
        result, _ = mu._process_source(source, lambda _s: entries, seen, {"covered", "thing"})
        self.assertEqual([e["name"] for e in result["new_entries"]], ["covered thing"])

    def test_gap_when_no_seen_entry_is_still_listed(self):
        source = {"name": "s", "description": "d", "coverage": "seen-only"}
        old = {"name": "Old item", "url": "u0", "description": ""}
        new = {"name": "New item", "url": "u1", "description": ""}
        seen = {mu.entry_fingerprint(old)}
        gap, _ = mu._process_source(source, lambda _s: [new], seen, set())
        overlap, _ = mu._process_source(source, lambda _s: [old, new], seen, set())
        first_run, _ = mu._process_source(source, lambda _s: [new], set(), set())
        empty, _ = mu._process_source(source, lambda _s: [], seen, set())
        self.assertTrue(gap["gap"])
        self.assertFalse(overlap["gap"])
        self.assertFalse(first_run["gap"])
        self.assertFalse(empty["gap"])

    def test_no_gap_check_for_keyword_filtered_sources(self):
        # Reason: cc-issues-enhancement turns over all 300 entries weekly; a gap
        # warning there would fire on every run (review of #1602).
        source = {"name": "s", "description": "d"}
        old = {"name": "Old item", "url": "u0", "description": ""}
        new = {"name": "New item", "url": "u1", "description": ""}
        result, _ = mu._process_source(source, lambda _s: [new], {mu.entry_fingerprint(old)}, set())
        self.assertFalse(result["gap"])


class BuildReportTests(unittest.TestCase):
    def _result(self, new_entries):
        return {"name": "Src", "description": "desc", "total": len(new_entries), "new_entries": new_entries}

    def test_has_new_and_renders_table(self):
        results = [self._result([{"name": "E1", "heading": "H", "description": "about subagents"}])]
        report, has_new = mu.build_report(results, "My Report", "x.py")
        self.assertTrue(has_new)
        self.assertIn("## My Report", report)
        self.assertIn("### Src", report)
        self.assertIn("| `E1` | `H` | `about subagents` |", report)
        self.assertIn("Total new uncovered entries: **1**", report)
        self.assertIn("_Generated by `.github/scripts/x.py`_", report)

    def test_no_new_content(self):
        _, has_new = mu.build_report([self._result([])], "T", "x.py")
        self.assertFalse(has_new)

    def test_gap_is_named_and_surfaces_the_report(self):
        # Reason: a possible roll-off must reach the report (exit 1), never pass as a quiet clean run.
        result = dict(self._result([]), gap=True)
        report, has_new = mu.build_report([result], "T", "x.py")
        self.assertTrue(has_new)
        self.assertIn("- Warning: no previously seen entry is still listed", report)
        self.assertLess(report.index("- New uncovered: 0"), report.index("- Warning:"))

    def test_truncates_over_30(self):
        entries = [{"name": f"E{i}", "heading": "", "description": ""} for i in range(35)]
        report, _ = mu.build_report([self._result(entries)], "T", "x.py")
        self.assertIn("_... and 5 more entries._", report)

    def test_entry_text_is_neutralised_in_the_table(self):
        entries = [{"name": "@team <b>x</b>", "heading": "Fixes #9", "description": "[a](//e.example)"}]
        report, _ = mu.build_report([self._result(entries)], "T", "x.py")
        self.assertIn("| `@team bx/b` | `Fixes #9` | `[a](//e.example)` |", report)
        self.assertNotIn("<b>", report)

    def test_skipped_source_is_named_with_reason(self):
        skipped = {**self._result([]), "name": "reddit", "skipped": "REDDIT_CLIENT_ID not set"}
        report, has_new = mu.build_report([self._result([]), skipped], "T", "x.py")
        self.assertFalse(has_new)
        self.assertIn("Sources skipped: **1** (reddit)", report)
        self.assertIn("- Skipped: REDDIT_CLIENT_ID not set", report)
        self.assertNotIn("- Entries fetched: 0", report.split("### reddit")[1])

    def test_no_skipped_line_when_all_sources_ran(self):
        report, _ = mu.build_report([self._result([])], "T", "x.py")
        self.assertNotIn("skipped", report.lower())


class RunMonitorSkipTests(unittest.TestCase):
    def test_skipped_source_reported_and_its_state_kept(self):
        def fetch(source):
            if source["name"] == "gated":
                raise mu.SourceSkipped("TOKEN not set")
            return [{"name": "Fresh subagent topic", "url": "u1", "description": ""}]

        sources = [{"name": "open", "description": "d"}, {"name": "gated", "description": "d"}]
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            state_file = Path(tmp) / "state.json"
            mu.save_state(state_file, {"gated": ["keep-me"]})
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm:
                    mu.run_monitor(sources, fetch, docs, state_file, "R", "x.py")
            self.assertEqual(cm.exception.code, 1)  # "open" still found new content
            self.assertIn("Sources skipped: **1** (gated)", out.getvalue())
            self.assertIn("- Skipped: TOKEN not set", out.getvalue())
            self.assertEqual(mu.load_state(state_file)["gated"], ["keep-me"])

    def test_failed_fetch_reported_as_skipped_without_error_text(self):
        def fetch(_source):
            raise OSError("secret-ish detail http://example.invalid")

        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm:
                    mu.run_monitor([{"name": "down", "description": "d"}], fetch, docs,
                                   Path(tmp) / "state.json", "R", "x.py")
            self.assertEqual(cm.exception.code, 2)  # nothing fetched: fail, don't pass as clean
            self.assertIn("- Skipped: fetch failed (OSError)", out.getvalue())
            self.assertNotIn("secret-ish", out.getvalue())

    def _run(self, fetch, state=None):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            state_file = Path(tmp) / "state.json"
            if state:
                mu.save_state(state_file, state)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm:
                    mu.run_monitor([{"name": "s", "description": "d"}], fetch, docs, state_file, "R", "x.py")
            return cm.exception.code

    def test_healthy_run_with_all_entries_already_seen_exits_zero(self):
        entry = {"name": "Fresh subagent topic", "url": "u1", "description": ""}
        seen = {"s": [mu.entry_fingerprint(entry)]}
        self.assertEqual(self._run(lambda _s: [entry], seen), 0)

    def test_all_sources_skipped_fails(self):
        def fetch(_source):
            raise mu.SourceSkipped("TOKEN not set")

        self.assertEqual(self._run(fetch), 2)

    def test_run_with_no_entries_fetched_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "docs"
            docs.mkdir()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as cm:
                    mu.run_monitor([{"name": "empty", "description": "d"}], lambda _s: [], docs,
                                   Path(tmp) / "state.json", "R", "x.py")
            self.assertEqual(cm.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
