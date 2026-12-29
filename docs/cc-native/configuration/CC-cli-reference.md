---
title: CC CLI Reference
purpose: Single canonical reference for all claude CLI flags, subcommands, and constraints. Other docs cross-ref here for flag definitions.
created: 2026-04-13
updated: 2026-12-29
status: adopt
---

## What It Is

Complete reference for the `claude` CLI. Sourced from the [official CLI reference][cli-ref] and `claude --help` (the page began as an Opus 4.6 snapshot; rows carry their own read dates, and gaps against `claude --help`
2.1.358 and the CLI reference were filled on 2026-12-29). This page is a subset: the live CLI reference (checked 2026-11-26) also documents further subcommands (`claude gateway`, `attach`, `daemon`, `import`, `logs`, `purge`, `respawn`, `rm`, `self-hosted-runner`, `stop`, `ultrareview`; `claude rc` aliases `claude remote-control`; `claude install` accepts a version such as `2.1.118`) and flags such as `--bg`, `--exec`, `--cloud`, `--desktop`, `--environment`, `--autocompact`, `--plugin-url`, `--permission-prompts`, `--safe-mode`, `--restricted`, `--prompt-suggestions`, `--forward-subagent-text`, `--system-prompt-snapshot`, `--ax-screen-reader`, `--metadata`, `--ref` and `--correlation-id`. The official docs note that `--help` does not list every flag — this document covers both.

For env vars see [CC-env-vars-reference.md](CC-env-vars-reference.md). For tools see [CC-tools-inventory.md](CC-tools-inventory.md).

## Subcommands

| Command | Description | Source |
|---|---|---|
| `claude` | Start interactive session | [cli-ref][cli-ref] |
| `claude "query"` | Start with initial prompt | [cli-ref][cli-ref] |
| `claude -p "query"` | Print mode (non-interactive), then exit | [cli-ref][cli-ref] |
| `cat file \| claude -p "query"` | Process piped content | [cli-ref][cli-ref] |
| `claude auth login` | Sign in. Accepts `--email`, `--sso`, `--console` | [auth][auth] |
| `claude auth logout` | Sign out | [cli-ref][cli-ref] |
| `claude auth status` | Auth status as JSON. `--text` for human-readable | [cli-ref][cli-ref] |
| `claude agents` | Open agent view to monitor and dispatch background sessions (the CLI reference row no longer says research preview; checked 2026-11-26); `--cwd <path>` filters by directory, `--json` prints active sessions (`--json --all` includes completed ones); `--permission-mode`, `--model`, `--effort`, `--agent` set defaults for dispatched sessions | [cli-ref][cli-ref] |
| `claude respawn <id>` | Restart a background session, running or stopped, for example to move it to an updated Claude Code binary. It resumes the saved conversation if there is one; if transcript cleanup removed it, the session's original prompt runs again. `--all` restarts the running sessions (read 2026-12-18) | [agent-view][agent-view] |
| `claude attach <id\|name>` | Open a background session in this terminal; the id is the short id that `claude --bg` prints and `claude agents` lists (`claude --help`, 2.1.358). Part of a running session's name works in place of the id from v2.1.290 (read 2026-12-28) | [cli-ref][cli-ref] |
| `claude logs <id\|name>` | Print a background session's recent output; part of the session name works from v2.1.290 (read 2026-12-28) | [cli-ref][cli-ref] |
| `claude stop <id>` | Stop a background session. Alias: `claude kill`. The conversation is kept: `claude attach <id>` opens it again, and `claude --resume` works once it is stopped (`claude --help`, 2.1.358; read 2026-12-28) | [cli-ref][cli-ref] |
| `claude rm <id>` | If it is safe, removes a background session from the list and deletes its worktree; otherwise Claude Code refuses. Works on sessions that have already exited (`claude --help`, 2.1.358). The transcript stays on this machine, reachable through `claude --resume` (read 2026-12-28) | [cli-ref][cli-ref] |
| `claude auto-mode defaults` | Print built-in auto-mode classifier rules as JSON | [auto-mode][auto-mode] |
| `claude auto-mode config` | Show effective auto-mode config with settings applied | [auto-mode][auto-mode] |
| `claude auto-mode critique` | Reviews custom auto mode rules and flags entries that are ambiguous, redundant or likely to cause false positives (read 2026-12-29) | [auto-mode-config][auto-mode-config] |
| `claude auto-mode reset` | Restore the default auto mode config by removing the `autoMode` section from the user settings file; asks first, `-y`/`--yes` skips the prompt; rules from managed settings or `--settings` still apply; v2.1.212+ (read 2026-12-29) | [cli-ref][cli-ref] |
| `claude accept-program [path]` | Let Claude Code run a moved or newly installed program, such as git or bwrap; with no path, lists what changed. Only in `claude --help` (2.1.358) (read 2026-12-29): not on the docs site and in neither changelog | `claude --help` |
| `claude mcp` | Configure Model Context Protocol (MCP) servers | [mcp][mcp] |
| `claude mcp login <name>`, `claude mcp logout <name>` | Run a configured MCP server's OAuth flow without the `/mcp` panel (HTTP, SSE and claude.ai connector servers; `--no-browser` prints the URL over SSH), or clear its stored OAuth credentials (read 2026-12-29) | [cli-ref][cli-ref] |
| `claude mcp add --web <name> <url>` | Add a remote MCP server to the claude.ai account as a connector, finishing on claude.ai; v2.1.330+, v2.1.332+ on Team and Enterprise plans (read 2026-12-29) | [cli-ref][cli-ref] |
| `claude plugin` | Manage plugins. Alias: `claude plugins` | [plugins-ref][plugins-ref] |
| `claude remote-control` | Start Remote Control server (no local session) | [remote-control][remote-control] |
| `claude setup-token` | Generate long-lived OAuth token for CI/scripts | [auth][auth] |
| `claude update` | Update to latest version; alias `claude upgrade` in `claude --help` (2.1.358) (read 2026-12-29) | [cli-ref][cli-ref] |
| `claude doctor` | Read-only installation and settings diagnostics without starting a session (install health, settings validation errors, Remote Control eligibility). In a session, `/doctor` (a bundled skill, alias `/checkup`) diagnoses installation, settings, extension and `CLAUDE.md` problems and proposes fixes it applies after you confirm; with the `prompt-audit` argument (`/doctor [prompt-audit [path]]`, v2.1.283+) it audits your instructions instead. The troubleshooting page says to run `claude doctor` from the shell when `claude` won't start (read 2026-12-11) | [cli-ref][cli-ref], [commands][commands], [troubleshooting][troubleshooting] |
| `claude install [target]` | Install native build (`stable`, `latest`, or version) | [cli-ref][cli-ref] |

**Analysis**: [CC-version-pinning-resilience.md](../ci-remote/CC-version-pinning-resilience.md), [CC-web-auth-setup-analysis.md](../ci-remote/CC-web-auth-setup-analysis.md)

## Session Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `-c`, `--continue` | Resume most recent conversation in current directory | — | [cli-ref][cli-ref] |
| `-r`, `--resume` | Resume session by ID or name, or show picker | — | [cli-ref][cli-ref] |
| `--fork-session` | Create new session ID when resuming | With `--resume` or `--continue` | [cli-ref][cli-ref] |
| `--allow-account-switch` | Let `claude -p` continue a session started with another claude.ai account or an API key | With `-p` and `--resume` or `--continue`; v2.1.341 or later | [cli-ref][cli-ref] |
| `--bg`, `--background` | Start the session as a background agent and return at once; prints the session id and management commands; `attach`, `logs`, `stop` and `rm` take that id. With `--resume <session-id>`, continues that session in the background under the same id, or starts a copy and says so when the session is already running (`claude --help`, 2.1.358). With `--exec`, runs a shell command as a background job instead; with `--agent`, runs that subagent | Not with `-p`/`--print` (an error, see [CC-error-messages-reference.md](../sessions/CC-error-messages-reference.md)); read 2026-12-28 | [cli-ref][cli-ref] |
| `-n`, `--name` | Set display name (shown in `/resume`, terminal title) | — | [cli-ref][cli-ref] |
| `--brief` | Turn on the SendUserMessage tool, which Claude uses to message you | Only in `claude --help` (2.1.358); not on the docs site (read 2026-12-29) | `claude --help` |
| `--from-pr` | Resume sessions linked to a GitHub PR by number or URL | — | [cli-ref][cli-ref] |
| `--session-id` | Use a specific UUID for the session | Must be valid UUID | [cli-ref][cli-ref] |
| `--no-session-persistence` | Don't save session to disk | `--print` only | [cli-ref][cli-ref] |

### Resume vs. continue vs. fork-session

| Flag | Scope | Key behavior |
|---|---|---|
| `-c`, `--continue` | Most recent session in the current directory | Skips sessions created with `claude -p`/the Agent SDK and sessions whose first prompt was `/loop` — unless you also pass `-p`: `claude -p --continue` includes `-p`, SDK, and `/loop` sessions too. Opens a finished [background session](https://code.claude.com/docs/en/agent-view) (v2.1.257+), but not one still running. Includes sessions that added the current directory with `/add-dir` |
| `-r`, `--resume` | A session by ID, name, or an absolute transcript path; opens the picker with no argument | ID search covers the current project directory and its git worktrees, then every other project on this machine (before v2.1.223, only the current project + its worktrees). Resuming a *running* background session attaches this terminal to it via `claude attach` instead of loading the transcript (before v2.1.285, Claude Code refused and printed the `claude attach` command to run instead) |
| `--fork-session` | Combines with `--resume` or `--continue` | Creates a new session ID (and transcript) instead of reusing the original — the original session is left unchanged on disk and stays in the session picker. The forked process starts *without* the "allow for this session" permission grants the original process held, so you re-approve them there. A session that ended in plan mode does **not** resume in plan mode when combined with `--fork-session` |

**A fork does not isolate the working directory.** Sessions are tied to a project directory, not copied along with the session. Neither the CLI reference nor the [sessions guide][sessions-doc] describes `--fork-session` — or the interactive `/branch` command that wraps the same mechanism — as creating a new directory or file copy; only the session identity (ID, transcript, permission grants) forks, and the new session still operates on the same working directory and files as the original. Directory isolation is a separate, explicit mechanism: [`--worktree`/`-w`](#agent--worktree-flags), which starts the session in its own git worktree.

Source: [cli-ref][cli-ref]; [sessions guide][sessions-doc], "What a resumed session restores" and "Branch a session" sections

**Analysis**: [CC-session-lifecycle-analysis.md](../sessions/CC-session-lifecycle-analysis.md)

## Output & Format Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `-p`, `--print` | Non-interactive mode — print response and exit | — | [cli-ref][cli-ref] |
| `--output-format` | Output format: `text` (default), `json`, `stream-json` | `--print` only | [cli-ref][cli-ref] |
| `--input-format` | Input format: `text` (default), `stream-json` | `--print` only | [cli-ref][cli-ref] |
| `--include-partial-messages` | Include partial streaming events in output | `--print` + `--output-format stream-json` | [cli-ref][cli-ref] |
| `--include-hook-events` | Include hook lifecycle events in output stream | `--output-format stream-json` | [cli-ref][cli-ref] |
| `--replay-user-messages` | Echo user messages from stdin back on stdout | `--input-format stream-json` + `--output-format stream-json` | [cli-ref][cli-ref] |
| `--json-schema` | Validate final output against a JSON Schema | `--print` only | [structured-output][structured-output] |
| `--verbose` | Enable verbose logging, full turn-by-turn output | — | [cli-ref][cli-ref] |

**Analysis**: [CC-print-mode-gotchas.md](../sessions/CC-print-mode-gotchas.md), [CC-stream-json-protocol.md](CC-stream-json-protocol.md)

## Model & Execution Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--model` | Model alias (`sonnet`, `opus`) or full ID | — | [model-config][model-config] |
| `--effort` | Reasoning effort: `low`, `medium`, `high`, `xhigh`, `max`, or `ultracode` (turns ultracode on and sets `xhigh`) — support varies by model (see [Effort Levels](CC-model-provider-configuration.md#effort-levels)) | Session-scoped, not persisted | [model-config][model-config] |
| `--fallback-model` | Auto-fallback model(s) when primary is overloaded or not available (e.g. retired); comma-separated list tried in order; `fallbackModel` setting persists a chain | No longer marked print-only (checked 2026-11-26) | [cli-ref][cli-ref] |
| `--max-turns` | Limit agentic turns; exits with error when reached | `--print` only | [cli-ref][cli-ref] |
| `--max-budget-usd` | Maximum dollar spend before stopping | `--print` only | [cli-ref][cli-ref] |
| `--betas` | Beta headers for API requests | API key users only | [cli-ref][cli-ref] |
| `--advisor` | Set the advisor model for a single session, overriding the `advisorModel` setting | Hidden — not listed in `claude --help`. Exits at launch if the main model can't use the advisor or the requested model can't act as one; a valid advisor that ranks below the main model instead starts the session without it | [advisor-cc][advisor-cc] |

**Analysis**: [CC-model-provider-configuration.md](CC-model-provider-configuration.md), [CC-fast-mode-analysis.md](CC-fast-mode-analysis.md), [CC-session-cost-analysis.md](../sessions/CC-session-cost-analysis.md), [CC-advisor-tool-analysis.md](CC-advisor-tool-analysis.md)

## System Prompt Flags

`--system-prompt` and `--system-prompt-file` are mutually exclusive. Append flags can combine with either replacement flag. For most use cases, prefer append to preserve built-in capabilities.

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--system-prompt` | Replace entire default system prompt | Mutually exclusive with `--system-prompt-file` | [cli-ref][cli-ref] |
| `--system-prompt-file` | Replace with file contents | Mutually exclusive with `--system-prompt` | [cli-ref][cli-ref] |
| `--append-system-prompt` | Append text to default prompt | — | [cli-ref][cli-ref] |
| `--append-system-prompt-file` | Append file contents to default prompt | — | [cli-ref][cli-ref] |
| `--append-subagent-system-prompt` | Append text to every subagent's system prompt, nested subagents included; a forked subagent keeps the conversation's own prompt | `-p` only; v2.1.205+ (read 2026-12-29) | [cli-ref][cli-ref] |
| `--append-subagent-system-prompt-file` | Same, from a file, for text too long for the command line | `-p` only; can't be combined with `--append-subagent-system-prompt` (read 2026-12-29) | [cli-ref][cli-ref] |
| `--exclude-dynamic-system-prompt-sections` | Move per-user context (e.g. auto memory location) into the first user message for better prompt-cache reuse across users and machines | Ignored with `--system-prompt`/`--system-prompt-file` | [cli-ref][cli-ref] |

**Analysis**: [CC-prompt-caching-behavior.md](../context-memory/CC-prompt-caching-behavior.md)

## Security & Permissions Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--permission-mode` | Start in mode: `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`, or `manual` (alias for `default`; v2.1.200+) | Overrides `defaultMode` from settings | [permission-modes][permission-modes] |
| `--dangerously-skip-permissions` | Skip all permission prompts (alias for `--permission-mode bypassPermissions`) | — | [permission-modes][permission-modes] |
| `--allow-dangerously-skip-permissions` | Add `bypassPermissions` to Shift+Tab cycle without starting in it | — | [permission-modes][permission-modes] |
| `--enable-auto-mode` | Removed in v2.1.111 (documented in the [CLI reference](https://code.claude.com/docs/en/cli-reference) and the changelog: "Auto mode no longer requires `--enable-auto-mode`"). Auto mode is in the Shift+Tab cycle by default; start in it with `--permission-mode auto`. Availability: [CC-permissions-bypass-analysis.md](../sandboxing/CC-permissions-bypass-analysis.md#auto-mode-availability-classifier-and-defaults-read-2026-11-18) | Removed | [auto-mode][auto-mode] |
| `--permission-prompt-tool` | MCP tool to handle permission prompts non-interactively | Non-interactive mode | [cli-ref][cli-ref] |
| `--allowedTools` | Tools that execute without permission prompts | [Permission rule syntax][perm-syntax] | [cli-ref][cli-ref] |
| `--disallowedTools` | Tools removed from model context entirely | — | [cli-ref][cli-ref] |
| `--tools` | Restrict available built-in tools (`""`, `"default"`, or tool names) | — | [cli-ref][cli-ref] |

**Analysis**: [CC-permissions-bypass-analysis.md](../sandboxing/CC-permissions-bypass-analysis.md), [CC-tools-inventory.md](CC-tools-inventory.md)

## Plugins & MCP Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--mcp-config` | Load MCP servers from JSON files or strings | Space-separated | [mcp][mcp] |
| `--strict-mcp-config` | Only use MCP servers from `--mcp-config`, ignore all others | — | [cli-ref][cli-ref] |
| `--plugin-dir` | Load a plugin from a directory or `.zip` archive, or several from a folder of plugins (v2.1.265+); one path per flag, repeatable | Session only | [cli-ref][cli-ref] |
| `--channels` | MCP server channel notifications to listen for | Research preview; requires Claude.ai auth | [channels][channels] |
| `--dangerously-load-development-channels` | Enable non-allowlisted channels for local dev | Prompts for confirmation | [channels-ref][channels-ref] |
| `--chrome` | Enable Chrome browser integration | — | [chrome][chrome] |
| `--no-chrome` | Disable Chrome browser integration | — | [chrome][chrome] |

**Analysis**: [CC-chrome-extension-analysis.md](../plugins-ecosystem/CC-chrome-extension-analysis.md), [CC-plugin-packaging-research.md](../plugins-ecosystem/CC-plugin-packaging-research.md), [CC-channels-analysis.md](../plugins-ecosystem/CC-channels-analysis.md)

## Agent & Worktree Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--agent` | Specify agent for the session (overrides `agent` setting) | — | [cli-ref][cli-ref] |
| `--agents` | Define custom subagents via JSON (same fields as frontmatter + `prompt`) | — | [sub-agents][sub-agents] |
| `--teammate-mode` | Agent team display: `in-process` (default), `auto`, `tmux`, `iterm2` | — | [agent-teams][agent-teams] |
| `-w`, `--worktree` | Start in isolated git worktree (optional name) | — | [worktrees][worktrees] |
| `--tmux` | Create tmux session for worktree; uses iTerm2 native panes when available; `--tmux=classic` for traditional tmux | Requires `--worktree` | [cli-ref][cli-ref] |

**Analysis**: [CC-agent-teams-orchestration.md](../agents-skills/CC-agent-teams-orchestration.md), [CC-recursive-spawning-patterns.md](../agents-skills/CC-recursive-spawning-patterns.md)

## Remote & Cloud Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--cloud` | Create a new cloud session from a task description, or with a session ID or claude.ai/code URL plus `-p` queue a message into that session | — | [cli-ref][cli-ref] |
| `--remote` | Deprecated alias for `--cloud` | — | [cli-ref][cli-ref] |
| `--teleport` | Resume a web session in local terminal | — | [web-sessions][web-sessions] |
| `--remote-control`, `--rc` | Start interactive session with Remote Control enabled | Optional name argument | [remote-control][remote-control] |
| `--remote-control-session-name-prefix` | Prefix for auto-generated Remote Control session names | Defaults to hostname | [remote-control][remote-control] |

**Analysis**: [CC-cloud-sessions-analysis.md](../ci-remote/CC-cloud-sessions-analysis.md), [CC-remote-control-analysis.md](../ci-remote/CC-remote-control-analysis.md)

## Configuration Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--bare` | Minimal mode: skip hooks, plugins, MCP, auto memory, CLAUDE.md. Sets `CLAUDE_CODE_SIMPLE` | — | [bare-mode][bare-mode] |
| `--settings` | Load additional settings from JSON file or string | — | [cli-ref][cli-ref] |
| `--setting-sources` | Comma-separated sources to load: `user`, `project`, `local` | — | [cli-ref][cli-ref] |
| `--add-dir` | Grant file access to additional directories | Most `.claude/` config not discovered from these | [permissions][permissions] |
| `--disable-slash-commands` | Disable all skills and commands for session | — | [cli-ref][cli-ref] |

**Analysis**: [CC-print-mode-gotchas.md](../sessions/CC-print-mode-gotchas.md)

## Initialization Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--init` | Run Setup hooks (`init` matcher) before the session; print mode only (`claude -p --init "query"`) | — | [cli-ref][cli-ref] |
| `--init-only` | Run Setup and `SessionStart` hooks, then exit without starting a conversation | — | [cli-ref][cli-ref] |
| `--maintenance` | Run Setup hooks (`maintenance` matcher) before the session; print mode only | — | [cli-ref][cli-ref] |

**Analysis**: [CC-hooks-system-analysis.md](CC-hooks-system-analysis.md)

## Debug & Diagnostics Flags

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--debug` | Enable debug mode with optional category filter (e.g. `"api,hooks"`, `"!statsig,!file"`) | — | [cli-ref][cli-ref] |
| `--debug-file` | Write debug logs to file (implicitly enables debug) | Takes precedence over `CLAUDE_CODE_DEBUG_LOGS_DIR` | [cli-ref][cli-ref] |
| `-v`, `--version` | Print version number | — | [cli-ref][cli-ref] |

## IDE Flag

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--ide` | Auto-connect to IDE if exactly one valid IDE is available | — | [cli-ref][cli-ref] |

**Analysis**: [CC-ide-integration-protocol.md](CC-ide-integration-protocol.md)

## File Resources Flag

| Flag | Description | Constraints | Source |
|---|---|---|---|
| `--file` | Download file resources at startup. Format: `file_id:relative_path` | Repeatable; not in the current CLI reference flag table (checked 2026-11-26) (unverified) | [cli-ref][cli-ref] |

## Launch and Customization Surfaces

Vendor pages read 2026-12-11. Each row says what an agent operator needs; the page owns the detail.

| Surface | What it does | Status label on the page | Source |
|---|---|---|---|
| Deep links | `claude-cli://open` opens a new terminal in a working directory with a prefilled prompt (not sent until Enter) | none | [deep-links][deep-links] |
| Keybindings | `~/.claude/keybindings.json`, edited via `/keybindings`, hot-reloaded | none | [keybindings][keybindings] |
| Corporate launcher | `CLAUDE_CODE_PROCESS_WRAPPER` or `processWrapper` routes self-spawned processes through a required launcher | none | [corporate-launcher][corporate-launcher] |
| Projects | One coordinating conversation that starts parallel cloud sessions ("threads") sharing repositories, instructions and memory | public beta (Pro, Max, Ultra, Team, Enterprise), gradual rollout on Pro, Max, Ultra. Since 2026-12-22 projects can message each other (beta, Pro, Max, Ultra): the first message asks Allow once, Always allow or Deny, a project setting turns it off, and on Team and Enterprise an Owner must first turn on "Messages between projects" (read 2026-12-29) | [claude-projects][claude-projects], [changelog][projects-msg-log] |

### Deep links

- **Parameters**: `q` (prefill, URL-encoded, at most 5,000 characters), `cwd` (absolute path; UNC and network paths, `..` segments and invisible or bidirectional control characters are rejected) and `repo` (GitHub `owner/name`, resolved to a local clone Claude Code has already seen, else the home directory). `cwd` wins when both are given. The link never changes the checked-out branch.
- **Safety**: a launched session shows a `Prompt from an external link` warning until the prompt is sent or cleared; prompts over 1,000 characters add a character count. Permission rules, `CLAUDE.md` and trust prompts apply as in any session.
- **Registration**: the handler is written to user-level locations only, and only after something is sent in an interactive session (starting one is not enough) or agent view starts in a trusted folder. `disableDeepLinkRegistration: "disable"` in `settings.json` prevents registration; it does not remove an already registered handler, and it covers `claude-cli://` only. Opening a link from a Linux shell needs `xdg-open` (package `xdg-utils`, often missing in containers and WSL).
- **Gaps**: GitHub-rendered Markdown strips the scheme, so links there must go in a code block. A deep-link session starts outside any corporate launcher (see below). VS Code (`vscode://anthropic.claude-code/open`) and Desktop (`claude://`) have their own handlers (documented).

### Keybindings

- **Shape**: a `bindings` array of blocks, each a `context` plus a keystroke-to-action map; `null` unbinds. Actions use `namespace:action` names; `command:<name>` runs a slash command.
- **Rules worth knowing**: chords must complete within 3 seconds; `Ctrl+C`, `Ctrl+D`, `Ctrl+M`, `Ctrl+[`, `Ctrl+I`, `Ctrl+H` and Caps Lock cannot be rebound; the default `ctrl+x` chord prefix is shared by several contexts, so reclaiming a bare `ctrl+x` means unbinding every chord in every context; a misspelled modifier drops the whole binding and an unknown action name is skipped, both reported as warnings in the debug log (start with `--debug` to see them).
- **Version-gated defaults** (documented): `chat:queueSubmit` v2.1.247, `chat:sendNow` v2.1.275; bare `y` and `n` are no longer default `confirm:yes` and `confirm:no` bindings from v2.1.280. Separately, `chat:killAgents` also turns off artifact auto-replies for the session.

### Corporate launcher

- **Mechanism**: `CLAUDE_CODE_PROCESS_WRAPPER` (v2.1.208 or later) or the `processWrapper` setting (v2.1.210 or later; the variable wins) points at an absolute-path executable that ends in `exec "$@"`. It wraps the background service, every agent view session, update relaunches, Remote Control sessions and tmux or iTerm2 agent-team panes (the last two from v2.1.210).
- **Placement**: set it in an `env` block or key in user or managed settings; managed settings override shell exports, and project or local settings are ignored with a debug-log warning. Restart with `claude daemon stop --any`; verify with `/status` (Self-exec entry) or `claude daemon status`.
- **Not covered**: sessions started by hand in a terminal, deep-link sessions, `--worktree` with `--tmux`, the Claude in Chrome native-messaging host, and all of Windows (the variable is ignored there and processes run unwrapped).
- **Contract**: pass inherited environment through unchanged, reach `exec` within about three seconds, print nothing before it, do not read standard input. When the launcher is unusable Claude Code refuses to start the process rather than run it unwrapped. The vendor error entries are indexed in [CC-error-messages-reference.md](../sessions/CC-error-messages-reference.md#claude-code-runtime-error-reference-first-party).
- **Not the same as** `CLAUDE_CODE_SHELL_PREFIX`, which wraps Bash tool calls, hooks and stdio MCP servers as one quoted string.

### Background helper processes

- **Supervisor**: the background service that hosts agent view sessions. Claude Code starts it the first time you background a session or open agent view, and it can stop the process of a finished session left unattached for an hour or more; the conversation stays on disk ([agent view][agent-view], read 2026-12-29). `claude daemon status`, `claude daemon logs` and `claude daemon stop --any` inspect and stop it (`--keep-workers` leaves sessions running for the next supervisor); its log is `~/.claude/daemon.log`. `claude daemon --help` (2.1.358) also lists `run` and `uninstall` and says service install is disabled in this version: the supervisor runs on demand and exits once no client is connected and no background session is running.
- **Process labels**: `ps` shows the terminal host as `claude bg-pty-host` and a pre-started session as `claude bg-spare`. A [corporate launcher](#corporate-launcher) removes both labels because its `exec` rebuilds the argument list, and it also wraps "the warm standby sessions the service keeps ready" ([corporate launcher][corporate-launcher], read 2026-12-29).
- **Warm spares in the changelog**: released under memory pressure (2.1.133); a launch falls back to a fresh process when the pre-warmed worker is unhealthy (2.1.141); the idle worker stays out of `ListAgents` and `SendMessage` until a task claims it (2.1.238); later fixes made claimed spares apply the project's settings, such as `env` values and `autoCompactWindow` ([changelog][cc-changelog]).
- **Observed, not documented** (2.1.358, one Linux machine, supervisor log since 2026-10-10): up to four spares alive at once; a new background session claims one, and the log names what triggered the claim (a spare request, a slash command, the fleet view, a respawn); an unclaimed spare was retired after about 60 minutes idle, and twice sooner (5 and 12 minutes) when memory was low. These counts and timings are one machine's sample, not documented behaviour.
- **No control for spares alone**: no documented setting caps the number of spares or turns off only them (agent view, env vars, settings and CLI reference pages checked 2026-12-29). `disableAgentView` or `CLAUDE_CODE_DISABLE_AGENT_VIEW` turns off background agents and agent view entirely. A request for a cap or off switch is open as [anthropics/claude-code#119245][gh-119245] (opened 2026-12-21, still open 2026-12-29).

### Projects

Documented as public beta (read 2026-12-11). A project is a coordinator conversation plus cloud-session threads; threads start with project instructions (up to 16,000 characters) and project memory (a `MEMORY.md` index, separate from local auto memory), plus each repository's `CLAUDE.md`, but not the repositories' `.mcp.json` servers or `.claude/settings.json` hooks, permission rules and `env`. A thread can be run on your own computer through Remote Control instead. The model and effort for new threads, and the coordinator's model, are set in **Project settings > General**; a task can ask for another model (read 2026-12-18). Projects draw on plan usage faster than one session. A thread works on a new branch from the repository's default branch and watches its pull request with auto-fix on, whatever your setting for other cloud sessions (read 2026-12-18). Code work needs github.com repositories with the Claude GitHub App installed. For the underlying cloud-session and Remote Control mechanics see [CC-remote-control-analysis.md](../ci-remote/CC-remote-control-analysis.md).

## Surfaces

Vendor pages read 2026-12-11 unless an entry says otherwise.

### Claude Desktop on Linux (beta)

The page title says beta. It gives Chat, Cowork and Claude Code in the desktop app, on Ubuntu 22.04 or later and Debian 12 or later, x86_64 or arm64 (other Debian derivatives untested; Fedora, RHEL and Arch are unsupported, so use the CLI there). Install is the `claude-desktop` package from Anthropic's apt repository; the app does not self-update, so updates arrive with `apt upgrade`. Cowork runs tasks in a QEMU and KVM virtual machine and needs hardware virtualization, `/dev/kvm` and `/dev/vhost-vsock` access (join the `kvm` group), checked once at launch. Not yet available: Computer Use; the Quick Entry hotkey works on X11 and needs the GlobalShortcuts portal on native Wayland. Sign-in is stored in the desktop keyring, so a missing or locked keyring means signing in on every launch. Running as root is refused without `--no-sandbox`.

From the CLI, `/desktop` and `claude --desktop` open Claude Desktop (`/desktop` asks before it copies the session over) on Linux desktops from v2.1.335, and for API-key or Console sign-ins from v2.1.347 ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), read 2026-12-29).

### Claude Code Desktop in WSL

For Windows Subsystem for Linux (WSL): the Windows Desktop Code tab can run a session inside a WSL 2 distribution (WSL 1 unsupported; `git` needed inside the distribution). The Claude Code process, tools and git all run in the distribution, which avoids slow network-filesystem access and broken file watching for repositories that live there. Trust is granted per distribution and folder. Documented limits: plugins are unavailable, files can be viewed but not edited in the file pane, attachments may be image-only, and the integrated terminal and connectors may be missing (the terminal stays unavailable with a third-party provider; connectors work with one from Desktop v7.37095.0). Managed devices may block WSL sessions.

### Computer use in the CLI

On a Mac, Claude Code can open apps, click, type and read the screen ([docs][computer-use], read 2026-12-18). It is the last resort: Claude tries an MCP server, then Bash, then Claude in Chrome, and uses the screen only for what those cannot reach, such as native apps and the iOS Simulator.

- **Requirements**: macOS 14 or later, an interactive session (not `-p`) and a claude.ai login (not Bedrock, Google Cloud's Agent Platform or Microsoft Foundry). Available on Pro, Max and Ultra; public beta on Team and Enterprise, which need v2.1.336 or later and an Owner who turns it on.
- **Turn it on**: it is a built-in MCP server named `computer-use`, off by default. Enable it in `/mcp`, or accept the prompt when Claude asks during a task; either way macOS then asks for the Accessibility and Screen Recording permissions.
- **Approval**: per app and per session. Terminals, IDEs, Finder and System Settings show an extra warning because they reach further than one app. Browsers and trading platforms are view only, terminals and IDEs click only, most other apps full control.
- **While it works**: other apps are hidden and come back at the end of the turn. The terminal stays visible but is left out of the screenshots. One session holds the screen at a time, and keeps it until that session exits (or crashes), not until the task ends.
- **Stop**: `Esc` from anywhere; if Claude keeps going, `Ctrl+C` in the terminal.
- **Safety**: it runs on the real desktop, not in the Bash sandbox. The docs say Claude checks each action and flags possible prompt injection on the screen. They do not mention the separate automated review that Cowork has in its "Automatically approve" mode.
- **Compared with the Desktop app**: Desktop also runs on Windows and has the settings for denied apps and for bringing hidden apps back. On macOS 15 or later it can work in background windows, without hiding anything. The CLI uses Desktop's denied-apps list from v2.1.339 on and always brings hidden apps back.

Other vendors and desktop agents: [computer-use-agents-landscape.md](../../non-cc/agents/computer-use-agents-landscape.md).

### Session artifacts

An artifact is a single-page HTML or Markdown page that Claude Code publishes from a session to a private claude.ai URL and updates in place; this is separate from the chat-side visuals in [CC-inline-visuals-analysis.md § Inline Visuals vs Artifacts](CC-inline-visuals-analysis.md#inline-visuals-vs-artifacts). The page carries no availability label beyond the plan note (Pro, Max, Ultra, Team, Enterprise).

- **Availability** (documented): needs a claude.ai login (not an API key, gateway token or cloud-provider credential) and the Anthropic API as provider, so not Bedrock, Google Cloud's Agent Platform or Microsoft Foundry; unavailable with customer-managed encryption keys, HIPAA or Zero Data Retention organizations; off by default in the Agent SDK, `-p` runs, the GitHub Action and when `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is set. Team and Enterprise owners control it, public sharing (off by default) and a separate artifact-connectors toggle.
- **Controls**: disable with `enableArtifact: false`, `CLAUDE_CODE_DISABLE_ARTIFACT=1`, or an `Artifact` deny rule (an off set in managed settings, a `--settings` file or the environment variable cannot be turned back on by any settings file); `CLAUDE_CODE_ARTIFACT_AUTO_OPEN=0` stops the browser opening; `CLAUDE_CODE_ARTIFACT_PUBLISH_EDITS=0` turns off one-step updates; `/artifacts` lists, attaches, opens, copies and deletes; `Ctrl+]` reopens the latest.
- **Permission behaviour**: a publish prompted by your own typed prompt can skip approval, but plan mode, declared runtime capabilities (connector calls, file downloads), publicly shared artifacts, scheduled-task turns and unreadable source files ask first.
- **Page limits**: static page, no backend; a strict content security policy allows Google Fonts and six CDN hosts only; downloads need a declared capability; at most 16 MiB rendered; source must be `.html`, `.htm` or `.md` in UTF-8.
- **Connectors and comments**: published pages call claude.ai MCP connectors under each viewer's own account (local `.mcp.json` servers cannot be called by the page); comment replies by the session need v2.1.228 or later and `Ctrl+X Ctrl+K` twice stops them.
- **Templates and design sync**: `/design` drafts a Claude Design canvas (v2.1.265 or later), `claude.ai Claude Docs` handles documents for other readers, and `/design-sync` publishes a React design system's components (v2.1.334 or later). The bundled skills `/slides` (v2.1.265 or later) and `/whiteboard` (v2.1.323 or later) start a deck or a whiteboard artifact from a brief, and `/artifact-capabilities` and `/artifact-diagramming` (the latter v2.1.221 or later) load reference material for Claude ([commands][commands], read 2026-12-29). Standalone Claude Design has closed, and since v2.1.349 `/design-sync` publishes only to Design System artifacts and `/design-login`, `/design consent` and `/design revoke` are removed ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), read 2026-12-19).
- **Review evaluation**: `/eval-builder` (beta, Claude subscription sign-in) tests `/code-review` or a Claude Approvals classifier on a repository's history and shows whether a `REVIEW.md` change helps ([commands](https://code.claude.com/docs/en/commands), read 2026-12-16; the docs name v2.1.346, the changelog v2.1.347). From v2.1.348, `/code-review` on Opus 5.5 and Fable hides minor findings and older bugs below max effort; `--include-nits` and `--include-pre-existing` show them.

## Sources

| Source | Content |
|---|---|
| [CC CLI reference][cli-ref] | Authoritative flag and subcommand documentation; auto-mode reset, mcp login/logout/add --web and the subagent prompt flags (read 2026-12-29) |
| [Auto mode configuration][auto-mode-config] | `claude auto-mode critique` (read 2026-12-29) |
| `claude --help` (2.1.358) | `accept-program`, `--brief`, the `upgrade` alias (read 2026-12-29) |
| [CC sessions guide][sessions-doc] | `--fork-session`/`/branch` behavior, what a resumed session restores, working-directory scoping (accessed 2026-10-15) |
| [CC settings][settings] | `settings.json` keys, permission rules |
| [CC env vars][env-vars] | Environment variables reference |
| [CC tools reference][tools-ref] | Built-in tool descriptions and permissions |
| [CC computer use][computer-use] | Computer use from the CLI: requirements, approvals, limits, comparison with Desktop (read 2026-12-18) |
| `claude --help` (Opus 4.6, 2026-04-13) | Runtime flag listing (subset of full reference) |
| [CC advisor docs][advisor-cc] | `--advisor` flag (hidden, not in `--help`), accepted but no-op when the advisor tool is disabled |
| [Deep links][deep-links] | `claude-cli://` scheme, parameters, handler registration (read 2026-12-11) |
| [Keybindings][keybindings] | `keybindings.json` contexts, actions, reserved keys (read 2026-12-11) |
| [Corporate launcher][corporate-launcher] | `CLAUDE_CODE_PROCESS_WRAPPER` / `processWrapper` contract (read 2026-12-11); helper process labels and warm standby sessions (read 2026-12-29) |
| [Agent view][agent-view] | Supervisor process, `claude daemon` commands, where state is stored, turning agent view off (read 2026-12-29) |
| [Claude Code changelog][cc-changelog] | Warm-spare entries 2.1.133, 2.1.141, 2.1.238, 2.1.329 (read 2026-12-29) |
| [anthropics/claude-code#119245][gh-119245] | Open request for a setting to cap or turn off spares (read 2026-12-29) |
| [Projects][claude-projects] | Coordinator conversation and cloud threads, public beta (read 2026-12-11) |
| [Desktop on Linux][desktop-linux] | Beta apt install, Cowork requirements (read 2026-12-11) |
| [Desktop in WSL][desktop-wsl] | WSL 2 sessions in the Code tab (read 2026-12-11) |
| [Artifacts][artifacts] | Session artifacts: availability, controls, limits (read 2026-12-11) |
| [Commands][commands] | `/doctor` row: bundled skill, alias `/checkup`, `prompt-audit` from v2.1.283 (read 2026-12-11) |
| [Troubleshooting][troubleshooting] | When to run `/doctor` and when `claude doctor` (read 2026-12-11) |

[cli-ref]: https://code.claude.com/docs/en/cli-reference
[sessions-doc]: https://code.claude.com/docs/en/sessions
[auth]: https://code.claude.com/docs/en/authentication
[auto-mode]: https://code.claude.com/docs/en/permission-modes#eliminate-prompts-with-auto-mode
[auto-mode-config]: https://code.claude.com/docs/en/auto-mode-config
[permission-modes]: https://code.claude.com/docs/en/permission-modes
[perm-syntax]: https://code.claude.com/docs/en/settings#permission-rule-syntax
[permissions]: https://code.claude.com/docs/en/permissions#additional-directories-grant-file-access-not-configuration
[model-config]: https://code.claude.com/docs/en/model-config
[mcp]: https://code.claude.com/docs/en/mcp
[plugins-ref]: https://code.claude.com/docs/en/plugins/cli-reference#claude-plugin-commands
[channels]: https://code.claude.com/docs/en/channels
[channels-ref]: https://code.claude.com/docs/en/channels-reference#test-during-the-research-preview
[chrome]: https://code.claude.com/docs/en/chrome
[remote-control]: https://code.claude.com/docs/en/remote-control
[web-sessions]: https://code.claude.com/docs/en/claude-code-on-the-web
[sub-agents]: https://code.claude.com/docs/en/sub-agents
[agent-teams]: https://code.claude.com/docs/en/agent-teams
[agent-view]: https://code.claude.com/docs/en/agent-view
[worktrees]: https://code.claude.com/docs/en/common-workflows#run-parallel-claude-code-sessions-with-git-worktrees
[bare-mode]: https://code.claude.com/docs/en/headless#start-faster-with-bare-mode
[structured-output]: https://code.claude.com/docs/en/agent-sdk/structured-outputs
[advisor-cc]: https://code.claude.com/docs/en/advisor
[settings]: https://code.claude.com/docs/en/settings
[env-vars]: https://code.claude.com/docs/en/env-vars
[tools-ref]: https://code.claude.com/docs/en/tools-reference
[deep-links]: https://code.claude.com/docs/en/deep-links
[keybindings]: https://code.claude.com/docs/en/keybindings
[corporate-launcher]: https://code.claude.com/docs/en/corporate-launcher
[cc-changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[gh-119245]: https://github.com/anthropics/claude-code/issues/119245
[claude-projects]: https://code.claude.com/docs/en/claude-projects
[desktop-linux]: https://code.claude.com/docs/en/desktop-linux
[desktop-wsl]: https://code.claude.com/docs/en/desktop-wsl
[artifacts]: https://code.claude.com/docs/en/artifacts
[computer-use]: https://code.claude.com/docs/en/computer-use
[commands]: https://code.claude.com/docs/en/commands
[troubleshooting]: https://code.claude.com/docs/en/troubleshooting
[projects-msg-log]: https://claude.com/changelog/projects-can-message-each-other
