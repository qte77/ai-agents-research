"""Unit tests for lib/gh_trending.py (query building, state, gains, report).

Run: python3 -m unittest discover -s tests
"""
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import gh_trending as gt  # noqa: E402

TODAY = date(2026, 12, 7)


def item(name, stars, desc="d", created="2026-12-05T00:00:00Z", fork=False, archived=False, lang="Python"):
    return {
        "full_name": name,
        "stargazers_count": stars,
        "description": desc,
        "created_at": created,
        "fork": fork,
        "archived": archived,
        "language": lang,
    }


class BuildQueriesTests(unittest.TestCase):
    def test_new_and_rising_query_per_topic(self):
        qs = gt.build_queries(TODAY, ["llm", "mcp-server"])
        self.assertEqual(len(qs), 4)
        self.assertIn(("new", "topic:llm", "topic:llm created:>=2026-11-30"), qs)
        self.assertIn(("rising", "topic:mcp-server", "topic:mcp-server created:>=2026-06-10 pushed:>=2026-11-07"), qs)

    def test_queries_stay_under_search_length_limit(self):
        for _, _, q in gt.build_queries(TODAY, gt.TOPICS, gt.KEYWORDS):
            self.assertLess(len(q), 256)

    def test_keyword_sources_match_name_or_description(self):
        # Reason: repos without topics (e.g. one described as an "Agent skill") never match topic:.
        qs = gt.build_queries(TODAY, [], ["agent"])
        self.assertEqual(qs, [
            ("new", "agent in:name,description", "agent in:name,description created:>=2026-11-30"),
            ("rising", "agent in:name,description",
             "agent in:name,description created:>=2026-06-10 pushed:>=2026-11-07"),
        ])

    def test_topic_source_is_labelled_with_its_qualifier(self):
        self.assertEqual(gt.build_queries(TODAY, ["llm"])[0][1], "topic:llm")

    def test_default_sources_leave_headroom_under_the_search_rate_limit(self):
        # Reason: authenticated search allows 30 requests a minute and the run fires them back to back.
        self.assertLessEqual(len(gt.build_queries(TODAY, gt.TOPICS, gt.KEYWORDS)), 20)


class FullNameTests(unittest.TestCase):
    def test_accepts_owner_repo(self):
        self.assertTrue(gt.is_safe_full_name("hydro-project/infinity"))
        self.assertTrue(gt.is_safe_full_name("a.b_c/d-e.f"))

    def test_rejects_markup_and_traversal(self):
        for bad in ["a/b/c", "a b/c", "a/<img>", "a/b)", "../x", "a/[x](y)", "", "a/"]:
            self.assertFalse(gt.is_safe_full_name(bad), bad)


class CleanDescriptionTests(unittest.TestCase):
    def test_wraps_in_code_span_to_neutralise_mentions_and_refs(self):
        self.assertEqual(gt.clean_description("ping @org see #12"), "`ping @org see #12`")

    def test_strips_backticks_pipes_newlines_and_html(self):
        out = gt.clean_description("a`b|c\nd <b>x</b>")
        self.assertEqual(out, "`ab/c d bx/b`")

    def test_truncates(self):
        out = gt.clean_description("x" * 500, max_len=20)
        self.assertEqual(out, "`" + "x" * 19 + "…`")

    def test_empty_or_none(self):
        self.assertEqual(gt.clean_description(None), "")
        self.assertEqual(gt.clean_description("  `` "), "")


class MergeItemsTests(unittest.TestCase):
    def test_dedupes_and_drops_forks_archived_and_unsafe_names(self):
        merged = gt.merge_items([
            [item("a/one", 10), item("a/fork", 99, fork=True)],
            [item("a/one", 12), item("a/old", 50, archived=True), item("bad name/x", 70)],
        ])
        self.assertEqual(sorted(merged), ["a/one"])
        self.assertEqual(merged["a/one"]["stargazers_count"], 12)


class StateTests(unittest.TestCase):
    def test_roundtrip_through_issue_body(self):
        body = "# report\n\n" + gt.encode_state(TODAY, {"a/b": 5, "c/d": 7})
        state = gt.decode_state(body)
        self.assertEqual(state["date"], "2026-12-07")
        self.assertEqual(state["stars"], {"a/b": 5, "c/d": 7})

    def test_missing_or_corrupt_state_is_none(self):
        self.assertIsNone(gt.decode_state(""))
        self.assertIsNone(gt.decode_state("<!-- gh-trending-state: {not json} -->"))
        self.assertIsNone(gt.decode_state('<!-- gh-trending-state: {"date": "x", "stars": []} -->'))

    def test_state_drops_unsafe_names(self):
        body = '<!-- gh-trending-state: {"date": "2026-12-01", "stars": {"a/b": 1, "x y/z": 2, "c/d": "9"}} -->'
        self.assertEqual(gt.decode_state(body)["stars"], {"a/b": 1})

    def test_a_full_run_of_1000_repos_is_kept_whole(self):
        stars = {f"owner-{i}/repo-name-{i}": i for i in range(1000)}  # live names average under 30 chars
        kept = gt.decode_state(gt.encode_state(TODAY, stars))["stars"]
        self.assertEqual(len(kept), 1000)

    def test_long_names_are_trimmed_from_the_least_starred_to_fit(self):
        stars = {f"{'o' * 39}{i}/{'r' * 95}{i:04d}": i for i in range(1000)}
        encoded = gt.encode_state(TODAY, stars)
        self.assertLessEqual(len(encoded), gt.STATE_MAX_CHARS)
        kept = gt.decode_state(encoded)["stars"]
        self.assertLess(len(kept), 1000)
        self.assertEqual(min(kept.values()), 1000 - len(kept))  # least-starred dropped first

    def test_worst_case_report_plus_state_fits_an_issue_body(self):
        new = [item(f"{'o' * 39}/{'r' * 100}{i}", 10**6, desc="d" * 400, lang="l" * 50) for i in range(50)]
        cur = {it["full_name"]: it for it in new}
        gains = [(it["full_name"], 10**6) for it in new]
        warnings = ["incomplete results for `topic:claude-code` (rising)"] * 20
        labels = {label for _, label, _ in gt.build_queries(TODAY, gt.TOPICS, gt.KEYWORDS)}
        report = gt.render_report(TODAY, new, gains, cur, "2026-11-30", warnings, entry_bars={s: 10**6 for s in labels})
        stars = {f"{'o' * 39}{i}/{'r' * 95}{i:04d}": i for i in range(2000)}
        budget = min(gt.STATE_MAX_CHARS, gt.ISSUE_BODY_LIMIT - len(report) - 1024)  # as the script does
        body = report + "\n" + gt.encode_state(TODAY, stars, budget) + "\n"
        self.assertLess(len(body), gt.ISSUE_BODY_LIMIT)

    def test_encoded_state_cannot_close_the_comment_early(self):
        encoded = gt.encode_state(TODAY, {"a/b": 1})
        self.assertEqual(encoded.count("-->"), 1)


class GainsTests(unittest.TestCase):
    def test_gain_only_for_repos_with_a_baseline(self):
        gains = gt.compute_gains({"a/b": 150, "c/d": 40, "new/one": 900}, {"a/b": 100, "c/d": 45})
        self.assertEqual(gains, [("a/b", 50)])

    def test_sorted_by_gain_then_name(self):
        gains = gt.compute_gains({"z/z": 20, "a/a": 20, "m/m": 50}, {"z/z": 10, "a/a": 10, "m/m": 10})
        self.assertEqual(gains, [("m/m", 40), ("a/a", 10), ("z/z", 10)])


class RenderReportTests(unittest.TestCase):
    def setUp(self):
        self.new = [item("n/one", 300, desc="hi @you"), item("n/two", 900)]
        self.cur = {"r/up": item("r/up", 5000, created="2026-09-01T00:00:00Z")}

    def test_sections_baseline_date_and_safe_links(self):
        out = gt.render_report(TODAY, self.new, [("r/up", 1200)], self.cur, "2026-11-30", [])
        self.assertIn("since 2026-11-30", out)
        self.assertIn("[n/two](https://github.com/n/two)", out)
        self.assertLess(out.index("n/two"), out.index("n/one"))  # by stars
        self.assertIn("`hi @you`", out)
        self.assertIn("+1200", out)

    def test_first_run_says_no_baseline(self):
        out = gt.render_report(TODAY, self.new, [], self.cur, None, [])
        self.assertIn("No baseline yet", out)

    def test_warnings_are_listed(self):
        out = gt.render_report(TODAY, self.new, [], self.cur, None, ["incomplete results for topic:llm (new)"])
        self.assertIn("incomplete results for topic:llm (new)", out)

    def test_entry_bars_are_reported(self):
        bars = {"topic:llm": 1222, "mcp in:name,description": 370}
        out = gt.render_report(TODAY, self.new, [], self.cur, None, [], entry_bars=bars)
        self.assertIn("`mcp in:name,description` 370, `topic:llm` 1222", out)

    def test_intro_lists_topic_and_keyword_sources(self):
        out = gt.render_report(TODAY, self.new, [], self.cur, None, [])
        self.assertIn("`topic:claude-code`", out.splitlines()[0])
        self.assertIn("`agent in:name,description`", out.splitlines()[0])

    def test_respects_top_n(self):
        many = [item(f"o/r{i}", i) for i in range(100)]
        out = gt.render_report(TODAY, many, [], {}, None, [], top_n=10)
        self.assertEqual(out.count("](https://github.com/o/"), 10)

    @staticmethod
    def _section(out, heading):
        start = out.index(heading)
        nxt = out.find("\n## ", start + 1)
        return out[start:] if nxt == -1 else out[start:nxt]

    def test_capped_tables_say_how_many_rows_were_left_out(self):
        new = [item(f"n/r{i}", i) for i in range(5)]
        gains = [(f"g/r{i}", 10 - i) for i in range(4)]
        out = gt.render_report(TODAY, new, gains, {}, "2026-11-30", [], top_n=2)
        self.assertIn("Showing 2 of 5; the other 3 are left out.", self._section(out, "## New this week"))
        self.assertIn("Showing 2 of 4; the other 2 are left out.", self._section(out, "## Rising"))

    def test_tables_exactly_at_the_cap_carry_no_note(self):
        new = [item(f"n/r{i}", i) for i in range(2)]
        gains = [(f"g/r{i}", 10 - i) for i in range(2)]
        out = gt.render_report(TODAY, new, gains, {}, "2026-11-30", [], top_n=2)
        self.assertNotIn("Showing", out)


if __name__ == "__main__":
    unittest.main()


class ReviewHardeningTests(unittest.TestCase):
    """Edge cases from the tier-3 review of the first version."""

    def test_names_with_dot_segments_or_trailing_newline_are_unsafe(self):
        for name in ["a/b\n", "./x", "a/.", "../x", "a/.."]:
            self.assertFalse(gt.is_safe_full_name(name), name)
        self.assertTrue(gt.is_safe_full_name("a.b/c.d"))

    def test_control_and_format_characters_are_dropped(self):
        self.assertEqual(gt.clean_description("ab\u202ecd\u200b\x00e\x08f"), "`abcdef`")

    def test_non_string_description_is_empty(self):
        self.assertEqual(gt.clean_description(42), "")

    def test_negative_counts_in_state_are_dropped(self):
        body = '<!-- gh-trending-state: {"date":"2026-11-30","stars":{"a/b":-100,"c/d":5}} -->'
        self.assertEqual(gt.decode_state(body)["stars"], {"c/d": 5})

    def test_deeply_nested_state_is_rejected_not_raised(self):
        body = "<!-- gh-trending-state: {" + '"a":[' * 5000 + "]" * 5000 + "} -->"
        self.assertIsNone(gt.decode_state(body))

    def test_items_without_an_int_star_count_are_dropped(self):
        bad = {"full_name": "x/y", "stargazers_count": None}
        self.assertEqual(list(gt.merge_items([[bad, item("a/b", 3)]])), ["a/b"])


class NextBaselineTests(unittest.TestCase):
    def test_first_run_stores_current_counts(self):
        self.assertEqual(gt.next_baseline(TODAY, None, {"a/b": 3}), (TODAY, {"a/b": 3}))

    def test_a_week_old_baseline_is_replaced(self):
        prev = {"date": "2026-11-30", "stars": {"a/b": 1}}
        self.assertEqual(gt.next_baseline(TODAY, prev, {"a/b": 3}), (TODAY, {"a/b": 3}))

    def test_a_rerun_within_the_week_keeps_the_older_baseline(self):
        prev = {"date": "2026-12-05", "stars": {"a/b": 1}}
        self.assertEqual(gt.next_baseline(TODAY, prev, {"a/b": 3}), (date(2026, 12, 5), {"a/b": 1}))


class MainTests(unittest.TestCase):
    """Run the CLI's main() with the search call stubbed out."""

    def setUp(self):
        import importlib.util
        import tempfile

        path = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "gh-trending-monitor.py"
        spec = importlib.util.spec_from_file_location("gh_trending_monitor", path)
        self.mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.mod)
        self.tmp = Path(tempfile.mkdtemp())
        self.prev = self.tmp / "prev.md"
        self.report = self.tmp / "report.md"
        self.prev.write_text("", encoding="utf-8")

    def run_main(self, search):
        from unittest import mock

        argv = ["x", "--prev-body", str(self.prev), "--report", str(self.report)]
        with mock.patch.object(self.mod, "search", search), mock.patch.object(sys, "argv", argv), \
                mock.patch.dict("os.environ", {"GH_TOKEN": "t"}), mock.patch("sys.stdout"), mock.patch("sys.stderr"):
            try:
                return self.mod.run()
            except SystemExit as exc:
                return exc.code

    def test_first_run_writes_report_and_state_and_exits_1(self):
        code = self.run_main(lambda q, t: {"items": [item("a/b", 10)]})
        self.assertEqual(code, 1)
        body = self.report.read_text(encoding="utf-8")
        self.assertIn("No baseline yet", body)
        self.assertEqual(gt.decode_state(body)["stars"], {"a/b": 10})

    def test_all_queries_empty_exits_2(self):
        self.assertEqual(self.run_main(lambda q, t: {"items": []}), 2)

    def test_unexpected_exception_exits_2_not_1(self):
        def boom(q, t):
            raise RuntimeError("bug")

        self.assertEqual(self.run_main(boom), 2)

    def test_every_default_source_is_searched_and_warnings_name_the_source(self):
        seen = []

        def search(q, t):
            seen.append(q)
            return {"items": [] if q.startswith("mcp in:name,description") else [item("a/b", 10)]}

        self.assertEqual(self.run_main(search), 1)
        self.assertEqual(len(seen), len(gt.build_queries(TODAY, gt.TOPICS, gt.KEYWORDS)))
        self.assertIn("no results for `mcp in:name,description` (new)", self.report.read_text(encoding="utf-8"))

    def test_a_truncated_baseline_is_reported(self):
        counter = iter(range(10**6))

        def search(q, t):
            return {"items": [item(f"{'o' * 39}/{'r' * 90}{next(counter)}", 5) for _ in range(100)]}

        self.assertEqual(self.run_main(search), 1)
        body = self.report.read_text(encoding="utf-8")
        kept = len(gt.decode_state(body)["stars"])
        self.assertLess(kept, 1800)
        self.assertIn(f"baseline holds {kept} of 1800 repos", body)

    def test_empty_rising_topic_warns_about_next_baseline(self):
        code = self.run_main(lambda q, t: {"items": [] if "topic:llm " in q and "pushed" in q else [item("a/b", 10)]})
        self.assertEqual(code, 1)
        self.assertIn("next run", self.report.read_text(encoding="utf-8"))
