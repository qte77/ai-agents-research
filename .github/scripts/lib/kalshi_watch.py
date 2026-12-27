"""Pure logic for the weekly Kalshi AI-market watch (plan 0023 row N210).

Kalshi's market data is public (no API key). The monitor lists the series in
``CATEGORIES``, keeps those carrying a tag in ``AI_TAGS`` minus ``EXCLUDED_SERIES``, reads each series'
open markets, and reports the most traded ones, new markets, price moves and
probable first trades since the previous run. The previous prices are kept as a JSON state block in
the monitor's own issue body, so no bot commit is needed between runs.

Every string from the API ends up in an issue body, so tickers are validated,
text goes through :func:`clean_description` (a code span), and settlement
source URLs are reduced to their host, never rendered as links.
"""

from __future__ import annotations

import json
import re
from datetime import date
from decimal import Decimal, InvalidOperation
from urllib.parse import urlsplit

from lib.gh_trending import clean_description

# Reason: tags read from GET /search/tags_by_categories on 2026-12-08. "AI" sits under
# Science and Technology (and Politics), "AI Labs" under Companies; "AI Indices" holds
# adoption-rate series (e.g. KXXAIADOPT) that carry no plain "AI" tag. Politics is left
# out: its "AI" series are bills and rules, which the trend-signals doc does not track.
CATEGORIES = ("Science and Technology", "Companies")
AI_TAGS = frozenset({"AI", "AI Labs", "AI Indices"})
# Reason: these robotaxi and humanoid-robot series carry the "AI" tag next to the same
# company and launch tags real AI series use, so no tag rule separates them (plan 0023 N280).
EXCLUDED_SERIES = frozenset({"KXROBOTAXIAREA", "KXTESLAOPTIMUS", "KXWAYMOCITY"})
MOVE_THRESHOLD = Decimal("0.05")
STATE_MAX_CHARS = 30000
MIN_BASELINE_DAYS = 6
TOP_N = 30
MAX_SOURCES_SHOWN = 3

_TICKER = re.compile(r"[A-Z0-9][A-Z0-9._-]{0,79}")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_PLAIN_NUMBER = re.compile(r"\d{1,12}(\.\d{1,8})?")
_STATE_RE = re.compile(r"<!-- kalshi-watch-state: (\{.*?\}) -->", re.DOTALL)


def is_safe_ticker(value: object) -> bool:
    """True for an upper-case Kalshi ticker (letters, digits, dot, dash, underscore)."""
    return isinstance(value, str) and bool(_TICKER.fullmatch(value))


def _source(entry: object) -> tuple[str, str] | None:
    if not isinstance(entry, dict):
        return None
    name = entry.get("name") if isinstance(entry.get("name"), str) else ""
    host = ""
    url = entry.get("url")
    if isinstance(url, str):
        try:
            parts = urlsplit(url.strip())
            hostname = parts.hostname or ""
        except ValueError:
            # Reason: one malformed URL (e.g. "http://[bad") must not fail the weekly run.
            parts, hostname = None, ""
        if parts and parts.scheme in ("http", "https") and re.fullmatch(r"[A-Za-z0-9.-]+", hostname):
            host = hostname
    return (name, host) if (name or host) else None


def select_series(records: list[dict]) -> list[dict]:
    """Keep series that carry a tag in ``AI_TAGS`` and are not in ``EXCLUDED_SERIES``,
    first occurrence per ticker."""
    seen: dict[str, dict] = {}
    for rec in records:
        ticker = rec.get("ticker")
        tags = rec.get("tags")
        if not is_safe_ticker(ticker) or ticker in seen or ticker in EXCLUDED_SERIES or not isinstance(tags, list):
            continue
        if not AI_TAGS.intersection(t for t in tags if isinstance(t, str)):
            continue
        raw = rec.get("settlement_sources")
        sources = [s for s in (_source(e) for e in (raw if isinstance(raw, list) else [])) if s]
        seen[ticker] = {"ticker": ticker, "title": rec.get("title") or "", "sources": sources}
    return list(seen.values())


def to_decimal(value: object, upper: Decimal | None = None) -> Decimal | None:
    """Parse an API fixed-point string; ``None`` if malformed, negative or above ``upper``."""
    # Reason: plain digits only; Decimal would also take exponents ("1E+70000") and underscores.
    if not isinstance(value, str) or not _PLAIN_NUMBER.fullmatch(value):
        return None
    try:
        num = Decimal(value)
    except InvalidOperation:
        return None
    if not num.is_finite() or num < 0 or (upper is not None and num > upper):
        return None
    return num


def market_row(rec: dict, series_ticker: str) -> dict | None:
    """Reduce a GET /markets record to the fields the report uses; ``None`` if unusable."""
    ticker = rec.get("ticker")
    price = to_decimal(rec.get("last_price_dollars"), Decimal(1))
    volume = to_decimal(rec.get("volume_fp"))
    if not is_safe_ticker(ticker) or price is None or volume is None:
        return None
    # Reason: the schema marks ``title`` deprecated; ``yes_sub_title`` names the outcome.
    label = rec.get("yes_sub_title") or rec.get("title") or ""
    return {
        "ticker": ticker,
        "series": series_ticker,
        "label": label if isinstance(label, str) else "",
        "close": close if _DATE.fullmatch(close := str(rec.get("close_time") or "")[:10]) else "",
        "price": price,
        "volume": volume,
    }


def encode_state(
    today: date,
    prices: dict[str, Decimal],
    volume: dict[str, Decimal] | None = None,
    max_chars: int = STATE_MAX_CHARS,
) -> str:
    """Encode prices as a hidden HTML comment of at most ``max_chars``; the most
    traded markets are kept first when the budget runs out."""
    volume = volume or {}
    order = sorted(prices, key=lambda t: (-volume.get(t, Decimal(0)), t))
    kept, size = {}, 80
    for ticker in order:
        value = format(prices[ticker].normalize(), "f")
        size += len(ticker) + len(value) + 6
        if size > max_chars:
            break
        kept[ticker] = value
    payload = json.dumps({"date": today.isoformat(), "prices": kept}, separators=(",", ":"), sort_keys=True)
    return f"<!-- kalshi-watch-state: {payload} -->"


def decode_state(body: str) -> dict | None:
    """Read the state block from an issue body; ``None`` if absent or invalid."""
    match = _STATE_RE.search(body or "")
    if not match:
        return None
    try:
        data = json.loads(match.group(1))
        when = date.fromisoformat(data["date"]).isoformat()
        raw = data["prices"]
    except (ValueError, KeyError, TypeError, RecursionError):
        return None
    if not isinstance(raw, dict):
        return None
    prices = {}
    for ticker, value in raw.items():
        num = to_decimal(value, Decimal(1))
        if is_safe_ticker(ticker) and num is not None:
            prices[ticker] = num
    return {"date": when, "prices": prices}


def baseline_too_recent(state_date: str | None, today: date, min_days: int = MIN_BASELINE_DAYS) -> bool:
    """True when the stored baseline is under ``min_days`` old, so a run shortly after the
    weekly one keeps it instead of overwriting it. Missing, invalid or future dates never
    keep it, so a bad state block cannot freeze the baseline."""
    try:
        age = (today - date.fromisoformat(state_date)).days
    except (TypeError, ValueError):
        return False
    return 0 <= age < min_days


def keeps_baseline(state: dict | None, today: date, force: bool = False) -> bool:
    """True when this run should store the previous baseline again instead of today's prices."""
    return state is not None and not force and baseline_too_recent(state["date"], today)


def next_state_block(
    state: dict | None,
    today: date,
    prices: dict[str, Decimal],
    volume: dict[str, Decimal],
    max_chars: int,
    force: bool = False,
) -> tuple[str, bool, int, int]:
    """Choose the state block to store: the stored baseline when it is too recent and
    ``force`` is off, otherwise today's prices. Returns ``(block, kept, held, total)``,
    where ``held`` of ``total`` markets fit the budget; both paths rank by this run's
    volume, so a trimmed block keeps the most traded markets."""
    keep = keeps_baseline(state, today, force)
    if keep:
        source, when = state["prices"], date.fromisoformat(state["date"])
    else:
        source, when = prices, today
    block = encode_state(when, source, volume, max_chars)
    return block, keep, len(decode_state(block)["prices"]), len(source)


def compute_moves(
    current: dict[str, Decimal], previous: dict[str, Decimal], threshold: Decimal = MOVE_THRESHOLD
) -> list[tuple[str, Decimal, Decimal]]:
    """``(ticker, before, now)`` for markets in both runs whose last price moved by at
    least ``threshold``, largest move first. A rise from 0 is left to :func:`first_trades`."""
    moves = [(t, previous[t], now) for t, now in current.items() if previous.get(t)]
    moves = [m for m in moves if abs(m[2] - m[1]) >= threshold]
    return sorted(moves, key=lambda m: (-abs(m[2] - m[1]), m[0]))


def first_trades(current: dict[str, Decimal], previous: dict[str, Decimal] | None) -> list[str]:
    """Tickers whose stored last price was 0 and now is not; empty without a baseline."""
    # Reason: a last price of 0 probably means no trade yet (plan 0023 N324), so the rise
    # is a first price, not a change of view, and would otherwise top the moves table.
    return sorted(t for t, now in current.items() if now and t in (previous or {}) and not previous[t])


def new_markets(current: dict, previous: dict | None) -> list[str]:
    """Tickers absent from the previous run; empty on the first run (no baseline)."""
    if previous is None:
        return []
    return sorted(t for t in current if t not in previous)


def _sources_cell(sources: list[tuple[str, str]]) -> str:
    if not sources:
        return "none listed in the API record"
    cells = []
    for name, host in sources[:MAX_SOURCES_SHOWN]:
        text = clean_description(name, 40) or "unnamed"
        # Reason: a bare host such as www.example.com would autolink; a code span does not.
        cells.append(f"{text} (`{host}`)" if host else text)
    if len(sources) > MAX_SOURCES_SHOWN:
        cells.append(f"+{len(sources) - MAX_SOURCES_SHOWN} more")
    return "; ".join(cells)


def _signed(delta: Decimal) -> str:
    return f"{delta:+.2f}"


def _cap_note(top_n: int, total: int) -> list[str]:
    """Say how many rows a capped table leaves out, so a cut never reads as complete."""
    if total <= top_n:
        return []
    return ["", f"Showing {top_n} of {total}; the other {total - top_n} are left out."]


def render_report(
    today: date,
    series: list[dict],
    rows: list[dict],
    moves: list[tuple[str, Decimal, Decimal]],
    new: list[str],
    baseline_date: str | None,
    warnings: list[str],
    top_n: int = TOP_N,
    first: list[str] | None = None,
) -> str:
    """Render the weekly markdown report (without the state block)."""
    by_ticker = {r["ticker"]: r for r in rows}
    shown_first = sorted(first or [], key=lambda t: (-by_ticker[t]["volume"], t))[:top_n]
    ranked_new: list[str] = []
    titles = {s["ticker"]: s["title"] for s in series}

    def market_cells(r: dict) -> str:
        return (
            f"`{r['ticker']}` | {clean_description(titles.get(r['series']), 60)} | "
            f"{clean_description(r['label'], 40)} | {r['close']}"
        )

    lines = [
        (
            f"Weekly read of Kalshi's public market-data API, run {today.isoformat()}: open markets in the "
            f"series of the categories {', '.join(f'`{c}`' for c in CATEGORIES)} tagged "
            f"{', '.join(f'`{t}`' for t in sorted(AI_TAGS))}, except the off-topic series "
            f"{', '.join(f'`{t}`' for t in sorted(EXCLUDED_SERIES))}. Prices are the last traded price in dollars "
            "for a 1-dollar contract. Market prices are signals, not forecasts or advice; read a series' "
            "rules on Kalshi before citing it."
        ),
        "",
        f"Series watched: {len(series)}. Open markets read: {len(rows)}.",
        "",
        f"## Price moves of {MOVE_THRESHOLD} or more",
        "",
    ]
    if baseline_date is None:
        lines.append("No baseline yet: this run stores prices, and the next run reports moves, first trades and new markets.")
    else:
        lines += [
            f"Last price now against the previous stored run, since {baseline_date}.",
            "",
            "| Market | Series | Outcome | Closes | Before | Now | Move |",
            "|---|---|---|---|---|---|---|",
        ]
        for ticker, before, now in moves[:top_n]:
            r = by_ticker[ticker]
            lines.append(f"| {market_cells(r)} | {before:.2f} | {now:.2f} | {_signed(now - before)} |")
        if not moves:
            lines.append("| none | | | | | | |")
        lines += _cap_note(top_n, len(moves))
        lines += [
            "",
            "## Probable first trades",
            "",
            "Markets whose last price was 0 in the previous stored run, which probably means no trade yet.",
            "",
            "| Market | Series | Outcome | Closes | Price | Volume |",
            "|---|---|---|---|---|---|",
        ]
        for ticker in shown_first:
            r = by_ticker[ticker]
            lines.append(f"| {market_cells(r)} | {r['price']:.2f} | {r['volume']:.0f} |")
        if not shown_first:
            lines.append("| none | | | | | |")
        lines += _cap_note(top_n, len(first or []))
        lines += ["", "## New markets", ""]
        ranked_new = sorted(new, key=lambda t: (-by_ticker[t]["volume"], t))[:top_n]
        lines += ["| Market | Series | Outcome | Closes | Price | Volume |", "|---|---|---|---|---|---|"]
        for ticker in ranked_new:
            r = by_ticker[ticker]
            lines.append(f"| {market_cells(r)} | {r['price']:.2f} | {r['volume']:.0f} |")
        if not ranked_new:
            lines.append("| none | | | | | |")
        lines += _cap_note(top_n, len(new))
    all_traded = sorted((r for r in rows if r["volume"] > 0), key=lambda r: (-r["volume"], r["ticker"]))
    traded = all_traded[:top_n]
    lines += [
        "",
        "## Most traded open markets",
        "",
        "| Market | Series | Outcome | Closes | Price | Volume |",
        "|---|---|---|---|---|---|",
    ]
    for r in traded:
        lines.append(f"| {market_cells(r)} | {r['price']:.2f} | {r['volume']:.0f} |")
    if not traded:
        lines.append("| none | | | | | |")
    lines += _cap_note(top_n, len(all_traded))
    listed = (
        {r["series"] for r in traded}
        | {by_ticker[t]["series"] for t, _, _ in moves[:top_n]}
        | {by_ticker[t]["series"] for t in shown_first}
        | {by_ticker[t]["series"] for t in ranked_new}
    )
    lines += [
        "",
        "## Settlement sources (from each series' API record)",
        "",
        "| Series | Title | Sources |",
        "|---|---|---|",
    ]
    for s in series:
        if s["ticker"] in listed or not s["sources"]:
            lines.append(f"| `{s['ticker']}` | {clean_description(s['title'], 60)} | {_sources_cell(s['sources'])} |")
    if warnings:
        lines += ["", "## Warnings", ""] + [f"- {w}" for w in warnings]
    return "\n".join(lines) + "\n"
