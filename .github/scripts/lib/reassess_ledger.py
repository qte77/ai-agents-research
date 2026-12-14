"""Reassess ledger: claims parked for a later re-check, and which of them are due.

The ledger is a JSONL file, one object per line, with these fields:

- ``id``: unique slug
- ``state``: one of STATES
- ``due``: YYYY-MM-DD
- ``claim``: what to re-check
- ``where``: the doc that carries the claim
- ``source``: the URL to re-read

The states:

- ``hold``: a claim left unverified or open in a doc; re-read the source when due.
- ``follow-up``: waiting on an outside event (a release, a GA date, a reply); check whether it happened.
- ``resubmission``: a lead that was dropped or deferred; re-run the filter that dropped it.
- ``representment``: a correction or request we sent upstream (an issue, a report); check the response.

Pure parsing and selection logic; I/O lives in reassess-ledger.py.
"""
import json
import re
from datetime import date

STATES = ("hold", "follow-up", "resubmission", "representment")
FIELDS = ("id", "state", "due", "claim", "where", "source")
DUE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
# Reason: field values end up inside a fenced block in the reminder issue and in the job log; a
# newline or other control character could close the fence or start a `::` workflow command.
CONTROL_RE = re.compile(r"[\x00-\x1f\x7f  ]")


def _field_error(obj: dict) -> str | None:
    """The first problem with an object's fields, or None if they are all valid."""
    for f in FIELDS:
        if f not in obj:
            return f"missing field '{f}'"
        value = obj[f]
        if not isinstance(value, str) or not value.strip():
            return f"field '{f}' must be a non-empty string"
        if CONTROL_RE.search(value):
            return f"field '{f}' contains a newline or control character"
    if obj["state"] not in STATES:
        return f"unknown state '{obj['state']}'"
    if not DUE_RE.fullmatch(obj["due"]):
        return f"bad due date '{obj['due']}'"
    return None


def parse_ledger(text: str) -> tuple[list[dict], list[str]]:
    """Parse ledger text into (entries, errors). Invalid lines are reported, not returned."""
    entries: list[dict] = []
    errors: list[str] = []
    seen: set[str] = set()
    # Reason: split on "\n" only; str.splitlines() also splits on U+2028 and similar, which can
    # appear raw inside a JSON string and would report a phantom line.
    for n, line in enumerate(text.split("\n"), start=1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"line {n}: invalid JSON ({e.msg})")
            continue
        if not isinstance(obj, dict):
            errors.append(f"line {n}: not a JSON object")
            continue
        problem = _field_error(obj)
        if problem:
            errors.append(f"line {n}: {problem}")
            continue
        try:
            due = date.fromisoformat(obj["due"])
        except ValueError:
            errors.append(f"line {n}: bad due date '{obj['due']}'")
            continue
        if obj["id"] in seen:
            errors.append(f"line {n}: duplicate id '{obj['id']}'")
            continue
        seen.add(obj["id"])
        entries.append({**obj, "due": due})
    return entries, errors


def due_entries(entries: list[dict], today: date) -> list[dict]:
    """Entries due on or before ``today``, oldest due date first."""
    return sorted((e for e in entries if e["due"] <= today), key=lambda e: (e["due"], e["id"]))


def render_report(due: list[dict], today: date, total: int) -> str:
    """Plain-text report. Always starts with "Ledger:" so callers can tell a report from a crash."""
    lines = [f"Ledger: {len(due)} of {total} entries due on {today.isoformat()}"]
    for e in due:
        late = (today - e["due"]).days
        when = "due today" if late == 0 else f"{late} days overdue"
        lines += [
            "",
            f"- {e['id']} [{e['state']}] {when} (due {e['due'].isoformat()})",
            f"  claim: {e['claim']}",
            f"  where: {e['where']}",
            f"  source: {e['source']}",
        ]
    return "\n".join(lines)
