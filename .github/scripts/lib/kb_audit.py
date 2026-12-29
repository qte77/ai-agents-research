"""Pure logic of the report-only KB hygiene audit, ``make audit`` (plan row N457).

No git, file IO or exit codes here (``kb-audit.py`` does that): every check takes ``{path: text}``,
so it is unit-testable. Only what the CI checks do not cover is audited; links, anchors, hubs,
abbreviations and frontmatter belong to ``check_coverage``, ``check_status`` and
``check_frontmatter``. All heuristics are deliberately simple and may report false positives.
"""

import posixpath
import re
from datetime import date
from urllib.parse import unquote, urlsplit

from lib.doc_graph import extract_links, resolve

GLOSSARY = "docs/glossary.md"

_EXCLUDED_DIRS = ("docs/archive/", "docs/plans/", "docs/learnings/")
_RXIV_MONTH = re.compile(r"^docs/research/rxiv-agentic-papers/\d{4}-\d{2}\.md$")

_FRONTMATTER = re.compile(r"\A---[ \t]*\n.*?\n---[ \t]*(?=\n|\Z)", re.DOTALL)
_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
_FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
_REF_DEF = re.compile(r"^\s*\[([^\]]+)\]:\s*(\S+)")
_INLINE_CODE = re.compile(r"(?<!`)`(?!`)[^`\n]*`(?!`)")  # never eats a ``` fence
_BLOCK_START = re.compile(r"^(?:[-*+]|\d+\.)\s")
_LINK_TARGET = re.compile(r"\](?:\([^)\n]*\)|\[[^\]\n]*\])")
_WORD = re.compile(r"\w+")

_PARENTHESIS = re.compile(r"\(([^)]*)\)")
# "read DATE", "re-read DATE", "read DATE and DATE"; other dates beside them are not read dates.
_READ = re.compile(r"\bread\s+\d{4}-\d{2}-\d{2}(?:\s*(?:,|and)\s*\d{4}-\d{2}-\d{2})*")
_ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_NUMBER = r"(?<![\w.])\d(?:[\d,.]*\d)?\s?[kKmMbB]?\+?"
_FIGURES = re.compile(
    r"\$\d(?:[\d,.]*\d)?(?:[kKmMbB]\b)?"  # price
    rf"|{_NUMBER}(?:\s*★|\s+(?:GitHub\s+)?stars?\b)"  # star count
    r"|★\s*\d(?:[\d,.]*\d)?[kKmM]?"
    rf"|{_NUMBER}\s+(?:(?:million|billion|thousand|weekly|monthly|daily|total|npm|PyPI)\s+){{0,3}}downloads?\b"
)

_DEFINITION = re.compile(r"^\s*(?:(?:[-*+]|\d+\.)\s+)?\*\*([^*]+)\*\*(.*)$")
_DEFINES = re.compile(r"^\s*(?:—|–|-\s|:|is\b|are\b)")
_PARENS = re.compile(r"\s*\([^)]*\)")
_GLOSSARY_LINK = re.compile(r"\[[^\]]*\](?:\[([^\]]+)\]|\(([^)\s]+)\))")


def in_scope(path: str) -> bool:
    """Markdown under docs/, without the archive, plans, learnings mirrors and rxiv month files."""
    return (path.startswith("docs/") and path.endswith(".md")
            and not path.startswith(_EXCLUDED_DIRS) and not _RXIV_MONTH.match(path))


def _strip_hidden(text: str) -> str:
    """Blank the frontmatter and HTML comments, keeping every newline."""
    for pattern in (_FRONTMATTER, _COMMENT):
        text = pattern.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    return text


def body_lines(text: str) -> list[str]:
    """The prose, one entry per source line: non-prose is blanked so line numbers still match."""
    out, fence = [], None
    for line in _strip_hidden(text).splitlines():
        m = _FENCE.match(line)
        if m and fence is None:
            fence = m.group(1)
        elif m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
            fence = None
        elif fence is None and not _REF_DEF.match(line):
            out.append(_INLINE_CODE.sub("", line))
            continue
        out.append("")
    return out


def _blocks(text: str) -> list[tuple[int, str]]:
    """``(first line, text)`` per paragraph; list items, headings and table rows each start one."""
    blocks: list[tuple[int, list[str]]] = []
    open_block = False
    for lineno, line in enumerate(body_lines(text), start=1):
        stripped = line.strip()
        if not stripped:
            open_block = False
            continue
        alone = stripped.startswith(("|", "#"))
        if alone or not open_block or _BLOCK_START.match(stripped):
            blocks.append((lineno, [line]))
        else:
            blocks[-1][1].append(line)
        open_block = not alone
    # Reason: link targets and ref labels are not prose; dropping them never removes a newline.
    return [(start, _LINK_TARGET.sub("]", "\n".join(lines))) for start, lines in blocks]


def _line_of(start: int, block: str, offset: int) -> int:
    return start + block.count("\n", 0, offset)


# -- 1: near-duplicate paragraphs --

def near_duplicates(docs: dict[str, str], shingle: int = 8, threshold: float = 0.8,
                    min_words: int = 40) -> list[tuple[float, str, int, str, int]]:
    """``(jaccard, path_a, line_a, path_b, line_b)`` for similar paragraphs of two different docs."""
    paragraphs: list[tuple[str, int, set]] = []
    index: dict[tuple, list[int]] = {}
    pairs = []
    for path in sorted(docs):
        for start, block in _blocks(docs[path]):
            tokens = _WORD.findall(block.lower())
            if block.lstrip().startswith(("|", "#")) or len(tokens) < max(min_words, shingle):
                continue
            shingles = {tuple(tokens[i:i + shingle]) for i in range(len(tokens) - shingle + 1)}
            # Reason: an inverted index compares only paragraphs sharing a shingle, not all pairs.
            shared: dict[int, int] = {}
            for s in shingles:
                for other in index.get(s, ()):
                    shared[other] = shared.get(other, 0) + 1
                index.setdefault(s, []).append(len(paragraphs))
            for other, common in shared.items():
                other_path, other_start, other_shingles = paragraphs[other]
                score = common / (len(shingles) + len(other_shingles) - common)
                if other_path != path and score >= threshold:
                    pairs.append((score, other_path, other_start, path, start))
            paragraphs.append((path, start, shingles))
    return sorted(pairs, key=lambda p: (-p[0], p[1:]))


# -- 2: terms defined outside their glossary owner --

def glossary_owners(text: str) -> dict[str, tuple[str, set]]:
    """``lowercased term or expansion -> (term, owner paths)`` from the docs/glossary.md tables.

    A Term cell loses its parentheticals and backticks and is split on commas, so a shared-suffix
    list ("Prompt, context, ... engineering") yields fragments. The owner is the link target
    (ref label or inline), not the link text; rows with several links have several owners.
    """
    refs = {m.group(1): m.group(2) for line in text.splitlines() if (m := _REF_DEF.match(line))}
    owners: dict[str, tuple[str, set]] = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 3:
            continue
        paths = set()
        for label, inline in _GLOSSARY_LINK.findall(cells[2]):
            hit = resolve(GLOSSARY, inline or refs.get(label, ""))
            if hit:
                paths.add(hit[0])
        if not paths:
            continue
        terms = [t.strip() for t in _PARENS.sub("", cells[0]).replace("`", "").split(",")]
        names = [(t, t) for t in terms]
        for part in cells[1].split(";"):
            abbr, eq, full = (s.strip() for s in part.partition("="))
            alias, term = (full, abbr) if eq else (abbr, terms[0])
            names.append((_PARENS.sub("", alias), term))
        for alias, term in names:
            if alias and alias != "—":
                owners.setdefault(alias.lower(), (term, set()))[1].update(paths)
    return owners


def outside_definitions(docs: dict[str, str], owners: dict) -> list[tuple[str, int, str]]:
    """``(path, line, term)`` for definition-shaped lines in a doc that does not own the term.

    Definition-shaped: the line (optionally a list item) starts with the bold term, followed by a
    dash, colon (inside or outside the bold), "is" or "are". The bold text must equal the term or
    its expansion, optionally with a parenthetical.
    """
    hits = []
    for path in sorted(docs):
        for lineno, line in enumerate(body_lines(docs[path]), start=1):
            m = _DEFINITION.match(line)
            if not m:
                continue
            bold = m.group(1).strip()
            if not (bold.endswith(":") or _DEFINES.match(m.group(2))):
                continue
            name = _PARENS.sub("", bold.rstrip(":")).strip().lower()
            if name in owners and path != GLOSSARY and path not in owners[name][1]:
                hits.append((path, lineno, owners[name][0]))
    return hits


# -- 3: overlong docs --

def word_count(text: str) -> int:
    """Words in the body: frontmatter, comments, ref definitions and ``## Sources`` excluded."""
    total, in_sources = 0, False
    for line in _strip_hidden(text).splitlines():
        if line.startswith(("# ", "## ")):
            in_sources = line.rstrip() == "## Sources"
        if not in_sources and not _REF_DEF.match(line):
            total += sum(1 for token in line.split() if _WORD.search(token))
    return total


def overlong(docs: dict[str, str], max_words: int) -> list[tuple[int, str]]:
    """``(words, path)`` for docs above ``max_words``, longest first."""
    counts = ((word_count(text), path) for path, text in docs.items())
    return sorted((c for c in counts if c[0] > max_words), key=lambda c: (-c[0], c[1]))


# -- 4: volatile claims --

def _read_notes(block: str) -> list[tuple[int, date]]:
    """``(offset, latest read date)`` for each parenthesis that holds a "read DATE" note."""
    notes = []
    for group in _PARENTHESIS.finditer(block):
        dates = []
        for note in _READ.finditer(group.group(1)):
            for token in _ISO_DATE.findall(note.group(0)):
                try:
                    dates.append(date.fromisoformat(token))
                except ValueError:
                    continue  # not a calendar date, e.g. a version-like 2025-13-40
        if dates:
            notes.append((group.start(), max(dates)))
    return notes


def stale_reads(docs: dict[str, str], today: date, max_age_days: int) -> list[tuple[str, int, str]]:
    """``(path, line, date)`` for ``(... read DATE ...)`` notes older than ``max_age_days``.

    With several dates in one note (a re-read) only the latest counts.
    """
    hits = []
    for path in sorted(docs):
        for start, block in _blocks(docs[path]):
            hits.extend((path, _line_of(start, block, offset), read.isoformat())
                        for offset, read in _read_notes(block) if (today - read).days > max_age_days)
    return hits


def unmarked_figures(docs: dict[str, str]) -> list[tuple[str, int, str]]:
    """``(path, line, figure)`` for star counts, download counts and ``$`` prices with no read date.

    A read note anywhere in the same paragraph, list item or table row covers the
    figure, because prose is hard-wrapped. Bare numbers in a "Stars" column are not detected.
    """
    hits = []
    for path in sorted(docs):
        for start, block in _blocks(docs[path]):
            if _read_notes(block):
                continue
            hits.extend((path, _line_of(start, block, m.start()), " ".join(m.group(0).split()))
                        for m in _FIGURES.finditer(block))
    return hits


# -- 5: dead relative links under .claude/ --

def dead_links(files: dict[str, str], exists) -> list[tuple[str, int, str]]:
    """``(path, line, target)`` for relative links whose target ``exists(repo path)`` rejects."""
    hits = []
    for path in sorted(files):
        for target, lineno in extract_links(_INLINE_CODE.sub("", files[path])):
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path or parts.path.startswith("/"):
                continue
            resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(parts.path)))
            if not exists(resolved):
                hits.append((path, lineno, target))
    return hits


# -- report --

def render_report(sections: list[tuple[str, str, list[str]]]) -> str:
    """Markdown report from ``(title, summary noun, finding lines)`` per check."""
    summary = ", ".join(f"{len(items)} {noun}" for _, noun, items in sections)
    out = ["# KB audit (report only)", "", f"Summary: {summary}"]
    for title, _, items in sections:
        out += ["", f"## {title} ({len(items)})", ""]
        out += [f"- {item}" for item in items] or ["None."]
    return "\n".join(out)
