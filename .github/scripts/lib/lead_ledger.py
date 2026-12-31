"""Lead ledger: each lead the monitors or a triage turned up, and its trajectory over time.

The ledger is a JSONL file, one object per line, with exactly these fields:

- ``id``: for a GitHub repository, its lowercase ``owner/repo``; for anything else, the cleaned
  URL from :func:`lead_id` (https, lowercase host without ``www.``, no port 80 or 443, no fragment,
  ``utm_*`` query keys or trailing slash; other github.com pages also get a lowercase path)
- ``kind``: one of KINDS; ``repo`` exactly when the id is an ``owner/repo`` slug
- ``status``: one of STATUSES
- ``first_seen``: YYYY-MM-DD, the date of the first sighting
- ``seen``: the sightings, oldest first, each ``{"date": "YYYY-MM-DD", "by": <source>, "stars": <int or null>}``;
  ``by`` names the monitor or the triage that saw the lead, ``stars`` is set for repositories only

The kinds: ``repo`` (a GitHub repository), ``paper``, ``product`` (a product or service page),
``page`` (any other page: a post, a doc, a concept's write-up).

The statuses: ``new`` (seen, not yet worked), then the triage outcomes from CONTRIBUTING's
"Working monitor issues and triage PRs": ``folded``, ``covered``, ``routed``, ``parked``, ``dropped``.

Pure parsing, validation and update logic; I/O lives in lead-ledger.py.
"""
import copy
import json
import re
from datetime import date
from urllib.parse import urlsplit

from lib.monitor_utils import repo_slug
from lib.reassess_ledger import CONTROL_RE

KINDS = ("repo", "paper", "product", "page")
STATUSES = ("new", "folded", "covered", "routed", "parked", "dropped")
FIELDS = ("id", "kind", "status", "first_seen", "seen")
SIGHTING_FIELDS = ("date", "by", "stars")
DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


def lead_id(url: object) -> str:
    """The ledger id for a URL: a repository root gives ``owner/repo``, any other web URL its
    cleaned form. Non-web, scheme-less, malformed or non-string input gives "", and so does a
    URL whose cleaned form would clean to something else again (``www.www.``, a port on a
    repository root)."""
    if not isinstance(url, str):
        return ""
    cleaned = _clean(url.strip())
    # Reason: ids are permanent keys, so an id must give itself back when cleaned again.
    again = cleaned if "://" in cleaned else f"https://github.com/{cleaned}"
    return cleaned if cleaned and _clean(again) == cleaned else ""


def _clean(url: str) -> str:
    if "\\" in url:
        return ""  # Reason: browsers read "\\" as "/", urllib does not, so the host is ambiguous.
    slug = repo_slug(url)
    if slug:
        return slug
    try:
        parsed = urlsplit(url)
        host = parsed.hostname
        port = parsed.port
    except ValueError:
        return ""
    if parsed.scheme.lower() not in ("http", "https") or not host:
        return ""
    host = host.removeprefix("www.")
    path = parsed.path.rstrip("/")
    if host == "github.com":
        path = path.lower()
    if port not in (None, 80, 443):
        host = f"{host}:{port}"
    # Reason: a query can name the page (watch?v=, item?id=), so keep it; drop only utm_* trackers.
    query = "&".join(p for p in parsed.query.split("&") if p and not p.lower().startswith("utm_"))
    return f"https://{host}{path}" + (f"?{query}" if query else "")


def _is_slug(value: str) -> bool:
    return not value.startswith("https://")


def _valid_date(value: object) -> bool:
    if not isinstance(value, str) or not DATE_RE.fullmatch(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _text_error(name: str, value: object) -> str | None:
    if not isinstance(value, str) or not value.strip():
        return f"'{name}' must be a non-empty string"
    if CONTROL_RE.search(value):
        return f"'{name}' contains a newline or control character"
    return None


def _id_error(lead: str, kind: str) -> str | None:
    if _is_slug(lead):
        # Reason: round-trip through a repository URL so case, site sections and stray paths fail.
        if lead_id(f"https://github.com/{lead}") != lead:
            return f"id '{lead}' is not a lowercase owner/repo slug"
    elif lead_id(lead) != lead:
        return f"id '{lead}' is not a cleaned URL (expected '{lead_id(lead)}')"
    if (kind == "repo") != _is_slug(lead):
        return f"id '{lead}' does not fit kind '{kind}'"
    return None


def _sighting_error(n: int, s: object, kind: str) -> str | None:
    if not isinstance(s, dict):
        return f"seen {n}: not a JSON object"
    extra = sorted(set(s) - set(SIGHTING_FIELDS))
    missing = [f for f in SIGHTING_FIELDS if f not in s]
    if extra or missing:
        return f"seen {n}: unknown field {extra[0]!r}" if extra else f"seen {n}: missing field '{missing[0]}'"
    if not _valid_date(s["date"]):
        return f"seen {n}: bad date {s['date']!r}"
    problem = _text_error("by", s["by"])
    if problem:
        return f"seen {n}: {problem}"
    stars = s["stars"]
    if kind == "repo":
        if stars is not None and (isinstance(stars, bool) or not isinstance(stars, int) or stars < 0):
            return f"seen {n}: 'stars' must be a whole number from 0, or null"
    elif stars is not None:
        return f"seen {n}: 'stars' is for repositories only, so it must be null"
    return None


def _entry_error(obj: dict) -> str | None:
    """The first problem with an entry, or None if it is valid."""
    extra = sorted(set(obj) - set(FIELDS))
    if extra:
        return f"unknown field {extra[0]!r}"
    for f in FIELDS:
        if f not in obj:
            return f"missing field '{f}'"
    for f in ("id", "kind", "status", "first_seen"):
        problem = _text_error(f, obj[f])
        if problem:
            return problem
    if obj["kind"] not in KINDS:
        return f"unknown kind '{obj['kind']}'"
    if obj["status"] not in STATUSES:
        return f"unknown status '{obj['status']}'"
    if not _valid_date(obj["first_seen"]):
        return f"bad date {obj['first_seen']!r} in first_seen"
    problem = _id_error(obj["id"], obj["kind"])
    if problem:
        return problem
    seen = obj["seen"]
    if not isinstance(seen, list) or not seen:
        return "'seen' must be a non-empty list"
    for n, s in enumerate(seen, start=1):
        problem = _sighting_error(n, s, obj["kind"])
        if problem:
            return problem
    dates = [s["date"] for s in seen]
    if dates != sorted(dates):
        return "seen: sightings out of order, oldest must come first"
    if dates[0] != obj["first_seen"]:
        return f"first_seen '{obj['first_seen']}' is not the first sighting's date '{dates[0]}'"
    return None


def parse_ledger(text: str) -> tuple[list[dict], list[str]]:
    """Parse ledger text into (entries, errors). Invalid lines are reported, not returned."""
    entries: list[dict] = []
    errors: list[str] = []
    ids: set[str] = set()
    # Reason: split on "\n" only, as reassess_ledger does; str.splitlines() also splits on U+2028.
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
        problem = _entry_error(obj)
        if problem:
            errors.append(f"line {n}: {problem}")
            continue
        if obj["id"] in ids:
            errors.append(f"line {n}: duplicate id '{obj['id']}'")
            continue
        ids.add(obj["id"])
        entries.append(obj)
    return entries, errors


def record(
    entries: list[dict],
    url: str,
    kind: str,
    by: str,
    day: date,
    stars: int | None = None,
    status: str | None = None,
) -> list[dict]:
    """Return a copy of ``entries`` with one sighting of ``url`` added.

    A new lead starts with status ``new`` unless ``status`` is given. A repeat sighting on the
    same day by the same source replaces that sighting. Raises ValueError on bad input or a
    sighting older than the lead's last one.
    """
    lead = lead_id(url)
    if not lead:
        raise ValueError(f"not a web URL: {url!r}")
    if status is not None and status not in STATUSES:
        raise ValueError(f"unknown status {status!r}")
    sighting = {"date": day.isoformat(), "by": by, "stars": stars}
    candidate = {"id": lead, "kind": kind, "status": status or "new", "first_seen": day.isoformat(),
                 "seen": [sighting]}
    problem = _entry_error(candidate)
    if problem:
        raise ValueError(problem)

    out = copy.deepcopy(entries)
    for entry in out:
        if entry["id"] != lead:
            continue
        if entry["kind"] != kind:
            raise ValueError(f"'{lead}' is recorded as kind '{entry['kind']}', not '{kind}'")
        last = entry["seen"][-1]
        same = [i for i, s in enumerate(entry["seen"]) if (s["date"], s["by"]) == (sighting["date"], by)]
        if same:
            entry["seen"][same[0]] = sighting
        elif sighting["date"] < last["date"]:
            raise ValueError(f"sighting {sighting['date']} is older than the last one, {last['date']}")
        else:
            entry["seen"].append(sighting)
        if status:
            entry["status"] = status
        return out
    out.append(candidate)
    return out


def dump_ledger(entries: list[dict]) -> str:
    """Ledger text, one entry per line in field order; "" for no entries."""
    return "".join(json.dumps({f: e[f] for f in FIELDS}) + "\n" for e in entries)
