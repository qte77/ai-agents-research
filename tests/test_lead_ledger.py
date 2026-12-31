"""Unit tests for lib/lead_ledger.py and lead-ledger.py (plan 0024 N517: each lead and its trajectory).

Run: python3 -m unittest discover -s tests
"""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))

from lib import lead_ledger as ll  # noqa: E402

DAY = date(2026, 12, 31)


def line(**over):
    base = {
        "id": "octo/agent",
        "kind": "repo",
        "status": "new",
        "first_seen": "2026-12-30",
        "seen": [{"date": "2026-12-30", "by": "gh-trending", "stars": 120}],
    }
    base.update(over)
    return json.dumps(base)


class LeadIdTests(unittest.TestCase):
    def test_repo_root_gives_lowercase_slug(self):
        self.assertEqual(ll.lead_id("https://github.com/Octo/Agent/"), "octo/agent")

    def test_other_urls_are_cleaned(self):
        self.assertEqual(ll.lead_id("http://WWW.Example.com/Post/?utm_source=x#top"), "https://example.com/Post")
        self.assertEqual(ll.lead_id("https://example.com/p?id=7&utm_medium=feed&utm_campaign=w"),
                         "https://example.com/p?id=7")
        self.assertEqual(ll.lead_id("https://github.com/octo/agent/tree/main/plugins/x"),
                         "https://github.com/octo/agent/tree/main/plugins/x")

    def test_query_that_names_the_page_is_kept(self):
        a = ll.lead_id("https://www.youtube.com/watch?v=A")
        b = ll.lead_id("https://www.youtube.com/watch?v=B")
        self.assertEqual(a, "https://youtube.com/watch?v=A")
        self.assertNotEqual(a, b)
        self.assertEqual(ll.lead_id(a), a)

    def test_port_and_path_params_tell_leads_apart(self):
        self.assertEqual(ll.lead_id("https://example.com:8443/a"), "https://example.com:8443/a")
        self.assertEqual(ll.lead_id("https://example.com:443/a"), "https://example.com/a")
        self.assertEqual(ll.lead_id("http://example.com:80/a"), "https://example.com/a")
        self.assertNotEqual(ll.lead_id("https://example.com/doc;v=1"), ll.lead_id("https://example.com/doc;v=2"))

    def test_github_sub_page_path_is_lowercased(self):
        self.assertEqual(ll.lead_id("https://github.com/Octo/Agent/issues/1"),
                         "https://github.com/octo/agent/issues/1")

    def test_non_web_or_malformed_gives_empty(self):
        for bad in ("", "ftp://example.com/a", "example.com/a", "http://[bad", None,
                    "https://www./a", "https://example.com\\@evil.com/a", "https://[::1]/a"):
            self.assertEqual(ll.lead_id(bad), "", bad)


class ParseLedgerTests(unittest.TestCase):
    def test_valid_lines_parse_and_blank_lines_are_skipped(self):
        page = line(id="https://example.com/post", kind="page",
                    seen=[{"date": "2026-12-30", "by": "triage", "stars": None}])
        entries, errors = ll.parse_ledger(f"{line()}\n\n{page}\n")
        self.assertEqual(errors, [])
        self.assertEqual([e["id"] for e in entries], ["octo/agent", "https://example.com/post"])

    def test_bad_lines_are_errors_with_line_numbers(self):
        cases = {
            "{not json": "invalid JSON",
            "[1]": "not a JSON object",
            line(kind="tool"): "unknown kind",
            line(status="maybe"): "unknown status",
            line(first_seen="2026-13-01"): "bad date",
            line(extra="x"): "unknown field",
            line(id="Octo/Agent"): "not a lowercase owner/repo slug",
            line(id="https://example.com/post"): "does not fit kind",
            line(id="https://example.com/post/", kind="page", seen=[{"date": "2026-12-30", "by": "t", "stars": None}]): "not a cleaned URL",
            line(seen=[]): "non-empty list",
            line(seen=[{"date": "2026-12-30", "by": "", "stars": 1}]): "'by' must be",
            '{"id": "octo/agent"}': "missing field 'kind'",
            line(seen=[{"date": "2026-12-30", "by": "t", "stars": 1, "x": 1}]): "seen 1: unknown field 'x'",
            line(seen=[{"date": "2026-12-30\n::error::x", "by": "t", "stars": 1}]): "bad date '2026-12-30\\n",
            line(seen=[{"date": "2026-12-30", "by": "a\nb", "stars": 1}]): "control",
            line(seen=[{"date": "2026-12-30", "by": "t", "stars": -1}]): "stars",
            line(seen=[{"date": "2026-12-30", "by": "t", "stars": True}]): "stars",
            line(seen=[{"date": "2026-12-31", "by": "t", "stars": 1}]): "first_seen",
            line(seen=[{"date": "2026-12-30", "by": "t", "stars": 1},
                       {"date": "2026-12-29", "by": "t", "stars": 1}]): "order",
            line(id="https://example.com/p", kind="page"): "stars",
        }
        for text, expected in cases.items():
            _, errors = ll.parse_ledger(text)
            self.assertEqual(len(errors), 1, text)
            self.assertIn("line 1:", errors[0])
            self.assertIn(expected, errors[0], text)

    def test_duplicate_id_is_an_error(self):
        _, errors = ll.parse_ledger(f"{line()}\n{line()}\n")
        self.assertEqual(errors, ["line 2: duplicate id 'octo/agent'"])


class RecordTests(unittest.TestCase):
    def test_new_lead_starts_with_one_sighting(self):
        entries = ll.record([], "https://github.com/Octo/Agent", "repo", "gh-trending", DAY, stars=7)
        self.assertEqual(entries, [{"id": "octo/agent", "kind": "repo", "status": "new", "first_seen": "2026-12-31",
                                    "seen": [{"date": "2026-12-31", "by": "gh-trending", "stars": 7}]}])

    def test_repeat_sighting_extends_the_trajectory_and_can_set_status(self):
        entries = ll.record([], "https://github.com/octo/agent", "repo", "gh-trending", date(2026, 12, 24), stars=7)
        entries = ll.record(entries, "https://github.com/octo/agent", "repo", "community-monitor", DAY,
                            stars=40, status="covered")
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["status"], "covered")
        self.assertEqual(entries[0]["first_seen"], "2026-12-24")
        self.assertEqual([s["stars"] for s in entries[0]["seen"]], [7, 40])

    def test_same_day_and_source_replaces_the_sighting(self):
        entries = ll.record([], "https://github.com/octo/agent", "repo", "gh-trending", DAY, stars=7)
        entries = ll.record(entries, "https://github.com/octo/agent", "repo", "gh-trending", DAY, stars=9)
        self.assertEqual(entries[0]["seen"], [{"date": "2026-12-31", "by": "gh-trending", "stars": 9}])

    def test_same_day_and_source_replaces_even_after_another_source(self):
        url = "https://github.com/octo/agent"
        entries = ll.record([], url, "repo", "gh-trending", DAY, stars=7)
        entries = ll.record(entries, url, "repo", "triage", DAY, stars=8)
        entries = ll.record(entries, url, "repo", "gh-trending", DAY, stars=9)
        self.assertEqual([(s["by"], s["stars"]) for s in entries[0]["seen"]], [("gh-trending", 9), ("triage", 8)])

    def test_repeat_without_status_keeps_it_and_input_is_not_changed(self):
        url = "https://github.com/octo/agent"
        first = ll.record([], url, "repo", "triage", date(2026, 12, 24), status="routed")
        snapshot = json.dumps(first)
        second = ll.record(first, url, "repo", "gh-trending", DAY, stars=3)
        self.assertEqual(second[0]["status"], "routed")
        self.assertEqual(json.dumps(first), snapshot)

    def test_kind_mismatch_on_a_known_lead_raises(self):
        entries = ll.record([], "https://example.com/a", "page", "triage", DAY)
        with self.assertRaisesRegex(ValueError, "recorded as kind 'page'"):
            ll.record(entries, "https://example.com/a", "paper", "triage", DAY)

    def test_bad_input_raises(self):
        with self.assertRaises(ValueError):
            ll.record([], "example.com/a", "page", "triage", DAY)
        with self.assertRaises(ValueError):
            ll.record([], "https://github.com/octo/agent", "page", "triage", DAY)
        with self.assertRaises(ValueError):
            ll.record([], "https://example.com/a", "page", "triage", DAY, stars=3)
        with self.assertRaises(ValueError):
            ll.record([], "https://example.com/a", "page", "triage", DAY, status="maybe")
        older = ll.record([], "https://example.com/a", "page", "triage", DAY)
        with self.assertRaises(ValueError):
            ll.record(older, "https://example.com/a", "page", "triage", date(2026, 12, 1))

    def test_dump_round_trips(self):
        entries = ll.record([], "https://github.com/octo/agent", "repo", "gh-trending", DAY, stars=7)
        parsed, errors = ll.parse_ledger(ll.dump_ledger(entries))
        self.assertEqual((parsed, errors), (entries, []))
        self.assertEqual(ll.dump_ledger([]), "")


class RepoLedgerTests(unittest.TestCase):
    def test_committed_ledger_is_valid(self):
        _, errors = ll.parse_ledger((ROOT / ".github" / "state" / "lead-ledger.jsonl").read_text(encoding="utf-8"))
        self.assertEqual(errors, [])


class CliTests(unittest.TestCase):
    SCRIPT = ROOT / ".github" / "scripts" / "lead-ledger.py"

    def _run(self, ledger, *args):
        return subprocess.run([sys.executable, str(self.SCRIPT), "--ledger", str(ledger), *args],
                              capture_output=True, text=True, check=False)

    def test_record_creates_then_extends_the_ledger(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "lead-ledger.jsonl"
            first = self._run(ledger, "--url", "https://github.com/octo/agent", "--kind", "repo",
                              "--by", "gh-trending", "--stars", "7", "--date", "2026-12-24")
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(first.stdout.strip(), "octo/agent")
            second = self._run(ledger, "--url", "https://github.com/octo/agent", "--kind", "repo",
                               "--by", " triage ", "--stars", "9", "--status", "routed", "--date", "2026-12-31")
            self.assertEqual(second.returncode, 0, second.stderr)
            entries, errors = ll.parse_ledger(ledger.read_text(encoding="utf-8"))
            self.assertEqual(errors, [])
            self.assertEqual(entries[0]["status"], "routed")
            self.assertEqual([s["by"] for s in entries[0]["seen"]], ["gh-trending", "triage"])

    def test_invalid_ledger_or_input_exits_2_and_leaves_the_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "lead-ledger.jsonl"
            ledger.write_text("{not json\n", encoding="utf-8")
            bad_file = self._run(ledger, "--url", "https://example.com/a", "--kind", "page", "--by", "triage")
            self.assertEqual(bad_file.returncode, 2)
            self.assertEqual(ledger.read_text(encoding="utf-8"), "{not json\n")
            ledger.write_text("", encoding="utf-8")
            bad_url = self._run(ledger, "--url", "example.com/a", "--kind", "page", "--by", "triage")
            self.assertEqual(bad_url.returncode, 2)
            self.assertEqual(ledger.read_text(encoding="utf-8"), "")


    def test_write_failure_or_future_date_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing_dir = Path(tmp) / "nodir" / "lead-ledger.jsonl"
            r = self._run(missing_dir, "--url", "https://example.com/a", "--kind", "page", "--by", "triage")
            self.assertEqual(r.returncode, 2)
            self.assertNotIn("Traceback", r.stderr)
            ledger = Path(tmp) / "lead-ledger.jsonl"
            r = self._run(ledger, "--url", "https://example.com/a", "--kind", "page", "--by", "triage",
                          "--date", "2999-01-01")
            self.assertEqual(r.returncode, 2)
            self.assertFalse(ledger.exists())


if __name__ == "__main__":
    unittest.main()
