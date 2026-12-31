"""Unit tests for lib/added_urls.py and added-urls.py (plan 0024 N547: PR link check on added URLs only).

Run: python3 -m unittest discover -s tests
"""
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))

from lib import added_urls as au  # noqa: E402

CLI = ROOT / ".github" / "scripts" / "added-urls.py"

# A stand-in for `lychee --dump`: prints every http(s) URL in the named files, or in stdin for "-".
FAKE_LYCHEE = """#!/usr/bin/env python3
import re, sys
args = [a for a in sys.argv[1:] if not a.startswith("--") and a not in ("lychee.toml", "md")]
texts = [sys.stdin.read()] if args == ["-"] else [open(a).read() for a in args]
for t in texts:
    for u in re.findall(r"https?://[^\\s)>\\]]+", t):
        print(u)
"""


class NameStatusTests(unittest.TestCase):
    def test_modified_file_is_read_at_base_and_head(self):
        self.assertEqual(au.parse_name_status("M\0docs/a.md\0"), (["docs/a.md"], ["docs/a.md"]))

    def test_added_file_is_read_at_head_only(self):
        self.assertEqual(au.parse_name_status("A\0docs/new.md\0"), ([], ["docs/new.md"]))

    def test_deleted_file_is_read_at_base_only(self):
        self.assertEqual(au.parse_name_status("D\0docs/old.md\0"), (["docs/old.md"], []))

    def test_rename_without_rename_detection_adds_nothing_new(self):
        base, head = au.parse_name_status("D\0docs/old.md\0A\0docs/new.md\0")
        self.assertEqual((base, head), (["docs/old.md"], ["docs/new.md"]))

    def test_empty_diff_reads_nothing(self):
        self.assertEqual(au.parse_name_status(""), ([], []))

    def test_unknown_status_is_an_error(self):
        with self.assertRaises(ValueError):
            au.parse_name_status("R100\0docs/a.md\0docs/b.md\0")


class AddedTests(unittest.TestCase):
    def test_only_urls_new_at_head_are_returned(self):
        base = ["https://old.example.org/a", "https://kept.example.org/"]
        head = ["https://kept.example.org/", "https://new.example.org/b"]
        self.assertEqual(au.added(base, head), ["https://new.example.org/b"])

    def test_non_http_entries_are_dropped(self):
        head = ["file:///repo/docs/x.md", "mailto:someone", "https://new.example.org/", "  ", ""]
        self.assertEqual(au.added([], head), ["https://new.example.org/"])

    def test_output_is_sorted_and_unique(self):
        head = ["https://b.example.org/", "https://a.example.org/", "https://b.example.org/"]
        self.assertEqual(au.added([], head), ["https://a.example.org/", "https://b.example.org/"])

    def test_surrounding_whitespace_is_ignored(self):
        self.assertEqual(au.added(["https://a.example.org/\n"], [" https://a.example.org/ "]), [])


class ExcludePathTests(unittest.TestCase):
    def test_paths_matching_a_pattern_are_dropped(self):
        pats = ["triage/", "docs/archive/", "docs/research/rxiv-agentic-papers.md"]
        paths = ["docs/archive/old.md", "triage/x.md", "docs/research/rxiv-agentic-papers.md", "docs/a.md"]
        self.assertEqual(au.drop_excluded(paths, pats), ["docs/a.md"])

    def test_no_patterns_keeps_everything(self):
        self.assertEqual(au.drop_excluded(["docs/a.md"], []), ["docs/a.md"])

    def test_patterns_are_regexes_searched_anywhere(self):
        self.assertEqual(au.drop_excluded(["docs/x/notes.md", "docs/y.md"], [r"x/.*\.md$"]), ["docs/y.md"])

    def test_exclude_path_is_read_from_lychee_toml(self):
        text = 'exclude = ["a"]\nexclude_path = ["triage/", "docs/archive/"]\n'
        self.assertEqual(au.exclude_paths(text), ["triage/", "docs/archive/"])

    def test_missing_exclude_path_is_empty(self):
        self.assertEqual(au.exclude_paths(""), [])


class CliTests(unittest.TestCase):
    """Runs the CLI in a scratch git repo with a fake lychee on PATH."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self.tmp.name) / "repo"
        self.bin = Path(self.tmp.name) / "bin"
        self.repo.mkdir()
        self.bin.mkdir()
        fake = self.bin / "lychee"
        fake.write_text(FAKE_LYCHEE)
        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
        self.env = {**os.environ, "PATH": f"{self.bin}{os.pathsep}{os.environ['PATH']}"}
        for cmd in (["init", "-q", "-b", "main"], ["config", "user.email", "tester"],
                    ["config", "user.name", "t"], ["config", "commit.gpgsign", "false"]):
            self.git(*cmd)
        (self.repo / "docs").mkdir()
        (self.repo / "lychee.toml").write_text("")
        self.write("docs/a.md", "[old](https://old.example.org/a) [k](https://kept.example.org/)\n")
        self.write("docs/b.md", "[b](https://b.example.org/)\n")
        self.commit("base")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True, text=True)

    def write(self, rel, text):
        (self.repo / rel).write_text(text)

    def commit(self, msg):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", msg)

    def run_cli(self, base="HEAD^1"):
        return subprocess.run([sys.executable, str(CLI), base], cwd=self.repo, env=self.env,
                              capture_output=True, text=True)

    def test_existing_urls_in_an_edited_file_are_not_rechecked(self):
        self.write("docs/a.md", "[k](https://kept.example.org/) [n](https://new.example.org/x)\n")
        self.commit("edit")
        r = self.run_cli()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.split(), ["https://new.example.org/x"])

    def test_pure_rename_checks_nothing(self):
        self.git("mv", "docs/b.md", "docs/c.md")
        self.commit("rename")
        r = self.run_cli()
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)

    def test_url_moved_between_files_is_not_rechecked(self):
        self.write("docs/a.md", "[k](https://kept.example.org/)\n")
        self.write("docs/b.md", "[b](https://b.example.org/) [old](https://old.example.org/a)\n")
        self.commit("move")
        r = self.run_cli()
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)

    def test_new_file_urls_are_all_checked(self):
        self.write("docs/new.md", "[z](https://z.example.org/) [y](https://y.example.org/)\n")
        self.commit("add")
        r = self.run_cli()
        self.assertEqual(r.stdout.split(), ["https://y.example.org/", "https://z.example.org/"])

    def test_non_markdown_changes_are_ignored(self):
        self.write("notes.txt", "https://txt.example.org/\n")
        self.commit("txt")
        r = self.run_cli()
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)

    def test_files_under_exclude_path_are_not_checked(self):
        (self.repo / "lychee.toml").write_text('exclude_path = ["docs/archive/"]\n')
        (self.repo / "docs" / "archive").mkdir()
        self.write("docs/archive/old.md", "[r](https://rxiv.example.org/1)\n")
        self.commit("archive")
        r = self.run_cli()
        self.assertEqual((r.returncode, r.stdout), (0, ""), r.stderr)

    def test_bad_base_exits_2(self):
        r = self.run_cli(base="no-such-ref")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")

    def test_failing_lychee_exits_2(self):
        (self.bin / "lychee").write_text("#!/bin/sh\nexit 3\n")
        self.write("docs/a.md", "[n](https://new.example.org/x)\n")
        self.commit("edit")
        r = self.run_cli()
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")


if __name__ == "__main__":
    unittest.main()
