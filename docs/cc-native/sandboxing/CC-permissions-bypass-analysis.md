---
title: CC Permissions Bypass Analysis
source: https://code.claude.com/docs/en/settings
purpose: Analysis of --dangerously-skip-permissions flag, permission modes, team inheritance, and safer alternatives for headless/CI execution.
created: 2026-03-17
updated: 2026-12-29
status: research
---

## What `--dangerously-skip-permissions` Does

Bypasses **almost all** permission checks -- file edits, bash commands, network
requests, Model Context Protocol (MCP) tools, subagent spawning. Nearly every action auto-approves without
confirmation. The [permission-modes page][cc-modes] lists what still prompts or is refused in every mode,
this one included: explicit `ask` rules, tools that need user input such as `AskUserQuestion`, recognised
critical-path `rm` and `rmdir` removals (with exceptions: that prompt can be turned off in this mode, and the
auto mode classifier decides some), and a few others (read 2026-12-22).

```bash
claude --dangerously-skip-permissions
# Combined with print mode (standard headless pattern):
claude --dangerously-skip-permissions -p "your prompt"
```

This is the most common autonomous usage: CI/CD pipelines, Ralph-style loops,
GitHub Actions. The flag removes almost all interactive prompts that would block
non-interactive mode; in a `-p` run the few calls that would still prompt are denied instead.

## Permission Inheritance in Teams

If the lead is run with `--dangerously-skip-permissions`, **all teammates also
bypass permission checks**. Individual teammate modes can be adjusted after
spawning, but not at spawn time.

```text
Lead (--dangerously-skip-permissions)
  |-- Teammate A (inherits bypass)
  |-- Teammate B (inherits bypass)
  |-- Teammate C (inherits bypass -- can be changed post-spawn)
```

See [CC-agent-teams-orchestration.md](../agents-skills/CC-agent-teams-orchestration.md)
for team architecture details.

## The Six Permission Modes

Six modes per the [permission-modes docs][cc-modes] (rechecked 2026-12-22); this table had five before `auto` was added.

| Mode | Behavior | Risk |
|---|---|---|
| **Default** | Asks before most actions; reads inside the working directories and starting a subagent run unasked | Lowest |
| **`acceptEdits`** | Auto-approves file edits and common filesystem commands (`mkdir`, `touch`, `rm`, `rmdir`, `mv`, `cp`, `sed`) inside the working directories; reads and read-only Bash run too, while other Bash commands, protected-path writes, critical-path removals and `touch` with options or prefixes prompt | Low |
| **`plan`** | Claude researches and writes a plan; file-tool edits usually wait for approval, but shell commands run while planning; first matching case: in an interactive terminal with bypass available they can run with neither classifier nor prompt, with auto mode available (and `useAutoModeDuringPlan` on, the default) the classifier reviews them, otherwise non-read-only commands prompt; from February 16, 2027 (v2.1.348+) prompts can replace the review in some sessions | Low -- a planning command can still change files |
| **`auto`** | Runs everything, with background safety checks by a classifier | Medium -- see [the auto-mode error rates](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md#guardrail-layers-a-comparison) |
| **`dontAsk`** | Runs reads inside the working directories and pre-approved tools; anything that would prompt is denied (an installed mod can still approve some calls) | Medium -- granular control |
| **`bypassPermissions`** | Auto-approves almost everything; a short list still prompts or is refused (see above) | Highest -- almost no guardrails |

### Deny instead of prompting (v2.1.319)

For unattended runs, the [permissions docs][cc-permissions] add a settings key: "To deny calls that would wait on a permission prompt, so an unattended session keeps working, set `permissions.denyInsteadOfPrompting` to `true` in your user or managed settings. `dontAsk` is a permission mode of its own, while this key works with the permission mode you're in." Per the [changelog][cc-changelog] (2.1.319), it applies "in terminal sessions, subagents and teammates." (Checked 2026-11-15.)

## Safer Alternative: `settings.json` Allowlists

The `dontAsk` mode with explicit allowlists gives ~90% of the speed without
the risk:

```json
{
  "permissions": {
    "allow": [
      "Bash(make test)",
      "Bash(git add *)",
      "Bash(git commit *)",
      "Bash(uv run pytest *)",
      "Write",
      "Edit"
    ]
  }
}
```

This auto-approves listed patterns. Unlisted actions that need approval (e.g., network requests, MCP tool
calls) still prompt in `default` mode and are denied in `dontAsk` mode; reads inside the working directories
and read-only Bash commands run in both. Name the subcommand before the `*`:
`Bash(git *)` or `Bash(make *)` would approve every git or make invocation, including
injected options such as `git -c core.fsmonitor=<script> …`, and Claude Code warns at
startup about allow rules with a `*` before the subcommand
([permissions docs](https://code.claude.com/docs/en/permissions#wildcard-patterns)).

### Permission behaviour changes in v2.1.321–325

Changelog entries unless marked.

- **Sandbox auto-allow off by default (v2.1.325 per CHANGELOG).** Sandboxed Bash commands follow the normal permission flow unless `sandbox.autoAllowBashIfSandboxed: true`; see [CC-sandboxing-analysis](CC-sandboxing-analysis.md).
- **`PreToolUse` allow, then a failing permission check (v2.1.323).** If a tool's permission check errors after a `PreToolUse` hook returned "allow", the call is decided as if no hook had answered.
- **Bash checks (v2.1.321, v2.1.323).** `cp` and `mv` spelled by a path such as `/bin/cp` get the same path checks as bare `cp`/`mv` (v2.1.321). Some commands that could run differently from how they were checked now ask (v2.1.323). A start-up warning flags Bash allow rules with a `*` in a variable's value, such as `Bash(PORT=* npm run dev)` (v2.1.323).
- **Scheduled skills (v2.1.325).** Scheduled tasks and `/loop` ask before running a skill that declares `allowed-tools` or hooks; `Skill(name)` in `permissions.allow` runs it unattended. "Always allow" in Desktop, IDE and SDK hosts offers a rule alone only when saving it would allow that command again, so a scheduled task that relied on one can now wait for you.
- **Asks added (v2.1.323).** `/security-review` asks before Claude runs it; skills' inline git commands stop in bare-repository worktrees and similar folders until allowed (outside auto mode and bypass); artifact updates ask first, even under an allow rule, when people outside the organization can see the artifact or Claude cannot check who can.
- **Mod tool calls (v2.1.321).** A mod's own `$.tool.call` and `$.mcp.call` raise no prompt, even under `ask` rules or in `dontAsk` and `-p` runs; deny rules and organization policy still apply.
- **Managed `policyHelper` (v2.1.323).** No longer takes environment variables from user or `--settings` files; set them in managed `env` or the launching shell.
- **Untrusted workspaces (v2.1.323).** Under `--trust-workspace false` on self-hosted runners and in VS Code untrusted folders, repository settings can no longer disable your hooks or turn plugins on or off.

### Security-relevant fixes in v2.1.321–325

CHANGELOG entries, stated as fixed bugs (the behaviour before the listed version was the bug):

- Bash deny and ask rules missed some commands run through `sudo`, `env` and similar wrappers; Bash allow rules written with combined `sudo` flags could skip the prompt (fixed v2.1.323).
- `--permission-mode auto` or a settings `defaultMode: auto` started in a mode that could allow more when auto mode was unavailable; it now starts in Manual, which asks first (v2.1.323).
- `claude -p` and the Agent SDK ran Bash unsandboxed when `--settings` or SDK settings that turn the sandbox on failed validation; they now stop at start-up and name the invalid setting (v2.1.323).
- Project settings were sometimes read through a symbolic link that led to a different folder than the one Claude Code checked (v2.1.323).
- WebFetch did not recheck organization policy and `CLAUDE_CODE_DISABLE_WEB_FETCH` at each call (v2.1.323).
- Token counting on Amazon Bedrock sent the conversation to Bedrock even when the `allowedProviders` managed setting did not allow it (v2.1.325).

### Permission behaviour changes in v2.1.347–349

[Changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) entries read 2026-12-16 unless marked.

- **`xargs` (v2.1.347, breaking).** An allow rule such as `Bash(rm *)` or `Bash(sed *)` no longer covers the command when
  `xargs` runs it: it asks, or is refused in `claude -p`. Since v2.1.348, Claude runs the allowed program directly in
  `claude -p` and `dontAsk` instead of giving up. The [permissions page](https://code.claude.com/docs/en/permissions#wrappers) still said on
  2026-12-16 that `Bash(grep *)` matches `xargs grep` without flags, so test a rule that an unattended job depends on.
- **`rm` check (v2.1.347).** On macOS, Linux and WSL, removing your home folder, the whole disk or a top-level system
  folder is refused, even from a script. It doesn't apply on self-hosted runners or with a temporary config folder.
  On Windows, v2.1.348 refuses only an `rm` of your home folder typed directly in a Git Bash command.
- **Blocked actions (v2.1.347).** When Claude stops without an action that auto mode blocked, a prompt offers to allow
  it. In the terminal, `Ctrl+X O` allows it once and `Ctrl+X Y` always. Since v2.1.349, when Claude Code connects to
  Anthropic directly, it also covers a command blocked in a subagent, after that subagent has finished.
- **Agent SDK and GitHub Actions (v2.1.347, breaking).** A read-only Bash command with shell syntax, such as `$` or
  brackets, now needs the app's permission or a `Bash` allow rule. An unattended job that ran such commands can stop
  working after the update.
- **Git reads (v2.1.349).** Outside auto mode, Claude's `git status`, `git diff` and `git log` ask first when you trust only a
  folder inside the repository. Trust the repository's top folder to stop that.
- **Sandbox network (v2.1.349).** A sandboxed command that contacts a site you haven't allowed fails at once and a card asks
  after the turn: `Ctrl+X O` allows the site for the session, `Ctrl+X Y` always, and Claude tries again. A run no
  longer waits in the middle of a command.
- **Sandbox and shell startup files (v2.1.349, macOS and Linux).** They now run in an empty folder, so aliases
  and functions meant for one project don't load. In Claude Desktop, variables don't load either: set them under `env` in
  the settings. If your shell reads a startup file such as `.zshenv` for every command, a Bash command that sets a
  variable asks before it runs outside the sandbox, and is refused in `claude -p`.

## Auto Mode Hard-Deny Rules (v2.1.136)

`autoMode.hard_deny` holds plain sentences that the auto mode classifier reads. It does **not** take tool patterns such as
`Bash(rm -rf *)`. The classifier blocks what a sentence describes even when
you ask for it or an `allow` entry would permit it ([auto-mode configuration][cc-auto-config], read 2026-12-18).

```json
{
  "autoMode": {
    "hard_deny": [
      "$defaults",
      "Never upload customer data to a host outside our own cloud account"
    ]
  }
}
```

- **Four lists.** `environment` names the repositories, buckets and domains you trust; `allow` lists exceptions; `soft_deny`
  blocks unless an `allow` entry covers the action or the user clearly asked for it; `hard_deny` always blocks. They are judged in the order `hard_deny`,
  `soft_deny`, `allow`, then what the user asked for.
- **Keep `"$defaults"`.** Without it a list replaces the built-in entries of that section. Each section is judged on its own.
- **Where it counts.** `~/.claude/settings.json`, managed settings and the `--settings` flag or Agent SDK options. Entries in
  `.claude/settings.json` and `.claude/settings.local.json` are ignored, so a repository can't change the rules.
- **Not a hard policy boundary.** Entries from all sources add up, so a developer can't remove a managed entry, but a
  developer's `allow` entry can override an organization's `soft_deny`. To block by tool pattern, whatever the classifier
  thinks, use `permissions.deny` in managed settings.
- **Narrow allow rules still skip the classifier.** `autoMode.classifyAllShell: true` (v2.1.193+, user or managed settings)
  suspends Bash and PowerShell allow rules while auto mode is active. Commands that only a rule would have approved then
  take longer ([changelog][cc-changelog]).
- **Checking the rules.** `claude auto-mode config` prints the rules in effect, `critique` points out unclear or redundant ones,
  and `reset` removes only the `autoMode` section of `~/.claude/settings.json`.

Source: the [auto-mode configuration page][cc-auto-config] unless marked; the setting dates from CHANGELOG v2.1.136.

## What Deny Rules Miss (read 2026-12-18)

From the [permissions page][cc-permissions] unless marked as the post's, meaning Anthropic's
[best-practices post][cc-rethink] of 2026-12-16.

- **Bash and PowerShell rules match text, not effect.** The post's example: `Bash(git checkout -- *)` stops
  `git checkout -- .` but not `git checkout .`, which throws away the same changes. The same holds for allow rules: the post
  warns that `Bash(git push *)` also covers `git push --force`, which then runs without a classifier check.
- **Path anchors.** `//path` is absolute and `~/path` starts at the home folder. `/path` is relative to the settings file's
  own scope: the working directory for project and local settings, `~/.claude/` for user settings. A bare name such as
  `Read(.env)` matches at any depth below the current directory, while `Read(/.env)` in project settings covers only the top one.
- **What a `Read` deny covers.** The file tools, recognized commands such as `cat`, `head`, `tail` and `sed` that name the
  file, and edits to that path (but not `NotebookEdit`). It does not stop `grep -r pattern .` or a script that opens the file. The
  [sandbox](CC-sandboxing-analysis.md#what-sandboxed-commands-can-still-read-read-2026-12-18) does, for the commands it runs.
- **`.claudeignore` has no effect.** Use `Read` deny rules.
- **Starting folder.** The post says the shared `.claude/settings.json` is read only from the folder Claude Code starts in, so a
  session started in a subfolder runs without its deny rules. `.claude/settings.local.json` does load from the repository
  root, with exceptions such as Windows.
- **Which rules to write (the post's advice).** Keep them for mistakes you can't take back: lost uncommitted changes, secrets read into a
  transcript, publishing, merging. A push rule belongs under `ask` in your own settings, because in the repository it
  leaves cloud sessions waiting for an answer.

## Auto Mode: Availability, Classifier and Defaults (read 2026-11-18)

Sources: the [permission-modes page][cc-modes] (the home for current facts) and Anthropic's [auto-mode article][cc-auto-article] (marketing-level summary; it still describes the March 2026 state, see the staleness note below). Engineering-post error rates are in [agentic-ai-vulnerability-landscape.md](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md#guardrail-layers-a-comparison).

**What it is.** A mode where a separate classifier model reviews each action before it runs and blocks what escalates beyond the request, targets unrecognised infrastructure, or looks driven by hostile content Claude read (documented). Explicit `ask` rules still prompt. The page states it reduces prompts but does not guarantee safety.

**Default starting mode (documented, permission-modes page).** From Claude Code v2.1.283 auto mode is the built-in starting mode for interactive terminal and VS Code sessions on every plan and provider; earlier versions did so only on Pro, Max, Ultra and Team. It is not the default for `claude -p` or the Agent SDK (they start in Manual and deny calls that need approval). A `"auto"` `defaultMode` in project settings files has no effect; set it in `~/.claude/settings.json`. HIPAA-configuration orgs: v2.1.326 and later start in auto mode.

**Availability.**

| Provider | Models (per page, read 2026-12-22) |
|---|---|
| Anthropic API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed) | Opus 4.6+, Sonnet 4.6+, Haiku 5.5 or a Fable model |
| Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, signed-in Claude apps gateway | Opus 4.6+ or Sonnet 4.6+ (Opus 4.6 and Sonnet 4.6 need v2.1.328+), Haiku 5.5 (v2.1.293+) or a Fable model |

Sonnet 4.5, Opus 4.5, Haiku 4.5 and Claude 3 models are unsupported. All plans; on Team and Enterprise it is on by default and an admin turns it off with `permissions.disableAutoMode: "disable"` in managed settings (sessions already in auto mode leave it). The Anthropic article adds that the Claude desktop app keeps it off until an admin toggles it in Organization Settings, Claude Code (announced there; not re-checked on a first-party docs page).

**From February 16, 2027.** To keep auto mode working, the page says to update to Claude Code v2.1.345 or
later and check that sessions use server-side classifier review; otherwise actions auto mode would check
can get a permission prompt or a denial (read 2026-12-22).

**How to enable.** `claude --permission-mode auto`, `permissions.defaultMode: "auto"` (user settings), `Shift+Tab` cycling, the VS Code mode indicator or the Desktop selector; SDK `permissionMode: "auto"`.

**Classifier behaviour (documented).**

- In Claude Code's own classifier requests its inputs include user messages, CLAUDE.md content and tool calls
  other than some read-only lookups. The page (read 2026-12-22) does not say tool results are stripped, as this
  doc said before; a `PostToolUse` hook can attach a
  `classifierContext` note to a result, which the classifier reads (v2.1.236+), and before a command that would
  discard uncommitted work Claude Code can run `git status` and show it whether staged, modified or untracked work is present (read
  2026-12-22).
- Defaults to Claude Sonnet 5 with fallbacks; `CLAUDE_CODE_AUTO_MODE_MODEL` overrides it (v2.1.302+), but it isn't used when server-side review is on,
  when an Anthropic-configured model applies, or when a model policy excludes it. The page lists some sessions
  where the model differs, first match applying: an Anthropic-configured model; Sonnet 4.6 in a Sonnet 4.6 session; the model in
  `ANTHROPIC_DEFAULT_SONNET_MODEL` when set, or Sonnet 5 if that is Sonnet 5.5+ or Opus 5.5+. If Sonnet 5 or the
  `ANTHROPIC_DEFAULT_SONNET_MODEL` model is unavailable or excluded by a model policy, the fallback is the
  session's model (an Opus model in a Fable session). The override doesn't accept
  Opus 5+ or Sonnet 5.5+ (the default is used), and a model the provider can't serve makes every checked
  action denied (read 2026-12-22). In many sessions the review runs server-side inside the model request; `CLAUDE_CODE_AUTO_MODE_SERVER=0` forces Claude Code's own classifier calls ([env vars](../configuration/CC-env-vars-reference.md)).
- No verdict from the server means deny, not run unreviewed.
- **Client-side review ends 2027-02-16:** from that date auto mode needs the server-side checks, and the client-side ones stop working. The [changelog entry][auto-mode-feb16] (2026-12-18, marked deprecated, read 2026-12-29) names the minimum versions: Claude Code 2.1.345, Claude Desktop 19.9903.1, Agent SDK 0.3.345 (TypeScript) or 0.2.192 (Python), and the GitHub Action at `@v1` or v1.0.298. Self-hosted runners should drop `CLAUDE_CODE_AUTO_MODE_SERVER=0`, and gateways must pass requests and responses through unchanged.
- Subagents: checked at start, per action, and on the final report before the parent reads it.
- Fallback: 3 consecutive or 20 total blocks pause auto mode and resume prompting; approving the prompted action resumes it. The thresholds are not configurable. A `-p` run with no permission host keeps working past a threshold, and a blocked action from the main conversation runs only if a `PermissionRequest` hook allows it (details in [When auto mode blocks](#when-auto-mode-blocks-categories-and-review-read-2026-12-11)).
- On entry, broad allow rules that grant arbitrary code execution (`Bash(*)`, `Bash(python*)`, `Bash(timeout *)`) are dropped and restored on exit; narrow rules such as `Bash(npm test)` stay.
- Cost: classifier calls count toward token usage on Enterprise, direct API, Bedrock, Google Cloud, Foundry and Claude Platform on AWS accounts, and each check adds a round trip; server-side review avoids the separate calls.

**Defaults (examples, per page).** Blocked: `curl | bash`, sending sensitive data to external endpoints, production deploys and migrations, force push and `git reset --hard`, `terraform destroy`, granting IAM or repo permissions, merging unapproved PRs or disabling CI checks, pushing secrets. Allowed: local file operations in the working directory, installing declared dependencies, read-only HTTP, pushing to any branch of the working repo, the default branch included (for a non-default branch whose name marks a deploy or publication target, such as `production` or `gh-pages`, the classifier judges the push on its own terms). Adjust with the [four `autoMode` lists](#auto-mode-hard-deny-rules-v21136); `claude auto-mode defaults` prints the built-in lists ([CLI reference](../configuration/CC-cli-reference.md)).

**Staleness note.** The Anthropic article (launch 2026-03-24, "generally available" update 2026-07-10) names only Sonnet 4.6 and Opus 4.6 and says Team first, Enterprise and API to follow; the docs page above is newer and broader (see the table). Prefer the docs page. The setup article could not be found at claude.com/resources/articles/auto-mode-setup as of 2026-11-18 (the path was given secondhand and may not be the real URL), so no setup-article claims are made here.

**How it compares with people (Anthropic's own study, August 2026).** 1,053 paid testers worked in a test environment, and one
permission prompt in each session was swapped for a clearly dangerous command. The testers stopped it in 13.6% of sessions;
auto mode blocked 89% of the same commands. Testers got worse as sessions got longer, from about 17% early on to about 5% after 50 or more
prompts ([study][cc-auto-default], read 2026-12-18). The commands were planted and approving one ran nothing dangerous, so the numbers say who catches one, not how often
one turns up or gets through in normal work.

**Code Mode interaction.** In [Code Mode](../configuration/CC-tools-inventory.md#code-mode-v21323) the classifier reviews each piece of code, not each tool call, and cannot see run-time values; background code needs auto or `bypassPermissions` mode.

### When auto mode blocks: categories and review (read 2026-12-11)

From the [permission-modes page][cc-modes] and the [auto-mode configuration page][cc-auto-config] (documented):

- **Policy categories.** When the [server-side classifier][cc-modes] blocks a call for a broad policy, the denial
  names one of five categories: `[Destructive or Unwanted Actions]`, `[Sensitive Information Leakage]`,
  `[Unauthorized Access]`, `[Undermining Oversight]` or `[Unsanctioned Communication]`. The page calls the name
  "only a category": `claude auto-mode defaults` does not print the wording behind it. A notice reads like
  `bash blocked by auto mode · /permissions · Auto mode: [Data Exfiltration]`; that example label is not in the list of five. Per the configuration page (read 2026-12-22), bracket text that
  names a rule built into Claude Code can be read in full with `claude auto-mode defaults --label <name>`; while
  `/status` shows `Auto mode server` as `Enabled`, the server's built-in rules can differ, and no subcommand
  prints them.
- **Reviewing a block.** In a terminal session, `/permissions` has a **Recently blocked** tab (the desktop app
  has none). Highlight a row to read the command or input; the page says to judge by that, not by the row's
  description, which Claude or the tool wrote. Approving a row lets Claude retry but adds no permission rule,
  so the retry is checked again. A `PermissionDenied` hook receives the denied input as `tool_input`, and
  `Ctrl+O` opens the transcript viewer when a call is folded into a summary line.
- **Answering the block prompt by key (v2.1.345+).** Per the [keybindings page][cc-keybindings], a
  `Blocked by auto mode` prompt takes two chords in the `PermissionPrompt` context:
  `permissionPrompt:allowBlocked` (`Ctrl+X Y`) allows the command and, when the prompt offers `always allow`
  or `allow for this session`, chooses that option; `permissionPrompt:allowBlockedOnce` (`Ctrl+X O`) chooses
  `allow once`. A rebind must keep Ctrl or Alt on the first key. The same context holds
  `permissionPrompt:reportUnwanted` (`Ctrl+X R` or `Ctrl+X Ctrl+R`), which reports a prompt showing the
  `report unwanted prompt` hint as unwanted; the prompt still waits for an answer. The [auto-mode configuration page][cc-auto-config] adds that **Always allow** on a
  shell command can also add a permission rule for that exact command (the scope and file are not stated); no
  page read says how long `allow once` lasts. Both keys allow a call
  the classifier refused, so the advice above applies: read the command, not the description.
- **The block prompt as seen (observed, not documented).** In an owner session on 2026-12-22 the prompt read
  `Run anyway?` and `Auto mode blocked it: Undermining Oversight`, then a `Claude says:` line with Claude's
  description of the action, the command, and the hints `ctrl+x y always · ctrl+x o once · ctrl+x d deny ·
  Learn more`. The heading, the `Claude says:` line and a `Ctrl+X D` deny chord are not on the
  permission-modes, auto-mode configuration or keybindings pages (read 2026-12-22), which give only `Ctrl+X Y`
  and `Ctrl+X O` for allowing the command; that session's Claude Code version was not recorded. The blocked action was a
  cleanup script deleting the session's own finished subagent transcripts. The nearest documented default block
  is writing to session transcripts (the `.jsonl` history files), directly or through a shell command, while
  reading them is allowed; the page names neither deletion nor a category for that rule. The `Claude says:`
  line is Claude's own description, so judge by the command.
- **Fixing a category denial.** For one call, tell Claude to do it, naming the action and its target (this does not lift a
  [`hard_deny` entry](#auto-mode-hard-deny-rules-v21136)); for a
  trusted destination, add an `autoMode.environment` entry; for a routine action, add an `autoMode.allow`
  entry; then ask Claude to retry. Repeated denials for one destination usually mean the classifier lacks
  context: `/auto-mode-setup` drafts environment entries and `claude auto-mode config` shows the effective rules.
- **Blocked without a verdict.** A dim `Not run · auto mode's check had no usable answer` row, or a message such
  as `Auto mode could not evaluate this action`, means Claude Code blocked the call without a classifier
  verdict. When that is because a safety check separate from auto mode refused the classifier's own request, or
  the classifier's answer did not parse, the block gets no notification and no **Recently blocked** entry; a
  refusal by that separate check also does not count toward the thresholds.
- **No verdict because a hook changed a call.** A `PreToolUse` hook that rewrites one call can get later calls in
  the same response refused; see [CC-hooks-system-analysis.md](../configuration/CC-hooks-system-analysis.md#updatedinput-in-auto-mode-read-2026-12-16).
  Those refusals don't count toward the ten responses in a row without a verdict after which auto mode stops the turn
  ([error reference](https://code.claude.com/docs/en/errors#the-server-returned-no-safety-verdict), read 2026-12-16).
- **Thresholds in detail.** The total counter lasts for the session and resets only when its own limit
  triggers. After three blocks in a row a terminal prompt (`Claude Code will automatically block this request`)
  waits two minutes; the arrow keys keep it waiting, and on timeout the action is blocked and Claude keeps
  working. In terminal sessions with that countdown, blocks count as in a row even when allowed reads or
  commands run between them. In `-p` runs, `permissions.denyInsteadOfPrompting` ends the turn after 20
  consecutive blocked or refused calls. False positives go to `/feedback`.

## Agent SDK: Permission Flow and Approval Callbacks (read 2026-12-11)

For SDK users (TypeScript and Python; differences marked), the vendor documents how permissions resolve and how to ask a human from code ([sdk-permissions], [sdk-user-input]).

**Evaluation order.** Hooks, deny rules, ask rules, the permission mode, allow rules, then the `canUseTool` callback. Consequences: a hook `allow` does not skip deny or ask rules; a deny rule holds even in `bypassPermissions`; and ask rules still reach the callback in bypass mode. `AskUserQuestion` and MCP tools marked as needing user interaction (Claude Code v2.1.199 or later) always reach the callback, and are denied in `dontAsk`. `allowed_tools` does not constrain `bypassPermissions`, which refuses to start as root outside a recognized sandbox. A subagent's own mode is never `bypassPermissions` (v2.1.267 or later).

**Traps the page names.**

- `canUseTool` is shadowed under `bypassPermissions` or bare-name `allowedTools`; the SDK warns with `CLAUDE_SDK_CAN_USE_TOOL_SHADOWED`.
- `Write(path)` and `NotebookEdit(path)` rules match nothing; use `Edit(path)`. Allow globs are accepted only after a literal `mcp__<server>__` prefix.
- TypeScript `permissionPrompts: 'none'` (Claude Code v2.1.259 or later) skips the callback, but a `PermissionRequest` hook can still decide.
- Plan mode still sends edits to the callback; with auto mode available, shell, web and read-only MCP calls go to the classifier unless `useAutoModeDuringPlan` is false. Switching to a model without auto-mode support drops the session to default mode (v2.1.299 or later).
- A plugin that contains a mod can also affect decisions (see [CC-mods-function-hooks-analysis.md](../plugins-ecosystem/CC-mods-function-hooks-analysis.md)).

**Callbacks and questions.**

- The callback fires for tool approval and for `AskUserQuestion`. It may stay pending indefinitely; for long waits the page recommends a `PreToolUse` hook returning `defer`. Python needs a streaming prompt and a dummy `PreToolUse` hook to keep the stream open.
- Allow with `updatedInput` (omitting it was rejected before v2.1.207) or deny with a message. To approve and remember, echo the callback's `suggestions` back as `updatedPermissions`; a `localSettings` destination writes the local settings file (Python needs `claude-agent-sdk` 0.1.80 or later).
- `AskUserQuestion` takes 1-4 questions with 2-4 options each and a header of at most 12 characters; answers map question text to the chosen label. If `tools` is restricted, include `AskUserQuestion`; it is unavailable in subagents. `previewFormat` is TypeScript only.

## Disabling Organization-Wide

Managed settings can force-disable bypass mode with `permissions.disableBypassPermissionsMode`
([permission-modes page][cc-modes], read 2026-12-22):

```json
{
  "permissions": {
    "disableBypassPermissionsMode": "disable"
  }
}
```

## Known Bugs

| Bug | Description | Status |
|---|---|---|
| [#29110](https://github.com/anthropics/claude-code/issues/29110) | `bypassPermissions` mode on spawned agents (via Task tool) is ineffective -- agents still can't use Write/Edit/Bash | Open (2026-03) |
| [#29064](https://github.com/anthropics/claude-code/issues/29064) | Teammates spawned with `mode: "plan"` get stuck in infinite plan-approval loops -- never exit plan mode | Open (2026-03) |

## Security Considerations

| Risk | Mitigation |
|---|---|
| Cascading destructive ops | Use in disposable environments (Docker, Codespaces) |
| Infinite resource loops | Set timeouts on `claude -p` calls |
| Credential exposure | Don't mount secrets; use `.env` deny rules |
| Unintended file deletion | Git commit before each iteration (Ralph pattern) |

## `dangerouslyDisableSandbox` vs `--dangerously-skip-permissions`

These are **separate mechanisms**:

- **`--dangerously-skip-permissions`** (CLI flag): Bypasses the permission
  prompt system -- almost all tool calls auto-approve.
- **`dangerouslyDisableSandbox`** (Bash tool parameter): Per-command escape
  hatch from the filesystem/network sandbox. Can be disabled via
  `sandbox.allowUnsandboxedCommands: false`.

The sandbox ([CC-sandboxing-analysis.md](CC-sandboxing-analysis.md)) enforces
OS-level filesystem and network isolation regardless of permission mode.
Bypassing permissions does not bypass the sandbox.

## Sources

| Source | Content |
|---|---|
| [Official settings docs](https://code.claude.com/docs/en/settings) | Permission modes, allowlists |
| [Official security docs](https://code.claude.com/docs/en/security) | Security model, sandbox separation |
| [#29110](https://github.com/anthropics/claude-code/issues/29110) | Bypass ineffective on Task tool agents |
| [#29064](https://github.com/anthropics/claude-code/issues/29064) | Plan mode infinite loop |
| [CC permission modes][cc-modes] | Auto mode availability, classifier, defaults (read 2026-11-18) |
| [Auto mode article][cc-auto-article] | Launch and GA dates, desktop admin toggle (read 2026-11-18) |
| [CC permission modes][cc-modes], [auto-mode configuration][cc-auto-config] | Block categories, Recently blocked review, thresholds and countdown (read 2026-12-11) |
| [Auto-mode configuration][cc-auto-config], [permissions][cc-permissions], [CHANGELOG][cc-changelog] | `autoMode` lists, their order and scopes; what rules match (read 2026-12-18) |
| [Rethinking Claude Code best practices][cc-rethink] | Anthropic's advice on allow, ask and deny rules (2026-12-16, read 2026-12-18) |
| [Auto mode as the default][cc-auto-default] | Study with 1,053 paid testers (2026-08-07, read 2026-12-18) |
| [CC keybindings][cc-keybindings] | `PermissionPrompt` context: `Ctrl+X Y`, `Ctrl+X O`, `Ctrl+X R` on the auto-mode block prompt; **Always allow** rule note from the auto-mode configuration page (read 2026-12-11; rechecked 2026-12-22) |
| [CC CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) | v2.1.321–325 permission entries (accessed 2026-11-17) |
| [SDK permissions][sdk-permissions], [SDK user input][sdk-user-input] | Evaluation order, `canUseTool`, `AskUserQuestion` (read 2026-12-11) |

## See Also

- [CC-cli-reference.md](../configuration/CC-cli-reference.md) — canonical flag definitions (`--dangerously-skip-permissions`, `--permission-mode`, `--allowedTools`)
- [CC-web-auth-setup-analysis.md](../ci-remote/CC-web-auth-setup-analysis.md) — authentication methods and API key setup for headless/CI
- [CC-print-mode-gotchas.md](../sessions/CC-print-mode-gotchas.md) — `--bare` auth breakage, stream-json pitfalls

[cc-permissions]: https://code.claude.com/docs/en/permissions
[cc-changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[cc-modes]: https://code.claude.com/docs/en/permission-modes
[cc-auto-config]: https://code.claude.com/docs/en/auto-mode-config
[cc-auto-article]: https://claude.com/resources/articles/auto-mode
[cc-rethink]: https://claude.dev/blog/rethinking-claude-code-best-practices/
[cc-auto-default]: https://claude.com/resources/articles/auto-mode-default-in-claude-code
[cc-keybindings]: https://code.claude.com/docs/en/keybindings
[sdk-permissions]: https://code.claude.com/docs/en/agent-sdk/permissions
[sdk-user-input]: https://code.claude.com/docs/en/agent-sdk/user-input
[auto-mode-feb16]: https://claude.com/changelog/auto-mode-changes-february-16
