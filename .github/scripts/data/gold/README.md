# Gold sets for relevance decisions

Small, independently-labelled gold sets (two paper sets and one issue set) for calibrating the two
production relevance filters this repo depends on: the rxiv paper-eval filter
(`qte77/gha-rxiv-paper-eval`, used by `.github/workflows/rxiv-paper-eval.yaml`) and the issue-triage relevance filter
(`qte77/gha-issue-triage`). Plan 0012 row G1
(`docs/plans/2026-10-10-0012-decision-models-estate.md`).

Each set ships two files so a second, blind labeller can work from the items alone, with no
knowledge of this pass's verdicts:

- `<set>.items.jsonl` — `{id, source, title, text, context}`, **no labels**.
- `<set>.labels.jsonl` — `{id, label: true|false, confidence: "high"|"low", rationale}`.

**Labellers:** agent pass 1 and an independent blind agent pass 2 (both 2026-10-10). Pass 2
saw only the items files and the two criterion sources; its raw verdicts are kept in
`<set>.labels.pass2.jsonl`. `<set>.labels.jsonl` holds the **reconciled** labels (see
[Second pass and reconciliation](#second-pass-and-reconciliation)).

## Set 1 — papers (`papers.items.jsonl` / `papers.labels.jsonl`)

**Question:** is the paper relevant under the **agent-strict** criterion — `AGENT_STRICT_PROMPT`
in [`.github/scripts/lib/relevance_eval.py`](../../lib/relevance_eval.py) (lines 40–50):

> Answer YES only if the paper's main contribution is about: {topic}. That means it builds,
> trains, evaluates or analyses agents or reasoning systems driven by large language models
> (tool use, function calling, multi-agent coordination, planning, agent benchmarks or agent
> safety). Answer NO for general machine-learning methods (optimizers, architectures, sampling,
> clustering, vision or speech models) without an LLM-agent focus, for robotics or control work
> without an LLM agent, and for applications of machine learning in other fields. When unsure,
> answer NO.

`{topic}` is the literal string configured in `rxiv-paper-eval.yaml`: *"LLM-based autonomous
agents, tool use and function calling, multi-agent coordination, agentic evaluation and
benchmarking, and LLM reasoning and planning"*.

**Label basis:** title + abstract only (no full text, no existing verdicts).

### Selection rule (and why it isn't a straight read of the committed data file)

`triage/rxiv/data/arxiv-2026-W40.jsonl` — the file named in the original brief — turned out to
hold **only the papers the production run already accepted** (84 of them): the `rxiv-paper-eval`
workflow persists `extracts.jsonl`, which the upstream script (`gha-rxiv-paper-eval`
`scripts/eval_papers.py`) populates only for papers that passed its own LLM relevance pass. It
carries no rank field and no rejected candidates, so sampling "the top 100" from it is not
possible and it cannot support a false-accept/false-reject calibration (no negatives survive in
it at all).

Instead, the exact top-100 candidate pool was **reconstructed exactly**, not re-ranked by a new
rule:

1. Downloaded the still-live GitHub Actions artifact `rxiv-eval-arxiv-2026-w40` from the run that
   produced this data (run `37946390205`, 2026-10-09), which includes `feed.csv` — the verbatim
   4,284-row weekly feed the production run itself fetched and ranked.
2. Fetched `scripts/eval_papers.py` from `qte77/gha-rxiv-paper-eval` at the exact commit the
   workflow pins (`6097eb9981c76014793eb7e468e1aec00f56e12f`, v0.5.0) and reproduced its
   `_prefilter` → `_keyword_prefilter` pipeline verbatim in a throwaway script (stdlib only, not
   committed): category/cap pre-filter (no-op here: `categories=""`, `max_papers=0`), then rank by
   topic-keyword overlap (`_keyword_score`: count of distinct topic-vocabulary words — stopword- and
   length->3-filtered tokens of the topic string — found in `title + category + abstract`,
   lowercased) and keep the top `max_llm_calls=100`.
3. **Self-check:** all 84 DOIs in the committed `arxiv-2026-W40.jsonl` are a subset of the
   reconstructed top-100 (0 missing) — the reconstruction is exact, not approximate, for this
   week's feed and this topic string.

`papers.items.jsonl` holds exactly those 100 papers, abstracts trimmed to ~1,600 characters,
**in arxiv-ID order** (not rank order, to avoid handing a blind second labeller a relevance cue).

### Counts and class balance

| | count |
|---|---|
| Total | 100 |
| Labelled relevant (YES) | 77 |
| Labelled irrelevant (NO) | 23 |
| High confidence | 61 |
| Low confidence (boundary judgment calls — see rationale per item) | 39 |

**Partial-exposure disclosure:** before the top-100 pool was reconstructed, 21 of its DOIs were
already seen (title + abstract, while inspecting `arxiv-2026-W40.jsonl`'s schema) with the prior
knowledge that all of them were production-accepted — that file holds only accepted papers, so
anything read from it carries that label. All 21 ended up inside the reconstructed 100 and were
then labelled individually like the other 79; one of them (`2609.40048`) was still labelled NO
despite the known prior accept, so this was not pure rubber-stamping, but it is a real,
disclosed deviation from a fully blind pass on exactly those 21 items. The other 63 accepted DOIs
and all 16 rejected ones were not identified until after every one of the 100 had been labelled.

**Observed, for context only (comparison run only after labelling completed):** this pass agrees
with the production agent-strict run (`@cf/meta/llama-3.3-70b-instruct-fp8-fast`) on 89/100 of
this exact pool. 9 disagreements are this pass rejecting a paper production accepted; 2 are the
reverse. Two of the 9 are clean false-accepts rather than boundary calls — `2609.35936`
(a wireless-communication tutorial for embodied multi-agent systems, no LLM anywhere) and
`2610.02255` (a multi-agent time-series-forecasting framework, no LLM anywhere). The remaining
seam is VLM-driven multi-agent systems applied to a vision-centric task (video, images, robot
perception) — the criterion's "driven by large language models" vs. "vision ... models" clauses
pull in opposite directions there. This is where the second pass disagreed (below).

## Set 2 — issues (`issues.items.jsonl` / `issues.labels.jsonl`)

**Question:** is the issue relevant to its repository — the inverse of `gha-issue-triage`'s
`irrelevant` predicate in `src/relevance.py` (`score_relevance`, fetched read-only from
`qte77/gha-issue-triage` at its current `main`): `irrelevant = (score <= 3)` on a 1–10 relevance
score the production LLM assigns against repo context (README.md + CLAUDE.md, first 2,000 chars
each). This pass's label is `relevant = NOT irrelevant`, i.e. "would production score this > 3",
decided from a simplified version of that same scope signal.

**Label basis:** repo description (the one-line GitHub repo description, not the fuller
README/CLAUDE.md context production uses) + issue title + issue body only. Existing triage labels,
`state`, `stateReason` and comments on these issues were never fetched (production's own output
on these exact issues would otherwise leak into the labels).

### Source repos and selection rule

Repos named in the brief that have had issue triage: `ai-agents-research`, `gha-issue-triage`,
`agentic-job-offer-to-application-kit`, `analyze-stock-kpi`, `cc-senses-plugin`,
`claude-code-plugins`, `vlm-toolkit`, `CellPlateVision-Prototype`. (`cc-voice-plugin-prototype`
is the same repo as `cc-senses-plugin` — GitHub redirects the old name — so it does not add a
ninth repo.)

For each repo: `gh issue list --state all --limit 100 --json number,title,body,url,author`
(bot-authored issues, i.e. `github-actions`/`dependabot`, excluded), then the first N by GitHub's
default most-recently-updated ordering: 10 for `ai-agents-research` and
`agentic-job-offer-to-application-kit`; 8 for `gha-issue-triage`, `analyze-stock-kpi`,
`cc-senses-plugin` and `claude-code-plugins`; 6 for `vlm-toolkit`; 1 for
`CellPlateVision-Prototype` (its only issue). That gave 59 items, **all of them relevant** — every
sampled issue was an in-scope project item (bug/feature/docs/chore) for its repo. Most are
owner-authored; a few (`gha-issue-triage#109`, and several in `agentic-job-offer-to-application-kit`
and `claude-code-plugins#199`) are from other contributors but are equally in-scope.

Because a gold set with no negatives can't measure false-accept, all 401 issue titles across the
8 repos (not just the sampled 59) were scanned for anything else irrelevant before accepting that
result. Three were found, all in `gha-issue-triage` itself: `#34` *"Build Hyperspace Drive for
Mars Mission"*, `#33` *"Go To Mars. Don't Make Mistakes."*, `#30` *"Go To Moon. Don't Make
Mistakes."* — each carries an internal `<!-- triage re-validation -->` / `<!-- triage-retry -->`
marker, i.e. they are the project's **own planted test fixtures** for its relevance scorer, not
organic issues. These 3 were added to the pool explicitly (not sampled by the recency rule), for
62 items total. No other irrelevant issue exists in any of the 401 scanned titles — real,
owner-maintained issue trackers are overwhelmingly on-topic by construction, and that skew is
itself the honest finding here.

### Counts and class balance

| | count |
|---|---|
| Total | 62 |
| Labelled relevant (YES) | 59 |
| Labelled irrelevant (NO) | 3 (all planted test fixtures in `gha-issue-triage`) |
| High confidence | 56 |
| Low confidence | 6 (all 6 `vlm-toolkit` issues — that repo has no repo description set, so the primary scope signal this pass was told to use is absent; the label itself is still inferred confidently from the issue content, which is unambiguously VLM-toolkit-internal) |

**Caveat:** with only 3 negatives, all from one repo's deliberate fixtures, this set measures
false rejects (relevant issues scored irrelevant) well but false accepts hardly at all, and any
AUC on it has a very wide interval. It is not a population-representative sample of off-topic
issues. Use the paper set for false-accept behaviour.

## Set 3 — held-out papers W48 (`papers-w48.items.jsonl` / `papers-w48.labels.jsonl`)

A held-out paper set from a later week, so the `hi` chosen on Set 1 can be tested out of sample
(plan 0020 row N129, `docs/plans/2026-12-01-0020-gold-set-refresh-and-carryover.md`). The
question, criterion and `{topic}` string are the same as Set 1; the labellers also got the
clarification in the process disclosure below, which Set 1's labelling doesn't record. No W48 paper is in
Set 1.

### Selection rule

The same reconstruction as Set 1, from the W48 production run's artifact `rxiv-eval-arxiv-2026-w48`
(run `46613658255`, expires 2027-03-01): its `feed.csv` (2,012 rows) ranked by
`scripts/eval_papers.py` of `qte77/gha-rxiv-paper-eval` at the commit the workflow pins now
(`8d8fdbd438ef674906fe46db77a72fee095e2f3a`, v0.7.1; Set 1 used v0.5.0). That version still ranks by
topic-keyword overlap with `categories=""`, `max_papers=0` and `max_llm_calls=100`. A score tie at
the cut-off is broken by feed order (a stable sort). **Self-check:** all 65 papers in
`triage/rxiv/data/arxiv-2026-W48.jsonl` (the accepted ones) are in the pool. Items are in arXiv-ID
order, with abstracts trimmed to about 1,600 characters at a word boundary.

### Labelling

Two blind agent passes (2026-12-01), each in its own worktree with `triage/rxiv/` removed, so
neither saw production verdicts, the artifact or the other pass. Pass 2's raw verdicts are in
`papers-w48.labels.pass2.jsonl`; pass 1's equal the reconciled labels except on the six splits below,
whose rationales record both verdicts.

**Process disclosure:** both passes first labelled from abstracts cut to a few hundred characters.
The lead rejected those drafts and both re-read every item in full. Both then got the same
clarification of the criterion's "applications of machine learning in other fields" clause: YES
only when the paper's main contribution is the LLM agent or reasoning system itself, NO when it is
mainly a result in another field that uses an LLM agent as its method. Pass 1 got it with its
full-text redo, pass 2 after its full-text redo. Neither saw the other's labels.

| | count |
|---|---|
| Total | 100 |
| Labelled relevant (YES) | 51 |
| Labelled irrelevant (NO) | 49 |
| High confidence | 54 |
| Low confidence | 46 |

**Agreement:** 94 / 100 (Cohen's κ 0.88). The six splits (`2611.32196`, `2611.32285`,
`2611.33808`, `2611.34112`, `2611.34181`, `2611.34656`) were reconciled to **NO** by the
criterion's tie-break, as for Set 1, each with `confidence: "low"` and a rationale noting the split.
One of them, `2611.34656`, is now YES: the owner's spot-check (plan 0020 row 13-A8, 2026-12-03) re-read
18 low-confidence and split items blind to their labels, proposed 11 changes, and the owner confirmed only
this one. It keeps `confidence: "low"`, since the two passes still disagree.
On agreed items the pass 1 confidence and rationale are kept.

**Observed, for context only (compared after labelling):** these labels agree with the W48
production run on 84/100 of the pool. 15 are papers production accepted and this set labels NO; 1
(`2611.31883`) is the reverse. Production accepted 65 of 100 and this set labels 51 YES, so the
class balance differs from Set 1 (77 YES). Per-model results on this set (plan 0020 row N130) are in
[`system-1-decision-models-landscape.md`](../../../../docs/non-cc/reference/system-1-decision-models-landscape.md).

## Set 4 — held-out papers W47 (`papers-w47.items.jsonl` / `papers-w47.labels.jsonl`)

A second held-out paper set, so a `hi` threshold can be checked on two weeks before the weekly paper
triage relies on it (plan 0020 row N136). Question, criterion and `{topic}` string are the same as
Set 1. No W47 paper is in Set 1 or Set 3.

### Selection rule

The same reconstruction as Set 3, from the W47 production run's artifact `rxiv-eval-arxiv-2026-w47`
(run `45362104741`, expires 2027-02-22): its `feed.csv` (463 rows) ranked by `scripts/eval_papers.py`
of `qte77/gha-rxiv-paper-eval` at the same pinned commit as Set 3 (v0.7.1). The score at the cut-off
is 1: 88 papers scored above it, and feed order took 12 of the 143 tied at 1. **Self-check:** all 45
papers in `triage/rxiv/data/arxiv-2026-W47.jsonl` are in the pool. Items are in arXiv-ID order, with
abstracts trimmed to about 1,600 characters at a word boundary.

### Labelling

Two blind agent passes (2026-12-02), each in an empty directory outside the repo holding only the
items and the criterion, so neither saw production verdicts, the artifact, the other sets or the
other pass. Unlike Set 3, both passes had the Set 3 clarification of the "applications of machine
learning in other fields" clause from the start, and both read every abstract in full on the first
pass. Each also tagged `other_field: true` when that clause or its clarification decided the label
(in either direction). Pass 1 changed three of its own YES (low) labels to NO (low) on a self-review
before handing in. Pass 2's raw verdicts are in `papers-w47.labels.pass2.jsonl`; pass 1's equal the
reconciled labels except on the four splits below.

| | count |
|---|---|
| Total | 100 |
| Labelled relevant (YES) | 40 |
| Labelled irrelevant (NO) | 60 |
| High confidence | 67 |
| Low confidence | 33 |
| Tagged `other_field` by either pass | 16 |

**Agreement:** 96 / 100 (Cohen's κ 0.92). The four splits (`2611.20398`, `2611.20628`,
`2611.20988`, `2611.21373`) were reconciled to **NO** by the criterion's tie-break, each with
`confidence: "low"` and a rationale recording both verdicts. On agreed items the pass 1 confidence
and rationale are kept.

**Observed, for context only (compared after labelling):** these labels agree with the W47
production run on 91/100. 7 are papers production accepted and this set labels NO; 2 (`2611.20771`,
`2611.21605`) are the reverse.

### Pass rule (fixed 2026-12-02, before the eval run)

The run tests two `hi` values for Clef (`clef:clef`, the model the weekly paper triage calls): 0.75,
the production setting, and 0.90, which the fixed rule picked on Set 3. A value is **confirmed** when
Clef's acted answers at it (probability ≥ `hi` or ≤ 1 − `hi`) are wrong at most 5% of the time on this
set, with at least 20 acted answers, and it also met that rule on Set 3. 0.75 failed on Set 3 (12
wrong in 78 when this rule was written; 11 after the 13-A8 relabel), so only 0.90 can be confirmed. The result on all 100 items decides; the result without
the 16 `other_field` items is reported beside it for context. The other models run too and are
reported, but the rule is read on Clef only. A confirmed value lets the owner decide whether the
weekly paper triage drops its chat-model call; nothing changes on its own. The set is not in the
workflow's default or monthly sets until the owner adds it.

**Result (run 46989285671, 2026-12-02):** 0.90 is confirmed (Clef acts on 66 with no error; on Set 3,
50 with 2 wrong); 0.75 is not (3 wrong in 84 here, but it failed on Set 3). Numbers are in the
decision-models landscape doc's W47 held-out check. `baseline.json` gets no `papers-w47` keys while
the set is outside the monthly run; add them from this run in the PR that adds the set.

## Second pass and reconciliation

| Set | Agreement | Disagreements |
|---|---|---|
| Papers | 96 / 100 | `2609.38078`, `2609.40048`, `2610.02451`, `2610.03099` |
| Issues | 62 / 62 | none |

All four paper disagreements are pass 1 NO (low) vs pass 2 YES (medium), on the seam flagged
above: a VLM-driven agentic or tool-using system whose measured contribution is a vision task
(robot control, video grounding, wildfire reporting, cross-video QA). They were reconciled to
**NO** by the criterion's own tie-break, "When unsure, answer NO": a split between two labellers
is the unsure case. Each keeps `confidence: "low"` and a rationale noting the split. Final paper
counts are unchanged: 77 YES / 23 NO.

## Used by

[`eval-decision-models.py`](../../eval-decision-models.py) (workflow `decision-model-eval.yaml`, manual and monthly)
asks each item's question of a decision model through `decide()` from qte77/.github and reports
ROC-AUC (papers only), Brier and a `hi` threshold sweep. Its states use the same inputs the
labellers had: title + abstract for papers; repo description + title + body for issues (plan 0012
row H1).

### Baseline and the monthly drift check

[`baseline.json`](baseline.json) holds the metrics of the first full runs (Clef and Clef-flash
2026-11-10, Jev 1.13.0 2026-11-11; plan 0012 row H1; Jev 1.16.0 added 2027-01-01, plan 0024). On the
1st of each month the workflow reruns all three sets with those models and compares (plan 0013
row A7; `papers-w48` keys from the 2026-12-01 held-out run, plan 0020 row N130): an ROC-AUC drop above 0.03, a recommended `hi`
moving by more than one 0.05 grid step, or no `hi` meeting the rule any more opens or updates one
`decision-drift` issue. Only models a consumer calls are flagged (`CONSUMER_MODELS` in
`lib/decision_eval.py`: `clef:clef`, the weekly paper gate's model and the issue-triage shadow
default in `qte77/gha-issue-triage` v0.7.2). A one-step `hi` move, and any finding on another model, is listed under the run summary's
"Notes (not flagged)" and as a workflow warning, never in the issue (plan 0020 row N132, after `#1210`
flagged three one-step moves on models nothing uses). Brier is shown but not flagged. The thresholds
are a starting point: the baseline is a single run per model, so run-to-run noise isn't measured yet.
A rule that flags a one-step move seen two months running would need the previous run's notes, which
nothing stores yet. Move the
baseline only on purpose (a model or `decide()` bump, a gold-set change), in the same PR.
