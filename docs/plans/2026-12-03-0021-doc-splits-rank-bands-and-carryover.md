---
title: Doc splits, rank-band age colours and owner-gated carry-over
status: superseded
issue: "#1071"
created: 2026-12-03
updated: 2026-12-05
---

Tracking issue: #1071 (kept from plan 0020). Successor to
[plan 0020](2026-12-01-0020-gold-set-refresh-and-carryover.md): its six open rows moved here with their IDs,
so there is one live plan, and `make reconcile`, which reads only the newest plan, checks all of it.
Shipped rows and their history stay in plan 0020 and its predecessors.

## Handoff (read first)

**State on 2026-12-03:** plan 0020 closed with every agent row shipped (batch 8: `#1247` and `#1250` to `#1253`).
The owner then approved all of the closing suggestions ("enh and del"): this plan, the three agent rows
below, a release once they merge, and two deletions done outside the repo (a superseded local stash, and the
unshipped N154 lineage prototype). The suggestion to shrink the Microsoft 365 Copilot doc by moving its
Results table out was not done: Results is 26 lines of a 1,078-line doc, so the premise was wrong.
Next free row ID: N163.

**Update 2026-12-03 (later):** N159 to N162 shipped: rank bands `#1255`, system-1 split `#1256`, monthly
paper index `#1257`, release v0.33.0 `#1258`. The agent rows are done; the carried rows below wait on the
owner or on data.

**Update 2026-12-04:** the owner asked to fold in Wiz and Wiz Code and the owner's latest screenshot inbox
(157 screenshots). Leads that don't fit this repo go to the owner as suggestions for sibling repos, with no
action taken there. Rows N163 to N167 cover the leads this repo has no coverage for; each lead's outcome
(shipped, already covered, dropped with a reason, or routed) is in a local triage note. One worktree per row,
lanes write only their own files, and the lead adds hub, index and plan edits. Next free row ID: N168.

**Update 2026-12-04 (later):** N163 shipped (`#1261`). The owner added two Anthropic pages (Working with AI,
the customer-stories index) and the inbox grew to 298 screenshots; intake is frozen at that count. Rows N168
to N171 cover the new leads, worked in parallel lanes and merged after N164 to N167; N172 covers a Notion page the
owner added after that. Next free row ID: N173.

**Update 2026-12-04 (inbox re-check):** N164 shipped (`#1262`). Every one of the 298 screenshots now has an
outcome in the triage note. Eight leads had no first-party source in this pass and move to N173. The inbox then grew
by 88 screenshots (2026-11-26 to 12-02); N174 covers their leads, worked after N168 to N171 merge. Next free row
ID: N175.

**Update 2026-12-04 (arc done):** every agent row is shipped or dropped. N165 to N171 shipped in `#1263` to
`#1269` (N172 inside `#1266`); N174 shipped in three PRs, `#1270`, `#1271` and the one that struck it; N173 was
dropped there, with reasons in that PR's description. Intake stopped at 407 screenshots, and each one has an
outcome in the local triage note. Leads that fit a sibling repo better went to the owner as suggestions only.
The "Next, in order" list below is historical (N159 to N162, all shipped). Three rows were added: N175, the
everystate re-check its Not-included entry promises; N176, the next release, which waits on the owner; and N177,
a `make kb-papers` catch-up, since the arXiv API returned HTTP 429 on three tries on 2026-12-04.
The carried rows still wait on the owner or on data. The next batch of agent work opens plan 0022.
**Update 2026-12-05:** N179 shipped in `#1274`; N178 shipped in the PR that struck it.
Next free row ID: N180.
**Update 2026-12-05 (later):** superseded by [plan 0022](2026-12-05-0022-otel-falsify-enrich-and-carryover.md), which carries the nine open rows with their IDs.

**Next, in order:**

1. **N159, rank-band age colours** in the doc graph (`ui/doc-graph.html`).
2. **N160, split `system-1-decision-models-landscape.md`**, a pure move like N158. The eval results in
   the Cloudflare Clef section stay in the same-named file, since the gold README, `baseline.json` and
   plan 0020 point there.
3. **N161, monthly files for the paper index.** The split lives in the generator
   (`.github/scripts/build-rxiv-index.py`), since the weekly run regenerates the index; strict TDD.
4. **N162, release v0.33.0** after N159 to N161 merge. If N161 is not green, release without it.

**How to run:** one worktree and branch per row from `origin/main`; strike the row in the PR that ships
it; PRs open in parallel, merges one at a time (bring the branch up to date, diff link-check failures
against `main`, merge pinned to the head commit, confirm MERGED, delete the worktree and both branches).

**Stop when:** N159 to N162 are done, or the owner pauses the arc. The carried rows wait on the owner
or on data; their defaults are in [plan 0020 § Owner decisions](2026-12-01-0020-gold-set-refresh-and-carryover.md#owner-decisions).

**Watch-outs:**

- **Generated files:** `docs/research/rxiv-agentic-papers.md` is rebuilt by `rxiv-paper-eval.yaml`
  each week; a hand edit is overwritten. `lib/kb_papers.py` excludes it from the KB scan, so any new
  index file needs the same exclusion, or every indexed paper would count as already in the KB.
- **CI link check:** a failure counts only if it is in the PR's diff or still fails a local recheck.
  No excludes without the owner.
- **Never write operator commands into repo files:** merge-bypass flags, token-unsetting wrappers and
  local absolute paths.

## Source map

| Row | Files and functions | External references | First step once unblocked |
|---|---|---|---|
| N159 | `ui/doc-graph.html`: `docColour()` (age mode is linear in time), `buildLegend()`, the `.grad` style, the timeline date select `#tl-date` | None | Cut five bands at distinct dates over all dated docs; label each legend entry with its date range |
| N160 | `docs/non-cc/reference/system-1-decision-models-landscape.md` (1,945 lines); inbound links in 22 docs and `.github/scripts/data/gold/README.md` | None | Move the open and community models, training, serving, tools and the paper (from § Laya to § JevSpawn) to a new doc; rebuild Sources per doc |
| N161 | `.github/scripts/build-rxiv-index.py`, `tests/test_build_rxiv_index.py`, `.github/scripts/lib/kb_papers.py` (`EXCLUDED`), `tests/test_kb_papers.py`, `.github/workflows/rxiv-paper-eval.yaml`:287-302, `lychee.toml` `exclude_path`, `tests/test_doc_frontmatter.py`, `docs/research/README.md` | None | RED: a test that months land in their own files and that the KB scan skips them |
| N162 | `CHANGELOG.md`, `changelog.d/` | None | Collect the fragments into v0.33.0 |
| N163 | `docs/sdlc-lcm/agent-code-analysis-landscape.md` § AI-assisted commercial SAST/DAST | wiz.io product pages and blog; Google Cloud blog 2026-03-11 | Write the Wiz paragraph from first-party pages |
| N164 | `docs/cc-community/CC-community-skills-landscape.md` | Repo READMEs and LICENSE files of the design and engineering-discipline skills | Re-read star counts and licences with `gh api` |
| N165 | `docs/non-cc/orchestrators/orchestrators-landscape.md`, `docs/sdlc-lcm/software-factory-landscape.md`, `docs/sdlc-lcm/test-eval-driven-development-landscape.md`, `docs/non-cc/frameworks/agent-frameworks-infrastructure-landscape.md` | Repos and vendor posts: stablyai/orca, rivet-dev/rivet, Entire, awslabs/aidlc-workflows, CrewAI evals, langroid/langroid | Check each against the pruning rule |
| N166 | `docs/non-cc/knowledge-management/research-agents-landscape.md`, `docs/sdlc-lcm/agent-silent-failure-taxonomy-analysis.md`, `docs/non-cc/reference/weco-aide-recursive-self-improvement-analysis.md`, `docs/non-cc/frameworks/agent-skill-evolution-research-landscape.md`, `docs/sdlc-lcm/evaluation-data-resources-landscape.md` | Leads 2610.28763, 2610.34748, 2611.00463, 2611.09218, 2610.42141, 2610.31483; a harness leaderboard Space | Re-read each arXiv abstract page |
| N167 | Destinations follow the research note | Leads: a sandbox-blocked model incident report, a RAG UI, inference engines, ontology and graph-diff tools | Keep or drop each lead under the pruning rule |
| N168 | `docs/sdlc-lcm/agentic-engineering-disciplines-landscape.md`, after § Rollout and governance (vendor guidance) | anthropic.com/research/working-with-ai and its PDF; claude.com/customers | Read the page and the PDF verbatim before writing |
| N169 | `docs/sdlc-lcm/agent-evaluation-metrics-landscape.md`, `docs/non-cc/frameworks/agent-skill-evolution-research-landscape.md`, `docs/non-cc/knowledge-management/research-agents-landscape.md`, `docs/non-cc/infrastructure/llm-routers-gateways-landscape.md`, `docs/sdlc-lcm/mas-benchmarking-best-practices.md` | arXiv abstract pages of the paper leads; vendor benchmark post | Re-read each abstract page, then `make kb-papers` |
| N170 | `docs/non-cc/protocols/ag-ui-protocol-landscape.md`, graph-database, sandbox-platform, search-API, framework and observability landscapes | Repos and first-party pages of the tool leads | Re-read licences and versions with `gh api` |
| N171 | Plugins, skills, Copilot, GitHub Actions, research-agents and community-tooling docs | Vendor plugin README, release notes, vendor incident post, repo READMEs | Mark vendor-reported figures as such |
| N172 | Destination follows the research note | notion.com/a-new-shape-for-work and linked Notion release notes | Read the page first-party; extend an existing doc or drop with a reason |
| N173 | Destinations follow the research note | First-party pages for eight deferred leads: a vendor merged-changes figure, a skill-taxonomy dataset, a creative harness, a Claude Code issue post, a personal knowledge graph, a benchmark-run post, a coding-agent incident, a time-series model | Find each lead's first-party source; cite or drop |
| N174 | Destinations follow the research note | Repos, papers and vendor posts from the 88-screenshot inbox batch (2026-11-26 to 12-02) | Coverage-check each lead with `git grep`, then research the new ones first-party |
| N38 | This repo: `triage/kb-papers/arxiv-kb.jsonl`, `.github/scripts/build-kb-papers-feed.py` | `qte77/paperverse` plan 0001 lanes D and S1 to S3, and paperverse#187. Observed 2026-12-01: the four weekly `sync-real-feed.yml` runs from 11-04 to 11-25 succeeded; paperverse's `main` rules require signatures and the CodeFactor and CodeQL checks | Run it in a paperverse session from that plan's handoff |
| 13-A5 | `.github/workflows/issue-triage.yaml` | `qte77/gha-issue-triage` | Once about 50 shadowed issues carry the shadow section, sweep `hi` against the labels |
| 13-O5 | None | The Codespace's devcontainer secrets | Owner rebuilds the Codespace |
| 13-O10 | None (fixes shipped in `qte77/ldnmxx-hack` and `qte77/qte77.github.io`) | The owner's private checklist | Owner closes the checklist |
| N126 | `docs/sdlc-lcm/ai-certifications-landscape.md` | `qte77/agentic-job-offer-to-application-kit#544` (open, deferred) | Read the format #544 asks for |
| N127 | None yet | `qte77/agentic-job-offer-to-application-kit#544`, `#545` (open, deferred) | Owner names the site |
| N175 | `docs/sdlc-lcm/agent-code-analysis-landscape.md` § Not included (everystate row) | The everystate repo (`gh api`: stars, push date, releases) and any named users | Re-check pruning criterion 3; add an entry or keep it under Not included with the new date |
| N176 | `CHANGELOG.md`, `changelog.d/` | None | Collect the fragments into v0.34.0 once the owner says go |
| N177 | `triage/kb-papers/arxiv-kb.jsonl` (built by `.github/scripts/build-kb-papers-feed.py`) | arXiv API | Run `make kb-papers`; six cited papers were still to fetch on 2026-12-04 |
| N178 | `docs/` lines matching "no code link", "paper only" or "no affiliations" without HTML or PDF named; rule in `CONTRIBUTING.md` § Source Citation Rules | arXiv HTML/PDF, Hugging Face papers, project pages, GitHub search | Correct or qualify each claim |

## Remaining work

| Row | Item | Gate | Done when |
|---|---|---|---|
| ~~N159~~ | ~~Doc graph age colours by rank: five bands cut at distinct dates, legend entries show each band's date range (owner 2026-12-03)~~ | agent | Shipped: five rank bands cut at distinct dates; legend shows each band's dates and doc count; both themes checked |
| ~~N160~~ | ~~Split the System 1 decision-models landscape into standalone docs, a pure move (owner 2026-12-03)~~ | agent | Shipped: open models, training, serving, tools and the paper moved to open-decision-models-landscape.md; eval results stay in the same-named file |
| ~~N161~~ | ~~Paper index in monthly files, built by the generator (owner 2026-12-03)~~ | agent | shipped in this PR: index plus nine month files, same 2026 entries |
| ~~N162~~ | ~~Release v0.33.0 (owner 2026-12-03)~~ | agent | Shipped: v0.33.0 released (#1258) with N159 to N161 (#1255, #1256, #1257) |
| ~~N163~~ | ~~Fold in Wiz and Wiz Code (owner 2026-12-04)~~ | agent | Shipped in this PR: Wiz paragraph in the code-analysis landscape from first-party pages; hub and index rows updated |
| ~~N164~~ | ~~UI-design and engineering-discipline skills from the screenshot inbox (owner 2026-12-04)~~ | agent | Shipped in this PR: UI/design skills table and engineering-discipline skills in the skills landscape |
| ~~N165~~ | ~~Agent fleets, agent forge, SDLC workflows and eval CLI leads (owner 2026-12-04)~~ | agent | Shipped in this PR: Orca, Rivet, Langroid, AWS AI-DLC, Entire and CrewAI evals cited in their landscapes; hub rows added |
| ~~N166~~ | ~~Paper leads from the screenshot inbox (owner 2026-12-04)~~ | agent | Shipped in this PR: Agent4Sci, MANDATE, Exo, BoxBox, RoboArchitect and the tool-selection paper cited from their arXiv pages, plus the Harness Leaderboard; `make kb-papers` re-run |
| ~~N167~~ | ~~Remaining tool and incident leads from the screenshot inbox (owner 2026-12-04)~~ | agent | Shipped in this PR: Cohere's open-weight upload report, Open Ontologies, FreeToken and Flide cited; the rest dropped with a reason in the triage note |
| ~~N168~~ | ~~Anthropic's Working with AI study and the customer-stories index (owner 2026-12-04)~~ | agent | Shipped in this PR: a vendor interview-study subsection in the agentic-engineering disciplines landscape; the customer-stories index cited as a dated pointer; hub row added |
| ~~N169~~ | ~~Paper and benchmark leads from inbox batches 3 and 4 (owner 2026-12-04)~~ | agent | Shipped in this PR: ACES and NVIDIA SkillEvaluator, EfficientSkill, Delegent, Pro² Agent, PaperOrchestra, OpenScientist, 801-30B, MetaPI, TRUST and BioBasicsBench cited; alphaXiv's agent track added; hub rows added; `make kb-papers` re-run |
| ~~N170~~ | ~~Tool and infrastructure leads from inbox batch 3 (owner 2026-12-04)~~ | agent | Shipped in this PR: Agent Substrate, AWS Emulator, kagent, A2UI v1.0 and the Logfire remote MCP server cited with licence and version; Keenable listed under Not included; hub rows added |
| ~~N171~~ | ~~Product and incident leads from inbox batches 3 and 4 (owner 2026-12-04)~~ | agent | Shipped in this PR: claude-for-manufacturing, Modern Web Guidance, safe-anything, Copilot CLI and SDK 2.0 and the Aikido-reported CI secret-stealer campaign cited, vendor figures marked; hub rows added |
| ~~N172~~ | ~~Notion's "A new shape for work" page (owner 2026-12-04)~~ | agent | Shipped in this PR: cited as a vendor framing in the enterprise-OS landscape's company-brain section, its numbers marked as not evidenced |
| ~~N173~~ | ~~Eight inbox leads deferred for lack of a first-party source (owner 2026-12-04)~~ | agent | Dropped in this PR: two were already covered and six failed the fit or evidence bar; reasons in the PR description |
| ~~N174~~ | ~~Leads from the 88 screenshots added to the inbox after the 298-file freeze (owner 2026-12-04)~~ | agent | Shipped in three PRs, this one last: RAG-Anything, HF speech-to-speech, arXiv 2611.39847, Pydantic AI TemporalDurability and the agentgateway write-up; Monty, LikeC4 MCP and Uber skill figures (everystate under Not included); Freehand, HyperHarness and artifacts as desktop apps; the 21 screenshots added later were triaged here too |
| N38 | paperverse: make the weekly real-feed sync mergeable, add `triage/kb-papers` as a source, one catch-up sync | agent in a paperverse session; owner for the `SYNC_PAT` secret (deferred 2026-12-02) | The sync PR merges unaided; paperverse `main` holds every weekly file and `arxiv-kb.jsonl`; the deployed page shows them |
| 13-A5 | Labels from `decide()` in issue triage at a measured threshold | data | About 50 shadowed issues carry the shadow section; `hi` swept against the labels the existing triage set, and decided |
| 13-O5 | Stale `GH_TOKEN` from an expired secret mapping in the Codespace environment; the full fix is a container rebuild. `GITHUB_TOKEN` stays: the commit signer uses it | owner (deferred 2026-11-22, again 2026-12-02) | Owner has rebuilt the Codespace |
| 13-O10 | Cloudflare account details in public repos; the open decisions are in the owner's private notes | owner (deferred 2026-11-22, again 2026-12-02) | Owner has closed the private checklist |
| N126 | Certification-name list for ajoa's cert-demand counts (`qte77/agentic-job-offer-to-application-kit#544`) | data | ajoa's owner reopens `#544` and names the format; the list ships here |
| N127 | Career pages built on ajoa's anonymised trend data (`#544`, `#545`) | data | Site named: `qte77.github.io` (owner 2026-12-02). Built once ajoa ships the aggregates with its minimum-n rule |
| N175 | Re-check everystate under the pruning rule, as its Not-included entry promises | data (from 2026-12-12) | Re-checked on or after 2026-12-12: added as an entry, or kept under Not included with the new date and reason |
| N176 | Release v0.34.0 with N163 to N174 | owner | Owner says go; release published with the collected fragments |
| N177 | `make kb-papers` catch-up for papers cited in N174 | agent | The feed lists every arXiv paper cited in docs/; run before N176 so the release includes it |
| ~~N178~~ | ~~Re-check paper absence claims made against the abstract page only (about 35 candidate lines in 16 docs, `git grep` 2026-12-04) under the new CONTRIBUTING rule (owner 2026-12-04)~~ | agent | Shipped in this PR: 32 papers checked once each on the HTML version, Hugging Face papers and a GitHub search; code or affiliations added for four (RSI-Dojo, RoboArchitect, Doc2Harness, the meta-reasoning paper), licence and hub rows fixed for two (MemoProAgent, Épi), sources named for the rest; SEB's promised release noted as not found |
| ~~N179~~ | ~~Reassess iKnow (owner 2026-12-04: N173 dropped it; don't drop, salvage the concepts)~~ | agent | Shipped in this PR: worked example in `privacy-law-touchpoints-landscape.md` plus memory and knowledge-graphs hub rows |
