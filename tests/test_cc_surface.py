"""Unit tests for lib/cc_surface.py and its CLI: the report-only CC surface diff (plan row N526)."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / ".github" / "scripts"
sys.path.insert(0, str(SCRIPTS))

from lib import cc_surface as cs  # noqa: E402

HELP = """Usage: claude [options] [command] [prompt]

Claude Code - starts an interactive session by default, use -p/--print for
non-interactive output

Arguments:
  prompt                                Your prompt

Options:
  --add-dir <directories...>            More directories Claude can access
  --bg                                  Start in the background; see also
                                        --bg-spare and --wrapped-only
  -c, --continue                        Continue the most recent conversation
  -d, --debug [filter]                  Enable debug mode
  --bar                                 Like --mentioned-only but shorter
  --a-very-long-option-name-that-fills-the-column <value>
                                        Description on its own line
  -h, --help                            Display help for command

Commands:
  agents [options]                      Manage background agents
  attach <id|name>                      Open a background session. <id> is
                                        what `claude --bg` prints
  plugin|plugins                        Manage Claude Code plugins
  help [command]                        display help for command
"""

PAGES = """# Claude Code Docs

## Docs

- [Overview](https://code.claude.com/docs/en/overview.md): What it is
- [CLI reference](https://code.claude.com/docs/en/cli-reference.md): Flags
- [Agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop.md): SDK
- [Übersicht](https://code.claude.com/docs/de/overview.md): German copy
"""

COMMANDS = """# Commands

| Command | Purpose |
|---|---|
| `/add-dir <path>` | Add a directory |
| `/big` | A short one |
| `/fast [on\\|off]` | Toggle; an escaped pipe in the first cell |
| `/buddy` | The pet; alias `/pet` |
| `/ship:review` | A namespaced command |
Paths such as `/tmp/x`, typo examples such as `/adddir` and prose like
/notacommand are not commands.
"""

CLI_REF = """# CLI reference

| Flag | Description |
|---|---|
| `-c`, `--continue` | Resume |
| `--bg-spare` | Keep a spare |
| `--gone` | Removed flag still listed |

This page is a subset: the live reference also documents `--bar` and `--add-dir`.

| Command | Description |
|---|---|
| `claude agents` | List agents |
| `claude mcp login <server>` | Log in |
| `claude -p "query"` | Print mode |
"""

TOOLS = """# Tools

| Command | Purpose |
|---|---|
| `/big-bets [area]` | Ranked bets |
| `/buddy` | Pet |
| `/old-one` | Gone |
"""

DOCS_INDEX = """# Docs index

- [Overview](https://code.claude.com/docs/en/overview)
- [Loop](https://code.claude.com/docs/en/agent-sdk/agent-loop.md#steps)
- [Old](https://code.claude.com/docs/en/removed-page/)
"""

CHANGELOG = """# Changelog

## 2.1.300
- Added `--bg-spare` to keep a warm session
- Added `claude agents` to list background sessions
- `claude plugins` now lists versions
- New `/buddy` command for the season
- Fixed -c resuming the wrong conversation
"""


class ParseHelpTest(unittest.TestCase):
    def setUp(self):
        self.flags, self.commands = cs.parse_help(HELP)

    def test_option_entries_short_and_long(self):
        for flag in ("--add-dir", "--bg", "-c", "--continue", "-d", "--debug", "--bar",
                     "--a-very-long-option-name-that-fills-the-column", "-h", "--help"):
            self.assertIn(flag, self.flags)

    def test_descriptions_and_wrapped_lines_do_not_add_flags(self):
        # Reason: flags named in prose (same line or a wrapped line) are not options of their own.
        for flag in ("--bg-spare", "--wrapped-only", "--mentioned-only", "-p", "--print"):
            self.assertNotIn(flag, self.flags)
        self.assertEqual(len(self.flags), 10)

    def test_commands_with_aliases_and_no_help(self):
        self.assertEqual(self.commands, {"agents", "attach", "plugin", "plugins"})

    def test_text_without_sections_parses_to_nothing(self):
        self.assertEqual(cs.parse_help("just prose --flag here\n"), (set(), set()))


class ParsePageListTest(unittest.TestCase):
    def test_english_slugs_only_without_extension(self):
        self.assertEqual(cs.parse_page_list(PAGES),
                         {"overview", "cli-reference", "agent-sdk/agent-loop"})


class ParseSlashCommandsTest(unittest.TestCase):
    def test_first_cell_of_table_rows_only(self):
        self.assertEqual(cs.parse_slash_commands(COMMANDS),
                         {"add-dir", "big", "buddy", "fast", "ship:review"})

    def test_kb_side_counts_any_code_span(self):
        self.assertEqual(cs.kb_slash_commands(TOOLS + "Alias: `/bb`.\n"),
                         {"big-bets", "buddy", "old-one", "bb"})

    def test_namespaced_name_does_not_cover_its_prefix(self):
        self.assertEqual(cs.kb_slash_commands("`/design:sync` and `/run/user`\n"), {"design:sync"})


class KbParsersTest(unittest.TestCase):
    def test_kb_flags_are_exact_tokens_from_table_rows_only(self):
        # Reason: a prose note naming what the page does not cover must not count as coverage.
        self.assertEqual(cs.kb_flags(CLI_REF), {"-c", "--continue", "--bg-spare", "--gone", "-p"})

    def test_kb_subcommands(self):
        self.assertEqual(cs.kb_subcommands(CLI_REF), {"agents", "mcp"})

    def test_kb_doc_slugs_normalized(self):
        self.assertEqual(cs.kb_doc_slugs(DOCS_INDEX),
                         {"overview", "agent-sdk/agent-loop", "removed-page"})


class CompareTest(unittest.TestCase):
    def test_prefix_does_not_count_as_covered(self):
        # Reason: the KB knowing --bg-spare says nothing about --bg (the 2026-12-29 gap).
        only_vendor, only_kb = cs.compare({"--bg", "-c"}, {"--bg-spare", "-c"})
        self.assertEqual(only_vendor, ["--bg"])
        self.assertEqual(only_kb, ["--bg-spare"])

    def test_slash_prefix_does_not_count_as_covered(self):
        only_vendor, _ = cs.compare(cs.parse_slash_commands(COMMANDS), cs.kb_slash_commands(TOOLS))
        self.assertEqual(only_vendor, ["add-dir", "big", "fast", "ship:review"])


class ChangelogTest(unittest.TestCase):
    def test_names_missing_from_changelog(self):
        missing = cs.not_in_changelog(
            {"flags": {"--bg", "--bg-spare", "-c"}, "subcommands": {"agents", "attach"},
             "slash commands": {"buddy", "big"}},
            CHANGELOG,
        )
        self.assertEqual(missing, {"flags": ["--bg"], "subcommands": ["attach"],
                                   "slash commands": ["big"]})

    def test_single_letter_flags_are_not_checked(self):
        # Reason: `ulimit -d` or `grep -v` in an entry would count as the CLI's own -d or -v.
        missing = cs.not_in_changelog({"flags": {"-z", "--zeta"}}, CHANGELOG)
        self.assertEqual(missing, {"flags": ["--zeta"]})

    def test_alias_present_covers_the_whole_group(self):
        aliases = cs.command_aliases(HELP)
        self.assertEqual(aliases["plugins"], {"plugin", "plugins"})
        missing = cs.not_in_changelog({"subcommands": {"plugin", "plugins", "attach"}},
                                      "## 2.1.1\n- `claude plugin` lists plugins\n", aliases)
        self.assertEqual(missing, {"subcommands": ["attach"]})

    def test_paths_are_not_slash_commands(self):
        log = "## 2.1.1\n- Fixed /run/user/1000 and /project.json\n- Use /tags.\n"
        missing = cs.not_in_changelog({"slash commands": {"run", "project", "tags"}}, log)
        self.assertEqual(missing, {"slash commands": ["project", "run"]})


class ChangelogGuardTest(unittest.TestCase):
    def test_version_headings_recognized(self):
        self.assertTrue(cs.looks_like_changelog(CHANGELOG))
        self.assertFalse(cs.looks_like_changelog("<html>blocked</html>\n"))


def section(report, heading):
    """Body of the ``###`` section whose heading starts with ``heading``, up to the next heading."""
    body = report.split(heading, 1)[1].split("\n", 1)[1]
    return body.split("\n#", 1)[0]


class RenderReportTest(unittest.TestCase):
    def test_changelog_without_names_to_check_says_why(self):
        report = cs.build_report(help_text=None, pages_text=PAGES, commands_text=None,
                                 changelog_text=CHANGELOG, cli_ref=CLI_REF, tools=TOOLS,
                                 docs_index=DOCS_INDEX)
        self.assertIn("Changelog: not checked (needs a help dump or the commands page)", report)
        self.assertNotIn("no changelog given", report)

    def test_sections_directions_and_labels(self):
        report = cs.build_report(help_text=HELP, pages_text=PAGES, commands_text=None,
                                 changelog_text=None, cli_ref=CLI_REF, tools=TOOLS,
                                 docs_index=DOCS_INDEX)
        self.assertIn("top-level `claude --help` only", report)
        vendor_only = section(report, "### In `claude --help`, not in the CLI reference (")
        kb_only = section(report, "### In the CLI reference, not in `claude --help` (")
        for flag in ("`--bg`", "`--bar`", "`--add-dir`"):
            self.assertIn(flag, vendor_only)
        self.assertNotIn("`--gone`", vendor_only)
        self.assertIn("`--gone`", kb_only)
        self.assertNotIn("`--bg`", kb_only)
        self.assertIn("`cli-reference`", section(report, "### In the docs page list, not in the docs index ("))
        self.assertIn("`removed-page`", section(report, "### In the docs index, not in the docs page list ("))
        self.assertIn("Slash commands: not checked", report)
        self.assertIn("Changelog: not checked", report)

    def test_changelog_section_when_given(self):
        report = cs.build_report(help_text=HELP, pages_text=None, commands_text=COMMANDS,
                                 changelog_text=CHANGELOG, cli_ref=CLI_REF, tools=TOOLS,
                                 docs_index=DOCS_INDEX)
        self.assertIn("## In no changelog entry", report)
        self.assertIn("Docs pages: not checked", report)
        flags = section(report, "### Flags (")
        # Reason: --bg-spare in the changelog must not count for --bg; single letters are skipped.
        self.assertIn("`--bg`", flags)
        self.assertNotIn("`-c`", flags)
        self.assertNotIn("`-h`", flags)
        self.assertIn("`attach`", section(report, "### Subcommands ("))
        self.assertNotIn("`plugin", section(report, "### Subcommands ("))
        slash = section(report, "### Slash commands (")
        self.assertIn("`big`", slash)
        self.assertNotIn("`buddy`", slash)


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for rel, text in ((cs.CLI_REF_PATH, CLI_REF), (cs.TOOLS_PATH, TOOLS),
                          (cs.DOCS_INDEX_PATH, DOCS_INDEX)):
            path = self.root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        self.help = self.root / "help.txt"
        self.help.write_text(HELP, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPTS / "cc-surface-diff.py"),
                               "--root", str(self.root), *args],
                              capture_output=True, text=True, check=False)

    def test_report_exit_zero(self):
        result = self.run_cli("--help-dump", str(self.help))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("`--bg`", result.stdout)

    def test_no_input_exits_two(self):
        self.assertEqual(self.run_cli().returncode, 2)

    def test_missing_file_exits_two(self):
        self.assertEqual(self.run_cli("--pages", str(self.root / "nope.txt")).returncode, 2)

    def test_dump_that_parses_to_nothing_exits_two(self):
        empty = self.root / "empty.txt"
        empty.write_text("Usage: something else entirely\n", encoding="utf-8")
        result = self.run_cli("--help-dump", str(empty))
        self.assertEqual(result.returncode, 2)
        self.assertIn("no flags", result.stderr)

    def test_changelog_without_version_headings_exits_two(self):
        bad = self.root / "changelog.txt"
        bad.write_text("<html>blocked</html>\n", encoding="utf-8")
        result = self.run_cli("--help-dump", str(self.help), "--changelog", str(bad))
        self.assertEqual(result.returncode, 2)
        self.assertIn("no version headings", result.stderr)

    def test_commands_page_report_and_bad_page(self):
        good = self.root / "commands.md"
        good.write_text(COMMANDS, encoding="utf-8")
        result = self.run_cli("--commands", str(good))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("`ship:review`", result.stdout)
        bad = self.root / "bad.md"
        bad.write_text("<html>blocked</html>\n", encoding="utf-8")
        result = self.run_cli("--commands", str(bad))
        self.assertEqual(result.returncode, 2)
        self.assertIn("no slash commands", result.stderr)

    def test_dump_without_commands_section_exits_two(self):
        part = self.root / "part.txt"
        part.write_text(HELP.split("Commands:")[0], encoding="utf-8")
        result = self.run_cli("--help-dump", str(part))
        self.assertEqual(result.returncode, 2)
        self.assertIn("no subcommands", result.stderr)

    def test_missing_kb_file_exits_two(self):
        (self.root / cs.TOOLS_PATH).unlink()
        self.assertEqual(self.run_cli("--help-dump", str(self.help)).returncode, 2)

    def test_page_list_that_parses_to_nothing_exits_two(self):
        bad = self.root / "pages.txt"
        bad.write_text("<html>blocked</html>\n", encoding="utf-8")
        self.assertEqual(self.run_cli("--pages", str(bad)).returncode, 2)


if __name__ == "__main__":
    unittest.main()
