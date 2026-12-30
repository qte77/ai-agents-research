"""Report-only CC surface diff (plan row N526): vendor-side names against the KB, both directions.

Inputs are texts the operator saved: a top-level ``claude --help`` dump, the docs page list
(``llms.txt``), the commands page in Markdown and the upstream CHANGELOG. Nothing is fetched and
nothing is edited. Names are compared as exact tokens, so ``--bg-spare`` in the KB does not cover
``--bg`` and ``/big-bets`` does not cover ``/big``.
"""
import re

CLI_REF_PATH = "docs/cc-native/configuration/CC-cli-reference.md"
TOOLS_PATH = "docs/cc-native/configuration/CC-tools-inventory.md"
DOCS_INDEX_PATH = "docs/cc-native/CC-first-party-docs-index.md"

_SECTION = re.compile(r"^[A-Z][\w ]*:$")
_ENTRY = re.compile(r"^  (\S.*)$")
_FLAG = re.compile(r"(?<![\w-])(--?[A-Za-z0-9][\w-]*)")
_SPAN = re.compile(r"`([^`\n]+)`")
_SPAN_FLAG = re.compile(r"(?<![\w-])(--[A-Za-z0-9][\w-]*|-[A-Za-z])(?![\w-])")
_SPAN_SUBCOMMAND = re.compile(r"^claude\s+([a-z][a-z0-9-]*)(?![\w-])")
_SPAN_SLASH = re.compile(r"^/([a-z][a-z0-9-]*(?::[a-z][a-z0-9-]*)?)(?![\w/.:-])")
_SHORT_FLAG = re.compile(r"^-[A-Za-z]$")
_VERSION_HEADING = re.compile(r"^#{1,3} \[?v?\d+\.\d+", re.MULTILINE)
_DOCS_URL = re.compile(r"https?://code\.claude\.com/docs/en/([A-Za-z0-9/_.-]+)")


def _help_entries(text: str):
    """(section, entry) for each entry line of a ``claude --help`` dump.

    Only entry lines count: two spaces, then the entry, then two or more spaces before the
    description. Wrapped description lines are indented further and are skipped, so flags named in
    prose are never taken for options.
    """
    section = ""
    for line in text.splitlines():
        if _SECTION.match(line.rstrip()):
            section = line.rstrip()
            continue
        match = _ENTRY.match(line)
        if match:
            yield section, re.split(r"\s{2,}", match.group(1))[0]


def _command_group(entry: str) -> set[str]:
    return {name for name in entry.split()[0].split("|") if name and name != "help"}


def parse_help(text: str) -> tuple[set[str], set[str]]:
    """Flags and subcommands (aliases such as ``plugin|plugins`` as separate names) from a help dump."""
    flags: set[str] = set()
    commands: set[str] = set()
    for section, entry in _help_entries(text):
        if section == "Options:":
            flags.update(_FLAG.findall(re.split(r"\s[<\[]", entry)[0]))
        elif section == "Commands:":
            commands.update(_command_group(entry))
    return flags, commands


def command_aliases(text: str) -> dict[str, set[str]]:
    """Each subcommand name mapped to its whole alias group (``plugins`` -> {plugin, plugins})."""
    aliases: dict[str, set[str]] = {}
    for section, entry in _help_entries(text):
        if section == "Commands:":
            group = _command_group(entry)
            for name in group:
                aliases[name] = group
    return aliases


def _slugs(text: str) -> set[str]:
    slugs = set()
    for raw in _DOCS_URL.findall(text):
        slug = raw.rstrip("/.")
        if slug.endswith(".md"):
            slug = slug[: -len(".md")]
        if slug:
            slugs.add(slug)
    return slugs


def parse_page_list(text: str) -> set[str]:
    """English docs page slugs from ``llms.txt`` (other languages are skipped)."""
    return _slugs(text)


def _slash_names(spans: list[str]) -> set[str]:
    names = set()
    for span in spans:
        match = _SPAN_SLASH.match(span.strip())
        if match:
            names.add(match.group(1))
    return names


def parse_slash_commands(text: str) -> set[str]:
    """Slash command names from the first cell of each table row on the commands page.

    Prose mentions (aliases, typo examples such as ``/adddir``) and paths such as ``/tmp/x`` are
    skipped, so only the page's own command rows count.
    """
    # Reason: argument lists such as `/fast [on\|off]` escape the pipe; drop those first so the
    # cell split does not cut the code span and lose the row.
    rows = [row.replace("\\|", "") for row in text.splitlines() if row.lstrip().startswith("|")]
    first_cells = [row.split("|")[1] for row in rows if row.count("|") >= 2]
    return _slash_names([span for cell in first_cells for span in _SPAN.findall(cell)])


def kb_slash_commands(markdown: str) -> set[str]:
    """Slash command names from any code span of a KB doc (an alias named in prose counts as covered)."""
    return _slash_names(_SPAN.findall(markdown))


def kb_flags(markdown: str) -> set[str]:
    """Every flag token inside a code span of a table row of a KB doc.

    Prose is skipped: the CLI reference names flags it does not cover in a note, and those must
    not count as covered.
    """
    rows = "\n".join(row for row in markdown.splitlines() if row.lstrip().startswith("|"))
    flags = set()
    for span in _SPAN.findall(rows):
        flags.update(_SPAN_FLAG.findall(span))
    return flags


def kb_subcommands(markdown: str) -> set[str]:
    """Subcommand names from code spans of the form ``claude <name> ...``."""
    names = set()
    for span in _SPAN.findall(markdown):
        match = _SPAN_SUBCOMMAND.match(span.strip())
        if match:
            names.add(match.group(1))
    return names


def kb_doc_slugs(markdown: str) -> set[str]:
    """Docs page slugs linked from a KB doc, without anchors, trailing slashes or ``.md``."""
    return _slugs(markdown)


def _key(name: str) -> tuple[str, str]:
    return name.lstrip("-").casefold(), name


def compare(vendor: set[str], kb: set[str]) -> tuple[list[str], list[str]]:
    """(vendor-only, KB-only), each sorted; exact tokens, so a prefix never counts as covered."""
    return sorted(vendor - kb, key=_key), sorted(kb - vendor, key=_key)


_CHANGELOG_PATTERNS = {
    "flags": lambda name: rf"(?<![\w-]){re.escape(name)}(?![\w-])",
    "subcommands": lambda name: rf"\bclaude\s+{re.escape(name)}(?![\w-])",
    # Reason: `/run/user` or `/project.json` are paths; a sentence-ending period still counts.
    "slash commands": lambda name: rf"(?<![\w/.-])/{re.escape(name)}(?![\w-]|[/.:]\w)",
}


def looks_like_changelog(text: str) -> bool:
    """True when the text has at least one version heading such as ``## 2.1.300``."""
    return bool(_VERSION_HEADING.search(text))


def not_in_changelog(groups: dict[str, set[str]], changelog: str,
                     aliases: dict[str, set[str]] | None = None) -> dict[str, list[str]]:
    """Per kind, the names the changelog never mentions (flags as tokens, ``claude <name>``, ``/<name>``).

    Single-letter flags are skipped: other tools' commands in entries (``ulimit -d``, ``grep -v``)
    would count as present. A subcommand counts as present when any name of its alias group is.
    """
    aliases = aliases or {}

    def mentioned(kind: str, name: str) -> bool:
        names = aliases.get(name, {name}) if kind == "subcommands" else {name}
        return any(re.search(_CHANGELOG_PATTERNS[kind](alias), changelog) for alias in names)

    return {
        kind: sorted((name for name in names
                      if not (kind == "flags" and _SHORT_FLAG.match(name)) and not mentioned(kind, name)),
                     key=_key)
        for kind, names in groups.items()
    }


def _names(items: list[str]) -> str:
    return ", ".join(f"`{item}`" for item in items) if items else "None."


def _pair(lines: list[str], prep: str, vendor: str, kb: str, only_vendor: list[str],
          only_kb: list[str]) -> None:
    lines += [f"### {prep} {vendor}, not in {kb} ({len(only_vendor)})", "", _names(only_vendor), "",
              f"### In {kb}, not {prep.lower()} {vendor} ({len(only_kb)})", "", _names(only_kb), ""]


def build_report(*, help_text: str | None, pages_text: str | None, commands_text: str | None,
                 changelog_text: str | None, cli_ref: str, tools: str, docs_index: str) -> str:
    """Markdown report; each comparison lists both directions separately (KB-only items are not errors)."""
    lines = ["# CC surface diff (report only)", "",
             "Compares saved vendor texts with the KB and changes nothing. Exact names only: a longer "
             "name in the KB does not cover a shorter one.", ""]
    groups: dict[str, set[str]] = {}
    if help_text is not None:
        flags, commands = parse_help(help_text)
        groups["flags"], groups["subcommands"] = flags, commands
        lines += ["## CLI flags", "",
                  "Compared: top-level `claude --help` only. Flags of subcommands such as `claude mcp` "
                  "are not in the dump, so the CLI reference is expected to list more. Only table rows "
                  "of the CLI reference count; flags named in its prose do not.", ""]
        _pair(lines, "In", "`claude --help`", "the CLI reference", *compare(flags, kb_flags(cli_ref)))
        lines += ["## Subcommands", ""]
        _pair(lines, "In", "`claude --help`", "the CLI reference", *compare(commands, kb_subcommands(cli_ref)))
    else:
        lines += ["CLI flags and subcommands: not checked (no help dump given).", ""]
    if pages_text is not None:
        lines += ["## Docs pages", ""]
        _pair(lines, "In", "the docs page list", "the docs index",
              *compare(parse_page_list(pages_text), kb_doc_slugs(docs_index)))
    else:
        lines += ["Docs pages: not checked (no page list given).", ""]
    if commands_text is not None:
        slash = parse_slash_commands(commands_text)
        groups["slash commands"] = slash
        lines += ["## Slash commands", ""]
        _pair(lines, "On", "the commands page", "the tools inventory", *compare(slash, kb_slash_commands(tools)))
        lines += ["Only the first cell of each table row counts on the commands page, so an alias it names "
                  "in a description shows up here as in the tools inventory only.", ""]
    else:
        lines += ["Slash commands: not checked (no commands page given).", ""]
    if changelog_text is not None and not groups:
        lines += ["Changelog: not checked (needs a help dump or the commands page).", ""]
    elif changelog_text is not None:
        lines += ["## In no changelog entry", "",
                  "Vendor names the changelog never mentions: long flags as exact tokens (single "
                  "letters are skipped), subcommands as `claude <name>` (one alias is enough), slash "
                  "commands as `/<name>`. Docs pages are not checked against it.", ""]
        aliases = command_aliases(help_text) if help_text is not None else {}
        for kind, missing in not_in_changelog(groups, changelog_text, aliases).items():
            lines += [f"### {kind[0].upper()}{kind[1:]} ({len(missing)})", "", _names(missing), ""]
    else:
        lines += ["Changelog: not checked (no changelog given).", ""]
    return "\n".join(lines).rstrip() + "\n"
