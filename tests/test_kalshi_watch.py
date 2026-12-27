"""Unit tests for lib/kalshi_watch.py (series filter, market rows, state, moves, report).

Run: python3 -m unittest discover -s tests
"""
import sys
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github" / "scripts"))

from lib import kalshi_watch as kw  # noqa: E402

TODAY = date(2026, 12, 14)


def series(ticker, tags, title="Best LLM", sources=None):
    return {
        "ticker": ticker,
        "title": title,
        "tags": tags,
        "settlement_sources": sources,
    }


def market(ticker, last="0.5600", volume="120.00", status="active", sub="OpenAI",
           close="2029-12-31T14:59:00Z", title="Best LLM at the end of the decade?"):
    # Shape follows a live GET /markets record read on 2026-12-08 (KXBESTLLM-29DEC31-ZAI).
    return {
        "ticker": ticker,
        "event_ticker": ticker.rsplit("-", 1)[0],
        "title": title,
        "yes_sub_title": sub,
        "status": status,
        "close_time": close,
        "last_price_dollars": last,
        "volume_fp": volume,
    }


class SelectSeriesTests(unittest.TestCase):
    def test_keeps_series_with_a_watched_tag_and_dedupes_across_categories(self):
        got = kw.select_series([
            series("KXBESTLLM", ["AI"]),
            series("KXXAIADOPT", ["AI Indices"]),
            series("KXSPACE", ["Space"]),
            series("KXBESTLLM", ["AI"]),
        ])
        self.assertEqual([s["ticker"] for s in got], ["KXBESTLLM", "KXXAIADOPT"])

    def test_drops_off_topic_series_that_carry_an_ai_tag(self):
        # Tags as the API returned them on 2026-12-15: robotaxi and humanoid-robot series
        # carry "AI" alongside the same company and launch tags real AI series use.
        got = kw.select_series([
            series("KXWAYMOCITY", ["Big Tech & Business", "Company news", "Google", "AI"]),
            series("KXTESLAOPTIMUS", ["Tesla", "Big Tech & Business", "Product launches", "AI", "Companies"]),
            series("KXROBOTAXIAREA", ["Tesla", "Big Tech & Business", "Company news", "AI"]),
            series("KXCLAUDE", ["Product launches", "AI"]),
        ])
        self.assertEqual([s["ticker"] for s in got], ["KXCLAUDE"])

    def test_report_header_names_the_excluded_series(self):
        out = kw.render_report(TODAY, [], [], [], [], None, [])
        for ticker in sorted(kw.EXCLUDED_SERIES):
            self.assertIn(f"`{ticker}`", out.split("\n\n", 1)[0])

    def test_drops_unsafe_tickers_and_null_tags(self):
        got = kw.select_series([
            series("KX](x)", ["AI"]),
            series("KXOK", None),
            series("kx lower", ["AI"]),
        ])
        self.assertEqual(got, [])

    def test_sources_are_reduced_to_name_and_host(self):
        got = kw.select_series([series("KXBESTLLM", ["AI"], sources=[
            {"name": "Epoch AI", "url": "https://epoch.ai/data"},
            {"name": "Bad", "url": "javascript:alert(1)"},
        ])])
        self.assertEqual(got[0]["sources"], [("Epoch AI", "epoch.ai"), ("Bad", "")])

    def test_malformed_source_url_keeps_the_name_only(self):
        got = kw.select_series([series("KXA", ["AI"], sources=[{"name": "Odd", "url": "http://[bad"}])])
        self.assertEqual(got[0]["sources"], [("Odd", "")])

    def test_null_sources_become_an_empty_list(self):
        self.assertEqual(kw.select_series([series("KXA", ["AI"])])[0]["sources"], [])


class MarketRowTests(unittest.TestCase):
    def test_prices_and_volume_parse_as_decimal(self):
        row = kw.market_row(market("KXBESTLLM-29DEC31-OAI"), "KXBESTLLM")
        self.assertEqual(row["price"], Decimal("0.56"))
        self.assertEqual(row["volume"], Decimal("120"))
        self.assertEqual(row["close"], "2029-12-31")
        self.assertEqual(row["series"], "KXBESTLLM")

    def test_six_decimal_prices_compare_exactly(self):
        row = kw.market_row(market("KXA-1", last="0.123456"), "KXA")
        self.assertEqual(row["price"], Decimal("0.123456"))

    def test_bad_price_or_ticker_is_rejected(self):
        self.assertIsNone(kw.market_row(market("KXA-1", last="n/a"), "KXA"))
        self.assertIsNone(kw.market_row(market("KXA-1", last="1.5"), "KXA"))
        self.assertIsNone(kw.market_row(market("<b>"), "KXA"))

    def test_close_date_must_be_an_iso_date(self):
        self.assertEqual(kw.market_row(market("KXA-1", close="@octocat |"), "KXA")["close"], "")
        self.assertEqual(kw.market_row(market("KXA-1", close={"x": 1}), "KXA")["close"], "")

    def test_exponent_and_underscore_numbers_are_rejected(self):
        self.assertIsNone(kw.market_row(market("KXA-1", volume="1E+70000"), "KXA"))
        self.assertIsNone(kw.market_row(market("KXA-1", last="0_5"), "KXA"))
        self.assertIsNone(kw.market_row(market("KXA-1", last="5e-1"), "KXA"))

    def test_label_falls_back_to_title_when_sub_title_is_empty(self):
        row = kw.market_row(market("KXA-1", sub=""), "KXA")
        self.assertEqual(row["label"], "Best LLM at the end of the decade?")


class StateTests(unittest.TestCase):
    def test_round_trip(self):
        block = kw.encode_state(TODAY, {"KXA-1": Decimal("0.56"), "KXB-2": Decimal("0.1")})
        self.assertEqual(
            kw.decode_state("report\n" + block),
            {"date": "2026-12-14", "prices": {"KXA-1": Decimal("0.5600"), "KXB-2": Decimal("0.1000")}},
        )

    def test_invalid_or_hostile_state_is_ignored_or_filtered(self):
        self.assertIsNone(kw.decode_state("no block"))
        self.assertIsNone(kw.decode_state("<!-- kalshi-watch-state: {not json} -->"))
        got = kw.decode_state(
            '<!-- kalshi-watch-state: {"date":"2026-12-07","prices":{"KXA-1":"0.5","x y":"0.2","KXB-1":"9"}} -->'
        )
        self.assertEqual(got["prices"], {"KXA-1": Decimal("0.5")})

    def test_budget_keeps_highest_volume_markets(self):
        prices = {f"KXA-{i}": Decimal("0.5") for i in range(200)}
        volume = {f"KXA-{i}": Decimal(i) for i in range(200)}
        block = kw.encode_state(TODAY, prices, volume, max_chars=500)
        self.assertLessEqual(len(block), 500)
        kept = kw.decode_state(block)["prices"]
        self.assertIn("KXA-199", kept)
        self.assertNotIn("KXA-0", kept)


class MovesTests(unittest.TestCase):
    def test_moves_at_or_above_threshold_largest_first(self):
        moves = kw.compute_moves(
            {"KXA-1": Decimal("0.60"), "KXB-1": Decimal("0.20"), "KXC-1": Decimal("0.52"), "KXD-1": Decimal("0.3")},
            {"KXA-1": Decimal("0.50"), "KXB-1": Decimal("0.35"), "KXC-1": Decimal("0.50")},
        )
        self.assertEqual(moves, [("KXB-1", Decimal("0.35"), Decimal("0.20")), ("KXA-1", Decimal("0.50"), Decimal("0.60"))])

    def test_a_rise_from_zero_is_a_first_trade_not_a_move(self):
        current = {"KXA-1": Decimal("0.93"), "KXB-1": Decimal("0.02"), "KXC-1": Decimal("0"), "KXD-1": Decimal("0.6")}
        previous = {"KXA-1": Decimal("0"), "KXB-1": Decimal("0"), "KXC-1": Decimal("0"), "KXD-1": Decimal("0.5")}
        self.assertEqual(kw.compute_moves(current, previous), [("KXD-1", Decimal("0.5"), Decimal("0.6"))])
        # Reason: no threshold here; a first trade at 0.02 is as much news as one at 0.93.
        self.assertEqual(kw.first_trades(current, previous), ["KXA-1", "KXB-1"])

    def test_a_fall_to_zero_is_still_a_move(self):
        self.assertEqual(
            kw.compute_moves({"KXA-1": Decimal("0")}, {"KXA-1": Decimal("0.4")}),
            [("KXA-1", Decimal("0.4"), Decimal("0"))],
        )

    def test_first_trades_need_a_baseline_and_skip_new_markets(self):
        self.assertEqual(kw.first_trades({"KXA-1": Decimal("0.5")}, None), [])
        self.assertEqual(kw.first_trades({"KXA-1": Decimal("0.5")}, {}), [])

    def test_new_markets_need_a_baseline(self):
        self.assertEqual(kw.new_markets({"KXA-1": 1, "KXB-1": 1}, None), [])
        self.assertEqual(kw.new_markets({"KXA-1": 1, "KXB-1": 1}, {"KXA-1": Decimal("0.5")}), ["KXB-1"])


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.series = kw.select_series([
            series("KXBESTLLM", ["AI"], title="Best LLM | <img src=x>",
                   sources=[{"name": "Epoch AI", "url": "https://epoch.ai"}]),
            series("KXNOSRC", ["AI"], title="No sources"),
        ])
        self.rows = [
            kw.market_row(market("KXBESTLLM-29DEC31-OAI", sub="@someone [x](https://evil)"), "KXBESTLLM"),
            kw.market_row(market("KXNOSRC-27-A", volume="0.00"), "KXNOSRC"),
        ]

    def test_third_party_text_is_neutralised(self):
        out = kw.render_report(TODAY, self.series, self.rows, [], [], None, [])
        self.assertNotIn("<img", out)
        # Reason: inside a code span GitHub renders no mention and no link.
        self.assertIn("`@someone [x](https://evil)`", out)
        self.assertEqual(out.count("https://evil"), 1)
        self.assertNotIn("https://epoch.ai", out)
        self.assertIn("`Epoch AI` (`epoch.ai`)", out)

    def test_hosts_never_render_bare(self):
        hostile = kw.select_series([series("KXW", ["AI"], sources=[{"name": "W", "url": "https://www.www.evil.com/x"}])])
        row = kw.market_row(market("KXW-1"), "KXW")
        out = kw.render_report(TODAY, hostile, [row], [], [], None, [])
        self.assertIn("(`www.www.evil.com`)", out)
        # Reason: both "www." occurrences sit inside that one code span, so GFM cannot autolink them.
        self.assertEqual(out.count("www."), 2)

    def test_series_of_new_markets_get_their_sources_listed(self):
        rows = self.rows + [kw.market_row(market("KXNEW-1", volume="0.00"), "KXNEW")]
        extra = self.series + kw.select_series([series("KXNEW", ["AI"], title="New one",
                                                       sources=[{"name": "Src", "url": "https://src.example"}])])
        out = kw.render_report(TODAY, extra, rows, [], ["KXNEW-1"], "2026-12-07", [])
        sources = out.split("## Settlement sources")[1]
        self.assertIn("`KXNEW`", sources)

    def test_series_without_sources_is_marked(self):
        out = kw.render_report(TODAY, self.series, self.rows, [], [], None, [])
        self.assertIn("none listed in the API record", out)

    def test_first_run_says_no_baseline(self):
        out = kw.render_report(TODAY, self.series, self.rows, [], [], None, [])
        self.assertIn("No baseline yet", out)

    def test_moves_and_warnings_are_rendered(self):
        moves = [("KXBESTLLM-29DEC31-OAI", Decimal("0.40"), Decimal("0.56"))]
        out = kw.render_report(TODAY, self.series, self.rows, moves, ["KXBESTLLM-29DEC31-OAI"], "2026-12-07", ["w1"])
        self.assertIn("| +0.16 |", out)
        self.assertIn("since 2026-12-07", out)
        self.assertIn("- w1", out)
        self.assertIn("## New markets", out)

    def test_first_trades_get_their_own_table_and_their_sources(self):
        # Reason: KXNOSRC would be listed for having no sources, so use a series that has one.
        rows = self.rows + [kw.market_row(market("KXNEW-1", last="0.9300", volume="0.00"), "KXNEW")]
        extra = self.series + kw.select_series([series("KXNEW", ["AI"], sources=[{"name": "Src", "url": ""}])])
        out = kw.render_report(TODAY, extra, rows, [], [], "2026-12-07", [], first=["KXNEW-1"])
        section = out.split("## Probable first trades")[1].split("\n## ")[0]
        self.assertIn("`KXNEW-1`", section)
        self.assertIn("| 0.93 |", section)
        self.assertNotIn("`KXNEW-1`", out.split("## Price moves")[1].split("\n## ")[0])
        self.assertIn("`KXNEW`", out.split("## Settlement sources")[1])

    def test_first_trades_show_the_most_traded_up_to_the_cap(self):
        rows = [kw.market_row(market(f"KXNOSRC-{i}", volume=f"{i}.00"), "KXNOSRC") for i in range(1, 4)]
        out = kw.render_report(TODAY, self.series, rows, [], [], "2026-12-07", [], top_n=2,
                               first=["KXNOSRC-1", "KXNOSRC-2", "KXNOSRC-3"])
        section = out.split("## Probable first trades")[1].split("\n## ")[0]
        self.assertNotIn("`KXNOSRC-1`", section)
        self.assertLess(section.index("`KXNOSRC-3`"), section.index("`KXNOSRC-2`"))

    def test_quiet_markets_are_left_out_of_the_traded_table(self):
        out = kw.render_report(TODAY, self.series, self.rows, [], [], None, [])
        traded = out.split("## Most traded open markets")[1].split("##")[0]
        self.assertNotIn("KXNOSRC-27-A", traded)

    def _section(self, out, heading):
        return out.split(f"## {heading}")[1].split("\n## ")[0]

    def test_capped_tables_say_how_many_rows_were_left_out(self):
        # Reason: a distinct total per table, and one quiet market, so each note must count its own list.
        rows = [kw.market_row(market(f"KXNOSRC-{i}", volume=f"{i}.00"), "KXNOSRC") for i in range(6)]
        tickers = [r["ticker"] for r in rows]
        moves = [(t, Decimal("0.10"), Decimal("0.56")) for t in tickers[:3]]
        out = kw.render_report(TODAY, self.series, rows, moves, tickers, "2026-12-07", [], top_n=2,
                               first=tickers[:4])
        expected = {"Price moves": 3, "Probable first trades": 4, "Most traded open markets": 5, "New markets": 6}
        for heading, total in expected.items():
            self.assertIn(f"Showing 2 of {total};", self._section(out, heading), heading)

    def test_tables_exactly_at_the_cap_carry_no_note(self):
        rows = [kw.market_row(market(f"KXNOSRC-{i}", volume=f"{i}.00"), "KXNOSRC") for i in range(1, 4)]
        tickers = [r["ticker"] for r in rows]
        moves = [(t, Decimal("0.10"), Decimal("0.56")) for t in tickers]
        out = kw.render_report(TODAY, self.series, rows, moves, tickers, "2026-12-07", [], top_n=3, first=tickers)
        self.assertNotIn("Showing", out)

    def test_settlement_sources_skip_series_of_new_markets_past_the_cap(self):
        extra = self.series + kw.select_series([
            series("KXBIG", ["AI"], sources=[{"name": "Big", "url": "https://big.example"}]),
            series("KXSMALL", ["AI"], sources=[{"name": "Small", "url": "https://small.example"}]),
        ])
        rows = [kw.market_row(market("KXBIG-1", volume="0.00"), "KXBIG"),
                kw.market_row(market("KXSMALL-1", volume="0.00"), "KXSMALL")]
        rows[0]["volume"] = Decimal("5")
        out = kw.render_report(TODAY, extra, rows, [], ["KXBIG-1", "KXSMALL-1"], "2026-12-07", [], top_n=1)
        sources = self._section(out, "Settlement sources")
        self.assertIn("`KXBIG`", sources)
        self.assertNotIn("`KXSMALL`", sources)


class BaselineGuardTests(unittest.TestCase):
    def test_a_baseline_under_six_days_old_is_kept(self):
        self.assertTrue(kw.baseline_too_recent("2026-12-14", TODAY))
        self.assertTrue(kw.baseline_too_recent("2026-12-09", TODAY))

    def test_a_weekly_or_older_baseline_is_replaced(self):
        self.assertFalse(kw.baseline_too_recent("2026-12-08", TODAY))
        self.assertFalse(kw.baseline_too_recent("2026-11-01", TODAY))

    def test_future_missing_or_invalid_dates_never_freeze_the_baseline(self):
        self.assertFalse(kw.baseline_too_recent("2099-01-01", TODAY))
        self.assertFalse(kw.baseline_too_recent(None, TODAY))
        self.assertFalse(kw.baseline_too_recent("2026-13-40", TODAY))



class NextStateBlockTests(unittest.TestCase):
    def setUp(self):
        self.old = {"date": "2026-12-12", "prices": {"KXA-1": Decimal("0.5"), "KXB-1": Decimal("0.2")}}
        self.prices = {"KXA-1": Decimal("0.6"), "KXC-1": Decimal("0.3")}
        self.volume = {"KXA-1": Decimal(10), "KXC-1": Decimal(5)}

    def test_a_recent_baseline_is_kept_with_its_date_and_prices(self):
        block, keep, held, total = kw.next_state_block(self.old, TODAY, self.prices, self.volume, 30000, False)
        self.assertTrue(keep)
        self.assertEqual(kw.decode_state(block), self.old)
        self.assertEqual((held, total), (2, 2))

    def test_force_replaces_a_recent_baseline(self):
        block, keep, _, _ = kw.next_state_block(self.old, TODAY, self.prices, self.volume, 30000, True)
        self.assertFalse(keep)
        self.assertEqual(kw.decode_state(block)["date"], "2026-12-14")
        self.assertEqual(kw.decode_state(block)["prices"], self.prices)

    def test_no_state_starts_a_baseline(self):
        _, keep, held, total = kw.next_state_block(None, TODAY, self.prices, self.volume, 30000, False)
        self.assertFalse(keep)
        self.assertEqual((held, total), (2, 2))

    def test_a_kept_baseline_that_must_be_trimmed_reports_it_and_keeps_traded_markets(self):
        old = {"date": "2026-12-12", "prices": {f"KXA-{i}": Decimal("0.5") for i in range(200)}}
        volume = {f"KXA-{i}": Decimal(i) for i in range(200)}
        block, keep, held, total = kw.next_state_block(old, TODAY, {}, volume, 1000, False)
        self.assertTrue(keep)
        self.assertEqual(total, 200)
        self.assertLess(held, total)
        # Reason: ranking by this run's volume, not ticker order, keeps the most traded markets.
        self.assertIn("KXA-199", kw.decode_state(block)["prices"])


if __name__ == "__main__":
    unittest.main()
