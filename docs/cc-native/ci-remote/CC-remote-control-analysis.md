---
title: CC Remote Control Analysis
source: https://code.claude.com/docs/en/remote-control
purpose: Analysis of Claude Code Remote Control for mobile monitoring of long-running CC sessions and cross-device session continuity.
created: 2026-03-07
updated: 2026-12-19
status: assess
---

**Details:** "Research preview" label not found on the current page (checked 2026-11-26; unverified) (all plans; off by default on Team/Enterprise until an admin enables the Remote Control toggle) ([source][cc-rc])

## What Remote Control Is

A feature that connects `claude.ai/code` or the Claude mobile app (iOS/Android) to a Claude Code session running locally ([source][cc-rc]). The local machine does all execution; the web/mobile interface is a window into that session. Not cloud execution — that's [Claude Code on the web](CC-cloud-sessions-analysis.md).

### Key Mechanics

- **Local execution**: Filesystem, Model Context Protocol (MCP) servers, tools, and project configuration stay on your machine ([source][cc-rc])
- **Multi-surface sync**: Conversation stays in sync across terminal, browser, and phone — messages can be sent from any surface interchangeably ([source][cc-rc])
- **Auto-reconnect**: If laptop sleeps or network drops, session reconnects automatically when machine comes back online ([source][cc-rc])
- **Outbound-only**: No inbound ports opened; local session polls Anthropic API over HTTPS. All traffic over TLS ([source][cc-sec])
- **One remote session per interactive CC process** (outside server mode; server mode runs multiple concurrent sessions, `--capacity` default 32) ([source][cc-rc])

### Starting a Session

Three invocation modes ([source][cc-rc-start]):

```bash
# Server mode — process waits for remote connections; serves many sessions
claude remote-control
claude remote-control --name "My Project"

# Interactive mode — full local terminal session that is ALSO drivable remotely
claude --remote-control          # alias: --rc
claude --remote-control "My Project"

# From an existing session (carries over conversation history)
/remote-control                  # alias: /rc
```

Since v2.1.347, text after the command is sent to Claude as a message instead of naming the session (use `/rename` for that), and
`/remote-control off` turns Remote Control off ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), read 2026-12-16; the docs page still showed the name form).

In the [VS Code extension](https://code.claude.com/docs/en/vs-code), use `/remote-control` or `/rc` (requires CC v2.1.79+; no name arg or QR code).

Server mode flags ([source][cc-rc-start]):

| Flag | Description |
|---|---|
| `--name "My Project"` | Custom session title visible in claude.ai/code session list |
| `--spawn <mode>` | `same-dir` (default), `worktree` (isolated per session), `session` (single-session, rejects others) |
| `--capacity <N>` | Max concurrent sessions (default: 32; not with `--spawn=session`) |
| `--verbose` | Detailed connection and session logs |
| `--sandbox` / `--no-sandbox` | Removed in v2.1.300: passing either makes the server exit with an error; enable sandboxing in a settings file (e.g. via `--settings`) |

Press spacebar to show QR code for quick phone access. Press `w` to toggle between `same-dir` and `worktree` spawn modes at runtime. Session URL is displayed for browser access.

To download the Claude mobile app, use the `/mobile` slash command inside Claude Code — it displays a QR code for claude.ai/mobile ([source][cc-rc]).

### Connecting from Another Device

1. Open session URL directly in browser
2. Scan QR code with Claude mobile app
3. Find session by name in `claude.ai/code` session list (computer icon + green dot = online)

### Configuration

Enable for all sessions automatically:

```text
/config → "Enable Remote Control for all sessions" → true
```

### Mobile Push Notifications

When Remote Control is active, Claude can push to your phone — typically when a long-running task finishes or it needs a decision; you can also request one in-prompt (e.g. "notify me when the tests finish"). Enable via `/config` → **Push when Claude decides** (proactive) or **Push when actions required** (permission prompts and questions) (Desktop: Settings → Claude Code). Requires CC **v2.1.110+** (gate not stated on the current page, unverified) and the Claude mobile app signed into the same account ([source][cc-rc]).

### Requirements

| Requirement | Detail | Source |
|---|---|---|
| **Plan** | Pro, Max, Ultra, Team, Enterprise. API-key-only billing does not qualify | [requirements][cc-rc-req] |
| **Auth** | OAuth via `/login` — API keys and `setup-token` long-lived tokens are not supported | [requirements][cc-rc-req], [troubleshooting][cc-rc-troubleshoot] |
| **Team/Enterprise admin** | Admin must enable Remote Control toggle at `claude.ai/admin-settings/claude-code` (off by default) | [requirements][cc-rc-req], [troubleshooting][cc-rc-troubleshoot] |
| **Managed policy** | IT admins can disable Remote Control per-device via `disableRemoteControl` in [managed settings][cc-settings-files], independent of the org-wide toggle | [troubleshooting][cc-rc-troubleshoot] |
| **Version** | CC v2.1.51+ (VS Code `/remote-control` needs v2.1.79+; push notifications need v2.1.110+) | [rc][cc-rc] |
| **Workspace trust** | `claude remote-control` prompts `Trust <directory>? [y/N]` itself; with non-terminal stdin/stdout it exits with a "Workspace not trusted" error; trust is never saved in the home directory | [requirements][cc-rc-req] |

### Network Allowlist (what to permit)

All Remote Control traffic is **outbound HTTPS on port 443** — no inbound ports. In a firewall/proxy environment, do **not** block these ([network config][cc-netcfg], [troubleshooting][cc-rc-troubleshoot]):

| Host | Purpose | Required for RC |
|---|---|---|
| `api.anthropic.com` | RC registration, polling, short-lived credentials; Claude API; WebFetch domain safety check | **Yes** |
| `claude.ai` | claude.ai OAuth login + the web/mobile client side of the session | **Yes** |
| `platform.claude.com` | Anthropic Console account auth | Only if using Console auth |
| `api.anthropic.com` also carries feature-flag fetches and telemetry event logging | Suppressing telemetry alone no longer breaks RC on v2.1.283+ (v2.1.304+ in Desktop); suppressing feature-flag fetching does (see blockers below) | See blockers |
| `downloads.claude.ai`, `raw.githubusercontent.com`, `bridge.claudeusercontent.com`, `browser-intake-us5-datadoghq.com` (error reports), `http-intake.logs.us5.datadoghq.com` (telemetry) | Updates, release notes, Chrome-extension bridge, error reporting, telemetry | Optional — safe to block without breaking RC |

Proxy notes ([network config][cc-netcfg]): `HTTPS_PROXY`/`NO_PROXY` respected; **SOCKS unsupported**; TLS-inspection proxies work if the root CA is trusted (`NODE_EXTRA_CA_CERTS`); mTLS via `CLAUDE_CODE_CLIENT_CERT`/`CLAUDE_CODE_CLIENT_KEY`. On 2027-01-05 or later, paid subscriptions behind a proxy or custom CA send some requests to paths under `/v1/messages/`, so proxy rules should match the `/v1/messages` prefix ([changelog][cc-changelog] 2.1.352, read 2026-12-19). Under Bedrock, Google Cloud's Agent Platform (Vertex) or Foundry, model traffic leaves `api.anthropic.com` — but RC itself is unavailable there anyway, as it is behind a non-Anthropic `ANTHROPIC_BASE_URL` host or an enterprise Claude apps gateway (see blockers).

### Environment Variable Blockers

These env vars **break the Remote Control eligibility check** and cause "Remote Control is not yet enabled for your account" ([source][cc-rc-troubleshoot]):

| Variable | Effect on Remote Control |
|---|---|
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` | **Blocks** — blanket flag that includes telemetry suppression; eligibility check goes through this path |
| `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` (and `DISABLE_GROWTHBOOK`) | **Blocks** — feature-flag fetching is off |
| `DISABLE_TELEMETRY` / `DO_NOT_TRACK` | Does **not** block on v2.1.283+ (v2.1.304+ in Desktop; v2.1.154 to v2.1.282 showed the "not yet enabled" message), unless the org requires Trusted Devices; sessions then do not auto-connect, so turn on "Enable Remote Control for all sessions" in `/config` |
| `CLAUDE_CODE_USE_BEDROCK` | **Blocks** — Remote Control requires claude.ai auth, not third-party providers |
| `CLAUDE_CODE_USE_VERTEX` (Google Cloud's Agent Platform) | **Blocks** — same reason |
| `CLAUDE_CODE_USE_FOUNDRY` | **Blocks** — same reason |

**Workaround**: Replace `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` with the individual flags that don't block Remote Control:

```json
{
  "env": {
    "DISABLE_AUTOUPDATER": "1",
    "DISABLE_FEEDBACK_COMMAND": "1",
    "DISABLE_ERROR_REPORTING": "1"
  }
}
```

This preserves most traffic reduction while keeping Remote Control functional. On v2.1.283+ the telemetry variables are allowed; unset `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` and `CLAUDE_CODE_DISABLE_FEATURE_FLAGS` wherever set.

**Per-project override**: If `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` is set globally in `~/.claude/settings.json`, override it at project level in `.claude/settings.local.json` (Claude Code adds that file to your global git excludes the first time it writes it; if you create it by hand, add it to `.gitignore` yourself, [source][cc-settings-local]):

```json
{
  "env": {
    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "",
    "DISABLE_AUTOUPDATER": "1",
    "DISABLE_FEEDBACK_COMMAND": "1",
    "DISABLE_ERROR_REPORTING": "1"
  }
}
```

Project-level env vars override user-level per [settings scope precedence][cc-settings].

Source: [CC settings — settings precedence][cc-settings]

Cross-ref: [CC-env-vars-reference.md](../configuration/CC-env-vars-reference.md) for full variable definitions

### Changes in v2.1.321–325

Changelog entries. `claude remote-control` accepts `--settings <file>`, applied to every session it starts; if the file changes, no new session starts until `claude remote-control` is restarted (v2.1.321). It exits with status 4 when it stops by itself (single-session runs still exit 0) and 69 when it cannot register, so a service manager can restart it (v2.1.325). A Remote Control session keeps the folder it was started in; a connected client can no longer move it (v2.1.321).

### Limitations

1. **One remote session at a time** per interactive CC process (server mode runs several) ([source][cc-rc])
2. **Terminal must stay open** — closing terminal or stopping `claude` ends the session ([source][cc-rc])
3. **~10 minute network timeout** — in server mode an extended outage makes the `claude remote-control` process exit; an interactive session keeps retrying and reconnects by itself ([source][cc-rc])
4. **No inbound connections** — security model is outbound HTTPS polling only ([source][cc-sec])
5. **Ultraplan disconnects RC** — Ultraplan has since been removed (see [CC-plans-as-skill-rule-templates.md](../agents-skills/CC-plans-as-skill-rule-templates.md)) and the current page no longer states this (unverified)

### Remote Control vs Claude Code on the Web

| Aspect | Remote Control | Claude Code on the Web |
| ------ | -------------- | ---------------------- |
| Execution | Your machine | Anthropic-managed cloud VM |
| Local MCP/tools | Available | Not available |
| Project config | Full local config | Needs setup script |
| Use case | Continue local work from another device | Start tasks without local setup |
| Offline survival | Reconnects after sleep | Runs independently of your machine |

## Applicability to Common Workflows

| Workflow | Fit | Rationale |
| -------- | --- | --------- |
| Monitor autonomous development loop from phone | Strong | Watch iterations progress without staying at desk; send corrections if stuck |
| Monitor CC teams runs | Strong | Same — observe parallel agent coordination remotely |
| Interactive development (debugging, iteration) | Moderate | Useful for remote coding sessions |
| Batch processes | Weak | No need for interactive monitoring on non-interactive runs |
| Headless `claude -p` invocations | None | Print mode exits on completion; no persistent session to connect to |

### Decision Rule

**Use Remote Control to monitor long-running interactive sessions (autonomous loops, teams mode) from mobile. Not useful for headless/print-mode invocations.**

### Potential Integration

```makefile
# Example (NOT implemented — YAGNI until measured need)
loop_remote:
    cd $(PROJECT_DIR) && claude remote-control --name "Loop: $(shell date +%Y%m%d-%H%M)"
```

**Recommendation**: No project-level integration needed. Remote Control is a per-developer workflow preference. Developers can run `claude remote-control` manually when they want mobile access. Document the pattern in a usage guide if demand arises.

## References

- [CC Remote Control docs][cc-rc]
- [CC Claude Code on the Web docs][cc-web]
- [CC CLI Reference][cc-cli]
- [CC Security][cc-sec]
- [CC CHANGELOG][cc-changelog] (v2.1.321–325 `claude remote-control` entries, accessed 2026-11-17)

[cc-rc]: https://code.claude.com/docs/en/remote-control
[cc-rc-req]: https://code.claude.com/docs/en/remote-control#requirements
[cc-rc-start]: https://code.claude.com/docs/en/remote-control#start-a-remote-control-session
[cc-rc-troubleshoot]: https://code.claude.com/docs/en/remote-control#troubleshooting
[cc-netcfg]: https://code.claude.com/docs/en/network-config
[cc-settings-files]: https://code.claude.com/docs/en/settings#settings-files-and-who-they-affect
[cc-settings-local]: https://code.claude.com/docs/en/settings#keep-personal-settings-out-of-a-repository
[cc-web]: https://code.claude.com/docs/en/claude-code-on-the-web
[cc-cli]: https://code.claude.com/docs/en/cli-reference
[cc-sec]: https://code.claude.com/docs/en/security
[cc-settings]: https://code.claude.com/docs/en/settings#settings-precedence
[cc-changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
