---
title: CC Data Usage and Training Controls
purpose: What Claude Code sends to Anthropic, whether it may be used for training, how long it is kept, and the settings and env vars that change it, per account type and provider.
created: 2026-12-14
updated: 2026-12-29
status: adopt
---

**Details:** All facts below were read on 2026-12-14 from Anthropic's own pages (see [Sources](#sources)). This is a
reading of published policy, not legal advice. Policies change; re-read the pages before relying on a number.

## What It Is

Claude Code produces four kinds of data that can leave the machine:

1. **the session itself**: prompts, code and model outputs sent to the model;
2. **telemetry**: usage metrics and error reports;
3. **feedback**: `/feedback`, `/bug`, `/share`, ratings and quality surveys;
4. **cloud sessions**: transcripts stored server-side so a web or remote session can be resumed.

Which rules apply depends first on the account type, then on the API provider. This doc maps both. For the
customer-side OpenTelemetry export (data you send to *your own* collector), see
[CC-monitoring-telemetry-analysis.md](CC-monitoring-telemetry-analysis.md) instead.

## Training: consumer versus commercial accounts

| Account type | Training on Claude Code sessions | Where it is set |
|---|---|---|
| Consumer: Free, Pro, Max, Ultra ([data-usage][cc-data-usage]) | The user chooses whether sessions may be used to improve future models | claude.ai settings, data privacy controls ("Model Improvement") |
| Commercial: Team, Enterprise, API, third-party platforms, Claude Gov | Existing commercial policies apply: no training on Claude Code code or prompts unless the customer has chosen to provide its data for model improvement | The Development Partner Program (below) is that route |

**Exceptions that apply even with training off (consumer).** Both the [consumer terms][consumer-terms] (§4, effective
2025-10-08) and the [privacy policy][privacy-policy] (§2, effective 2026-12-10) name two cases:

- material flagged for safety review;
- material the user explicitly reports, such as through feedback.

A thumbs rating stores the related conversation as Feedback (terms §5; policy §1). Whether a `/feedback` report
counts as such "feedback mechanisms" is our reading: the policy names no command.

**No default is stated.**

- The legal pages word the setting as an opt-out: training applies "unless you opt out".
- The help article on training ([10023580][privacy-training], updated 2026-03-16) and the Claude Code page describe it as a choice.

Neither says what the toggle is set to before a user touches it, so this doc claims no default either.

**Opting out is forward-looking.** Per the [retention article][privacy-retention], data already in a training run in
progress, or in a model already trained, stays there. Incognito chats are never used for training.

## Retention

| Data | Kept for | Source |
|---|---|---|
| Consumer sessions, training allowed | Up to 5 years, de-identified, for new or resumed chats after the setting is on | [data-usage][cc-data-usage], [retention][privacy-retention] |
| Consumer sessions, training not allowed | 30 days | [data-usage][cc-data-usage] |
| Commercial sessions (standard) | 30 days | [data-usage][cc-data-usage] |
| Deleted consumer chats | Gone from history at once; from back-end storage within 30 days | [retention][privacy-retention], [privacy policy][privacy-policy] §4 |
| Inputs and outputs flagged for a Usage Policy violation | Up to 2 years; trust-and-safety classification scores up to 7 years | [retention][privacy-retention] |
| `/feedback`, `/bug`, `/share` transcripts | 5 years | [data-usage][cc-data-usage] |
| Thumbs-rating feedback (claude.ai) | Up to 5 years, de-linked from the user ID | [training article][privacy-training] |
| Transcript shared from a quality survey | Up to 6 months | [data-usage][cc-data-usage] |
| Development Partner Program data | Up to 2 years | [DPP article][dpp] |
| Cloud sessions | The retention for the account type (rows above); individual sessions can be deleted at any time | [data-usage][cc-data-usage] |
| Local transcripts in `~/.claude/projects/` | 30 days by default (`cleanupPeriodDays`) | [data-usage][cc-data-usage], [settings reference][cc-settings-ref] |

Local transcripts are also the raw material for session-recall tools: once the cleanup above deletes a transcript, only what a tool has already indexed survives, while Claude Desktop's Code tab transcripts are kept at any age by default ([.claude directory docs][cc-claude-dir], rechecked 2026-12-29; [session history as evidence](../../cc-community/CC-memory-tooling-landscape.md#session-history-as-evidence)).

## Telemetry, error reports and feedback

- **Metrics** cover latency, reliability and usage patterns. Per [data-usage][cc-data-usage], they never include code,
  prompts or file paths.
- **Error reports** carry error messages and stack traces from Claude Code's own code. They go to a third-party error
  tracker. They are on only when all of these hold:
  - a Pro, Max or Ultra sign-in on v2.1.198 or later;
  - a direct Claude API connection;
  - no ZDR or HIPAA agreement.
- **`/feedback`** sends a copy of the conversation history, including code. The user picks the scope: the current
  session (default), or the project's other sessions from the last 24 hours or 7 days. `/bug` and `/share` use the
  same path.
- **Buddy** (`/buddy`, Pro, Max or Ultra; hatching open December 15 through January 3 UTC): to decide what to
  say, Claude Code sends Anthropic a short excerpt of the session: parts of the last three messages, Claude's
  replies and recent tool output. On hatch it also sends the folder name and, in the terminal, recent commit
  titles. Nothing is sent until a buddy is hatched or picked; "no buddy" in the picker turns it off in that
  place. In the terminal `/buddy` is unavailable with an API key or a cloud provider such as Bedrock, with
  `ANTHROPIC_BASE_URL` set to a non-Anthropic address, in screen reader mode, and when a variable turns off
  feature-flag fetching (for example `DISABLE_TELEMETRY` or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`)
  ([buddy][cc-buddy], read 2026-12-29).
- **Session quality surveys** ("How is Claude doing?") record only the rating. Sharing the transcript is a separate
  opt-in. Per [data-usage][cc-data-usage], survey responses can't be used to train models.

### Defaults by API provider

| Feature | Claude API | Amazon Bedrock, Google Cloud Agent Platform, Microsoft Foundry, Claude Platform on AWS |
|---|---|---|
| Metrics | On | Off |
| `/feedback` reports | On | Off |
| Session quality surveys | On | On |

Source: [data-usage § Default behaviors by API provider][cc-data-usage]. The same section notes an exception: when a host
platform sets `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST`, metrics default to on for the providers it lists, Claude
Platform on AWS among them.

### Env vars that turn it off

Descriptions are from the [env-vars reference][cc-env-vars], read 2026-12-14.

| Variable | Effect |
|---|---|
| `DISABLE_TELEMETRY` | Opts out of telemetry. Any non-empty value counts, so `0` or `false` also opt out |
| `DO_NOT_TRACK` | `1` has the same effect as `DISABLE_TELEMETRY`; `0` leaves telemetry on |
| `DISABLE_ERROR_REPORTING` | Opts out of error reporting; any non-empty value, as above |
| `DISABLE_FEEDBACK_COMMAND` | `1` disables `/feedback`, `/bug` and `/share`; the older name `DISABLE_BUG_COMMAND` still works |
| `CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY` | `1` disables the quality surveys. They are also off under `DISABLE_TELEMETRY`, `DO_NOT_TRACK` or the next variable |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` | Disables nonessential traffic in one switch: auto-updates, telemetry, error reporting and `/feedback`, plus further background checks the env-vars page lists. Any non-empty value counts. Per [data-usage][cc-data-usage] it doesn't affect the WebFetch check or official plugin-marketplace auto-install (that has its own switch, `CLAUDE_CODE_DISABLE_OFFICIAL_MARKETPLACE_AUTOINSTALL`). It also blocks Remote Control; see [CC-env-vars-reference.md](CC-env-vars-reference.md) |

None of these change whether session content is used for training. That is the account setting above, or the
organization's commercial terms.

## Commercial opt-in and zero data retention

**Development Partner Program (DPP).**

- **What it is:** an organization opts in to share its Claude Code sessions for model improvement.
- **Who opts in** ([DPP article][dpp], updated 2026-10-19):
  - an authorized admin on prepaid billing;
  - invoice-billed organizations ask their account executive.
- **Scope:** only Claude Code input and output tokens from the first-party Claude API. Other Claude apps and unrelated API calls are not covered.
- **Exclusions:**
  - accounts on a ZDR agreement are not eligible;
  - per [data-usage][cc-data-usage], it is not available to Amazon Bedrock or Google Cloud Agent Platform users.

**Zero data retention (ZDR)** for Claude Code ([ZDR page][cc-zdr]):

- **Who:** qualified Claude for Enterprise accounts. It is not part of the standard Enterprise plan and can't be turned on in admin settings.
- **How:** Anthropic enables it per organization through sales or the account team.
- **Where:** it covers Anthropic's own platform, not Bedrock, Google Cloud Agent Platform or Foundry.
- **Disabled under ZDR:**
  - cloud sessions, including those started from the Desktop app;
  - Chat and Cowork unified;
  - Claude Tag;
  - artifacts in Claude Code;
  - `/feedback`, `/bug` and `/share`;
  - Remote Control.

## Not documented (as of 2026-12-14)

- **The consumer toggle's starting value.** No page read states it (see above).
- **Error-report retention.** Not stated on the pages read.

## Cross-References

- [CC-monitoring-telemetry-analysis.md](CC-monitoring-telemetry-analysis.md): customer-side OpenTelemetry export and its redaction gates.
- [CC-env-vars-reference.md](CC-env-vars-reference.md): the wider env-var surface.
- [CC-remote-control-analysis.md § Environment variable blockers](../ci-remote/CC-remote-control-analysis.md#environment-variable-blockers): which of the variables above block Remote Control.
- [CC-session-lifecycle-analysis.md § Resuming a session from another account](../sessions/CC-session-lifecycle-analysis.md#resuming-a-session-from-another-account): what moves when a session continues on another account.
- [privacy-law-touchpoints-landscape.md § KB touchpoints](../../sdlc-lcm/privacy-law-touchpoints-landscape.md#kb-touchpoints): the legal duties these settings relate to.
- [llm-provider-data-use-landscape.md](../../sdlc-lcm/llm-provider-data-use-landscape.md): the same questions for 16 other model providers.

## Sources

| Source | Content |
|---|---|
| [Data usage — Claude Code docs][cc-data-usage] | Training choice by account type, retention, telemetry, error reports, feedback, surveys, DPP platforms, provider defaults (read 2026-12-14) |
| [Environment variables — Claude Code docs][cc-env-vars] | Opt-out variables and their value rules (read 2026-12-14) |
| [Zero data retention — Claude Code docs][cc-zdr] | ZDR eligibility, scope and disabled features (read 2026-12-14) |
| [Settings reference — Claude Code docs][cc-settings-ref] | `cleanupPeriodDays`, default 30 (read 2026-12-14) |
| [Meet your buddy — Claude Code docs][cc-buddy] | What the buddy sends, when `/buddy` is unavailable, turning it off (read 2026-12-29) |
| [Explore the .claude directory — Claude Code docs][cc-claude-dir] | Transcript cleanup: `cleanupPeriodDays` default 30, minimum 1 (read 2026-12-29) |
| [Privacy Policy][privacy-policy] | Effective 2026-12-10: training unless opted out, the two exceptions, ratings stored as Feedback, deletion within 30 days (read 2026-12-14) |
| [Consumer Terms of Service][consumer-terms] | Effective 2025-10-08: §4 training and exceptions, §5 Feedback (read 2026-12-14) |
| [How long do you store my data?][privacy-retention] | Updated 2026-07-01: 5-year and 30-day periods, policy-violation and feedback retention, Incognito (read 2026-12-14) |
| [Is my data used for model training?][privacy-training] | Updated 2026-03-16: when chats are used, thumbs feedback retention; no default stated (read 2026-12-14) |
| [About the Development Partner Program][dpp] | Updated 2026-10-19: who can opt in, scope, ZDR exclusion, 2-year retention (read 2026-12-14) |

[cc-data-usage]: https://code.claude.com/docs/en/data-usage
[cc-env-vars]: https://code.claude.com/docs/en/env-vars
[cc-zdr]: https://code.claude.com/docs/en/zero-data-retention
[cc-settings-ref]: https://code.claude.com/docs/en/settings-reference
[cc-claude-dir]: https://code.claude.com/docs/en/claude-directory
[privacy-policy]: https://www.anthropic.com/legal/privacy
[consumer-terms]: https://www.anthropic.com/legal/consumer-terms
[cc-buddy]: https://code.claude.com/docs/en/buddy
[privacy-retention]: https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data
[privacy-training]: https://privacy.claude.com/en/articles/10023580
[dpp]: https://support.claude.com/en/articles/11174108-about-the-development-partner-program
