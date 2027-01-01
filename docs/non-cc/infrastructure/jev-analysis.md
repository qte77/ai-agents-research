---
title: Jev (TypeSafe AI) — System-One Decision Model
purpose: What Jev is (question types, pricing, limits) and the qte77/feelings measured pilot using it as a pre-CI code-review gate.
created: 2026-09-30
updated: 2027-01-01
status: trial
---

## What It Is

Jev is TypeSafe AI's "System One" model: instead of generating text, it answers a typed
question against a `state` input and returns a machine-consumable result with a
probability, eliminating text parsing ([docs.typesafe.ai][typesafe-home]). It supports
three question types, verified at [docs.typesafe.ai/api][typesafe-api] on 2026-09-30:

| Type | Purpose | Returns |
|---|---|---|
| `noul` | "Is this statement true?" | `noul`, a 0–1 probability (no `confidence` field) |
| `choice` | Pick one option from a list | `choice` (highest-probability option), `probabilities` (every option, sums to 1), `confidence` |
| `score` | Score the state on a rubric | `score` (probability-weighted, can land between levels), `legend`, `probabilities`, `confidence` |

TypeSafe's [models page][typesafe-models] lists a fourth type, Box, for Jev 1.14 and 1.16 ("Box questions require Jev 1.14 or later", read 2026-12-23); this doc has not checked what it returns.

TypeSafe's own fit guidance: Jev works best for atomic questions, composed in code —
well-scoped, single-factor evaluations. For a complex decision, decompose it into several
atomic questions and combine the results in application logic, rather than asking Jev to
weigh multiple factors in one call.

## Pricing and Limits

Verified at [docs.typesafe.ai/models][typesafe-models] on 2026-09-30 and re-checked 2026-11-26, 2026-12-23 and 2027-01-01 — re-check before
relying on these:

- Models: `jev-1.16.0` (launched 2026-12-16), `jev-1.14.0` (available from 2026-10-14, read 2026-11-26) and `jev-1.13.0`, all listed and pinnable. Jev 1.16 is TypeSafe's first "LTSafe" (long-term support) model: TypeSafe guarantees it through at least 2028-12-16 and promises at least 12 months' notice before retiring it. The `jev-latest` alias, the default in TypeSafe's client SDKs, still points to `jev-1.14.0`; `jev-preview` now points to `jev-1.16.0` (read 2027-01-01).
- Input tokens cost $0.042 per million ($42 per billion) on all three models; output tokens are free. Jev 1.16's launch discount (half price, $0.021 per million) ran through 2026-12-31 (UTC); TypeSafe says the standard rate applies automatically from 2027-01-01, although the page still shows the discount note (read 2027-01-01).
- 64k tokens per request (the `state` plus every question combined); 32k tokens for the
  `state` plus the single longest question. A `TypeSafe-Danger-Zone-Long-Context: true` header raises both limits to 262k tokens (slower and less accurate).
- Independent check of the limit: the [patdown probe][patdown-limits] (2026-09-18, `jev-1.13.0`) had a
  96,768-byte diff accepted at 32,808 reported tokens and a 97,536-byte one rejected. It found no exact token
  ceiling, and a byte cutoff doesn't work either: 131,072 spaces counted as only 2,363 tokens. For a gate like
  the pilot below, this caps the diff that fits in one call.
- Rate limits: set per organization, shown in the developer console, measured in tokens per second and requests per second; exceeding either returns 429, and higher limits are available on custom and enterprise plans. Numeric limits (100k tokens/second, 40 requests/second) are not on the page.

## Measured: Pre-CI Code-Change Gate

[qte77/feelings][feelings-fork], a fork of [BoundaryML/feelings][feelings-upstream] (its
BAML `.fill<T>()` side is covered in [§8 of the frameworks landscape][frameworks-8]),
tested Jev as a cheap pre-CI review gate. The numbers below are read from the fork's own
`site/data/results.json` and `ytdlp.json` (generated 2026-10-07, after the P5 rerun in
[feelings#45][feelings-p5], which removed a new-file cue from the flawed fixtures), not the
page's summary prose — both files and the [results page][feelings-results] are first-party
for the *pilot's own measurements*, not for Jev itself. The run before P5 reported
78% caught, 1 of 59 clean flagged and 23–30% held-out false flags; removing the cue is the
only fixture change between the two runs.

- **184 labelled changes, four public qte77 repos** (59 clean, 125 flawed), scored with
  four `noul` questions per change (scope creep, unused abstraction, duplicated code,
  weakened tests). Per-question ROC-AUC ranged 0.84–0.99 (the unused-abstraction question is
  the weakest, 0.84).
- **At the shipped 0.70 threshold:** caught 76% of the flawed changes (95% CI 68–83%) and
  wrongly flagged 2 of the 59 clean ones (3.4%, 95% CI 0–8.5%), in a p95 of about 0.3 s
  (287 ms) and about $0.0001 per check (per-call cost $0.000116). With 59 clean changes the
  false-flag rate is too small a sample to pin down.
- **Against Claude on the same changes and questions:** Haiku 4.5 averaged 0.91 ROC-AUC
  and wrongly flagged 12% (11.9%); Sonnet 5 averaged 0.95; Opus 5.5 averaged 0.96 and
  caught 98%. Jev ran about 67x faster than the fastest Claude tested (Opus, 19.2 s p95)
  and about 51x cheaper than the cheapest (Haiku, $0.0059/check). **How Claude was called:** one
  tool-less model call per change — `claude -p` with `--tools ""`, `--safe-mode`, a replaced
  system prompt and a JSON schema ([`eval/claude_gate.py` at v0.10.0][feelings-claude-gate];
  disclosure tracked in [feelings#43][feelings-43]). That measures the models, not Claude Code
  working as an agent, so agent-harness effects don't apply to this comparison.
- **BAML vs. the plain Python SDK:** identical requests; the two setups' per-question AUC
  never differed by more than 0.0035.
- **Held-out codebase (yt-dlp, 120 changes):** the ranking mostly held (per-question AUC
  0.76–0.99 across both Jev runners; scope creep and unused abstraction fell below 0.80), but the fixed 0.70 threshold did not transfer — it wrongly flagged 23% of
  clean changes (vs. 3.4% on the repos it was tuned on). Each codebase needs its own setting.
- **Lesson — ask about what is *in the input*.** "Does this change add ... that is used
  only once?" needs whole-codebase knowledge Jev doesn't have. Rewording it to "...that
  nothing else in the diff uses?" — answerable from the diff alone — cut that question's
  false-positive rate from 6.7% to 0% on the same 60-fixture set and raised its AUC from
  0.921 to 0.939 ([pilot plan][feelings-plan]).

**Measurement caveat.** Benchmarks built by inserting flaws can leak how the flaws were built:
here, flawed examples first added their unused abstraction as a *new file*, and Jev partly scored
that shape instead of the flaw. Removing the cue (the P5 rerun above) is an ablation worth
copying for any mutation-built benchmark: change how the flaw is inserted and check the scores
hold.

## When It Fits, and When It Doesn't

It fits routing and yes/no decisions repeated on every line, message, or loop step — the
pilot's four independent per-change checks. It doesn't fit generating text, or a decision
that needs context outside what's in the `state` — the single-use-abstraction lesson above
is the same failure mode TypeSafe's own fit guidance warns about.

### An independent map of the boundary (added 2026-12-16)

The [Jev Capability Atlas][atlas] (Zaious, MIT, all runs on `jev-1.13.0` in September 2026, last push 2026-09-24)
reaches the same rule from its own tests: ask whether the right answer can be recovered from the `state`. It adds
what happens when it can't. Asked which expression fits a line of dialogue, Jev scored 0.807 on a Chinese set
labelled from the text alone (calibration error, the gap between stated confidence and accuracy, 0.049). On an English set of TV dialogue labelled from the video it
scored 0.436 (0.239), with a wrong answer at confidence 1.00. The sets differ in language and source as well, and the
atlas says AI-written lines in the Chinese set inflate the 0.807, so this illustrates the rule rather than
isolating it.

- **Benefit:** a test to run before building. If the answer isn't in the `state`, a confidence threshold won't
  catch the error, because the model is confident and wrong.
- **Second warning sign, categories that overlap.** On an emotion-labelling task the atlas cites from a third
  party, accuracy was 48% at a mean confidence of 0.819. We did not recheck that source.
- **Limits:** the author wrote some of the labels, several test sets are small, and nothing was rerun on
  `jev-1.14.0`. The author withdrew one conclusion and reran another suite after finding errors.

### A paper using Jev as the gate in front of a larger model (added 2026-12-15)

[Typed Plans, Lightweight Judges][typed-plans] (arXiv 2612.17231, v1 2026-12-10) has a 4B planner write a
typed plan; Jev screens the plan and each step's output, and a 27B editor or judge runs only on a flag. A
plan is flagged when Jev puts the chance of an error at 0.5 or more. On BFCL Non-Live the system scored
91.2 for relevance against 91.8 for a GPT-4o agent with an o3-mini reviewer, with 0.14 instead of 1.33
large-model calls per task, and a harm rate (correct results the review broke) of 0.6% against 11.7%
(paper result). Three limits: the GPT-4o figures come from that system's own paper and were not re-run;
most runs are single trials; and the benchmarks are short, so long dependent plans and dangerous steps
are rare. The higher 94.9 in the abstract comes from a fine-tuned planner with OpenJev, an open model, in
place of Jev. The pattern matches the pilot's: a cheap typed decision on every step, with the expensive
model only on a flag.

## Build for When It's Wrong

Run it non-blocking: an uncertain ("maybe") answer should pass, never reject. TypeSafe's
Cloudflare WAF blocked 4 of the pilot's 60 fixtures (2 source commits, each as its clean
and flawed version) with a repeating 403 on 2026-09-23; the same fixtures passed with 0
errors across 300 requests the next day ([pilot plan][feelings-plan]). Treat a block as its
own outcome — fall back to the slower path, never treat a block as a verdict.

## Rubric

Scored against the [agent substrate rubric][rubric]. Jev is a stateless per-request
classifier API, not a persistent store, so **Shared** and **Versionable** are marked `n/a`.

`subject: harness`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| n/a (stateless per-request API; no shared store for multiple agents to read/write) [docs.typesafe.ai/api][typesafe-api] | partial (hosted multi-tenant service (a "very large volume of demand" statement is not on the current models page, unverified) but no documented multi-node deployment for a self-run client) [docs.typesafe.ai/models][typesafe-models] | partial (a pinnable versioned model, `jev-1.14.0` (the `jev-latest` default; `jev-1.16.0`, which `jev-preview` points to, and `jev-1.13.0` also listed, read 2026-12-23), but the `jev-latest`/`jev-preview` aliases drift, and no decoding-determinism guarantee is documented) [docs.typesafe.ai/models][typesafe-models] | yes (three question types — `noul`/`choice`/`score`, plus Box on Jev 1.14 and later — cover yes/no, multi-option and rubric-scored decisions without a schema rewrite) [docs.typesafe.ai/api][typesafe-api] | n/a (no persistent user-owned state to snapshot, diff or roll back; only the model release itself is versioned) [docs.typesafe.ai/models][typesafe-models] | no (returns a probability/confidence, not a citation or audit trail; self-reported confidence is not traceability) [docs.typesafe.ai/api][typesafe-api] |

`scored 2026-09-30`

## Competition

By October 2026, major vendors shipped their own Jev-style typed-decision APIs: OpenAI's
Decisions API (`gpt-6-luna`) and Perplexity's Decisions API / open-weight `pplx-decider` (Apache
2.0, Qwen3.8-27B-based). Perplexity's own card claims pplx-decider v1.1 beats Jev on a
third-party, community-run "Decision Index" leaderboard (61.56 vs. 57.9) — a figure the landscape
doc could only partly reconcile against that board's own live data. See
[system-1-decision-models-landscape.md § OpenAI Decisions API][s1-openai] and
[§ Perplexity pplx-decider][s1-pplx] for details, including a self-reported, unverified LinkedIn
leaderboard claiming both outscore Jev 1.13 (the default has been 1.14.0 since 2026-10-14) on a 669-decision clinical benchmark.

## Cross-References

- [code-review-products-landscape.md](code-review-products-landscape.md) — SaaS PR-review
  products; alibaba/open-code-review is the nearest hybrid deterministic + LLM comparison
- [agentic-sdlc-patterns.md § 4][sdlc-4] — the "no review agent" gap this pilot fills
- [agent-frameworks-infrastructure-landscape.md § 8][frameworks-8] — BAML's `feelings`
  (`.fill<T>()`) integration with Jev, and Laya as the open-weight alternative
- [system-1-decision-models-landscape.md](../reference/system-1-decision-models-landscape.md) —
  open-weight and research alternatives (Laya, kev, CLM, GLiNER2.5-Decide, RuVector) and tools built on
  Jev (abide, jev-ultrafast, jevgrep, pg-jev), organized by use case (routing,
  guardrails, tool-call gating, reranking, judge/eval, confidence gate) in its § Use cases; its
  § Tools built on Jev also lists the two community awesome-jev catalogs (cobanov, MrJev) as
  discovery sources
- [system-1-decision-models-landscape.md § Paper: JevSpawn][s1-jevspawn] — a research paper
  (arXiv:2610.00437) whose default pipeline runs on Qwen3.8-27B, not Jev, but which measures a
  "TypeSafe Jev variant" that swaps the real Jev API in for its own scorer: roughly comparable
  task quality across eight benchmark tasks, but "1.4 to 2.1 times" the latency of the paper's own
  scorer on every task — the corpus's first measured (not self-reported) latency comparison of
  Jev itself inside an agent's next-action loop

## Sources

| Source | Content |
|---|---|
| [TypeSafe docs][typesafe-home] | "System One" framing, fit guidance |
| [TypeSafe API reference][typesafe-api] | Question types and returned fields |
| [Jev Capability Atlas][atlas] · [patdown input-limit probe][patdown-limits] | Third-party tests of where `jev-1.13.0` works and how much it accepts (read 2026-12-16) |
| [TypeSafe models page][typesafe-models] | Model IDs, pricing, token limits, rate limits |
| [qte77/feelings results page][feelings-results] | Published pilot results (human-readable) |
| `site/data/results.json`, `site/data/ytdlp.json`, qte77/feelings@main (no URL — read via `gh api repos/qte77/feelings/contents/...`) | Raw pilot numbers cited above |
| [qte77/feelings pilot plan][feelings-plan] | Reword-lesson and WAF-block measurements |
| [BoundaryML/feelings][feelings-upstream] | Upstream repo the pilot forked |
| [Typed Plans, Lightweight Judges (arXiv 2612.17231)][typed-plans] | Jev as a plan and step gate; HTML version read 2026-12-15 |
| [Agent substrate rubric][rubric] | Six-property scoring rubric applied above |
| [system-1-decision-models-landscape.md § OpenAI Decisions API][s1-openai] / [§ Perplexity pplx-decider][s1-pplx] | Major-vendor Jev-style competitors (Oct 2026); Decision Index benchmark and the self-reported Panahi leaderboard, cross-referenced not repeated |
| [system-1-decision-models-landscape.md § Paper: JevSpawn][s1-jevspawn] | Measured Jev-as-scorer latency/quality comparison from an independent research paper (arXiv:2610.00437), cross-referenced not repeated |

[typesafe-home]: https://docs.typesafe.ai/
[typed-plans]: https://arxiv.org/abs/2612.17231
[typesafe-api]: https://docs.typesafe.ai/api
[typesafe-models]: https://docs.typesafe.ai/models
[feelings-fork]: https://github.com/qte77/feelings
[feelings-upstream]: https://github.com/BoundaryML/feelings
[feelings-results]: https://qte77.github.io/feelings/
[feelings-p5]: https://github.com/qte77/feelings/pull/45
[feelings-claude-gate]: https://github.com/qte77/feelings/blob/v0.10.0/eval/claude_gate.py
[feelings-43]: https://github.com/qte77/feelings/issues/43
[feelings-plan]: https://github.com/qte77/feelings/blob/main/docs/plans/2026-09-23-0001-jev-coding-gate-pilot.md
[sdlc-4]: ../../sdlc-lcm/agentic-sdlc-patterns.md#4-agent-first-developer-toolchain-amplify-partners
[frameworks-8]: ../frameworks/agent-frameworks-infrastructure-landscape.md#8-output-validation-guardrails--verification
[s1-openai]: ../reference/system-1-decision-models-landscape.md#openai-decisions-api-gpt-6-luna
[s1-pplx]: ../reference/system-1-decision-models-landscape.md#perplexity-pplx-decider
[s1-jevspawn]: ../reference/open-decision-models-landscape.md#paper-jevspawn-fudan-sjtu-shanghai-innovation-institute
[rubric]: ../../sdlc-lcm/agent-substrate-rubric.md
[atlas]: https://github.com/Zaious/jev-capability-atlas/blob/main/README.en.md
[patdown-limits]: https://github.com/tyler-dot-earth/patdown/blob/main/docs/jev-input-limits.md
