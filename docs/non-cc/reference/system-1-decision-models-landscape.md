---
title: System-1 Decision Models Landscape
purpose: "Jev-style typed decision models (one forward pass, no free text) for agent routing and guardrails: use cases, the October 2026 vendor models and a third-party benchmark."
created: 2026-09-30
updated: 2026-12-17
status: assess
---

## What It Is

TypeSafe's Jev popularized the **system-one decision model**: instead of a full LLM call that
generates prose an application then parses back into a branch, a system-one model answers a
*typed* question — yes/no (`noul`), multiple-choice (`choice`), or a rating (`score`) — over a
short state (a ticket, a diff, a page) in a single forward pass, returning a calibrated
probability and nothing else. There is no free text, so there is nothing to hallucinate, and the
call is far cheaper and faster than a reasoning-model round trip. Jev itself is TypeSafe's hosted
model ([docs.typesafe.ai][typesafe]); its API, pricing and a measured pre-CI review-gate pilot
are analyzed in [jev-analysis.md](../infrastructure/jev-analysis.md).

September 2026 saw a wave of open-weight, research, and independent projects that reproduce or
build on Jev's interface (now in [open-decision-models-landscape.md](open-decision-models-landscape.md)), tracked as [issue #517][issue-517] / plan row J3.
Classifier-style guardrails already covered in this corpus — Llama Guard, ShieldGemma,
Bespoke-MiniCheck — are cross-referenced rather than repeated; see
[agent-frameworks-infrastructure-landscape.md §8 Output Validation][frameworks-8].

Every score below follows the [agent substrate rubric][rubric]; licenses are confirmed against
each repository's own `LICENSE` file, not GitHub's license-detection metadata alone.

Whether an act/abstain decision can be trusted is a calibration question; for the Brier-score metric and why stated confidence and committed action can diverge, see [agent-evaluation-metrics-landscape.md § Verbalized Confidence Calibration](../../sdlc-lcm/agent-evaluation-metrics-landscape.md#verbalized-confidence-calibration-brier).

## Use cases

Where this corpus finds a system-1 decision model actually wired into an agent loop, by use
case — each bullet sourced to the tool's own README, docs, or paper where noted `(documented)`
or `(shipped)`, or to an existing, already-verified corpus analysis of one. Jev's own docs
(re-fetched 2026-10-09) stay mostly generic about downstream use — except for confidence-gated
action (§6 below), which [docs.typesafe.ai/confidence][typesafe-confidence] documents directly.
Fastino's [GLiNER2.5-Decide announcement][gliner-blog] independently names several of these use
cases under its own bolded labels, quoted verbatim per use case.

### 1. Model routing

**Decision shape**: a discrete choice among destinations/models, with a probability and
confidence per choice.

- [GLiNER2.5-Decide][gliner-blog] (documented) — its own "Model routing" bullet: "Route requests
  by destination, complexity, or escalation level and return the selected route with
  probabilities and confidence scores."
- [OpenAI Decisions API][openai-decisions-guide] (documented) — its own guide names the use case:
  "Use those answers to classify content, route requests, and prioritize work in your
  application." Its own worked example, "Route a customer complaint," asks one `choice` question
  ("Which department should handle this complaint?") over four options
  (`billing`/`technical`/`shipping`/`other`) — routing to a department, the same shape already
  noted below for RuVector, not a worked example of choosing between LLMs.
- [Perplexity Decisions API][pplx-ticket-triage] (documented) — its own ticket-triage cookbook
  feeds three questions (a `noul`, a seven-option `choice`, and a `score`) per support ticket into
  threshold logic that sorts tickets into `escalate`/`review`/`queue`/`auto_reply`/`close`; only
  `escalate` tickets are then handed to a *second*, more capable system (the Agent API) for an
  investigation plan — escalation-based routing to one fixed downstream system, the same pattern
  already described above for the Panhwar cascade, not a choice among several candidate models.
- [RouteLLM][routellm-home] (stale: 5,739 stars; last push 2024-08-10 (`gh api` 2026-11-26), widely
  adopted) and [Not Diamond][notdiamond-home] (shipped) — classifier-trained per-query routers, already cataloged in
  [llm-routers-gateways-landscape.md § Open / Self-Hostable Gateways][llm-routers-open] and
  [§ Hosted Aggregators][llm-routers-hosted]; cross-referenced here, not duplicated. Neither uses
  a `noul`/`choice`/`score` API.
- Practitioner report (self-reported, not independently verified) — Muhammad Waseem Panhwar's
  LinkedIn post of 2026-10-08 (plain text, LinkedIn blocks link checkers:
  `linkedin.com/posts/panhwerwaseem_i-just-put-a-web-crawler-inside-claude-share-7513930132773068801-9uVv`)
  describes Jev as the cheap first stage of a cascade: "crawler → jev asks 8 questions → grok 4.7
  reads only what changed → claude writes the fix → i approve". A nightly crawl of 1,860 pages
  (docs, changelogs and pricing of 37 tools) gets 8 typed questions per page ("did it change, yes
  or no. does it touch my setup, pick one. how urgent, score 1 to 10"); the author reports
  "14,880 decisions, done in 11.2 seconds for $0.29", with "1,791 pages ... dropped by code, no
  model call at all. 55 go to grok 4.7. 11 reach claude. 3 come to me". This is routing by
  escalation rather than by model choice: Jev's answers decide whether a costlier model sees the
  page at all, and a human still approves "anything that touches my keys or my money" (§6).
- **Gap, open only for a measured example** (updated 2026-12-16; vendor check from 2026-10-09): `docs.typesafe.ai`'s home, `/api`, and
  `/models` pages name no use case that selects *between other LLMs*; the only "routing" sentence
  found is in `/models` § Language support ("pay close attention to Confidence when routing"
  non-English content), a caution about Jev's own accuracy, not model selection. The corpus
  entries above for Laya, kev, CLM, and RuVector likewise describe no router-to-other-LLMs use.
  Two major vendors now name "routing" as a use case for their own Jev-style APIs — OpenAI's guide
  and Perplexity's cookbook, both above — but both worked examples route to a fixed internal label
  set (a department, or an escalate/review/queue/auto_reply/close bucket), not to a choice among
  several candidate models. No decision-model *vendor* checked in this corpus ships a worked example
  of selecting which model should answer a request; one community project does (jev-router, next
  bullet). The nearest vendor matches in this doc are narrower still: Laya's `Router` class picks among Laya's
  *own* three checkpoints (not other LLMs), and RuVector's decision layer classifies support
  tickets into a fixed department label set (77.3–84.0% accuracy) rather than routing between
  models. A third vendor, Microsoft, now *names* the exact pattern, without a worked example
  either: its own Learn how-to for Decision-1 (below) lists "Model, tool, or agent selection: Choose the
  component that should handle a request" as a common use case, and its Command Line launch blog
  suggests, under "Consider trying out the following" (not a worked example), "Model routing:
  Evaluate an incoming request and select the best model for the task based on quality, cost, and
  latency requirements." The gap narrows again — a third vendor naming model-selection by name —
  but stays open for a vendor's worked example.
- [jev-router][jev-router] (gargpratyush; shipped, read 2026-12-16) is the first worked example found: one Jev
  call per user turn picks the model for Claude Code or Codex. Its rules are the useful part. An explicit
  request wins, low confidence never downgrades, and a large conversation refuses a downgrade that would waste
  more prompt cache than it saves. It publishes no savings figure, its last commit is from 2026-09-19, and each
  prompt goes to TypeSafe. The gap that remains is a *measured* example.

### 2. Guardrails (block / grant)

**Decision shape**: a binary accept/reject (`noul`), or a hazard-category `choice`.

- [GLiNER2.5-Decide][gliner-blog] (documented) — its own "Guardrails" bullet: "Evaluate safety,
  harm type, and escalation together, extracting harmful spans verbatim. Apply constraints when
  combinations of answers would be contradictory."
- Established safety classifiers and policy engines (shipped) — Llama Guard, ShieldGemma,
  Guardrails AI, NeMo Guardrails, LLM Guard; see
  [agent-frameworks-infrastructure-landscape.md § Guardrails / policy][guardrails-policy].
- [abide][abide-home] (shipped) — asks Jev one typed question per AGENTS.md rule on every edit
  or turn and has the agent repair the break in the same turn.
- Jev's own pre-CI pilot (observed) — [jev-analysis.md § Measured: Pre-CI Code-Change Gate][jev-pilot]:
  caught 76% of flawed changes at a 3.4% false-positive rate (2 of 59) on the repos it was tuned
  on, but a fixed threshold wrongly flagged 23% of clean changes on a held-out codebase.
- [pi-warden][pi-warden] (DevMortimer; shipped, MIT, v2.21.4 on 2026-12-15, read 2026-12-16) puts a fixed floor
  under the model. Plain code blocks destructive commands, tracks untrusted input and masks secrets, with no key
  and no model call. A decision model is an optional second layer, hosted Jev or a local one, and only that
  layer fails open. It runs in the Pi coding agent and as hooks in Claude Code and Codex.
  - **Benefit:** an outage costs the judgement calls, not the protection.
  - **Evidence, all self-reported:** no destructive command got through in 167,210 tool calls over 30 days. The
    rules check, at its default 0.7 confidence cutoff, caught 62 of 68 violations, with 2 false alarms in 71
    clean cases. Its own pre-registered A/B run
    did not show the halving of rule violations it was built to detect, and guarded runs then cost 1.3–2x as
    much, before later changes meant to cut that.
- **Failure mode**: fail open, not closed. Abide's own README documents no fallback behavior for
  an outage or missing key (re-checked 2026-10-09; the fail-open risk is this corpus's own
  analysis in [CC-community-tooling-landscape.md § abide][abide-home], not an abide-stated
  guarantee); Jev's own design guidance is to [run it non-blocking][jev-wrong]
  (jev-analysis.md § Build for When It's Wrong).

### 3. Tool-call gating

**Decision shape**: a `choice` among a fixed action/tool vocabulary (what GLiNER2.5-Decide and
jev-ultrafast document), distinct from an allow/deny verdict on an already-formed call (what
Perplexity's action-gate cookbook below documents).

- [jev-ultrafast][jevultrafast-home] (shipped) — each step asks Jev to pick an operation
  (`CLICK`, `TYPE_TEXT`, `SELECT`, `SCROLL_UP`, `SCROLL_DOWN`, `WAIT`, `DONE`, `BLOCKED`) and a
  target, replacing per-step LLM reasoning with one typed decision. Its own hedge: "three repeats
  of one task on one browser profile, not a general reliability benchmark."
- [typesafe-computer-use][tcu-home] (shipped) — a macOS (Windows "experimental") computer-use
  agent, nicknamed "jev" by its own README, that drives the real mouse and keyboard toward a
  plain-English goal. Per its own design principle, "the classifier picks, code decides facts,
  and the writer only writes free text": each step feeds OCR of the frontmost window, the
  accessibility tree, and code-computed facts (date deltas, the focused field, repeated-label
  rows, actions already tried) to the real, hosted TypeSafe Jev model, which answers three
  `Choice` questions — action kind, item, site — before a separate writer model (Anthropic by
  default, swappable to any OpenAI-compatible endpoint) produces free text for a field or the
  final answer and "never picks an action." Its own cost/latency table — "measured on the same
  screenshot and goal, one decision each," a single maintainer's single-task measurement (the
  repo's sole `LICENSE` copyright holder is its author, Aaron Levin) rather than an independently
  reproduced benchmark — reports $0.0002 vs. $0.032 per decision against "Claude Opus 5, bare
  screenshot" (155x cheaper) and 0.13–0.38s vs. 5.2s model latency (14x–40x faster). README's own
  hedge: "Beta. This is under heavy development. Expect rough edges... It drives your real mouse
  and keyboard, so start with a dry run."
- [GLiNER2.5-Decide][gliner-blog] (documented) — its own "Tool calling" and "Browser and computer
  use" bullets: "Select from a permitted set of tools and capture arguments from the request as
  structured records" and "Evaluate the current state to select the next action. Represent the
  action, target, and parameters as a structured record."
- [Perplexity Decisions API][pplx-action-gate] (documented) — Perplexity, not a Jev-family clone,
  is the first entry in this corpus to document this gap's exact pattern for *any* Jev-style
  (`noul`/`choice`/`score`) model: an agent proposes a function call (its example is
  `schedule_payment`), `pplx-decider-v1.1-27b` scores three `noul` questions about it (policy
  compliance, record match, reversibility), and application code applies ordered thresholds to
  allow, ask a human, or block. Per the cookbook: "Only your code allows, asks about, or blocks
  anything." It hedges its own thresholds as "starting points, not validated production values."
- [Perplexity Decisions API][pplx-browser-agent] (documented) — its own browser-agent cookbook
  documents the *pick-next-action* shape instead (alongside jev-ultrafast and GLiNER2.5-Decide
  above): six questions (`noul`/`choice`/`score`) per step choose click/dismiss/scroll/stop; "the
  model never clicks anything," and ordered thresholds in application code turn probabilities into
  the action. Its own measurement: "Our runs took 16 to 22 seconds, most of it page loads and the
  1.5 second pause per decision" over a 5-step run.
- [JevSpawn (arXiv:2610.00437)][jevspawn-paper] (documented — a research paper, code released) —
  relaxes this section's own premise that the action vocabulary is "a fixed action/tool
  vocabulary": per its abstract, Jev-style models "offer fast probabilistic predictions over
  finite fields, but require those fields to be specified in advance," so JevSpawn instead infers
  a per-branch, compositional finite action space from natural-language task context rather than
  taking a developer-predefined one. See [open-decision-models-landscape.md § Paper: JevSpawn](open-decision-models-landscape.md#paper-jevspawn-fudan-sjtu-shanghai-innovation-institute) for the method, benchmarks, and
  its relationship to Jev (which it extends conceptually, not a dependency it runs on by default).
- OpenAI's DevDay 2026 recap (announced, not documented in its own technical guide) — only the
  recap names a fourth use case: "get back answers they can use to classify content, route
  requests, or choose an agent's next action." No worked example of choosing a next action appears
  in the Decisions API guide itself, so treat this as an announced, not yet documented, use case.
- **Gap, now partly filled**: this Gap originally found no *Jev-family* model's own docs (Jev
  itself, plus its open-weight/independent clones: Laya, kev, CLM, RuVector, GLiNER2.5-Decide,
  JevK5, SemIf) describing a classic approve/deny gate on an already-formed tool call. As of
  2026-10-09, Perplexity's action-gate cookbook above is the first first-party documentation of
  that exact pattern for a Jev-style (`noul`/`choice`/`score`) model — but it's Perplexity's own
  cookbook, not a Jev-family model's docs, so the gap for the Jev-family proper is unchanged.
  Every other entry in this section, Jev-family and vendor alike, still mostly picks *which*
  action to take rather than gating one already formed (jev-ultrafast, typesafe-computer-use,
  GLiNER2.5-Decide, Perplexity's own browser-agent cookbook, OpenAI's announced-only "next
  action") — a related but
  distinct decision shape from Perplexity's action-gate pattern. Microsoft's catalog
  page for Decision-1 (below) names the approve/deny pattern too — "Agent guardrails: Evaluate
  proposed agent actions or tool calls before an integrating application permits execution" — but,
  like OpenAI's announced-only mention, ships no worked example to match Perplexity's cookbook; the
  Jev-family-proper gap is still unchanged.

### 4. Reranking (by query, by probability)

**Decision shape**: sort candidates by a returned score or probability.

- Dedicated cross-encoder rerankers (shipped) — Cohere Rerank, bge-reranker-v2-m3, Qwen3-Reranker,
  FlashRank, rerankers, Voyage/ZeroEntropy/Contextual/Jina; see
  [agent-frameworks-infrastructure-landscape.md § Rerankers][rerankers]. None use the typed
  `noul`/`choice`/`score` interface this page tracks.
- [jevgrep][jevgrep-home] (shipped) — the closest system-1-family match: its README states it
  uses Jev "to judge relevance across folders, files, and declarations," ranking results by that
  judgment rather than running a dedicated cross-encoder.
- [GLiNER2.5-Decide][gliner-blog] (documented) — its "Context pruning" bullet is the nearest
  related capability, but is not reranking: "Decide which information in the context is relevant
  and return the exact character spans associated with that decision" marks relevance within one
  context rather than sorting a candidate list.
- [Cloudflare Clef][clef-blog] (self-reported, narrows but doesn't close this gap) — the launch
  blog's own 10-benchmark table reports nDCG@10 on two retrieval-ranking benchmarks: ToolRet (Clef
  69.19, Clef-flash 66.43, vs. Jev 65.28) and BRIGHT (Clef 45.91, Clef-flash 39.26, vs. Jev 47.52,
  a Jev win) — the first Jev-style model in this doc measured on a ranking metric. A benchmark
  score is not a worked example of sorting a retrieved candidate list in an application, so this
  narrows the gap on evidence, not on use; see § Cloudflare Clef below.
- **Gap, narrowed but not closed**: re-checked 2026-10-11 — neither Jev's docs nor Fastino's
  announcement names query-document reranking, and Clef's own nDCG@10 numbers above are a
  benchmark score, not a worked example; no model in this landscape ships a worked example of
  sorting retrieved candidates by probability. Microsoft names a related capability for
  Decision-1 (below) without a worked example either: the catalog's "Search and document
  relevance: Judge whether search results or documents are relevant to a supplied question or
  task" and the Learn how-to's "Ranking and prioritization: Order incidents, leads, search
  results, or review queues by an application-defined scale." **Failure mode**: not measured by
  any system-1 model here beyond Clef's own nDCG@10 figures above; see the Rerankers entries
  above for cross-encoder latency/calibration trade-offs instead.

### 5. LLM output evals and scores (judge)

**Decision shape**: a `score`/`choice` probability over a rubric, or an accept/escalate verdict on
another model's output.

- [GLiNER2.5-Decide][gliner-blog] (documented) — its own "LLM-as-a-judge" bullet: "Express rubric
  criteria as categorical or ordinal questions and return selected values with probability
  distributions and confidence scores."
- [Perplexity Decisions API][pplx-answer-gate] (documented, hedged by the source itself) — its own
  citation-accuracy cookbook scores whether cited passages support each sentence of another
  model's generated answer, using one `checkable` `noul` question plus a `supports_N`/
  `contradicts_N` `noul` pair per cited passage; fixed probability cutoffs then label each
  sentence `supported`/`weak`/`contradicted`/`unsupported`/`uncited`/`not_checkable`.
  The page itself never uses the term "LLM-as-a-judge," and states plainly: "Each probability is
  the model's estimate of how well the snippets you sent support the sentence" and this "is not
  proof that the sentence is true" — a grounding check on another model's output, not a rubric
  verdict on its quality.
- [JevEval (DeepEval)][jeveval-blog] (documented, no benchmarks given) — a DeepEval metric that
  separates roles: "You define the logic, Jev makes the decisions, and DeepEval calculates the
  score." Three typed question kinds (Noul/Score/Choice) compose into a rubric score by
  fixed math, not a model-generated verdict — "the equation is fixed, inspectable, and the same on
  every run" — with a `ConversationalJevEval` variant applying the same pattern to multi-turn
  transcripts. The post's own framing: "language tasks should stay with language models, while
  bounded decisions should go to a model built to decide." It gives no accuracy numbers or
  comparison to free-text judges; its only worked example is a single tool-faithfulness metric.
- Free-text LLM-as-a-judge metrics (documented) — G-Eval, TRUE, and others; see
  [agent-evaluation-metrics-landscape.md § LLM-as-a-Judge Quality Assessment][judge-metrics].
  These score generated prose, not a typed decision.

### 6. Confidence gate (act / confirm / human-in-the-loop escalation)

**Decision shape**: a confidence/probability threshold splits the outcome into act, confirm, or
escalate-to-human.

- Jev itself (documented) — [docs.typesafe.ai/confidence][typesafe-confidence] (re-fetched
  2026-10-09) names this pattern directly as "Three paths for using confidence in your code":
  **High confidence** — "Act automatically. The model has a clear read and you can proceed
  without human involvement." **Medium confidence** — "you might ask the user to confirm, flag
  for review, or gather more information before acting." **Low confidence** — "Do not act. Route
  to a human, request clarification, or fall back to a different system." A worked code example
  calls `route_to_human(user_message)` below a 0.5 threshold.
- [kev][kev] (shipped) — its own README reports a per-size Brier-score table ("Brier: New
  Sources") against held-out data, the calibration evidence a confidence gate needs; see
  [agent-evaluation-metrics-landscape.md § Verbalized Confidence Calibration (Brier)][brier] for
  what the score means and why it can diverge from the act/abstain decision itself ("Calibrated
  Enough to Know, Not Calibrated to Act" — Aggarwal, arXiv:2608.27167).
- [jev-voice-browser][jev-voice] (moritzkremb; shipped, read 2026-12-16) adds another outcome, **wait**. While
  the user is still speaking, each partial transcript gets a typed question, "is the command complete?", and
  the code goes on only above 0.6, after 900 ms of silence or on the recogniser's final result, and then
  applies its other gates. The benefit is
  acting early on streamed input without acting on half a command. The only tests it reports are its own.
- **Failure mode**: treat an uncertain or blocked signal as its own outcome, never as a verdict —
  see [jev-analysis.md § Build for When It's Wrong][jev-wrong].

## October 2026: major vendors ship Jev-style decision models

Trigger: a 2026-10-08 LinkedIn post by Maziyar Panahi (self-reported, not independently
verified — plain text, LinkedIn blocks link checkers:
`linkedin.com/posts/maziyarpanahi_someone-just-open-sourced-a-better-jev-share-7513969858003439616-8dc6`),
headlined "Someone just open-sourced a better Jev," reported that OpenAI's GPT-6 Luna (via its
Decisions API) and Perplexity's pplx-decider v1.1 topped his leaderboard of 24 "Jev-style" models
scored on 669 clinical decisions across "triage, clinical notes, eligibility criteria and ICD-10
coding." (That OpenAI, Perplexity, Microsoft, and Cloudflare now *ship* their own Jev-style decision
APIs is this corpus's own conclusion from the first-party docs below, not Panahi's claim.
Cloudflare's Clef and Clef-flash launched 2026-10-01, a week *before* this post, and
Microsoft-Decision-1 launched 2026-10-09, one day *after* it; neither is named among the 24 models
on Panahi's board — but that board is unpublished (below), so this corpus cannot tell whether Clef
was scored and simply didn't place, or wasn't entered at all — see § Cloudflare Clef and
§ Microsoft-Decision-1 below.) Quoted verbatim: "pplx-decider
v1.1 (Perplexity): 643 of 669 right
(96.1%), the top score. All 669 decisions cost 1.7 cents through an API, less than any other model
on the board, and under Apache-2.0 a hospital can run it on its own servers." The same post:
"GPT-6 Luna (OpenAI), through its new Decisions API: 637 of 669, tied at #1, and the only top model
with zero severe misses"; "Mistral Large 4: 617 of 669, also zero severe misses, and the best
triage score on the board (238 of 240)"; and "Jev 1.13, at 345 ms a decision" (Jev 1.14.0 is the newest version listed at docs.typesafe.ai/models on 2026-11-26). Mistral Large 4
appears on the post only as a scored entrant on the leaderboard, not as a vendor shipping its own
Jev-style decision API — this corpus found no first-party Mistral page describing one, so it gets
no section here.

**The leaderboard does not appear to be publicly published.** The post itself links only to the
`perplexity-ai/pplx-decider-v1.1-27b` model card, not to a scoreboard page, and names no host for
the "board" the author says he ranked 24 models on. Checked 2026-10-09 (7 comments then; 40 on 2026-10-10, of which the 9 visible without
sign-in were read): the post's comments
contain no link to one either — one commenter asks for per-model cost/time stats and examples,
another asks whether severe misses cluster by task, and neither gets a reply in the thread; a
Hugging Face Spaces query scoped to the author
(`huggingface.co/api/spaces?author=MaziyarPanahi`, no search filter) returns his full list of 12
Spaces, none naming Jev, decisions, triage, or clinical; the first page of his Hugging Face
profile (huggingface.co/MaziyarPanahi, 2,817 models / 53 datasets / 20 collections — a subset, not
the full profile) surfaces no matching Space, dataset, or model either; his GitHub profile
(github.com/MaziyarPanahi, first page of 43 repositories) lists none; and two web searches for the
leaderboard and for "pplx-decider" with "669" found no independent page describing it. A 2026-10-10 sweep of his Hugging Face models and datasets by last
modified found two related uploads (the `ModernJEV-Decide-Preview` model and the
`AgentToolDecisions-180K` dataset), both about agent tool-routing, not clinical decisions, and
neither mentions 669 decisions or the models above. Two parts of the post do not check out on
their own terms: GPT-6 Luna's 637 is "tied at #1" with pplx-decider's 643, which the post calls
"the top score", and the tie rule is not given; and "costs 42% less per decision" than Jev does
not follow from the published per-token prices (pplx-decider [$0.02 per 1M input
tokens][pplx-pricing], Jev $0.042 per 1M per [docs.typesafe.ai/models][typesafe-models]), which
give 52% less at equal token counts. Because one miss zeroes every decision in a patient message,
"643 of 669 right" is a clustered score, not per-item accuracy. Treat every number quoted above as
the author's self-report, not an independently reproduced result.

**Distribution through GitHub Copilot (2026-12-12, public preview).** GitHub's changelog lists
`gpt-6-luna-decisions` and `microsoft-decision-1-1` among the decision models reachable from the
Copilot SDK and the `copilot` CLI ([changelog][gh-copilot-decisions], read 2026-12-14); details in
[github-copilot-cli-analysis.md](../agents/github-copilot-cli-analysis.md).

### OpenAI Decisions API (GPT-6 Luna)

**First-party**: [Decisions API guide][openai-decisions-guide] · [API reference —
`decisions.create`][openai-decisions-ref] · [DevDay 2026 recap][openai-devday] · [API
changelog][openai-changelog]

A dedicated `POST /v1/decisions` endpoint (documented) that "evaluates text, images, or both and
returns typed answers... about 10x faster than the Responses API" — OpenAI's own equivalent of
Jev's typed-decision interface, built on a single supported model, `gpt-6-luna`. A request sets
`model`, `input` (a text string, or messages mixing text and inline base64 images — **not**
`evidence`), and `questions` (each with a `type` of `predicate`, `choice`, or `score`, a unique
`name`, `instructions`, and, for `choice`/`score`, a `choices`/ordered-`levels` list); the response
returns one `answers[]` entry per question — a `probability` for `predicate`; a `choice` plus
`probabilities` and `confidence` for `choice`; a probability-weighted `score` plus `confidence`
for `score` — plus `usage.input_tokens` (verified against the worked request/response example on
the API reference page, 2026-10-09). A fourth outcome, `refusal`, is handled explicitly in the
guide's own SDK code samples (not shown on the reference page itself).

**Status — three first-party pages, three different words, within 72 hours**: the
[Decisions API guide][openai-decisions-guide] (checked 2026-10-09) states: "The Decisions API is
in public beta, and we expect to GA in the coming weeks." (As of 2026-11-26 the guide says "The Decisions API is now generally available.") The [API changelog][openai-changelog]'s
Oct 6, 2026 entry agrees on the stage: "Released the Decisions API in beta with `gpt-6-luna`." The
[DevDay 2026 recap][openai-devday] (dated Oct 6–7, 2026 — the page carries both timestamps) uses
different wording for the same release: "Available in limited preview today with a broad release
planned in the coming days."

**Stated use cases (documented, guide)**: "Use those answers to classify content, route requests,
and prioritize work in your application." The guide's own worked example, "Route a customer
complaint," asks one `choice` question over four department options
(`billing`/`technical`/`shipping`/`other`) — see § Use cases → Model routing above for why this
does not close that section's gap. Its "Score against a rubric" section documents the `score`
type generically; its own worked example scores package-damage and ticket-urgency levels, not
another model's generated output, so this corpus does not count it toward the judge use case
either.

**Stated use case (announced, DevDay recap only)**: "get back answers they can use to classify
content, route requests, or choose an agent's next action." This phrase appears only in the DevDay
recap, not in the technical guide, and no worked example of it is shown in either page — see
§ Use cases → Tool-call gating above.

**Pricing (documented)**: "input costs $0.10 per 1M tokens. You pay only for input tokens: there
are no cache-read, cache-write, or output-token charges" (guide, checked 2026-10-09). As of 2026-11-26 the guide says the API is generally available, uncached input is still $0.10 per 1M tokens, output tokens are not charged, but cache hits are discounted and cache writes are charged (so the quoted no-cache-charges sentence is superseded). Regional
processing premiums and long-context multipliers can apply; the Decisions API supports Zero Data
Retention and HIPAA use for eligible customers, with data residency in the US and EEA/Switzerland.

**Leaderboard placement (self-reported, not independently verified)**: see § October 2026 above —
Panahi's post reports GPT-6 Luna, through the Decisions API, scoring "637 of 669... tied at #1,
and the only top model with zero severe misses" on the unpublished 669-decision clinical
benchmark.

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it
could change an open cell in the rubric's evidence census. This entry doesn't, so none is added
here.

### Perplexity pplx-decider

**First-party**: [Hugging Face model card (v1.1)][pplx-decider-hf] · [HF API model
metadata][pplx-decider-api] · [Decisions API quickstart][pplx-quickstart] · [Decisions API
pricing][pplx-pricing] · [API changelog][pplx-changelog] · [Decision Index Space][decision-index-space]

Perplexity ships `pplx-decider` two ways: as an Apache-2.0, open-weight checkpoint on Hugging Face
you can self-host, and as a hosted model behind Perplexity's own "Decisions API" — the same model
family under one name, reachable at `POST https://api.perplexity.ai/v1/decisions`. The hosted API
uses Jev's own type vocabulary verbatim: `noul`, `choice`, `score` (OpenAI's API, above, renames
the binary type `predicate` instead) — the closest naming match to Jev of any hosted entry in this
landscape (the open-weight card's own Markdown only shows `choice` in a usage snippet; its text
doesn't use the word `noul`). The hosted request shape, per the [quickstart][pplx-quickstart]
(checked 2026-10-09): `model`,
`state` (text, JSON, or images — up to 262,144 input tokens, 1–128 questions per request), and
`questions`, each a `noul` (yes/no), `choice` (1–255 named options), or `score` (2–10 ordered
levels). The open-weight card describes the same architecture from the other side: a
`Qwen/Qwen3.8-27B` base fine-tuned into the "native decision-checkpoint layout" — the stock
`Qwen3_5Model` backbone plus a separate `readout.safetensors` file, a BF16 `[255, 5120]` decision
head rather than a full-vocabulary `lm_head` — 26B parameters in BF16; `DecisionModel.predict`
applies a saved calibration temperature and returns probabilities over the candidate answers
(verified against the model card and the HF API's `siblings` file list, 2026-10-09).

**Pricing (documented) — a price cut, not a conflict**: the [pricing page][pplx-pricing] (checked
2026-10-09) lists both `pplx-decider-v1.1-27b` and `pplx-decider-v1-27b` at $0.02 per 1M input
tokens, free output, no per-request fee. The [changelog][pplx-changelog] explains why both read
the same: the "New: Decisions API" entry originally priced `pplx-decider-v1-27b` at "$0.04 per
million tokens," and the later "pplx-decider-v1.1-27b replaces v1" entry states "Input now costs
$0.02 per million tokens, down from $0.04," with "requests that still use the older v1 name" kept
working "at the same $0.02 rate." Neither changelog entry uses the words beta, preview, or GA, so
this corpus found no first-party release-stage label for Perplexity's Decisions API (contrast
OpenAI's explicit "public beta," above). As of 2026-11-26 the pricing page lists `pplx-decider-v1.3` ($0.02) and `pplx-decider-flash-v1.3` ($0.01), with v1.2 and flash v1.2 at the same prices, all per 1M input tokens with free output; `pplx-decider-v1.1-27b` is a legacy alias of `pplx-decider-v1-27b` ($0.02), and web grounding adds $0.001 per search and $0.0005 per successful URL fetch.

**Benchmark (documented; reconciled 2026-10-10)**: the v1.1 card reports its own "Decision Index"
score — 61.56 overall against Jev's 57.9 (v1 scored 56.4), "now outperforms Jev by more than 3.5
points." Per category, v1.1 trails Jev on Knowledge (48.18 vs. 51.4) and leads on Language (69.45
vs. 62.0), Retrieval (61.26 vs. 55.4), Tools (78.88 vs. 75.1, though v1 scored higher at 79.3), and
Arts (44.66 vs. 37.7). The card links the [Decision Index Space][decision-index-space]
(`multimodalart/jev-decision-index`), which describes itself as "Unofficial and
community-maintained; not affiliated with TypeSafe AI". The card's figures are the board's
**edition 0.2.1** numbers: applying that edition's published area weights
([`data/methodology-v0.2.1.json`][decision-index-methodology]: knowledge 0.2585, language 0.2585,
retrieval 0.2002, tools 0.1828, arts 0.10) to the card's own category scores gives 61.557 for v1.1
and 57.903 for Jev, and Jev's and v1's category scores match
[`data/index-v0.2.1.json`][decision-index-v021] (generated 2026-09-28) to two decimals; v1.1 has no
entry in that edition. The board moved to edition 0.3 on 2026-10-06, a day after the card's
release commit. Its current [`data/index.json`][decision-index-current] reports two different
overall numbers: `public_skill` (v1.1 62.25, Jev 57.96), the public-benchmark figure comparable
to the card, and `balanced_skill` (v1.1 62.75), which also blends in the private tests ("50% private
tests of the same skills," "30% private tasks from new domains") and is not comparable to the
card. The card and the board are consistent; the gap between 61.56 and 62.25 comes from category
scores moving between editions. Checked against the Space at commit `f4ecd9f7`, 2026-10-10.

**Access — resolving the card's own wording (documented + observed, corrects the card)**: the
card's usage section states a reader needs "authenticated Hugging Face access to this private
repository." This is inconsistent with the repository's live state: the Hugging Face API
([`huggingface.co/api/models/perplexity-ai/pplx-decider-v1.1-27b`][pplx-decider-api], checked
2026-10-09) reports `"gated": false`, `"private": false`, 1,072 downloads, and lists all 11
safetensors shards, `LICENSE`/`NOTICE`, and the full training source tree as downloadable
`siblings`. A web search also surfaced an OpenRouter listing page for the same checkpoint
(`openrouter.ai/perplexity/pplx-decider-v1.1-27b`) — unverified here, since a direct fetch of that
URL 404'd on 2026-10-09; not relied on for this claim. The card's "private repository" sentence
reads as stale
wording from an earlier internal release, not the current access state; the weights are public
and downloadable without authentication. Separately, the model page's "isn't deployed by any
Inference Provider" banner is Hugging Face's own standard widget placeholder for any model without
a configured serving partner — platform UI text, not a Perplexity statement; it does not appear
anywhere in the card's own raw Markdown.

**Documented use cases (hosted API cookbooks)**: Perplexity's own cookbook pages apply
`pplx-decider` to patterns already tracked by this doc's § Use cases — ticket triage (routing,
above), gating an agent's proposed function call before it runs (tool-call gating, above),
driving a browser step by step (tool-call gating, above), and scoring whether cited passages
support a generated sentence (judge, above) — each cross-referenced from its matching use case
rather than repeated here.

**Leaderboard placement (self-reported, not independently verified)**: see § October 2026 above —
Panahi's post reports: "pplx-decider v1.1 (Perplexity): 643 of 669 right (96.1%), the top score.
All 669 decisions cost 1.7 cents through an API, less than any other model on the board, and under
Apache-2.0 a hospital can run it on its own servers."

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it
could change an open cell in the rubric's evidence census. This entry doesn't, so none is added
here.

### Microsoft-Decision-1 (Microsoft Foundry)

**First-party**: [Microsoft Tech Community launch blog][msft-decision1-blog] · [Microsoft Foundry
model catalog][msft-decision1-catalog] · [Microsoft Command Line blog][msft-decision1-cmdline] ·
[Microsoft Learn how-to][msft-decision1-learn]

For Foundry as an agent platform around this model, see
[microsoft-agent-stack-analysis.md § Foundry as an agent platform](../agents/microsoft-agent-stack-analysis.md#foundry-as-an-agent-platform).

Released 2026-10-09 — one day after Panahi's leaderboard post above, so it is not among the 24
models that post scored, and gets no leaderboard-placement paragraph here. Per the
[Foundry catalog][msft-decision1-catalog] (checked 2026-10-10): "Microsoft-Decision-1 is a
decision-scoring model: given a situation and a question with a fixed set of answer options, it
returns a calibrated probability for each option instead of generated text." It uses Jev's own
type vocabulary verbatim — `noul`, `choice`, `score` — per the [Learn how-to][msft-decision1-learn]'s
own table: a `noul` question returns "a probability from 0 through 1"; a `choice` question returns
"one selected option and the probability for each option"; a `score` question returns "a value on
an ordered scale and the probability for each level," where "the returned score is the
probability-weighted average of the level indexes." The wire shape (verified against the how-to's
worked `curl` example and the launch blog's Python sample, both identical): `POST
<foundry-resource-endpoint>/providers/microsoft/v1/systemone`, body `{"model": <deployment-name>,
"state": <text-or-JSON>, "questions": {<name>: {"type": "noul"|"choice"|"score", "instructions":
…, "criteria": …}}}`, response `{"answers": {<name>: {"type": …, …}}}` — the path literally ends
`/v1/systemone`, the same path Laya's self-hosted server exposes (above). Catalog capabilities
include "Explicit abstention: Supports options such as 'cannot tell' when the supplied evidence is
insufficient" and a 32,768-token context window ("Single-pass scoring... over inputs of up to 32K
tokens").

**Status — three first-party statements, two different stages, the OpenAI pattern again**:
Microsoft's own
[Tech Community launch blog][msft-decision1-blog] (2026-10-09, byline Saumil-Shrivastava) states:
"Now available in public preview, Microsoft-Decision-1 is a decision model built on Qwen3.5-9B..."
The [Foundry catalog page][msft-decision1-catalog] for the same model disagrees, in both its
rendered badge and its own embedded page state: "Lifecycle Generally available (GA)" (rendered UI)
and `"lifecycle","Generally Available"` (the page's own JSON) as read on 2026-10-10; a 2026-11-26 re-read of the client-rendered page showed lifecycle Preview (unverified). The catalog's License tab, however,
still points at Azure's generic preview terms: `licenseDescription`: "Use of this Azure Direct
Model is subject to supplemental Terms of Use for Microsoft Azure"
(`azure.microsoft.com/.../support/legal/preview-supplemental-terms/`) — not resolved here, quoted
as found on both pages.

**Base model and license (documented)**: "It is built on Alibaba's open-weight Qwen3.5-9B and
post-trained by Microsoft" (catalog) — confirmed independently by the
[Command Line blog][msft-decision1-cmdline]'s own words: "we post trained Qwen3.5-9B for fast,
single-pass decision scoring and will soon rebase it on other models, including Microsoft AI (MAI)
and OpenAI." Training data: "publicly available datasets subject to Microsoft's Open Data process,
plus synthetic data created by the team" (catalog), whose own `trainingDataDate` field reads
"October 2026" — the same month as the launch, quoted as given rather than interpreted. Like
OpenAI's Decisions API above — and unlike Perplexity's open-weight `pplx-decider` checkpoint —
Microsoft-Decision-1 has no released weights to check a `LICENSE` file against: none of the four
first-party pages above links or names a repository, and a Hugging Face API query scoped to the
`microsoft` org (`?author=microsoft&search=decision`) returns an empty list (checked 2026-10-10) —
hosted-only. The catalog's own license field reads `"license","custom"`; no open-source license
applies.

**Pricing (documented, two first-party pages agree, checked 2026-10-10)**: both the
[Tech Community blog][msft-decision1-blog]'s pricing table and the
[Command Line blog][msft-decision1-cmdline] state input costs "$0.042" per "1M" tokens with output
free ("Output tokens are free"), for both US and EU Datazone deployments (GlobalStandard's price
isn't shown on either page) — identical to Jev's own $0.042 per 1M per
[docs.typesafe.ai/models][typesafe-models], already cited above.

**Benchmark (self-reported, Microsoft's own numbers — including chart data the post's own prose
never states)**: the [Command Line blog][msft-decision1-cmdline]'s prose states Microsoft-Decision-1
"achieved the highest accuracy in our 36-benchmark comparison, spanning nearly 150,000 questions
across benchmarks kept blind from training," and was "the fastest measured: 2.5 times quicker than
H2O-Lightning-4B v1.1, the runner-up, and 35 times quicker than GPT-6 Sol" (P50). The post's own
interactive charts — rendered client-side from data embedded in the page, not shown in the prose;
decoded from the page's own embedded iframe payloads, 2026-10-10 — give the per-model numbers
behind that claim. Average accuracy over the 36 benchmarks: Microsoft-Decision-1 83.5%, Jev 1.13.0
82.3%, Quyet-1.0-Large 81.9% ("#1 on JevBench"), Surogate Rune 26B-A4B 79.7%, GPT-6 Luna Decisions
79.4%, deck-31B 77.8%, H2O-Lightning-4B 77.2%, Strands-Decider 2B 54.8% (footnoted "AWS · 23 of 36
benchmarks" — a partial run, not comparable; full entry at § Strands Decider (AWS / Strands Labs)
below). P50/P95 latency in ms: Microsoft-Decision-1 85/125,
H2O-Lightning-4B v1.1 210/—, Jev 1.13.0 240/—, GPT-6 Luna Decisions 300/—, Quyet-1.0-Large 380/—,
Surogate Rune 26B-A4B 380/—, deck-31B 400/—, GPT-6 Sol 3010/— (a latency reference only, not
ranked for accuracy). So the prose's "runner-up" is a *latency* ranking (H2O-Lightning-4B, at 210
ms); on accuracy, Jev is the closest competitor, 1.2 points behind. A fourth chart — calibration
score over the same 36 benchmarks — is the one number the prose never states, and it does not
favor Microsoft-Decision-1: Jev 1.13.0 ranks first at 93.7, Quyet-1.0-Large second at 93.1,
Microsoft-Decision-1 third at 92.2, ahead only of Surogate Rune (91.8), H2O-Lightning-4B (91.8),
GPT-6 Luna Decisions (89.9), and deck-31B (83.5). The post's own "Appendix: Models benchmarked"
names six of the seven comparison models by source link — all but Jev (Quyet-1.0-Large, Surogate
Rune 26B-A4B, GPT-6 Luna Decisions, deck-31B, H2O-Lightning-4B, Strands-Decider 2B) — even though
an editor's note on the same post states "This post was updated from the original to add
benchmarks for Jev on accuracy and calibration," and Jev's numbers do appear in the charts; the
appendix does not list Jev. Safety (documented): "We tested Microsoft-Decision-1 on
5,250 requests across 11 benchmarks, covering harmful content, jailbreak attempts, and prompt
injection, and found that the model successfully refused harmful behavior while retaining a high
degree of utility." Robustness (documented): "Microsoft-Decision-1 changes its decision on 1.3% of
perturbations on average with zero flips when option descriptions are paraphrased or when options
are reversed or shuffled," across eight paraphrase/reorder perturbations of the same request.

**Internal case study — two Microsoft posts, two different numbers for what reads as the same
study**: the [Tech Community blog][msft-decision1-blog] states "Xbox Research used
Microsoft-Decision-1 to categorize more than 10,000 pieces of open-ended feedback into
researcher-defined themes, reporting quality competitive with GPT-5 while running 80–100 times
faster." The [Command Line blog][msft-decision1-cmdline], describing what otherwise reads as the
same study (same "more than 10,000" feedback items, same "sort... into a fixed set of themes
established by researchers"), names a different comparator and multiplier: "competitive on quality
with GPT-6 Sol while running over 14 times faster and 200 times less expensive." Command Line's
own chart data (decoded, 2026-10-10) gives a per-game breakdown against GPT-6 Sol across three
datasets — Racing Title (753 reviews), First-Person Shooter (341 reviews), Studio Livestream (1,030
posts): mean ms per item 159/188/143 for Microsoft-Decision-1 vs. 2,800/2,600/2,600 for GPT-6 Sol
(14–18x faster), and $0.009/$0.005/$0.013 vs. $1.83/$1.03/$2.92 per run (roughly 212–223x cheaper)
— consistent with Command Line's own "14 times faster... 200 times less expensive," but neither
source gives a number reconciling with Tech Community's separately-stated 80–100x/GPT-5 figure;
the two posts simply name different comparator models for what appears to be one study. Neither
multiplier is independently verified here.

**Documented use cases, cross-referenced to the sections above**: the catalog lists capabilities
quoted verbatim: "AI and agent evaluation: Grades AI responses and proposed agent actions against
supplied criteria or rubrics" and "Groundedness evaluation: Assesses responses against evidence
provided in the input" (§5 Judge, above); "Agent guardrails: Evaluate proposed agent actions or
tool calls before an integrating application permits execution" (§3 Tool-call gating, above —
named, no worked example, the same gap this doc tracks for the Jev family); "Safety and guardrail
checks: Supports content-safety flagging and application-defined thresholds" (§2 Guardrails,
above); "Search and document relevance: Judge whether search results or documents are relevant to
a supplied question or task" (§4 Reranking, above — named, not a worked sort-by-probability
example); "Confidence-based automation: Automate high-confidence outcomes and escalate
low-confidence or ambiguous outcomes for additional review" (§6 Confidence gate, above). The
[Learn how-to][msft-decision1-learn]'s own "Common use cases" list separately names "Model, tool,
or agent selection: Choose the component that should handle a request" (§1 Model routing, above);
the [Command Line blog][msft-decision1-cmdline] states a more specific version of the same idea,
but only as a suggestion ("Consider trying out the following"), not a worked example: "Model
routing: Evaluate an incoming request and select the best model for the task based on quality,
cost, and latency requirements."

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it
could change an open cell in the rubric's evidence census. Microsoft-Decision-1 is hosted-only,
like OpenAI's and Perplexity's own APIs above, so this entry doesn't change that census; none is
added here.

### Cloudflare Clef (Workers AI)

**First-party**: [10-01 changelog][clef-changelog-1001] · [10-09 changelog][clef-changelog-1009] ·
[launch blog][clef-blog] · [Clef model page][clef-model-page] · [Clef-flash model
page][clef-flash-model-page] · [Workers AI pricing][workers-ai-pricing] · [HF model card —
Clef][clef-hf] · [HF model card — Clef-flash][clef-flash-hf]

Launched 2026-10-01 — a week before Panahi's leaderboard post above, and not among its 24 models
(see § October 2026 above). Cloudflare ships Clef two ways on its own infrastructure: as two
hosted Workers AI models, `@cf/cloudflare/clef` (27B) and `@cf/cloudflare/clef-flash` (9B), and as
open weights on Hugging Face. Per the launch blog, Clef "follows the System One API" — Jev's own
`noul`/`choice`/`score` question vocabulary verbatim — so "you can switch an existing Jev
integration to Clef by changing the endpoint and model." The Workers AI binding call is
`env.AI.run("@cf/cloudflare/clef", { model, state, questions })`; the REST equivalent is `POST
https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/cloudflare/clef` with a
bearer token. Both take the same body: `model` (`"clef"` or `"clef-flash"`), `state` (text or
structured data), `questions` (1–64 entries, each `noul`/`choice`/`score`), and an optional
`images` array (up to four PNG/JPEG/WebP images, billed as input tokens) — confirmed against both
model pages, 2026-10-11.

**Base model and license (documented)**: both HF cards (checked 2026-10-11) state "Released under
the Apache-2.0 license." Clef post-trains `Qwen/Qwen3.8-27B` (including its vision encoder) with a
small "joint schema head" transformer that scores every option of every question in one forward
pass; Clef-flash post-trains `Qwen/Qwen3.5-9B` the same way. Clef's 27B base is the same checkpoint
family as Perplexity's `pplx-decider-v1.1-27b` above — both cards independently name
`Qwen/Qwen3.8-27B` — two vendors converging on the same base model.

**Context, and a mid-month change (documented)**: at launch (10-01), both models carried a 64K
hosted context window — the launch blog states "our model has a 64k context window (compared to
Jev's 32k)." Jev's own docs give two numbers for the same model, though: "64k tokens per request;
32k tokens for `state` plus the longest question" ([docs.typesafe.ai/models][typesafe-models],
re-checked 2026-10-11) — the blog's comparison uses Jev's narrower, single-question figure, not
its per-request total. On 10-09, Cloudflare cut Clef-flash's *hosted* context to 24,576 tokens to
help fund the price cut below — "only 0.24% of requests exceed 24K input tokens" — while Clef
keeps its 65,536-token hosted window; Clef-flash's self-hosted Hugging Face weights are unchanged
and "support up to 256K tokens" per the 10-09 changelog (which states no corresponding self-hosted
figure for Clef). Both model pages (checked 2026-10-11) confirm the current hosted figures: Clef
65,536 tokens, Clef-flash 24,576 tokens.

**Pricing (documented, checked 2026-10-11; the pricing page is marked "Last updated Oct 9,
2026")**: `clef` $0.240, `clef-flash` $0.038, `clef-omni` (below) $0.150 — all per 1M input tokens,
with no output-token charge ("Clef models do not charge for output tokens," per the Clef-flash
model page). The 10-09 changelog states Clef-flash "now costs $0.038 per million input tokens,
down from $0.090, which makes it cheaper than Jev" — true against Jev's own $0.042/1M figure
already cited above for Microsoft-Decision-1, though the changelog itself never states Jev's
price. Clef's own $0.240 is roughly 5.7× Jev's rate; Cloudflare does not state what Clef cost
before 10-09, only that Clef-flash's price changed.

**Benchmarks (self-reported, mixed — not a clean sweep)**: the launch blog's own 10-benchmark
table has Clef and Clef-flash ahead of Jev on most rows shown (e.g. BFCL case-exact 98.47/98.76
vs. 95.75; BANKING77 macro-F1 94.20/90.93 vs. 79.74; home-appliance case-exact 82.95/97.73 vs.
52.27), but Jev leads two of the ten: When2Call accuracy (80.97 vs. 72.37/65.58) and BRIGHT
nDCG@10 (47.52 vs. 45.91/39.26 — see § Use cases → Reranking above). The model page's own summary:
"across 10 decision benchmarks, a Clef model scores highest on 7" — this corpus did not recount
that tally itself (the "other open decision models" in the comparison aren't named in the public
table). The HF cards run a wider comparison the blog's table omits — Cloudflare's own "Decision
Index" reproduction — and there Jev clearly leads on general-reasoning rows: GPQA Diamond 78.3 vs.
Clef's 48.0, MMLU-Pro 82.7 vs. 65.9, BBH 92.9 vs. 73.7. The blog separately claims Clef "is
currently the leader when evaluated against the Jev Decision Index," but both HF cards label this
same table "our internal run" (one card: "our internal run of the Decision Index 0.2.1 suite") —
a self-run reproduction, not a submission to the public [Decision Index Space][decision-index-space]
already cited above for Perplexity. A partial, non-exhaustive search of that Space's current
`index.json` (roughly 40% of its 1.6M-character file sampled across its length, 2026-10-11) found
no `clef` entry, consistent with "internal run," but the file was not checked exhaustively. A
*different*, independently-run benchmark — Artificial Analysis's unrelated "Decision Index," below
— does score Clef and Clef-Omni directly: on its version 2.1 (read 2026-12-17) both are below Jev 1.14
(60.3 and 57.8 vs. 66.2), as they were on version 1.0. See § Artificial Analysis
Decision Index below; this corpus did not check the two benchmarks for eval-set overlap, so this is
not treated as a reproduction or rebuttal of the "internal run" claim above, only a separately-run
benchmark with its own result.

On Typesafe's own four workflow evals, the blog reports Clef/Clef-flash beating Jev on three of
four: invoice processing (64.7/57.1 vs. 61.8), customer service (76.3/77.0 vs. 76.0), and security
incidents (62.9/61.7 vs. 61.7) — but trailing on agent trace observability (68.5/69.8 vs. 71.6).
Jev's own measured median latency on Cloudflare's bench, 524.1 ms, is a third first-party figure
for Jev's speed in this doc, alongside Panahi's 345 ms and Microsoft's 240 ms P50 above — three
vendors' own measurements, not reconciled here. Clef and Clef-flash measured 209.3 ms and 38.8 ms
median respectively against that same 524.1 ms Jev figure (Cloudflare's own "2.5x" and "13x
faster" claims); the same table places two other decision models already in this corpus ahead of
Clef-flash on raw median latency — Laya at 5.8 ms and Kev-9B at 51.4 ms — with the blog conceding
Clef beats "the decision models on latency except for Laya."

**clef-omni (documented, launched 2026-10-09)**: a third model, `@cf/cloudflare/clef-omni`, adds
audio (WAV/MP3) and video (MP4/WebM) input to Clef's text/image inputs, passed as base64 data URLs
in `audio`, `videos`, and `images` fields; "a video's soundtrack is aligned with its frames, so the
model can reason over what is seen and heard at the same time." It runs a 30B-parameter
mixture-of-experts backbone with 3B active parameters — no base-model name is given on either
first-party page. Confirmed public on Hugging Face
(`huggingface.co/api/models/Cloudflare/clef-omni`, checked 2026-10-11: `license: apache-2.0`,
`pipeline_tag: image-text-to-text`, full safetensors shards listed) — hosted *and* self-hostable,
unlike OpenAI's and Microsoft's APIs above. Measured latency: "text takes about 20 ms, image or
audio under 100 ms, and a 21-second video with sound about 300 ms." It leads the Clef family on
BANKING77 (94.8 macro-F1), CLINC150+OOS (97.7 macro-F1), and Amazon ESCI (57.8 macro-F1); priced at
$0.150 per 1M input tokens with a 64K-token hosted context window.

**Serving speedup via SGLang (documented, 2026-10-09)**: the same changelog reports Clef "now
returns decisions up to 2x faster" on Workers AI with unchanged model weights, crediting part of
the gain to moving serving to SGLang: "Clef support is coming to SGLang in version 0.5.22,"
linking a pull request this corpus confirmed merged (`sgl-project/sglang#42721`, checked via `gh
api`, 2026-10-11) — its own title, "[Model] Support Clef and Clef-Flash decision models on
/v1/systemone," serves Clef over the same wire path Laya's and Microsoft Foundry's servers already
expose in this doc (see [open-decision-models-landscape.md § Train your own](open-decision-models-landscape.md#train-your-own-unsloth-decision-model-training) for a fourth). Cloudflare's "0.5.22" version claim
was not separately checked against an SGLang release. Measured median-latency gains: 1.7× at ~800
tokens, 2.0× at ~3,400 tokens, 1.7× at ~16,000 tokens.

**RL fine-tuning design-partner service (announced)**: alongside the 10-01 launch, Cloudflare is
"offering a service to help customers fine-tune Clef to suit their workloads with our hands-on FDE
team," with a later self-serve platform planned; interested customers can sign up as design
partners via an interest-form link on the blog (not reproduced here).

**Observed on this repo's gold sets (Clef 2026-11-10, Jev 2026-11-11; one run each)**: [`decision-model-eval.yaml`][decision-eval-wf]
ran both hosted Clef models, and then TypeSafe's `jev-1.13.0`, through the estate's shared `decide()` gate (`clef` backend via the REST
`/ai/run` path; `jev` backend via TypeSafe's `/v1/systemone`) over the two G1 [gold sets][gold-sets]: 100 arXiv
papers asked the agent-strict relevance question, and 62 issues from qte77 repositories asked
"is this issue relevant to its repository". All 486 calls returned a probability: no escalations,
no retries. Median wall time per call from a GitHub-hosted runner was 0.21–0.23 s for Clef-flash,
0.32–0.34 s for Clef and 0.14–0.15 s for Jev. These are network round trips, not comparable with the vendor's
model-side latency figures above.

| Set | Model | Accuracy at 0.5 | Brier | ROC-AUC (95% bootstrap CI) | Recommended `hi` (coverage) |
|---|---|---|---|---|---|
| Papers (77 yes / 23 no) | Clef-flash | 0.85 | 0.089 | 0.958 (0.916–0.987) | 0.80 (0.79) |
| Papers | Clef | 0.91 | 0.061 | 0.970 (0.930–0.995) | 0.75 (0.90) |
| Papers | Jev 1.13.0 | 0.92 | 0.055 | 0.968 (0.921–0.997) | 0.70 (0.91) |
| Issues (59 yes / 3 no) | Clef-flash | 0.935 | 0.071 | not reported | 0.70 (0.85) |
| Issues | Clef | 0.984 | 0.009 | not reported | 0.50 (1.00) |
| Issues | Jev 1.13.0 | 1.00 | 0.009 | not reported | 0.50 (1.00) |

"Recommended `hi`" applies a rule fixed before the run. It is the smallest threshold in 0.50–0.95
whose acted answers (probability ≥ `hi` or ≤ 1 − `hi`) are wrong at most 5% of the time;
everything in between goes to review. On papers, Clef at `hi` 0.75 acts on 90 of 100 with 3 false
accepts and 1 false reject; Jev at the same `hi` acts on 91 with 3 false accepts and none rejected. The production chat-model call it would replace (Llama 3.3 70B,
agent-strict prompt) agreed with the gold labelling pass on 89 of 100, per the gold-set README.

Read these numbers with four limits:

- **In-sample.** `hi` was picked on the same items it is reported on. The held-out checks below
  test it on two other weeks.
- **Agent labels.** The labels come from two agent passes, not human annotation.
- **One week of papers.** The paper set is one week's top-100 ranked pool; the held-out checks
  add two more weeks.
- **Issue negatives.** The issue set's only 3 negatives are planted test fixtures, so it measures
  false rejects, not false accepts. That is why no AUC is reported for it, and why the issue
  threshold is not a deployable setting.

**Held-out check (W48 papers, run 2026-12-01; one run)**: the same workflow ran the three models
over a second, independently labelled paper set from a later week (100 items, 51 yes / 49 no; see
the [gold-set README][gold-sets] § Set 3). All 300 calls returned a probability. The figures below
use the labels after the owner's 2026-12-03 spot-check, which turned one split, `2611.34656`, to YES;
they are recomputed from the same run's records (before it: Clef 0.78 accuracy, 12 false accepts at 0.75).

| Model | Accuracy at 0.5 | Brier | ROC-AUC (95% bootstrap CI) | At `hi` 0.75: acted, false accepts, false rejects | Recommended `hi` (coverage) |
|---|---|---|---|---|---|
| Clef-flash | 0.72 | 0.175 | 0.930 (0.876–0.974) | 68, 10, 0 | 0.90 (0.29) |
| Clef | 0.79 | 0.145 | 0.951 (0.906–0.984) | 78, 11, 0 | 0.90 (0.50) |
| Jev 1.13.0 | 0.75 | 0.156 | 0.946 (0.904–0.981) | 76, 11, 0 | 0.90 (0.49) |

Ranking held up: each model's ROC-AUC is within about 0.03 of its value on Set 1 (W40). The
threshold did not. The table's 0.75 is Clef's Set 1 pick (Jev's was 0.70, Clef-flash's 0.80),
used as one common test point. At it, Clef's acted answers are wrong 11 times in 78 (14%)
instead of 4 in 90, all of them false accepts, and the same fixed rule now picks 0.90 for every
model, which sends half of Clef's papers to review. All 11 of Clef's false accepts, and all 11 of
Jev's, are papers the labellers marked low-confidence; 7 of Clef-flash's 10 are. Of Clef's 11, 7
use an LLM agent to get a result in another field, which the W48 labellers were told counts as
NO (the gold README records that clarification for Set 3 only, and the models got the criterion
without it); 2 are papers the two labelling passes split on, and 2 are benchmarks. On the 54
high-confidence items, Clef and Jev make no error at 0.75 and Clef-flash makes 3. That is
consistent with the gap sitting on the borderline of the relevance question, where the same
agent labellers also set the confidence, more than in the ranking. Either way, a `hi` picked on
one week shouldn't be deployed without a held-out check, and on W48 the Set 1 threshold didn't hold. The
weekly paper triage therefore keeps its chat-model call until a second held-out week, a new labelled
set like W48, confirms a threshold; W47, below, confirms 0.90. The W48 production run agreed with these
labels on 84 of 100 (89 on Set 1). The run's own summary printed no ROC-AUC for this set (the
check matched the set name `papers` only, fixed in the same change); the values above were
recomputed from the run's per-item records with the workflow's own functions and seed.

**Held-out check (W47 papers, run 2026-12-02; one run)**: the same workflow ran the three models
over a third independently labelled paper set, from the week before W48 (100 items, 40 yes / 60 no;
see the [gold-set README][gold-sets] § Set 4). Its labellers had the other-field clarification from
the start, and its pass rule was written into the README before the run. All 300 calls returned a
probability.

| Model | Accuracy at 0.5 | Brier | ROC-AUC (95% bootstrap CI) | At `hi` 0.75: acted, false accepts, false rejects | At `hi` 0.90: acted, false accepts, false rejects | Recommended `hi` (coverage) |
|---|---|---|---|---|---|---|
| Clef-flash | 0.79 | 0.133 | 0.952 (0.902–0.989) | 77, 8, 2 | 34, 0, 0 | 0.85 (0.53) |
| Clef | 0.91 | 0.059 | 0.986 (0.968–0.998) | 84, 3, 0 | 66, 0, 0 | 0.70 (0.90) |
| Jev 1.13.0 | 0.88 | 0.069 | 0.987 (0.969–0.999) | 82, 4, 0 | 63, 1, 0 | 0.65 (0.88) |

The rule is read on Clef only: a `hi` is confirmed when Clef's acted answers at it are wrong at most
5% of the time, with at least 20 acted, on W47 and on W48. **0.90 is confirmed**: on W47 Clef acts on
66 papers with no error, on W48 on 50 with 2 wrong. 0.75 passes on W47 alone (3 wrong in 84, all
false accepts on papers the labellers marked low-confidence; 2 are tagged `other_field`, one of
those also a split between the two passes) but failed on W48 (11 in 78), so it is not confirmed. Without the 16
`other_field` items, Clef makes 1 error in 73 acted at 0.75 and none in 61 at 0.90. Ranking held
again, every model's ROC-AUC above its W48 value. The threshold the fixed rule picks did not hold
still: for Clef it was 0.75 on W40, 0.90 on W48 and 0.70 on W47, so one week's pick is not a setting.
The weekly paper triage runs Clef at `decide_hi` 0.90 since 2026-12-03 (plan 0020 row N137, the owner's call;
0.75 before) and sends the band in between to its chat-model call. On the held-out sets that band holds 34 of
W47's papers and 50 of W48's, against 16 and 22 at 0.75, so more papers now take the chat-model call.

On these sets, Clef beats Clef-flash on every metric, and Clef and Jev are within the bootstrap
intervals of each other on papers; one week of 100 papers can't separate them. Clef's input price is
about 6× Clef-flash's and roughly 5.7× Jev's ($0.042 per 1M); the pricing paragraph above has the rates.

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it
could change an open cell in the rubric's evidence census. Like OpenAI's, Perplexity's, and
Microsoft's own entries above, this one doesn't, so none is added here.

### GLiDE (Fastino Labs)

**First-party**: [Fastino launch blog][fastino-glide-blog] · [Fastino decision-models
comparison][fastino-decision-models-explained] — cross-ref [GLiNER2.5-Decide above][gliner-blog]

Published 2026-09-30 (the launch post's own `<time datetime="2026-09-30">` tag; its page template's
separate, unrelated Framer build timestamp reads 2026-10-15, which this corpus does not read as a
second publish or edit date). Billed as "the first thinking decision model," GLiDE ("Generalized
Lightweight Decision Engine," per the blog's own expansion) is adaptive rather than single-pass:
per the post, it "first produces a fast probability distribution, then allocates additional
reasoning when the leading result is uncertain" — reasoning that happens *inside* GLiDE's own call
("thinking tokens count against the same window"), unlike AnyJev's `Tacit` with `adaptive=True`, which escalates to a *separate* model from outside rather than
reasoning within the decision call itself. Fastino's own 2026-10-14 roundup, "Decision Models
Explained," lists GLiNER2.5-Decide and GLiDE as two separate rows in its own "Top decision models in
2026" table — GLiNER2.5-Decide: "Compact English classifier for supplied labels, routing, tagging,
and operational decisions" (Apache 2.0 weights); GLiDE: "Additional reasoning when the initial
decision is uncertain, while returning structured answers" (Hosted API) — with no sentence anywhere
in either post stating a lineage between the two; this corpus treats them as separate products, not
a version of one another. The API "conforms to the System One model schema" at
`https://api.fastino.ai/v1/systemone`, model id `fastino/glide`, with a 40,000-token context window
("GLiDE's context window spans 40k tokens"); oversized requests are rejected. Unlike GLiNER2.5-Decide,
the launch post gives no license and no Hugging Face link — checked against the Fastino Hugging
Face org page (2026-10-15): none of its 16 listed models is named GLiDE, so this corpus treats it as
hosted-API-only. Pricing is not stated on the post itself (it points to Fastino's own docs).

**Benchmark (self-reported, on the *community* Decision Index, not the Artificial Analysis one
below)**: "GLiDE achieves a score of 64.81, leading Jev's published score of 57.91 by 6.90 skill
points" on "Decision Index 0.2.1" — the same `multimodalart/jev-decision-index` community
benchmark already cited above for Perplexity's pplx-decider — run with the Space's own scorer but
not submitted to it: "GLiDE has not been added to the public leaderboard, where submissions to
version 0.2.1 are currently paused." Per-area: "Tools and Automation: 83.5 vs 75.1, a lead of 8.4
skill points" and "Knowledge and Reasoning: 62.9 vs 51.4, a lead of 11.5 skill points"; overall, "it
outperforms Jev across all five evaluation areas and on 31 of 38 benchmarks." Jev is the only other
model named in the post's comparisons. See § Artificial Analysis Decision Index below for GLiDE's
scores on an unrelated, independently-run benchmark: below Jev in October, well above it in December.

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census. Like the other October 2026 vendor entries
above, this one doesn't, so none is added here.

### Celeris-1 Decision (Celeris Labs)

**First-party**: [launch post][celeris-decision-blog] · [API docs][celeris-decisions-docs] ·
[pricing][celeris-pricing]

Celeris (LinkedIn company name "Celeris Labs") describes itself as "Building the world's fastest
language models, powered by diffusion" — its flagship Celeris-1 is a diffusion LLM, not an
autoregressive one; Celeris-1 Decision, launched 2026-10-08, is the diffusion-based decision model
built on that base, described in the launch post as "a diffusion language model built for typed
decisions" that answers "questions about text or images with probabilities" (API docs). It can
return a free-text one-sentence explanation alongside the typed answer, togglable via an
`x_celeris: {explain: true}` request flag that is not part of Jev's own vocabulary — the launch
post's own description is "It returns a reason with each response," and separately notes
explanations are available "on request," so this corpus does not read that as every call producing
one automatically; the launch post itself makes no uniqueness claim about this feature.
The API is System-One-shaped at `POST https://inference.celeris.ai/celeris-1-decision/v1/systemone`
— the docs state it "follows the systemone convention, so existing clients can point to the Celeris
base URL" — plus an OpenAI-Decisions-API-shaped `POST /v1/decisions` on the same model; images are
supported via `x_celeris.images`. On license and weights, the launch post is explicit: "There are
no open weights and no fine-tuning in this release." No context-window figure or self-hosting
option is stated anywhere in Celeris's own docs or launch post (checked 2026-10-15).

**Benchmark (self-reported, Celeris's own "decision-benching harness")**: the launch post's own
table, run with one scorer across providers, has Celeris-1 Decision leading Perplexity's
pplx-decider-v1.1-27b, Inception's Mercury Decide, Jev 1.13.0, and OpenAI's gpt-6-luna on both
accuracy and Brier score across the full jev-bench (22 datasets, 3,210 items: 0.800 accuracy / 0.272
Brier, vs. Jev's 0.731 / 0.380) and a narrower "typed-decisions" split (0.765 / 0.079, vs. Jev's
0.736 / 0.149), with the post's own words: it "wins 17 of the 22 datasets." Measured median
latency (one question, from AWS us-east-1, a region neither Celeris nor Jev serves — the post notes
every figure therefore includes a cross-region network path): 67 ms, against Perplexity 122 ms,
Mercury Decide 147 ms, Jev 135 ms, and gpt-6-luna 110 ms. Pricing, confirmed on the separate
pricing page: $0.04 per 1M input tokens (input and cached input both priced the same), output free
— the pricing page itself never uses the word "explanations."

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census. Like the other October 2026 vendor entries
above, this one doesn't, so none is added here.

### d1 (Liquid AI)

**First-party**: [hosted-API launch blog][liquid-d1-blog] · [open-weight launch
blog][liquid-d1-open-blog] · [d1-ultra launch blog][liquid-d1-ultra-blog] · [Hugging Face model card
— d1-3B][liquid-d1-hf]

Liquid AI shipped d1 in two stages. The hosted API (2026-10-05 blog) is "our first decision model,"
answering `noul`/`choice`/`score` questions (`noul`: "a yes/no question, answered with a
probability between 0 and 1") "in one forward pass" and "without generating any tokens," at `POST
https://api.liquid.ai/decisions/v1/systemone` — the page states no explicit System-One-compatibility
claim, but the path and `state`/`questions` body shape match this doc's vocabulary. Text decisions
take "200 to 300 ms." Pricing: $0.04 per 1M input tokens, images billed at "1.5 tokens per
32×32-pixel patch." The blog's only comparison to this doc's base model is one unquantified
sentence: "last week's experimental release" made d1 "the first model to rival Jev on text
decisions."

The open-weight release (2026-10-07 blog) ships two self-hostable checkpoints on Hugging Face:
`LiquidAI/d1-3B` (3.12B parameters, a SigLIP2 NaFlex vision encoder of about 400M, 32,768-token
context, built on `LFM2.5-VL-3B`) and the audio-capable `LiquidAI/d1-omni-600M` (600M, an "early
research release," no benchmarks reported for it on the blog). Both are called "Open-weight":
"Download, fine-tune, and deploy without restrictions" — but the d1-3B model card's own license
field reads `lfm1.0`, a custom Liquid license tagged `other` on Hugging Face's own API metadata
(not a recognized standard identifier; `gated: false`, checked 2026-10-15); treat "without
restrictions" as the vendor's own characterization, not a statement about license terms. Measured latency, d1-3B,
one question: 8 ms (NVIDIA RTX 4090), 9 ms (AMD MI325X), 30 ms (Apple M5 Pro), 16–50 ms across three
Jetson boards.

**Benchmark (documented, model card, on the *community* Decision Index, not the Artificial
Analysis one below)**: d1-3B scores 48.57 overall on "Decision Index 0.2.1" (the same community
benchmark cited above for Perplexity and GLiDE) — sub-scores Knowledge 23.8, Language 56.4,
Retrieval 52.8, Tools 74.5, Arts 36.3 — well below both Jev's 57.9 and GLiDE's self-reported 64.81
on that same community index. d1-omni-600M scores 15.95 on the same index.

**d1-ultra (documented, blog, released 2026-10-15 — the same day this entry was last checked)**: a
third, larger d1 variant, "d1-ultra: Introducing the World's Best Decision Model," built on "a
larger open-weight model" than d1 (the blog does not name it) with Liquid-specific customizations;
the blog reports no parameter count, license, or context window. Hosted-only via the same
`/decisions/v1/systemone` endpoint (model name `d1-ultra`), $0.042 per 1M input tokens, images
billed the same way as d1; "coming soon to Vercel and OpenRouter." The blog's own benchmark claims,
against "112 unique evaluations": d1-ultra "outperforms Jev 1.14 across all tasks" and, on the
*Artificial Analysis* Decision Index specifically, "outperforms all other decision models... by at
least 8 points" — both self-reported, with no absolute scores given in the blog's own text (the
charts are images). This roughly matched Artificial Analysis's leaderboard at
the time (version 1.0): d1-ultra at 65.25, 7.75 points above the next model, Jev 1.13. On version 2.1 its
successor d1.3-ultra is no longer first; see § Artificial Analysis Decision Index below.

**d1-2B and d1-Omni-2B (documented, model cards updated 2026-12-02; read 2026-12-17)**: two smaller open
models under the LFM Open License v1.0. [d1-2B][liquid-d1-2b-hf] (1.92B parameters, 128K-token context, text,
pictures and video) beats the larger d1-3B in Liquid's own runs: 51.1 vs 49.0 on the community Decision
Index's public suite, 77.1 vs 73.1 on DecisionBench and 77.9 vs 76.2 on JevBench v1.4.1, at 5.7 ms per
decision on an NVIDIA H100. [d1-Omni-2B][liquid-d1-omni-2b-hf] (2.17B) adds audio input at 5.8 ms. Spoken
questions cost little accuracy (45.2 falls to 44.7), but a spoken input text costs a lot: 42.0 falls to 22.8
for short ones. On the [community index's][decision-index-space] private tests, which decide its ranking since
edition 0.4, the gain over d1-3B holds but the level is low: d1-2B 34.39, d1-Omni-2B 33.58 and d1-3B 31.12,
vs 60.24 for Jev 1.14. d1-2B scores only 13.26 on tasks from new domains (Jev: 48.26), so test it on your own
task first.

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census. As with Perplexity's own open-weight
pplx-decider above, shipping open weights doesn't by itself trigger a row for an entry in this
October 2026 vendor grouping; this one doesn't change an open cell either, so none is added here.

### Mercury Decide (Inception Labs)

**First-party**: [API docs][inception-decide-docs] · [pricing][inception-pricing]

Inception Labs — maker of the Mercury diffusion-LLM family — ships Mercury Decide as a hosted
decision endpoint with no dedicated launch blog post and no mention at all on `inceptionlabs.ai`'s
own homepage or blog index (re-checked 2026-10-15: neither page names "Decide," "Mercury Decide,"
or a decision model anywhere; the homepage's one OpenRouter link is for a different product, Mercury
2.5 preview). The model's only first-party page this corpus found is a docs page,
`docs.inceptionlabs.ai/capabilities/decisions`, whose own navigation card describes it: "Classify,
route, and score with typed decisions and probabilities." Per that docs page, Mercury Decide
answers at `POST /v1/decisions` — OpenAI's endpoint naming, not Jev's `/v1/systemone` path — taking
a `state` plus a map of named `noul`/`choice`/`score` questions (Jev's own type names, unlike
OpenAI's `predicate`) and returning per-type answers (`noul`: a 0–1 probability; `choice`: the top
option plus `probabilities` and `confidence`; `score`: a probability-weighted average level,
`legend`, `probabilities`, `confidence`). It does not support streaming or tool calling. Pricing, on
that same page: "Mercury Decide costs $0.02 per million input tokens (50% off the regular $0.04
price)," output free (reported in `usage` but not charged); the separate
`docs.inceptionlabs.ai/get-started/models` pricing table independently shows the same $0.04→$0.02
input figure for Mercury Decide, in table form rather than this exact sentence. No context-window
figure, parameter count, license, or benchmark number appears on either page (checked 2026-10-15) —
both leave a blank or a dash where one would go.

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census. Like the other October 2026 vendor entries
above, this one doesn't, so none is added here.

### Strands Decider (AWS / Strands Labs)

**First-party**: [launch blog][strands-decider-blog] · [GitHub repo][strands-decider-gh] ·
[Hugging Face model card][strands-decider-hf] | **License**: Apache-2.0 (confirmed against the
repo's own `LICENSE` and the model card's `license` field) | created 2026-09-29, pushed
2026-11-11, 1,100 stars / 128 forks (`gh api`, 2026-11-11)

AWS's Strands Labs — the experimental arm of the open-source Strands Agents SDK — open-sourced
Strands Decider on 2026-10-01 (documented, launch blog, re-fetched 2026-11-11): "a pre-trained LLM
torso (Qwen3.5-2B)" with its LM head removed and replaced by a pointer head that scores the
caller's own options, fine-tuned as a rank-16 LoRA adapter — confirmed on the Hugging Face model
card (`peft`/`lora` tags, `base_model:adapter:Qwen/Qwen3.5-2B-Base`, ~234 MB of stored weights,
not a full 2B-parameter checkpoint). The `strands-decider` CLI (`pip install strands-decider`)
answers `choice`/`noul`/`score` questions and can run as a server exposing `POST
/v1/systemone` — the same wire path Laya, Microsoft Foundry, and Unsloth's local server already
answer in this doc ([open-decision-models-landscape.md § Train your own](open-decision-models-landscape.md#train-your-own-unsloth-decision-model-training) and [§ Serving without training](open-decision-models-landscape.md#serving-without-training-hugging-face-transformers-serve-and-ollama)). The README's own
calibration claim, sourced to its own [`evaluation/results.md`][strands-decider-results]: "On
short classification tasks it has never seen, answers at a confidence of 0.9 or more are right
about 95% of the time." That file's own release checks report the shipped checkpoint
(`strands-decider-2B-qwen3.5-v1-2610`, itself a **soup** of three LoRA training runs) at 180/231 on
the third-party [JevBench][jevbench] public set (Brier 0.280, ECE 0.072); it contains no comparison
to Jev itself. Four companion checkpoints on Gemma 4 bases (E2B/E4B/12B/26B-A4B) ship the same
pointer-head recipe.

**Production case (self-reported, 2026-11-09)**: a later [Strands blog post][strands-decider-sonnet-blog]
by two Amazon engineers says they replaced Claude Sonnet 4.6 with Strands Decider for labelling
tickets into about 20 categories in an internal Amazon ticketing system, and that it "performed
just as well *at 98% less cost*". The post says they moved from the 2B model to a Gemma 4 E4B build of
Decider after a test set favoured it, tuned the confidence threshold before applying a label, and
served it on SageMaker. These figures are the vendor's own and were not reproduced here.
(Correction 2026-11-11: an earlier version of this entry called the Sonnet claim unsourced after
checking only the launch blog and README; the source is this later post.)

**Rollout pattern (documented in the same post, re-read 2026-11-23)**: the labelling function reads a
three-way setting from AWS AppConfig on every message. In one mode the large model labels every ticket
and the decision model is not called; in a second ("DUAL") both run in parallel, the large model's
answer is applied to the ticket and compared with the decision model's; in the third the decision
model labels everything and the large model is not called. The post reports its measured per-ticket
figures from that setup (about 6,724 vs 2,010 total tokens, about 4,215 vs 897 ms, and about $22,200
vs about $500 per million tickets at on-demand prices), all self-reported. Design lens — Lindenberg's
*Amazon's 44x Saving, Taken Apart* reads this as a transferable how-to: run the decision model
beside the LLM behind a config switch, review the disagreements for a period, then set the confidence
threshold, rather than flipping over blind (LinkedIn, 2026-11-14; practitioner reading of the post, single
source for the framing; the newsletter's rollback timing is not in the post as read and is omitted).

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census; this entry doesn't, so none is added here.

### Nemotron 3.5 Decision (NVIDIA)

**First-party**: [model card][nemotron-decision-hf] · [launch blog][nemotron-decision-blog] (2026-12-15) |
**License**: OpenMDW 1.1 (confirmed against the repo's `LICENSE`) | read 2026-12-17

An open-weight 8.49B model for text and JSON, with up to 128K tokens per read. It builds on
Nemotron-Labs-Diffusion-8B, a Ministral 3 model with bidirectional attention. The weights come in BF16
(about 17 GB) and NVFP4, with an open fine-tuning recipe. The card puts this release under OpenMDW, and notes that
the Nemotron-Labs-Diffusion-8B model it was developed from has its own NVIDIA Nemotron Open Model License.

**Two modes.** Accuracy mode, the default, reads the input once per question. Throughput mode reads it once for
all questions, and the card warns that accuracy can drop. Both third-party results below used NVFP4 in
throughput mode, so neither measures the default mode or the BF16 weights. Artificial Analysis called a
DeepInfra-hosted endpoint, so its 98 ms can't be compared with the community board's 18.3 ms below.

| Board (third-party run) | Nemotron 3.5 Decision | Jev 1.14 | Reading |
|---|---|---|---|
| [Artificial Analysis index v2.1][aa-decision-index-leaderboard] | 66.4, 98 ms per task | 66.2, 92 ms | About equal |
| [Community Decision Index 0.4.1][decision-index-space], Full score | 56.53 | 60.24 | Behind; 14th of the 55 models with 5B to 10B parameters |
| Same board, private tasks that test the same skills as the public ones (before rescaling) | 62.44 | 59.28 | Ahead |
| Same board, private tasks from new domains (before rescaling) | 36.85 | 48.26 | Clearly behind |
| Same board, public suite (no longer counted) | 70.61 | 60.70 | Ahead |

- **Its strength is speed.** On the community board's hardware it has a median of 18.3 ms, the lowest of those 55
  models, which confirms NVIDIA's claim. The best of them, PKU-KCL-Meteor-9B v1.5, scores 63.55 at 44.4 ms.
- **It declines rather than guesses.** On Artificial Analysis's knowledge and reasoning tests it answers 11% and 0%
  correctly, with non-hallucination rates of 95% and 90%. This suggests giving it the facts in the input, not relying
  on what it knows.
- **Training overlap.** The card says the training data was cleaned against the public boards, and that the community
  index v0.3 and JevBench were used to choose the checkpoint. The community board still left out one private
  test because of evidence that it overlapped the training data.
- **Partner results** in the blog (SAP, Docusign, Thoughtworks and others) are published by NVIDIA and were not
  checked here.

No rubric row: it changes no open cell in the rubric's evidence census.

### Koa Decisions (Salesforce)

**First-party**: [announcement][koa-decisions-news] (2026-11-06) · [paper][koa-decision-paper] (arXiv 2609.36115 v2) |
**License**: closed, hosted inside Salesforce | read 2026-12-17

The next version of HyperClassifier, the model that routes requests in Agentforce. It is built on Google's Gemma, adds
images and audio, and takes categories the user defines, with no retraining. Anyone can try it in a demo with a
free Trailhead account. An API for developers is planned, and the post gives no price.

- **The paper describes a method, not this product's checkpoint.** It gives each label one token and fine-tunes the
  model to answer in one decoding step. It was tested on Gemma 3 and 4, Mistral and GPT-OSS models. On 587 production
  routing requests the GPT-OSS-20B version reached 85.5% and the Gemma-4-26B version 81.4%. Jev was not run on that
  set, because the data is internal.
- **Three latencies, three setups.** Salesforce reports about 26 ms for routing in Agentforce (against 1.4 s for a
  general LLM), the paper 0.53 s median end to end, and Artificial Analysis 251 ms per task. On the paper's
  voice turn-taking test Jev took 0.55 s, which the authors call a tie.
- **Probably on the community board too (our inference).** [Edition 0.4.1][decision-index-space] lists a Gemma 4 31B
  fine-tune with the id `koa-decisions`, shown as "LaaC", from the Hugging Face organisation `SF-Foundation-DS`. Its Full
  score is 73.45, 4th of 383 models. The weights are private, and no Salesforce page read here mentions the entry.
- **Not the other Koa.** The announcement also names a separate Koa reasoning model built with NVIDIA, and
  [arXiv 2609.15066](https://arxiv.org/abs/2609.15066) describes a Koa language model for tool use. For the platform, see
  [salesforce-agentforce-analysis.md](../agents/salesforce-agentforce-analysis.md).

No rubric row: it changes no open cell in the rubric's evidence census.

### Gemini Decision 1 and 2 (Google)

**First-party**: [Decisions API guide][gemini-decisions-docs] · [model page][gemini-decision-2-docs] ·
[changelog][gemini-changelog] · [pricing][gemini-pricing] | **License**: closed, hosted | read 2026-12-17

Decision 1 and the Decisions API came out on 2026-11-11, Decision 2 on 2026-12-15. The API is `v1beta`.

- **Broad input.** It takes text, images, video, audio and PDF: up to 262,144 tokens and
  1,000 questions per request, with 2 to 255 options or score levels per question. Question instructions are text only.
- **Price.** $0.10 per million input tokens with no output tokens, and shared input is billed once. There is a free
  tier, whose data Google may use to improve its products. Batch, caching, Flex and Priority are not supported.
- **Moving from 1 to 2 needs new thresholds.** Yes/no probabilities now cover 0 to 1 instead of 0.01 to 0.99, and score
  confidence takes the spread of the probabilities into account. Google says to re-tune on your own labelled data.
- **Calibrate with the batch you will run.** On Decision 2, adding or removing other questions in a request can shift
  an answer's probability slightly.

No rubric row: it changes no open cell in the rubric's evidence census.

### SubQ Snap 1.3 (Subquadratic)

**First-party**: [launch post][subq-snap-blog] (2026-12-07) · [Decisions API docs][subq-decisions-docs] ·
[model list][subq-models-docs] | **License**: closed, hosted | read 2026-12-17

A hosted model for text and images. The docs give a 384K-token context, 1 to 256 questions per request, 2 to 2,500
options and up to 16 images. The launch post lists $0.04 per million text tokens, $0.08 per million image tokens and
free output, while the docs list every price as free and the [homepage][subq-home] says this is for a limited time.

- **A pinned version does not last.** Snap 1.2 shut down on 2026-12-07, the day 1.3 came out, and users were moved over
  automatically. Snap launched on 2026-10-12 and three more versions followed by then, so recheck thresholds each time.
- **Its launch lead has passed.** Subquadratic reported first place on the Artificial Analysis index v2.1 as of
  2026-12-07. Ten days later it was fourth in the table below.
- **Other results are its own:** 90.48 on [JevBench][jevbench], level with Liquid AI's d1.3-ultra and ahead of Jev 1.14
  (87.88).
- **Calibration against picking the best option.** On its own 385 synthetic problems with known probabilities, its
  probabilities were closer to the truth than d1.3-ultra's. Against Jev, only the lead on the second-ranked option was
  statistically significant, not the one on the whole distribution. It picked the best option less often than both
  (87% against 90% to 91%).

No rubric row: it changes no open cell in the rubric's evidence census.

### Solon 1.0 (Sciforium)

**First-party**: [product page][solon-page] · [model card][solon-hf] | **License**: none stated on the card; downloading
the weights means accepting conditions on Hugging Face first | read 2026-12-17

A 31B text-only model based on Gemma 4 31B with bidirectional attention, a 262,144-token context and up to 255 options per
question. Sciforium serves it on AMD GPUs behind both an OpenAI-style `/v1/decisions` and a `/v1/systemone` endpoint.
The file list shows no `LICENSE` or `NOTICE`, so ask about terms before using the weights.

- **First by its own account, 13th on the board.** The card claims 75.47 and first place on the community index's public
  suite (0.3). The board's maintainers ran the released server and got 74.58, 13th on that suite. On the Full score, which
  decides the ranking, it has 72.11, 10th of 383 ([edition 0.4.1][decision-index-space]).
- **Listed by exception.** The released server agreed with Sciforium's submitted answers on 96.24% of decisions, under
  the board's 98.5% bar, because the submitted run came from an unpublished build. The board counts its own run.
- **Which build Artificial Analysis scored** was not confirmed to be the downloadable one.
- **Solon 1.0 Flash** is a separate model, based on Qwen 3.8 27B by its [card][solon-flash-hf], with a self-reported 64.76
  on the same public suite.

No rubric row: it changes no open cell in the rubric's evidence census.

### Bison, Groundhog, Mammoth, Elephant and Joey (Base Labs, Baseten)

**First-party**: [Bison and Groundhog launch][bison-blog] (2026-11-20) · [Mammoth and Elephant report][mammoth-report]
(October 2026) · [Hugging Face organisation][baselabs-hf] | **License**: MIT for Baseten's changes and Apache-2.0 for the
base model, both apply (confirmed against all five `LICENSE` files) | read 2026-12-17

Base Labs is the research arm of Baseten, which hosts models. All five have open weights, take text and images, and are
also sold through Baseten's API.

| Model | Base | Context | Price per million tokens |
|---|---|---|---|
| [bison-1][bison-hf], 31B | Gemma 4 31B | 128K | $0.10 |
| [groundhog-1][groundhog-hf], 26B mixture of experts | Gemma 4 26B-A4B | 128K | $0.035 |
| [mammoth-1][mammoth-hf], 27B | Qwen3.5-27B | 16K | $0.10 |
| [elephant-1][elephant-hf], 9B | Qwen3.5-9B | 16K | $0.035 |
| [joey-1][joey-hf], 2B | Qwen3.5-2B | 16K | $0.01 |

- **Trained for calibration.** Bison's training adds a Brier term and an "I don't know" option. A request over the
  length limit is refused, not cut.
- **Launch claims, since overtaken.** Baseten reported Bison first of 19 models on the Artificial Analysis index v2.1 with
  76, and the best calibrated (Brier score 0.14). Six models are ahead of it in the table below. Groundhog had no
  official score at launch.
- **On the community board** ([edition 0.4.1][decision-index-space], Full score, 383 models) Mammoth has 68.44 (34th),
  Elephant 60.26 (95th) and Joey 35.91 (253rd), against 60.24 for Jev 1.14 (96th). Mammoth's card still says first of 208,
  from the older edition 0.4. Bison and Groundhog are not listed. The board's notes call the Mammoth and Elephant weights
  proprietary, which the `LICENSE` files contradict.
- **Benchmark data in training.** The board notes that Elephant and Joey were trained on the training splits of some of its
  benchmarks, as their author declared, and Bison's card lists public benchmark sets. The board also left out one private
  test for Mammoth, Elephant and Joey because of signs of overlap.
- **Joey is weak outside familiar tasks:** 63.30 on the public suite, but 10.20 on private tasks from new domains.

No rubric row: they change no open cell in the rubric's evidence census.

## Artificial Analysis Decision Index (third-party benchmark, launched 2026-10-13)

[Artificial Analysis][aa-decision-index-article], a benchmarking firm that sells no decision model, runs its own
index of decision models and of LLMs that answer the same typed questions. **It is not the community "Decision
Index"** cited above (the Hugging Face Space `multimodalart/jev-decision-index`): the two have different owners,
tests and scoring, so their scores can't be compared with each other.

**Version 2.1 (documented, [methodology][aa-decision-index-methodology]; read 2026-12-17)**: version 2.0 replaced
version 1.0 in November 2026, and 2.1 followed the same month.

| Test | Weight | What it checks |
|---|---|---|
| AA-Paperclip | 30% | 1,500 private documents (resumes, receipts and invoices, research papers) with 15 answers each; a document counts as right only if all 15 are |
| EvalSafe-O*NET-AA | 15% | 6,582 judgements about synthetic workplace documents. There is no ground truth: the reference is the answer GPT-6 Astra and Claude Fable 5.1 agree on |
| AA-Omniscience-Decision v1.1 | 15% | Private knowledge questions, with the option to decline |
| HLE-MultiChoice v1.1 | 15% | 509 multiple-choice questions from Humanity's Last Exam, with the option to decline |
| AA-Symmetry v1.1 | 15% | Whether the decision holds when options are moved or reworded, or the question is negated |
| When2Call | 10% | NVIDIA's tool-calling test: answer, call a tool, ask, or say it can't |

**Scores now include calibration.** Five of the six tests use a Decision Score: a right answer earns 50 to 100 and a
wrong one 50 to 0, depending on how confident the model was. **50 is therefore the line between right and wrong, not a
middling result**, and scores run higher than in version 1.0. AA-Symmetry has its own score. The page also
shows an accuracy average, which is in the table below: each test's headline results (all-pass rate, accuracy,
non-hallucination rate) with the same weights. A declined question counts as wrong for its accuracy part.

**Scores (observed, from the [leaderboard's][aa-decision-index-leaderboard] embedded data, 2026-12-17).** It tracks
35 decision models and four LLM configurations. These are the 24 rows it shows by default; cost is per million tasks
and time is the median per task, at the host Artificial Analysis called (usually the maker's own; DeepInfra for
Nemotron, Azure for Microsoft).

| Model | Weights | Index | Accuracy average | Cost | Time |
|---|---|---|---|---|---|
| Koa Decisions, preview (Salesforce) | closed | 80.6 | 69.8 | not listed | 251 ms |
| GLiDE v1.3 (Fastino) | closed | 79.1 | 68.1 | $142 | 351 ms |
| Gemini Decision 2 (Google) | closed | 78.6 | 66.8 | $341 | 123 ms |
| SubQ Snap 1.3 (Subquadratic) | closed | 76.9 | 64.4 | $137 | 138 ms |
| Drex Max v2 (Nace.AI) | closed | 76.9 | 63.8 | $137 | 300 ms |
| d1.3-ultra (Liquid AI) | closed | 76.4 | 64.3 | $133 | 191 ms |
| Bison 31B (Base Labs, Baseten) | open | 75.9 | 63.3 | $345 | 154 ms |
| Solon 1.0 (Sciforium) | gated download, no licence stated | 74.4 | 61.0 | $74 | 254 ms |
| Decider v1.3 (Perplexity) | open | 70.4 | 53.7 | $68 | 289 ms |
| *GPT-6 Luna, low effort (LLM)* | closed | 68.8 | 60.7 | $485 | 4,445 ms |
| d1.2 (Liquid AI) | closed | 68.7 | 51.8 | $63 | 150 ms |
| Microsoft-Decision-1.1 | closed | 67.8 | 48.5 | $140 | 123 ms |
| *Claude Haiku 5.5, low effort (LLM)* | closed | 67.2 | 54.7 | $861 | 3,013 ms |
| Elephant 9B (Base Labs, Baseten) | open | 66.4 | 45.7 | $92 | 79 ms |
| Nemotron 3.5 Decision (NVIDIA) | open | 66.4 | 50.2 | not listed | 98 ms |
| **Jev 1.14 (TypeSafe)** | closed | 66.2 | 46.6 | $156 | 92 ms |
| Gemini Decision 1 (Google) | closed | 66.0 | 45.5 | $345 | 211 ms |
| Decider Flash v1.3 (Perplexity) | open | 64.1 | 40.1 | $34 | 178 ms |
| Mercury Decide (Inception) | closed | 62.1 | 46.6 | $70 | 245 ms |
| Celeris-1.1 Decision | closed | 62.0 | 40.9 | $14 | 61 ms |
| Drex 2.0 (Nace.AI) | open, commercial use restricted | 61.6 | 38.6 | $200 | 255 ms |
| Clef (Cloudflare) | open | 60.3 | 41.3 | $863 | 354 ms |
| GPT-6 Luna (Decisions) (OpenAI) | closed | 60.2 | 37.9 | $339 | 206 ms |
| Clef-Omni (Cloudflare) | open | 57.8 | 29.4 | $529 | 192 ms |

**What it shows:**

- **Jev no longer leads.** Fifteen of the other default rows score above Jev 1.14, two of them LLMs and two
  (Elephant 9B and Nemotron) by only 0.2 points.
- **Open weights are close to the top.** Bison 31B is about 5 points behind the leader.
- **LLMs come near the leaders only at maximum effort.** There, Claude Haiku 5.5 scores 76.5 and GPT-6 Luna 75.7, with the
  two highest accuracy averages on the board (70.1 and 70.2), but they take 32 and 11 seconds per task and cost about
  $6,200 and $1,550 per million tasks. Decision models with similar scores cost $133 to $345 and take under half a second.
- **Speed still favours the small models:** Celeris-1.1, Elephant 9B, Jev and Nemotron all answer in under 100 ms.

**Not on this index (checked against the same data of 2026-12-17):** Laya, kev, CLM, RuVector, GLiNER2.5-Decide, JevK5,
SemIf and AnyJev, all covered in [open-decision-models-landscape.md](open-decision-models-landscape.md).

**Version 1.0 (October to November 2026), for reading the older claims above.** It had four tests at 25% each
(AA-Omniscience-Decision, HLE-MultiChoice, When2Call and WildGuardTest) and scored accuracy without calibration.
Scores on 2026-10-15: d1-ultra 65.25, Jev 1.13 57.50, Jev 1.14 57.07, GLiDE 53.91, Microsoft-Decision-1 53.76,
Decider v1.1 53.06, Mercury Decide 52.72, Celeris-1 52.29, d1 50.29, Clef 48.61, GPT-6 Luna (Decisions) 48.49,
Clef-Flash 45.81 and Clef-Omni 44.26. Don't compare these with version 2.1. The launch article's finding that decision
models are overconfident also dates from then.

**The two indexes can disagree.** In October, GLiDE led Jev on the community index by its maker's own account (64.81
vs 57.91) and trailed it here (53.91 vs 57.07). On version 2.1 GLiDE v1.3 is well ahead of Jev. Whether
the two share test data was not checked. Check both boards, and the version and date of each score, before choosing
a model.

## Sources

| Source | Content |
|---|---|
| Maziyar Panahi, LinkedIn post, 2026-10-08 (plain text, no link: `linkedin.com/posts/maziyarpanahi_someone-just-open-sourced-a-better-jev-share-7513969858003439616-8dc6`) | Trigger for this section; self-reported 24-model/669-decision clinical leaderboard, fetched verbatim via polyfetch 2026-10-09; post and its 7 comments checked for a leaderboard link (none found) |
| Hugging Face Spaces API, `?author=MaziyarPanahi` | Author's full Space list (12), checked 2026-10-09 for a leaderboard match (none found) |
| [GitHub changelog — Decision models in GitHub Copilot][gh-copilot-decisions] | Copilot SDK and CLI access to decision models, public preview 2026-12-12; read 2026-12-14 |
| [pi-warden][pi-warden] · [jev-router][jev-router] · [jev-voice-browser][jev-voice] | READMEs, releases, `gh api` (read 2026-12-16) |
| [OpenAI Decisions API guide][openai-decisions-guide] | Request/response shape, status ("public beta" on 2026-10-09; generally available on 2026-11-26), pricing, use cases; fetched 2026-10-09 |
| [OpenAI Decisions API reference — `decisions.create`][openai-decisions-ref] | Worked request/response example (`model`/`input`/`questions`, `answers`/`usage`); fetched 2026-10-09 |
| [OpenAI DevDay 2026 recap][openai-devday] | "Limited preview" status wording (differs from the guide/changelog) and the "agent's next action" use case; published 2026-10-07, fetched 2026-10-09 |
| [OpenAI API changelog][openai-changelog] | Oct 6, 2026 "Released the Decisions API in beta" entry |
| [pplx-decider-v1.1-27b (Hugging Face)][pplx-decider-hf] | Model card: architecture, Decision Index scores, access wording |
| [pplx-decider-v1.1-27b (HF API)][pplx-decider-api] | `gated`/`private`/`siblings` metadata resolving the card's "private repository" wording, checked 2026-10-09 |
| [Perplexity Decisions API quickstart][pplx-quickstart] | Hosted request shape (`state`/`questions`/`noul`/`choice`/`score`), limits; fetched 2026-10-09 |
| [Perplexity Decisions API pricing][pplx-pricing] | Current $0.02/1M input-token rate for both model names; fetched 2026-10-09 |
| [Perplexity API changelog][pplx-changelog] | v1 → v1.1 price-cut history ($0.04 → $0.02); fetched 2026-10-09 |
| [Jev Decision Index (Hugging Face Space)][decision-index-space] | Confirms the benchmark is community-run ("not affiliated with TypeSafe AI"); its own `data/index.json` has live entries for both Jev and pplx-decider-v1.1, partially but not fully reconciling the model card's cited numbers; checked 2026-10-09 |
| Decision Index data at Space commit `f4ecd9f7`: [methodology v0.2.1][decision-index-methodology] · [index v0.2.1][decision-index-v021] · [current index][decision-index-current] | Area weights and edition 0.2.1 scores that reproduce the card's 61.56 / 57.9; edition 0.3 `public_skill` vs `balanced_skill` (checked 2026-10-10) |
| [Perplexity Decisions API — ticket-triage cookbook][pplx-ticket-triage] | Routing worked example (escalate/review/queue/auto_reply/close) |
| [Perplexity Decisions API — action-gate cookbook][pplx-action-gate] | Approve/deny gate on a proposed `schedule_payment` call |
| [Perplexity Decisions API — browser-agent cookbook][pplx-browser-agent] | Next-action selection (click/dismiss/scroll/stop) with measured per-step latency |
| [Perplexity Decisions API — answer-gate (citation-accuracy) cookbook][pplx-answer-gate] | Citation/grounding verification of another model's generated sentences |
| [Microsoft Tech Community launch blog][msft-decision1-blog] | Author (Saumil-Shrivastava), "public preview" status wording, pricing table, Xbox Research case study (GPT-5 comparator, 80–100x); fetched via polyfetch 2026-10-10 |
| [Microsoft Foundry model catalog — Microsoft-Decision-1][msft-decision1-catalog] | "Lifecycle Generally available (GA)" (rendered + embedded JSON), base model, `licenseDescription`, capabilities/use-case bullets, 32,768-token context, `trainingDataDate`; fetched via polyfetch 2026-10-10 |
| [Microsoft Command Line blog — Decision-1 launch][msft-decision1-cmdline] | Base model, pricing, benchmark prose + embedded chart data (accuracy/latency/calibration over 36 benchmarks, decoded from base64 iframe payloads), appendix model list, editor's note, Xbox Research case study (GPT-6 Sol comparator, 14–18x/212–223x per-game breakdown), safety/robustness testing; fetched via polyfetch 2026-10-10 |
| [Microsoft Learn how-to — Microsoft-Decision-1][msft-decision1-learn] | Wire shape (`POST …/providers/microsoft/v1/systemone`), question-type table (`noul`/`choice`/`score`), deployment types, use cases, limitations; fetched via WebFetch 2026-10-10 |
| [Cloudflare changelog — Clef launch (10-01)][clef-changelog-1001] | Model sizes, System One API, licence, HF repos, latency/benchmark tables, RL fine-tuning service; fetched 2026-10-11 |
| [Cloudflare changelog — Clef-omni (10-09)][clef-changelog-1009] | clef-omni launch (audio/video), Clef-flash price cut and hosted context-window change, Clef SGLang speedup; fetched 2026-10-11 |
| [Cloudflare blog — Clef launch][clef-blog] | Full launch narrative: base models, context-window comparison to Jev, latency/benchmark/workflow-eval tables, RL design-partner service; fetched 2026-10-11 |
| [Workers AI model page — Clef][clef-model-page] | Hosted context window (65,536 tokens), API call shape (binding + REST), body keys, pricing; fetched 2026-10-11 |
| [Workers AI model page — Clef-flash][clef-flash-model-page] | Hosted context window (24,576 tokens), pricing, API parameters; fetched 2026-10-11 |
| [Workers AI pricing page][workers-ai-pricing] | Current per-model input-token prices for clef/clef-flash/clef-omni, page marked "Last updated Oct 9, 2026"; fetched 2026-10-11 |
| [Hugging Face model card — Cloudflare/clef][clef-hf] | License, base model (`Qwen/Qwen3.8-27B`), architecture, Decision Index comparison table including general-reasoning rows; fetched 2026-10-11 |
| [Hugging Face model card — Cloudflare/clef-flash][clef-flash-hf] | License, base model (`Qwen/Qwen3.5-9B`), architecture, Decision Index comparison table; fetched 2026-10-11 |
| [`decision-model-eval.yaml`][decision-eval-wf] runs 42847138765 (2026-11-10), 43101398070 (2026-11-11), 46740592843 (2026-12-01, held-out W48 set) and 46989285671 (2026-12-02, held-out W47 set) over the [G1 gold sets][gold-sets], GitHub Actions | Observed Clef, Clef-flash and Jev 1.13.0 calibration on this repo's 100-paper and 62-issue gold sets and the 100-paper held-out set (accuracy, Brier, ROC-AUC, threshold sweep); runtime observation |
| Hugging Face API, `models/Cloudflare/clef-omni` | Confirms clef-omni is public (`license: apache-2.0`), lists weight files; checked 2026-10-11 |
| Hugging Face Space data, `multimodalart/jev-decision-index/data/index.json` | Partial (~40%) search for a `clef` entry — none found, consistent with the HF cards' own "internal run" label; checked 2026-10-11 |
| `sgl-project/sglang` PR #42721 | Confirms Cloudflare's SGLang-support PR is real and merged, and its own title names the `/v1/systemone` path; checked via `gh api`, 2026-10-11 |
| Hugging Face Datasets Server API, `typed-decisions` `/info` | Per-config train/test row counts for all 5 configs (300/100 each workflow config); checked 2026-10-11 |
| [kev][kev] | README, LICENSE (fetched via GitHub contents API, 2026-09-30) |
| [GLiNER2.5-Decide announcement][gliner-blog] | Fastino's own blog post: architecture, benchmark, hosting |
| [JevBench v1.4][jevbench] | Third-party leaderboard cited by JevK5's own README |
| [JevSpawn (arXiv:2610.00437)][jevspawn-paper] | Abstract (arXiv Atom API, verbatim) and HTML full text (jev-1.13.0/Qwen3.8-27B setup, Table 1/2 figures, code-availability sentence); fetched 2026-10-10 |
| [agent-frameworks-infrastructure-landscape.md §8][frameworks-8] | Existing classifier/output-validation coverage, cross-referenced not repeated |
| [Plan 0009][plan] | Lead list (J3 / issue #517) and rubric scope for this batch |
| [Issue #517][issue-517] | Batch scope, proposed placements, owner corrections |
| [GLiNER2.5-Decide announcement][gliner-blog] | Use-case bullets ("Model routing," "Tool calling," "Browser and computer use," "Guardrails," "LLM-as-a-judge") re-fetched verbatim, 2026-10-09 |
| [docs.typesafe.ai][typesafe] (home, `/api`, `/models`) | Re-checked 2026-10-09 for a model-selection routing claim; none found |
| [docs.typesafe.ai/confidence][typesafe-confidence] | Re-fetched verbatim 2026-10-09: the "Three paths for using confidence in your code" act/confirm/escalate pattern |
| [typesafe-computer-use][tcu-home] | README, LICENSE (fetched via GitHub contents API, 2026-10-11); `gh api` repo metadata (stars/forks/dates); architecture description and cost/latency table |
| [agent-evaluation-metrics-landscape.md § LLM-as-a-Judge Quality Assessment][judge-metrics] | Free-text judge metrics, cross-referenced not repeated |
| [agent-frameworks-infrastructure-landscape.md § Guardrails / policy][guardrails-policy] | Safety-classifier/guardrail tools, cross-referenced not repeated |
| [agent-frameworks-infrastructure-landscape.md § Rerankers][rerankers] | Dedicated cross-encoder rerankers, cross-referenced not repeated |
| [llm-routers-gateways-landscape.md][llm-routers-open] | RouteLLM / Not Diamond classifier-trained routers, cross-referenced not repeated |
| [Fastino launch blog — GLiDE][fastino-glide-blog] | What GLiDE is, API shape, context window, license/HF-link absence, community Decision Index 0.2.1 comparison to Jev (overall, per-area, 31-of-38 tally), exact publish-date `<time>` tag vs. unrelated Framer build timestamp; fetched via WebFetch + polyfetch 2026-10-15 |
| [Fastino blog — "Decision Models Explained"][fastino-decision-models-explained] | "Top decision models in 2026" comparison table listing GLiNER2.5-Decide and GLiDE as separate rows with no stated lineage; fetched via polyfetch 2026-10-15 (WebFetch returned no body text for this page) |
| Hugging Face, `fastino` org model listing | Confirms GLiDE has no public weights (16 listed models, none named GLiDE); checked 2026-10-15 |
| [Celeris-1 Decision launch post][celeris-decision-blog] | What it is, diffusion architecture, explanation feature, jev-bench/typed-decisions accuracy+Brier table vs. Perplexity/Mercury Decide/Jev/gpt-6-luna, latency table; fetched via WebFetch 2026-10-15 |
| [Celeris API docs — Decisions][celeris-decisions-docs] | API shape (`/v1/systemone` + `/v1/decisions`), `x_celeris` explain/image extensions, no license/context-window/self-hosting stated; fetched via WebFetch 2026-10-15 |
| [Celeris pricing page][celeris-pricing] | $0.04/1M input tokens, free output; fetched via WebFetch 2026-10-15 |
| [Liquid AI blog — d1 hosted API][liquid-d1-blog] | Hosted `d1` launch: question types, API shape, pricing, "first model to rival Jev" sentence; fetched via WebFetch 2026-10-15 |
| [Liquid AI blog — open d1][liquid-d1-open-blog] | d1-3B/d1-omni-600M release: modalities, "without restrictions" wording, per-device latency table; fetched via WebFetch 2026-10-15 |
| [LiquidAI/d1-2B][liquid-d1-2b-hf] · [LiquidAI/d1-Omni-2B][liquid-d1-omni-2b-hf] | Model cards and d1-2B's `LICENSE`: size, context, latency, benchmark tables; read 2026-12-17 |
| [Hugging Face model card — LiquidAI/d1-3B][liquid-d1-hf] | License tag (`lfm1.0`, HF-API `other`), parameters, architecture, Decision Index 0.2.1 sub-scores; fetched via WebFetch 2026-10-15 |
| [Inception Labs docs — Decisions (Mercury Decide)][inception-decide-docs] | API shape (`/v1/decisions`, `noul`/`choice`/`score`), homepage card description, no streaming/tool-calling; fetched via WebFetch 2026-10-15 |
| [Inception Labs docs — Models & Pricing][inception-pricing] | $0.02/1M input (50% off $0.04), free output, no context-window figure; fetched via WebFetch 2026-10-15 |
| Inception Labs blog index + homepage | Re-checked 2026-10-15: confirms no dedicated Mercury Decide blog post and no mention of it anywhere on the homepage; the homepage's one OpenRouter link is for Mercury 2.5 preview, not Mercury Decide (corrects this PR's own earlier, wrong claim of a "Mercury Decide" banner) |
| [Liquid AI blog — d1-ultra][liquid-d1-ultra-blog] | d1-ultra launch (2026-10-15, same day as this check): base-model framing, pricing, API shape, self-reported "outperforms Jev 1.14" and "at least 8 points" above other models on the Artificial Analysis Decision Index; fetched via WebFetch 2026-10-15 |
| [Artificial Analysis — Decision Index launch article][aa-decision-index-article] | Launch date, version 1.0 composition and the overconfidence finding; fetched 2026-10-15 |
| [Artificial Analysis — Decision Index methodology][aa-decision-index-methodology] | Version 2.1 tests, weights, Decision Score and version history; read 2026-12-17 (version 1.0 read 2026-10-15) |
| [Artificial Analysis — Decision Index live leaderboard][aa-decision-index-leaderboard] | Scores, cost and time per model from the page's embedded data, including which rows it shows by default; read 2026-12-17 (version 1.0 scores read 2026-10-15) |
| [NVIDIA Nemotron 3.5 Decision model card][nemotron-decision-hf] | Size, modes, context, benchmark limits, training data and the repo's `LICENSE`; read 2026-12-17 |
| [NVIDIA developer blog, Nemotron 3.5 Decision][nemotron-decision-blog] | Launch date, latency claim and partner results (vendor-published); read 2026-12-17 |
| [Community Decision Index Space][decision-index-space] | Scores, ranks and latency for edition 0.4.1, from the Space's published index file; read 2026-12-17 |
| [Salesforce, Koa Decisions][koa-decisions-news] · [Koa-decision paper][koa-decision-paper] | Launch date, base model, latency claim and plans; the method, its tests and latencies; read 2026-12-17 |
| [Gemini Decisions API guide][gemini-decisions-docs] · [Gemini Decision 2][gemini-decision-2-docs] · [changelog][gemini-changelog] · [pricing][gemini-pricing] | Release dates, limits, inputs, migration notes and prices; read 2026-12-17 |
| [SubQ homepage][subq-home] · [Snap 1.3 launch post][subq-snap-blog] · [Decisions API docs][subq-decisions-docs] · [model list][subq-models-docs] | Launch dates, claims and prices (vendor-published); limits and shutdown dates; read 2026-12-17 |
| [Solon 1.0 product page][solon-page] · [model card][solon-hf] · [Solon 1.0 Flash card][solon-flash-hf] | Size, context, serving, self-reported scores and the file list; read 2026-12-17 |
| [Baseten, bison-1 and groundhog-1][bison-blog] · [Base Labs report][mammoth-report] · [Hugging Face organisation][baselabs-hf] and its five model cards | Base models, context, prices, training notes, claims and the five `LICENSE` files; read 2026-12-17 |
| [Strands Decider launch blog][strands-decider-blog] | Launch date (2026-10-01), 2B/Qwen3.5-2B-Base/LoRA architecture, Strands Labs framing, no Claude/Sonnet mention; fetched via WebFetch 2026-11-11 |
| André Lindenberg — *Amazon's 44x Saving, Taken Apart* (LinkedIn, 2026-11-14; `linkedin.com/pulse/amazons-44x-saving-taken-apart-andré-lindenberg-yy9mf`) | Design lens: dual-run rollout reading of the Strands blog; framing is practitioner single-source (LinkedIn — not link-checked) |
| [Strands blog — replacing Sonnet 4.6 with Strands Decider][strands-decider-sonnet-blog] | 2026-11-09 Amazon ticket-labelling case: Sonnet 4.6 replaced, "98% less cost", Gemma 4 E4B build, threshold tuning, SageMaker serving (self-reported); read from the post's source in `strands-agents/harness-sdk` 2026-11-11 |
| [strands-labs/strands-decider][strands-decider-gh] | README (CLI, `/v1/systemone` server, vision), `LICENSE` (Apache-2.0), `evaluation/results.md` (JevBench 180/231, Brier/ECE, soup methodology); fetched via `gh api`, 2026-11-11 |
| [Hugging Face API — strands-decider-2B-qwen3.5-v1-2610][strands-decider-hf] | `license: apache-2.0`, `peft`/`lora` tags, `base_model:adapter:Qwen/Qwen3.5-2B-Base`, storage size (~234 MB); fetched via WebFetch 2026-11-11 |
| [Hugging Face docs — `transformers serve` (main)][transformers-serve-main] | `/v1/systemone` endpoint listing and worked example (`Qwen/Qwen2.5-1.5B-Instruct`), "scores the allowed answers without generating text" wording; fetched via WebFetch 2026-11-11 |
| [Hugging Face docs — `transformers serve` (v5.14.0)][transformers-serve-v5140] | Confirms `/v1/systemone` is absent from the latest tagged release's docs (version gate); fetched via WebFetch 2026-11-11 |
| [Ollama blog — decision-model support][ollama-systemone-blog] | Ollama 0.35 (2026-09-29), `/v1/systemone` endpoint, nimble (Bespoke Labs, 9B) and tev1/tev1:0.8b (Together AI) models, M5 Max latency figure; fetched via WebFetch 2026-11-11 |
| [DeepEval blog — introducing JevEval][jeveval-blog] | JevEval metric design (Noul/Score/Choice, fixed math, `ConversationalJevEval`), no benchmark numbers; fetched via WebFetch 2026-11-11 |
| [Hugging Face model card — nace-ai/drex-v2.0][drex-v2-hf] | Architecture (35B MoE, ~3B active, Kev pointer head), `LICENSE` file text ("NACE AI OPEN RAIL-M LICENSE (MODIFIED)"); fetched via WebFetch 2026-11-11 |
| [PyPI — vegaml][vegaml-pypi] | Author credit, vega-U default/readers (0.8B–27B), "classic vega" 0.8B/4B checkpoints, `POST /v1/decide` serving path, CWMI-only comparison (no Jev mention); fetched via WebFetch 2026-11-11 |

[rubric]: ../../sdlc-lcm/agent-substrate-rubric.md
[plan]: ../../plans/2026-09-27-0009-focus-shared-memory-context.md
[typesafe]: https://docs.typesafe.ai/
[issue-517]: https://github.com/qte77/ai-agents-research/issues/517
[frameworks-8]: ../frameworks/agent-frameworks-infrastructure-landscape.md#8-output-validation-guardrails--verification
[gh-copilot-decisions]: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/
[kev]: https://github.com/jaredpalmer/kev
[gliner-blog]: https://fastino.ai/blog/gliner-2-5-decide-open-weight-decision-model
[abide-home]: ../../cc-community/CC-community-tooling-landscape.md#abide-coldteadotai
[jevultrafast-home]: ../../cc-native/plugins-ecosystem/CC-web-scraping-plugins-analysis.md#alternative-mcp-options-brief
[jevgrep-home]: ../../cc-community/CC-code-tooling-landscape.md#jevgrep-dzhng
[tcu-home]: https://github.com/awlevin/typesafe-computer-use
[jevbench]: https://github.com/fstandhartinger/jevbench
[jevspawn-paper]: https://arxiv.org/abs/2610.00437
[typesafe-confidence]: https://docs.typesafe.ai/confidence
[jev-pilot]: ../infrastructure/jev-analysis.md#measured-pre-ci-code-change-gate
[jev-wrong]: ../infrastructure/jev-analysis.md#build-for-when-its-wrong
[guardrails-policy]: ../frameworks/agent-frameworks-infrastructure-landscape.md#guardrails--policy
[rerankers]: ../frameworks/agent-frameworks-infrastructure-landscape.md#rerankers
[llm-routers-open]: ../infrastructure/llm-routers-gateways-landscape.md#open--self-hostable-gateways
[llm-routers-hosted]: ../infrastructure/llm-routers-gateways-landscape.md#hosted-aggregators
[routellm-home]: https://github.com/lm-sys/RouteLLM
[notdiamond-home]: https://www.notdiamond.ai/
[judge-metrics]: ../../sdlc-lcm/agent-evaluation-metrics-landscape.md#llm-as-a-judge-quality-assessment
[brier]: ../../sdlc-lcm/agent-evaluation-metrics-landscape.md#verbalized-confidence-calibration-brier
[openai-decisions-guide]: https://developers.openai.com/api/docs/guides/decisions
[openai-decisions-ref]: https://developers.openai.com/api/reference/resources/decisions/methods/create
[openai-devday]: https://openai.com/index/devday-2026-recap/
[openai-changelog]: https://developers.openai.com/api/docs/changelog
[pplx-decider-hf]: https://huggingface.co/perplexity-ai/pplx-decider-v1.1-27b
[pplx-decider-api]: https://huggingface.co/api/models/perplexity-ai/pplx-decider-v1.1-27b
[pplx-quickstart]: https://docs.perplexity.ai/docs/decisions/quickstart
[typesafe-models]: https://docs.typesafe.ai/models
[pplx-pricing]: https://docs.perplexity.ai/docs/getting-started/pricing
[pplx-changelog]: https://docs.perplexity.ai/docs/resources/changelog
[decision-index-methodology]: https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/f4ecd9f76093e73560d25fc5a9bd316f17326790/data/methodology-v0.2.1.json
[decision-index-v021]: https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/f4ecd9f76093e73560d25fc5a9bd316f17326790/data/index-v0.2.1.json
[decision-index-current]: https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/f4ecd9f76093e73560d25fc5a9bd316f17326790/data/index.json
[decision-index-space]: https://huggingface.co/spaces/multimodalart/jev-decision-index
[pplx-ticket-triage]: https://docs.perplexity.ai/docs/cookbook/examples/decisions-api-ticket-triage/README
[pplx-action-gate]: https://docs.perplexity.ai/docs/cookbook/examples/decisions-api-action-gate/README
[pplx-browser-agent]: https://docs.perplexity.ai/docs/cookbook/examples/decisions-api-browser-agent/README
[pplx-answer-gate]: https://docs.perplexity.ai/docs/cookbook/examples/decisions-api-answer-gate/README
[msft-decision1-blog]: https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/introducing-microsoft-decision-1-in-microsoft-foundry-for-decision-and-classific/4562742
[msft-decision1-catalog]: https://ai.azure.com/catalog/models/Microsoft-Decision-1
[msft-decision1-cmdline]: https://commandline.microsoft.com/microsoft-decision-1-model-foundry/
[msft-decision1-learn]: https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision
[clef-changelog-1001]: https://developers.cloudflare.com/changelog/post/2026-10-01-clef-workers-ai/
[clef-changelog-1009]: https://developers.cloudflare.com/changelog/post/2026-10-09-clef-omni-workers-ai/
[clef-blog]: https://blog.cloudflare.com/clef-decision-models/
[clef-model-page]: https://developers.cloudflare.com/workers-ai/models/clef/
[clef-flash-model-page]: https://developers.cloudflare.com/workers-ai/models/clef-flash/
[workers-ai-pricing]: https://developers.cloudflare.com/workers-ai/platform/pricing/
[clef-hf]: https://huggingface.co/Cloudflare/clef
[clef-flash-hf]: https://huggingface.co/Cloudflare/clef-flash
[decision-eval-wf]: ../../../.github/workflows/decision-model-eval.yaml
[gold-sets]: ../../../.github/scripts/data/gold/README.md
[fastino-glide-blog]: https://fastino.ai/blog/introducing-glide-the-first-thinking-decision-model
[fastino-decision-models-explained]: https://fastino.ai/blog/decision-models-explained
[celeris-decision-blog]: https://celeris.ai/celeris-1-decision
[celeris-decisions-docs]: https://docs.celeris.ai/decisions
[celeris-pricing]: https://docs.celeris.ai/pricing
[liquid-d1-blog]: https://www.liquid.ai/blog/d1-decision-model
[liquid-d1-open-blog]: https://www.liquid.ai/blog/d1-open
[liquid-d1-ultra-blog]: https://www.liquid.ai/blog/d1-ultra
[liquid-d1-hf]: https://huggingface.co/LiquidAI/d1-3B
[liquid-d1-2b-hf]: https://huggingface.co/LiquidAI/d1-2B
[liquid-d1-omni-2b-hf]: https://huggingface.co/LiquidAI/d1-Omni-2B
[inception-decide-docs]: https://docs.inceptionlabs.ai/capabilities/decisions
[inception-pricing]: https://docs.inceptionlabs.ai/get-started/models
[nemotron-decision-hf]: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
[nemotron-decision-blog]: https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/
[koa-decisions-news]: https://www.salesforce.com/news/stories/koa-decisions-salesforce-decision-models/
[koa-decision-paper]: https://arxiv.org/abs/2609.36115
[gemini-decisions-docs]: https://ai.google.dev/gemini-api/docs/decisions-api
[gemini-decision-2-docs]: https://ai.google.dev/gemini-api/docs/models/gemini-decision-2
[gemini-changelog]: https://ai.google.dev/gemini-api/docs/changelog
[gemini-pricing]: https://ai.google.dev/gemini-api/docs/pricing
[subq-home]: https://subq.ai/
[subq-snap-blog]: https://subq.ai/subq-snap-1-3
[subq-decisions-docs]: https://docs.subq.ai/endpoints/decisions-api/
[subq-models-docs]: https://docs.subq.ai/using-the-api/models/
[solon-page]: https://sciforium.com/models/solon-1-0
[solon-hf]: https://huggingface.co/sciforium/Solon-1.0
[solon-flash-hf]: https://huggingface.co/sciforium/Solon-1.0-Flash
[bison-blog]: https://www.baseten.co/blog/meet-bison-1-and-groundhog-1/
[mammoth-report]: https://labs.baseten.co/articles/mammoth-1-and-elephant-1-frontier-decision-models
[baselabs-hf]: https://huggingface.co/baselabs
[bison-hf]: https://huggingface.co/baselabs/bison-1
[groundhog-hf]: https://huggingface.co/baselabs/groundhog-1
[mammoth-hf]: https://huggingface.co/baselabs/mammoth-1
[elephant-hf]: https://huggingface.co/baselabs/elephant-1
[joey-hf]: https://huggingface.co/baselabs/joey-1
[aa-decision-index-article]: https://artificialanalysis.ai/articles/artificial-analysis-decision-index
[aa-decision-index-methodology]: https://artificialanalysis.ai/methodology/decision-index
[aa-decision-index-leaderboard]: https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index
[strands-decider-blog]: https://strandsagents.com/blog/introducing-strands-decider/
[strands-decider-sonnet-blog]: https://strandsagents.com/blog/amazon-saves-millions-replacing-sonnet-with-strands-decider/
[strands-decider-gh]: https://github.com/strands-labs/strands-decider
[strands-decider-hf]: https://huggingface.co/StrandsAgents/strands-decider-2B-qwen3.5-v1-2610
[strands-decider-results]: https://github.com/strands-labs/strands-decider/blob/main/evaluation/results.md
[transformers-serve-main]: https://huggingface.co/docs/transformers/main/en/serve-cli/serving
[transformers-serve-v5140]: https://huggingface.co/docs/transformers/v5.14.0/serve-cli/serving
[ollama-systemone-blog]: https://ollama.com/blog/ollama-now-supports-jev-style-decision-models
[jeveval-blog]: https://deepeval.com/blog/introducing-jev-as-a-judge
[drex-v2-hf]: https://huggingface.co/nace-ai/drex-v2.0
[vegaml-pypi]: https://pypi.org/project/vegaml/
[pi-warden]: https://github.com/DevMortimer/pi-warden
[jev-router]: https://github.com/gargpratyush/jev-router
[jev-voice]: https://github.com/moritzkremb/jev-voice-browser
