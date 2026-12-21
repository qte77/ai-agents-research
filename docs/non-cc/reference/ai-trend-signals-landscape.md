---
title: AI Trend Signals Landscape
purpose: "AI trend signals: prediction markets, investor requests, arXiv counts, GitHub Trending, GH Archive and a publisher feed trial; what each measures, how to read them, a dated snapshot."
created: 2026-12-06
updated: 2026-12-21
status: assess
---

## What It Is

The rest of the corpus documents tools, papers and practices. This doc covers five signals from outside it
that show what traders, funds, researchers, GitHub users and publishers are pointing at. Each signal measures something different, and
none of them is evidence of adoption:

| Signal | What it measures | What it does not measure |
|---|---|---|
| [Prediction markets](#prediction-markets) | What traders will pay for a contract that settles on a named source, such as a leaderboard on a date | Whether the source is a good measure; thin markets move on small sums |
| [Investor requests](#investor-requests) | What a fund says it wants founders to build | What gets built, funded or used |
| [Research papers](#research-papers-arxiv) | What share of new arXiv papers name a term | Use, quality, or whether the paper is about the term |
| [GitHub Trending](#github-trending) | Which repositories gained the most stars over a day or a week | Use, quality or security; stars can be gamed |
| [Publisher feed](#publisher-feed-oreilly-radar) | Which names a publisher's essays put in their titles | Whether anyone uses them; tried once and not adopted |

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

What the AI contracts settle on matters more than the price. A "best model" price is a bet on one or a few
leaderboards' ranking methods on one date, and each series record names its own settlement sources. For how
those leaderboards work, see
[evaluation-data-resources-landscape.md § 2. Benchmarks](../../sdlc-lcm/evaluation-data-resources-landscape.md#2-benchmarks).

**Series families the weekly watch reads.** Titles and settlement sources as the API's series records give
them (read 2026-12-15); a selection, not the full list:

| Family | Series | Settles on |
|---|---|---|
| Model rank | `KXBESTLLM`, `KXTOPLLMGENERAL` (both titled "Best LLM") | Epoch AI, Artificial Analysis, LiveBench |
| Model rank | `KXLLM1` ("Year-end top LLM"), `KXCHINAAI` ("Top Chinese AI") | Arena text leaderboard, style control removed |
| Coding model | `KXTECHRANKLISTAICODE` ("AI Coding") | Arena code leaderboard (web development) |
| Coding model | `KXCODINGMODEL` ("Best AI coding model") | LiveBench |
| Cost efficiency | `KXAIPARETO` ("AI cost-efficiency frontier") | Artificial Analysis |
| AGI date | `KXOAIAGI` ("OpenAI achieves AGI") | OpenAI |
| Spend share | `KXANTHVSPEND`, `KXOPENVSPEND`, `KXGOOGVSPEND` | Vercel AI Gateway leaderboards |
| Request share | `KXANTHVREQ`, `KXOPENVREQ`, `KXGOOGVREQ` | Vercel AI Gateway leaderboards |
| Token volume | `KXTOKENUSEM` ("token usage in month") | OpenRouter model rankings |

Three cautions when reading them:

- **Similar titles are different contracts.** "AI Coding" and "Best AI coding model" settle on different
  leaderboards, so their prices don't compare.
- **The share series measure one gateway's traffic**, Vercel's, and only among the top labs; they say nothing
  about the market as a whole.
- **A last price of 0 probably means no trade yet.** In the market records sampled on 2026-12-15
  (`KXAIPARETO` and the first 40 of `KXBESTLLM`), a last price of 0 came with zero volume; the API reference
  defines the field only as the last traded price and doesn't say what an untraded market shows. So the
  weekly report lists a rise from 0 as a probable first trade, not as a price move.

Prices are not copied here, because they go stale within a week; the monitor's issue carries the current
ones. They show what traders paid, and are not forecasts or advice. Read a contract's rules before citing it.

**EVDESK** is a paid third-party front end for Kalshi with a trial. It states "Not affiliated with Kalshi,
Inc.", says it is "not a broker, not an exchange, not a fund and not investment advice", and names no operator
on the three pages read ([home][evdesk], [markets][evdesk-markets],
[science and technology][evdesk-scitech], read 2026-12-06).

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

**Cross-check: findarepo.** [findarepo][findarepo] lists repositories by topic, including AI agents, from a daily
read of the same GitHub search API. It adds a published [ranking formula][findarepo-method], its own day-over-day
star history, a star-credibility check it calls "a signal, not a verdict", and an RSS feed. It names no operator
(read 2026-12-16). Use it to check a star spike, not as a second source: the data is GitHub's.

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

## Research papers (arXiv)

A count of how many new papers use a term shows what researchers write about. It says nothing about use, and an
abstract can name a term in passing.

**Method (read 2026-12-16).** For each of ten terms we took every paper that the [arXiv API][arxiv-api] returned in
eight computer science categories (arXiv codes AI, CL, LG, SE, CR, MA, HC, IR), by first submission date, from January 2025 to
November 2026. We matched the term in the title and abstract with a narrow and a wide pattern, and divided by all papers
in those categories that month, because the total grew too: from 5,921 papers in January 2025 to 12,406 in November 2026.
The table compares the share for September to
November with June to August. We fixed the rules before reading any data: a change of 25% or more counts as rising or falling,
and fewer than 20 matches a month is too few to say.

| Term (narrow pattern) | Jun to Aug 2026, share (papers) | Sep to Nov 2026, share (papers) | Direction |
|---|---|---|---|
| coding agent | 1.19% (379) | 1.79% (729) | Rising, +51%; the wide pattern agrees |
| agent harness | 0.50% (158) | 0.84% (341) | Rising, +69%; the wide pattern agrees but is noisy |
| agent skills | 0.48% (154) | 0.35% (142) | Falling by our rule, -28%; the wide pattern is flat (-21%) |
| agent memory | 0.44% (139) | 0.43% (174) | Flat |
| Model Context Protocol | 0.34% (108) | 0.35% (143) | Flat |
| computer use | 0.24% (78) | 0.26% (105) | Flat |
| indirect prompt injection | 0.16% (52) | 0.20% (81) | Flat by our rule (+22%) |
| context engineering, agent-to-agent, agentic retrieval-augmented generation (RAG) | under 20 a month | under 20 a month | Too few to say |

**How far to trust it.** We read the matched sentence for 20 papers per term, 200 in all, and judged about one in
nine a false match, most often an ordinary evaluation harness or agents talking inside a simulation. That
check used the wide pattern, and the share differed by term: none of 20 for computer use, 7 of 20 for agent harness. We
did not measure it for the narrow pattern in the table. The search itself ran on abstracts, so a paper that names a
term only in its title is missed.

**What it changes here.** Papers on coding agents and on harnesses are the first place to look for new evidence
([coding agents](../coding-agents/coding-agents-comparison-landscape.md), [harness](../../_topics/harness.md)). Flat doesn't mean unimportant: papers on agent memory
and on the Model Context Protocol grew in number by 25% and 32%, close to the 27% for all papers. The exact phrase
"context engineering" is still rare: four to seven of these papers a month from September to November, or 20 to 30 with
the wide pattern.

## Publisher feed (O'Reilly Radar)

O'Reilly's Radar publishes essays, weekly roundups and a monthly trends column, with a public [feed][oreilly-radar-feed].
The question for a one-off trial: does it name AI tools, companies, standards or concepts before this corpus has them,
often enough to read on a schedule?

**Method (read 2026-12-20).** The rules were fixed and committed before the feed was read
([plan 0023, N369 trial rules](../../plans/2026-12-06-0023-trend-signals-security-synthesis-and-carryover.md#n369-trial-rules-fixed-2026-12-20-before-the-feed-was-read)).
We took the title, date and link of each feed item dated 2026-09-21 to 2026-12-20, from six feed pages, and no article
text. A candidate is a tool, company, standard or concept named in a title. A lead is a candidate this corpus did not
name the day before the item and still did not name a week later, and that it wants: it names it now, or (not for a concept or standard) the candidate
would pass the
[pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) at its own
first-party page.

| Pass rule | Result |
|---|---|
| At least 20 items | 76 items: met |
| At least half the titles on AI, agents or software engineering | 58 of 76, with borderline titles counted as no: met |
| At least 3 leads | 0 or 1: not met |
| At most 20 titles read per lead | 76 for the one possible lead: not met |

**What we found.** Of 27 candidates, about half were here before their item, among them the Model Context Protocol,
WebMCP, OpenClaw and decision records. Software factory, TypeSafe and Jev reached this corpus from other sources
within a week of their Radar titles, so they don't count. Eight coined concepts, such as invariant engineering and
harness distillation, are not named here today, so they don't count either. The one possible lead is Claude's
[text watermark][claude-watermark]. Anthropic [announced it][claude-watermark-news] on 2026-08-14, ten weeks before
the first Radar item on it in the feed pages read (2026-10-22). This corpus covers the EU AI Act's
[Article 50 marking duty](../../sdlc-lcm/ai-security-governance-analysis.md#article-50-transparency-relevant-to-agents-that-talk-to-people-or-generate-content)
but did not name Anthropic's watermark on the day; it
[does now](../../sdlc-lcm/ai-security-governance-analysis.md#how-one-provider-marks-output-claude) (N370). It counts only if a model feature is treated like a tool rather than a
concept, hence 0 or 1. Even this one trailed the vendor's announcement. The feed pages also held no items dated
2026-10-29 to 2026-11-16; later feed pages are older and do not cover that span either.

**What it changes here.** No scheduled monitor. The monthly course reminder now also lists seven free academies and,
once a quarter, four publishers' AI book lists, all checked by hand ([architecture](../../architecture.md)). The
watermark gap was closed by plan row N370. Since N372 the quarterly check also covers one practice-test vendor's AI
page, a lagging signal of exam demand ([certifications](../../sdlc-lcm/ai-certifications-landscape.md#practice-test-vendors)).

## Reading the signals together

- A theme counts as a trend only when it shows up in more than one signal and in the corpus's own sources,
  such as papers read in full, releases or vendor documentation. One signal alone is a lead.
- Record the read date and, for markets, the settlement source and rule next to every figure.
- Compare like with like: a price change over weeks on the same contract, or the same RFS theme across
  seasons, rather than one reading.

## Sources

| Source | Type | Read |
|---|---|---|
| [Kalshi help centre][kalshi-help] | Venue (first-party) | 2026-12-06 |
| [Kalshi API: market-data quick start][kalshi-quickstart], [series list reference][kalshi-api-series] | Venue documentation | 2026-12-06 |
| [Kalshi API: get series][kalshi-api-one], [get markets][kalshi-api-markets], and the records of the series named above | Venue documentation and data | 2026-12-15 |
| [EVDESK home][evdesk], [markets][evdesk-markets], [science and technology markets][evdesk-scitech] | Third-party front end for Kalshi | 2026-12-06 |
| [Polymarket documentation][polymarket-docs] | Venue documentation | 2026-12-06 |
| [Manifold AI topic][manifold-ai] | Venue | 2026-12-06 |
| [Y Combinator Requests for Startups][yc-rfs] | Investor (first-party) | 2026-12-06 |
| [Sequoia: 2026: This is AGI][sequoia-agi], [AI Ascent 2026][sequoia-ascent] | Investor (first-party) | 2026-12-06 |
| [GitHub Trending][gh-trending] | Platform page | 2026-12-06 |
| [GitHub search API][gh-search-api], [searching for repositories][gh-search-repos], [Acceptable Use Policies][gh-aup] | Platform documentation | 2026-12-06 |
| [arXiv API][arxiv-api], counts of titles and abstracts | Repository data (first-party) | 2026-12-16 |
| [GH Archive][gharchive], [igrigorik/gharchive.org][gharchive-repo] | Project site and repository (first-party) | 2026-12-11 |
| [O'Reilly Radar feed][oreilly-radar-feed], titles, dates and links only | Publisher feed (first-party) | 2026-12-20 |
| [Claude text watermark][claude-watermark] | Vendor documentation | 2026-12-20 |
| [How Claude's text watermark works][claude-watermark-news] | Vendor announcement (2026-08-14) | 2026-12-20 |

[kalshi-help]: https://help.kalshi.com/
[arxiv-api]: https://info.arxiv.org/help/api/user-manual.html
[kalshi-quickstart]: https://docs.kalshi.com/getting_started/quick_start_market_data
[kalshi-api-series]: https://docs.kalshi.com/api-reference/market/get-series-list
[kalshi-api-one]: https://docs.kalshi.com/api-reference/market/get-series
[kalshi-api-markets]: https://docs.kalshi.com/api-reference/market/get-markets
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
[findarepo]: https://findarepo.com/categories/ai-agents/
[findarepo-method]: https://findarepo.com/about/methodology/
[gharchive]: https://www.gharchive.org/
[gharchive-repo]: https://github.com/igrigorik/gharchive.org
[oreilly-radar-feed]: https://www.oreilly.com/radar/feed/
[claude-watermark]: https://platform.claude.com/docs/en/build-with-claude/text-watermark
[claude-watermark-news]: https://www.anthropic.com/news/claude-text-watermark
