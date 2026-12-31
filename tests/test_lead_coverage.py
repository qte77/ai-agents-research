"""Tests for the URL/slug lead-coverage lookup (plan 0024 N516).

Stdlib `unittest`, no deps.
"""

import contextlib
import io
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import gh_trending as gt  # noqa: E402
from lib import monitor_utils as mu  # noqa: E402


class ExtractRepoSlugsTests(unittest.TestCase):
    def test_plain_repo_url(self):
        self.assertEqual(mu.extract_repo_slugs("see https://github.com/Owner/Repo for more"), {"owner/repo"})

    def test_trailing_punctuation_and_git_suffix_stripped(self):
        text = (
            "[a](https://github.com/a/one.git) (https://github.com/b/two) "
            "https://github.com/c/three. <https://github.com/d/four/>"
        )
        self.assertEqual(mu.extract_repo_slugs(text), {"a/one", "b/two", "c/three", "d/four"})

    def test_deeper_paths_reduce_to_the_repo(self):
        text = "https://github.com/a/b/blob/main/x.md and https://github.com/a/b/issues/3#x"
        self.assertEqual(mu.extract_repo_slugs(text), {"a/b"})

    def test_www_prefix_counts(self):
        self.assertEqual(mu.extract_repo_slugs("www.github.com/x/y"), {"x/y"})

    def test_subdomains_are_not_repos(self):
        text = "https://docs.github.com/en/actions and https://raw.githubusercontent.com/a/b/main/R.md"
        self.assertEqual(mu.extract_repo_slugs(text), set())

    def test_site_sections_are_not_repos(self):
        text = (
            "https://github.com/orgs/acme/people https://github.com/topics/ai-agents "
            "https://github.com/features/copilot https://github.com/sponsors/someone "
            "https://github.com/marketplace/actions/x"
        )
        self.assertEqual(mu.extract_repo_slugs(text), set())

    def test_bare_owner_repo_without_host_is_ignored(self):
        self.assertEqual(mu.extract_repo_slugs("docs/non-cc and a/b are paths, not repos"), set())

    def test_owner_only_url_is_not_a_repo(self):
        self.assertEqual(mu.extract_repo_slugs("https://github.com/qte77"), set())


class RepoSlugOfTests(unittest.TestCase):
    def test_url_to_slug(self):
        self.assertEqual(mu.repo_slug("https://github.com/A/B"), "a/b")

    def test_paths_into_a_repo_are_not_the_repo(self):
        # Reason: a new plugin folder inside a cited monorepo is a lead of its own.
        self.assertEqual(mu.repo_slug("https://github.com/a/b/tree/main/plugins/new"), "")
        self.assertEqual(mu.repo_slug("https://github.com/a/b/blob/main/skills/x/SKILL.md"), "")

    def test_malformed_or_non_string_url_gives_empty(self):
        self.assertEqual(mu.repo_slug("http://[bad"), "")
        self.assertEqual(mu.repo_slug(5), "")
        self.assertEqual(mu.repo_slug(None), "")

    def test_root_with_slash_or_fragment(self):
        self.assertEqual(mu.repo_slug("https://github.com/a/b/#readme"), "a/b")

    def test_non_repo_url_gives_empty(self):
        self.assertEqual(mu.repo_slug("https://www.anthropic.com/news/x"), "")
        self.assertEqual(mu.repo_slug(""), "")

    def test_issue_and_discussion_pages_are_not_the_repo(self):
        # Reason: a new issue in a cited repo is still a new lead.
        self.assertEqual(mu.repo_slug("https://github.com/anthropics/claude-code/issues/12"), "")
        self.assertEqual(mu.repo_slug("https://github.com/anthropics/claude-code/discussions/3"), "")
        self.assertEqual(mu.repo_slug("https://github.com/a/b/pull/1"), "")


class BuildDocSlugsTests(unittest.TestCase):
    def _tree(self, files):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        for rel, text in files.items():
            p = root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
        return root

    def test_collects_slugs_from_markdown(self):
        root = self._tree({"non-cc/x.md": "[r](https://github.com/a/b)", "cc-native/y.md": "github.com/C/D"})
        self.assertEqual(mu.build_doc_slugs(root), {"a/b", "c/d"})

    def test_plans_are_excluded(self):
        # Reason: plan rows name open leads that are not covered yet.
        root = self._tree({"plans/p.md": "https://github.com/lead/open", "non-cc/x.md": "https://github.com/a/b"})
        self.assertEqual(mu.build_doc_slugs(root), {"a/b"})

    def test_sentence_dot_after_slash_still_counts(self):
        root = self._tree({"x.md": "see https://github.com/a/b/."})
        self.assertEqual(mu.build_doc_slugs(root), {"a/b"})

    def test_issue_citation_does_not_cover_the_repo(self):
        root = self._tree({"x.md": "https://github.com/a/b/issues/3 and https://github.com/c/d/blob/main/R.md"})
        self.assertEqual(mu.build_doc_slugs(root), {"c/d"})

    def test_releases_and_wiki_citations_cover_the_repo(self):
        root = self._tree({"x.md": "https://github.com/a/b/releases/tag/v1 https://github.com/c/d/wiki/Home"})
        self.assertEqual(mu.build_doc_slugs(root), {"a/b", "c/d"})

    def test_non_markdown_ignored(self):
        root = self._tree({"x.json": "https://github.com/a/b"})
        self.assertEqual(mu.build_doc_slugs(root), set())


class ProcessSourceSlugTests(unittest.TestCase):
    def _run(self, entries, doc_slugs, doc_keywords=frozenset()):
        result, _ = mu._process_source({"name": "s", "description": "d"}, lambda _src: entries, set(), set(doc_keywords),
                                       doc_slugs=doc_slugs)
        return [e["name"] for e in result["new_entries"]]

    def test_cited_repo_is_filtered_even_with_new_words(self):
        entries = [{"name": "zzqx", "url": "https://github.com/a/b", "description": "wholly novel words"}]
        self.assertEqual(self._run(entries, {"a/b"}), [])

    def test_uncited_repo_root_is_listed_even_when_words_match(self):
        # Reason: a repo root link is an exact fact; the word test must not hide an uncited repo.
        entries = [{"name": "agent", "url": "https://github.com/x/y", "description": "agent memory"}]
        self.assertEqual(self._run(entries, {"a/b"}, {"agent", "memory"}), ["agent"])

    def test_word_hidden_entries_are_kept_as_likely_covered(self):
        entries = [{"name": "agent", "url": "https://example.com/post", "description": "agent memory"},
                   {"name": "cited", "url": "https://github.com/a/b", "description": "novel"},
                   {"name": "fresh", "url": "https://example.com/new", "description": "zzqx qqzx"}]
        result, _ = mu._process_source({"name": "s", "description": "d"}, lambda _src: entries, set(),
                                       {"agent", "memory"}, doc_slugs={"a/b"})
        self.assertEqual([e["name"] for e in result["new_entries"]], ["fresh"])
        self.assertEqual([e["name"] for e in result["likely_covered"]], ["agent"])

    def test_reason_names_the_ground(self):
        entries = [{"name": "agent", "url": "https://example.com/a", "description": "agent memory"},
                   {"name": "the", "url": "https://example.com/b", "description": ""}]
        result, _ = mu._process_source({"name": "s", "description": "d"}, lambda _src: entries, set(),
                                       {"agent", "memory"})
        self.assertEqual([e["reason"] for e in result["likely_covered"]],
                         ["its words appear in the docs", "no words to compare"])

    def test_seen_only_source_has_no_likely_covered(self):
        entries = [{"name": "agent", "url": "https://example.com/post", "description": "agent memory"}]
        result, _ = mu._process_source({"name": "s", "description": "d", "coverage": "seen-only"},
                                       lambda _src: entries, set(), {"agent", "memory"})
        self.assertEqual(result["likely_covered"], [])

    def test_seen_entries_are_not_likely_covered_again(self):
        entries = [{"name": "agent", "url": "https://example.com/post", "description": "agent memory"}]
        fp = mu.entry_fingerprint(entries[0])
        result, _ = mu._process_source({"name": "s", "description": "d"}, lambda _src: entries, {fp},
                                       {"agent", "memory"})
        self.assertEqual(result["likely_covered"], [])

    def test_issue_in_cited_repo_is_not_filtered_by_slug(self):
        entries = [{"name": "zzqx", "url": "https://github.com/a/b/issues/9", "description": "novel words"}]
        self.assertEqual(self._run(entries, {"a/b"}), ["zzqx"])

    def test_entry_without_url_uses_word_test(self):
        entries = [{"name": "zzqx", "url": "", "description": "novel words"},
                   {"name": "qqzx", "description": "novel words"},
                   {"name": "xqzq", "url": None, "description": "novel words"}]
        self.assertEqual(self._run(entries, {"a/b"}), ["zzqx", "qqzx", "xqzq"])

    def test_malformed_url_does_not_fail_the_source(self):
        entries = [{"name": "zzqx", "url": "http://[bad", "description": "novel words"}]
        self.assertEqual(self._run(entries, {"a/b"}), ["zzqx"])

    def test_path_in_cited_repo_is_not_filtered_by_slug(self):
        entries = [{"name": "sub", "url": "https://github.com/a/b/tree/main/plugins/new", "description": "novel"}]
        self.assertEqual(self._run(entries, {"a/b"}), ["sub"])


class LikelyCoveredReportTests(unittest.TestCase):
    def _result(self, new, likely):
        return {"name": "s", "description": "d", "total": len(new) + len(likely),
                "new_entries": new, "likely_covered": likely}

    def test_collapsed_list_with_neutralised_names(self):
        likely = [{"name": "@someone closes #1 <b>x</b>", "url": "https://example.com/p"}]
        report, _ = mu.build_report([self._result([], likely)], "T", "x.py")
        self.assertIn("<details>", report)
        self.assertIn("Likely covered (hidden by the word test): 1", report)
        self.assertIn("`@someone closes #1 bx/b`", report)
        self.assertNotIn("<b>", report)

    def test_only_likely_covered_entries_do_not_count_as_new(self):
        # Reason: state is committed only with a triage PR, so entries hidden in a quiet run
        # are not saved as seen and show up in the next report's list instead.
        _, has_new = mu.build_report([self._result([], [{"name": "a"}])], "T", "x.py")
        self.assertFalse(has_new)

    def test_reason_is_shown_and_list_is_capped(self):
        likely = [{"name": f"n{i}", "reason": "its words appear in the docs"} for i in range(32)]
        report, _ = mu.build_report([self._result([], likely)], "T", "x.py")
        self.assertIn("| `n0` | its words appear in the docs |", report)
        self.assertNotIn("`n30`", report)
        self.assertIn("_... and 2 more._", report)

    def test_entry_without_a_usable_name_gets_a_placeholder(self):
        likely = [{"name": "", "reason": "no words to compare"},
                  {"name": "https://example.com/q", "reason": "no words to compare"}]
        report, _ = mu.build_report([self._result([], likely)], "T", "x.py")
        self.assertEqual(report.count("| (no name) | no words to compare |"), 2)

    def test_no_likely_covered_means_no_details_block(self):
        report, has_new = mu.build_report([self._result([], [])], "T", "x.py")
        self.assertNotIn("<details>", report)
        self.assertFalse(has_new)

    def test_report_warnings_are_listed(self):
        report, _ = mu.build_report([self._result([], [])], "T", "x.py", warnings=["no repo links found"])
        self.assertIn("- Warning: no repo links found", report)


class RunMonitorSlugRootTests(unittest.TestCase):
    def _run(self, files, entries, slug_root=True):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "docs"
            for rel, text in files.items():
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(text)
            (root / "sub").mkdir(parents=True, exist_ok=True)
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit):
                    mu.run_monitor([{"name": "s", "description": "d"}], lambda _s: entries, root / "sub",
                                   Path(tmp) / "state.json", "R", "x.py",
                                   slug_docs_dir=root if slug_root else None)
            self.stderr = err.getvalue()
            return out.getvalue()

    def test_repo_cited_outside_the_sub_folder_is_covered(self):
        entries = [{"name": "zzqx", "url": "https://github.com/a/b", "description": "novel"}]
        report = self._run({"other/x.md": "https://github.com/a/b"}, entries)
        self.assertIn("New uncovered: 0", report)

    def test_no_cited_repos_gives_a_report_warning(self):
        entries = [{"name": "zzqx", "url": "https://github.com/a/b", "description": "novel"}]
        report = self._run({"other/x.md": "no links"}, entries)
        self.assertIn("- Warning: no repo links found", report)
        self.assertNotIn("::warning::", report)
        self.assertIn("::warning::no repo links found", self.stderr)
        self.assertIn("New uncovered: 1", report)

    def test_cited_repos_give_no_warning(self):
        entries = [{"name": "zzqx", "url": "https://github.com/a/b", "description": "novel"}]
        self._run({"other/x.md": "https://github.com/c/d"}, entries)
        self.assertNotIn("::warning::", self.stderr)

    def test_without_slug_root_only_the_sub_folder_counts(self):
        entries = [{"name": "zzqx", "url": "https://github.com/a/b", "description": "novel"}]
        report = self._run({"other/x.md": "https://github.com/a/b", "sub/y.md": "https://github.com/c/d"},
                           entries, slug_root=False)
        self.assertIn("New uncovered: 1", report)


class ExactMatchTests(unittest.TestCase):
    def test_prefix_is_not_a_match(self):
        slugs = mu.extract_repo_slugs("https://github.com/a/b-extra")
        self.assertNotIn("a/b", slugs)
        self.assertIn("a/b-extra", slugs)


class TrendingMarkTests(unittest.TestCase):
    def _item(self, name, stars=10):
        return {"full_name": name, "stargazers_count": stars, "language": "Python",
                "description": "d", "created_at": "2026-12-28T00:00:00Z"}

    def test_covered_repo_is_marked_in_new_table(self):
        items = [self._item("Acme/Known"), self._item("x/fresh")]
        report = gt.render_report(date(2026, 12, 31), items, [], {}, None, [], covered={"acme/known"})
        known = next(line for line in report.splitlines() if "Acme/Known" in line)
        fresh = next(line for line in report.splitlines() if "x/fresh" in line)
        self.assertIn(gt.COVERED_MARK, known)
        self.assertNotIn(gt.COVERED_MARK, fresh)

    def test_covered_repo_is_marked_in_rising_table(self):
        current = {"a/b": self._item("a/b", 50)}
        report = gt.render_report(date(2026, 12, 31), [], [("a/b", 7)], current, "2026-12-24", [],
                                  covered={"a/b"})
        row = next(line for line in report.splitlines() if line.startswith("| [a/b]"))
        self.assertIn(gt.COVERED_MARK, row)

    def test_no_covered_set_means_no_mark_and_no_note(self):
        report = gt.render_report(date(2026, 12, 31), [self._item("a/b")], [], {}, None, [])
        self.assertNotIn(gt.COVERED_MARK, report)

    def test_mark_text_in_a_description_adds_no_note(self):
        item = dict(self._item("a/b"), description="tool (in docs) of x")
        report = gt.render_report(date(2026, 12, 31), [item], [], {}, None, [], covered=set())
        self.assertNotIn("already cited in docs/", report)

    def test_note_explains_the_mark_when_any_is_marked(self):
        report = gt.render_report(date(2026, 12, 31), [self._item("a/b")], [], {}, None, [], covered={"a/b"})
        self.assertIn("already cited in docs/", report)


if __name__ == "__main__":
    unittest.main()
