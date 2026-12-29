---
title: CC Models Reference
source: https://platform.claude.com/docs/en/about-claude/models/overview
purpose: Descriptive reference for Claude Code's primary agentic model, the 5.x lifecycle and the per-model pricing table; the model facts behind CC-model-provider-configuration.md, which owns provider facts.
created: 2026-06-14
updated: 2026-12-29
status: reference
---

**Details:** Reference (descriptive). For *how to configure* CC against these models/providers (env vars, endpoints, gateways), see [CC-model-provider-configuration.md](CC-model-provider-configuration.md), which also owns the free-tier and OSS provider facts.

## Claude Fable 5 (CC's primary agentic model)

Claude Fable 5 (`claude-fable-5`) — Anthropic's most capable widely released model, built for complex, long-running agentic work — is selectable in CC via `/model` or `ANTHROPIC_MODEL=claude-fable-5`. Generally available on the Claude API and major clouds since 2026-06-09 ([source][fable5-intro]).

**Claude Fable 5.2** (`claude-fable-5-2`) has since superseded it as the current Fable model, listed first under "Latest models" on the models overview page — "now the default Fable model," per the CC changelog, selectable via `/model` or `ANTHROPIC_MODEL=claude-fable-5-2` as of **CC v2.1.321+** ([source][changelog]). Since the 5.6 launch the models page says "If you’re unsure which model to use, start with Claude Opus 5.6 for most workloads", and keeps Fable 5.2 "for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.6 at higher effort still fall short" ([source][models-overview], read 2026-12-24; see [Opus 5.6 and Sonnet 5.6](#opus-56-and-sonnet-56-2026-12-21)). **Claude Mythos 5.2** ships alongside it but — like Mythos 5 and 5.1 before it — stays limited-availability, gated behind Anthropic's verification programs such as the Cyber Verification Program ([source][models-overview]); Fable 5.1 and 5.2 are both generally available, not limited. The announcement says Fable and Mythos are the same underlying model: Fable carries cybersecurity and biology safeguards that let it ship to all users, and organizations pursuing cybersecurity or biomedical research can apply for Mythos through the Life Sciences and Cyber Verification Programs ([source][fable52-intro], read 2026-11-23). The Cyber Verification Program has Defense, Red Team and Specialized Access tiers, and Pro, Max, Ultra and Team plans are eligible for Defense Access only ([CVP][cvp], read 2026-12-29); during its beta the Life Sciences Verification Program runs only on Claude Enterprise, Team and the Claude Platform (API) ([LSVP][lsvp], read 2026-12-29). In Claude Code, `/access` lists the verification programs an account is in (see [CC-tools-inventory.md](CC-tools-inventory.md#documented)); its docs name only the Cyber Verification Program, so whether it shows Life Sciences membership is unverified. The Fable 5.2 announcement also says Fable 5.2's safeguards "will block most cybersecurity-related tasks" and that blocked queries get a response from Opus 4.8 (cyber) or Opus 5 (biology).

Anthropic's announcement ([source][fable52-intro], 2026-11-09) claims (vendor benchmark claims, not independently verified here) that Fable 5.2 and Mythos 5.2 are "a step above Opus 5.5 in almost all the capabilities we evaluated." Figures stated directly in the post's text (not read off its comparison table, whose column alignment this doc does not reproduce): a RoboDojo Sim score of 64.9% at Max effort (vs. 27.6% for Fable 5.1 and 29.8% for GPT-6 Astra), a BenchCAD 2.1 score of 83.5 at Max effort (vs. 65.3 for Opus 5.5 and 44.4 for Fable 5.1), and — for Mythos 5.2 — "10.2% more vulnerabilities than Claude Opus 5.5 and 14.4% more than Claude Mythos 5.1" on its internal CVE-rediscovery benchmark. The post's own table also lines Fable 5.2 up against GPT-6 Astra and Gemini 4 Carbon on a wider benchmark set; read it directly for that full matrix.

**Lineage context (dated note, 2026-12-14).** Anthropic's [2026-12-04 post by Jared Kaplan][kaplan-loss] shares Anthropic's pretraining-loss curve across Claude models (Fable 5.1 shown at an earlier internal version), responding to a published OpenAI loss trend, and argues loss is a useful research tool but a weak basis for a pacing limit: large-scale reinforcement learning (RL) raised capability with almost no change in loss. It states that most Claude models released in 2026 were trained with less than 1e26 FLOPs (vendor statement). The post notes that each lab measures loss on its own codebase, so the two scales cannot be compared. A vendor-reported cross-lab comparison against Opus 5.5 and Fable 5.2 sits in [OpenAI's GPT-6.3 Astra announcement][astra]: on Terminal-Bench 4.1 it lists Astra 67.3% at $4.40 per task, Opus 5.5 65.8% at $14.30 and Fable 5.2 65.8% at $49.98; on AA Intelligence Index v5.0.2 it lists Fable 5.2 at 64.8 above Astra at 64.0 (all vendor-reported, OpenAI's table, read 2026-12-14; not independently reproduced here).

**Hardware these models run on (dated note, 2026-11-13).** Anthropic's S-1/A, filed with the SEC on 2026-11-10, says it trains and serves Claude "natively across four major chip families (AWS Trainium, Google TPUs, NVIDIA GPUs, and AMD GPUs)" and treats that capacity as "a single, fungible pool from multiple strategic partners" ([source][s1a]). The filing also says: "By leveraging Claude, our engineering teams can now bring new chip platforms into production more quickly." It contrasts "intense engineering effort over many months" in the past with "a fraction of the time it once took" now, but gives no figure for the new duration. A chart shared on X on 2026-11-11 puts a number on it for Mythos on AMD hardware. That number isn't in the filing's text, and this note hasn't traced the chart to an Anthropic source, so it doesn't repeat it. AMD's 2026-07-22 release covers deploying up to 2 GW of Instinct MI450 Series GPUs in Helios racks, with the first gigawatt starting in the first half of 2027. The release says the deal "builds on Anthropic's existing use of AMD Instinct™ MI355X GPUs" and that the teams "will use Claude to optimize workloads for AMD Instinct GPUs and accelerate ROCm software development" ([source][amd-release]). Neither source mentions CUDA.

| Property | Value |
| -------- | ----- |
| Model ID | `claude-fable-5` |
| Context / max output | 1M tokens (default) / 128K tokens ([source][models-overview]) |
| Pricing | $10 / MTok input, $50 / MTok output — see the full current per-model table below ([source][models-pricing]) |
| Thinking | Adaptive only, always on (`thinking: disabled` unsupported); tune depth with `CLAUDE_CODE_EFFORT_LEVEL` / effort `low`–`xhigh`/`max` ([source][fable5-intro]) |

CC-relevant caveats ([source][fable5-intro]):

- **New tokenizer** (introduced with Opus 4.7, shared with Opus 4.8): the same text is roughly 1×–1.35× the tokens of pre-4.7 models (varies by content) — re-baseline cost and `CLAUDE_CODE_MAX_OUTPUT_TOKENS` expectations. Token counts are roughly unchanged when moving between Opus 4.7/4.8 and Fable 5. The [pricing page][models-pricing] independently describes this same newer tokenizer (Claude 4.7 and later models, and Claude Mythos Preview) as producing "approximately 30% more tokens for the same text" than the tokenizer used by Claude Sonnet 4.6 and earlier models — a second, corroborating source for the same effect.
- **`refusal` stop reason**: safety classifiers may decline a request as a successful HTTP 200 (not an error); plan for refusal handling and fallback to another model.
- **30-day data retention required** — not available to zero-data-retention orgs.
- **CC plan access** (per the in-product `/model` notice, 2026-06): included in Claude plan limits through 2026-06-22; from 2026-06-22 it continues via usage credits.

## Claude 5.x lifecycle, defaults and Fable 5.2 breaking changes

Documented on the per-model overview pages, the Fable 5.2 migration guide and the model-deprecations page, all read 2026-11-23 ([Fable 5.2][fable52-overview], [Opus 5.5][opus55-overview], [Sonnet 5.5][sonnet55-overview], [migration guide][fable52-migration], [deprecations][deprecations]). Fable 5.2, Opus 5.5 and Sonnet 5.5 list a 1M-token context window, 128K max output and a Jun 2026 knowledge cutoff. The Haiku 5.5 row comes from its [overview page][haiku55-overview] and the deprecations page, read 2026-12-11; the overview page also lists a 1M-token window and 128K max output. The Opus 5.6 and Sonnet 5.6 rows come from their overview pages and the deprecations page, read 2026-12-24 ([Opus 5.6][opus56-overview], [Sonnet 5.6][sonnet56-overview]); both list a 1M-token window, 128K max output and an Oct 2026 knowledge cutoff.

| Model | Released | Retirement | Default effort | Thinking | Batch output (beta) |
| --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 (`claude-fable-5-2`) | 2026-11-09 | not sooner than 2027-11-09 | high | adaptive, always on | not listed on its page |
| Claude Opus 5.6 (`claude-opus-5-6`) | 2026-12-21 | not sooner than 2027-12-21 | medium | adaptive, always on | not listed on its page |
| Claude Sonnet 5.6 (`claude-sonnet-5-6`) | 2026-12-21 | not sooner than 2027-12-21 | medium | adaptive, always on | not listed on its page |
| Claude Opus 5.5 (`claude-opus-5-5`) | 2026-09-22 | not sooner than 2027-09-22 | medium | adaptive, always on | 300K tokens |
| Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 2026-09-28 | not sooner than 2027-09-28 | high | adaptive; lowest setting `between_tools` (no up-front thinking), usable at high effort or below | 300K tokens |
| Claude Haiku 5.5 (`claude-haiku-5-5`) | 2026-10-07 | not sooner than 2027-10-07 | medium | adaptive, on by default | 300K tokens |

- **300K batch output** needs the `output-300k-2026-03-24` beta header on the Message Batches API; the Opus 5.5, Sonnet 5.5 and Haiku 5.5 pages state it. The Opus 5.6 and Sonnet 5.6 pages do not mention it (read 2026-12-24).
- **Cache minimum**: 512 tokens on Opus 5.5 and Sonnet 5.5 (their pages), and on Fable 5.2, Mythos 5.2, Opus 5.6 and Sonnet 5.6 per the [caching docs][caching-docs] (5.6 read 2026-12-24) (see [CC-prompt-caching-behavior.md](../context-memory/CC-prompt-caching-behavior.md#minimum-cacheable-prefix)).
- **Fable 5.2 pricing re-read**: the overview page matches the [pricing table below](#model-pricing-current-lineup). Batch is $4 / $20 and fast mode (up to 2.5x token generation speed, per the announcement) is $16 / $80 per MTok (what's-new page, 2026-11-23). Opus 5.5 and Sonnet 5.5 rows also match their pages.
- **Data retention**: Fable 5.2 and Mythos 5.2 require 30-day retention and are not available under zero data retention unless Anthropic expressly authorizes it; on the Claude API a request from an org or workspace without 30-day retention returns a 400. Priority Tier is not supported on either. Opus 5.6 also "requires 30-day data retention unless your organization is eligible to use it with zero data retention", and on the Claude API a request that doesn't meet this returns a 400 ([Opus 5.6 page][opus56-overview], read 2026-12-24); the Sonnet 5.6 page states no such requirement. The [changelog entry][cl-opus56-retention] (2026-12-21, updated 2026-12-22, read 2026-12-29) adds that nothing changes on Free, Pro, Max and Ultra, Claude Code included; enterprise customers can use Opus 5.6 with zero data retention on the Claude Platform or through cloud partners; self-serve Platform customers' data is kept 30 days and then deleted, except in limited cases; and Enterprise Frontier Safeguards (EFS), where the customer encrypts and stores its own data, is recommended but not required.
- **Rate limits**: Fable 5.2 has its own limit, separate from the one Fable 5.1 and Fable 5 share; Mythos 5.2 shares one combined limit with Mythos 5.1 and Mythos 5.

**Breaking changes from Fable 5.1 (documented, migration guide).** Four can break code:

1. **Prefix check.** Each request is checked: if `system`, `tools` or earlier messages changed since a thinking block was produced and that block is sent back, the API returns a 400 ("The block is bound to a different conversation"). Retrying unchanged does not help. Claude Code, claude.ai, Managed Agents and the Agent SDK manage history themselves, so nothing changes for them. The `thinking-binding-controls-2026-08-01` beta header with `thinking.block_binding.prefix_mismatch_behavior: "drop_block"` drops the affected blocks instead; the guide calls that a stopgap because dropped blocks can raise output tokens. For the cache angle see [CC-prompt-caching-behavior.md](../context-memory/CC-prompt-caching-behavior.md#api-level-invalidation-platform-docs).
2. **Thinking blocks are model- and account-bound.** On the Claude API and Google-managed Claude Models on Google Cloud, Fable 5.2 and Mythos 5.2 read many earlier models' blocks (including Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.1), but no other model reads theirs; the API drops unreadable blocks (request succeeds, dropped blocks not billed), so a router or refusal fallback to another model continues without that reasoning. Blocks also work only in the account that produced them or a linked account.
3. **`computer_20251124` returns a 400** on every platform except Amazon Bedrock; use the `computer_toolset_20260801` toolset.
4. **Advisor pairing**: see [CC-advisor-tool-analysis.md](CC-advisor-tool-analysis.md#pairing-summary).

Settings unchanged from Fable 5.1 per the guide: thinking cannot be disabled (`disabled` and manual `budget_tokens` return 400), assistant prefill returns 400, `temperature`, `top_p` and `top_k` should be omitted, and forced `tool_choice` (`any` or `tool`) returns 400 (relative to Fable 5 this one is breaking). Behavior notes from the same guide (Anthropic's own testing): prompt lines asking for less thinking do not stop thinking at medium effort and above, and at xhigh or max in an agentic coding product the model was seen starting subagents to review its own work. Permitted refusal-fallback targets for Fable 5.2 are Opus 4.8 and Opus 5.

**Deprecations (deprecations page, 2026-11-23).** `claude-sonnet-4-5-20250929` (and the undated `claude-sonnet-4-5`) retired 2026-11-30 on Anthropic-operated platforms (still available as a deprecated model on Amazon Bedrock); the page now names `claude-sonnet-5-6` as the replacement (read 2026-12-24). `claude-mythos-preview` is listed as deprecated since 2026-06-09 with its retirement date "to be announced"; it has no announced end-of-life date on that page. The same page has a 2026-11-23 entry deprecating `claude-opus-4-5-20251101` (and the undated `claude-opus-4-5`), retiring 2027-01-22; the page now names `claude-opus-5-6` or `claude-opus-5-5` as the replacement (read 2026-12-24). Claude Code 2.1.353 warns that Claude Opus 4.1 retires on Bedrock on 2027-01-08 (it was retired on Vertex on 2026-09-14) and points to `/model` ([changelog][changelog], read 2026-12-19).

### Opus 5.6 and Sonnet 5.6 (2026-12-21)

- **Claude Code:** v2.1.354 makes them the default Opus and Sonnet models "on most plans and providers". Opus 5.5 and Sonnet 5.5 picks saved to an account move to 5.6, while model IDs in settings stay; `/model claude-opus-5-5` goes back. Effort starts at medium on both, and a level or auto-compact window saved for the 5.5 models does not carry over. On Enterprise plans the 5.6 models are off until an admin turns them on, and "the default stays on Opus 5.5 for now". The new default Opus requires data retention unless the org is confirmed for zero data retention; `ANTHROPIC_DEFAULT_OPUS_MODEL` keeps Opus 5.5 ([changelog][changelog], read 2026-12-24). The same entry changes defaults per provider (Bedrock regions and Mantle, Foundry, Google Cloud, the Claude apps gateway); those are not yet recorded in [CC-model-provider-configuration.md](CC-model-provider-configuration.md).
- **Claude apps:** "both models are available on all paid plans and surfaces, and free users have access to Sonnet 5.6 by default" ([announcement][opus56-intro], read 2026-12-24). The [Opus page][opus-page] lists Opus 5.6 for Pro, Max, Ultra and Team, and for Enterprise where the organization has turned it on.
- **Fast mode:** Opus 5.6 fast mode costs $8 / $40 per MTok; the [pricing page][models-pricing] scopes that price to Claude Models on Google Cloud (Anthropic managed). The Opus page says it is available on Claude Models on Google Cloud (Anthropic managed and Google managed) and "coming soon to the Claude Platform" (read 2026-12-24). CC 2.1.354 adds Opus 5.6 fast mode on Google Cloud's Agent Platform (Vertex) and keeps new fast-mode sessions in the terminal and VS Code on Opus 5.5 where Opus 5.6 can't run fast. [CC-fast-mode-analysis.md](CC-fast-mode-analysis.md) does not cover 5.6 yet.
- **Safeguards:** they cover biology, cybersecurity, LLM pretraining research and cryptography; "in most cases, the safeguards will redirect certain requests to an earlier model", and Anthropic held back the general release of Opus 5.6 to strengthen some of them ([announcement][opus56-intro]). The announcement names the targets: biology requests blocked on Opus 5.6 go to Opus 5 and on Sonnet 5.6 to Sonnet 5.5; cryptography queries go to Opus 5.5 and Sonnet 5.5. The [Opus][opus-page] and [Sonnet][sonnet-page] product pages say a flagged request may fall back to "a previous Opus model" or "a previous Sonnet model".
- **API changes (Claude changelog, 2026-12-21, read 2026-12-29):**
  - **Structured Outputs v2 (breaking, Opus 5.6 and Sonnet 5.6):** JSON outputs and strict tool use no longer guarantee a schema match. A response that cannot match ends with the stop reason `schema_enforcement_failed`; on Amazon Bedrock the request returns a 400 instead "for now", so code has to handle both ([changelog][cl-so-v2]). The [troubleshooting page][so-troubleshoot] adds that this stop comes back as HTTP 200 and is billed, that the content can be empty or cut short, and that JSON should be parsed only when `stop_reason` is `end_turn`, and a strict tool's input only at `tool_use`. At `schema_enforcement_failed`, discard the response, don't run its tool calls, and resend; the SDK doesn't retry. In Python and TypeScript, `parse()` raises if the JSON is cut short and returns no parsed output when there is no text block.
  - **Thinking summaries no longer stream on 5.6:** each summary arrives when its thinking block finishes, while the response text still streams; for progress displays the entry points to a streamed token count (beta). Earlier models are unchanged ([changelog][cl-thinking-summaries]).
  - **Sonnet 5.6 thinking is always on (breaking from Sonnet 5.5):** `thinking.type: "between_tools"` returns a 400; use `adaptive` and lower `output_config.effort` to cut thinking, which is billed as output tokens ([changelog][cl-sonnet56-thinking]).
- **Benchmarks:** the announcement compares both models with Opus 5.5 and Sonnet 5.5 across effort levels; these are vendor claims, not reproduced here.

## Model Pricing (current lineup)

Per-model USD pricing from the [pricing page][models-pricing] (checked 2026-11-26), all rates per million tokens (MTok):

| Model | Input | 5m cache write | 1h cache write | Cache hit | Output |
| --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 | $8 | $10 | $16 | $0.20 (0.025x) | $40 |
| Claude Mythos 5.2 (limited availability) | $8 | $10 | $16 | $0.20 (0.025x) | $40 |
| Claude Fable 5.1 | $10 | $12.50 | $20 | $0.25 (0.025x) | $50 |
| Claude Mythos 5.1 (limited availability) | $10 | $12.50 | $20 | $0.25 (0.025x) | $50 |
| Claude Fable 5 | $10 | $12.50 | $20 | $1 (0.1x) | $50 |
| Claude Mythos 5 (limited availability) | $10 | $12.50 | $20 | $1 (0.1x) | $50 |
| Claude Opus 5.6 (read 2026-12-24) | $4 | $5 | $8 | $0.20 (0.05x) | $20 |
| Claude Opus 5.5 | $4 | $5 | $8 | $0.20 (0.05x) | $20 |
| Claude Opus 5 | $5 | $6.25 | $10 | $0.50 (0.1x) | $25 |
| Claude Opus 4.8 | $5 | $6.25 | $10 | $0.50 (0.1x) | $25 |
| Claude Opus 4.7 | $5 | $6.25 | $10 | $0.50 (0.1x) | $25 |
| Claude Opus 4.6 | $5 | $6.25 | $10 | $0.50 (0.1x) | $25 |
| Claude Opus 4.5 (deprecated 2026-11-23, retires 2027-01-22) | $5 | $6.25 | $10 | $0.50 (0.1x) | $25 |
| Claude Sonnet 5.6 (read 2026-12-24) | $2 | $2.50 | $4 | $0.10 (0.05x) | $10 |
| Claude Sonnet 5.5 | $2 | $2.50 | $4 | $0.10 (0.05x) | $10 |
| Claude Sonnet 5 | $2 | $2.50 | $4 | $0.20 (0.1x) | $10 |
| Claude Sonnet 4.6 | $3 | $3.75 | $6 | $0.30 (0.1x) | $15 |
| Claude Sonnet 4.5 | $3 | $3.75 | $6 | $0.30 (0.1x) | $15 |
| Claude Haiku 5.5 (≤100,000-token prompts) | $0.10 | $0.125 | $0.20 | $0.01 (0.1x) | $0.50 |
| Claude Haiku 5.5 (>100,000-token prompts) | $0.50 | $0.625 | $1 | $0.05 (0.1x) | $2.50 |
| Claude Haiku 4.5 | $1 | $1.25 | $2 | $0.10 (0.1x) | $5 |

Cache-hit multiplier is 0.025x base input on Fable 5.2/Mythos 5.2/Fable 5.1/Mythos 5.1, 0.05x on Opus 5.6/Sonnet 5.6/Opus 5.5/Sonnet 5.5, and the standard 0.1x on every other model above.

**Claude Sonnet 5's $2/$10 per-MTok input/output price is now the standard rate, not introductory pricing.** Per the pricing page's footnote, this rate was "announced at launch as introductory pricing through August 31, 2026, is now the standard price. The previously scheduled increase to $3/$15 per million input/output tokens on September 1, 2026 will not occur."

## Free-Tier & OSS Provider Reference

Moved 2026-11-23: provider facts (endpoints, auth, free tiers, which models each provider serves) now live in one place, [CC-model-provider-configuration.md § Free-tier and OSS inference providers](CC-model-provider-configuration.md#free-tier-and-oss-inference-providers) and the provider sections around it. This doc keeps model facts only: IDs, pricing, lifecycle.

## Cross-References

- [CC-model-provider-configuration.md](CC-model-provider-configuration.md) — how to point CC at these models and at other providers (env vars, endpoints, free tiers, gateways, decision matrix)

## References

- [Anthropic — Introducing Claude Fable 5 & Mythos 5][fable5-intro]
- [Anthropic — Introducing Claude Fable 5.2 & Mythos 5.2][fable52-intro]
- [Anthropic — Models Overview][models-overview]
- [Anthropic — Claude Fable 5.2 overview][fable52-overview], [Opus 5.5 overview][opus55-overview], [Sonnet 5.5 overview][sonnet55-overview], [Haiku 5.5 overview][haiku55-overview] (read 2026-12-11), [Fable 5.2 migration guide][fable52-migration] and [Model deprecations][deprecations] (read 2026-11-23)
- [Anthropic — Pricing][models-pricing]
- [Anthropic — Introducing Claude Opus 5.6 and Sonnet 5.6][opus56-intro], [Claude Opus page][opus-page], [Claude Sonnet page][sonnet-page], [Opus 5.6 overview][opus56-overview] and [Sonnet 5.6 overview][sonnet56-overview] (read 2026-12-24)
- Claude changelog entries for 5.6 (2026-12-21): [Structured Outputs v2][cl-so-v2], [thinking summaries][cl-thinking-summaries], [Sonnet 5.6 thinking always on][cl-sonnet56-thinking], [Opus 5.6 data retention][cl-opus56-retention]; [structured outputs troubleshooting][so-troubleshoot] (all read 2026-12-29)
- [Claude Code CHANGELOG.md][changelog] — `v2.1.321` adds `claude-fable-5-2` as the default Fable model
- [Anthropic — Measuring model capabilities for pacing the frontier (Kaplan, 2026-12-04)][kaplan-loss]; [OpenAI — Introducing GPT-6.3 Astra][astra] (vendor-reported benchmark table, read 2026-12-14)
- [Anthropic PBC — Form S-1/A (SEC EDGAR, filed 2026-11-10)][s1a] — multi-chip compute approach, fungible compute pool
- [AMD — AMD and Anthropic strategic partnership (2026-07-22)][amd-release] — MI450 Series deployment, existing MI355X use

[fable5-intro]: https://platform.claude.com/docs/en/about-claude/models/introducing-claude-fable-5-and-claude-mythos-5
[fable52-intro]: https://www.anthropic.com/claude-fable-and-mythos-5-2
[cvp]: https://support.claude.com/en/articles/14604842-cyber-verification-program
[lsvp]: https://support.claude.com/en/articles/16975617-what-is-the-life-sciences-verification-program
[models-overview]: https://platform.claude.com/docs/en/about-claude/models/overview
[fable52-overview]: https://platform.claude.com/docs/en/models/fable-5-2/overview
[opus55-overview]: https://platform.claude.com/docs/en/models/opus-5-5/overview
[sonnet55-overview]: https://platform.claude.com/docs/en/models/sonnet-5-5/overview
[haiku55-overview]: https://platform.claude.com/docs/en/models/haiku-5-5/overview
[opus56-overview]: https://platform.claude.com/docs/en/models/opus-5-6/overview
[sonnet56-overview]: https://platform.claude.com/docs/en/models/sonnet-5-6/overview
[opus56-intro]: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
[opus-page]: https://www.anthropic.com/claude/opus
[sonnet-page]: https://www.anthropic.com/claude/sonnet
[fable52-migration]: https://platform.claude.com/docs/en/models/fable-5-2/migration-guide
[deprecations]: https://platform.claude.com/docs/en/about-claude/model-deprecations
[caching-docs]: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
[models-pricing]: https://platform.claude.com/docs/en/about-claude/pricing
[changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[s1a]: https://www.sec.gov/Archives/edgar/data/2130357/000162828026072484/anthropicpbc-sx1ax2.htm
[amd-release]: https://newsroom.amd.com/news/amd-anthropic-strategic-partnership/
[kaplan-loss]: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
[astra]: https://openai.com/index/introducing-gpt-6-3-astra/
[cl-so-v2]: https://claude.com/changelog/structured-outputs-v2
[cl-thinking-summaries]: https://claude.com/changelog/thinking-summaries-no-longer-stream
[cl-sonnet56-thinking]: https://claude.com/changelog/claude-sonnet-5-6-thinking-always-on
[cl-opus56-retention]: https://claude.com/changelog/claude-opus-5-6-data-retention
[so-troubleshoot]: https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting
