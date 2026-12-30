"""Unit tests for lib/issues_watch.py (weekly upstream issues report, plan 0024 N525).

All titles are synthetic. The report goes into a public issue, so the tests pin that
third-party text stays inert: no links, mentions, references, HTML or mail addresses.
"""
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import issues_watch as iw  # noqa: E402

# Reason: built at runtime so no address-shaped literal sits in the repo.
ADDRESS = "@".join(["probe.user", "example.invalid"])


def _issue(number, reactions, title="A title", pr=False):
    item = {"number": number, "title": title, "reactions": {"total_count": reactions}}
    if pr:
        item["pull_request"] = {"url": "x"}
    return item


class BuildQueryTests(unittest.TestCase):
    def test_window_counts_back_from_today(self):
        q = iw.build_query("anthropics/claude-code", date(2026, 12, 29), window_days=8)
        self.assertEqual(q, "repo:anthropics/claude-code is:issue created:>=2026-12-21")

    def test_rejects_unsafe_repo_name(self):
        with self.assertRaises(ValueError):
            iw.build_query("evil/x is:pr", date(2026, 12, 29))


class CleanTitleTests(unittest.TestCase):
    def test_wraps_in_code_span_and_drops_backticks(self):
        out = iw.clean_title("Fix `rm` for @someone in #123")
        self.assertTrue(out.startswith("`") and out.endswith("`"))
        self.assertNotIn("`", out[1:-1])

    def test_redacts_mail_addresses(self):
        out = iw.clean_title(f"Contact {ADDRESS} about this")
        self.assertNotIn("example.invalid", out)
        self.assertIn("[address removed]", out)

    def test_redacts_addresses_split_by_stripped_characters(self):
        local, domain = ADDRESS.split("@")
        for sep in ("\u200b", "`", "<", ">", "\u202e", "\u00ad"):
            for title in (f"{local}{sep}@{domain}", f"{local}@exam{sep}ple.invalid"):
                with self.subTest(sep=repr(sep), title=repr(title)):
                    out = iw.clean_title(f"mail {title} now")
                    self.assertNotIn("example.invalid", out)
                    self.assertNotIn(ADDRESS, out)

    def test_redacts_lookalike_at_signs_and_ignorable_joiners(self):
        local, domain = ADDRESS.split("@")
        for mid in ("\uff20", "\ufe6b", "\u034f@", "@\ufe0f", "\u3164@", "@\u115f"):
            with self.subTest(mid=repr(mid)):
                out = iw.clean_title(f"mail {local}{mid}{domain} now")
                self.assertNotIn("example.invalid", out)

    def test_line_breaks_become_spaces(self):
        self.assertEqual(iw.clean_title("first\nsecond\tthird"), "`first second third`")

    def test_lone_surrogate_is_dropped(self):
        out = iw.clean_title("bad \ud800 title")
        out.encode("utf-8")
        self.assertEqual(out, "`bad title`")

    def test_strips_html_controls_and_newlines(self):
        out = iw.clean_title("<img src=x onerror=alert(1)>Bad\u202e title\nsecond line")
        self.assertNotIn("<", out)
        self.assertNotIn("\u202e", out)
        self.assertNotIn("\n", out)

    def test_caps_length(self):
        out = iw.clean_title("x" * 500, max_len=100)
        self.assertLessEqual(len(out), 102)  # 100 chars plus the two backticks
        self.assertTrue(out.endswith("…`"))

    def test_empty_title_gets_placeholder(self):
        self.assertEqual(iw.clean_title(""), "`(no title)`")
        self.assertEqual(iw.clean_title(None), "`(no title)`")


class IssueRefTests(unittest.TestCase):
    def test_plain_code_span_reference(self):
        self.assertEqual(iw.issue_ref("anthropics/claude-code", 42), "`anthropics/claude-code#42`")

    def test_unsafe_repo_or_number_gives_none(self):
        self.assertIsNone(iw.issue_ref("evil/x](http://a)", 1))
        self.assertIsNone(iw.issue_ref("anthropics/claude-code", "1"))
        self.assertIsNone(iw.issue_ref("anthropics/claude-code", 0))
        self.assertIsNone(iw.issue_ref("anthropics/claude-code", True))


class PickRowsTests(unittest.TestCase):
    def test_drops_pull_requests_sorts_and_caps(self):
        items = [_issue(1, 5), _issue(2, 9), _issue(3, 9), _issue(4, 50, pr=True), _issue(5, 0)]
        rows = iw.pick_rows(items, top_n=3)
        self.assertEqual([r["number"] for r in rows], [3, 2, 1])
        self.assertEqual(rows[0]["reactions"], 9)

    def test_skips_malformed_items(self):
        items = [{"number": "7", "title": "t"}, {"title": "no number"}, "junk", _issue(8, 1)]
        self.assertEqual([r["number"] for r in iw.pick_rows(items)], [8])

    def test_missing_reactions_count_as_zero(self):
        rows = iw.pick_rows([{"number": 9, "title": "t"}])
        self.assertEqual(rows[0]["reactions"], 0)


class RenderReportTests(unittest.TestCase):
    def setUp(self):
        self.results = {
            "anthropics/claude-code": {
                "total": 25,
                "rows": iw.pick_rows(
                    [_issue(n, 30 - n, f"Title {n} @user [x](https://evil.invalid) <b>#9</b>")
                     for n in range(1, 13)]
                ),
            },
            "anthropics/claude-agent-sdk-python": {"total": 0, "rows": []},
            "anthropics/claude-agent-sdk-typescript": {"error": "search failed (403)"},
        }
        self.report = iw.render_report(date(2026, 12, 29), self.results, window_days=8)

    def test_labels_rows_as_unverified_leads(self):
        self.assertIn("unverified leads", self.report.lower())

    def test_has_no_links_outside_code_spans(self):
        outside = "".join(self.report.split("`")[0::2])
        for token in ("http", "](", "<", "@user", "#9"):
            self.assertNotIn(token, outside)

    def test_refs_and_titles_are_code_spans(self):
        self.assertIn("`anthropics/claude-code#1`", self.report)
        rows = [line for line in self.report.splitlines() if line.startswith("- ")]
        self.assertEqual(len(rows), 10)
        for line in rows:
            self.assertRegex(line, r"^- `[^`]+` · \d+ reactions · `[^`]+`$")

    def test_cap_and_empty_and_skipped_are_stated(self):
        self.assertIn("Showing 10 of 25", self.report)
        self.assertIn("No issues opened in the window", self.report)
        self.assertIn("Skipped: search failed (403)", self.report)

    def test_counts_helper(self):
        self.assertEqual(iw.count_issues(self.results), 25)
        self.assertEqual(iw.skipped_repos(self.results), ["anthropics/claude-agent-sdk-typescript"])


class CollectResultsTests(unittest.TestCase):
    REPOS = ("o/a", "o/b")

    def _collect(self, responses):
        def fake_search(query, token):
            repo = query.split()[0].removeprefix("repo:")
            result = responses[repo]
            if isinstance(result, Exception):
                raise result
            return result

        return iw.collect_results(self.REPOS, date(2026, 12, 29), "t", fake_search)

    def test_non_object_json_skips_only_that_repo(self):
        results = self._collect({"o/a": [1, 2], "o/b": {"total_count": 1, "items": [_issue(3, 1)]}})
        self.assertIn("error", results["o/a"])
        self.assertEqual(results["o/b"]["total"], 1)

    def test_null_body_and_network_errors_are_skips(self):
        results = self._collect({"o/a": None, "o/b": OSError("timeout")})
        self.assertEqual(iw.skipped_repos(results), ["o/a", "o/b"])

    def test_http_error_is_a_skip_with_its_code(self):
        import urllib.error

        err = urllib.error.HTTPError("u", 403, "rate limited", None, None)
        results = self._collect({"o/a": err, "o/b": {"total_count": 0, "items": []}})
        self.assertEqual(results["o/a"]["error"], "search failed (403)")

    def test_bool_total_is_a_bad_shape(self):
        results = self._collect({"o/a": {"total_count": True, "items": []},
                                 "o/b": {"total_count": 0, "items": []}})
        self.assertIn("error", results["o/a"])


class VerdictTests(unittest.TestCase):
    def test_ok_when_some_rows_render(self):
        results = {"o/a": {"total": 2, "rows": iw.pick_rows([_issue(1, 0)])}, "o/b": {"error": "x"}}
        self.assertIsNone(iw.run_verdict(results))

    def test_every_repo_failed(self):
        self.assertIn("every issue search failed", iw.run_verdict({"o/a": {"error": "x"}}))

    def test_totals_without_rows_fail(self):
        # Reason: a search that reports issues but returns none is broken, not quiet.
        results = {"o/a": {"total": 4, "rows": []}, "o/b": {"total": 3, "rows": []}}
        self.assertIsNotNone(iw.run_verdict(results))

    def test_no_rows_with_a_skip_names_the_skip(self):
        results = {"o/a": {"error": "search failed (502)"}, "o/b": {"total": 0, "rows": []}}
        self.assertIn("o/a", iw.run_verdict(results))

    def test_render_does_not_call_a_missing_page_quiet(self):
        report = iw.render_report(date(2026, 12, 29), {"o/a": {"total": 4, "rows": []}})
        self.assertNotIn("No issues opened in the window", report)
        self.assertIn("reported 4 issues but returned none", report)


if __name__ == "__main__":
    unittest.main()
