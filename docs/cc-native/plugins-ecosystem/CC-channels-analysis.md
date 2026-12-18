---
title: CC Channels — Push Events via Telegram, Discord, iMessage
source: https://code.claude.com/docs/en/channels
purpose: Analysis of Claude Code channels for pushing external events into running sessions via MCP server plugins.
created: 2026-03-24
updated: 2026-12-18
status: assess
---

**Details:** Research preview; v2.1.80+ (unverified; earlier research finding — the current channels and channels-reference pages, re-checked 2026-10-15, no longer state a minimum version), allowlisted plugins only. Neither `--channels` nor `--dangerously-load-development-channels` appears in `claude --help` while the feature is in preview, though both flags work.

## What Channels Are

A Model Context Protocol (MCP) server that **pushes** events into a running CC session — Claude reacts while you're away from the terminal. Two-way: Claude reads the event and replies back through the same channel (e.g., Telegram message in, reply back in Telegram). Events only arrive while the session is open.

Unlike web sessions (fresh cloud sandbox) or Remote Control (you drive), channels let **external systems push into your existing local session**.

### Supported Channels (Research Preview)

| Channel | Setup | Auth | Platform |
|---------|-------|------|----------|
| **Telegram** | BotFather → token → `/telegram:configure <token>` | Bot token | Cross-platform (unverified) |
| **Discord** | Developer Portal → bot → `/discord:configure <token>` | Bot token + Message Content Intent |  Cross-platform (unverified) |
| **iMessage** | No token needed — reads `~/Library/Messages/chat.db` | Full Disk Access | macOS only |
| **fakechat** | Demo — localhost:8787 chat UI | None | Any |

All pre-built plugins require [Bun](https://bun.sh) runtime.

### How It Works

1. Install plugin: `/plugin install telegram@claude-plugins-official`
2. Configure credentials: `/telegram:configure <token>`
3. Restart with channel: `claude --channels plugin:telegram@claude-plugins-official`
4. Pair sender: send bot a message → get pairing code → `/telegram:access pair <code>`
5. Lock down: `/telegram:access policy allowlist`

### CLI Flags

```bash
# Enable specific channels
claude --channels plugin:telegram@claude-plugins-official

# Multiple channels (space-separated)
claude --channels plugin:telegram@claude-plugins-official plugin:discord@claude-plugins-official

# Test custom channels during development
claude --dangerously-load-development-channels server:my-webhook
```

### Security

- **Sender allowlist**: only paired/approved IDs can push messages; others silently dropped
- **Per-session opt-in**: `--channels` flag required each session; being in `.mcp.json` is not enough
- **Permission relay**: allowlisted senders can approve/deny tool use remotely, if the channel declares the `claude/channel/permission` capability and Claude Code registered it as a channel for the session (CC v2.1.234+ sends permission requests only to servers registered as channels for the session). CC v2.1.211+ sanitizes the relayed `description`/`input_preview` fields (neutralizes direction-override/invisible characters, folds whitespace, elides text over 3,500 code points); CC v2.1.234+ additionally masks recognizable credential tokens (API keys, personal access tokens) as `[REDACTED]` in both fields, and relays `(value unserializable)` in place of an `input_preview` field it can't serialize safely. Before v2.1.234, Claude Code treated an explicit `false` for the permission capability the same as declaring it.
- **Enterprise**: blocked by default on claude.ai Team and Enterprise until an Owner enables `channelsEnabled`; permitted by default for Anthropic Console API-key authentication unless that organization deploys managed settings; Pro, Max, and Ultra users without an organization skip these checks entirely and opt in per session with `--channels`

### Requirements

- Anthropic authentication via claude.ai login or Console API key (not available on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry)
- CC v2.1.80+ (unverified)
- Bun runtime for pre-built plugins
- Team/Enterprise: admin must enable `channelsEnabled`

### Key Limitations

- **Research preview** — `--channels` only accepts allowlisted plugins (Anthropic-maintained by default; Team/Enterprise admins can replace the list via the `allowedChannelPlugins` managed setting)
- **Session must be open** — events don't arrive when session is closed
- **No cloud support** — channels push into local sessions, not web sessions
- **Permission pauses** — if Claude hits a permission prompt while away, session pauses unless using `--dangerously-skip-permissions` or channel has permission relay
- **Non-interactive mode (`-p`) disables some tools** — multiple-choice questions and plan-mode approval are disabled under `-p` so the session never stalls waiting for input; `--dangerously-load-development-channels` is also ignored under `-p` and the Agent SDK, since it requires an interactive confirmation prompt
- **v2 MCP client protocol gap** — on the v2 MCP client runtime, Claude Code doesn't register a channel server that negotiates protocol revision `2026-07-28`, so a channel can silently fail to register for that reason alone

## How Channels Compare

| Feature | What it does | Direction |
|---------|-------------|-----------|
| **Channels** | External systems push events into running local session | Inbound push |
| [CC Web sessions](../ci-remote/CC-cloud-sessions-analysis.md) | Fresh cloud sandbox from GitHub | Outbound delegation |
| [Claude Tag](https://claude.com/docs/claude-tag/overview) (replaces the retired Claude Code in Slack, [docs](https://code.claude.com/docs/en/slack)) | `@Claude` mention in a channel or thread spawns a cloud session (Team/Enterprise only; not on individual plans) | Outbound delegation |
| [Standard MCP](CC-connectors-overview.md) | Claude queries on demand | Outbound pull |
| [MCP events](#mcp-events-public-beta) (public beta) | Claude subscribes to an event that a connected MCP server offers, and starts working when it arrives | Inbound push |
| [Remote Control](../ci-remote/CC-remote-control-analysis.md) | You drive local session from web/mobile | Bidirectional steering |

### MCP Events (public beta)

Besides channels, a connected Model Context Protocol (MCP) server can offer events, such as a finished
build. You ask Claude to subscribe to one and approve the permission prompt; no channel plugin is
involved. All of this is from the [MCP page][cc-mcp-events] (read 2026-12-18):

- **Version:** the page asks for v2.1.345 or later. The [changelog][cc-changelog] announces the feature
  under v2.1.349 (2026-12-16).
- **Opt-in:** start Claude Code with `CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1`.
- **Account and session:** a claude.ai sign-in on Pro, Max or Ultra, in a local, interactive terminal
  session with Code Mode off, no large language model (LLM) gateway, feature-flag fetching on, and a
  model that supports auto mode.
- **Server:** HTTP or stdio, on protocol revision `2026-07-28`, added to Claude Code itself.
  claude.ai connectors aren't supported yet. Channels have the opposite gap: on the v2 client a
  channel server on that revision isn't registered (see [Key Limitations](#key-limitations)).
- **Permission modes:** subscribing doesn't work in some modes, such as `bypassPermissions` and
  `dontAsk`.
- **End of a subscription:** ask Claude to stop it, press `x` on it in `/tasks`, run `/clear`, or exit.
  The page also gives a limit of 30 minutes with Remote Control on, but the changelog says v2.1.352
  (2026-12-17) removed it for Remote Control, VS Code and Claude Desktop sessions.

**Security:** an event can carry text written by other people to steer Claude (prompt injection), and
Claude can act on it with the session's current permissions while you are away. The page's advice is to
subscribe only to events from servers you trust.

## Use Cases

| Use Case | Fit | Rationale |
|----------|-----|-----------|
| Chat bridge (phone → local session) | Strong | Ask Claude from Telegram/Discord, reply comes back in same chat |
| CI/deploy webhook receiver | Strong | Build custom channel for CI events, Claude reacts with files already open |
| Autonomous loop steering from mobile | Moderate | Alternative to Remote Control — push instructions via Telegram |
| Always-on monitoring | Weak | Requires persistent terminal; web scheduled tasks are more reliable |

### Decision Rule

**Use channels when external systems need to push events into your already-running local session. Use Remote Control when you want to drive the session yourself. Use web sessions or scheduled tasks for work that should run without your machine.**

## References

- [CC Channels docs][cc-channels]
- [CC Channels reference (build your own)][cc-channels-ref]
- [Official plugins repo][plugins-repo]
- [Claude Code docs: subscribe to events from an MCP server][cc-mcp-events]
- [Claude Code changelog][cc-changelog]

[cc-channels]: https://code.claude.com/docs/en/channels
[cc-channels-ref]: https://code.claude.com/docs/en/channels-reference
[plugins-repo]: https://github.com/anthropics/claude-plugins-official
[cc-mcp-events]: https://code.claude.com/docs/en/mcp#subscribe-to-events-from-an-mcp-server
[cc-changelog]: https://code.claude.com/docs/en/changelog
