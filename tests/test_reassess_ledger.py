"""Unit tests for lib/reassess_ledger.py (claims parked for a later re-check, and which are due).

Run: python3 -m unittest discover -s tests
"""
import json
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import reassess_ledger as rl  # noqa: E402


def entry(**over):
    base = {
        "id": "cowork-fable-eudb",
        "state": "hold",
        "due": "2027-01-14",
        "claim": "Cowork page does not say whether Claude Fable 5.2 is in the EU Data Boundary",
        "where": "docs/non-cc/agents/microsoft-365-copilot-agents-analysis.md",
        "source": "https://learn.microsoft.com/example",
    }
    base.update(over)
    return json.dumps(base)


class ParseLedgerTests(unittest.TestCase):
    def test_valid_lines_parse_and_blank_lines_are_skipped(self):
        text = entry() + "\n\n" + entry(id="b", state="follow-up") + "\n"
        entries, errors = rl.parse_ledger(text)
        self.assertEqual(errors, [])
        self.assertEqual([e["id"] for e in entries], ["cowork-fable-eudb", "b"])
        self.assertEqual(entries[0]["due"], date(2027, 1, 14))

    def test_every_state_is_accepted(self):
        lines = [entry(id=s, state=s) for s in rl.STATES]
        entries, errors = rl.parse_ledger("\n".join(lines))
        self.assertEqual(errors, [])
        self.assertEqual(len(entries), 4)

    def test_invalid_json_is_an_error_with_line_number(self):
        _, errors = rl.parse_ledger(entry() + "\n{not json\n")
        self.assertEqual(len(errors), 1)
        self.assertIn("line 2", errors[0])

    def test_unknown_state_missing_field_bad_date_and_duplicate_id_are_errors(self):
        no_claim = json.loads(entry(id="c"))
        del no_claim["claim"]
        text = "\n".join([
            entry(id="a", state="parked"),
            json.dumps(no_claim),
            entry(id="d", due="next week"),
            entry(id="e"),
            entry(id="e"),
        ])
        entries, errors = rl.parse_ledger(text)
        joined = "\n".join(errors)
        self.assertIn("unknown state 'parked'", joined)
        self.assertIn("missing field 'claim'", joined)
        self.assertIn("bad due date 'next week'", joined)
        self.assertIn("duplicate id 'e'", joined)
        self.assertEqual(len(errors), 4)
        self.assertEqual([e["id"] for e in entries], ["e"])

    def test_non_object_line_is_an_error(self):
        _, errors = rl.parse_ledger('["a list"]\n')
        self.assertEqual(len(errors), 1)

    def test_fields_must_be_non_empty_single_line_strings(self):
        # Reason: a list id crashed the parser (unhashable) and a newline in a claim could close
        # the issue body's code fence; both must be line errors, never a crash or raw output.
        bad = [
            entry(id=["x"]),
            entry(id=""),
            entry(id="n", claim={"a": 1}),
            entry(id="m", claim="x\n```\n@someone"),
            entry(id="c", source="https://e.example/\r"),
            entry(id=1),
        ]
        entries, errors = rl.parse_ledger("\n".join(bad))
        self.assertEqual(entries, [])
        self.assertEqual(len(errors), len(bad))
        for n, err in enumerate(errors, start=1):
            self.assertIn(f"line {n}:", err)

    def test_due_must_be_a_yyyy_mm_dd_string(self):
        for due in (20261201, "2026-W49-2", "20261201", "2026-12-1"):
            _, errors = rl.parse_ledger(entry(due=due))
            self.assertEqual(len(errors), 1, due)


class DueEntriesTests(unittest.TestCase):
    def test_due_on_or_before_today_sorted_oldest_first(self):
        entries, _ = rl.parse_ledger("\n".join([
            entry(id="future", due="2027-02-01"),
            entry(id="today", due="2027-01-14"),
            entry(id="overdue", due="2026-12-01"),
        ]))
        due = rl.due_entries(entries, date(2027, 1, 14))
        self.assertEqual([e["id"] for e in due], ["overdue", "today"])

    def test_same_due_date_sorts_by_id(self):
        entries, _ = rl.parse_ledger("\n".join([entry(id="b", due="2027-01-01"), entry(id="a", due="2027-01-01")]))
        self.assertEqual([e["id"] for e in rl.due_entries(entries, date(2027, 1, 14))], ["a", "b"])

    def test_nothing_due(self):
        entries, _ = rl.parse_ledger(entry(due="2027-02-01"))
        self.assertEqual(rl.due_entries(entries, date(2027, 1, 14)), [])


class RenderReportTests(unittest.TestCase):
    def test_report_lists_each_due_entry_with_state_and_days_overdue(self):
        entries, _ = rl.parse_ledger(entry(due="2027-01-10"))
        report = rl.render_report(rl.due_entries(entries, date(2027, 1, 14)), date(2027, 1, 14), 1)
        self.assertTrue(report.startswith("Ledger:"))
        self.assertIn("cowork-fable-eudb", report)
        self.assertIn("hold", report)
        self.assertIn("4 days overdue", report)
        self.assertIn("1 of 1 entries due", report)

    def test_entry_due_today_says_due_today(self):
        entries, _ = rl.parse_ledger(entry(due="2027-01-14"))
        report = rl.render_report(rl.due_entries(entries, date(2027, 1, 14)), date(2027, 1, 14), 1)
        self.assertIn("due today", report)
        self.assertNotIn("overdue", report)

    def test_report_with_nothing_due_says_so(self):
        report = rl.render_report([], date(2027, 1, 14), 3)
        self.assertTrue(report.startswith("Ledger:"))
        self.assertIn("0 of 3 entries due", report)


if __name__ == "__main__":
    unittest.main()
