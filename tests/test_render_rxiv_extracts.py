"""Tests for .github/scripts/render-rxiv-extracts.py (N512).

The script's filename has hyphens, so it is loaded by path via importlib.
Run: python3 -m unittest discover -s tests
"""
import importlib.util
import json
import unittest
from pathlib import Path

_SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "render-rxiv-extracts.py"
_spec = importlib.util.spec_from_file_location("render_rxiv_extracts", _SCRIPT)
rre = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rre)


def _line(title="Some Paper", doi="2601.00001", **extracted):
    return json.dumps({"title": title, "doi": doi, "extracted": extracted})


class RenderTests(unittest.TestCase):
    def test_clean_paper_renders_as_prose(self):
        out = rre.render([_line(summary="Agents reach 85%.", methods=["RL", "C# code"],
                                key_findings=["a 50/50 split", "Pass@1 of 84%"])])
        self.assertEqual(out, "### Some Paper\n\n- arxiv: <https://arxiv.org/abs/2601.00001>\n"
                              "- summary: Agents reach 85%.\n- methods: RL, C# code\n"
                              "- findings: a 50/50 split; Pass@1 of 84%\n")

    def test_mentions_and_references_are_neutralised(self):
        out = rre.render([_line(summary="cc @someone, see owner/repo#1")])
        self.assertIn("- summary: `cc @someone, see owner/repo#1`", out)

    def test_only_an_arxiv_id_is_linked(self):
        out = rre.render([_line(doi="x> <img src=//e.example/p.png")])
        self.assertNotIn("arxiv:", out)
        self.assertNotIn("<img", out)

    def test_title_is_one_line_without_trailing_punctuation(self):
        out = rre.render([_line(title="Foo\n\n# Fake H1 - Get the Code!")])
        self.assertTrue(out.startswith("### Foo # Fake H1 - Get the Code\n"))

    def test_fields_with_nothing_left_are_dropped(self):
        out = rre.render([_line(title="``", summary="``", methods=["ok", "``"], key_findings=["` `"])])
        self.assertIn("### (no title)", out)
        self.assertNotIn("- summary:", out)
        self.assertIn("- methods: ok\n", out)
        self.assertNotIn("- findings:", out)

    def test_repeated_paper_and_blank_lines_are_skipped(self):
        out = rre.render([_line(), "", _line(summary="again"), _line(title="Other", doi="")])
        self.assertEqual(out.count("### Some Paper"), 1)
        self.assertNotIn("again", out)
        self.assertIn("### Other", out)

    def test_non_dict_extract_gives_heading_only(self):
        out = rre.render([json.dumps({"title": "T", "doi": "", "extracted": "oops"})])
        self.assertEqual(out, "### T\n")


if __name__ == "__main__":
    unittest.main()
