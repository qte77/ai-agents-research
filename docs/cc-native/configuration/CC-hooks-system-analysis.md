---
title: CC Hooks System Analysis
source: https://code.claude.com/docs/en/hooks
purpose: Analysis of Claude Code hooks system for automation, quality gates, and headless CC workflow integration.
created: 2026-03-07
updated: 2026-12-18
status: adopt
---

**Details:** Generally available; v1.0.38+, extensively evolved through v2.1.218

## What Hooks Are

Shell commands that execute in response to CC lifecycle events. Configured in
`.claude/settings.json` (project) or `~/.claude/settings.json` (user). Hooks
run locally, outside the sandbox, with full system access.

## Hook Events

| Event | Trigger | Since | Key Use Cases |
| ----- | ------- | ----- | ------------- |
| `PreToolUse` | Before any tool executes | v1.0.38 | Approval/denial gates, context injection via `additionalContext` (v2.1.9), input modification via `updatedInput` (v2.1.0) |
| `PostToolUse` | After any tool completes | v1.0.38 | Logging, trace collection, quality checks |
| `Stop` | Before session ends | v1.0.38 | Cleanup, final validation, re-prompting (Ralph Wiggum pattern) |
| `SessionStart` | Session begins | v1.0.62 | Repo maintenance, env setup; deferred for ~500ms faster startup (v2.1.47) |
| `Setup` | Fires on `--init-only`, or `--init` / `--maintenance` in `-p` mode (matchers `init`, `maintenance`); not on ordinary repo initialization; exit code and stderr ignored | v2.1.10 (unverified; not on the hooks page) | One-time preparation in CI or scripts |
| `PermissionRequest` | User prompted for permission | v2.0.45 | Automatic approval/denial policies (v2.0.54: processes 'always allow') |
| `SubagentStart` | Subagent spawns | v2.0.43 | Subagent monitoring; `agent_id`/`agent_transcript_path` fields added to `SubagentStop` hooks (v2.0.42), not `SubagentStart` |
| `TeammateIdle` | Agent Teams teammate becomes idle | v2.1.33 | Work redistribution, progress tracking |
| `TaskCompleted` | Agent Teams task finishes | v2.1.33 | Dependency unblocking, aggregation triggers |
| `WorktreeCreate` | Git worktree created | v2.1.50 | Environment setup for isolated agents |
| `WorktreeRemove` | Git worktree removed | v2.1.50 | Cleanup after agent completes |

This table covers 11 events. The [hooks reference](https://code.claude.com/docs/en/hooks) lists 34 (checked 2026-11-26), among them `UserPromptSubmit`, `SubagentStop`, `PreCompact`, `SessionEnd` and `Elicitation`; use that page for the full list.

## Hook Configuration

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "echo 'checking bash command'" }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "*",
        "hooks": [
          { "type": "command", "command": "/path/to/trace-collector.sh" }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "make validate" }
        ]
      }
    ]
  }
}
```

### Key Configuration Fields

| Field | Description | Since |
| ----- | ----------- | ----- |
| `matcher` | Tool name filter (`*` for all, specific tool name) | v1.0.38 |
| `command` | Shell command to execute (string form — passed to shell) | v1.0.38 |
| `args` | `string[]` exec form — spawns the command directly without a shell, so path placeholders never need quoting. Mutually exclusive with `command`. | v2.1.139 |
| `continueOnBlock` | Optional field in the prompt-hook configuration table of the current hooks docs (checked 2026-11-26); not `PostToolUse`-only. On the events it applies to, `true` feeds an `ok: false` reason back to Claude and continues instead of ending the turn (default `false`). Agent hooks have no such field. | v2.1.139 (unverified; not on the hooks page) |
| `once` | Runs once per session, then is removed. Only honored for hooks declared in **skill frontmatter**; ignored in settings files and agent frontmatter (see examples below, which predate this scoping). | v2.1.0 |
| `model` | Custom model for hook evaluation | v2.0.41 |
| `tool_use_id` | Available in hook input | v2.0.43 |

### Hook Return Values

Hooks can return JSON to influence CC behavior:

- **`additionalContext`**: Inject context into the agent's next turn (PreToolUse, v2.1.9)
- **`updatedInput`**: Modify tool input (PreToolUse, v2.1.0); alone, or with an allow or ask decision. In auto mode, see [below](#updatedinput-in-auto-mode-read-2026-12-16)
- **Approval/denial**: PermissionRequest hooks can auto-approve or auto-deny (v2.0.45)
  - Community example: [Plannotator](../../cc-community/CC-community-tooling-landscape.md#plannotator-backnotprop) hooks `PermissionRequest` on `ExitPlanMode` to open the plan for human review in the browser before Claude may leave plan mode

### `updatedInput` in auto mode (read 2026-12-16)

With server-side review, auto mode judges the input Claude wrote. A hook that then rewrites the call leaves that
review covering something else, so Claude Code can refuse the call without a verdict ([hooks
reference](https://code.claude.com/docs/en/hooks#pretooluse-updatedinput-in-auto-mode), [error
reference](https://code.claude.com/docs/en/errors#hook-changed-input-after-review)). The details matter for command-rewriting hooks such as
token-saving proxies:

- **The rewritten call itself usually passes.** In terminal and VS Code sessions connected directly to the
  Anthropic API, a `command` hook in settings or a plugin may change Bash, PowerShell, Monitor, Edit, Write and NotebookEdit
  calls without this refusal. v2.1.340 fixed many wrong refusals of changed calls ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)).
- **Later calls in the same response can still be refused.** Their denial says that another call in the response
  was changed after the review, or could not be confirmed unchanged. It is not a judgment that the call is unsafe.
- **Recovery.** Claude can issue each refused call again and it is reviewed afresh. If Claude repeats a changed
  input exactly, the hook still runs and can deny it, but a further rewrite is dropped, so what runs is what was reviewed.
- **Avoiding it.** Our advice, not the vendor's: send calls that change something one at a time while a
  rewriting hook is active. The vendor's remedies are to turn the hook off or to approve the call in Manual mode.
- **Counting.** These refusals don't count toward the ten responses without a verdict after which auto mode stops the turn.
- **Observed here.** Our own transcripts for 2026-12-01 to 2026-12-16 (v2.1.335 to v2.1.348, with a hook that
  rewrites shell commands) hold 681 refusals without a verdict. In 656 the reason given was a
  change by a hook to an earlier call in the same response, and only 17 of the 681
  were the only call in their response. One setup, not a benchmark.

### Stop-hook loop cap

A `Stop` or `SubagentStop` hook that blocks the turn from ending (exit 2 or `"decision": "block"`)
continues the conversation. Claude Code caps this at **8 consecutive continuations** (the count
resets whenever Claude calls a tool) and then overrides the next block and ends the turn
([hooks reference](https://code.claude.com/docs/en/hooks#stop)). Both hooks receive
`stop_hook_active`, which is `true` while the turn is already continuing because of a stop hook; a
hook should return success while it's set.
`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` sets the cap (default 8, `0` disables it;
[env vars](https://code.claude.com/docs/en/env-vars)). Observed by the owner on 2026-11-20 when the cap
fired: Claude Code reports "A hook blocked the turn from ending 9 consecutive times—overriding and
ending turn", that is, the ninth block after eight continuations, and points to `stop_hook_active`
and the env var. Goal loops built on this: [CC-goal-analysis.md](../sessions/CC-goal-analysis.md).

**Exit codes that let a failed check through** ([hooks reference](https://code.claude.com/docs/en/hooks), read 2026-12-18):

- **Without JSON on stdout, exit 2 is the only code that blocks**, and only on events that can block (`WorktreeCreate` fails on any non-zero code). Many test
  runners exit 1 on failure, which counts as a broken hook: on `Stop` the turn ends, on `PreToolUse` the call goes ahead. A check script has to turn
  every failure into exit 2 and send the output to stderr.
- **Missing-script guess.** On `Stop`, `SubagentStop`, `TaskCompleted`, `TeammateIdle` and a plugin's `UserPromptSubmit`, exit 2 does
  not count as a block when stdout is empty and stderr contains `No such file` or `can't open` in any letter case, because Claude Code takes the script to be
  missing. Test output can contain those words too. The documented way out is to print `"decision": "block"` JSON with a `reason` on stdout and exit 0.
- **`onFailure: "block"` does not help here.** The setting (v2.1.295+; `mcp_tool` hooks v2.1.328+) blocks the action when a `command`, `http`
  or `mcp_tool` hook crashes, times out or can't start. It has no effect on `Stop`, `SubagentStop`, `TaskCompleted` and
  `TeammateIdle`, or on background hooks. For `PreToolUse` policy hooks it closes a real gap: by default a hook that fails lets
  the action through.

### HTTP Hooks (v2.1.63+)

Hooks support JSON POST/receive for external service integration. Enables
webhook-style automation without local scripts.

### Agent Frontmatter Hooks (v2.1.0)

Agent definitions (`.claude/agents/`) can include hooks in their frontmatter:
PreToolUse, PostToolUse, Stop. These are scoped to the agent's execution only.

## Changes in v2.1.321–325

CHANGELOG entries ([source](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)):

- `claude -p` and SDK sessions emit a progress heartbeat every 30 seconds while hooks run long, so a host such as Claude Desktop does not end the turn as hung (v2.1.323; takes effect once the host includes that version).
- `AskUserQuestion` in `claude -p` and SDK sessions denies a host's permission answer that sets the undocumented `afkTimeoutMs` input field (v2.1.321).
- In Cowork cloud sessions a `PostToolUse` hook can no longer replace the answer to `AskUserQuestion` or the plan in `ExitPlanMode`'s result; Claude reads the originals (v2.1.321).
- A `PreToolUse` "allow" followed by a failing permission check is decided as if no hook had answered (v2.1.323); see [CC-permissions-bypass-analysis](../sandboxing/CC-permissions-bypass-analysis.md).

## Changes in v2.1.347–349

[Changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) entries, read 2026-12-16:

- **`attachments` in `UserPromptSubmit` input (v2.1.348).** The images and documents sent with the prompt, with a file path
  for each image, so a hook can check what is being sent and not only the text.
- **Less output after a long `sleep` (v2.1.349).** A command with a long `sleep` now runs, on every provider, and moves to the background
  at its timeout or when you send a message. A `PostToolUse` hook then gets little or no output from it. `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` avoids
  that but turns off all background tasks.

## Applicability

| Use Case | Fit | Rationale |
| -------- | --- | --------- |
| **Trace collection** | Strong | `PostToolUse` hook sends tool events to an OTLP receiver; replaces manual artifact parsing |
| **Quality gates** | Strong | `Stop` hook runs a validation command before marking a task passed |
| **Permission automation** | Medium | `PermissionRequest` auto-approves known-safe operations for `claude -p` runs |
| **Agent Teams monitoring** | Medium | `TeammateIdle` / `TaskCompleted` hooks track parallel task progress |
| **Headless baseline collection** | Weak | Hooks run in interactive sessions; `claude -p` has limited hook support |

### Common Usage Patterns

Hooks are typically introduced through:

- Agent frontmatter hooks in `.claude/agents/` definitions
- `<user-prompt-submit-hook>` feedback in interactive sessions
- Dedicated hook scripts stored in the repository alongside other automation

### Potential Integration

Replace `your-validation-command` with the validation command for your project (e.g., `make validate`, `make quick_validate`, or a direct invocation of your linter/test runner):

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "your-validation-command" }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "scripts/trace-hook.sh" }
        ]
      }
    ]
  }
}
```

**Recommendation**: Adopt `Stop` hook for validation gates first (low risk,
high value). The underlying OTel full-span-logging request that limited
`PostToolUse` trace collection
([#2090](https://github.com/anthropics/claude-code/issues/2090), duplicate
[#9584](https://github.com/anthropics/claude-code/issues/9584)) was closed by
Anthropic as not planned (2026-01-30) — treat artifact-based collection as the
durable approach rather than deferring pending an upstream fix.

## References

- [CC Hooks docs](https://code.claude.com/docs/en/hooks) (auto-mode section read 2026-12-16; exit codes and `onFailure` read 2026-12-18)
- [CC error reference](https://code.claude.com/docs/en/errors) (hook-changed input, read 2026-12-16)
- [CC CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) (version gates for hook events/fields)
- [CC Settings docs](https://code.claude.com/docs/en/settings)
- [CC Agent Teams docs](https://code.claude.com/docs/en/agent-teams) (TeammateIdle, TaskCompleted hooks)
- [CC-agent-teams-orchestration.md](../agents-skills/CC-agent-teams-orchestration.md) (Agent Teams analysis)
- [CC-ralph-enhancement-research.md](../agents-skills/CC-ralph-enhancement-research.md) (Stop hook pattern for autonomous loops)
