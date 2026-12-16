---
title: CC IDE Integration Protocol
purpose: WebSocket-based MCP protocol between Claude Code CLI and IDE extensions — discovery, auth, transport, and community reimplementations.
created: 2026-04-04
updated: 2026-12-16
status: research
---

## What It Is

Claude Code communicates with IDE extensions (VS Code, JetBrains) via a **WebSocket JSON-RPC 2.0 (Model Context Protocol, MCP) server** — not SSE despite the `CLAUDE_CODE_SSE_PORT` variable name. The protocol enables IDE features: diff viewing, selection context, diagnostics sharing, Jupyter cell execution.

## Discovery & Auth

The address, port range, lock file path and permissions, and the auth token were checked against the
[VS Code settings page][vscode-settings] on 2026-12-16, so they hold for VS Code; JetBrains wasn't checked. The page doesn't
describe the environment variables in step 2, and of the file in step 3 it mentions only the token.

1. IDE extension starts a WebSocket server on a random port from 10000 to 65535, which can't be configured
2. Extension sets `CLAUDE_CODE_SSE_PORT=<port>` and `ENABLE_IDE_INTEGRATION=true` in the terminal environment
3. Lock file written at `~/.claude/ide/<port>.lock`, or in `$CLAUDE_CONFIG_DIR/ide/` when VS Code starts with that
   variable set:

   ```json
   {
     "workspaceFolders": ["/path/to/project"],
     "pid": 12345,
     "ideName": "vscode",
     "transport": "ws",
     "token": "<random-auth-token>"
   }
   ```

4. Lock file: `0600` permissions on macOS and Linux
5. Server binds to `127.0.0.1` only
6. Each IDE activation generates a fresh random auth token, which the CLI sends in the
   `X-Claude-Code-Ide-Authorization` header

## Transport

- **Protocol**: WebSocket (RFC 6455), NOT plain SSE
- **Message format**: JSON-RPC 2.0 (MCP protocol)
- **Server tools Claude can see**: only `mcp__ide__getDiagnostics` and `mcp__ide__executeCode`, which runs a Jupyter cell after you
  confirm it. The CLI filters out the server's other tools. The VS Code chat panel reads diagnostics with its own tool,
  `mcp__claude-vscode__getDiagnostics` (v2.1.285 or later), so a hook or permission rule needs both names
  ([source][vscode-settings], read 2026-12-16)
- **Server name**: `ide` (hidden from `/mcp` listing)

## Community Reimplementations

| Project | Editor | Approach |
|---------|--------|----------|
| [coder/claudecode.nvim][nvim] | Neovim | Pure Lua, 100% protocol compatibility. Full reverse-engineering of VS Code extension protocol |
| [manzaltu/claude-code-ide.el][emacs] | Emacs | Elisp IDE integration |

## Known Issues

| Issue | Description |
|-------|-------------|
| [#1234][gh-1234] | Request to document IDE protocol for third-party editors |
| [#16912][gh-16912] | IntelliJ SSE connection never established (Windows) |
| [#13933][gh-13933] | `/ide` fails in devcontainer (lock file path) |
| [#23119][gh-23119] | IDE integration broken v2.1.23+ (Windows) |
| [#14421][gh-14421] | IDE lock file deleted in IntelliJ WSL terminal |

## Cross-References

- [CC-env-vars-reference.md](CC-env-vars-reference.md) — `CLAUDE_CODE_SSE_PORT`, `CLAUDE_CODE_AUTO_CONNECT_IDE`
- [CC-community-reimplementations-landscape.md](../../cc-community/CC-community-reimplementations-landscape.md)

## Sources

| Source | Content |
|---|---|
| [VS Code settings][vscode-settings] | Port range, auth header, lock file, visible tools (read 2026-12-16) |
| [coder/claudecode.nvim][nvim] | Reference reimplementation (Neovim, Lua) |
| [GitHub #1234][gh-1234] | IDE protocol documentation request |

[vscode-settings]: https://code.claude.com/docs/en/vs-code-settings
[nvim]: https://github.com/coder/claudecode.nvim
[emacs]: https://github.com/manzaltu/claude-code-ide.el
[gh-1234]: https://github.com/anthropics/claude-code/issues/1234
[gh-16912]: https://github.com/anthropics/claude-code/issues/16912
[gh-13933]: https://github.com/anthropics/claude-code/issues/13933
[gh-23119]: https://github.com/anthropics/claude-code/issues/23119
[gh-14421]: https://github.com/anthropics/claude-code/issues/14421
