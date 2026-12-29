# Topic Hub: Agent Protocols and Transports

Agent protocols (MCP, A2A, ACP, AG-UI, payment protocols) and the transports and local
inter-process communication (IPC) channels that carry them. Pointers only; see
[the hub index](README.md).

## Transports and local IPC

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agent-transports-ipc-landscape.md](../non-cc/protocols/agent-transports-ipc-landscape.md) | The pipe under agent protocols: stdio, Unix domain sockets and named pipes, HTTP and SSE, WebSocket, gRPC, which agent products document which | non-cc |
| [agent-transports-ipc-landscape.md § MCP Transports](../non-cc/protocols/agent-transports-ipc-landscape.md#mcp-transports) | The Model Context Protocol transports: stdio and Streamable HTTP | non-cc |
| [agent-transports-ipc-landscape.md § Security Properties](../non-cc/protocols/agent-transports-ipc-landscape.md#security-properties) | What each transport protects: process isolation, socket permissions, loopback binding and authentication | non-cc |
| [CC-cross-session-messaging-analysis.md § The Inbox Socket And Messaging Env Vars](../cc-native/agents-skills/CC-cross-session-messaging-analysis.md#the-inbox-socket-and-messaging-env-vars) | Claude Code's per-session inbox socket for messages between sessions | cc-native |
| [CC-agent-teams-orchestration.md § UDS Inbox](../cc-native/agents-skills/CC-agent-teams-orchestration.md#uds-inbox--inter-session-ipc-shipped-as-cross-session-messaging) | The inbox socket as first seen in the 2026-03 leak, now shipped as cross-session messaging; transport comparison | cc-native |
| [CC-ide-integration-protocol.md § Transport](../cc-native/configuration/CC-ide-integration-protocol.md#transport) | Claude Code's local WebSocket link to IDE extensions | cc-native |

## Protocols

| Doc / section | What it covers | Bucket |
|---|---|---|
| [ag-ui-protocol-landscape.md](../non-cc/protocols/ag-ui-protocol-landscape.md) | The protocol landscape: A2A, AGNTCY, ANP, MCP, AG-UI, A2UI | non-cc |
| [ag-ui-protocol-landscape.md § A2A](../non-cc/protocols/ag-ui-protocol-landscape.md#a2a-agent2agent-protocol) | Agent-to-agent tasks, agent cards and task states | non-cc |
| [ag-ui-protocol-landscape.md § ACP: Four Protocols, One Acronym](../non-cc/protocols/ag-ui-protocol-landscape.md#acp-four-protocols-one-acronym) | The four protocols named ACP, told apart | non-cc |
| [ag-ui-protocol-landscape.md § MCP as a Protocol Spec](../non-cc/protocols/ag-ui-protocol-landscape.md#mcp-as-a-protocol-spec) | MCP as a specification and its revisions | non-cc |
| [ag-ui-protocol-landscape.md § AG-UI](../non-cc/protocols/ag-ui-protocol-landscape.md#ag-ui-agent-user-interaction-protocol) | Agent-to-user event streaming for front ends | non-cc |
| [zed-analysis.md § Agent Client Protocol (ACP)](../non-cc/coding-agents/zed-analysis.md#agent-client-protocol-acp) | The editor-to-agent protocol, started under Zed's GitHub organization | non-cc |
| [goose-analysis.md § ACP](../non-cc/agents/goose-analysis.md#acp-agent-client-protocol) | Goose's Agent Client Protocol support | non-cc |
| [browser-agents-landscape.md § WebMCP](../non-cc/agents/browser-agents-landscape.md#webmcp) | Web pages exposing tools to in-browser agents | non-cc |
| [agentic-payments-landscape.md § x402](../non-cc/protocols/agentic-payments-landscape.md#x402-the-anchor) | HTTP 402 payments by agents (x402) | non-cc |
| [ai-certifications-landscape.md § Exam study guides](../sdlc-lcm/ai-certifications-landscape.md#exam-study-guides-skills-measured) | Which vendor exams test MCP and agent-to-agent skills, per their study guides | sdlc-lcm |
| [agent-plugins-standard-analysis.md](../non-cc/protocols/agent-plugins-standard-analysis.md) | An open standard for packaging skills and MCP servers as plugins | non-cc |
| [openai-apps-plugins-analysis.md](../non-cc/protocols/openai-apps-plugins-analysis.md) | OpenAI's plugin system for ChatGPT and Codex | non-cc |
| [agent-frameworks-infrastructure-landscape.md §3](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#3-lightweight--specialized-frameworks) | TanStack AI: shared ACP transport with AG-UI translation (used by its Grok Build adapter and for other ACP agents), a host-side MCP client, and an A2UI adapter on its default branch | non-cc |
