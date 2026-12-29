---
title: CC Error Messages Reference
purpose: Catalog of Claude error messages with triggers, resolutions, and community workarounds
source: https://support.claude.com/en/articles/12466728-troubleshoot-claude-error-messages
created: 2026-04-04
updated: 2026-12-29
status: assess
---

## What It Is

Reference of user-facing error messages in Claude and Claude Code, sourced from Anthropic's official [troubleshooting article][err-article] and supplemented with community-reported workarounds. Covers usage limits, length limits, login errors, capacity constraints, service incidents, and the BUDDY companion feature.

## Error Categories

### Usage Limits

| Message | Trigger | Resolution |
|---------|---------|------------|
| "Approaching session limit" / "Approaching weekly limit" (may show "You've used X% of your weekly limit") | Approaching the plan's session or weekly limit | Review [usage limit best practices][err-article] |
| "5-hour limit reached - resets [time]." | Plan limit exceeded | Wait for reset timer |
| "You've reached your weekly limit. It resets [day] at [time]." | Weekly limit reached without usage credits | Wait for reset |
| "5-hour limit resets [time] - continuing with usage credits" (also "Now using credits. Your plan limit resets [day] at [time]") | Usage credits are enabled and the limit was hit; work continues on credits | No action needed |

Community perspectives on limits and workarounds:

- [Usage limits megathread][mega] — ongoing community discussion with workaround strategies
- [Nicholas Rhodes — usage limits fix][rhodes] — configuration-level mitigations
- [Artificial Corner — Claude limits fix][artcorner] — practical limit management
- [Michelle James — bypass message limits][medium] — conversation memory and context strategies

### Length Limits

| Message | Trigger | Resolution |
|---------|---------|------------|
| "Your message will exceed the length limit for this chat. Try attaching fewer or smaller files or starting a new conversation." | Input exceeds maximum length (paid plans with code execution summarize earlier messages automatically) | Break into smaller chunks, summarize key sections, start new conversation |

### Login Errors

| Message | Trigger | Resolution |
|---------|---------|------------|
| "There was an error logging you in" | Authentication failure | Disable VPN, turn off browser extensions, clear cache/cookies, check [status.claude.com][status] |

### Capacity Constraints

| Message | Trigger | Resolution |
|---------|---------|------------|
| "Due to unexpected capacity constraints, Claude is unable to respond... Please try again soon." | High system-wide demand; these messages do not appear on the status page (load management) | Retry in a few minutes (temporary, not an outage) |

### Service Incidents

| Trigger | Resolution |
|---------|------------|
| Complete unavailability or severe degradation | Check [status.claude.com][status] for real-time incident updates |

## Claude Code Runtime Error Reference (First-Party)

The first-party [error reference][err-ref] (read 2026-12-11) is a separate, much larger catalog than the support article above: its "Find your error" index maps each message the CLI shows to a section with cause and fix. Its full text is about 667,000 characters. Its headings were read, and the bodies only of the sections named below, so treat the rows as pointers, not a complete mirror (unverified beyond those sections).

| Page group | What it covers (headings read) |
|---|---|
| Automatic retries | Waiting banner, retry watchdog, non-streaming attempt timeouts |
| Server errors | `API Error: 500`, repeated 529 overloaded, request timeout, auto mode safety-verdict failures, early agent termination |
| Usage limits | Session, monthly and spend limits, `Usage credits required for 1M context`, 429 rejection, low credit balance |
| Authentication errors | Not logged in, invalid API key, `apiKeyHelper` failures, disabled organization or API-key or subscription access, Remote Control login problems, OAuth and Model Context Protocol (MCP) sign-in, AWS, Google Cloud, Microsoft Foundry and Cloud gateway credentials |
| Network and connection errors | Connect failures, SSL certificates, proxy refusals, cloud session and Remote Control reconnects |
| Request errors | Prompt too long, image and PDF limits, tool-schema and name-length limits, unknown or restricted models, thinking and effort conflicts, usage-policy refusals |
| Command-line errors | `--bg` with `--print`, `--agents` and `--json-schema` validation, cloud-session policy, settings and config file problems, Remote Control startup, MCP add and import, resume failures |
| Plugin errors | Untrusted or reserved marketplace names, integrity and path-escape checks, organization-required plugins |
| Tool errors | MCP disconnects, Read deny rules, writes outside working directories, teammate and cross-session messaging, artifact publish refusals, WebFetch host checks |
| Background session errors | Refused commands, worktree isolation, unresponsive or orphaned sessions, `CLAUDE_CODE_PROCESS_WRAPPER` launcher errors, workspace trust |
| Wrapper and IDE errors | Subprocess initialization timeout, CLI not found on `PATH`, ended connection |
| Rewind warnings and errors | Code restored with files skipped, no files restored |
| Session saving warnings | Failing transcript writes, `CLAUDE_CODE_SKIP_PROMPT_HISTORY` and inherited `CLAUDE_CODE_CHILD_SESSION` notices |
| Configuration warnings | Exit after an interface error, agent descriptions over the token limit, unquoted hook paths, instruction files not loaded, reserved or refused skill names, untrusted workspace, network-path working directory, managed settings that fail to load, need approval or block a model, provider or MCP server, header helpers, malformed or non-matching permission rules |

Entries an agent operator is most likely to hit unattended (bodies read):

| Message | Cause and fix (documented) |
|---|---|
| `Artifacts need a claude.ai login` | No usable claude.ai login, or another credential takes precedence. Run `/login` and pick the subscription account (the Console option gives no claude.ai credentials); remove a competing `ANTHROPIC_API_KEY`, `apiKeyHelper` or saved Console key the message names. Availability rules: [CC-cli-reference.md § Session artifacts](../configuration/CC-cli-reference.md#session-artifacts) |
| `CLAUDE_CODE_PROCESS_WRAPPER: launcher ...` (for example a launcher that is not an executable regular file) | Configuration problem: Claude Code refuses to start the process. A launcher that exits without `exec` fails the agent view row with `must exec, not daemonize`; a launcher problem can also surface inside `Couldn't reach the background service (...)`. Fix the value, check `/status` or `claude daemon status`, then `claude daemon stop --any`. Contract: [CC-cli-reference.md § Corporate launcher](../configuration/CC-cli-reference.md#corporate-launcher) |
| `Transcript saving is off ... CLAUDE_CODE_SKIP_PROMPT_HISTORY is set` | Intentional opt-out for ephemeral scripted sessions that can leak in from a profile or wrapper; the session will not appear in `--resume`. Unset the variable and start a new session if unintended; earlier messages are not saved retroactively |
| `Transcript saving is off ... inherited CLAUDE_CODE_CHILD_SESSION marker` | An interactive session started inside a session with saving off (such as `claude -p --no-session-persistence`). Use `/export` to keep this conversation, or restart with `CLAUDE_CODE_FORCE_SESSION_PERSISTENCE=1` |

The settings behind the two transcript entries (`CLAUDE_CODE_SKIP_PROMPT_HISTORY`, `--no-session-persistence`) are covered in [CC-session-lifecycle-analysis.md](CC-session-lifecycle-analysis.md).

Errors checked: every group heading on the page (the two closing groups, on lower-quality responses and on reporting an error, are left out of the table), the entry headings under each group (re-checked at source for the last five groups only), plus index rows (for example `Could not compact`, `Not logged in`, `Auto-update failed`, `Session isn't responding`) and the four sections in the table. The 100+ other sections were not read in body.

## BUDDY / Companion

The buddy is a virtual pet beside the message box that sometimes comments on the session; Anthropic's
[buddy page][cc-buddy] documents it (read 2026-12-29).

- **Turning it off:** pick "no buddy" in the `/buddy` picker, in each place you hatched it (terminal, desktop
  app, web, and on each computer); pick the buddy again to turn it back on.
- **Window:** hatching is open from December 15 through January 3 UTC; after that the buddy leaves the
  message box.
- **Requirements and data sent:** Pro, Max or Ultra; in the terminal v2.1.347 or later in fullscreen mode.
  What it sends and where `/buddy` is unavailable are in
  [CC-data-usage-controls-analysis.md](../configuration/CC-data-usage-controls-analysis.md#telemetry-error-reports-and-feedback).
- **History:** in April 2026 users found no persistent way to turn the companion off; the requests
  ([anthropics/claude-code#42506][gh-42506], dupes [#42348][gh-42348], [#42287][gh-42287], [#41942][gh-41942])
  were closed as not planned (checked 2026-11-26), and a [community guide][buddy-guide] described
  workarounds. The picker's "no buddy" option on the buddy page supersedes those notes.

## Cross-References

- [CC-session-keepalive-analysis.md](CC-session-keepalive-analysis.md) — session timeout overlaps with capacity errors
- [CC-print-mode-gotchas.md](CC-print-mode-gotchas.md) — headless mode error handling
- [CC-session-lifecycle-analysis.md](CC-session-lifecycle-analysis.md) — session state and limit resets

## Sources

| Source | Content |
|---|---|
| [Troubleshoot Claude error messages][err-article] | Official Anthropic support article (1st-party) |
| [Error reference][err-ref] | Claude Code runtime error catalog, code.claude.com (1st-party, read 2026-12-11) |
| [anthropics/claude-code#42506][gh-42506] | Feature request: disable companion pets (1st-party) |
| [anthropics/claude-code#42348][gh-42348] | Feature request: remove /buddy prefix (1st-party) |
| [r/ClaudeAI][reddit] | Community subreddit (2nd-party) |
| [Usage limits megathread][mega] | Ongoing community limits discussion (2nd-party) |
| [Nicholas Rhodes — usage limits fix][rhodes] | Substack: limit mitigations (2nd-party) |
| [Artificial Corner — Claude limits fix][artcorner] | Limit management guide (2nd-party) |
| [Michelle James — bypass message limits][medium] | Medium: conversation memory strategies (2nd-party) |
| [Orbisius — disable BUDDY pet][buddy-guide] | Blog: BUDDY disable guide (2nd-party) |
| [Meet your buddy][cc-buddy] | Buddy requirements, hatch window, turning it off (1st-party, read 2026-12-29) |

[err-article]: https://support.claude.com/en/articles/12466728-troubleshoot-claude-error-messages
[err-ref]: https://code.claude.com/docs/en/errors
[gh-42348]: https://github.com/anthropics/claude-code/issues/42348
[gh-42506]: https://github.com/anthropics/claude-code/issues/42506
[gh-42287]: https://github.com/anthropics/claude-code/issues/42287
[gh-41942]: https://github.com/anthropics/claude-code/issues/41942
[reddit]: https://www.reddit.com/r/ClaudeAI/
[mega]: https://www.reddit.com/r/ClaudeAI/comments/1s7fcjf/claude_usage_limits_discussion_megathread_ongoing/
[rhodes]: https://nicholasrhodes.substack.com/p/claude-usage-limits-fix
[artcorner]: https://artificialcorner.com/p/claude-limits-fix
[medium]: https://michellejamesina.medium.com/how-to-bypass-claudes-message-limits-complete-guide-to-ai-conversation-memory-2025-b3d5f0685f39
[buddy-guide]: https://orbisius.com/blog/how-to-disable-the-buddy-pet-in-claude-code-p8198
[cc-buddy]: https://code.claude.com/docs/en/buddy
[status]: https://status.claude.com
