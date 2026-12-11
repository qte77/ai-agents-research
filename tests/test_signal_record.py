"""Signal records: one dated, sourced observation that an entity took up a concept (plan 0023 N286)."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))

from lib import signal_record as sr  # noqa: E402

SCHEMA = json.loads((ROOT / "docs" / "schema" / "signal-record.schema.json").read_text(encoding="utf-8"))
EXAMPLE = json.loads((ROOT / "docs" / "schema" / "signal-record.example.json").read_text(encoding="utf-8"))


def good():
    return {
        "date": "2026-12-11",
        "source": "https://opencode.ai/docs/skills/",
        "entity": "OpenCode",
        "concept": "Agent Skills (SKILL.md folders)",
        "kind": "adoption",
        "evidence": "documented",
        "doc": "docs/non-cc/coding-agents/coding-agents-comparison-landscape.md#cli-surface-by-harness",
    }


class SchemaFileTests(unittest.TestCase):
    def test_is_json_schema_2020_12_object_without_extra_keys(self):
        self.assertEqual(SCHEMA["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(SCHEMA["type"], "object")
        self.assertIs(SCHEMA["additionalProperties"], False)

    def test_required_keys_are_properties(self):
        self.assertTrue(set(SCHEMA["required"]) <= set(SCHEMA["properties"]))

    def test_validator_enforces_every_keyword_the_schema_uses(self):
        # Reason: a keyword added to the schema that the hand-rolled validator ignores would pass silently.
        for key, spec in SCHEMA["properties"].items():
            used = set(spec) - {"description"}
            self.assertTrue(used <= sr.ENFORCED, f"{key}: {sorted(used - sr.ENFORCED)}")

    def test_schema_uses_no_top_level_keyword_the_validator_ignores(self):
        allowed = {"$schema", "$id", "title", "description", "type", "additionalProperties", "required", "properties"}
        self.assertTrue(set(SCHEMA) <= allowed, sorted(set(SCHEMA) - allowed))

    def test_typed_properties_are_strings_with_date_as_only_format(self):
        # Reason: _check handles string values only, and "date" is the only format it knows.
        for key, spec in SCHEMA["properties"].items():
            with self.subTest(key=key):
                self.assertEqual(spec.get("type", "string"), "string")
                self.assertIn(spec.get("format", "date"), {"date"})


class ValidateTests(unittest.TestCase):
    def test_good_record_has_no_problems(self):
        self.assertEqual(sr.validate(good(), SCHEMA), [])

    def test_missing_required_key(self):
        rec = good()
        del rec["source"]
        self.assertTrue(any("source" in p for p in sr.validate(rec, SCHEMA)))

    def test_unknown_key(self):
        rec = good() | {"score": 3}
        self.assertTrue(any("score" in p for p in sr.validate(rec, SCHEMA)))

    def test_date_must_be_iso_calendar_date(self):
        for bad in ("2026-13-01", "11.12.2026", "2026-12-11T10:00:00Z", 20261211):
            with self.subTest(bad=bad):
                self.assertTrue(any("date" in p for p in sr.validate(good() | {"date": bad}, SCHEMA)))

    def test_source_must_be_https(self):
        for bad in ("http://example.com", "docs/x.md", ""):
            with self.subTest(bad=bad):
                self.assertTrue(any("source" in p for p in sr.validate(good() | {"source": bad}, SCHEMA)))

    def test_kind_and_evidence_take_listed_values_only(self):
        self.assertTrue(any("kind" in p for p in sr.validate(good() | {"kind": "rumour"}, SCHEMA)))
        self.assertTrue(any("evidence" in p for p in sr.validate(good() | {"evidence": "confirmed"}, SCHEMA)))

    def test_empty_entity_or_concept(self):
        self.assertTrue(any("entity" in p for p in sr.validate(good() | {"entity": ""}, SCHEMA)))
        self.assertTrue(any("concept" in p for p in sr.validate(good() | {"concept": ""}, SCHEMA)))

    def test_doc_must_point_into_docs(self):
        for bad in ("https://example.com/x.md", "README.md", "docs/x.txt"):
            with self.subTest(bad=bad):
                self.assertTrue(any("doc" in p for p in sr.validate(good() | {"doc": bad}, SCHEMA)))

    def test_pattern_rejects_trailing_newline(self):
        # Reason: Python's $ also matches before a final newline; the schema's ECMA-262 $ does not.
        for key in ("source", "doc"):
            with self.subTest(key=key):
                rec = good()
                rec[key] += "\n"
                self.assertTrue(any(key in p for p in sr.validate(rec, SCHEMA)))

    def test_non_object_record(self):
        self.assertTrue(sr.validate(["not", "a", "record"], SCHEMA))


class ExampleTests(unittest.TestCase):
    def test_example_is_a_list_of_valid_records(self):
        self.assertIsInstance(EXAMPLE, list)
        self.assertGreater(len(EXAMPLE), 1)
        for i, rec in enumerate(EXAMPLE):
            self.assertEqual(sr.validate(rec, SCHEMA), [], f"record {i}")

    def test_example_is_one_concept_across_distinct_entities(self):
        # Reason: the worked example is a convergence, several entities taking up one concept.
        self.assertEqual(len({r["concept"] for r in EXAMPLE}), 1)
        self.assertEqual(len({r["entity"] for r in EXAMPLE}), len(EXAMPLE))

    def test_example_doc_paths_exist(self):
        for rec in EXAMPLE:
            self.assertTrue((ROOT / rec["doc"].split("#")[0]).is_file(), rec["doc"])

    def test_example_doc_anchors_are_headings(self):
        for rec in EXAMPLE:
            path, _, anchor = rec["doc"].partition("#")
            if not anchor:
                continue
            with self.subTest(doc=rec["doc"]):
                text = (ROOT / path).read_text(encoding="utf-8")
                slugs = {
                    re.sub(r"[^\w\- ]", "", line.lstrip("#").strip().lower()).replace(" ", "-")
                    for line in text.splitlines()
                    if line.startswith("#")
                }
                self.assertIn(anchor, slugs)


if __name__ == "__main__":
    unittest.main()
