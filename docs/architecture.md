---
title: Architecture - ai-agents-research
purpose: Document hierarchy, conventions, and downstream consumer relationships for the ai-agents-research repository
created: 2026-03-22
updated: 2026-12-31
status: reference
---

## Architecture: ai-agents-research

## Overview

This is a research-only repository — no code, only structured markdown documents. The "architecture" is the document hierarchy, naming conventions, and the scheduled GitHub Actions workflows (monitors and reminders) that keep it current.

## Document Hierarchy

```text
ai-agents-research/
├── docs/
│   ├── cc-native/             # Anthropic-native CC features
│   │   ├── agents-skills/     # Agent spawning, skills, orchestration patterns
│   │   ├── ci-remote/         # GHA, cloud sessions, remote access, web auth
│   │   ├── configuration/     # Hooks, fast mode, model/provider config, CLI ref
│   │   ├── context-memory/    # Extended context, memory system, llms.txt
│   │   ├── examples/          # Worked examples and reference workflows
│   │   ├── model-internals/   # Model-level interpretability research
│   │   ├── plugins-ecosystem/ # Official plugins, community plugins, cowork API
│   │   ├── sandboxing/        # Sandbox internals (bwrap, platforms, permissions)
│   │   └── sessions/          # Session lifecycle, artifacts, schemas
│   ├── cc-community/          # Community skills, tooling, CLAUDE.md patterns
│   ├── non-cc/                # Non-CC coding agents (JetBrains Air, DeerFlow, Goose, ...)
│   │   └── <section>/         # 9 subdirs mirroring non-cc/README.md sections (orchestrators, agents, coding-agents, knowledge-management, reference, context-memory, infrastructure, frameworks, protocols)
│   ├── sdlc-lcm/              # SDLC + product lifecycle management specs
│   ├── _topics/               # Cross-subject hub indexes (memory, knowledge-graphs, rag, code-tooling, visualization, context, skills, plugins, harness, long-running, cost, evals-benchmarks, security, data, agentic-web, management, knowledge-management, dev-platforms, model-internals); pointers only
│   ├── learnings/             # Cross-repo compound learnings hub (CRLA write-back target)
│   │   └── per-repo/          # Per-repo pattern distillations
│   ├── research/              # Auto-generated cumulative agentic-AI paper index (rxiv eval)
│   ├── plans/                 # Plan/design docs (durable plan-mode output; backlog = GitHub Issues)
│   └── archive/               # Retired Agents-eval era docs
├── triage/                    # Auto-generated monitor outputs (at repo root)
│   ├── cc-changelog/          # CC changelog + native-sources triage
│   ├── community/             # Community-sources triage
│   ├── status-monitor/        # CC status page incident archive + stats
│   └── rxiv/                  # ArXiv paper eval triage (filtered by RXIV_TOPIC)
├── scripts/                   # Site-info + font-fetch helpers (stdlib-only); cc-multi-account.sh (CLAUDE_CONFIG_DIR profiles); cc_cache_usage.py (prompt-cache report for one CC transcript)
├── tests/                     # Unit tests for scripts/ + .github/scripts/lib modules
├── ui/                        # gh-pages site: the doc graph (doc-graph.html), a root redirect (index.html), assets
├── changelog.d/               # scriv changelog fragments (collected on release)
└── .github/
    ├── workflows/             # content-monitor crons, link-rot, m365-drift + plan-reconcile health monitors, gh-trending and kalshi-watch lead scans, newsletter and course reminders, manual model evals, lint, release, Pages
    ├── actions/               # Composite actions (create-triage-pr)
    ├── scripts/               # Monitor scripts, plan-reconcile.py + shared lib/
    └── state/                 # Per-monitor fingerprint files (committed)
```

## Planning & Roadmap

- **Backlog / roadmap** — [GitHub Issues](https://github.com/qte77/ai-agents-research/issues) are the single source of truth for planned and deferred work (per #191; the former static `docs/TODO.md` was retired to avoid CHANGELOG/issue duplication).
- **Design docs** — `docs/plans/` holds durable plan/design docs (the saved output of plan-mode work); each links its tracking issue. See [docs/plans/README.md](plans/README.md).
- **Plan vs live state** — `make reconcile` (`.github/scripts/plan-reconcile.py`) checks every PR/issue cited in the newest plan's remaining-work table, in any repo, and flags rows whose text disagrees with GitHub (#768). Run it before reporting what is open or blocked; `plan-reconcile-monitor` also runs it weekly.
- **KB hygiene** — `make audit` (`.github/scripts/kb-audit.py`) reports what CI does not check: near-duplicate paragraphs, terms defined outside their glossary owner, overlong docs, old or missing read dates and dead relative links under `.claude/`. It only reports and is not part of `make lint`; thresholds are flags (`--help`).
- **CC surface gaps** — `make cc-surface-diff` (`.github/scripts/cc-surface-diff.py`) compares saved vendor texts (`claude --help`, the docs page list, the commands page, the upstream changelog) with the CLI reference, the tools inventory and the docs index, and lists vendor names that no changelog entry mentions. It only reports; inputs: [CONTRIBUTING.md](../CONTRIBUTING.md).
- **Landed work** — `CHANGELOG.md` `[Unreleased]` records what has merged.

## Analysis Format Convention

Every research document follows this four-section structure:

1. **What it is** — Brief description of the feature or agent
2. **How it works** — Mechanism, internals, observed behavior
3. **Adoption decision** — the doc's `status` ([CONTRIBUTING.md §2](../CONTRIBUTING.md#2-frontmatter-status): `adopt`, `trial`, `assess` or `hold`) with rationale
4. **Action items** — Concrete next steps for downstream repos

This format ensures each doc is directly actionable, not just descriptive.

## Frontmatter Conventions

All documents carry YAML frontmatter, including the doc's `status:` (there is no body status badge). The rules live in [`schema/frontmatter.schema.json`](schema/frontmatter.schema.json) (JSON Schema, with each key's RDF (Resource Description Framework) term), explained in [CONTRIBUTING.md §1–§2](../CONTRIBUTING.md#1-frontmatter); `make check_frontmatter` and `make check_status` read it.

## Automated Monitors

The repo runs fifteen scheduled workflows. The table lists them by kind; the paragraphs after it give the details of each. Content monitors open a triage PR when they find new content.

| Workflow | Kind | Source | Output | Schedule (UTC) |
|---|---|---|---|---|
| `cc-status-monitor` | Content monitor | Anthropic status page | `triage/status-monitor/` | Monday 09:00 |
| `cc-changelog-monitor` | Content monitor | CC release notes + GH issues/discussions + Anthropic blog + Claude changelog RSS; issue search over the Claude Code and Agent SDK repos | `triage/cc-changelog/`; `issues-watch` issue | Monday 09:00 |
| `cc-changelog-community-monitor` | Content monitor | GitHub awesome-lists | `triage/community/` | Monday 10:00 |
| `rxiv-paper-eval` | Content monitor | `qte77/gha-rxiv-feed-action` CSVs → decision-model relevance gate (Clef via `decide()`), chat-LLM fallback for uncertain papers | `triage/rxiv/` | Tuesday 09:00 |
| `learnings-aggregator` | Aggregator | `AGENT_LEARNINGS.md` of mapped qte77 repos | `docs/learnings/per-repo/` (PR) | Monday 11:00 |
| `link-rot-monitor` | Health monitor | lychee over all links | `link-rot` issue | Monday 12:00 |
| `m365-drift-monitor` | Health monitor | Microsoft Learn pages the Microsoft 365 Copilot doc cites | `m365-drift` issue + state PR | Monday 13:00 |
| `plan-reconcile-monitor` | Health monitor | Newest plan vs. the PRs and issues it cites | `plan-drift` issue | Monday 14:00 |
| `decision-model-eval` | Drift check | Decision-model gold sets | `decision-drift` issue | 1st of the month, 15:00 |
| `gh-trending-monitor` | Lead scan | GitHub repository search | `gh-trending` issue | Monday 15:00 |
| `kalshi-watch` | Lead scan | Kalshi public market-data API | `kalshi-watch` issue | Monday 16:00 |
| `newsletter-reminder` | Reminder | None | `newsletter-check` issue | Monday 08:00 |
| `dlai-course-reminder` | Reminder | None | `course-check` issue | 1st of the month, 07:00 |
| `reassess-ledger-reminder` | Reminder | `.github/state/reassess-ledger.jsonl` | `reassess-due` issue | Monday 17:00 |
| `decision-index-reminder` | Reminder | None | `index-check` issue | Monday 18:00 |

**Trend signals.** Of the six external signals in the [trend signals landscape](non-cc/reference/ai-trend-signals-landscape.md), two have a scheduled reader: prediction markets (`kalshi-watch`) and GitHub Trending (`gh-trending-monitor`, which stands in for the Trending page with search queries). `rxiv-paper-eval` reads new papers as leads but does not count what share of papers name a term. Investor requests and agent hackathons have no workflow (the landscape plans a weekly manual check of hackathon leads), and the publisher feed was tried and not adopted. No workflow joins signals, so the landscape's rule that a trend must show up in more than one signal and in the corpus's own sources is applied by hand. How a session works these outputs is in [CONTRIBUTING.md § Auto-generated content](../CONTRIBUTING.md#auto-generated-content).

A content source whose fetch fails is listed as skipped, with the reason, in the report, the triage PR and the run summary (#811). A run in which no source returns any entries exits 2 and fails the job instead of opening an empty triage PR (#916).

**Exit codes.** The monitor entry scripts exit 0 when there is nothing new, 1 when there are new items and 2 on an error. Their `main()` runs through `run_main` in `.github/scripts/lib/monitor_utils.py`, so a crash or a `sys.exit("message")` inside it exits 2, not 1, which the workflows read as new content (N511); an import error before `main()` still exits 1. Their workflows fail the job on any other code (plan-reconcile's since N527).

**Third-party text.** Report tables quote titles and descriptions written by third parties, and the arXiv index quotes LLM extracts of third-party papers. `neutralise_cell` in `.github/scripts/lib/monitor_utils.py` turns such text into a one-line code span, so GitHub renders no mentions, issue references, links or HTML from it (N512). The shared report table and the trending, issues-watch and kalshi-watch tables use it for every cell. The arXiv index and the Extracts section of the weekly arXiv triage PR (`render-rxiv-extracts.py`) go through `neutralise_markup`: a field that holds such markup becomes a code span, clean text still reads as prose, line breaks become spaces so a field can't start a heading or table, and a paper is linked only when its id is an arXiv id. The eval's own `summary.md` still goes into that PR body as is.

The Claude changelog feed holds only its latest 50 items, so the native-sources monitor reports each item once by fingerprint and skips the keyword coverage check, which every short changelog title passed when tested (N438). When none of the feed's previously seen items is still listed, the report warns that items may have been missed, and the warning alone opens the triage PR.

The Claude Code enhancement issues source reads every open issue created in the last 8 days, page by page, instead of the newest 300, which covered only about 3 to 4 days of filings against the weekly run (N448). Its page cap of 2000 issues is over twice the busiest week seen; if it is ever reached, the run writes a warning to the job log and the step summary that older issues in the window were not read. The window is fixed, so a failed or skipped run is not made up the following week, and an issue labelled as an enhancement more than 8 days after it was opened is not read. The report table still lists the first 30 new entries per source, with a count of the rest.

Each monitor commits its state-fingerprint file in `.github/state/` alongside the triage PR for content-stable dedup across runs. The rxiv eval skips PR creation when the assembled report fingerprint matches the prior emission for the same `(server, year, week)` key. The CC changelog monitor's trigger uses `releases.atom` entry ids as its dedup ledger for feed-covered versions, falling back to the scan-doc version cutoff for any version the feed doesn't cover (a gap, or the feed being unavailable entirely) — `CHANGELOG.md` stays the sole content source either way (#410). It also records which version the `latest` and `stable` release channels serve, as one line in its report and step summary; that line never triggers a PR (plan 0023 row N298).

**`link-rot-monitor`** (Monday 12:00 UTC) is a **health** monitor rather than a content monitor: it runs lychee weekly and upserts (then auto-closes) a single `link-rot` issue when external links break. See [Lint Gate](#lint-gate).

**`m365-drift-monitor`** (Monday 13:00 UTC, added 2026-10-24, #720) is also a health monitor: it
re-fetches the Microsoft Learn pages the Microsoft 365 Copilot doc relies on, compares each page's
`ms.date` and checks the doc's stored quote is still present, and upserts a single `m365-drift` issue
on any change or failed fetch (no page text is copied). An entry may also carry a `due` date (YYYY-MM-DD)
for a dated event the doc predicts; once it passes, the entry is reported even if the page is unchanged
(#764). Its state file is refreshed through a triage PR like the content monitors (#705).

**`plan-reconcile-monitor`** (Monday 14:00 UTC) runs `make reconcile` weekly and upserts (then auto-closes) a single `plan-drift` issue when a row of the newest plan disagrees with the live state of the PRs/issues it cites, so a merged blocker can't stay "blocked" between sessions. It fails the job, rather than filing an issue, when `gh` can't authenticate.

**`decision-model-eval`** (1st of each month, 15:00 UTC; also manual) is a drift check for the decision models (plan 0013 row A7): it reruns the G1 gold sets (papers and issues, plus the held-out `papers-w48` set since plan 0020 rows N129 and N130) with Clef, Clef-flash and Jev 1.13.0, writes `metrics.json`, compares with the committed `.github/scripts/data/gold/baseline.json` (for the model a consumer uses, `clef:clef`: ROC-AUC drop above 0.03, or a recommended `hi` moving by more than one 0.05 step; other moves are run-summary notes and warnings since plan 0020 row N132; Brier shown, not flagged) and upserts (then auto-closes) a single `decision-drift` issue. Manual runs show the same comparison in the run summary without touching the issue. A manual run on 2026-11-12 reproduced the Clef and Clef-flash baseline exactly.

**`newsletter-reminder`** (Monday 08:00 UTC) is a reminder, not a monitor: it fetches nothing and opens a single `newsletter-check` issue asking for the weekly manual check of André Lindenberg's *Artificial Engineering* newsletter on LinkedIn, or comments on that issue if it is still open. The check itself stays manual, in a local session (owner decision, 2026-11-23; the reminder issue was added at the owner's request on 2026-11-30); closing the issue marks it done.

**`gh-trending-monitor`** (Monday 15:00 UTC, plan 0023 row N186) is a lead scan, not a health check. GitHub Trending has no API (see [ai-trend-signals-landscape.md](non-cc/reference/ai-trend-signals-landscape.md)), so it runs two repository searches per source, either an AI topic (`ai-agents`, `agentic-ai`, `llm`, `mcp-server`, `claude-code`) or a keyword matched in the repo name or description (`agent`, `llm`, `mcp`, `claude`; plan 0023 row N218, for repos that set no topics), 18 searches in all: repos created in the last 7 days, most stars first, and repos created in the last 180 days and pushed in the last 30, ranked by stars gained since the previous run. Each table shows at most 25 rows and, when it is cut, says how many it left out (plan 0024 row N474). It writes one `gh-trending` issue, edited in place while open. The star counts it diffs against are stored as a hidden block in that issue's body rather than committed, because state commits from the workflow token would be unsigned; closing the issue keeps the baseline, as the next run reads the newest such issue the workflow filed (hand-labelled issues are ignored) and opens a new one. A manual run less than six days after the stored baseline keeps that baseline, so the weekly comparison still spans a week. It fails the run on an API error or rate limit, on no results at all, or on an empty report; incomplete results, a source query with no results and a baseline cut short by the state size cap become warnings, and the report states each source's entry bar (the fewest stars among its tracked repos). `issue-triage` skips `gh-trending` issues, whose bodies are third-party repo descriptions.

**`kalshi-watch`** (Monday 16:00 UTC, plan 0023 row N210) is also a lead scan. It reads Kalshi's public market-data API, which needs no key, so the script gets no credential: the series in the Science and Technology and Companies categories tagged `AI`, `AI Labs` or `AI Indices`, except three off-topic robotaxi and humanoid-robot series named in the script (plan 0023 row N280), then each series' open markets. It writes one `kalshi-watch` issue with last-price moves of 0.05 or more, probable first trades (a stored price of 0 that now has a value) and new markets since the previous run, the most traded open markets, and the settlement sources from the API record of each series in those tables, plus the series that list none (name and host in code spans, never links). The price-move, first-trade, new-market and most-traded tables show at most 30 rows each and say how many they left out (plan 0024 row N472). The previous prices live in a hidden block in the issue body, as for `gh-trending`. A run less than 6 days after that baseline (say, a manual run the day after the Monday one) reports against it but keeps it, so the next weekly run still covers a week; the manual run's `force` input replaces it anyway, and scheduled runs always replace it, so an off-Monday baseline never carries into the next week. It backs off and retries on HTTP 429, 5xx and network errors, then fails the run, as it does on any other API error, on no AI series or on no open markets. `issue-triage` skips `kalshi-watch` issues too, whose bodies are third-party market titles.

**Upstream issues watch** (a step of `cc-changelog-monitor`, plan 0024 row N525) runs one issue search per repository, `anthropics/claude-code`, `anthropics/claude-agent-sdk-python` and `anthropics/claude-agent-sdk-typescript`: issues opened in the last 8 days, most reactions first, at most 10 per repository, with the number left out stated. Ranking by recent updates instead would only repeat long-standing issues. It writes one open `issues-watch` issue, edited in place (hand-labelled issues are ignored), and never opens a triage PR. Each reference and title is a code span, so the report links nothing and leaves no cross-reference on the upstream issue; titles lose HTML, control characters and anything shaped like a mail address. It runs even when an earlier step of the monitor fails. A failed or malformed answer for one repository becomes a warning named in the report; the step fails when every search fails or no issue is listed at all, which for these repositories means a broken query, not a quiet week. The rows are unverified leads, and `issue-triage` skips `issues-watch` issues, whose bodies are upstream titles.

**`dlai-course-reminder`** (1st of each month, 07:00 UTC, also manual; plan 0023 rows N291, N369 and N372) is a reminder like `newsletter-reminder`: it fetches nothing and opens a single `course-check` issue asking for a manual check of the DeepLearning.AI course listing and seven free academies for new courses on AI agents, coding agents and Claude Code, plus, each quarter, four publishers' AI book lists and one practice-test vendor's AI page, or comments on that issue if it is still open. The site answers automated clients with HTTP 403 and its terms of use forbid getting around features that restrict use of the site, so the check stays manual, in a browser; closing the issue marks it done. Write-ups of new courses are summaries in our own words with a link, never reproduced transcripts.

**`learnings-aggregator`** (Monday 11:00 UTC, also manual) copies the `AGENT_LEARNINGS.md` files of mapped qte77 repos into `docs/learnings/per-repo/` and opens a PR when any of them changes; its state file is `.github/state/learnings-aggregator-state.json`.

**`reassess-ledger-reminder`** (Monday 17:00 UTC, also manual; plan 0023 row N317) is a reminder like `newsletter-reminder` and fetches nothing. `.github/state/reassess-ledger.jsonl` lists claims parked for a later re-check, one JSON object per line. Each entry has an id, a state, a due date, the claim, the doc that carries it and the source to re-read. There are four states: `hold` (a claim left unconfirmed), `follow-up` (waiting on an outside event), `resubmission` (a dropped lead to re-run through its filter) and `representment` (a correction sent upstream, waiting on its answer). `make reassess` (`.github/scripts/reassess-ledger.py`; `--ledger PATH` reads another ledger, `--today YYYY-MM-DD` previews a later date) lists the due entries; the workflow upserts (then auto-closes) a single `reassess-due` issue. Exit codes: 0 means nothing is due, 1 means entries are due, and 2 means the ledger is missing or invalid, which fails the run. Resolve an entry in the PR that re-checks it: remove it, or move its due date and state on.

**Lead ledger** (plan 0024 row N517) is a state file with no workflow yet. `.github/state/lead-ledger.jsonl` holds one JSON object per lead: its id (the lowercase `owner/repo` for a GitHub repository, otherwise the URL as https with a lowercase host and without `www.`, port 80 or 443, fragment, `utm_*` query keys or trailing slash, and a lowercase path for other github.com pages), its kind (`repo`, `paper`, `product`, `page`), its status (`new` or one of the triage outcomes in [CONTRIBUTING.md § Auto-generated content](../CONTRIBUTING.md#auto-generated-content)), the date it was first seen, and its sightings, each with a date, the monitor or triage that saw it, and the star count for a repository. A triage records each lead it works with `.github/scripts/lead-ledger.py` (`--url`, `--kind`, `--by`, `--stars`, `--status`, `--date YYYY-MM-DD`, `--ledger PATH`); a repeat sighting is appended, or replaces the same source's sighting from the same day. The script exits 0 after recording and 2 on an unreadable, invalid or unwritable ledger, bad input or a date after today, leaving the file unchanged (a missing ledger counts as empty); `make test` checks the committed ledger. The monitors do not write to it yet, and the parked-claim ledger above stays separate.

**`decision-index-reminder`** (Monday 18:00 UTC, also manual; plan 0023 row N356) is a reminder like `newsletter-reminder`: it fetches nothing and opens a single `index-check` issue asking for the week's look at the Artificial Analysis Decision Index, or comments on that issue if it is still open. The site's terms of use restrict automated access, so CI never reads the page; the owner does the check, in a browser or with one read of that single page a week from an agent session (owner decision, 2026-12-18). Closing the issue marks it done. Only a few single results go into the docs, with credit, never tables or score lists.

**On-demand refresh (session-driven, not CI):** `.claude/workflows/refresh-docs.js` is a Claude Code Workflow-tool script (companion to the `adding-research-source` skill's `batch-sources` workflow) that re-verifies a given list of docs against their first-party sources — one read-only checker agent per doc plus an adversarial verifier per proposed correction set — and returns the proposed corrections, each with its own verdict (the session applies only those that hold), and the docs it could not check. The link-rot monitor guards URL *liveness*; `refresh-docs` guards claim *currency* (version gates, counts, renamed features). First run: the 2026-07-23 stale-cohort refresh (27 docs with `validated_links: 2026-03-*`).

## Lint Gate

These lint jobs run on every PR touching docs, workflows, or actions:

| Job | Tool | Scope |
|---|---|---|
| Markdown lint | `markdownlint-cli2` | root governance docs (`README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `AGENTS.md`, `AGENT_LEARNINGS.md`, `AGENT_REQUESTS.md`) + `docs/**/*.md` |
| Link check | `lychee` | external URLs the change adds to Markdown files (`added-urls.py`, which compares `lychee --dump` of the changed files at base and head, skipping `exclude_path`), and links inside the repo everywhere except hidden folders such as `.claude/` and paths `lychee.toml` excludes (`make check_links_changed`); a change to `lychee.toml`, the `Makefile` or the added-URL script, the weekly `link-rot-monitor` and a manual run of the lint workflow check every link. Configured via `lychee.toml`; github.com requests authenticated with the workflow `GITHUB_TOKEN` (#721) |
| Action lint | `actionlint` (+ `shellcheck` on the runner) | `.github/workflows/**`, `.github/actions/**` |
| Doc frontmatter | `make check_frontmatter` (`lib/doc_frontmatter.py`, stdlib) | content docs against `docs/schema/frontmatter.schema.json`; strict |
| Doc coverage | `make check_coverage` (`lib/doc_coverage.py`, stdlib) | every content doc under `docs/` is linked from its folder's README index and from at least one other doc or root file; every `#fragment` in a doc-to-doc link matches a heading (GitHub slug rules) or `<a id>` in its target |

The rxiv triage job additionally runs `markdownlint-cli2` against the assembled would-be PR content (with the action's H1 prepend simulated) and fails the job before opening a triage PR if the output is md-dirty.

## Doc Graph and Site

**Doc graph (plan 0009 row G, option C):** `make graph-data` runs `.github/scripts/build-doc-graph.py`, a stdlib-only builder backed by the unit-tested `lib/doc_graph.py`. `build_graph` holds doc nodes (bucket, status, title, doc type from the filename suffix, platforms) and `link` / `hub` edges with the line numbers and section fragments they occur on; external links make no node or edge. `site_graph` projects it onto `ui/doc-graph.json`: each doc's title, bucket, topic hubs (a hub row counts once per doc, even when it points at a section), hub state and clustering facets (`status`; `doc_type` from the filename suffix: analysis, landscape, reference, spec, runbook or other; `platforms` from `platform_scope`, or `claude-code` for `cc-native/` and `cc-community/` docs without one), and one edge per linked pair. The hub state comes from `doc_coverage.hub_filing`, the function the hub ratchet in `make check_coverage` also counts from, so a doc in no hub is shown as unfiled, exempt by rule (D6) or not hub content (README indexes, plans, research notes, example files and archived docs) exactly as the check classifies it. The JSON is a versioned contract: it carries `schema_version` and is described by `docs/schema/doc-graph.schema.json`, and `build-doc-graph.py` checks it (unique ids, edges between existing nodes, known doc types and hub states) before writing, exiting 1 with the problems on stderr instead of writing a bad file. The same corpus always gives byte-identical JSON, with no LLM involved. Link validity stays with lychee. The Pages deploy regenerates the JSON from `docs/` on every push to `main`, and the file is never committed, so it cannot drift. It is rendered at `/doc-graph.html` (`ui/doc-graph.html`, using the vendored vis-network): docs as dots coloured by top-level folder, topic hubs as diamonds, the hub index (`docs/_topics/README.md`) as a hollow star; the search box at the top of the side panel dims non-matching docs as you type and Enter zooms to the first match; the top bar shows the build metadata to the right of the theme picker; one checkbox per hub, one each for "Unfiled", "Exempt by rule" and "Not hub content" (a caption under each says which rule puts a doc there), and "Select all" filter the graph; a click opens the doc on GitHub in a new tab. Since plan 0016 N34 the page filters docs by status, doc type, platform, topic hub and `updated` date (filter chips with live counts and a 90-day timeline), opens a details panel per node, and lays docs out around their primary topic hub (layout springs only from a doc to its first checked hub; after settling, physics slows down and stops); the age colour has its own date picker beside the Colour by chips, starting on `updated` and named in the legend, apart from the timeline's (N416); the Colour by, Filters and Timeline panels start closed; a topic hub shows only while a doc passing the filters lists it; nodes carry `purpose`, `created` and `updated` from frontmatter.

**Build metadata:** every page shows the release version (`pyproject.toml`), last-modified date and commit link. The deploy writes `build.json` with `scripts/build-site-info.py` (pure logic in `pages_build.site_info`), and `ui/build-info.js` renders it.

**Live site:** <https://qte77.github.io/ai-agents-research/> — the doc graph at `/doc-graph.html`; `index.html` only redirects to it (plan 0016 N44: a separate landing page repeated the README and went stale). Docs without frontmatter dates (topic hubs, folder READMEs, examples) take their first and last commit dates from one `git log` pass in `build-doc-graph.py`, so the Pages checkout fetches full history; the details panel marks those dates as "first commit in this repo" or "last commit". A frontmatter `created` is the date the doc first existed as a file, upstream included, and survives moves and imports (`docs/schema/frontmatter.schema.json`).

### Published site (gh-pages)

The site applies the qte77 EyeRest brand (`qte77/qte77/brand/DESIGN.md`: zero-blue, warm umber/parchment), like the sibling repos `analyze-stock-kpi` and `paperverse`. Source lives in `ui/`:

| Path | Role |
|---|---|
| `ui/index.html` | Redirect from the site root to the doc graph |
| `ui/doc-graph.html` | Doc graph page; its JSON is built by the deploy |
| `ui/vendor/vis-network.min.js` | Self-hosted vis-network (the doc graph's renderer) — committed so the graph renders offline / without a CDN round-trip |
| `ui/style.css` | EyeRest design tokens + `@font-face` + layout |
| `ui/favicon.svg` | Adapted qte77 logo-mark |
| `ui/assets/fonts/*.woff2` | Self-hosted Inter + JetBrains Mono — committed (refresh with `make graph-fonts`); `@font-face` falls back to system-ui if absent |
| `scripts/pages_build.py` | Pure, unit-tested helpers — `site_info()` and `read_version()` for `build.json`; font helpers feed the fetch script |

**Deploy** is a GitHub Actions workflow (`.github/workflows/gh-pages.yaml`) using the Pages API — like the sibling repos `analyze-stock-kpi` and `paperverse` (no `gh-pages` branch). On every push to `main`, CI assembles `ui/` (with the committed fonts and vendored vis-network), builds the doc-graph JSON and `build.json`, and deploys. The repo's **Settings → Pages → Source** must be set to "GitHub Actions".

The landing page carries a **System / Light / Dark theme picker** (persisted to `localStorage`, no-flash, OS-following by default).

## Downstream Consumers

Research from this repository feeds directly into implementation repos:

| Downstream Repo | Consumes From | Key Docs |
|---|---|---|
| [cc-recursive-team-mode](https://github.com/qte77/cc-recursive-team-mode) | `docs/cc-native/agents-skills/`, `docs/cc-native/session-analysis/` | `CC-recursive-spawning-patterns.md`, session artifact schema docs |
| [coding-harness-eval](https://github.com/qte77/coding-harness-eval) | `docs/cc-native/comparisons/`, `docs/cc-native/features/`, `docs/non-cc/` | Agent feature matrices, invocation method analyses |
| [multi-tasking-quality-benchmark](https://github.com/qte77/multi-tasking-quality-benchmark) | `docs/cc-native/meta/` | Quality metric methodology docs |
| [ralph-loop-cc-tdd-wt-vibe-kanban-template](https://github.com/qte77/ralph-loop-cc-tdd-wt-vibe-kanban-template) | `docs/learnings/` | Cross-repo compound learning aggregation (CRLA) — Ralph reads this as `COMPOUND_LEARNINGS_PATH` |

## Reference Flow

```text
External sources (CC changelog, status page, community lists, arXiv feed)
        ↓ (automated monitors)
triage/  (raw triage outputs, human-reviewed)
        ↓ (researcher promotes findings)
docs/cc-native/ or docs/non-cc/ or docs/cc-community/  (structured analyses)
        ↓ (downstream repos consume)
cc-recursive-team-mode / coding-harness-eval / multi-tasking-quality-benchmark
```

The lead scans write issues rather than `triage/` files, and their leads take the same path. Human review is required at the triage → docs promotion step. Monitors surface content; researchers make adoption decisions.
