---
title: Owner-gated carry-over from plans 0016 to 0018
status: superseded
issue: "#1071"
created: 2026-11-28
updated: 2026-12-01
---

**Superseded 2026-12-01 by [plan 0020](2026-12-01-0020-gold-set-refresh-and-carryover.md)**, which holds every open row below. This file keeps the history.

Tracking issue: #1071 (kept from plan 0018). Successor to
[plan 0018](2026-11-27-0018-hypergraphs-github-platforms-sources.md): its open rows moved here unchanged
and keep their IDs, so there is one live plan, and `make reconcile`, which reads only the newest plan,
checks all of it.

## Current status

**Read this first: what to do next and how.**

- **Shipped before this plan:** every plan 0018 agent row, N67 to N91 except the owner pick N87
  (#1122 to #1148), release v0.29.0 (#1144), and the plan 0018 status tidy (#1149).
- **Opened 2026-11-28** when the owner asked to close plan 0018 and move its open items on. It adds no
  new work: every row below is owner- or data-gated and came over unchanged.
- **Shipped 2026-11-28 to 11-29 under this plan:** #1150 (M365 drift monitor watches the Copilot Managed Runtime pages), #1151 and #1154 (release steps live only in CONTRIBUTING; the Makefile and CHANGELOG point there), #1153 (preserved-thinking account rules re-read), #1155 and #1157 (reusable-workflow pins and their comments), and release v0.30.0 (#1156).
- **Fold-in batch, owner 2026-11-29 (rows N92 to N101):** #1162 (doc graph: connected hubs, Timeline), #1163
  (AI-assisted SAST/DAST), #1164 (developer surveys), #1165 (code-review incumbents), #1166 (Claude Help
  Center), #1167 (AI100, CompTIA), #1169 (Gartner AST Magic Quadrant, Luxor), #1170 and #1171 (Help
  Center content and admin pages), and the certifications comparison (N98) in the PR carrying this line.
- **Off-plan, 2026-11-30:** #1196 (security-guidance: install the Agent SDK into the hooks' Python so
  the plugin skips its venv) and #1197 (`newsletter-reminder.yaml`, a weekly newsletter-check issue).
- **Owner review, 2026-11-30:** #1199 to #1201 and #1203 to #1207 (N118 to N125; #1207 landed the
  bot outputs of #1186 to #1188 and #1190 in signed commits). N126 and N127 track ajoa's deferred
  cert-demand and career-page work.
- **In flight:** nothing.

**Next:** nothing for an agent until the owner unblocks a row or names new work. Pending owner decisions
and their defaults are in [§ Owner decisions](#owner-decisions-2026-11-28).

**How to resume:** when the owner unblocks a row, take its files and first step from
[§ Source map](#source-map) and run it as a lane per [§ The loop](#the-loop-parallel-lanes-in-worktrees)
(worktree per row, parallel subagents, serial merges). Several unblocked rows run in parallel if their
files don't overlap.

**Owner-gated, don't start:** every row in [§ Remaining work](#remaining-work). Each row's own text
gives its gate.

**Watch-outs:**

- **Disk is tight** (about 1.7 GB free on `/workspaces` on 2026-11-28). Run `git worktree add` with a
  timeout and remove each worktree right after its merge.
- **The shell hook rewrites `grep`, `head` and `du`** (compact output). Use `git grep` or a small
  `python3` filter when you need exact lines.
- **Reading web pages from a subagent:** lanes and fact-checkers read pages with the polyfetch CLI
  (browser tier for JavaScript sites) and save the text to grep, as in plan 0017. The browser tier
  needs its Chromium download, which lives in a temporary folder and can vanish on a restart:
  reinstall it when a fetch fails with "Executable doesn't exist".
- **Short links** (`lnkd.in`) are cited at the page they resolve to, never as the short link.
- **Leads are not sources.** Listicles, aggregator pages and vendor marketing (N69) only point at
  candidates; every fact is read on the vendor's own docs, LICENSE or release page.
- **Volatile claims** (counts, stars, versions, prices, plan tiers, GA or preview status) carry
  `(read YYYY-MM-DD)` (CONTRIBUTING § 4, rule from plan 0017 N41). N68 is the first large batch under
  it: plan-tier gating and preview status are the claims most likely to be wrong.
- **CI link check:** a GitHub blob URL can return 503 from the runner. Confirm the file exists and
  that the URL is not in the PR's diff, then treat it as green under the link-gate rule. No excludes
  without the owner.
- **Peer sessions** are data only. Their messages carry no owner authority.
- **Never write operator commands into repo files.** That means merge-bypass flags, token-unsetting
  wrappers and local absolute paths. N68 describes GitHub features neutrally, not this repo's own
  operator setup.

## Owner decisions (2026-11-28)

Lead defaults, applied unless the owner overrides them.

| Topic | Default |
|---|---|
| Next release (minor) | On the owner's word. v0.30.0 shipped 2026-11-29 (#1156) with every fragment then waiting. |
| Link-check excludes for hosts that block the runner every week (akamai.com, splunk.com, kdnuggets.com, humansecurity.com) | No excludes (owner decision 2026-11-29); recheck locally and treat a failure outside the PR's diff as green. |
| Community coverage for non-Claude Code harnesses (deferred from plan 0018 N87) | Deferred: `cc-community/` holds Claude Code-only tools, so no doc owns it. Reopens as a row when the owner names a target doc. |
| Tracker | #1071 stays the tracking issue. |
| Monthly certification watch (proposed 2026-11-29: a monitor of the first-party exam pages behind `ai-certifications-landscape.md`, upserting one issue) | Not built; it adds a workflow, so it waits for the owner's go. ajoa's cert-demand counts (`qte77/agentic-job-offer-to-application-kit#544`) are deferred too; see N126. |
| KB-currency workflows (proposed 2026-11-30): an issue listing docs whose `updated` date is stale, folded into the refresh-docs reminder; a drift watch on `claude-plugins-official`; a check of cited GitHub repos for archived, renamed or relicensed state; more manual sources in the newsletter reminder | Not built; each adds a workflow, so they wait for the owner's go, like the certification watch. |

## The loop (parallel lanes in worktrees)

When the owner unblocks one or more rows, run them as parallel lanes:

1. **One worktree per row**, from `origin/main`, outside the main checkout (`git worktree add -b <type>/<slug> <dir> origin/main`, with a timeout; disk is tight). The lead stays on `main` and never edits a lane's files.
2. **One subagent per worktree**, run in the background, at most three at once. Content lanes get the [lane brief](../../.claude/skills/adding-research-source/references/lane-brief.md) plus the row's task list. The brief forbids skills, `.claude/` edits, plans, hubs, indexes and the glossary; the lane commits by topic and stops (no push, no PR).
3. **No two lanes touch the same file.** The source map below gives each row its files; a source that fits a file another row owns moves to that row.
4. **Two falsifier passes per content lane** ([falsifier briefs](../../.claude/skills/adding-research-source/references/falsifier-briefs.md)): pass 1 re-checks every claim at source, pass 2 checks the diff (scope, lost facts, duplicate definitions, anchors, abbreviations). The lead verifies each finding and applies it in the worktree.
5. **The lead integrates and ships:** hub, index and glossary rows; a `changelog.d/` fragment; the row struck in the same PR; `make check_docs check_status check_coverage check_frontmatter`, `make test` and `make reconcile` before pushing.
6. **PRs open in parallel, merges stay serial.** Before each merge, diff the PR's link-check failures against `main` (a failure counts only if it is in the PR's diff or fails a local recheck), bring the branch up to date, wait for the required checks (CodeFactor, CodeQL) on that head, merge pinned to it, confirm MERGED, then delete the worktree and both branches.
7. **Report** after each merge: a comment on #1071 and a short progress line (shipped, next, percent, ETA).

Code rows (13-A5, 13-A7, 13-A8, N56) also follow strict TDD (RED first) for any module change; a code PR gets one fresh reviewer (tier 2), or the strongest model for workflow, token or permission changes (tier 3).

## Source map

Files and external references per row, so a new session doesn't have to map the repo again.

| Row | Files and functions | External references | First step once unblocked |
|---|---|---|---|
| N9 | Leads landed in the docs shipped by #1031 to #1041; issue #1009 | Cole Medin's YouTube channel; the ai-that-works repo (no licence: read and cite only) | Owner picks a transcript route (yt-dlp and headless browsers hit YouTube's sign-in check from this Codespace); then one lane triages transcripts like the ai-that-works pass |
| N38 | This repo: `triage/kb-papers/arxiv-kb.jsonl`, `.github/scripts/build-kb-papers-feed.py` | `qte77/paperverse`: `.github/workflows/sync-real-feed.yml` (weekly sync), `validate.yml`, `gh-pages.yaml` | Work in a paperverse session: find out why the weekly sync PR doesn't merge on its own, fix it, add `triage/kb-papers` as a source, run one catch-up sync |
| N56 | `scripts/cc_cache_usage.py`, `tests/test_cc_cache_usage.py`; `docs/cc-native/context-memory/CC-prompt-caching-behavior.md` | Claude Code `/usage` "Prompt cache (main)" (the owner pasted it 2026-11-25); cachemiss (external code: needs owner approval to run) | On approval: run cachemiss on the same session, compare the three sets of numbers, write the result in the caching doc |
| N62 | `docs/non-cc/coding-agents/codebuff-analysis.md`, `docs/non-cc/knowledge-management/opennote-analysis.md`, `docs/non-cc/reference/frognano-analysis.md` (`status:`); `docs/cc-community/CC-community-reimplementations-landscape.md` (clawcodex label); `docs/non-cc/context-memory/redis-iris-analysis.md` and `docs/sdlc-lcm/agent-substrate-rubric.md` (Shared and Distributed cells) | Each project's own README and site | Apply the owner's call per item; one PR |
| 13-A5 | `.github/workflows/issue-triage.yaml` (pins `qte77/gha-issue-triage`, where `decide()` lives) | `qte77/gha-issue-triage` | When about 50 shadowed issues carry the shadow section: sweep `hi` against the existing labels and decide |
| 13-A7 | `.github/workflows/decision-model-eval.yaml`, `.github/scripts/lib/decide_counts.py`, `tests/test_decide_counts.py`, `.github/scripts/data/gold/baseline.json` | `qte77/gha-rxiv-paper-eval` (pinned in `rxiv-paper-eval.yaml`) | Only part (3), the chat-call disagreement sample, and only on an owner go |
| 13-A8 | `.github/scripts/data/gold/` (`papers.*`, `issues.*`, `README.md`) | The weekly paper runs under `triage/rxiv/` | Add a second paper week as a held-out set, real off-topic issues, then the owner's spot-check of about 20 items |
| 13-O5 | None in this repo | The Codespace's devcontainer secrets | Owner rebuilds the Codespace |
| 13-O10 | None in this repo (`qte77/ldnmxx-hack`, `qte77/qte77.github.io` were fixed) | The owner's private checklist | Owner closes the checklist |
| N126 | `docs/sdlc-lcm/ai-certifications-landscape.md` (the exam names) | `qte77/agentic-job-offer-to-application-kit#544` (cert demand from job ads, deferred by ajoa's owner 2026-11-30) | Read the format #544 asks for; ajoa reads the list, it does not copy it |
| N127 | None in this repo yet | `qte77/agentic-job-offer-to-application-kit#544` and `#545` (salary bands per role family with a minimum-n rule, deferred 2026-11-30); `qte77/qte77.github.io` if the owner picks it | Owner names the site; pages use only ajoa's anonymised aggregates |
| ~~N97~~ | ~~Fold in the AI100 2026 report and AI-related certifications (owner 2026-11-29): CompTIA AgentOps+, DataAI, SecurityX, CloudNetX, CompTIA's own roadmap pages, the Paul Jerimy security-cert roadmap~~ | agent | shipped (`ai100-report-analysis.md`, `agentic-engineering-disciplines-landscape.md`; the reseller PDFs were replaced by CompTIA's own pages) |
| ~~N96~~ | ~~Fold in the Claude Help Center (owner 2026-11-29): support.claude.com collections and release notes, plus comparable vendor help centers~~ | agent | shipped (`CC-first-party-docs-index.md`; xAI left out: only API docs found, no help center) |
| ~~N94~~ | ~~Fold in code-review incumbents and ARTEX/Claude-BugHunter (owner 2026-11-29): CodeFactor, Codacy, SonarQube, DeepSource, Qlty, CodeScene; refresh the two offensive-agent rows~~ | agent | shipped (`code-review-products-landscape.md`, `agentic-ai-vulnerability-landscape.md`; Flare, PhishEye and Flair AI alternatives pages out of scope) |
| ~~N93~~ | ~~Fold in developer adoption surveys (owner 2026-11-29): Stack Overflow 2023 to 2025 AI figures with their denominators~~ | agent | shipped (`coding-agents-comparison-landscape.md`; the DigitalOcean and Spacelift listicles were leads only, not cited) |
| ~~N92~~ | ~~Fold in AI-assisted SAST/DAST (owner 2026-11-29): Forrester SAST Wave blog, vendor AI autofix, AI in DAST, the OWASP solution taxonomy, threat categories of AI-generated code~~ | agent | shipped (`agent-code-analysis-landscape.md`; vendor listicles were leads only, not cited) |
| ~~N95~~ | ~~Doc graph site review (owner 2026-11-29): show only the topic hubs the filtered docs connect to; title the date panel "Timeline"~~ | agent | shipped (`ui/doc-graph.html`; checked in a headless browser: the oldest Created bar leaves one hub, clearing restores all 19) |
| ~~N98~~ | ~~AI and agent certifications compared (owner 2026-11-29): what neutral bodies and platform vendors now examine about agents, with dated launches and a trajectory~~ | agent | shipped (`ai-certifications-landscape.md`; ISC2, GIAC GAIPS and six vendors not readable or not read first-party) |
| ~~N100~~ | ~~Fold in Help Center admin and governance content (owner 2026-11-29): managed settings, skills provisioning, Code Review, retention, cost~~ | agent | shipped (`CC-managed-settings-fleet-analysis.md`, `CC-skills-adoption-analysis.md`, `CC-github-actions-analysis.md`, `CC-web-auth-setup-analysis.md`, `CC-agentic-harness-patterns-analysis.md`, `CC-session-cost-analysis.md`) |
| ~~N99~~ | ~~Fold in Help Center content on Cowork, Chrome and computer use (owner 2026-11-29)~~ | agent | shipped (`CC-cowork-plugins-enterprise-analysis.md`, `CC-chrome-extension-analysis.md`, `computer-use-agents-landscape.md`) |
| ~~N101~~ | ~~Fold in the Gartner AST Magic Quadrant and Luxor Code Reviewer (owner 2026-11-29)~~ | agent | shipped (`agent-code-analysis-landscape.md`, `code-review-products-landscape.md`; gartner.com bot-blocked, so the MQ is cited through vendor landing pages) |
| ~~N108~~ | ~~unslop-anything, erkamyaman/unslop-anything (owner 2026-11-29; the owner's note read it as a prose tool, it targets UI); GeoLibre not added (no fitting section)~~ | agent | shipped (`CC-community-skills-landscape.md` watch entry; skills hub row) |
| ~~N107~~ | ~~OpenCLI, jackwener/OpenCLI (owner 2026-11-29)~~ | agent | shipped (`browser-agents-landscape.md`; agentic-web and security hub rows) |
| ~~N106~~ | ~~Covert channels between sandboxed models via inference servers, LessWrong post (owner 2026-11-29, via lnkd.in)~~ | agent | shipped (`kv-cache-serving-landscape.md` § Cache timing, isolation and local reuse; security hub row) |
| ~~N105~~ | ~~Recursive Collective Intelligence, arXiv 2611.32606 (owner 2026-11-29)~~ | agent | shipped (`orchestrators-landscape.md` § Multi-Agent Failure Modes, not the generated rxiv index; harness hub row) |
| ~~N104~~ | ~~Singularity-Bench, arXiv 2611.16591 (owner 2026-11-29)~~ | agent | shipped (`evaluation-data-resources-landscape.md` § 2; evals hub row) |
| ~~N103~~ | ~~Eleven-system harness source-code study, arXiv 2609.00006 (owner 2026-11-29)~~ | agent | shipped (`CC-agentic-harness-patterns-analysis.md` new section; harness hub row) |
| ~~N102~~ | ~~Raw-RAG paper and repo, Memobase (owner 2026-11-29)~~ | agent | shipped (`agent-frameworks-infrastructure-landscape.md` § 4; memory and RAG hub rows) |
| ~~N110~~ | ~~Link Paul Jerimy's IT Career Roadmap from the certifications doc (owner 2026-11-29)~~ | agent | shipped (`ai-certifications-landscape.md`: the October 2019 chart has no AI or agent roles; no licence stated, so linked only; repo name case fixed) |
| ~~N109~~ | ~~Add a layer above loop engineering to the prompt/context/harness/loop picture (owner 2026-11-29)~~ | agent | shipped (`agentic-engineering-disciplines-landscape.md` § Above the loop: named estate engineering as our own extension, with qte77, polyforge and office-forge as the partly dormant reference; the rings diagram stays as drawn) |
| ~~N111~~ | ~~PrismML Ternary Bonsai for agentic coding (owner wrote "2.6"; the vendor's release is 2.5) (owner 2026-11-29)~~ | agent | shipped (`agent-frameworks-infrastructure-landscape.md` §5; vendor-only scores flagged) |
| ~~N112~~ | ~~Draw the estate layer into the rings picture (owner 2026-11-29: "estate engineering is fine for now")~~ | agent | shipped (`docs/sdlc-lcm/images/engineering-rings-estate.svg`, embedded in § Above the loop) |
| ~~N113~~ | ~~Date the estate ring (owner 2026-11-30: "when we started using polyfetch … but at least Nov 2026")~~ | agent | shipped (ring dated "practice from Mar 2026 · named Nov 2026" from the orchestrator repos' creation dates; caption in § Above the loop) |
| ~~N114~~ | ~~Fold in all papers cited in qte77/Agents-eval (owner 2026-11-30)~~ | agent | shipped (`evaluation-data-resources-landscape.md`: AgentNet and MAGEC added, arXiv links for PeerRead and LiveBench; of the 278 arXiv IDs, 109 more were already cited in live docs and 163 only in `docs/archive/further_reading.md` (promoting them is the owner's call); 1105.1072 is a PeerRead sample input, not a citation; UI-TARS (2501.12326) is covered by name in `computer-use-agents-landscape.md`; DOI, OpenReview and ACL links were already cited) |
| ~~N115~~ | ~~Lindenberg newsletter 2026-11-28, "Semantic Layer or Ontology?" (weekly check 2026-11-30)~~ | agent | shipped (`semantic-layers-data-catalog-landscape.md`: Auto Ontology 1.3.0 ReAct rewrite and three buyer questions; Strands Box and Ephyra dropped, under the adoption bar) |
| ~~N116~~ | ~~Falsify the doc-graph `created` dates (owner 2026-11-30, item 3): audit 328 docs against rename-aware git first-add and Agents-eval history; define `created`; correct the three imports that post-date their upstream origin~~ | agent | shipped (schema defines `created`; three Agents-eval imports re-dated to their upstream first commits; graph labels git-filled dates) |
| ~~N117~~ | ~~Doc graph as a versioned, checked contract (owner 2026-11-30, GeoLibre concepts): `schema_version`, `docs/schema/doc-graph.schema.json`, fail-fast validation in the builder~~ | agent | shipped (`lib/doc_graph.py` `validate_site_graph`, exit 1 on an invalid graph; a "regenerate in the same PR" check does not apply because `ui/doc-graph.json` is built at deploy and never committed; an MCP query server stays the owner's call) |
| ~~N118~~ | ~~KB fixes from the owner review (2026-11-30): RCI failure modes and table check, Luxor injection wording and Tenki history, certification duplicated phrase~~ | agent | shipped (orchestrators, code-review products and certifications landscapes) |
| ~~N119~~ | ~~Apple autonomous-agent reports (owner 2026-11-30, four news URLs): fold in and falsify against first-party sources~~ | agent | shipped (computer-use agents landscape, Other vendors row; no claim confirmed first-party) |
| ~~N120~~ | ~~Falsify "estate engineering is new" (owner 2026-11-30): prior art for the term and the concept~~ | agent | shipped (disciplines landscape: "agent estate", control plane and fleet prior art; the multi-estate level above stays an owner decision, see the PR) |
| ~~N121~~ | ~~Harden the newsletter reminder against relabelling (owner 2026-11-30)~~ | agent | shipped (match only bot-authored issues with the reminder title) |
| ~~N122~~ | ~~System of estates and the dated qte77 "estate" use (owner 2026-11-30)~~ | agent | shipped (disciplines landscape: SoS prior art via SEBoK and ISO 21839/21840/21841; "estate" not borrowed) |
| ~~N123~~ | ~~Falsify the Xcode 26.3 and Luxor/Tenki claims (owner 2026-11-30)~~ | agent | shipped (Xcode 26.3 was a release candidate on 2026-02-03; Tenki-to-Luxor rename still unstated, evidence added) |
| ~~N124~~ | ~~Resolve the M365 drift report #1189 (handover 2026-11-30)~~ | agent | shipped (retirement rows re-read; page revised 2026-11-24, retired models still listed) |
| ~~N125~~ | ~~Land the 2026-11-30 bot PRs #1186, #1187, #1188 and #1190 (owner 2026-11-30)~~ | agent | shipped (their unchanged output recreated in signed commits; the bot PRs closed as superseded) |
| ~~N128~~ | ~~Land the 2026-12-01 rxiv triage bot PR #1209 (N125 method)~~ | agent | shipped (its unchanged output recreated in a signed commit; #1209 closed as superseded) |

Shared references:

- **Conventions:** [CONTRIBUTING.md](../../CONTRIBUTING.md) (doc format, `(read YYYY-MM-DD)` rule, release flow in § Release & Changelog), [AGENTS.md](../../AGENTS.md), [AGENT_LEARNINGS.md](../../AGENT_LEARNINGS.md).
- **Placement and hubs:** [adding-research-source skill](../../.claude/skills/adding-research-source/SKILL.md), [topic hubs](../_topics/README.md), [glossary](../glossary.md).
- **Checks:** `make lint` runs every doc check and the link check last; required PR checks are CodeFactor and CodeQL on an up-to-date head.
- **History:** shipped rows and their source tables stay in [plan 0018](2026-11-27-0018-hypergraphs-github-platforms-sources.md) and its predecessors.

## Remaining work

| Row | Item | Gate | Done when |
|---|---|---|---|
| N9 | Assess YouTube videos (ai-that-works playlist, Cole Medin channel) as research leads (owner 2026-11-22; #1009) | owner | **ai-that-works part done 2026-11-22** (owner narrowed it to the companion repo's transcripts): all 86 episode dirs triaged from the repo (github.com/ai-that-works/ai-that-works, no licence, so read and cited only), 47 with transcripts; 3 strong, 18 possible and 38 dropped leads, list and reasons in the session triage notes. Shipped, each re-checked at first-party sources with two fact-check passes: #1031 GEPA, #1032 SlopCodeBench, #1033 HumanLayer status, #1034 lethal trifecta. **Concept pass** (owner 2026-11-22: concepts, how-tos and best practices count, not only tools): about 225 ideas triaged, 24 kept, each cited as a single-source practitioner claim with outside corroboration where it exists: #1039 harness patterns, #1040 eval practices, #1041 memory, skills, observability and event-log projections; five LLM-application patterns held for lack of a fitting doc. **Open, owner-gated:** Cole Medin's channel, once the owner picks a transcript route (from this Codespace, yt-dlp and headless browsers hit YouTube's sign-in bot check) |
| N38 | paperverse: make the weekly real-feed sync mergeable, add `triage/kb-papers` as a source, then one catch-up sync (D2) | agent in a paperverse session; owner if the fix needs a setting or an App | The sync PR gets every required check and merges without help; paperverse `main` holds all weekly files and `arxiv-kb.jsonl`; deployed page shows them |
| N56 | Compare `scripts/cc_cache_usage.py` with Claude Code `/usage` "Prompt cache (main)" and with a cachemiss run on one session (residual of N55) | owner | The owner pasted the `/usage` section on 2026-11-25 (46 main-thread requests, 99% of input from cache, no misses); still waits on approval to run cachemiss (external code); the three sets of numbers agree or the differences are explained in `CC-prompt-caching-behavior.md`; offer the prediction column to cachemiss only if they agree |
| N62 | Owner calls left by the N61 refresh, each with the doc text already hedged: `status:` for `codebuff-analysis.md` and `opennote-analysis.md` (both shutting down) and `frognano-analysis.md` (code and weights now public); the "cleanroom" label for clawcodex in `CC-community-reimplementations-landscape.md` (its README says "ported from the TypeScript reference"); re-scoring the redis-iris Shared and Distributed rubric cells, which were scored on the old Context Retriever wording | owner | Lead default: keep `status: assess` and the hedged text until the owner decides. Done when the owner has decided each one and the decision is applied |
| 13-A5 | Labels from `decide()` in issue triage at a measured threshold (moved from plan 0012's Deferred list) | data | About 50 issues across the shadowed repos carry the shadow section; then sweep `hi` against the labels the existing triage set and decide |
| 13-A7 | Drift checks for the decision models: (1) a monthly scheduled run of `decision-model-eval.yaml` on the gold sets, flagged against the 2026-11-10/11 baseline (AUC drop above about 0.03, Brier rise, recommended `hi` moving by 0.05 or more); (2) store each weekly paper run's decided / fallback / escalated counts (the artifact summary already prints "Decided via decide()") and flag a sustained fall in the decided share or a rise in escalations; (3) on about 10% of papers also run the chat call and track the disagreement rate. Pin model versions (`jev-1.13.0`, `clef`) and re-run the gold sets before any bump; set thresholds on one half of a gold set and report on the other. **Part (1) shipped 2026-11-12** (`#813`: `decision-model-eval.yaml` monthly on the 1st, `data/gold/baseline.json`, `decision-drift` issue; Brier shown, not flagged). A manual run the same day reproduced the Clef and Clef-flash baseline exactly, so run-to-run noise for Clef is nil on this evidence (Jev not re-run). **Part (2) shipped 2026-11-17** (`#875`): the committed triage reports already store each run's "Decided via decide()" line, so `lib/decide_counts.py` reads them and the monthly `decision-model-eval.yaml` run appends a per-run table to its summary and a note to `drift.md` (the `decision-drift` issue) when each of the last 3 runs' decided share is more than 0.10 below the earlier mean; it needs 6 runs before it can flag. First data point: W45, 88 of 100 decided. Escalations are not printed separately in the summary, so they are counted as fallbacks. Left: (3) the chat-call disagreement sample — ask the owner whether it earns its cost; the split-half thresholds belong to A8 | owner (deferred) | Monthly workflow live with a baseline file; counts stored per run; disagreement sample in the summary. **Part (3) deferred by the owner 2026-11-22** (not built now); parts (1) and (2) ship. Resume only on an owner go |
| 13-A8 | Gold-set refresh against the in-sample caveat: add a second paper week as a held-out set, a human spot-check of about 20 items, and real (not planted) off-topic issues | agent + owner spot-check | Second paper set and an issue set with real negatives in `.github/scripts/data/gold/`; H1 numbers re-reported out of sample |
| 13-O5 | Stale token variables. **Done 2026-11-13 as far as the container allows:** `GH_TOKEN` comes from this codespace's devcontainer mapping of an expired PAT secret; the mapping was already dropped upstream on 2026-07-22, but the codespace was never rebuilt. It is now removed from the machine's environment file and unset for new shells. Running processes keep it until a container rebuild, which is the full fix. `GITHUB_TOKEN` is the Codespaces-issued token and the commit signer uses it, so it stays; network calls to other repos keep needing the per-session workaround | owner | **Deferred by the owner 2026-11-22.** When resumed: Codespace rebuilt (owner) |
| 13-O10 | Cloudflare account details in public repos (owner audit 2026-11-13, checked at source). Shipped: `qte77/ldnmxx-hack#373` and `#374` (the account id is no longer pinned in the repo; `.env.example` carries a placeholder), `qte77/qte77.github.io#62` (a draft link removed). The open decisions (git history, the live Worker hostname, CI secrets) and the step-by-step removal guide sit in the owner's private notes, not in this public plan, so it doesn't point at where the old values still are. An account id itself can't be changed; a new one means a new account | owner | **Deferred by the owner 2026-11-22.** When resumed: Owner closes the private checklist |
| N126 | Certification-name list for ajoa's cert-demand counts (owner 2026-11-30; cross-links `qte77/agentic-job-offer-to-application-kit#544`) | data | ajoa's owner reopens #544 and names the format; the list ships here and #544 links to it |
| N127 | Career pages on ajoa's anonymised trend data (owner 2026-11-30; cross-links `qte77/agentic-job-offer-to-application-kit#544` and `#545`) | owner | The owner names the site and ajoa has shipped the aggregates with its minimum-n rule |
