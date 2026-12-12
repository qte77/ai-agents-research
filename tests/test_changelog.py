"""Unit tests for lib/changelog.py (pure changelog-vs-docs comparison logic)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import changelog as cl  # noqa: E402

IDX = {"docs/sandbox.md": frozenset({"sandboxing", "controls", "bash"})}

# Verified shape (WebFetch of https://github.com/anthropics/claude-code/releases.atom,
# 2026-09-23; corroborated by issue #410's own quoted <id>/<updated> excerpt). Entries
# below are deliberately out of document order to prove the function sorts, and include
# one entry whose <id> doesn't end in a parseable version to prove it's skipped.
FEED_XML = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en-US">
  <entry>
    <id>tag:github.com,2008:Repository/937253475/v2.1.278</id>
    <updated>2026-09-19T03:10:40Z</updated>
    <title>v2.1.278</title>
  </entry>
  <entry>
    <id>tag:github.com,2008:Repository/937253475/v2.1.280</id>
    <updated>2026-09-22T16:38:14Z</updated>
    <title>v2.1.280</title>
  </entry>
  <entry>
    <id>tag:github.com,2008:Repository/937253475/not-a-release</id>
    <updated>2026-01-01T00:00:00Z</updated>
    <title>legacy tag</title>
  </entry>
</feed>
"""


class VersionTupleTests(unittest.TestCase):
    def test_compares(self):
        self.assertTrue(cl.version_tuple("2.1.80") > cl.version_tuple("2.1.71"))


class ScannedVersionTests(unittest.TestCase):
    def test_extracts_range_end(self):
        self.assertEqual(
            cl.extract_scanned_version("---\npurpose: scan (v2.1.0-2.1.71) here\n---\n"),
            "2.1.71",
        )

    def test_none_without_frontmatter_or_range(self):
        self.assertIsNone(cl.extract_scanned_version("no frontmatter"))
        self.assertIsNone(cl.extract_scanned_version("---\npurpose: no range\n---\n"))

    def test_bump(self):
        out = cl.bump_scanned_version("---\npurpose: (v2.1.0-2.1.71)\n---\n", "2.1.85")
        self.assertIn("v2.1.0-2.1.85", out)
        self.assertIsNone(cl.bump_scanned_version("no version", "2.1.85"))


class ParseChangelogTests(unittest.TestCase):
    def test_sections_newest_first_and_feature_lines(self):
        text = "# CL\n\n## 2.1.71\n- Old\n\n## 2.1.80\n- Feature A\n- Feature B\n"
        versions = cl.parse_changelog_versions(text)
        self.assertEqual([v for v, _ in versions], ["2.1.80", "2.1.71"])
        self.assertEqual(versions[0][1], ["- Feature A", "- Feature B"])


class ParseReleasesFeedTests(unittest.TestCase):
    def test_extracts_version_id_and_updated(self):
        entries = cl.parse_releases_feed(FEED_XML)
        newest = entries[0]
        self.assertEqual(newest["version"], "2.1.280")
        self.assertEqual(newest["updated"], "2026-09-22T16:38:14Z")
        self.assertEqual(
            newest["id"], "tag:github.com,2008:Repository/937253475/v2.1.280"
        )

    def test_orders_newest_first_regardless_of_document_order(self):
        entries = cl.parse_releases_feed(FEED_XML)
        self.assertEqual([e["version"] for e in entries], ["2.1.280", "2.1.278"])

    def test_skips_entry_without_parseable_version_id(self):
        entries = cl.parse_releases_feed(FEED_XML)
        self.assertEqual(len(entries), 2)
        self.assertNotIn("not-a-release", [e["version"] for e in entries])

    def test_malformed_xml_returns_empty(self):
        self.assertEqual(cl.parse_releases_feed("<feed><entry><id>oops"), [])

    def test_empty_and_whitespace_return_empty(self):
        self.assertEqual(cl.parse_releases_feed(""), [])
        self.assertEqual(cl.parse_releases_feed("   \n\t  "), [])


class UnseenReleasesTests(unittest.TestCase):
    ENTRIES = [
        {"version": "2.1.280", "updated": "2026-09-22T16:38:14Z", "id": "id-280"},
        {"version": "2.1.278", "updated": "2026-09-19T03:10:40Z", "id": "id-278"},
        {"version": "2.1.71", "updated": "2026-01-01T00:00:00Z", "id": "id-71"},
    ]

    def test_excludes_ids_already_in_seen_ids(self):
        result = cl.unseen_releases(self.ENTRIES, {"id-280"}, "2.1.0")
        self.assertNotIn("id-280", [e["id"] for e in result])
        self.assertIn("id-278", [e["id"] for e in result])

    def test_bootstrap_empty_ledger_excludes_at_or_below_cutoff(self):
        # Empty ledger (first run) must not re-report the changelog's existing
        # history — the scan-doc cutoff alone keeps 2.1.71 out.
        result = cl.unseen_releases(self.ENTRIES, set(), "2.1.71")
        self.assertEqual([e["id"] for e in result], ["id-280", "id-278"])

    def test_cutoff_suppresses_at_or_below_entries_independent_of_ledger(self):
        # Even with an empty ledger, the cutoff alone (not the ledger) keeps
        # 2.1.278 and 2.1.71 from resurfacing — this is what protects a
        # window-rolled-off id from reappearing after a ledger reset: that id
        # is no longer in feed_entries at all (so this function never even
        # sees it), and any in-window sibling at/below the cutoff is still
        # excluded by the cutoff term below.
        result = cl.unseen_releases(self.ENTRIES, set(), "2.1.278")
        self.assertEqual([e["id"] for e in result], ["id-280"])

    def test_ledger_entry_absent_from_feed_is_a_noop(self):
        # A ledger that still references an id which has since rolled out of
        # the feed's ~31-entry window (so it's absent from feed_entries) must
        # not error or affect entries still present.
        result = cl.unseen_releases(self.ENTRIES, {"id-999-rolled-off"}, "2.1.0")
        self.assertEqual(
            [e["id"] for e in result], ["id-280", "id-278", "id-71"]
        )

    def test_empty_feed_returns_empty(self):
        self.assertEqual(cl.unseen_releases([], set(), "2.1.71"), [])


class LedgerIdsTests(unittest.TestCase):
    def test_keeps_only_ids_whose_version_is_in_changelog(self):
        # Feed is ahead of CHANGELOG.md (upstream source skew, #410 con #3):
        # 2.1.281's id must NOT be persisted yet, or once CHANGELOG.md
        # catches up next run, unseen_releases would find it already "seen"
        # and permanently drop it without it ever having been reported.
        entries = [
            {"version": "2.1.282", "updated": "u", "id": "id-282"},
            {"version": "2.1.281", "updated": "u", "id": "id-281"},
        ]
        result = cl.ledger_ids(entries, {"2.1.282", "2.1.71"})
        self.assertEqual(result, ["id-282"])

    def test_empty_feed_returns_empty(self):
        self.assertEqual(cl.ledger_ids([], {"2.1.71"}), [])


class SelectNewVersionsTests(unittest.TestCase):
    ALL_VERSIONS = [
        ("2.1.282", ["- Feature C"]),
        ("2.1.281", ["- Feature B"]),
        ("2.1.71", ["- Old"]),
    ]

    def test_no_feed_falls_back_to_cutoff_only(self):
        result = cl.select_new_versions(self.ALL_VERSIONS, [], set(), "2.1.71")
        self.assertEqual([v for v, _ in result], ["2.1.282", "2.1.281"])

    def test_feed_gap_falls_back_to_cutoff_for_feed_uncovered_version(self):
        # Feed only has 2.1.282 (skew: 2.1.281 isn't in the feed yet, or ever
        # — the feed can miss entries). 2.1.281 must still be reported via
        # the cutoff fallback rather than silently skipped: CHANGELOG.md is
        # the full-history backstop for exactly this case (#410 con #3).
        feed = [{"version": "2.1.282", "updated": "u", "id": "id-282"}]
        result = cl.select_new_versions(self.ALL_VERSIONS, feed, set(), "2.1.71")
        self.assertEqual([v for v, _ in result], ["2.1.282", "2.1.281"])

    def test_feed_ledger_suppresses_already_seen_version(self):
        feed = [{"version": "2.1.282", "updated": "u", "id": "id-282"}]
        result = cl.select_new_versions(
            self.ALL_VERSIONS, feed, {"id-282"}, "2.1.71"
        )
        self.assertEqual([v for v, _ in result], ["2.1.281"])

    def test_feed_ahead_of_changelog_is_ignored(self):
        # Feed has a version CHANGELOG.md doesn't publish yet — nothing to
        # report (no content) and it must not affect selection of the
        # actual changelog versions.
        feed = [{"version": "2.1.290", "updated": "u", "id": "id-290"}]
        result = cl.select_new_versions(self.ALL_VERSIONS, feed, set(), "2.1.71")
        self.assertEqual([v for v, _ in result], ["2.1.282", "2.1.281"])


class ScanDocHeaderTests(unittest.TestCase):
    def test_real_scan_doc_still_yields_a_cutoff(self):
        # Reason: the monitor reads its cutoff from this doc's purpose line; a
        # wording edit that drops the vX.Y.Z-A.B.C range would silently make
        # every run treat all history as new.
        doc = Path(__file__).resolve().parents[1] / "docs/cc-native/configuration/CC-changelog-feature-scan.md"
        self.assertRegex(cl.extract_scanned_version(doc.read_text(encoding="utf-8")) or "", r"^\d+\.\d+\.\d+$")


class FindCoveringDocsTests(unittest.TestCase):
    def test_covered_uncovered_and_noise(self):
        self.assertEqual(
            cl.find_covering_docs("New sandboxing controls for the bash tool", IDX),
            ["docs/sandbox.md"],
        )
        self.assertEqual(cl.find_covering_docs("Totally unrelated xyzzy widget", IDX), [])
        self.assertEqual(cl.find_covering_docs("- Bug fixes and reliability improvements", IDX), [])

    def test_backticked_token_in_doc_body_counts_as_covered(self):
        # Reason: plan 0014 K26 -- the index held only filenames and H2/H3
        # headings, so a setting or env var documented in a table row read as
        # UNCOVERED forever. A feature line whose backticked tokens all appear
        # backticked in one doc's body is covered by that doc.
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "docs"
            (root / "cfg").mkdir(parents=True)
            (root / "cfg" / "env.md").write_text(
                "# Env\n\n| `CLAUDE_CODE_AUTO_MODE_SERVER` | server |\n", encoding="utf-8"
            )
            (root / "cfg" / "perm.md").write_text(
                "# Perms\n\nSee `permissions.denyInsteadOfPrompting`.\n", encoding="utf-8"
            )
            idx = cl.collect_doc_keyword_index(root)
            self.assertEqual(
                cl.find_covering_docs(
                    "- Added `CLAUDE_CODE_AUTO_MODE_SERVER` to pick the classifier endpoint", idx
                ),
                ["docs/cfg/env.md"],
            )
            # All of a line's backticked tokens must be in the same doc.
            self.assertEqual(
                cl.find_covering_docs(
                    "- Added `CLAUDE_CODE_AUTO_MODE_SERVER` and `permissions.denyInsteadOfPrompting`",
                    idx,
                ),
                [],
            )
            # An assignment like `VAR=1` matches the documented name `VAR`.
            self.assertEqual(
                cl.find_covering_docs("- Set `CLAUDE_CODE_AUTO_MODE_SERVER=0` to keep it", idx),
                ["docs/cfg/env.md"],
            )
            # A generic token (a command many docs mention) proves nothing about
            # a specific change: a line naming only that token is not covered by it.
            for i in range(4):
                (root / "cfg" / f"misc{i}.md").write_text(
                    "# Misc\n\nRun `/usage` to see limits.\n", encoding="utf-8"
                )
            idx = cl.collect_doc_keyword_index(root)
            self.assertEqual(
                cl.find_covering_docs("- Fixed `/usage` showing a whole-session percentage", idx), []
            )
            # A token that no doc mentions stays uncovered.
            self.assertEqual(
                cl.find_covering_docs("- Added `CLAUDE_CODE_DISABLE_FEATURE_FLAGS`", idx), []
            )


class ReportTests(unittest.TestCase):
    def test_covered(self):
        results = cl.classify_versions(
            [("2.1.80", ["- New sandboxing controls for the bash tool"])], IDX
        )
        report, has_unc = cl.render_changelog_report(results, "2.1.71")
        self.assertIn("## Changelog Monitor Report", report)
        self.assertIn("Last scanned version: **2.1.71**", report)
        self.assertIn("- **[covered]** - New sandboxing controls for the bash tool", report)
        self.assertFalse(has_unc)

    def test_uncovered(self):
        results = cl.classify_versions([("2.2.0", ["- novel xyzzy thing"])], IDX)
        report, has_unc = cl.render_changelog_report(results, "2.1.71")
        self.assertIn("- **[UNCOVERED]** - novel xyzzy thing", report)
        self.assertTrue(has_unc)

    def test_empty(self):
        report, has_unc = cl.render_changelog_report([], "2.1.71")
        self.assertIn("No new versions found", report)
        self.assertFalse(has_unc)

    def test_adds_release_date_when_known(self):
        results = cl.classify_versions([("2.2.0", ["- novel xyzzy thing"])], IDX)
        report, _ = cl.render_changelog_report(
            results, "2.1.71", updated_by_version={"2.2.0": "2026-09-22T16:38:14Z"}
        )
        self.assertIn("#### v2.2.0 — released 2026-09-22", report)

    def test_omits_release_date_when_unknown(self):
        results = cl.classify_versions([("2.2.0", ["- novel xyzzy thing"])], IDX)
        report, _ = cl.render_changelog_report(results, "2.1.71")
        self.assertIn("#### v2.2.0", report)
        self.assertNotIn("released", report)



class ChannelVersionTests(unittest.TestCase):
    """Release-channel endpoints return a bare version; anything else is rejected (N298)."""

    def test_accepts_bare_version_with_whitespace(self):
        self.assertEqual(cl.parse_channel_version("2.1.346\n"), "2.1.346")

    def test_rejects_anything_but_a_bare_version(self):
        for bad in ("", "<html>Access denied</html>", "2.1.346 extra", "v2.1.346",
                    "2.1", "2.1.346\n2.1.347", "1" * 40 + ".1.1", "2.1.346-beta",
                    "٢.١.٣", "２.１.３４６"):
            with self.subTest(bad=bad):
                self.assertIsNone(cl.parse_channel_version(bad))

    def test_report_shows_both_channels(self):
        report, has_unc = cl.render_changelog_report(
            [], "2.1.71", channels={"latest": "2.1.346", "stable": "2.1.332"}
        )
        self.assertIn("Release channels: latest **2.1.346**, stable **2.1.332**", report)
        self.assertFalse(has_unc)

    def test_report_marks_missing_channel_unavailable(self):
        report, _ = cl.render_changelog_report(
            [], "2.1.71", channels={"latest": "2.1.346", "stable": None}
        )
        self.assertIn("latest **2.1.346**, stable **unavailable**", report)

    def test_channels_do_not_change_uncovered_flag(self):
        results = cl.classify_versions([("2.2.0", ["- novel xyzzy thing"])], IDX)
        _, with_ch = cl.render_changelog_report(
            results, "2.1.71", channels={"latest": None, "stable": None}
        )
        _, without = cl.render_changelog_report(results, "2.1.71")
        self.assertEqual(with_ch, without)

    def test_no_channel_line_without_channels(self):
        report, _ = cl.render_changelog_report([], "2.1.71")
        self.assertNotIn("Release channels", report)


if __name__ == "__main__":
    unittest.main()
