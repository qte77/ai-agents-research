---
title: AI Trend Signals Landscape
purpose: "AI trend signals: prediction markets, investor requests (YC RFS, Sequoia), GitHub Trending and the GH Archive event history; what each measures, how to read them, a dated snapshot."
created: 2026-12-06
updated: 2026-12-11
status: assess
---

## What It Is

The rest of the corpus documents tools, papers and practices. This doc covers three signals from outside it
that show what traders, funds and GitHub users are pointing at. Each signal measures something different, and
none of them is evidence of adoption:

| Signal | What it measures | What it does not measure |
|---|---|---|
| [Prediction markets](#prediction-markets) | What traders will pay for a contract that settles on a named source, such as a leaderboard on a date | Whether the source is a good measure; thin markets move on small sums |
| [Investor requests](#investor-requests) | What a fund says it wants founders to build | What gets built, funded or used |
| [GitHub Trending](#github-trending) | Which repositories gained the most stars over a day or a week | Use, quality or security; stars can be gamed |

Every figure below has a read date. Treat a figure older than a few weeks as history, not current state.

## Prediction markets

**Kalshi.** Kalshi's help centre says "Kalshi is subject to U.S. regulatory oversight by the CFTC"
([help.kalshi.com][kalshi-help]). Its market data is public: the API quick start says "No authentication
headers are required for the endpoints in this guide", covering series, events, markets and order books
([market-data quick start][kalshi-quickstart]). A market's record carries the bid, ask and last price, the
volume, the close time and the settlement rules (`rules_primary`), and a series record names its
`settlement_sources` ([API reference][kalshi-api-series]). The kalshi.com AI pages returned HTTP 429 to automated reads on 2026-12-06, so read
prices and rules through the API or a browser. This repo reads the AI-tagged series weekly through that API
(`kalshi-watch`, described in [architecture.md](../../architecture.md#automated-monitors)).

What the AI contracts settle on matters more than the price. The part of the Science and Technology series
list read from the API on 2026-12-06 names, among others, the LMSYS Chatbot Arena leaderboard (series on
Chinese models' rank), Epoch AI, Artificial Analysis and LiveBench (together, for "Best LLM" series) and
Vercel's AI Gateway leaderboard (a request-share series) as settlement sources. A "best model" price is
therefore a bet on one or a few leaderboards' ranking methods on one date. For how those leaderboards work, see
[evaluation-data-resources-landscape.md § 2. Benchmarks](../../sdlc-lcm/evaluation-data-resources-landscape.md#2-benchmarks).

**Snapshot, read 2026-12-06 through EVDESK (page timestamp Dec 4, 2026, 3:40 AM ET).** EVDESK's
[markets page][evdesk-markets] says "EVDESK is research and trading software. It is not a broker, not an
exchange, not a fund and not investment advice." It is a paid front end for Kalshi with a trial, states "Not
affiliated with Kalshi, Inc." and names no operator on the three pages read ([home][evdesk], markets, science
and technology). Its [science and technology page][evdesk-scitech] shows "Chances and prices from Kalshi's
public order book at Dec 4, 2026, 3:40 AM ET" and says each market settles on the source its rules name,
without stating those rules. The table shows four of the twenty contracts on that page, picked as the ones
about frontier models and AGI, with the leading outcome and the "traded" figure as the page shows it (its
unit was not checked):

| Contract (Kalshi, via EVDESK) | Closes | Leading outcome | Traded |
|---|---|---|---|
| Which AI model will rank best at the end of 2026? | 2026-12-31 | Gemini (Google) 88% | 22.4M |
| Which AI company will have the best coding model at the end of 2026? | 2026-12-31 | Anthropic 43% | 1.4M |
| When will OpenAI achieve AGI? | 2027-01-01 to 2030-01-01 | Before 2030, 65% | 929,929 |
| Which AI will be the first to hit 1550 on Text Arena before 2027? | 2027-01-01 | Gemini 15% | 366,690 |

These prices show what traders paid on one date. They are not forecasts or advice. Read the contract's
rules on Kalshi before citing any of them: the EVDESK page does not say which leaderboard or method settles
them.

**Other venues.**

- **Polymarket** publishes market data through its Gamma API (`gamma-api.polymarket.com`); its documentation
  shows an example request with no key, without stating whether one is needed
([docs.polymarket.com][polymarket-docs]). Its site returned HTTP 429 to automated reads.
- **Manifold** groups AI markets under an AI topic with subtopics such as Technical AI Timelines and AI
  Safety ([manifold.markets][manifold-ai]); its market list renders only in a browser.

## Investor requests

**Y Combinator Requests for Startups (RFS).** The [current list][yc-rfs] is headed "Winter 2027" and shows no
publication date on the page read; earlier lists are tabs back to Summer 2024. Its AI-related requests, each signed by a
partner, in our words:

| Theme | Requests |
|---|---|
| Own the model, not the API | Vertical foundation models for manufacturing, energy and biology; companies owning fine-tuned open-weight models ("Own Your Intelligence"); frontier AI run on premises for defence, banks and hospitals ("AI for the Air-Gapped Economy") |
| AI in public services and expert work | A verified data layer so agents can enrol people in government benefits ("Plaid for Government Benefits"); AI for permits, licensing and inspections ("AI for City Hall"); AI that lets workers without credentials do specialist work ("The $15-an-Hour Expert") |
| Model quality beyond coding | Models that write well, on the argument that optimising for coding and agentic work may be flattening style ("LLMs That Write Well") |
| Physical build-out | Robots made in the US ("Robots Made in America"); financing for robots, GPU capacity and data centres ("Wall Street for the Physical Buildout"); transformers, switchgear and cooling ("Data Center Supply Chain") |

**Sequoia.** "[2026: This is AGI][sequoia-agi]" (Pat Grady and Sonya Huang, published January 14, 2026)
defines AGI by function, the ability to figure things out. It argues that long-horizon coding agents crossed
a threshold around the time of Claude Code, that building the harness (memory hand-offs, compaction) is the
application layer's job while scaling reinforcement learning is the labs', and it extrapolates METR's
task-length doubling (about every seven months) to day-long tasks by 2028. The essay concedes that agents
still hallucinate and lose context, and calls those failures increasingly fixable. In the
[AI Ascent 2026 recap][sequoia-ascent] (published May 8, 2026), Sonya Huang declared 2026 the year of agents. Harness design is covered in the [harness hub](../../_topics/harness.md).

These lists show where funds want founders to look. They do not show that anything was built, funded or used.

## GitHub Trending

[GitHub Trending][gh-trending] ranks repositories by stars gained over a day, a week or a month, and the
weekly view shows "stars this week" per repository and no date. We found no trending endpoint in GitHub's REST
documentation. The search API is the documented alternative: repository search supports the `created`,
`pushed`, `stars` and `topic` qualifiers ([qualifiers][gh-search-repos]) and `sort=stars`, at 30 requests a
minute when authenticated, lower for code search ([search API][gh-search-api]). This repo runs such a scan weekly (`gh-trending-monitor`, described in [architecture.md](../../architecture.md#automated-monitors)). GitHub's Acceptable Use Policies exclude API collection from scraping ("Scraping
does not refer to the collection of information through our API") and let researchers use public,
non-personal information "only if any publications resulting from that research are open access"
([policies][gh-aup]). The same policies list "rank abuse, such as automated starring" as an abuse; we read that as a
reason not to treat star gains alone as proof of quality.

**Event history: GH Archive.** Trending and search show the present. For history, [GH Archive][gharchive]
records GitHub's public event timeline as hourly gzipped JSON files from 2011-02-12, taken from the Timeline
API until the end of 2014 and from the Events API since 2015-01-01. The whole archive is also a public
BigQuery dataset, updated every hour; the page says the first 1 TB of data processed per month is free
(read 2026-12-11). The [repository's README][gharchive-repo] licenses the code and documentation under MIT
and the site's content under CC-BY-4.0. It says the event data is not in the repository and "may be subject
to third party rights"; neither the README nor the home page names a licence for the data. The repository had
3,112 stars and its last commit on 2025-05-25 (`gh api`, read 2026-12-11). This repo's weekly scan uses the
search API, not the archive.

**Snapshot, weekly view read 2026-12-06** (page order, which is GitHub's ranking, with stars gained that week):
anthropics/formal-math 864; VoltAgent/awesome-design-md 4,625; p-e-w/heretic 2,158;
mvanhorn/last30days-skill 4,425; zhouxiaoka/autoclip 4,478; stablyai/orca 14,537; thesysdev/openui 2,111;
elementalsouls/Claude-BugHunter 8,163; kunkundi/crossdesk 2,930; cathrynlavery/diagram-design 4,816. Before
adding any of these to the corpus, check them under the
[pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter).

## Reading the signals together

- A theme counts as a trend only when it shows up in more than one signal and in the corpus's own sources,
  such as papers, releases or vendor documentation. One signal alone is a lead.
- Record the read date and, for markets, the settlement source and rule next to every figure.
- Compare like with like: a price change over weeks on the same contract, or the same RFS theme across
  seasons, rather than one reading.

## Sources

| Source | Type | Read |
|---|---|---|
| [Kalshi help centre][kalshi-help] | Venue (first-party) | 2026-12-06 |
| [Kalshi API: market-data quick start][kalshi-quickstart], [series list reference][kalshi-api-series] | Venue documentation | 2026-12-06 |
| [EVDESK home][evdesk], [markets][evdesk-markets], [science and technology markets][evdesk-scitech] | Third-party front end for Kalshi | 2026-12-06 |
| [Polymarket documentation][polymarket-docs] | Venue documentation | 2026-12-06 |
| [Manifold AI topic][manifold-ai] | Venue | 2026-12-06 |
| [Y Combinator Requests for Startups][yc-rfs] | Investor (first-party) | 2026-12-06 |
| [Sequoia: 2026: This is AGI][sequoia-agi], [AI Ascent 2026][sequoia-ascent] | Investor (first-party) | 2026-12-06 |
| [GitHub Trending][gh-trending] | Platform page | 2026-12-06 |
| [GitHub search API][gh-search-api], [searching for repositories][gh-search-repos], [Acceptable Use Policies][gh-aup] | Platform documentation | 2026-12-06 |
| [GH Archive][gharchive], [igrigorik/gharchive.org][gharchive-repo] | Project site and repository (first-party) | 2026-12-11 |

[kalshi-help]: https://help.kalshi.com/
[kalshi-quickstart]: https://docs.kalshi.com/getting_started/quick_start_market_data
[kalshi-api-series]: https://docs.kalshi.com/api-reference/market/get-series-list
[evdesk]: https://evdesk.ai/
[evdesk-markets]: https://evdesk.ai/markets/
[evdesk-scitech]: https://evdesk.ai/markets/science-and-technology
[polymarket-docs]: https://docs.polymarket.com/
[manifold-ai]: https://manifold.markets/browse?topic=ai
[yc-rfs]: https://www.ycombinator.com/rfs
[sequoia-agi]: https://www.sequoiacap.com/article/2026-this-is-agi
[sequoia-ascent]: https://www.sequoiacap.com/article/ai-ascent-2026
[gh-trending]: https://github.com/trending
[gh-search-api]: https://docs.github.com/en/rest/search/search
[gh-search-repos]: https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories
[gh-aup]: https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies
[gharchive]: https://www.gharchive.org/
[gharchive-repo]: https://github.com/igrigorik/gharchive.org
