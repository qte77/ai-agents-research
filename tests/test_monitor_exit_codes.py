"""Exit-code contract for the monitor entry scripts (plan 0024 row N511).

0 = nothing new, 1 = new items, 2 = error. Workflows read 1 as "new content",
so a script that fails must exit 2, never 1. `run_main` is tested as a unit;
the entry scripts run as subprocesses because the bug lives in their
`if __name__ == "__main__"` wiring, which importing `main()` would skip.
Each case fails before any network call.

Run: python3 -m unittest discover -s tests
"""
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / ".github" / "scripts"
sys.path.insert(0, str(SCRIPTS / "lib"))

import monitor_utils as mu  # noqa: E402


def exit_code(fn) -> int:
    """The code the process would exit with for `sys.exit(mu.run_main(fn, "t"))`."""
    # Reason: keep the ::error:: lines out of the test log, where CI would show them as annotations.
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            code = mu.run_main(fn, "t")
        except SystemExit as exc:
            code = exc.code
    return 0 if code is None else code


def raise_(exc):
    def fn():
        raise exc

    return fn


class RunMainTests(unittest.TestCase):
    def test_int_codes_pass_through(self):
        for code in (0, 1, 2):
            self.assertEqual(exit_code(lambda c=code: c), code)

    def test_none_is_0_and_bools_are_0_or_1(self):
        self.assertEqual(exit_code(lambda: None), 0)
        self.assertEqual(exit_code(lambda: False), 0)
        self.assertEqual(exit_code(lambda: True), 1)

    def test_an_exception_exits_2_not_1(self):
        self.assertEqual(exit_code(raise_(RuntimeError("bug"))), 2)
        self.assertEqual(exit_code(raise_(KeyError("k"))), 2)

    def test_int_system_exit_passes_through(self):
        for code in (0, 1, 2):
            self.assertEqual(exit_code(raise_(SystemExit(code))), code)

    def test_a_text_system_exit_exits_2_not_1(self):
        # sys.exit("message") exits 1 by default, which workflows read as "new".
        self.assertEqual(exit_code(raise_(SystemExit("ERROR: no input"))), 2)


class EntryScriptTests(unittest.TestCase):
    def run_script(self, name: str, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPTS / name), *args],
            capture_output=True, text=True, timeout=60, check=False,
        )

    def test_m365_drift_with_an_empty_watch_list_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            state.write_text("{}\n", encoding="utf-8")
            result = self.run_script("m365-drift-monitor.py", "--state-file", str(state))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("No watch-list entries", result.stderr)

    def test_native_sources_with_a_missing_docs_dir_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "absent"
            result = self.run_script(
                "native-sources-monitor.py", "--native-docs-dir", str(missing),
                "--state-file", str(Path(tmp) / "state.json"),
            )
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("does not exist", result.stderr)

    # The cases below crash inside main() without calling fatal(), so only the
    # sys.exit(run_main(...)) wiring turns them into exit 2.
    def test_m365_drift_crash_on_a_malformed_entry_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            state.write_text('{"https://example.invalid/": {}}\n', encoding="utf-8")
            result = self.run_script("m365-drift-monitor.py", "--state-file", str(state))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("crashed: KeyError", result.stderr)

    def test_plan_reconcile_crash_on_a_missing_plan_exits_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.run_script("plan-reconcile.py", "--plan", str(Path(tmp) / "absent.md"))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("crashed:", result.stderr)


if __name__ == "__main__":
    unittest.main()
