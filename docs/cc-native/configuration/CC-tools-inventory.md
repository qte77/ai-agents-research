---
title: CC Tools Inventory
purpose: Point-in-time snapshot of all CC built-in tools, slash commands, and configuration surfaces with permission requirements and categories.
created: 2026-03-27
updated: 2027-01-01
status: adopt
---

## What It Is

CC 2.1.83 shipped 28 built-in tools. The live tools reference (checked 2026-11-26) lists roughly 55 (count inferred from its table, unverified), including Artifact, EndConversation, ListAgents, ListPlugins, ListSkills, Monitor, PushNotification, RemoteTrigger, REPL, ReportFindings, ScheduleWakeup, SearchPlugins, SearchSkills, SendFeedback, SendMessage, SendUserFile, SubagentHandback and SuggestPluginInstall, which the table below lacks. This is a categorized snapshot linking to the [official tools reference][tools-ref] as the authoritative source. Check that page for current descriptions — tools are added across CC releases.

## Tool Inventory (CC 2.1.83, 2026-03-27)

### File Operations

| Tool | Permission | Purpose |
|---|---|---|
| `Read` | No | Read file contents (text, images, PDFs, notebooks) |
| `Edit` | Yes | Targeted edits to files |
| `Write` | Yes | Create or overwrite files |
| `NotebookEdit` | Yes | Modify Jupyter notebook cells |
| `Glob` | No | Find files by pattern (absent by default on macOS, Linux and WSL; checked 2026-11-26) |
| `Grep` | No | Search file contents by regex (absent by default on macOS, Linux and WSL; checked 2026-11-26) |

### Execution

| Tool | Permission | Purpose |
|---|---|---|
| `Bash` | Yes | Execute shell commands |
| `PowerShell` | Yes | Execute PowerShell (enabled automatically on Windows without Git Bash, on by default for claude.ai and Console accounts on Windows with Git Bash; opt-in on Linux, macOS and WSL via `CLAUDE_CODE_USE_POWERSHELL_TOOL=1`; no longer called a preview; checked 2026-11-26) |

### Agent & Task Management

| Tool | Permission | Purpose |
|---|---|---|
| `Agent` | No | Spawn subagent with own context window |
| `TaskCreate` | No | Create task in task list (the four Task tools are default only on Opus 4.7, Sonnet 4.6, Haiku 4.5 and earlier, opt-in on other models; `TodoWrite` is off by default and `CLAUDE_CODE_ENABLE_TASKS=0` re-enables it; checked 2026-11-26) |
| `TaskGet` | No | Get task details |
| `TaskList` | No | List all tasks |
| `TaskUpdate` | No | Update task status/dependencies |
| `TaskStop` | No | Kill background task |
| `TaskOutput` | No | Removed in v2.1.277 (previously deprecated); Claude reads a background task's output file with `Read` instead |
| `TodoWrite` | No | Session task checklist (non-interactive / Agent SDK) |

### Planning & Navigation

| Tool | Permission | Purpose |
|---|---|---|
| `EnterPlanMode` | No | Switch to plan mode |
| `ExitPlanMode` | Yes | Present plan for approval |
| `EnterWorktree` | Some worktrees | Create isolated git worktree |
| `ExitWorktree` | No; yes on v2.1.327+ to remove a worktree it can't check or that holds work at risk, with `permissions.blockWritesOutsideWorkingDirectories` on | Exit worktree session |
| `LSP` | No | Code intelligence via language servers |

### Scheduling

| Tool | Permission | Purpose |
|---|---|---|
| `CronCreate` | No | Schedule recurring prompt in session |
| `CronDelete` | No | Cancel scheduled task |
| `CronList` | No | List scheduled tasks |

### External & MCP

| Tool | Permission | Purpose |
|---|---|---|
| `WebFetch` | Yes | Fetch URL content |
| `WebSearch` | Yes | Web search |
| `ListMcpResourcesTool` | No | List Model Context Protocol (MCP) server resources |
| `ReadMcpResourceTool` | No | Read MCP resource by URI |
| `ToolSearch` | No | Search/load deferred tools (MCP tool search) |

#### `WebFetch` behavior notes

Documented and empirically observed behaviors researchers should know before relying on `WebFetch`:

- **Minimal schema, no header customization.** The documented inputs are a URL and a question; from v2.1.290 WebFetch also takes an `offset` to read the next part of a long page ([tools reference][tools-ref], [changelog][changelog], read 2026-12-27). There is no parameter for `User-Agent`, `Accept`, `Accept-Language`, or `Referer`. The permission specifier is `WebFetch(domain:...)` only ([permissions][permissions]).
- **Cross-host redirects do not auto-follow.** When a redirect changes the host by more than adding or dropping `www.`, `WebFetch` returns the new URL and no page content, and Claude has to fetch the new URL itself ([tools reference][tools-ref], read 2026-12-27).
- **GitHub URLs: prefer the `gh` CLI.** The tool's own description explicitly recommends `gh` CLI (`gh pr view`, `gh issue view`, `gh api`) for GitHub content — the API surface returns richer, structured data than HTML scraping.
- **Two caches, not one.** A ~15-minute self-cleaning **content cache** is documented in the [tools reference][tools-ref] (page reuse for 15 minutes; configurable via `CLAUDE_CODE_WEBFETCH_CACHE_TTL_MS`; checked 2026-11-26) (per-URL, holds fetched body). A separate **5-minute per-hostname safety-preflight cache** is documented in [data-usage][data-usage] (caches domain-allow decisions, not content). Don't conflate them when reasoning about cache hits.
- **Default User-Agent is a bot token, not a browser.** `WebFetch` sends `Claude-User (claude-code/<version>; +https://support.anthropic.com/)` — observed as `Claude-User (claude-code/2.1.185; +https://support.anthropic.com/)` (`CC 2.1.185, Codespaces, 2026-06-22`, cross-verified against `postman-echo.com/headers` and `ifconfig.me/ua`). There is **no override**: no `User-Agent` parameter (per the minimal-schema note above) and no documented env var. CC identifies itself honestly (no browser spoofing), which is exactly why anti-bot WAFs reject it.
- **Bot-block behavior is bimodal.** WAF-protected hosts return HTTP `403` to the bot UA; separately, a CC-side denylist refuses some hosts before any request leaves (`Claude Code is unable to fetch from <host>`). A `403` here means *the bot UA was rejected*, not necessarily a dead link — verify in a browser before adding a host to `lychee.toml` excludes.
- **Account-email guardrail on outbound tool calls, evolving across versions.** Separately from the fixed `WebFetch` UA string above, the CC `CHANGELOG.md` records a distinct check on network requests from web/shell tool calls: **v2.1.317** "Added a check that asks before a web or shell tool call sends your account email address to the network"; **v2.1.321** "Changed the account email check to refuse only a shell command that holds your email and names a User-Agent, without asking, so other commands and scheduled runs no longer stop at its prompt" ([source][changelog]). A still-**open** GitHub issue, [claude-code#107757][issue-107757] (filed 2026-11-05, reporter-stated version 2.1.318, labels `bug`/`platform:macos`/`area:tools`/`area:security`), reports the account's email being sent "in the `User-Agent` request header while conducting web searches" without the user's permission; the changelog entries above describe the surrounding guardrail's documented behavior but do not state that they were a response to this issue.

Observed status codes (`CC 2.1.185, Codespaces, 2026-06-22`):

| Host | Result | Class |
|---|---|---|
| `clarivate.com` | `403 Forbidden` | WAF block |
| `g2.com` | `403 Forbidden` | WAF block (Cloudflare-class) |
| `crunchbase.com` | `403 Forbidden` | WAF block |
| `reddit.com` | `unable to fetch` | CC-side denylist (no request sent) |
| `langtrace.ai` | `404 Not Found` | reachable; page missing |
| `httpbin.org` | `503` | transient upstream outage |
| `marktechpost.com` | `200 OK` | reachable |
| `postman-echo.com`, `ifconfig.me` | `200 OK` | reachable (header echo) |

#### The `web-fetch` subagent (read 2026-12-26)

In some sessions Claude does not call `WebFetch` itself. It passes the URL and a question to
`web-fetch`, a subagent built into Claude Code, which calls `WebFetch`, reads the page and returns
the answer ([tools reference][tools-ref-wfs]):

- **Who gets it.** Sessions signed in with a claude.ai account on Claude Code v2.1.287 or later can use it. The
  docs list setups where it is off, among them: turned off by the deny rule below, behind an LLM
  gateway on v2.1.330 or later, or when Claude Code doesn't fetch feature flags (for example on Amazon
  Bedrock or with `DISABLE_TELEMETRY` set). Without it, Claude calls `WebFetch` directly.
- **No `WebFetch` in the main conversation.** Where the subagent is in use, the main conversation,
  forks and teammates have no `WebFetch` tool of their own; other subagents started with the Agent
  tool can still call it ([sub-agents][subagents-tools]). In `claude -p` and the Agent SDK, the
  `system/init` event then lists `web-fetch` under `agents` and leaves `WebFetch` out of `tools`.
- **Model.** By default, the model the `haiku` alias points to, or the model of the conversation that
  started it when the subagent can't use that one.
- **Rules and hooks.** `WebFetch` permission rules and `PreToolUse`/`PostToolUse` hooks matching
  `WebFetch` still apply to its fetches, but a `PostToolUse` hook then sees the page text, not an
  answer to Claude's question. The subagent starts without any CLAUDE.md file, the organization's managed one
  included, and a `PreToolUse` hook that blocks `Agent` calls stops the fetch.
- **Turn it off.** Add `Agent(web-fetch)` to `permissions.deny` in a settings file, or in managed
  settings for an organization ([tools reference][tools-ref-wfs-off]); with
  `allowManagedPermissionRulesOnly` set, only the managed rule counts.
- **Changelog.** v2.1.347 fixed `WebFetch` allow rules not covering pages read through a subagent;
  v2.1.353 shows a web fetch as a single tool call, without a subagent row ([CHANGELOG][changelog]).

Observed (CC 2.1.358, 2026-12-26): the main conversation's tool list had no `WebFetch`, and the
Agent tool offered a `web-fetch` agent type.

### Other

| Tool | Permission | Purpose |
|---|---|---|
| `AskUserQuestion` | No | Multiple-choice questions for requirements; waits without limit unless [a timeout is set](#question-auto-continue-timeout-read-2026-12-16) |
| `Skill` | Some skills (those setting `allowed-tools`, `disallowed-tools` or hooks can prompt) | Execute a skill in main conversation. Since v2.1.325 scheduled tasks and `/loop` ask before running a skill that declares `allowed-tools` or hooks; add `Skill(name)` to `permissions.allow` to run it unattended (changelog) |

### Question auto-continue timeout (read 2026-12-16)

A question from `AskUserQuestion` waits until someone answers it, so one open dialog can stall an unattended
session for hours. An opt-in time limit closes it instead ([tools reference][tools-q], [settings
reference][settings-q]):

- **Setting.** `askUserQuestionTimeout`: `"60s"`, `"5m"`, `"10m"` or `"never"`, the default. It is read from user or
  managed settings, not project settings. `/config` shows it as **Question auto-continue timeout** and writes it to user settings.
  Before v2.1.200 dialogs continued on their own by default ([changelog][changelog]).
- **What happens at the limit.** The dialog closes, submits any options already selected and tells Claude that
  the user may be away; Claude then goes on by its own judgment and can ask again. A half-filled dialog
  therefore does send an answer. If silence must never count as consent, say so in the session's
  instructions, because the setting does not guarantee it.
- **When the timer doesn't run.** While the terminal reports that its window has focus (you are taken to be present), in background sessions, in
  screen reader mode and while Remote Control is connected. A countdown shows for the last 20 seconds, and any key
  restarts the timer.
- **What it doesn't cover.** Only these multiple-choice questions, not permission prompts. The auto-mode
  block prompt has its own two-minute limit that ends in a refusal
  ([thresholds](../sandboxing/CC-permissions-bypass-analysis.md#when-auto-mode-blocks-categories-and-review-read-2026-12-11)).

How other coding agents handle an unanswered prompt:
[coding-agents-comparison-landscape.md](../../non-cc/coding-agents/coding-agents-comparison-landscape.md#unanswered-prompts-and-automatic-approval).

### Code Mode (v2.1.323)

Documented at the [Code Mode page][code-mode-page] (read 2026-11-17, re-read 2026-11-18): an experimental, off-by-default mode in which Claude writes JavaScript that makes several tool calls in one step, run in the session by a `REPL` tool. Opt in with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` (shell or user settings; ignored in project settings; `0` in managed settings blocks it for an organization). Requirements per the page: v2.1.323 or later (v2.1.326 for agent teams), native build, interactive terminal session only (not `-p`, SDK, VS Code, Desktop or cloud), a Claude subscription, Console account or cloud provider (Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry; v2.1.331 or later), but not a gateway or Claude for Government (an Enterprise Admin Console sign-in needs Agent Platform, or Bedrock without the Mantle endpoint), a supported model, and no HIPAA or zero-data-retention organization. Permissions: `deny` and `ask` rules and `PreToolUse` hooks apply per tool call; in auto mode the classifier reviews the code, not each call. Supported models per the page: Opus 5.5, Sonnet 5.5, Haiku 5.5 and Fable 5.2. A Code Mode session resumes only with the variable still set to `1`. Start-up is refused with some settings on: an API key helper (`apiKeyHelper`, also `ANTHROPIC_AUTH_TOKEN` and auth headers in `ANTHROPIC_CUSTOM_HEADERS`) and OpenTelemetry tracing on every version; mods that hook tool calls work on v2.1.327+, and feature-flag fetching off (`DISABLE_TELEMETRY`) or OpenTelemetry events and metrics on work on v2.1.329+. A `PreToolUse` hook matching `REPL` can read `tool_input.code`. Code that waits stops after ten minutes (in Manual and acceptEdits modes, time at a tool permission prompt does not count, from v2.1.328); background code, which needs auto or bypassPermissions mode, can run up to two hours.

Related and not the same thing, despite the shared name: (1) the API's [programmatic tool calling][ptc-pointer] feature, where the model emits code that calls tools server-side (see [programmatic-tool-calling-analysis.md](../../non-cc/protocols/programmatic-tool-calling-analysis.md)); (2) Cloudflare's "Code Mode" ([blog post][cf-code-mode], 2025-09-26), which turns MCP tools into a TypeScript API and runs model-written code in a V8-isolate sandbox that reaches the MCP servers only through bindings; (3) TrueForge's "Code Mode" in [agent-frameworks-infrastructure-landscape.md](../../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md), another vendor's use of the name; (4) the 2026-09-01 "Code Mode for Extensible Software" episode and the general idea of "agents write code against an API", noted in [software-factory-landscape.md](../../sdlc-lcm/software-factory-landscape.md). Claude Code's Code Mode is a Claude Code session mode with a `REPL` tool, gated by the environment variable above. An X post from the ClaudeDevs account about Code Mode could not be read through the fetch tools on 2026-11-18, so nothing here rests on it.

## Permission Model

- **"No"** = tool runs without user approval
- **"Yes"** = requires permission (configurable via `allow`/`ask`/`deny` rules in [settings][settings])
- Permission rules follow `Tool` or `Tool(specifier)` syntax — see [permission rule syntax][permissions]

## Slash Commands (CC 2.1.87, Binary String Extraction)

Commands extracted via `grep -oP` from CLI binary. **Documented** commands are linked; **undocumented** are marked. The `/code-review`, `/review`, `/simplify`, and `/ultrareview` rows below were re-verified against the live docs at CC 2.1.302, 2026-10-18; the `/advisor` row was added from the live docs, 2026-10-26 — none of these five are binary-extracted.

### Documented

| Command | Purpose | Source |
|---|---|---|
| `/access` | Read-only list of the verification programs the account is in, such as the [Cyber Verification Program][cvp]; needs a Claude subscription. The commands page says v2.1.334 or later, while the CHANGELOG lists it under v2.1.335 | [commands][commands], [CHANGELOG][changelog] (read 2026-12-29) |
| `/advisor` | Set or clear the advisor model (`/advisor off`) that the advisor tool — a server-executed API tool — consults mid-task; it turns off on January 5, 2027 UTC, or January 20 for Enterprise organizations billed through AWS Marketplace and for Claude Platform on AWS and Claude Models on Google Cloud, and `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` turns it back on for now, per the [advisor page][advisor-cc] (read 2027-01-01) and the [Claude changelog][advisor-off]; see [CC-advisor-tool-analysis.md](CC-advisor-tool-analysis.md) | [advisor-cc][advisor-cc] |
| `/autofix-pr [prompt]` | Start a cloud session that watches the current branch's pull request and pushes fixes for failed checks and review comments; needs `gh`. See [Auto-fix](../ci-remote/CC-github-actions-analysis.md#auto-fix-a-cloud-session-that-watches-one-pull-request) | [commands][commands] (read 2026-12-18) |
| `/big-bets [area or idea]` | Start a cloud session that ranks the large jobs that could make or save the most money; public beta on Max, Ultra and Team Premium seats, rolling out gradually (v2.1.354+); see [cloud sessions](../ci-remote/CC-cloud-sessions-analysis.md#find-high-value-work-with-big-bets) | [commands][commands] (read 2026-12-29) |
| `/buddy` | Seasonal return of the virtual pet beside the message box, December 15 through January 3 UTC; Pro, Max or Ultra, and in the terminal v2.1.347+ with fullscreen rendering | [commands][commands] (read 2026-12-29) |
| `/cd <path>` | Move the session to another working directory, keeping the conversation; differs from `/add-dir` | [commands][commands] (read 2026-12-29) |
| `/changelog` | Browse and search the release notes per version (v2.1.345+); renamed from `/release-notes`, which still works as an alias | [commands][commands], [CHANGELOG][changelog] (read 2026-12-29) |
| `/claude-approvals` | Bundled skill: edit, explain or tune a Claude Approvals policy file or classifier; needs feature-flag fetching (v2.1.331+). See [Claude Approvals](../ci-remote/CC-github-actions-analysis.md) | [commands][commands] (read 2026-12-29) |
| `/clear` | Clear conversation | [cli-ref][cli-ref] |
| `/code-review` | Review the current diff, a PR, a branch, or a path for correctness bugs; `ultra` escalates to a cloud multi-agent review. Alias: `/review`. Formerly named `/simplify` before v2.1.147. See [details below](#code-review-review-simplify-and-ultrareview) | [commands][commands], [code-review-local][code-review-local] |
| `/commit` | Commit staged changes (unverified; not on the commands page) | [cli-ref][cli-ref] |
| `/config` | Open the Settings interface; accepts `key=value` pairs | [cli-ref][cli-ref] |
| `/exit` | Exit session (alias `/quit`); detaches from an attached background session | [cli-ref][cli-ref] |
| `/fast` | Toggle fast mode | [fast-mode][fast-mode] |
| `/feedback` | Submit feedback | [cli-ref][cli-ref] |
| `/focus` | Toggle the focus view: only the last prompt, a one-line tool-call summary with edit diffstats (also counting subagents launched and collapsing finished background-task notifications), and the final response. Fullscreen rendering only. The choice persists across sessions; the [`viewMode`][settings-ref-viewmode] setting (`"default"`, `"verbose"` or `"focus"`; allowed in any settings file; default unset, so `verbose` and the last `/focus` choice apply) overrides it. From a Remote Control client, `/focus [on\|off]` applies to the current session only (v2.1.281+). The VS Code extension has its own Focus view toggle, independent of `viewMode`. Introducing version not stated in the docs. Verified 2026-10-23; `viewMode` 2026-10-24 | [commands][commands], [settings-ref-viewmode][settings-ref-viewmode] |
| `/goal` | Set a completion condition; Claude keeps working across turns until it is met. Works in interactive, `-p`, and Remote Control modes. Shows elapsed time, turns, and token usage as a live overlay panel. (v2.1.139) | CHANGELOG v2.1.139 |
| `/heapdump` | Write a JavaScript heap snapshot and memory breakdown for diagnosing high memory use; hidden from the command menu. Share only the `-diagnostics.json` file: the `.heapsnapshot` holds the full conversation and credentials | [commands][commands] (read 2026-12-29) |
| `/login` | Authenticate | [cli-ref][cli-ref] |
| `/logout` | Sign out | [cli-ref][cli-ref] |
| `/loop` | Run on recurring interval | [cli-ref][cli-ref] |
| `/mcp` | Manage MCP servers | [mcp-docs][mcp-docs] |
| `/model` | Switch model | [model-config][model-config] |
| `/notifications` | List the session's notifications, such as an expiring login or an MCP server that needs sign-in; rolling out gradually (v2.1.348+) | [commands][commands] (read 2026-12-29) |
| `/output-style [style]` | List output styles or switch to one (v2.1.269+) | [commands][commands] (read 2026-12-29) |
| `/plugin-authoring` | Skill from a built-in plugin: the reference Claude works from to write a mod (v2.1.287+) | [commands][commands] (read 2026-12-29) |
| `/powerup` | Interactive lessons that teach Claude Code features with animated demos (v2.1.90; its tour was still referenced in v2.1.232). Verified in the CHANGELOG 2026-11-12 | CHANGELOG v2.1.90 |
| `/project` | Set the claude.ai Project that the session's usage reports name; Enterprise plans, depending on the organization's data and compliance setup; needs feature-flag fetching (v2.1.345+) | [commands][commands] (read 2026-12-29) |
| `/rate-limit-options` | Ways to keep working when a claude.ai usage limit blocks a request: wait and continue automatically at reset, add usage credits, or upgrade; can open by itself at the limit | [commands][commands] (read 2026-12-29) |
| `/reload-skills` | Re-scan skill and command directories so skills changed on disk during the session load without a restart | [commands][commands] (read 2026-12-29) |
| `/remote-control`, `/rc` | Enable Remote Control on current session | [remote-control][remote-control] |
| `/remote-env` | Choose the default cloud environment for cloud sessions started from the CLI | [commands][commands] |
| `/restart` | Restart and resume the session to apply an installed update; Pro, Max or Ultra with a native macOS or Linux install, not WSL (v2.1.288+); alias `/update` | [commands][commands] (read 2026-12-29) |
| `/review` | Alias of `/code-review` (CC v2.1.223+). Before v2.1.223 it was a separate, single-pass, read-only review of a GitHub PR by number | [commands][commands], [code-review-local][code-review-local] |
| `/run` | Bundled skill: start the project's app and use it to see a change working | [commands][commands] (read 2026-12-18) |
| `/run-skill-generator` | Bundled skill: write a project skill that tells `/run` and `/verify` how to build and start the app | [commands][commands] (read 2026-12-18) |
| `/schedule` | Manage cloud scheduled tasks (formerly routines; alias `/routines`) | [remote-control][remote-control] |
| `/simplify` | Reviews changed code for reuse/simplification/efficiency/abstraction-level cleanup via 4 parallel agents and applies the fixes; does not look for correctness bugs (use `/code-review` for that). Former name of `/code-review` before v2.1.147 | [commands][commands] |
| `/status` | Open the Settings interface on the Status tab | [cli-ref][cli-ref] |
| `/subtask <task>` | Spawn a forked background subagent that inherits the conversation; its result returns when done (`/fork` copies into a separate background session instead) | [commands][commands] (read 2026-12-29) |
| `/tags` | Choose up to five of the admin's tags for the session's usage reports; Enterprise plans, depending on the organization's data and compliance setup; needs a claude.ai sign-in and feature-flag fetching, not in cloud sessions (v2.1.345+) | [commands][commands] (read 2026-12-29) |
| `/team-onboarding` | Generate a teammate onboarding guide from the last 30 days of sessions, commands and MCP use; Team and Enterprise subscribers can also get a share link | [commands][commands] (read 2026-12-29) |
| `/tui` | Switch renderer: `/tui fullscreen` (research preview, flicker-free; saves the `tui` setting and relaunches) or `/tui classic` (v2.1.327+; also `default`), syntax `/tui` followed by `classic` or `fullscreen`; `/tui` alone shows the current renderer and why. After a fullscreen session crashes before it has started, the next launch uses the classic renderer and says so ("didn't finish starting last time"); after two failed starts it stays classic until you update or run `/tui fullscreen`. Since v2.1.236 ([fullscreen][fullscreen-docs], read 2026-11-24) | [fullscreen][fullscreen-docs] |
| `/ultrareview` | Alias of `/code-review ultra`, once ultrareview is available to the account — a deep, multi-agent review in a cloud sandbox. Research preview. See [details below](#code-review-review-simplify-and-ultrareview) | [commands][commands], [ultrareview][ultrareview] |
| `/workflow-authoring` | Bundled skill: reference for writing dynamic workflow scripts, available when dynamic workflows are enabled (v2.1.248+) | [commands][commands] (read 2026-12-29) |

The table lists a selection; the [commands][commands] page is the full list (read 2026-12-29).

#### `/code-review`, `/review`, `/simplify`, and ultrareview

Verified against the live [code-review-local][code-review-local], [ultrareview][ultrareview], and [commands][commands] pages, cross-checked with `claude plugin list` and the Claude Code CHANGELOG (CC 2.1.302, Codespaces, 2026-10-18). For the separate marketplace plugin (`code-review@claude-plugins-official`, namespaced `/code-review:code-review`) and the managed GitHub PR service, see [CC-official-plugins-landscape.md § `/code-review` command and ultrareview][plugins-code-review] — all three are distinct from the bundled command below.

**`/code-review` targets** — with no target, it reviews the branch's commits ahead of its upstream branch plus any uncommitted changes (or against `main`, or the previous commit, when there's no upstream):

| To review | Type |
|---|---|
| Current branch + uncommitted changes (default) | `/code-review` |
| Last 15 commits | `/code-review HEAD~15..HEAD` |
| One branch against another | `/code-review main...my-feature` |
| A single commit (`abc1234`) | `/code-review abc1234^..abc1234` |
| A PR by number | `/code-review 1234` |
| A file or directory path | `/code-review src/auth` |

**Effort and flags**: an [effort level][model-config] (`low` through `max`) trades confidence for coverage; the level typed last is reused across sessions (not for `ultra`, and not remembered from a non-interactive `-p` run). `--fix` applies findings to the working tree; `--comment` posts them as GitHub inline comments or a single GitLab merge-request note (GitLab requires CC v2.1.257+); `--max-findings <n>|all|default` caps the findings count (CC v2.1.288+); `--post` preselects posting an `ultra` GitHub-PR review's findings to the PR (CC v2.1.227+). `--stack` reviews a branch and the branches it is stacked on in one run, grouping findings by branch; with `--comment`, each finding goes to its own branch's pull request (CC v2.1.352+, [CHANGELOG][changelog], read 2026-12-29). The review runs as a background subagent by default (foreground with `-p`, with `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`, or when run again while one is in progress; ran inline before CC v2.1.218).

**Aliases and renames**: `/review` is an alias of `/code-review` since **CC v2.1.223**; before that it was a separate, single-pass, read-only review of a GitHub PR by number (and from v2.1.186–v2.1.201 ran the same multi-agent engine as `/code-review medium`). The command was named **`/simplify`** before **CC v2.1.147**, when it applied fixes by default; `/simplify` still exists today as a separate, narrower command — 4 parallel agents reviewing reuse, simplification, efficiency, and abstraction level, with no correctness-bug check.

**`ultrareview`** (`/code-review ultra`, alias `/ultrareview` once available to the account) is a **research preview**: "Ultrareview is a research preview feature. The feature, pricing, and availability may change based on feedback." It launches a fleet of reviewer agents as a cloud session on Anthropic's infrastructure, with every finding independently reproduced and verified. "A review typically takes 5 to 15 minutes." (checked 2026-11-26)

- **User-started only**: the command runs only when invoked as `/code-review ultra` — Claude does not start it on its own. A scheduled task never launches the cloud review (schedule `/code-review` without `ultra`). `claude -p '/code-review ultra'` launches the cloud review and exits before the findings arrive, so it does not return findings; the documented CI/script route is the `claude ultrareview` subcommand, which blocks until the review finishes and prints findings to stdout — but only when a human or script invokes it directly: when Claude runs that subcommand itself (e.g. via the Bash tool), Claude Code refuses the whole-repository-fallback case.
- **Targets**: no argument compares the current branch to the repository's default branch (plus uncommitted/staged changes); a branch name, commit id, or tag can replace the default-branch base; a `github.com` PR number (also `#1234`, `PR 1234`, or a pasted URL) reviews that PR instead. The docs document these three target forms plus a free-text note attached to a branch review; **a file or directory path is not among them** (unlike plain `/code-review`, which does support a path target).
- **Diff handling**: refuses an empty diff (names what it compared against and suggests a fix); reviews the whole repository only on a first commit (after an interactive confirmation; refuses untracked files) or when there is no merge base (again gated on interactive confirmation or the `claude ultrareview` subcommand's own consent).
- **Limits**: a branch review defaults to up to 500 changed files and 8,000 changed lines; the exact values can change, and a refusal names the ones in effect.
- **Billing**: bills against usage credits, not plan-included usage. Pro, Max and Ultra each get three free runs as a one-time, non-refreshing allotment (checked 2026-11-26); after that, "typically $5 to $25 in usage credits depending on the size of the change". A run counts once the cloud session starts, even if stopped early or failed.
- **Platform/compliance restrictions**: unavailable on Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry, and to organizations with Zero Data Retention or the HIPAA configuration applied — in those cases `/code-review ultra` runs a local review instead. "Organizations that use customer-managed encryption keys (CMEK) can't run ultrareview." For CMEK, unlike the other four cases, there is no stated automatic local fallback — the docs say to run `/code-review` directly.

### Undocumented (String Extraction)

| Command | Observed Behavior | Notes |
|---|---|---|
| `/settings` | Routes to `update-config` skill (conversational, modifies `settings.json`; not on the commands page, unverified) | **Not** an alias for `/config`; confirmed CC 2.1.87 |
| `/update-config` | Now documented as a bundled skill, `/update-config [request]`: describe a settings change and Claude edits the matching settings.json; points to `/config` for theme and model | [commands][commands] (checked 2026-11-26) |
| `/bash` | Unknown (unverified; not on the commands page) | String extraction, CC 2.1.87 |
| `/btw` | Now documented: `/btw [question]` asks a side question without adding to the conversation ([btw-gist][btw-gist] earlier) | [commands][commands] (checked 2026-11-26) |
| `/chrome` | Now documented: configures Claude in Chrome settings | [commands][commands] (checked 2026-11-26) |
| `/commit-push-pr` | Combined commit+push+PR workflow (unverified; not on the commands page) | String extraction, CC 2.1.87 |
| `/issue` | Create/reference GitHub issue (unverified; not on the commands page) | String extraction, CC 2.1.87 |

`/ultrareview` was listed here as an undocumented string-extraction finding ("Unknown — enhanced review?", CC 2.1.87). It is now documented: see the [Documented](#documented) table and [details below](#code-review-review-simplify-and-ultrareview).

## Configuration Surface (CC 2.1.87)

CC uses **three distinct configuration layers**. This was confirmed by cross-referencing the CLI binary, extension schema, and interactive `/config` panel.

### Layer 1: `.claude.json` — Interactive Preferences

Written by `/config` panel and UI interactions. Located at `~/.claude/.claude.json` or `.claude/.claude.json` per-project.

| Key | Type | `/config` Label | Source |
|---|---|---|---|
| `fastMode` | boolean | Fast mode (Opus 5.5, Opus 5, Opus 4.8 as of 2026-10-26 — see [CC-fast-mode-analysis.md](CC-fast-mode-analysis.md)) | `/config` panel observation; [fast-mode docs](https://code.claude.com/docs/en/fast-mode) |
| `respectGitignore` | boolean | Respect .gitignore in file picker | `/config` panel observation |
| `theme` | string | Theme | `/config` panel observation |
| `editorMode` | string | (not shown) | File observation |
| `diffTool` | string | (not shown) | File observation |
| `fileCheckpointingEnabled` | boolean | Rewind code (checkpoints) | `/config` panel observation |
| `terminalProgressBarEnabled` | boolean | Terminal progress bar | `/config` panel observation |
| `preferredNotifChannel` | string | Notifications | `/config` panel observation |
| `installMethod` | string | (not shown) | File observation |
| `autoInstallIdeExtension` | boolean | (not shown) | File observation |
| `claudeInChromeDefaultEnabled` | boolean | (not shown) | File observation |

**Not documented** in any first-party page. No dedicated reference exists.

### Layer 2: `settings.json` — Declarative Behavior Config

80+ keys for permissions, hooks, plugins, model, env, statusLine, etc. Documented at [settings][settings]. Written by `/settings` (update-config skill) or manually.

Includes `idleCompaction` (default `true`, v2.1.290+): compacts a long session left idle before its prompt cache expires; see [CC-prompt-caching-behavior.md](../context-memory/CC-prompt-caching-behavior.md#idle-compaction-before-the-cache-expires).

Includes `advisorModel`, the persistent default for the advisor tool — a server-executed API tool, not a local setting; see [CC-advisor-tool-analysis.md](CC-advisor-tool-analysis.md).

Cross-ref: [CC-env-vars-reference.md](CC-env-vars-reference.md), [CC-hooks-system-analysis.md](CC-hooks-system-analysis.md)

### Layer 3: `claudeCode.*` — VS Code Extension Settings

13 IDE-only settings in VS Code `settings.json`. Control how the extension **hosts** Claude, not how Claude **behaves**. Documented at [vs-code][vs-code].

| Setting | Purpose |
|---|---|
| `claudeCode.useTerminal` | Terminal vs native UI |
| `claudeCode.autosave` | Auto-save before read/write |
| `claudeCode.preferredLocation` | Default panel location |
| `claudeCode.initialPermissionMode` | Default permission mode |
| `claudeCode.allowDangerouslySkipPermissions` | Bypass mode |
| `claudeCode.environmentVariables` | Env vars for launch |
| `claudeCode.respectGitIgnore` | File picker gitignore |
| `claudeCode.disableLoginPrompt` | Suppress auth prompts |
| `claudeCode.useCtrlEnterToSend` | Send key behavior |
| `claudeCode.enableNewConversationShortcut` | Cmd+N shortcut |
| `claudeCode.hideOnboarding` | Hide onboarding |
| `claudeCode.claudeProcessWrapper` | Custom launcher |
| `claudeCode.usePythonEnvironment` | Python env |

### Overlap Between Layers

| Key | `.claude.json` | `settings.json` | `claudeCode.*` |
|---|---|---|---|
| `fastMode` | Unverified | Yes | No |
| `respectGitignore` | Yes (fallback) | Yes | Unverified (`claudeCode.respectGitIgnore`) |

Per the [settings reference](https://code.claude.com/docs/en/settings-reference) (checked 2026-11-09), both keys have Scope "Any file", so they follow the normal settings-file precedence. For `respectGitignore`: "When no settings file sets it, Claude Code falls back to `respectGitignore` in `~/.claude.json`, which the `/config` toggle writes." For `fastMode`, "Running `/fast` writes `fastMode: true` to `~/.claude/settings.json`"; the entry does not mention `~/.claude.json`, so the earlier "Yes" in that column is unverified. Neither key is a "Global config" key (those "apply only from `~/.claude.json`"). The VS Code `claudeCode.respectGitIgnore` setting is not on these pages; its relation to the CLI key is unverified.

Cross-ref: [CC-binary-architecture.md](CC-binary-architecture.md)

## Internal and Feature-Gated Tools (Leak-Derived)

The following tools appear in the `@anthropic-ai/claude-code@2.1.88` npm sourcemap exposure (2026-03-31) but are not present in the public tool registry. Categorized by [CLAURST][claurst] analysis. **Unverified — Anthropic has not confirmed these tools.**

### Internal-Only Tools (`USER_TYPE === 'ant'`)

| Tool | Purpose | Gate |
|------|---------|------|
| `ConfigTool` | Modify settings programmatically | `ant` user type |
| `TungstenTool` | Advanced features (undocumented) | `ant` user type |
| `SuggestBackgroundPRTool` | Suggest background pull requests | `ant` user type |

### Feature-Gated Tools

| Tool | Purpose | Feature Gate |
|------|---------|-------------|
| `BriefTool` | Upload/summarize files to claude.ai | — |
| `SendMessageTool` | Inter-agent messaging (UDS Inbox) | `COORDINATOR_MODE` |
| `ListPeersTool` | Discover active CC sessions | `COORDINATOR_MODE` |
| `TeamCreateTool` | Create agent team | `tengu_amber_flint` |
| `TeamDeleteTool` | Delete agent team | `tengu_amber_flint` |
| `MonitorTool` | Monitor MCP servers | — |
| `WorkflowTool` | Execute workflow scripts ([analysis](../agents-skills/CC-dynamic-workflows-analysis.md)) | `WORKFLOW_SCRIPTS` |
| `SleepTool` | Async delays | — |
| `SnipTool` | History snippet extraction | `HISTORY_SNIP` |
| `McpAuthTool` | MCP server authentication | — |
| `SyntheticOutputTool` | Structured output via dynamic JSON schemas | — |
| `VerifyPlanExecutionTool` | Verify plan execution | `CLAUDE_CODE_VERIFY_PLAN` |
| `CtxInspectTool` | Context window inspection | `CONTEXT_COLLAPSE` |
| `TerminalCaptureTool` | Terminal panel capture | `TERMINAL_PANEL` |
| `REPLTool` | Interactive VM shell | `--bare` mode (binary-extracted entry; whether it relates to Code Mode's `REPL` tool, see [Code Mode](#code-mode-v21323), no source says) |

### Kairos-Exclusive Tools (Unreleased)

| Tool | Purpose | Feature Gate |
|------|---------|-------------|
| `SendUserFile` | Push files to user devices | `KAIROS` |
| `PushNotification` | Send push notifications | `KAIROS` |
| `SubscribePR` | Monitor and review PRs autonomously | `KAIROS` |

### Compile-Time Feature Flags

| Flag | Gates |
|------|-------|
| `PROACTIVE` / `KAIROS` | Always-on assistant mode |
| `KAIROS_BRIEF` | Brief command for concise output |
| `BRIDGE_MODE` | Remote control via claude.ai |
| `DAEMON` | Background daemon mode |
| `VOICE_MODE` | Voice input |
| `WORKFLOW_SCRIPTS` | Workflow automation |
| `COORDINATOR_MODE` | Multi-agent orchestration |
| `TRANSCRIPT_CLASSIFIER` | AFK mode (ML auto-approval) |
| `BUDDY` | Companion pet system |
| `NATIVE_CLIENT_ATTESTATION` | Client authenticity verification |
| `HISTORY_SNIP` | History snipping |
| `EXPERIMENTAL_SKILL_SEARCH` | Skill discovery |

Runtime feature gating uses GrowthBook with `tengu_`-prefixed flags and `getFeatureValue_CACHED_MAY_BE_STALE()` to avoid blocking the main loop.

Cross-ref: [CC-agent-teams-orchestration.md](../agents-skills/CC-agent-teams-orchestration.md) — UDS Inbox and Coordinator Mode; [CC-community-reimplementations-landscape.md](../../cc-community/CC-community-reimplementations-landscape.md) — CLAURST full tool registry source

## Cross-References

- [CC-bash-mode-analysis.md](CC-bash-mode-analysis.md) — Bash tool and `!` mode deep-dive
- [CC-hooks-system-analysis.md](CC-hooks-system-analysis.md) — PreToolUse/PostToolUse hook events
- [CC-env-vars-reference.md](CC-env-vars-reference.md) — `BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_OUTPUT_LENGTH`
- [CC-binary-architecture.md](CC-binary-architecture.md) — Binary analysis methodology
- [CC RE landscape](../../cc-community/CC-reverse-engineering-landscape.md) — Community RE tools
- [agent-transports-ipc-landscape.md](../../non-cc/protocols/agent-transports-ipc-landscape.md#transports-and-their-documented-users) — Unix domain sockets (the UDS Inbox listed above) beside other agent transports

## Sources

| Source | Content |
|---|---|
| [CC tools reference][tools-ref] | Authoritative tool list, descriptions, permission requirements |
| [CC CLI reference][cli-ref] | Official slash command documentation |
| [Question auto-continue timeout][tools-q], [`askUserQuestionTimeout`][settings-q] | Time limit for unanswered questions (read 2026-12-16) |
| [CC settings — permissions][permissions] | Permission rule syntax and tool-specific patterns |
| [CC VS Code docs][vs-code] | Extension settings (`claudeCode.*`) |
| CC 2.1.83, Codespaces, 2026-03-27 | Tool inventory snapshot version |
| CC 2.1.87 CLI binary string extraction, 2026-03-29 | Slash commands, config keys, undocumented commands |
| CC 2.1.87 `/config` panel observation, 2026-03-29 | `.claude.json` key inventory |
| CC 2.1.185, Codespaces, 2026-06-22 | `WebFetch` default User-Agent + bot-block status codes (observed) |
| [ZhangHanDong /btw gist][btw-gist] | `/btw` command analysis |
| [CLAURST README][claurst] | Internal/gated tool registry, feature flags |
| [CC code-review-local docs][code-review-local] | `/code-review` targets, effort levels, flags, `/review`/`/simplify` alias history |
| [CC ultrareview docs][ultrareview] | Ultrareview scope, billing, limits, platform restrictions, research-preview status |
| CC 2.1.302, Codespaces, 2026-10-18 | CLI commands and reference pages re-verified live for this pass; `claude plugin list` and CHANGELOG search cross-checked the `/code-review` plugin and `/review-pr` disposition |
| [CC advisor docs][advisor-cc] | `/advisor` command and `advisorModel` setting (accessed 2026-10-26); see [CC-advisor-tool-analysis.md](CC-advisor-tool-analysis.md) |
| [Claude changelog: advisor turn-off][advisor-off] | Turn-off on January 5, 2027, its scope and the environment-variable opt-back (read 2026-12-24) |
| [Claude Code CHANGELOG.md][changelog] | `v2.1.317`/`v2.1.321` account-email-in-outbound-request guardrail, read in full via `gh api repos/anthropics/claude-code/git/blobs/<sha>`, 2026-11-12 (the contents API refuses this file over 1 MB) |
| [Tools reference: the web-fetch subagent][tools-ref-wfs], [sub-agents: available tools][subagents-tools] | Who gets the `web-fetch` subagent, its model, rules and hooks, how to turn it off; no `WebFetch` in the main conversation (read 2026-12-26) |
| [Claude Code CHANGELOG.md][changelog], v2.1.347 and v2.1.353 | Subagent fetches under `WebFetch` allow rules; a web fetch shown as one tool call (read 2026-12-26) |
| CC 2.1.358, 2026-12-26 | `WebFetch` missing from the main conversation, `web-fetch` offered as an agent type (observed) |
| `gh api repos/anthropics/claude-code/issues/107757`, 2026-11-12 | Open issue reporting the account email sent in a `User-Agent` header during web searches |
| [CC Code Mode page](https://code.claude.com/docs/en/code-mode) | Code Mode requirements, enablement, permission checks (accessed 2026-11-17, re-read 2026-11-18) |
| [Cloudflare Code Mode post][cf-code-mode] | Disambiguation: a different, third-party mechanism (2025-09-26, read 2026-11-18) |

[advisor-cc]: https://code.claude.com/docs/en/advisor
[advisor-off]: https://claude.com/changelog/claude-code-advisor-turns-off-by-default
[tools-ref]: https://code.claude.com/docs/en/tools-reference
[tools-ref-wfs]: https://code.claude.com/docs/en/tools-reference#web-fetch-subagent
[tools-ref-wfs-off]: https://code.claude.com/docs/en/tools-reference#turn-off-the-web-fetch-subagent
[subagents-tools]: https://code.claude.com/docs/en/sub-agents#available-tools
[tools-q]: https://code.claude.com/docs/en/tools-reference#question-auto-continue-timeout
[settings-q]: https://code.claude.com/docs/en/settings-reference#askuserquestiontimeout
[changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[code-mode-page]: https://code.claude.com/docs/en/code-mode
[ptc-pointer]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling
[cf-code-mode]: https://blog.cloudflare.com/code-mode/
[issue-107757]: https://github.com/anthropics/claude-code/issues/107757
[commands]: https://code.claude.com/docs/en/commands
[cvp]: https://support.claude.com/en/articles/14604842-cyber-verification-program
[cli-ref]: https://code.claude.com/docs/en/cli-reference
[fullscreen-docs]: https://code.claude.com/docs/en/fullscreen
[code-review-local]: https://code.claude.com/docs/en/code-review-local
[ultrareview]: https://code.claude.com/docs/en/ultrareview
[plugins-code-review]: ../plugins-ecosystem/CC-official-plugins-landscape.md#code-review-command-and-ultrareview
[settings]: https://code.claude.com/docs/en/settings
[settings-ref-viewmode]: https://code.claude.com/docs/en/settings-reference#viewmode
[permissions]: https://code.claude.com/docs/en/permissions#tool-specific-permission-rules
[data-usage]: https://code.claude.com/docs/en/data-usage
[vs-code]: https://code.claude.com/docs/en/vs-code
[fast-mode]: https://code.claude.com/docs/en/fast-mode
[mcp-docs]: https://code.claude.com/docs/en/mcp
[model-config]: https://code.claude.com/docs/en/model-config
[remote-control]: https://code.claude.com/docs/en/remote-control
[btw-gist]: https://gist.github.com/ZhangHanDong
[claurst]: https://github.com/Kuberwastaken/claurst
