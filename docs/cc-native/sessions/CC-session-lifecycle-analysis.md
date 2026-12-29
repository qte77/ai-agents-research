---
title: CC Session Lifecycle — Naming, Persistence, and /rename Bugs
purpose: Analysis of session creation, naming, persistence, /resume discovery, and known /rename bugs with reproduction evidence.
created: 2026-03-27
updated: 2026-12-29
status: research
---

## What It Is

CC sessions have a lifecycle: create → auto-name (slug) → optionally `/rename` → persist to JSONL → discover via `/resume` → cleanup after `cleanupPeriodDays`. This doc covers the persistence model, the split between global and per-project storage, and the known bugs around `/rename` not persisting.

## Session Storage Model

### Two storage locations

| Location | Content | Used by |
|---|---|---|
| `~/.claude/history.jsonl` | Global index — one line per user prompt: `sessionId`, `display` (prompt text), `project`, `timestamp` | Prompt recall (up-arrow, Ctrl+R history search, `!` completion); not used by `/resume` (checked 2026-11-26) |
| `~/.claude/projects/<key>/<id>.jsonl` | Per-project transcript — full conversation with messages, usage, tool results | `/resume` session discovery |

The `<key>` is derived from the working directory path with `/` replaced by `-` (e.g., `-workspaces-Agents-eval`). The `<id>` is the session UUID.

**Critical**: `/resume` only lists sessions that have a `.jsonl` file in the per-project directory. Sessions in `history.jsonl` without a corresponding project JSONL are invisible to `/resume`.

**Path migration risk**: Because `<key>` encodes the absolute working directory, moving a repo (e.g., `/home/user/repos/foo` → `/home/user/repos/org/foo`) orphans all project data. CC auto-creates a new project directory on first session from the new path, so a manual `mv` of the old project dir into the already-existing new one causes double nesting. Observation: Opus 4.6, 2026-04-13.

Source: observed CC 2.1.83, Codespaces, 2026-03-27 (not re-tested on later versions). `history.jsonl` fields: `["display","pastedContents","project","sessionId","timestamp"]`.

### Session identification fields

Each JSONL message carries:

| Field | Purpose | Set by |
|---|---|---|
| `sessionId` | UUID, primary key | CC at session start |
| `cwd` | Working directory path. Validated against current directory on resume — mismatch prevents session from loading | CC at session start |
| `slug` | Auto-generated display name (e.g., `stateful-dreaming-donut`) | CC auto-title logic |
| `version` | CC version | CC |
| `gitBranch` | Current git branch | CC |

The `cwd` field is the key resumability gate: a session may appear in the `/resume` picker but fail to load if the embedded `cwd` doesn't match the current working directory. This is the primary breakage when repos are moved.

Source: per-project JSONL inspection, CC 2.1.83. `cwd` field observation: Opus 4.6, 2026-04-13.

### Session index files

`~/.claude/sessions/<pid>.json` maps PIDs to session metadata (`sessionId`, `cwd`, `startedAt`, `name`). The first-party [.claude directory page][claude-directory] documents the lifecycle (checked 2026-11-26): `sessions/` holds one small file per running session, used to detect concurrent sessions and crashes; it is not age-swept, each file is removed when its session exits, and crash leftovers are cleared on next launch. The `<pid>.json` filename and fields are observed only. Synthetic entries with fake PIDs survive across sessions.

Source: [CC-binary-architecture.md](../configuration/CC-binary-architecture.md). Cleanup gap observation: Opus 4.6, 2026-04-13.

## `/rename` Command

From the [commands reference][commands]:

> `/rename [name]` — Rename the current session and show the name on the prompt bar. Without a name, auto-generates one from conversation history.

CLI equivalent: `--name <name>` flag at launch ([CLI reference][cli]).

### How `/rename` persists

`/rename` writes a `system` event with `subtype: "local_command"` to the session JSONL:

```json
{
  "type": "system",
  "subtype": "local_command",
  "content": "<command-name>/rename</command-name>\n<command-args>my-name</command-args>",
  "slug": "stateful-dreaming-donut"
}
```

**The `slug` field is NOT updated** to the custom name. All subsequent messages continue to carry the original auto-generated slug. The rename is only recorded as a command event, not as a slug change.

Source: session `ea0fa2d5` JSONL, CC 2.1.83, 2026-03-27. 115 messages all show `slug: "stateful-dreaming-donut"` after `/rename office-worker-workflows-research`.

## `/resume` Command

From the [commands reference][commands]:

> `/resume [session]` — Resume a conversation by ID or name, or open the session picker.

CLI equivalent: `claude --resume [value]` or `claude --continue` (most recent).

Discovery mechanism: scans `~/.claude/projects/<key>/` for `.jsonl` files. Sessions without a project JSONL are not discoverable.

### Resuming a session from another account

Since v2.1.339 (2026-12-07, [changelog][cc-changelog]) Claude Code asks before a conversation
continues on a different account or organization than the one it started on. The choices are to
exit, change login, or continue in a copy. The "This session belongs to another account" dialog
gained a "don't ask again" choice, and `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG=1` turns the dialog off.

- **What continuing shares.** The prompt in the CLI says: "Continuing this conversation in a new
  account shares its history, including the files that Claude read, with that account." After the
  owner chose to continue, the CLI confirmed it would not ask again about sessions started as the
  first account while logged in as the second (owner observation, CC 2.1.346, 2026-12-14).
- **Copy instead of continue.** [`--fork-session`](../configuration/CC-cli-reference.md#resume-vs-continue-vs-fork-session)
  continues in a copy with a new session ID on the current sign-in; the original stays as it was.
- **Print mode.** Since v2.1.341 (2026-12-09, rolling out) `claude -p` stops before continuing
  another account's or API key's session; [`--allow-account-switch`][cli] (v2.1.341 or later) or the
  same variable lets it continue (see [CC-print-mode-gotchas.md § 5](CC-print-mode-gotchas.md#5-account-switch-stops-a-resumed-print-mode-run-v21341)).
- **Nearby login changes.** v2.1.340: an expired Team or Enterprise login usually stops Claude Code
  instead of falling back to a saved Console sign-in, and Remote Control stops when the computer
  signs in to a different account. v2.1.345: `claude login` and `claude logout` now point to
  `claude auth login` and `claude auth logout`.
- **Not documented** (changelog, CLI reference and env-vars page read 2026-12-14): what else moves to
  the new account's organization, where the "don't ask again" choice is stored and how to undo it,
  and how continuing interacts with zero data retention or retention periods.
  `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG` is in the changelog but not in the env-vars table.

For running several accounts side by side, see
[CC-multi-account-switching-landscape.md](../../cc-community/CC-multi-account-switching-landscape.md).

## Known Bugs

### 1. Slug not updated after `/rename`

**Observed**: `/rename` records the command event but does not update the `slug` field on subsequent messages. The `/resume` picker likely reads `slug`, not the rename event, so the custom name may not appear.

**Reproduction**: CC 2.1.83, session `ea0fa2d5`, Codespaces, 2026-03-27. `/rename office-worker-workflows-research` succeeded, but all 115 messages retain `slug: "stateful-dreaming-donut"`.

### 2. Auto-title overwrites custom name

After resuming a renamed session and sending new messages, the auto-title logic re-triggers and overwrites the custom name. The rename only survives one resume cycle.

**Upstream**: [anthropics/claude-code#25090][gh-25090] (open, has repro)

### 3. Context compaction resets name

Compaction re-triggers auto-title generation, overwriting the custom name set via `/rename`.

**Upstream**: [anthropics/claude-code#33898][gh-33898] (closed as not planned, stale label, 2026-05-01; current product behavior unverified)

### 4. `/rename` breaks in-session `/resume` picker

After `/rename`, the in-session `/resume` picker shows only the renamed session instead of all sessions. Workaround: use `claude --resume` from a new terminal.

**Upstream**: [anthropics/claude-code#37083][gh-37083] (closed as not planned, stale label, 2026-04-19; current product behavior unverified)

### 5. CLI `--resume` doesn't find renamed sessions

Historical report (observed around CC 2.1.7x, not re-tested): `claude -r <custom-name>` failed to find sessions renamed via `/rename`. The CLI reference now documents resuming by name (`claude --resume <name>`).

**Upstream**: [anthropics/claude-code#27195][gh-27195] (closed as not planned, stale label, 2026-04-16; current product behavior unverified)

### 6. `--resume` + `--print` ignores renamed sessions

Headless resume mode doesn't accept custom names.

**Upstream**: [anthropics/claude-code#34360][gh-34360] (closed as not planned, stale label, 2026-04-12; current product behavior unverified)

### 7. Session JSONL missing despite history entry

A session can exist in `history.jsonl` (global index) but have no per-project JSONL file. In this case, `/rename` has nowhere to persist the name, and `/resume` cannot discover the session.

**Possible causes**: `cleanupPeriodDays` purged the file (default 30 days, [.claude directory docs][settings]), `--no-session-persistence` (print mode only) or `CLAUDE_CODE_SKIP_PROMPT_HISTORY` was active, session ran from a different project path, or abnormal exit before first JSONL flush.

## Session Cleanup

Retention is controlled by the `cleanupPeriodDays` setting (default: 30 days). Sessions inactive longer than this period are deleted at startup, except that transcripts of sessions started or last continued in Claude Desktop's Code tab are kept at any age by default; `desktopSessionCleanupPeriodDays` gives them a limit (read 2026-12-29). The minimum is 1; setting `0` fails with a validation error. Persistence is disabled instead by `CLAUDE_CODE_SKIP_PROMPT_HISTORY` (any mode) or `--no-session-persistence` (print mode only) (checked 2026-11-26).

Source: [.claude directory docs][settings]

### `claude purge` (`claude project purge` before v2.1.288)

Deletes **all** Claude Code state for a project: transcripts and auto memory, per-session tasks, debug logs, file history, matching prompt lines in `history.jsonl`, and the project's `~/.claude.json` entry (checked 2026-11-26). Useful when a project has been moved, archived, or accumulated stale data that causes discovery issues.

```bash
# Preview what will be deleted without removing anything
claude purge --dry-run

# Delete state for the current directory
claude purge

# Delete with confirmation prompt skipped
claude purge --yes

# Interactive selection of which data to purge
claude purge --interactive

# Purge state for a specific path
claude purge /path/to/project

# Purge state for all projects
claude purge --all
```

Source: [.claude directory docs][claude-directory]; introduced in v2.1.126 (unverified), renamed in v2.1.288

## Agent SDK Sessions, Session Storage and File Checkpointing (read 2026-12-11)

The Agent SDK (TypeScript and Python; each page below documents both and marks the differences) uses the same JSONL transcripts as the CLI. What an SDK user needs on top of the lifecycle above:

- **What a session holds.** The conversation, not the filesystem ([sdk-sessions]). Continue, resume by ID and fork all start from stored history; a fork copies history only, not files. The ID comes from the `session_id` on the result message (TypeScript also on the init system message). Transcripts sit under `~/.claude/projects/<encoded-cwd>/` (or `$CLAUDE_CONFIG_DIR/projects/`), so a resume needs the same machine and a matching working directory; v2.1.223 widened the lookup across directories on one machine. Cross-host options are a `SessionStore`, moving the file, or passing results into a fresh session.
- **Not persisting.** `persistSession: false` is TypeScript only; in Python, `CLAUDE_CODE_SKIP_PROMPT_HISTORY` in `env` suppresses transcript writes. Resuming after `error_max_turns` or `error_max_budget_usd` with a higher limit is the documented recovery.
- **`SessionStore` adapter** ([sdk-session-storage]). `append` and `load` are required; `listSessions`, `listSessionSummaries`, `delete` and `listSubkeys` are optional. Keys are `{ projectKey, sessionId, subpath? }`, with subagent transcripts under `subagents/agent-<id>`. `InMemorySessionStore` is for dev and test; the S3, Redis and Postgres adapters are reference examples in the SDK repos, not published packages. A conformance suite exists (`runSessionStoreConformance`, TypeScript SDK v0.3.345 or later).
- **Store gotchas.** The subprocess writes locally first and the SDK mirrors to the store; a run resumed from the store deletes its local copy at the end, so the store becomes the only durable copy. Mirror writes are best effort (three attempts, then a `mirror_error` system message and a dropped batch), and entries dedupe by `uuid`. `persistSession: false` and file checkpointing both throw at start-up when combined with a store. A resume from the store seeds a temporary config directory: TypeScript copies credentials, `.claude.json` and user settings; Python copies only credentials and `.claude.json`, so an `apiKeyHelper` in user settings fails there. The SDK never deletes store data; local transcripts follow `cleanupPeriodDays`.
- **File checkpointing** ([sdk-file-checkpointing]). Opt in with `enableFileCheckpointing` / `enable_file_checkpointing` plus the `replay-user-messages` extra argument to receive checkpoint UUIDs; each prompt that starts a turn is a checkpoint. `rewindFiles()` restores files only, not the conversation, and must be called from inside the loop after resuming. It tracks Write, Edit and NotebookEdit; Bash-made changes, subagent edits, directory operations and files outside the local machine are not undone. Symlink handling (`skippedLinks`) needs Claude Code v2.1.216 or later. The environment variable for the CLI route is owned by [CC-env-vars-reference.md](../configuration/CC-env-vars-reference.md).

## Agent SDK Custom Tools, Tool Search, Observability and Secure Deployment (read 2026-12-11)

Placed here because [CC-managed-agents-analysis.md](../agents-skills/CC-managed-agents-analysis.md) covers a hosted API, not the local SDK harness. Both languages are documented unless marked.

- **Custom tools** ([sdk-custom-tools]). In-process Model Context Protocol (MCP) servers built with `tool()` (Zod) or `@tool` and passed via `mcpServers`; names are `mcp__{server}__{tool}`. Annotations (`readOnlyHint`, `destructiveHint`, ...) are metadata only, except that `readOnlyHint` permits parallel calls. `permission_policy` (`always_ask` or `always_deny`) is TypeScript only, v0.3.301 or later. `structuredContent` is TypeScript only; Python forwards only `content` and `is_error`, and drops audio and binary resources. The `tools` option controls availability and `allowedTools` controls permission.
- **Tool search** ([sdk-tool-search]). On by default and defers SDK MCP tools; TypeScript `alwaysLoad: true` opts a tool out. `ENABLE_TOOL_SEARCH` takes true, false, `auto` or `auto:N` (the variable itself is listed in [CC-env-vars-reference.md](../configuration/CC-env-vars-reference.md)). It falls back to loading everything on models before Opus 4 / Sonnet 4, on Microsoft Foundry, and on Google Cloud Agent Platform models older than 4.5; gateways via `ANTHROPIC_BASE_URL` disabled it before v2.1.304. The page's numbers (50 tools costing 10-20K tokens, accuracy dropping past 30-50 tools, up to five tools per search, a 10,000-tool catalogue) are the vendor's own claims, not measured here.
- **Observability** ([sdk-observability]). The SDK emits no telemetry itself; the child CLI process exports OpenTelemetry, configured through the process environment or `options.env` (TypeScript replaces the environment, so spread `process.env`; Python merges). Traces need `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` and are labelled beta; the `console` exporter breaks the SDK's stdout channel; export failures are silent unless `CLAUDE_CODE_OTEL_DIAG_STDERR=1` (v2.1.179). Span, metric and event names, and the content opt-ins (`OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_TOOL_CONTENT`, `OTEL_LOG_RAW_API_BODIES`), are owned by [CC-monitoring-telemetry-analysis.md](../configuration/CC-monitoring-telemetry-analysis.md), which also covers subagent span nesting and `TRACEPARENT` propagation; the SDK page adds the `options.env` handling and the silent-failure switch above.
- **Secure deployment** ([sdk-secure-deployment]). Threat model is prompt injection plus model error, answered with isolation (sandbox runtime, hardened containers, gVisor, Firecracker-style VMs), a network proxy that injects credentials outside the agent's reach, and read-only mounts that exclude credential files. Platform comparison and sandbox internals are owned by [CC-sandbox-platforms-landscape.md](../sandboxing/CC-sandbox-platforms-landscape.md) and [CC-sandboxing-analysis.md](../sandboxing/CC-sandboxing-analysis.md). Page-specific points: the sandbox runtime does no TLS inspection, so traffic can potentially use domain fronting or similar techniques to get past its domain filtering; `ANTHROPIC_BASE_URL` covers sampling traffic only while `HTTP_PROXY` / `HTTPS_PROXY` cover tunnels; and Node's `fetch()` ignores proxy variables unless `NODE_USE_ENV_PROXY=1` (Node 24 or later).

## Cross-References

- [CC-session-cost-analysis.md](CC-session-cost-analysis.md) — JSONL structure, usage fields, cost extraction
- [CC-session-keepalive-analysis.md](CC-session-keepalive-analysis.md) — Session timeout and keepalive strategies
- [CC-subagent-session-artifacts.md](CC-subagent-session-artifacts.md) — Subagent worktree lifecycle, meta.json, transcript storage
- [CC-binary-architecture.md](../configuration/CC-binary-architecture.md) — `~/.claude/` directory map, session index files
- [CC-cli-reference.md](../configuration/CC-cli-reference.md) — `--name`, `--resume`, `--continue` flag details

## Sources

| Source | Content |
|---|---|
| [CC commands reference][commands] | `/rename`, `/resume`, `/clear` behavior |
| [CC CLI reference][cli] | `--name`, `--resume`, `--continue`, `--no-session-persistence` flags; `--allow-account-switch` (read 2026-12-14) |
| [CC changelog][cc-changelog] | v2.1.339 to v2.1.345 account-switch prompt, `CLAUDE_CODE_DISABLE_ACCOUNT_DIALOG`, print-mode stop, login changes (read 2026-12-14) |
| CC 2.1.346, owner observation, 2026-12-14 | The prompt text on continuing in another account |
| [CC .claude directory docs][settings] | `cleanupPeriodDays` retention control |
| [#25090][gh-25090] | Name disappears after second exit |
| [#33898][gh-33898] | Name reverts after compaction |
| [#37083][gh-37083] | `/rename` breaks `/resume` picker |
| [#27195][gh-27195] | CLI resume by name fails |
| [#34360][gh-34360] | `--resume` + `--print` ignores renamed sessions |
| CC 2.1.83, session `ea0fa2d5`, Codespaces, 2026-03-27 | Slug-not-updated reproduction |
| [CC .claude directory][claude-directory] | Application data paths and cleanup rules |
| Opus 4.6, 2026-04-13 | `cwd` field, path migration, session index lifecycle observations |
| [SDK sessions][sdk-sessions], [session storage][sdk-session-storage], [file checkpointing][sdk-file-checkpointing] | Resume, fork, `SessionStore`, rewind limits (read 2026-12-11) |
| [SDK custom tools][sdk-custom-tools], [tool search][sdk-tool-search], [observability][sdk-observability], [secure deployment][sdk-secure-deployment] | In-process tools, deferral, OpenTelemetry export, isolation (read 2026-12-11) |

[commands]: https://code.claude.com/docs/en/commands
[claude-directory]: https://code.claude.com/docs/en/claude-directory#application-data
[cli]: https://code.claude.com/docs/en/cli-reference
[cc-changelog]: https://code.claude.com/docs/en/changelog
[settings]: https://code.claude.com/docs/en/claude-directory#cleaned-up-automatically
[gh-25090]: https://github.com/anthropics/claude-code/issues/25090
[gh-33898]: https://github.com/anthropics/claude-code/issues/33898
[gh-37083]: https://github.com/anthropics/claude-code/issues/37083
[gh-27195]: https://github.com/anthropics/claude-code/issues/27195
[gh-34360]: https://github.com/anthropics/claude-code/issues/34360
[sdk-sessions]: https://code.claude.com/docs/en/agent-sdk/sessions
[sdk-session-storage]: https://code.claude.com/docs/en/agent-sdk/session-storage
[sdk-file-checkpointing]: https://code.claude.com/docs/en/agent-sdk/file-checkpointing
[sdk-custom-tools]: https://code.claude.com/docs/en/agent-sdk/custom-tools
[sdk-tool-search]: https://code.claude.com/docs/en/agent-sdk/tool-search
[sdk-observability]: https://code.claude.com/docs/en/agent-sdk/observability
[sdk-secure-deployment]: https://code.claude.com/docs/en/agent-sdk/secure-deployment
