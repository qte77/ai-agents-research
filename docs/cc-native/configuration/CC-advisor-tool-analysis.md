---
title: CC Advisor Tool Analysis
purpose: First-party analysis of Anthropic's advisor tool — a server-executed API beta that lets an executor model consult a stronger advisor model mid-request — and its Claude Code /advisor surface.
created: 2026-10-26
updated: 2027-01-01
status: assess
---

**Details:** Anthropic API feature, beta; behavior, pricing, and availability may change. The Claude Code advisor is deprecated: the Claude Code docs give January 5, 2027 UTC as the turn-off date for Claude subscriptions and Anthropic Console accounts, and January 20, 2027 UTC for Enterprise organizations billed through AWS Marketplace and for Claude Platform on AWS and Claude Models on Google Cloud (with Claude Code v2.1.353 or later); `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` keeps it on for now (v2.1.353 or later; [advisor-cc], read 2027-01-01). Anthropic names no single successor; see [Deprecation notice](#deprecation-notice-observed-2026-12-19). The API beta tool shows no end date (read 2027-01-01).

## What It Is

The advisor tool is a beta Anthropic API feature (beta header `advisor-tool-2026-03-01`, tool `type: "advisor_20260301"`, `name: "advisor"`) that lets a faster **executor model** pause mid-generation and consult a stronger **advisor model**, inside a single `/v1/messages` request. The advisor receives the executor's full transcript — system prompt, tool definitions, prior turns and tool results, and the text produced so far in the current turn — runs under its own Anthropic-supplied system prompt, and "runs without tools and without context management." Its thinking blocks are dropped before the result returns; "only the advice text reaches the executor" ([advisor-tool-api]). Claude Code exposes the same mechanism as the `/advisor` slash command, layered on top of this API tool ([advisor-cc]).

The advisor "fits long, multi-step tasks where most turns are routine but plan quality determines the outcome" — large refactors, debugging sessions where an error keeps recurring, and tasks that benefit from an independent check before being declared done ([advisor-cc]).

## API mechanics

### How a call happens

1. The executor emits a `server_tool_use` block (`name: "advisor"`, empty `input`) — the executor decides timing, the server supplies the advisor's context.
2. Anthropic runs a separate advisor inference server-side against the full transcript.
3. The advice returns as an `advisor_tool_result` block; the executor continues generating.

All of this happens inside one `/v1/messages` request, with no extra round trip — the exception is a turn that pauses mid-call, resumed with a follow-up request. Sub-inference does not stream: "the advisor sub-inference does not stream" — the executor's SSE stream pauses (idle `ping` keepalives roughly every 30s) and the full `advisor_tool_result` arrives in one `content_block_start` event ([advisor-tool-api]).

### Tool parameters

| Parameter | Type | Default | Description |
|---|---|---|---|
| `type` | string | required | Must be `"advisor_20260301"` |
| `name` | string | required | Must be `"advisor"` |
| `model` | string | required | Advisor model ID; billed at that model's rates |
| `max_uses` | integer | unlimited | Cap on advisor calls in a single turn (a turn can span several requests); not a conversation-level cap |
| `max_tokens` | integer | advisor's output cap | Caps advisor output (thinking + text) per call; minimum 1024 |
| `caching` | object \| null | off (`null`) | `{"type": "ephemeral", "ttl": "5m" \| "1h"}` — advisor-side transcript caching |

There is no conversation-level cap built into the tool: "the advisor tool has no built-in conversation-level cap. To limit advisor calls across a conversation, count them client-side" ([advisor-tool-api]).

### Pairing summary

"The advisor must be Claude Sonnet 4.6 or a more capable model, and it must be at least as capable as the executor" — models of equal capability (e.g. Opus 4.7 and Opus 4.8) can advise each other. An invalid pair returns `400 invalid_request_error` naming the unsupported combination ([advisor-tool-api]). The published compatibility table has 12 executor entries covering 14 models (Fable 5.1/Mythos 5.1 and Fable 5/Mythos 5 share entries). The floor is capability, not model family: Claude Haiku 5.5 is an accepted advisor for Haiku 5.5, Sonnet 5, Opus 4.6, Sonnet 4.6 and Haiku 4.5 executors, while Claude Haiku 4.5 appears only as an executor (table read 2026-11-08). Seven newer executors as of the 2026-11-08 read (Sonnet 5.5, Fable 5.1, Mythos 5.1, Opus 5.5, Opus 5, Fable 5, Mythos 5) "pair only with advisors that return the encrypted form, so on those executors the advice text isn't readable in the response" — their accepted advisors return `advisor_redacted_result` (`encrypted_content`) rather than the plaintext `advisor_result` (`text`) that e.g. `claude-opus-4-8` returns. Eight advisors (those seven plus Haiku 5.5) returned the encrypted form then; by 2026-11-23 the page lists ten, adding Fable 5.2 and Mythos 5.2, and Fable 5.2 and Mythos 5.2 executors are added to the encrypted-only group. Every other advisor model returns plaintext.

**Fable 5.2 / Mythos 5.2 executors (re-read 2026-11-23).** The [Fable 5.2 migration guide][fable52-migration] and the current compatibility table add a stricter rule: a Fable 5.2 or Mythos 5.2 executor accepts only Fable 5.2 or Mythos 5.2 as its advisor, and any other advisor, Fable 5.1 and Mythos 5.1 included, returns `400 invalid_request_error`. Moving an executor to Fable 5.2 therefore means changing the model in the advisor tool definition in the same change. That is an edit to `tools`, so make it in new conversations: a request that sends earlier thinking blocks back after the change fails the [prefix check](CC-models-reference.md#claude-5x-lifecycle-defaults-and-fable-52-breaking-changes) unless `prefix_mismatch_behavior` is `"drop_block"`. In the other direction, Fable 5.2 is an accepted advisor for every executor entry in the table, so keeping the executor and upgrading only the advisor to `claude-fable-5-2` is the low-friction path. A Fable 5.2 advisor returns its advice encrypted. Managed Agents advisors follow the same pairing rule. As of the 2026-11-23 read, the compatibility table has 13 executor entries (a Fable 5.2 and Mythos 5.2 entry was added), covering 16 models. The announcement also describes Fable 5.2 as able to act as Advisor or Orchestrator ([announcement][fable52-intro]).

### Errors

A failed call returns `advisor_tool_result_error` with one of seven `error_code` values (`max_uses_exceeded`, `too_many_requests`, `overloaded`, `prompt_too_long`, `execution_time_exceeded`, `model_not_found`, `unavailable`). "The executor receives the error and continues without further advice. The request itself does not fail" ([advisor-tool-api]).

## Billing & usage accounting

Top-level `usage` fields reflect executor tokens only. Advisor tokens appear separately in the `usage.iterations[]` array, tagged `"type": "advisor_message"` (vs. `"type": "message"` for executor iterations), each billed at the advisor model's own rates. Advisor output is "typically 400 to 700 text tokens, or 1,400 to 1,800 tokens total including thinking" ([advisor-tool-api]).

Caching the advisor's own transcript (the tool's `caching` param) "breaks even at roughly three advisor calls" — the cache write costs more than it saves below that, and pays off from there via non-zero `cache_read_input_tokens` on the second and later `advisor_message` iterations. Keep the setting constant across a conversation to avoid cache misses.

Priority Tier is per-model: "a Priority Tier commitment on the executor model does not extend to the advisor" — advisor calls run at Priority Tier only if the organization separately holds a commitment on the advisor model. Batch processing is supported, with `usage.iterations` reported per batch item ([advisor-tool-api]).

## Claude Code surface

Claude Code exposes the API tool as `/advisor`:

- `/advisor [model]` — picker with no argument, or set directly (e.g. `/advisor opus`); saved to the `advisorModel` setting and persists across sessions.
- `/advisor off` — turns it off.
- `--advisor <model>` flag — single-session override; Claude Code "doesn't list `--advisor` in `claude --help`."
- `advisorModel` setting — persistent default in the settings file.

`/advisor` works non-interactively (`-p`), in the Agent SDK, the desktop app, and over Remote Control only on **Claude Code v2.1.260+**. Other version gates: **Fable 5.1 requires v2.1.257+**; **Sonnet 5.5 as advisor for an Opus 4.7/4.8 main model requires v2.1.287+**; **Haiku 5.5 as main model or advisor requires v2.1.293+**; **Fable 5.2 requires v2.1.321+**; on Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed) the advisor requires **v2.1.300+** ([advisor-cc], checked 2026-11-26).

Setting `CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1` disables the advisor entirely: `/advisor` becomes unavailable, any configured `advisorModel` is ignored, and `--advisor` is accepted but has no effect. Claude Code turns the advisor on through a feature flag it fetches from Anthropic; a session with flag-fetching disabled (e.g. `DISABLE_TELEMETRY`) keeps the advisor off regardless of configuration, unless it runs on Claude Platform on AWS or Claude Models on Google Cloud (Anthropic managed), where the advisor does not need the fetched flag ([advisor-cc], checked 2026-11-26). On the Anthropic API, the page now says `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` lets the advisor run without the fetched flag (read 2027-01-01). Subagents inherit the configured advisor and apply the same pairing check against their own model.

**Caching interaction**: toggling `/advisor` mid-session does not invalidate the main model's prompt cache (unlike switching models) — the cached prefix stays intact, and the advisor's returned guidance is cached as part of the transcript on later turns. The advisor model's own read of the conversation is never cached: "each advisor call processes the full transcript anew, with no reuse between calls" ([advisor-cc]). "There is no setting to cap or force advisor calls" from Claude Code either — ask for more or fewer consultations in the prompt itself.

**Fable billing & billing split**: on plans where Fable usage bills to usage credits, selecting Fable as the advisor needs a one-time consent (given via `/model fable`). Before that consent, Claude Code doesn't apply Fable as the advisor and points you to `/model fable` instead — via `/advisor fable`, a notification (interactive sessions), or an exit-at-launch message (`claude --advisor fable`, except a background session, which starts without the advisor instead of exiting). With API billing, advisor tokens bill at the advisor model's own rates; on subscription plans, advisor usage counts toward the plan's usage limits, except a Fable advisor still bills to usage credits.

**What you see during a session**: the transcript shows an `Advising` line with the advisor model name while the call is in progress. On completion it reports one of three outcomes: `Reviewed` (press `Ctrl+O` to read the guidance), `Advisor declined to advise on this request` (reason via `Ctrl+O` if given), or `Advisor unavailable (<error_code>)`. Claude generally follows the advisor's guidance but surfaces a conflict rather than following it unconditionally when its own evidence — a failed step, contradicting file contents — disagrees with a specific claim.

**Common model pairings** (a curated subset of the API's compatibility table, per the Claude Code docs): Sonnet main + Opus advisor (escalate planning, ambiguous failures, and completion checks); Sonnet main + Fable advisor (needs Fable access); Haiku main + Opus advisor (lowest-cost main with strong planning, costing more than Haiku alone but less than switching the main model up); Opus main + Opus advisor (independent check for high-stakes work); Fable main + Fable advisor (the ceiling pairing — Claude Code doesn't apply an Opus or Sonnet advisor to a Fable main model); Sonnet main + Sonnet advisor (a cheap check for routine oversights).

### Deprecation notice (observed 2026-12-19)

- **What was seen:** on 2026-12-19 the Claude Code interface showed the owner of this repo the notice "Advisor is deprecated and turns off on January 5 · /advisor". The notice gives no year; 2027 is inferred, because it was seen in December 2026.
- **What the binary shows:** the 2.1.353 binary carries the start of that notice ("Advisor is deprecated and turns off on "), a status line beginning "Advisor (deprecated) is on and", and an `advisor_deprecated_notice` event name. The 2.1.352 binary has none of them (string extraction, CC 2.1.352 and 2.1.353). No date follows that text in the binary, so the date is probably supplied at run time (inferred); the binary still carries the "experimental" notice beside the "deprecated" one, so which notice a user sees is likely decided by a fetched flag (inferred).
- **Now stated (read 2026-12-24):** a Claude changelog entry dated 2026-12-21 ([advisor-off]) says: "Starting January 5, 2027, the experimental advisor feature turns off in the Claude Code CLI, Claude Desktop, and VS Code when you use Claude Code through Anthropic's own API and apps, except Claude Enterprise in AWS Marketplace." Its reason: "Models have become much more capable since we introduced the advisor"; for a second opinion it suggests asking Claude to use a subagent with the stronger model. "For now, you can turn the advisor back on with an environment variable"; the entry does not name it in its text, and we did not read the docs page it links until 2027-01-01 (below). It says nothing about the API beta tool. This settles the year left open above.
- **What no source stated at the time (all read 2026-12-19):** the Claude Code changelog through 2.1.353 ([changelog]) has no advisor deprecation; its latest advisor entry is a 2.1.347 cache-accounting fix. Neither the Claude Code advisor page ([advisor-cc], still "experimental", no end date) nor the API page ([advisor-tool-api], still beta, read in full) mentions a deprecation, and neither does the API [model deprecations][model-deprecations] page.
- **Docs page now (read 2027-01-01):** the Claude Code advisor page ([advisor-cc]) carries a warning that the advisor "is deprecated and turns off" on January 5, 2027 UTC for Claude subscriptions and Anthropic Console accounts, or January 20, 2027 UTC for Enterprise organizations billed through AWS Marketplace; and on January 20, 2027 UTC for Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed) with Claude Code v2.1.353 or later. So the AWS Marketplace case is a later date, not a lasting exception. Setting `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` and restarting turns the advisor back on (v2.1.353 or later); `CLAUDE_CODE_DISABLE_ADVISOR_TOOL` is the separate off switch.
- **Successor:** Anthropic names no replacement feature. The docs page's main recommendation is "choosing a single strong model with `/model`", because Claude Code "has been optimized to run without Advisor"; its "When to use" section also points to `opusplan` and subagents "for other ways to get a second opinion" ([advisor-cc]). The changelog entry suggests asking Claude to use a subagent with the stronger model for a second opinion ([advisor-off]). A subagent's `model` field takes an alias (`sonnet`, `opus`, `haiku`, `fable`), a full model ID or `inherit` ([sub-agents], read 2027-01-01).
- **API tool:** the API advisor tool page ([advisor-tool-api]) still labels the tool beta and shows no end date, and the [model deprecations][model-deprecations] page does not mention the advisor (both read 2027-01-01). The announced turn-off names Claude Code surfaces (the CLI, Claude Desktop and VS Code); no page read says whether the API tool is affected. The Claude Code changelog ([changelog]) had no advisor turn-off entry through 2.1.358 (read 2027-01-01).
- **Not related:** the Claude Code changelog's only "January 5, 2027" entry (2.1.352) is about request paths behind proxies, not the advisor.
- **Recheck:** the docs pages after January 20, 2027. The rest of this section describes the advisor as it works until it turns off, or with the opt-back variable set.

**Compare with related features**: the advisor runs at decision points Claude itself chooses, mid-task. `opusplan` instead runs the stronger model only during plan mode (subject to the account's `availableModels` allowlist), then switches to Sonnet for execution. A subagent with its own `model` set runs the stronger model for the entire delegated subtask. `/model` switches the main model outright, from the next request onward. See [CC-model-provider-configuration.md](CC-model-provider-configuration.md) for `opusplan` and subagent model selection.

## Platform availability

Read 2026-11-08:

- **API** ([advisor-tool-api]): "The advisor tool is available in beta on the Claude API, on Claude Platform on AWS, and on Claude Models on Google Cloud (Anthropic managed)." Amazon Bedrock, Google-managed Google Cloud and Microsoft Foundry are not listed. (On 2026-10-26 the page also said "It is not currently available on Amazon Bedrock, Claude Models on Google Cloud (Google managed), or Microsoft Foundry"; that sentence has since been removed.)
- **Claude Code** ([advisor-cc]): requires the Anthropic API, Claude Platform on AWS or Claude Models on Google Cloud (Anthropic managed), the latter two on Claude Code v2.1.300+; it is unavailable only on Amazon Bedrock, Google Cloud's Agent Platform and Microsoft Foundry (checked 2026-11-26). (Earlier reads of this page, including 2026-11-08, listed Claude Platform on AWS as unavailable.)

The two pages now agree: Claude Platform on AWS supports the tool at the API level and, from Claude Code v2.1.300, in Claude Code too, without the fetched feature flag that other providers need ([advisor-cc], checked 2026-11-26). The Claude Platform on AWS provider page ([cc-cpoaws]) only points to the feature-availability matrix and the feature-flag-fetching list.

## Gotchas

- **Claude Managed Agents has a separate advisor config**, not the tool-definition form above: set `"advisor": {"type": "enabled", "model": ...}` in the agent's `multiagent` block; it takes no `max_uses`/`max_tokens`/`caching`, and advice arrives as session event-stream thread events rather than `advisor_tool_result` blocks. Don't conflate the two surfaces.
- **No conversation-level cap exists anywhere in the API** — `max_uses` caps calls per turn only (earlier requests in the same turn count); client-side counting is the one lever for a conversation-level budget.
- **LLM gateways**: through `ANTHROPIC_BASE_URL`, advisor availability depends on whether the gateway forwards the request intact to the Anthropic API.
- **Encrypted advice is silent**: on the nine executors that only pair with redacted-result advisors, the advice still steers the executor — it is simply unreadable, whether inspecting the API response directly or reading a Claude Code transcript with `Ctrl+O`.
- **Haiku 4.5 asymmetry**: it can call the advisor as an executor but is never listed as an advisor. The API table implies it through the capability floor; the Claude Code docs state it outright: "Haiku 4.5 can call the advisor but can't act as one" ([advisor-cc]). Haiku 5.5, by contrast, does act as an advisor.

## Sources

| Source | Content |
|---|---|
| [Advisor tool — Claude API docs][advisor-tool-api] | Tool schema, pairing table, billing/usage accounting, streaming, caching, platform availability (accessed 2026-10-26) |
| [Fable 5.2 migration guide][fable52-migration] and [announcement][fable52-intro] | Fable 5.2 / Mythos 5.2 executor-advisor pairing rule, encrypted advice, Advisor/Orchestrator role (read 2026-11-23); the advisor page's compatibility table and result-variants section re-read the same day |
| [Claude Code on Claude Platform on AWS][cc-cpoaws] | Provider page: features that need the fetched feature flag are off by default; it no longer says the advisor is unavailable (checked 2026-11-26) |
| [Escalate hard decisions with the advisor tool — Claude Code docs][advisor-cc] | `/advisor` command, `advisorModel` setting, `--advisor` flag, version gates, disable env var, cache interaction (accessed 2026-10-26); no deprecation text (read 2026-12-19); deprecation warning, turn-off dates per account type, `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR`, the `/model` recommendation (read 2027-01-01) |
| [Claude Code changelog][changelog] · [Model deprecations][model-deprecations] | No advisor deprecation through 2.1.353 or on the deprecations page (read 2026-12-19); no advisor turn-off entry through 2.1.358 (read 2026-12-24 and 2027-01-01) |
| [The experimental advisor in Claude Code turns off in January][advisor-off] | Claude changelog entry dated 2026-12-21: turn-off date, surfaces, the AWS Marketplace exception, the reason, the environment-variable opt-back, the subagent suggestion (read 2026-12-24, re-read 2027-01-01) |
| [Create custom subagents — Claude Code docs][sub-agents] | Subagent `model` field values (read 2027-01-01) |
| Claude Code 2.1.352 and 2.1.353 binaries (string extraction) | Deprecation notice strings present in 2.1.353 only, without a date (checked 2026-12-19) |

Cross-ref: [CC-tools-inventory.md](CC-tools-inventory.md), [CC-cli-reference.md](CC-cli-reference.md), [CC-env-vars-reference.md](CC-env-vars-reference.md), [CC-model-provider-configuration.md](CC-model-provider-configuration.md) (opusplan/subagent comparison), [CC-community-reimplementations-landscape.md](../../cc-community/CC-community-reimplementations-landscape.md) (leaked `advisor-tool` beta header)

[advisor-tool-api]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool
[advisor-cc]: https://code.claude.com/docs/en/advisor
[sub-agents]: https://code.claude.com/docs/en/sub-agents
[advisor-off]: https://claude.com/changelog/claude-code-advisor-turns-off-by-default
[fable52-migration]: https://platform.claude.com/docs/en/models/fable-5-2/migration-guide
[fable52-intro]: https://www.anthropic.com/claude-fable-and-mythos-5-2
[cc-cpoaws]: https://code.claude.com/docs/en/claude-platform-on-aws
[changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[model-deprecations]: https://platform.claude.com/docs/en/about-claude/model-deprecations
