---
title: AI Trend Signals Landscape
purpose: "AI trend signals: prediction markets, investor requests, arXiv counts, GitHub Trending, GH Archive, a publisher feed trial and agent hackathons; what each measures, how to read them, a dated snapshot."
created: 2026-12-06
updated: 2026-12-27
status: assess
---

## What It Is

The rest of the corpus documents tools, papers and practices. This doc covers six signals from outside it
that show what traders, funds, researchers, GitHub users, publishers and hackathon organisers are pointing at. Each signal measures something different, and
none of them is evidence of adoption:

| Signal | What it measures | What it does not measure |
|---|---|---|
| [Prediction markets](#prediction-markets) | What traders will pay for a contract that settles on a named source, such as a leaderboard on a date | Whether the source is a good measure; thin markets move on small sums |
| [Investor requests](#investor-requests) | What a fund says it wants founders to build | What gets built, funded or used |
| [Research papers](#research-papers-arxiv) | What share of new arXiv papers name a term | Use, quality, or whether the paper is about the term |
| [GitHub Trending](#github-trending) | Which repositories gained the most stars over a day or a week | Use, quality or security; stars can be gamed |
| [Publisher feed](#publisher-feed-oreilly-radar) | Which names a publisher's essays put in their titles | Whether anyone uses them; tried once and not adopted |
| [Agent hackathons](#agent-hackathons) | What organisers and sponsors ask builders to make | Adoption; samples are small, local and shaped by sponsors |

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
them (read 2026-12-15; the capability-score, Arena-score, math-rank, market-share and app-download rows read 2026-12-27); a selection, not the full list:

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
| Capability score | `KXAASCORE` ("Artificial Analysis intelligence score"), `KXEPOCHLEVEL` ("Highest Epoch AI capability score"), `KXMETRHORIZON` ("AI task-completion time horizon") | Artificial Analysis, Epoch AI and METR respectively |
| Arena score | `KXARENASCORE` ("AI Arena Score"), `KXLLMH2H` ("AI model head-to-head") | Arena text leaderboard, style control removed |
| Math model rank | `KXMATHAI` ("Top Math AI") | Arena text leaderboard, math category |
| Market share | `KXANTHSHARE`, `KXOPENSHARE`, `KXGOOGSHARE`, `KXDEEPSHARE` | OpenRouter AI market share |
| Market share | `KXOPENSOURCESHAREOR` ("Open-weight AI market share (OpenRouter)") | OpenRouter open and closed split |
| App downloads | `KXCLAUDEAPP`, `KXGPTAPP`, `KXGEMINIAPP`, `KXGROKAPP` | Carbon Arc |

Three cautions when reading them:

- **Similar titles are different contracts.** "AI Coding" and "Best AI coding model" settle on different
  leaderboards, so their prices don't compare.
- **Each share series measures one gateway's traffic**: Vercel's for the spend and request series (top labs
  only) and OpenRouter's for the market-share series. None says anything about the market as a whole.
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

**Snapshot, open-source alternatives lists seen 2026-12-23 to 2026-12-25 (posts not cited).** Social posts that
list open-source replacements for commercial apps named the seven apps below. The facts come from each repository
(README, LICENSE, `gh api`, read 2026-12-26), not from the posts. This list is not from GitHub Trending, and the
star counts are all-time totals, not weekly gains.

| App | What it is | Stars | Licence | Last push | Caveat |
| --- | --- | --- | --- | --- | --- |
| [Open WebUI][alt-openwebui] | Chat interface for Ollama and OpenAI-compatible APIs; v0.14.3 released 2026-12-18 | 162,158 | Own licence: BSD-style plus a branding clause | 2026-12-25 | The clause forbids altering, removing, hiding or replacing its branding in any deployment or distribution, unless no more than 50 people use it in any rolling 30 days or the licensee has written permission or an enterprise licence; so not a plain open-source licence |
| [OpenCut][alt-opencut] | "The open-source CapCut alternative", a video editor | 101,127 | MIT | 2026-09-24 | README says it is being rewritten from the ground up and points users to the previous version, whose repository is now archived |
| [Voicebox][alt-voicebox] | Local-first voice cloning, speech and dictation studio | 63,786 | MIT | 2026-12-16 | Agents can speak through it via its MCP server |
| [Handy][alt-handy] | Offline speech-to-text | 43,944 | MIT | 2026-12-22 | |
| [Meetily][alt-meetily] | Local meeting transcription and notes | 33,747 | MIT | 2026-12-25 | API, MCP and team features are in the paid Meetily PRO |
| [OpenSEO][alt-openseo] | "Open source alternative to Semrush and Ahrefs" | 31,476 | MIT | 2026-12-24 | Ships an MCP server and Agent Skills; data needs your own paid DataForSEO API key |
| [OpenWhispr][alt-openwhispr] | Dictation with local or bring-your-own-key cloud models | 14,200 | MIT | 2026-12-25 | Also sells paid cloud plans |

Most are apps for people first, though several also connect to AI agents (OpenSEO and Voicebox through MCP). Read
the list as a lead on interest in open-source, often local, alternatives, not as evidence of demand or use, and
check any of them under the pruning rule before adding it elsewhere.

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

## Agent hackathons

What hackathon organisers and their sponsors ask builders to make shows which agent problems they want solved and
which products they want tried. It is a small, local and sponsor-shaped signal. This section records themes and
leads, not an event calendar. The plan is a weekly manual check of event leads. Each site's terms are read before
any automated read, and sites whose terms ban robots or scraping are skipped.

**First check (read 2026-12-22).** Four events, three of them run by one Berlin organiser,
[AI Agents Berlin][aib-nov], and all in Germany. Treat what follows as leads, not market trends.

| Event | Date | Tracks or theme | Scale |
|---|---|---|---|
| [Agentic Commerce x402 Hackathon][aib-x402], AI Agents Berlin with the Algorand Foundation and 42 Berlin Blockchain | 6-7 June 2026, Berlin | Agentic commerce and infrastructure. The x402 payment protocol on Algorand was required to win a prize | 41 projects (28 commerce, 13 infrastructure); USD 21,000+ in USDC (a US dollar stablecoin), half paid on agreed milestones |
| [AI Agents Hackathon][ais-hack] at AI Agents Summit 2026, AI Agents Berlin | 19-20 June 2026, Berlin | Agentic commerce (procurement, negotiation, agent-to-agent payments) and agent infrastructure (memory, identity, orchestration, evaluation, verifiable logs) | USD 3,000+ on the event page, USD 4,000+ on the organiser's [season page][aib-season]; no winners published on the pages read |
| [Agentic Hackathon: From Research to Commerce][aib-nov], AI Agents Berlin with The Delta Campus | 27 November 2026, Berlin | Research agents and agentic commerce, plus four partner challenges | 510+ registered, 110+ checked in, 37 projects (23 commerce, 14 research) |
| [AI Hackathon Nights Hamburg: Building with Agent Harnesses][ainights-hh], AI Nights with LangChain, hackers&wizards and AXDN | 4 December 2026, Hamburg | Build a deep agent on a harness, the scaffolding that lets a model plan, use tools and recover from errors | LangSmith credits as prizes: USD 3,000, 2,000 and 1,000 for the top three on the page, "up to $3,000" in its summary; whether it ran as scheduled is not confirmed on the page |

**Seen at both organisers:**

- **Some work targets the layer around the model.** The Hamburg night is about harnesses. One of the four
  27 November partner challenges ([Norma brief][brief-norma]) scores how a team governs its coding agents through a
  Model Context Protocol (MCP) server and pull request checks. The June summit hackathon had an infrastructure track.
- **Sponsors' products set the theme or the tooling.** LangSmith in Hamburg, with its credits as prizes; a required
  payment stack in June; in November, challenges built on idealo's and Norma's own MCP servers, one with a product
  licence as a prize.

**Seen at one organiser only:**

- **Commerce drew most entries** at AI Agents Berlin's two events with published track splits: 23 of 37 projects in
  November and 28 of 41 in early June, where the commerce track also had the larger prize pool (USD 11,000 against
  7,000, per the [season page][aib-season]). The June events centred on payment rails; none of the four November
  partner briefs required a payment.
- **Trust in agent actions:** identity and reputation recur in the summit's infrastructure track, the
  [Affinidi brief][brief-affinidi] and the June winners; spending limits (Affinidi) and verifiable logs or receipts
  also appear.
- **Some judging goes beyond the demo.** The summit hackathon page lists whether the agent acts without human prompting,
  next to demo quality. The [Stackgini brief][brief-stackgini] decides on products new to every team and checks that
  each cited source says what the agent claims. The [Norma brief][brief-norma] puts 60 of 100 points on the team's
  written note.

**One registrant figure.** Among 27 November registrants who named a stack (235 of 331 who answered, from 494
approved guests; registrants, not the people who attended), 59% built on the Claude Agent SDK, 42% on the OpenAI
Agents SDK, 33% on n8n or other low-code tools and 32% on LangChain or LangGraph, per the
[organiser's recap][aib-nov] (read 2026-12-22). The shares add up to more than 100%, so registrants could name more
than one, and n8n was also a tooling partner of the event. This is one Berlin event's sign-up form, not a market share.

## Reading the signals together

- A theme counts as a trend only when it shows up in more than one signal and in the corpus's own sources,
  such as papers read in full, releases or vendor documentation. One signal alone is a lead.
- Record the read date and, for markets, the settlement source and rule next to every figure.
- Compare like with like: a price change over weeks on the same contract, or the same RFS theme across
  seasons, rather than one reading.
- A personal news digest can collect leads but is not a signal of its own. [Horizon][horizon-repo] (MIT,
  17,819 stars, release v2.0.0 on 2026-12-24; `gh api` and README read 2026-12-25) gathers Hacker News,
  RSS, Reddit, Telegram, X, GitHub events and releases and news searches, has a language model score each
  item against a 0–10 rubric the user can define in profiles, and publishes a daily briefing as Markdown, a GitHub Pages site,
  email or webhooks; it supports several model providers, including local models through Ollama, and
  exposes its stages over MCP. Its ranking is a rubric applied by a model, so treat what it
  surfaces as leads to check against the signals above.

## Sources

| Source | Type | Read |
|---|---|---|
| [Kalshi help centre][kalshi-help] | Venue (first-party) | 2026-12-06 |
| [Kalshi API: market-data quick start][kalshi-quickstart], [series list reference][kalshi-api-series] | Venue documentation | 2026-12-06 |
| [Kalshi API: get series][kalshi-api-one], [get markets][kalshi-api-markets], and the records of the series named above | Venue documentation and data | 2026-12-15; rows added 2026-12-27 |
| [EVDESK home][evdesk], [markets][evdesk-markets], [science and technology markets][evdesk-scitech] | Third-party front end for Kalshi | 2026-12-06 |
| [Polymarket documentation][polymarket-docs] | Venue documentation | 2026-12-06 |
| [Manifold AI topic][manifold-ai] | Venue | 2026-12-06 |
| [Y Combinator Requests for Startups][yc-rfs] | Investor (first-party) | 2026-12-06 |
| [Sequoia: 2026: This is AGI][sequoia-agi], [AI Ascent 2026][sequoia-ascent] | Investor (first-party) | 2026-12-06 |
| [GitHub Trending][gh-trending] | Platform page | 2026-12-06 |
| [Open WebUI][alt-openwebui], [OpenCut][alt-opencut], [Voicebox][alt-voicebox], [Handy][alt-handy], [Meetily][alt-meetily], [OpenSEO][alt-openseo], [OpenWhispr][alt-openwhispr] | Repositories: README, LICENSE, `gh api` stars, release and last push | 2026-12-26 |
| [GitHub search API][gh-search-api], [searching for repositories][gh-search-repos], [Acceptable Use Policies][gh-aup] | Platform documentation | 2026-12-06 |
| [arXiv API][arxiv-api], counts of titles and abstracts | Repository data (first-party) | 2026-12-16 |
| [GH Archive][gharchive], [igrigorik/gharchive.org][gharchive-repo] | Project site and repository (first-party) | 2026-12-11 |
| [O'Reilly Radar feed][oreilly-radar-feed], titles, dates and links only | Publisher feed (first-party) | 2026-12-20 |
| [Claude text watermark][claude-watermark] | Vendor documentation | 2026-12-20 |
| [How Claude's text watermark works][claude-watermark-news] | Vendor announcement (2026-08-14) | 2026-12-20 |
| AI Agents Berlin: [27 November recap][aib-nov], [x402 recap][aib-x402], [season page][aib-season] | Organiser (first-party) | 2026-12-22 |
| [AI Agents Summit 2026 hackathon][ais-hack] | Organiser (first-party) | 2026-12-22 |
| [Thysrael/Horizon][horizon-repo] | Project repository: README, LICENSE, releases (first-party) | 2026-12-25 |
| [AI Nights Hamburg event page][ainights-hh] | Organiser (first-party) | 2026-12-22 |
| AI Agents Berlin challenge briefs, 27 November: [Norma][brief-norma], [Affinidi][brief-affinidi], [Stackgini][brief-stackgini], [idealo][brief-idealo] | Organiser (first-party, PDF) | 2026-12-22 |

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
[alt-openwebui]: https://github.com/open-webui/open-webui
[alt-opencut]: https://github.com/OpenCut-app/OpenCut
[alt-voicebox]: https://github.com/jamiepine/voicebox
[alt-handy]: https://github.com/cjpais/Handy
[alt-meetily]: https://github.com/Zackriya-Solutions/meetily
[alt-openseo]: https://github.com/every-app/open-seo
[alt-openwhispr]: https://github.com/OpenWhispr/openwhispr
[gh-search-api]: https://docs.github.com/en/rest/search/search
[gh-search-repos]: https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories
[gh-aup]: https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies
[findarepo]: https://findarepo.com/categories/ai-agents/
[findarepo-method]: https://findarepo.com/about/methodology/
[horizon-repo]: https://github.com/Thysrael/Horizon
[gharchive]: https://www.gharchive.org/
[gharchive-repo]: https://github.com/igrigorik/gharchive.org
[oreilly-radar-feed]: https://www.oreilly.com/radar/feed/
[claude-watermark]: https://platform.claude.com/docs/en/build-with-claude/text-watermark
[claude-watermark-news]: https://www.anthropic.com/news/claude-text-watermark
[aib-nov]: https://aiagentsberlin.xyz/agentic-hackathon
[aib-x402]: https://aiagentsberlin.xyz/agentic-commerce-hack
[aib-season]: https://aiagentsberlin.xyz/season-2
[ais-hack]: https://ai-agents-summit.com/ai-agents-hackathon
[ainights-hh]: https://ainights.ai/en/events/01-hackathon-night-hamburg/
[brief-norma]: https://aiagentsberlin.xyz/ah3-brief-norma.pdf
[brief-affinidi]: https://aiagentsberlin.xyz/ah3-brief-affinidi-trust-boris.pdf
[brief-stackgini]: https://aiagentsberlin.xyz/ah3-brief-stackgini-agents-with-taste.pdf
[brief-idealo]: https://aiagentsberlin.xyz/ah3-brief-idealo.pdf
