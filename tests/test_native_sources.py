"""Unit tests for lib/native_sources.py (pure extractors + GraphQL navigation)."""
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import native_sources as ns  # noqa: E402


class ExtractBlogEntriesTests(unittest.TestCase):
    def test_extracts_dedups_and_skips_short_and_strips_noise(self):
        html = (
            "<script>x</script>"
            '<a href="/news/claude-code-update">Claude Code Update</a>'
            '<a href="/news/claude-code-update">Claude Code Update</a>'  # dup URL
            '<a href="/news/short">hi</a>'                                # title < 5
            '<a href="/news/agents">New <b>agent</b> teams</a>'           # inner tags stripped
        )
        entries = ns.extract_blog_entries(html)
        urls = [e["url"] for e in entries]
        self.assertEqual(urls, [
            "https://www.anthropic.com/news/claude-code-update",
            "https://www.anthropic.com/news/agents",
        ])
        self.assertEqual(entries[1]["name"], "New agent teams")
        self.assertEqual(entries[0]["heading"], "Anthropic Blog")


class ExtractIssuesTests(unittest.TestCase):
    def test_skips_prs_and_truncates_body(self):
        pages = [[
            {"title": "Feature X", "html_url": "u1", "body": "b" * 300},
            {"title": "A PR", "html_url": "u2", "pull_request": {}},
        ]]
        entries = ns.extract_issues(pages)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["name"], "Feature X")
        self.assertEqual(len(entries[0]["description"]), 200)


class ExtractDiscussionsTests(unittest.TestCase):
    def test_maps_fields_and_category(self):
        nodes = [{"title": "T", "url": "u", "body": None, "category": {"name": "Feature Requests"}}]
        entries = ns.extract_discussions(nodes)
        self.assertEqual(entries[0]["name"], "T")
        self.assertEqual(entries[0]["description"], "")
        self.assertEqual(entries[0]["heading"], "GitHub Discussions (Feature Requests)")


class ExtractRssItemsTests(unittest.TestCase):
    FEED = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        "<title>Claude changelog</title>"
        '<atom:link href="https://claude.com/changelog/rss.xml" rel="self"/>'
        "<item><title> Projects can now message each other </title>"
        "<link>https://claude.com/changelog/projects-can-message-each-other</link>"
        "<pubDate>Tue, 22 Dec 2026 14:30:48 GMT</pubDate></item>"
        "<item><title>No link here</title></item>"
        "<item><link>https://claude.com/changelog/untitled</link></item>"
        "<item><title>Projects can now message each other</title>"
        "<link>https://claude.com/changelog/projects-can-message-each-other</link></item>"
        "</channel></rss>"
    )

    def test_maps_items_skips_incomplete_and_dedups(self):
        entries = ns.extract_rss_items(self.FEED, heading="Claude changelog")
        self.assertEqual(entries, [{
            "name": "Projects can now message each other",
            "url": "https://claude.com/changelog/projects-can-message-each-other",
            "description": "Tue, 22 Dec 2026 14:30:48 GMT",
            "heading": "Claude changelog",
        }])

    def test_malformed_feed_raises(self):
        # Reason: run_monitor reports a raising fetch as "fetch failed", never as an empty source.
        with self.assertRaises(ET.ParseError):
            ns.extract_rss_items("<html>not a feed", heading="Claude changelog")

    def test_well_formed_non_rss_raises(self):
        # Reason: returning [] would overwrite the seen state with nothing.
        atom = '<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>T</title></entry></feed>'
        with self.assertRaises(ValueError):
            ns.extract_rss_items(atom, heading="Claude changelog")


class GraphQLNavigationTests(unittest.TestCase):
    def test_feature_category_id(self):
        data = {"data": {"repository": {"discussionCategories": {"nodes": [
            {"id": "c1", "name": "General"}, {"id": "c2", "name": "Feature Requests"},
        ]}}}}
        self.assertEqual(ns.feature_category_id(data), "c2")
        self.assertIsNone(ns.feature_category_id(None))
        self.assertIsNone(ns.feature_category_id({"data": {"repository": {"discussionCategories": {"nodes": []}}}}))

    def test_discussion_page(self):
        data = {"data": {"repository": {"discussions": {
            "nodes": [{"title": "D"}], "pageInfo": {"hasNextPage": True, "endCursor": "X"},
        }}}}
        nodes, page = ns.discussion_page(data)
        self.assertEqual(nodes, [{"title": "D"}])
        self.assertTrue(page["hasNextPage"])
        self.assertEqual(ns.discussion_page(None), ([], {}))


class CollectPagesSinceTests(unittest.TestCase):
    """Follow `next` links until a page reaches items created before the cutoff."""

    CUTOFF = "2026-12-17T09:00:00Z"

    @staticmethod
    def fetcher(pages):
        """Fake page fetcher over a list of item lists; records the URLs it is asked for."""
        calls = []

        def fetch(url):
            calls.append(url)
            i = int(url)
            nxt = str(i + 1) if i + 1 < len(pages) else None
            return pages[i], nxt
        return fetch, calls

    def test_stops_at_first_page_reaching_the_cutoff(self):
        pages = [
            [{"created_at": "2026-12-25T00:00:00Z"}, {"created_at": "2026-12-20T00:00:00Z"}],
            [{"created_at": "2026-12-18T00:00:00Z"}, {"created_at": "2026-12-16T00:00:00Z"}],
            [{"created_at": "2026-12-10T00:00:00Z"}],
        ]
        fetch, calls = self.fetcher(pages)
        got, truncated = ns.collect_pages_since(fetch, "0", self.CUTOFF, max_pages=20)
        self.assertEqual(got, pages[:2])
        self.assertEqual(calls, ["0", "1"])
        self.assertFalse(truncated)

    def test_stops_when_no_next_link(self):
        pages = [[{"created_at": "2026-12-25T00:00:00Z"}]]
        fetch, _ = self.fetcher(pages)
        got, truncated = ns.collect_pages_since(fetch, "0", self.CUTOFF, max_pages=20)
        self.assertEqual(got, pages)
        self.assertFalse(truncated)

    def test_item_exactly_at_cutoff_keeps_paging(self):
        pages = [
            [{"created_at": "2026-12-25T00:00:00Z"}, {"created_at": "2026-12-17T09:00:00Z"}],
            [{"created_at": "2026-12-10T00:00:00Z"}],
        ]
        fetch, calls = self.fetcher(pages)
        got, _ = ns.collect_pages_since(fetch, "0", self.CUTOFF, max_pages=20)
        self.assertEqual(got, pages)
        self.assertEqual(calls, ["0", "1"])

    def test_missing_or_null_created_at_stops_without_error(self):
        for item in ({}, {"created_at": None}):
            pages = [[{"created_at": "2026-12-25T00:00:00Z"}, item], [{"created_at": "2026-12-24T00:00:00Z"}]]
            fetch, calls = self.fetcher(pages)
            got, truncated = ns.collect_pages_since(fetch, "0", self.CUTOFF, max_pages=20)
            self.assertEqual(calls, ["0"])
            self.assertFalse(truncated)

    def test_reports_truncation_when_page_cap_runs_out_inside_the_window(self):
        pages = [[{"created_at": "2026-12-25T00:00:00Z"}]] * 5
        fetch, calls = self.fetcher(pages)
        got, truncated = ns.collect_pages_since(fetch, "0", self.CUTOFF, max_pages=2)
        self.assertEqual(len(got), 2)
        self.assertEqual(calls, ["0", "1"])
        self.assertTrue(truncated)

    def test_cap_reached_exactly_at_last_page_is_not_truncation(self):
        pages = [[{"created_at": "2026-12-25T00:00:00Z"}]] * 2
        fetch, _ = self.fetcher(pages)
        _, truncated = ns.collect_pages_since(fetch, "0", self.CUTOFF, max_pages=2)
        self.assertFalse(truncated)

    def test_empty_page_ends_collection(self):
        pages = [[], [{"created_at": "2026-12-25T00:00:00Z"}]]
        fetch, calls = self.fetcher(pages)
        got, truncated = ns.collect_pages_since(fetch, "0", self.CUTOFF, max_pages=20)
        self.assertEqual(got, [[]])
        self.assertEqual(calls, ["0"])
        self.assertFalse(truncated)


if __name__ == "__main__":
    unittest.main()
