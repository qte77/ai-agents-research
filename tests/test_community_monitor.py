"""Tests for community-monitor.py's source list (archived sources are skipped, not dropped)."""
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest import mock

_SCRIPTS = Path(__file__).resolve().parents[1] / ".github" / "scripts"
sys.path.insert(0, str(_SCRIPTS))

from lib.monitor_utils import SourceSkipped  # noqa: E402

_spec = importlib.util.spec_from_file_location("community_monitor", _SCRIPTS / "community-monitor.py")
cm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cm)


class ArchivedSourceTests(unittest.TestCase):
    def test_archived_source_is_skipped_without_a_fetch(self):
        source = {"name": "x", "url": "https://example.invalid/README.md", "type": "markdown",
                  "description": "d", "archived": "no upstream push since 2026-08-12"}
        with mock.patch.object(cm, "fetch_text") as fetch:
            with self.assertRaises(SourceSkipped) as ctx:
                cm.fetch_and_extract_source(source)
        fetch.assert_not_called()
        self.assertIn("archived", str(ctx.exception))
        self.assertIn("2026-08-12", str(ctx.exception))

    def test_active_source_is_fetched(self):
        source = {"name": "x", "url": "https://example.invalid/README.md", "type": "markdown", "description": "d"}
        with mock.patch.object(cm, "fetch_text", return_value="## H\n- [A](https://a.example) - b\n") as fetch:
            entries = cm.fetch_and_extract_source(source)
        fetch.assert_called_once()
        self.assertEqual([e["name"] for e in entries], ["A"])

    def test_ccplugins_is_archived_and_kept_in_the_list(self):
        by_name = {s["name"]: s for s in cm.SOURCES}
        self.assertIn("awesome-claude-code-plugins", by_name)
        self.assertIn("archived", by_name["awesome-claude-code-plugins"])
        self.assertNotIn("archived", by_name["awesome-claude-code"])


if __name__ == "__main__":
    unittest.main()
