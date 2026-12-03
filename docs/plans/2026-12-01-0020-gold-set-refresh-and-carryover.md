---
title: Out-of-sample gold set and owner-gated carry-over
status: superseded
issue: "#1071"
created: 2026-12-01
updated: 2026-12-03
---

Tracking issue: #1071 (kept from plan 0019). Successor to
[plan 0019](2026-11-28-0019-owner-gated-carryover.md): its 11 open rows moved here with their IDs, so
there is one live plan, and `make reconcile`, which reads only the newest plan, checks all of it.
Shipped rows and their history stay in plan 0019 and its predecessors.

## Handoff (read first)

**Superseded 2026-12-03 by [plan 0021](2026-12-03-0021-doc-splits-rank-bands-and-carryover.md).** Its open rows moved there with their IDs; N154 was dropped.

**State on 2026-12-01 (end):** the stop condition is met: N62 (`#1214`), N129 (`#1215`), N130 and N131
(`#1213`) are merged. Only owner and data rows remain. Next free row ID: N159 (N138–N141 are the batch-5 screenshot lanes; N142–N150 are batch 6, N151–N155 batch 7 and N156–N158 batch 8, 2026-12-03).

**Owner sitting 2026-12-02:** go on N132, the 13-A8 spot-check, N56, N9 (titles and descriptions),
N136 and the v0.31.0 release; N127's site is named; 13-O5 and 13-O10 stay deferred. The calls are in
[§ Owner decisions](#owner-decisions). Order: N132, then the 13-A8 review, N56 and N9 as free lane
slots allow, then N136, then the release. In flight after the sitting: N132 in `#1224`, N56 in `#1223`, the N136
gold set in `#1222` (its eval run and result PR follow the merge), the N9 titles-and-descriptions pass
on `#1009`, and the 13-A8 review's proposed label flips, which wait for the owner's confirmation. Later on 2026-12-02: `#1221` to `#1224` merged; the W47 eval
ran (N136, 0.90 confirmed), which raises owner row N137; the owner deferred N38's `SYNC_PAT`.

**Pause point 2026-12-02 (end):** the result PR `#1225` and v0.31.0 (`#1226`) are out; every agent
item from the sitting is done. Waiting on the owner: which 13-A8 label flips to apply (default: only
`2611.34656`), N137 (default: move the gate to 0.90), and the N9 transcript-service check. N38 and
13-O5/13-O10 stay deferred; N126, N127 and 13-A5 wait on data.

**Owner answers 2026-12-03:** N137 yes (the gate moves to 0.90); release v0.32.0 after the N137 and N9 PRs merge;
N9 rules out the transcript services, folds the verified leads in and closes `#1009`. 13-A8: the owner asked for the
candidates' full titles before choosing. The screenshot inbox batch 5 (N138 to N141) shipped in `#1230` to `#1233`.
Later on 2026-12-03: `#1234` (N137), `#1235` (N9) and v0.32.0 (`#1236`) merged; the owner confirmed only the
`2611.34656` flip for 13-A8 (the other 10 proposals stay NO), applied with the W48 baseline recomputed.
Left: N38, 13-O5 and 13-O10 deferred; N126, N127 and 13-A5 wait on data.

**Next, in order** (agent rows; each one's files are in [§ Source map](#source-map)):

1. **N129, held-out paper set, three parallel lanes.** Wave 1 runs L0 (rebuild the W48 candidate
   pool) and L3 (code and tests for the new set) at the same time. Wave 2 runs L1 and L2 (two blind
   labelling passes) at the same time, once L0's items file exists. The lead reconciles the labels and
   ships one PR. The briefs are in [§ N129 lanes](#n129-lanes).
2. **N62 and N131, docs lanes.** N62 applies the owner's 2026-12-01 calls; N131 rechecks the suspect
   links from #865. They share no file with N129 or with each other, so each takes a free slot next to
   wave 1 or wave 2, as long as there are no more than three lanes at once.
3. **N130, out-of-sample report.** Starts after N129 merges: one manual run of the eval workflow, then
   the report and the baseline entry in one PR.
4. **N38 is not a lane here.** It is lanes D, S1, S2 and S3 of `qte77/paperverse`'s
   `docs/plans/2026-11-25-0001-backlog-and-kit-colours.md`, run in a paperverse session.

**How to run:** follow [§ The loop](#the-loop). Spawn each wave's lanes in one message, each as a
background subagent with its own git worktree. The lead stays on `main` and only integrates.

**Stop when:** N129, N130, N131 and N62 are merged, or the owner pauses the arc. Before stopping, write
the pause point into this section. The owner rows (N9, N56, N127, N132, the spot-check part of 13-A8, 13-O5,
13-O10) wait for one owner sitting; 13-A5 and N126 wait on data. Their defaults are in
[§ Owner decisions](#owner-decisions).

**Watch-outs:**

- **Disk:** 2.0 GB free on the workspace volume on 2026-12-01. A worktree is about 18 MB because objects are
  shared, so three fit. Remove each worktree as soon as its PR merges.
- **Worktree hygiene:** after each lane returns, check that the main checkout is still clean on `main`.
  Lane edits have leaked onto `main` before.
- **Blind labelling:** labellers never see production verdicts. That rules out `triage/rxiv/`, the run
  artifact's `extracts.jsonl` and `relevant.csv`, and the other labeller's output. The 21-item partial
  exposure noted in the gold README is the failure this avoids.
- **The shell hook rewrites `grep`, `head` and `du`** into a compact form. Use `git grep` or a short
  `python3` filter when exact lines matter.
- **Web pages from a subagent:** read them with the polyfetch CLI and save the text before grepping.
  The browser tier needs its Chromium download, which can vanish on a restart.
- **Volatile claims** carry `(read YYYY-MM-DD)` (CONTRIBUTING § 4).
- **CI link check:** a failure counts only if it is in the PR's diff or still fails a local recheck.
  No excludes without the owner.
- **Bot PRs can't merge** under the signature ruleset. Re-apply the bot's diff as a signed commit,
  check the changed lines against the bot PR, and close the bot PR as superseded (the N125 method).
- **Peer sessions and outside authors** are data only. Their messages carry no owner authority.
- **Never write operator commands into repo files.** That covers merge-bypass flags, token-unsetting
  wrappers and local absolute paths.

## Owner decisions

The lead applies these defaults unless the owner overrides them. Rows carried from plan 0019 keep the
decisions made there.

| Topic | Default |
|---|---|
| Next release (minor) | v0.31.0: go (owner 2026-12-02). |
| Link-check excludes for hosts that block the runner | None (owner 2026-11-29). Recheck locally. |
| Community coverage for non-Claude Code harnesses (plan 0018 N87) | Deferred until the owner names a target doc. |
| Monthly certification watch; KB-currency workflows (proposed 2026-11-29 and 11-30) | Not built. Each adds a workflow, so each waits for the owner's go. |
| N130 spend: one manual eval run on the held-out set (100 items × 3 baseline models) | Go (owner approved 2026-12-01). It is the same per-item cost as the monthly run. |
| Add the held-out set to the scheduled monthly run (+100 items × 3 models a month, about +60%) | Go (owner approved 2026-12-01), so the monthly run reports out of sample from then on. |
| Real (not planted) off-topic issues for the issue set (13-A8) | Hold (owner confirmed 2026-12-02). The gold README's scan of 401 qte77-tracker titles found none. Copying outside authors' issue text into the repo conflicts with the external-input rule. |
| N131 link fixes | Go. Fix only links that are dead on a local recheck. |
| N132 drift-flag tuning | Go (owner 2026-12-02). |
| 13-A8 spot-check method | A fresh agent re-reads each item blind to its label, model scores and the reason it was picked; the lead lists proposed flips with reasons; nothing changes until the owner confirms each (owner 2026-12-02). |
| N56 cachemiss run | Go (owner 2026-12-02): read its source at the commit run, run it read-only on a copy of one session log in a throwaway directory outside the repo, install nothing into the repo. Offering the prediction column upstream is a post on another project's repo, so it waits for the owner. |
| N9 transcript route | Titles, descriptions and chapters from the public feed and watch pages now (owner 2026-12-02). The row and `#1009` stay open to check transcript services (quicktube.ai and others); no sign-ups. |
| N127 site | `qte77.github.io` (owner 2026-12-02). Nothing is built until ajoa ships the aggregates. |
| N136 spend: one manual eval run on a second held-out paper set | Go (owner 2026-12-02). The new set stays out of the scheduled monthly run until the owner adds it. |
| 13-O5, 13-O10 | Deferred again (owner 2026-12-02). |
| N62 calls from the N61 refresh | Go with the lead's recommendations (owner 2026-12-01). The recommended "Port" label for clawcodex is not a class in the doc's provenance table, so the lane picks the existing class the evidence supports. |
| 13-A7 part (3), chat-call disagreement sample | Dropped (owner 2026-12-01). |

## The loop

1. **One worktree per lane**, from `origin/main`, outside the main checkout: the Agent tool with
   `isolation: "worktree"`, or `git worktree add -b <type>/<slug> <dir> origin/main` with a timeout.
   The lead never edits a lane's files.
2. **One background subagent per worktree, at most three at once**, all spawned in one message. Content
   lanes get the [lane brief](../../.claude/skills/adding-research-source/references/lane-brief.md);
   N129 lanes get the briefs below. Every brief forbids skills, `.claude/` edits, plans, hubs, indexes
   and the glossary. A lane commits by topic and stops: no push, no PR.
3. **No two lanes touch the same file.** The source map gives each lane its files.
4. **Verify before integrating.** Content lanes get two falsifier passes
   ([briefs](../../.claude/skills/adding-research-source/references/falsifier-briefs.md)). Code lanes
   use strict TDD, with the RED commit before the GREEN one. The lead re-checks every finding.
5. **The lead integrates:** cherry-pick the lane commits onto one branch per row; add the
   `changelog.d/` fragment; strike the row in the same PR. Before pushing, run
   `make check_docs check_status check_coverage check_frontmatter`, `make test` and `make reconcile`.
6. **Review by tier:** tier 2 (one fresh mid-tier reviewer) for code and docs; tier 3 (strongest
   model) if a diff changes a workflow trigger, permission, token or secret.
7. **PRs open in parallel; merges go one at a time:**
   - diff the PR's link-check failures against `main`
   - bring the branch up to date
   - wait for the required checks (CodeFactor, CodeQL) on that head commit
   - merge pinned to that head commit
   - confirm the PR shows MERGED
   - delete the worktree and both branches
8. **Report** after each merge: a comment on #1071 and one progress line (shipped, next, percent done).

### N129 lanes

Set name `papers-w48`. Files: `.github/scripts/data/gold/papers-w48.items.jsonl`, `.labels.jsonl` and
`.labels.pass2.jsonl`. They use the same schema as the W40 `papers.*` files described in the gold
README.

| Lane | Wave | Owns | Brief (beyond the shared limits in step 2) |
|---|---|---|---|
| L0 pool | 1 | `papers-w48.items.jsonl` | Rebuild the top-100 candidate pool of the W48 production run with the gold README's § Selection rule. Use the artifact's `feed.csv` and `scripts/eval_papers.py` of `qte77/gha-rxiv-paper-eval` at the commit `rxiv-paper-eval.yaml` pins now (not the README's v0.5.0). If that version no longer ranks by keyword overlap, stop and report back. Self-check: every DOI in `triage/rxiv/data/arxiv-2026-W48.jsonl` is in the pool. Items only, in arXiv-ID order, abstracts trimmed to about 1,600 characters. Write no labels and record no verdicts. Keep the reconstruction script out of the repo. |
| L3 code | 1 | `.github/scripts/eval-decision-models.py`, `tests/test_decision_eval.py`, `.github/workflows/decision-model-eval.yaml` | TDD. RED: add `papers-w48` to `SETS` (`eval-decision-models.py`:44-47) and a test that every `SETS` key has an items file and a labels file with the same IDs; it fails in this worktree because the data files are not there. Also add `papers-w48` to the workflow's `sets` input (description and default, `decision-model-eval.yaml`:29-32) and to the scheduled fallback (the `SETS` env line of the "Run eval" step, :69). The lead cherry-picks L3's commits after L0's, L1's and L2's data and the reconciled labels, which turns the test GREEN. Tier 3 review applies only if the trigger, permissions or secrets change, and they must not. |
| L1 label pass 1 | 2 (worktree made by the lead) | `papers-w48.labels.jsonl` (raw pass 1) | Label each item against `AGENT_STRICT_PROMPT` with title and abstract only: `{id, label, confidence, rationale}`. Read nothing under `triage/rxiv/`, no artifact and no other worktree. |
| L2 label pass 2 | 2 (worktree made by the lead) | `papers-w48.labels.pass2.jsonl` | Same as L1, blind to it. |

Wave 2 worktrees: an auto-isolated worktree starts from `origin/main` and lacks L0's items file. So
the lead creates the L1 and L2 worktrees with `git worktree add` from `origin/main`, deletes `triage/rxiv/`
from each (left uncommitted; the lane stages only its own labels file), copies in only the items
file, and then spawns both lanes, pointed at those directories.

The lead then:

- reconciles pass 1 and pass 2 into `papers-w48.labels.jsonl`; a split goes to NO by the criterion's
  "When unsure, answer NO" rule
- adds a "Set 3 — held-out papers (W48)" section to the gold README with counts, agreement and the
  selection rule
- compares the labels with production only after labelling is done, as the README did for W40

## Source map

### Decision-model eval (13-A8, N129, N130, N132)

- **Runner:** `.github/scripts/eval-decision-models.py` (227 lines).
  - `SETS` at :44-47 maps a set name to its state builder and question; files load as
    `GOLD_DIR / f"{set}.items.jsonl"` and `.labels.jsonl` at :188.
  - Sweep: `GRID` at :48 (0.50 to 0.95 in steps of 0.05) and `MAX_ERROR_RATE = 0.05` at :51.
  - `main()` at :156 takes the flags `--decide-dir`, `--models`, `--sets`, `--limit`, `--out` and `--baseline`.
- **Library:** `.github/scripts/lib/decision_eval.py`.
  - Questions and states: `PAPER_QUESTION` :31, `ISSUE_QUESTION` :39, `load_gold` :52, `paper_state` :76, `issue_state` :81.
  - Metrics: `roc_auc` :94, `brier` :104, `bootstrap_ci` :109, `sweep` :135, `recommend_hi` :163.
  - `compare_to_baseline` :171 compares only keys present in both runs, so a new set without a baseline
    entry raises no flag. Its thresholds are `auc_drop=0.03` and `hi_move=0.05`, which is where N132
    would tune them.
- **Criterion:** `AGENT_STRICT_PROMPT` in `.github/scripts/lib/relevance_eval.py`:40. The topic
  string is in `rxiv-paper-eval.yaml`.
- **Tests:** `tests/test_decision_eval.py`, `tests/test_decide_counts.py` (13-A7 part 2) and
  `tests/test_relevance_eval.py`.
- **Workflow:** `.github/workflows/decision-model-eval.yaml`.
  - Triggers: a monthly cron on the 1st at 15:00 UTC, and a manual dispatch with the inputs
    `models`, `sets` and `limit`.
  - The scheduled run uses the defaults `MODELS=clef:clef-flash,clef:clef,jev:jev-1.13.0` and
    `SETS=papers,issues,papers-w48` in the "Run eval" step (papers-w48 added by N129).
  - Findings go to a `decision-drift` issue.
- **Gold sets:** `.github/scripts/data/gold/`.
  - W40 papers: `papers.items.jsonl` (100), `papers.labels.jsonl` (77 YES, 23 NO) and
    `papers.labels.pass2.jsonl`.
  - Issues: `issues.*` (62 items, 3 planted NO).
  - `baseline.json` has six keys, `<set>/<backend:model>`. Live clef on papers: AUC 0.970,
    recommended `hi` 0.75.
  - `README.md` gives the method: the selection rule, the partial-exposure disclosure, the second pass
    and reconciliation, and the drift thresholds.
- **W48 source data:** the GitHub Actions artifact `rxiv-eval-arxiv-2026-w48` (run 46613658255,
  expires 2027-03-01). It holds `feed.csv` (3.4 MB, the full weekly feed), `extracts.jsonl`,
  `relevant.csv` and `summary.md`. W47 artifacts expire 2027-02-20 to 02-22. The committed
  `triage/rxiv/data/arxiv-2026-W48.jsonl` holds accepted papers only.
- **Upstream pin:** `qte77/gha-rxiv-paper-eval` v0.7.1, `8d8fdbd438ef674906fe46db77a72fee095e2f3a`
  (`rxiv-paper-eval.yaml`:103 and :133, kept in lockstep). The README's W40 reconstruction used v0.5.0.
- **Where H1 numbers are reported:** `docs/non-cc/reference/system-1-decision-models-landscape.md` and
  the gold README § Baseline. N130 updates both, and adds `papers-w48/*` keys to `baseline.json` in
  the same PR.
- **Live consumers:** `rxiv-paper-eval.yaml` (`decide_model: clef`, `decide_hi: "0.90"` since N137), and
  `issue-triage.yaml` through `qte77/gha-issue-triage` (shadow mode, clef at 0.75).

### Other rows

| Row | Files and functions | External references | First step once unblocked |
|---|---|---|---|
| N131 | `https://code.visualstudio.com/docs/copilot/copilot-vscode-features` (500) at `docs/non-cc/coding-agents/vscode-copilot-chat-analysis.md`:125; `https://code.visualstudio.com/docs/agents/run/tools` (500) at `docs/cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md`:529; `https://vuln.cs.berkeley.edu/` (TLS certificate not trusted) at `docs/sdlc-lcm/agentic-ai-vulnerability-landscape.md`:653 | #865 (weekly link-rot report, upserted by `link-rot-monitor.yaml`; leave it open) | Recheck each link locally; replace a dead one with its current canonical URL |
| N38 | This repo: `triage/kb-papers/arxiv-kb.jsonl`, `.github/scripts/build-kb-papers-feed.py` | `qte77/paperverse` plan 0001 lanes D and S1 to S3, and paperverse#187. Observed 2026-12-01: the four weekly `sync-real-feed.yml` runs from 11-04 to 11-25 succeeded; paperverse's `main` rules require signatures and the CodeFactor and CodeQL checks | Run it in a paperverse session from that plan's handoff |
| N9 | Docs shipped by #1031 to #1041; #1009 | Cole Medin's YouTube channel | Owner picks a transcript route (YouTube's sign-in check blocks yt-dlp and headless browsers from this Codespace) |
| N56 | `scripts/cc_cache_usage.py`, `tests/test_cc_cache_usage.py`, `docs/cc-native/context-memory/CC-prompt-caching-behavior.md` (cachemiss is cited at :211 and :441) | cachemiss (external code, source read 2026-11-25, v0.2.0 run 2026-12-02) | On approval: compare the three sets of numbers on one session and write up the result in the caching doc |
| N62 | `docs/non-cc/coding-agents/codebuff-analysis.md`, `docs/non-cc/knowledge-management/opennote-analysis.md` (`status: hold` since N62); `docs/cc-community/CC-community-reimplementations-landscape.md`: clawcodex table row :23, § agentforce314/clawcodex :117 (provenance note :131), sources row :175, classification table :28-33; `docs/non-cc/context-memory/redis-iris-analysis.md` (score table :40, § Context Retriever :44) and `docs/sdlc-lcm/agent-substrate-rubric.md` | agentforce314/clawcodex README; the Redis Iris docs | One content lane with the lane brief and both falsifier passes |
| 13-A5 | `.github/workflows/issue-triage.yaml` | `qte77/gha-issue-triage` | Once about 50 shadowed issues carry the shadow section, sweep `hi` against the labels |
| 13-O5 | None | The Codespace's devcontainer secrets | Owner rebuilds the Codespace |
| 13-O10 | None (fixes shipped in `qte77/ldnmxx-hack` and `qte77/qte77.github.io`) | The owner's private checklist | Owner closes the checklist |
| N126 | `docs/sdlc-lcm/ai-certifications-landscape.md` | `qte77/agentic-job-offer-to-application-kit#544` (open, deferred) | Read the format #544 asks for |
| N127 | None yet | `qte77/agentic-job-offer-to-application-kit#544`, `#545` (open, deferred) | Owner names the site |

**Shared references:**

- Conventions: [CONTRIBUTING.md](../../CONTRIBUTING.md), [AGENTS.md](../../AGENTS.md) and [AGENT_LEARNINGS.md](../../AGENT_LEARNINGS.md).
- Placement: the [adding-research-source skill](../../.claude/skills/adding-research-source/SKILL.md), the [topic hubs](../_topics/README.md) and the [glossary](../glossary.md).
- Checks: `make lint` runs every doc check, with the link check last. The required PR checks are CodeFactor and CodeQL on an up-to-date head commit.

## Remaining work

| Row | Item | Gate | Done when |
|---|---|---|---|
| ~~N129~~ | ~~Held-out paper gold set from the W48 production run (13-A8 part 1)~~ | agent | Shipped 2026-12-01: `papers-w48.*` with two blind passes (94/100, κ 0.88, six splits to NO; 50 YES / 50 NO), README § Set 3, `SETS` entry and the ids test |
| ~~N130~~ | ~~Out-of-sample H1 report: run the eval on `papers-w48`, then report clef at the `hi` chosen on W40 (0.75) against the W48 labels (13-A8 part 2)~~ | agent | Shipped 2026-12-01: one run (46740592843). ROC-AUC held (0.930 to 0.947, each within about 0.03 of W40); at `hi` 0.75 Clef acts on 78 with 12 false accepts, all on low-confidence labels, and the rule now picks 0.90. Numbers in the landscape doc, `papers-w48/*` keys in `baseline.json`; the eval script's AUC check now follows the set's kind, not its name |
| ~~N131~~ | ~~Recheck the suspect links from `#865`~~ | agent | Shipped 2026-12-01: the Copilot features page 301s, repointed to the AI features cheat sheet; `agents/run/tools` is live (the 500 was transient); vuln.cs.berkeley.edu is up but fails certificate verification in non-browser clients (likely a missing intermediate), kept as the primary source with no exclude |
| ~~N132~~ | ~~Drift-flag tuning: flag only moves above 0.05 or moves repeated two months running, and only for models a consumer uses (go 2026-12-02)~~ | agent | Shipped 2026-12-02: flags only `clef:clef` (the consumers' model) and `hi` moves above one 0.05 step; one-step moves and other models are run-summary notes and workflow warnings. The two-months-running clause isn't built: nothing stores the previous run's notes |
| ~~N136~~ | ~~Second held-out paper set (W47), one eval run, the result in the landscape doc~~ | agent | Shipped 2026-12-02: `papers-w47.*` (`#1222`; 40 YES / 60 NO, κ 0.92) and run 46989285671. Clef at `hi` 0.90 is confirmed on W47 and W48 (66 acted, no error; 50 acted, 2 wrong); 0.75 is not. No `papers-w47` baseline keys while the set is outside the monthly run |
| ~~N137~~ | ~~Weekly paper triage gate: move `decide_hi` in `rxiv-paper-eval.yaml` from 0.75 to 0.90~~ | owner | Shipped 2026-12-03 (`#1234`, owner's go the same day): `decide_hi: "0.90"` in the workflow; the System-1 landscape doc records the move |
| ~~13-A8~~ | ~~Gold-set refresh against the in-sample caveat. The paper parts are N129 and N130. Left here: the owner's spot-check of about 20 items (the lead pre-stages them from the low-confidence and split items), and real off-topic issues (default: hold)~~ | owner | Shipped 2026-12-03 (`#1237`): 18 items re-read blind, 11 changes proposed, the owner confirmed one, so `2611.34656` is now YES in `papers-w48.labels.jsonl` (51 YES / 49 NO); the W48 baseline entries and landscape figures are recomputed from run 46740592843's records. Real negatives: hold (owner 2026-12-02) |
| N38 | paperverse: make the weekly real-feed sync mergeable, add `triage/kb-papers` as a source, one catch-up sync | agent in a paperverse session; owner for the `SYNC_PAT` secret (deferred 2026-12-02) | The sync PR merges unaided; paperverse `main` holds every weekly file and `arxiv-kb.jsonl`; the deployed page shows them |
| ~~N9~~ | ~~Cole Medin's channel as research leads (#1009; the ai-that-works part shipped in #1031 to #1041). Route: titles, descriptions and chapters (owner 2026-12-02)~~ | agent, then owner | Shipped 2026-12-03 (`#1235`): transcript services checked and ruled out by the owner (quicktube.ai's API needs an account, no sign-ups; youtube-transcript-api and yt-dlp are blocked from this Codespace). Folded in: a five-type practitioner factory taxonomy and three Not included rows (software-factory landscape), the Google Threat Intelligence report with LLMJacking (vulnerability landscape), the generator–verifier framing (migration validation). "Merge on a check the agent doesn't control" was already covered; sponsored products dropped |
| ~~N56~~ | ~~Compare `scripts/cc_cache_usage.py` with Claude Code `/usage` "Prompt cache (main)" and a cachemiss run on one session~~ | agent | Shipped 2026-12-02: cachemiss v0.2.0 and `cc_cache_usage.py` agree on one session (96.4% of input read from cache, one 64,676-token miss after a 172-minute gap); the caching doc explains where the two tools differ at the edges. The owner's `/usage` reading matches no cut of that session, and the doc says so. Offering the prediction column to cachemiss is a post on another project's repo, so it waits for the owner |
| ~~N62~~ | ~~Apply the owner's calls from the N61 refresh~~ | agent | Shipped 2026-12-01: Codebuff and Opennote at `status: hold`; frognano unchanged; clawcodex Leak-derived by inference (README: "Based on Claude Code TypeScript source"), MEDIUM risk; redis-iris Shared and Distributed re-read and kept `partial` (the rubric file has no Redis row, and the reference architecture's `partial` cells already match) |
| 13-A5 | Labels from `decide()` in issue triage at a measured threshold | data | About 50 shadowed issues carry the shadow section; `hi` swept against the labels the existing triage set, and decided |
| ~~13-A7~~ | ~~Decision-model drift checks~~ | owner | Parts (1) (`#813`) and (2) (`#875`) shipped; part (3), the chat-call disagreement sample, dropped by the owner 2026-12-01 |
| 13-O5 | Stale `GH_TOKEN` from an expired secret mapping in the Codespace environment; the full fix is a container rebuild. `GITHUB_TOKEN` stays: the commit signer uses it | owner (deferred 2026-11-22, again 2026-12-02) | Owner has rebuilt the Codespace |
| 13-O10 | Cloudflare account details in public repos; the open decisions are in the owner's private notes | owner (deferred 2026-11-22, again 2026-12-02) | Owner has closed the private checklist |
| N126 | Certification-name list for ajoa's cert-demand counts (`qte77/agentic-job-offer-to-application-kit#544`) | data | ajoa's owner reopens `#544` and names the format; the list ships here |
| N127 | Career pages built on ajoa's anonymised trend data (`#544`, `#545`) | data | Site named: `qte77.github.io` (owner 2026-12-02). Built once ajoa ships the aggregates with its minimum-n rule |
| ~~N133~~ | ~~MCP gateways as a category in the routers and gateways landscape~~ | agent | Shipped 2026-12-02: seven gateways with licence, stars and release read via `gh api`; MetaMCP (archived) and Microsoft MCP Gateway (930 stars) in Not included; hub rows in plugins and security |
| ~~N134~~ | ~~Record-and-replay and QA-agent sections in the browser agents landscape~~ | agent | Shipped 2026-12-03: record-and-replay section (Stagehand, workflow-use, Skyvern, Playwright test agents) and QA-agent section (QA Wolf, Momentic) in the browser agents landscape, with hub and index rows |
| ~~N135~~ | ~~Terminal-native agent environments in the coding agents comparison~~ | agent | Shipped 2026-12-03: Warp, Wave Terminal and iTerm2 rows plus a Not included table in the coding agents comparison, a pointer from the frameworks landscape, and a harness hub row |
| ~~N138~~ | ~~Ontologies and semantic layers from the screenshot inbox (batch 5)~~ | agent | Shipped 2026-12-03: Helix Foundry in the HelixDB doc and ontology tools section, a semantic model / ontology / knowledge graph subsection, star refreshes, Ontolith and SLayer under Not included, hub and glossary rows |
| ~~N139~~ | ~~Research papers from the screenshot inbox (batch 5)~~ | agent | Shipped 2026-12-03: CASD and EvolveTrade (skill evolution), PrimeScientist and Self-Organizing Agent Teams (self-improving harnesses), Loopjacking (vulnerabilities), Long-Transduction (evaluation metrics), with hub rows; seven leads dropped with reasons in the triage notes |
| ~~N141~~ | ~~Verify-only pass over claims already in the corpus (screenshot inbox batch 5)~~ | agent | Shipped 2026-12-03: five of six claims confirmed unchanged; magnitude.dev now described as the inference engine it has become; Vercel's agent share of deployments added to the software factory evidence |
| ~~N140~~ | ~~Tools and harnesses from the screenshot inbox (batch 5)~~ | agent | Shipped 2026-12-03: magpie, CUA-S1, Hermes Index, Pi Durable, vLLM Semantic Router, Orchestrator.inc, e2e, Sonar Vortex and IDA MCP, Dormice; Haystack 3 and Pydantic AI realtime deltas; Tiger moved to Not included; hub rows added; dropped leads recorded in the triage notes |
| ~~N142~~ | ~~Research papers from the screenshot inbox_2 (four Y leads from batch 4 that no lane picked up)~~ | agent | Shipped 2026-12-03: SWE-sweep and FDE-Gym in the evaluation resources benchmarks section, Behavioral Self-Rewarding in the self-improvement analysis; TreeFlex not added (no fitting section, as with AKV and Agent S4 in batch 4); the other 40 inbox_2 screenshots were already dispositioned under plan 0012 row N13; hub rows added |
| ~~N143~~ | ~~Enrich and falsify the Microsoft coverage: Copilot apps (Analyst, Copilot Search, OneDrive), Teams SDK, Semantic Kernel/AutoGen, Dynamics 365, plus Cowork, Agent 365, Frontier, Entra and certifications~~ | agent | Shipped 2026-12-03: two absence claims corrected (Agent 365 EUDB page exists; SC-500 practice assessment exists); E7's announced purchase date and price sourced to Microsoft's own blog; Agent 365 standalone price, connected platforms and Conditional Access for agents added; certification table refreshed; Copilot Search and OneDrive status recorded as dated source conflicts; Agent Framework 1.0, archived microsoft/autogen, renamed skills providers and Entra Agent ID GA fixed in the frameworks, skills and identity docs |
| ~~N144~~ | ~~Drift-monitor anchors for the Agent 365, Entra Agent ID, E7, Copilot Search and certification pages~~ | owner | Shipped 2026-12-03 on the owner's go with the defaults: six anchors added (Agent 365 overview, Agent 365 EU Data Boundary, Agent 365 Frontier, Entra Agent ID, Copilot Search FAQ, AB-620 with a 2026-12-18 due date). The credential-retirement page was held out: its ms.date is frozen at 2021-03-31 and its quote is boilerplate, so the anchor could never fire |
| ~~N145~~ | ~~Explain how the Microsoft products depend on each other, and Agent 365 end to end (owner ask 2026-12-03)~~ | agent | Shipped 2026-12-03: dependency table and Agent 365 walkthrough in the M365 Copilot analysis, Microsoft agent stack section |
| ~~N146~~ | ~~Harness glossary: agent loop, tool calling, context management, checkpointing, permissions, sandboxing, guardrails (inbox_1 explainer lead, owner ask 2026-12-03)~~ | agent | Shipped 2026-12-03: agent loop and tool calling defined in our own words from Anthropic's docs (disciplines landscape § Harness building blocks); a Harness table in the glossary maps all seven terms to their owner sections; harness hub row |
| ~~N147~~ | ~~Remaining inbox_1 leads from the reassessment (owner ask 2026-12-03)~~ | agent | Shipped 2026-12-03: AKV (agent-controlled KV drop) in the KV-cache serving landscape with a cost hub row; RSI-Anything in the recursive self-improvement analysis; claude-for-legal and the claude.ai Motion and Dashboards betas in the office-document skills doc with a plugins hub row; Unlimited-OCR-2 in the VLM landscape and Unlimited-OCR in the document OCR list. Dropped with reasons: Plandex (dormant), Argon (no product), Monid (young vendor; sibling-repo lead), Apple fm CLI (platform-locked, unconfirmed), pplx-embed-v2-late (niche), Self-Instructed CoT (no home), TreeFlex (no fit, no code); Wikidata search traces already indexed |
| ~~N148~~ | ~~Link MXC from the M365 Copilot analysis and put the Microsoft overview diagram in the KB (owner ask 2026-12-03)~~ | agent | Shipped 2026-12-03: MXC row in § What each name is (adjacent containment layer, no Microsoft page ties it to Agent 365), overview diagram as a text block before § Computer-using agents, cross-links both ways; the watch-tool proposals are tracked in their own repos |
| ~~N149~~ | ~~Dedicated Claude Managed Agents doc in cc-native (owner ask 2026-12-03)~~ | agent | Shipped 2026-12-03: `cc-native/agents-skills/CC-managed-agents-analysis.md` (Claude API product, beta; concepts, sandbox and toolset, multi-agent limits, platforms and data handling; memory, pricing, advisor and fast mode linked to their owner sections), index row and count, harness and long-running hub rows, back-links from the M365 Copilot, fleet and Google Cloud agent stack docs |
| ~~N150~~ | ~~doc graph: topic colours from brand tokens, one scheme across colour modes (owner 2026-12-03)~~ | agent | Shipped 2026-12-03: `ui/doc-graph.html` topic mode uses the four brand data-arc tokens the folder mode uses (`--data-positive`, `--data-caution`, `--data-negative`, `--data-alt`) in turn instead of generated hues; `--primary` stays the highlight colour; supersedes plan 0016 N59 "hues stay generated" |
| ~~N151~~ | ~~Pages deploy: retry once when deploy-pages finds no artifact (47 of the last 200 runs failed on that race; owner ask 2026-12-03)~~ | agent | Shipped 2026-12-03 on the owner's OK: deploy retries once after 20 s when deploy-pages finds no artifact |
| ~~N152~~ | ~~doc graph sidebar: explainer as tooltip, sticky search, colour chips with swatches on hubs and filters, one View panel, timeline and age default to created (owner 2026-12-03)~~ | agent | Shipped 2026-12-03: pinned search, explainer behind "?", colour-mode chips with hub swatches in topic mode, filing filters and timeline in one View panel, created-date default; light and dark checked |
| ~~N153~~ | ~~Microsoft agent-estate diagram beside the M365 overview diagram, from corpus facts only (owner 2026-12-03)~~ | agent | Shipped 2026-12-03: estate diagram above the M365 overview diagram; every box backed by the doc; two fact-check passes |
| ~~N154~~ | ~~KB lineage from git history: rename chains, bucket moves, bulk-commit events, separate lineage page (owner 2026-12-03)~~ | owner | Dropped 2026-12-03: the owner saw the screenshots and chose not to ship it; the prototype is kept outside the repo |
| ~~N155~~ | ~~Falsify the Agent 365 claims: Conditional Access Block-only, its licence prerequisites, Frontier-only agent mailbox and notifications, Databricks Genie observability (owner 2026-12-03)~~ | agent | Shipped 2026-12-03: all four claims hold at Microsoft's pages; wording tightened (CA Block-only for agent identities, compliant device for agent users; agent user account has mailbox and chat; all third-party observability is Frontier preview) |
| ~~N156~~ | ~~doc graph stats line: "N docs · N hubs · N links", counts computed at load (owner 2026-12-03)~~ | agent | Shipped 2026-12-03: stats line reads "N docs · N hubs · N links", counts computed from the graph data at load; checked in light and dark |
| ~~N157~~ | ~~README reframe: the KB covers AI agents and their platforms, not mainly Claude Code (owner 2026-12-03)~~ | agent | Shipped 2026-12-03: README tagline and What section describe AI agents and their platforms, with Claude Code as one area covered in depth; ui/index.html description and UserStory scope follow |
| ~~N158~~ | ~~Split the Microsoft 365 Copilot analysis into standalone docs, a pure move (owner 2026-12-03)~~ | agent | Shipped 2026-12-03: agent surfaces in microsoft-365-copilot-agents-analysis.md, the stack plus Licences in microsoft-agent-stack-analysis.md; residual keeps the 2026-10-21 fact-check, timeline, pricing and training; anchors and sources rebuilt per doc |
