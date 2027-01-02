---
title: Agent Transports and Local IPC
purpose: Compare the channels agents, tools and clients use to talk on one machine and across machines, with their documented users and security properties
created: 2026-12-23
updated: 2027-01-02
status: research
---

## What It Is

The channels that carry messages between agents, tool servers and clients: inter-process communication
(IPC) on one machine, such as Unix domain sockets (UDS) and named pipes, and network transports between machines. This doc is about the **pipe**, not the
protocol on top of it. Several of the protocols below (MCP, ACP and A2A's JSON-RPC binding) carry
[JSON-RPC][jsonrpc] (JSON remote procedure call) messages, so the same message format can travel over several transports.

This doc owns the description of the Model Context Protocol (MCP) transports. For the protocols themselves, see
[ag-ui-protocol-landscape.md § MCP as a Protocol Spec](ag-ui-protocol-landscape.md#mcp-as-a-protocol-spec)
and [§ A2A (Agent2Agent Protocol)](ag-ui-protocol-landscape.md#a2a-agent2agent-protocol). "ACP" below means the Agent Client
Protocol; [four protocols share that acronym](ag-ui-protocol-landscape.md#acp-four-protocols-one-acronym).

## MCP Transports

The MCP specification, version 2026-07-28, defines two standard transports, stdio and Streamable HTTP, and
allows custom ones ([transports][mcp-transports], read 2026-12-23).

- **stdio** ([page][mcp-stdio]): the client launches the server as a subprocess. Messages are one JSON-RPC
  message per line on `stdin` and `stdout`, with no embedded newlines; `stderr` is free for logging. The
  page notes that this framing also works over Unix domain sockets or TCP, and that custom transports on
  such byte streams SHOULD reuse it.
- **Streamable HTTP** ([page][mcp-http]): each client message is an HTTP POST to one MCP endpoint. The
  server answers with a JSON body or with a Server-Sent Events (SSE) stream scoped to that request. It
  replaced the HTTP+SSE transport of protocol version 2024-11-05.

## Transports and Their Documented Users

All entries read 2026-12-23 unless dated otherwise. "Documented" means the vendor or specification says so.

| Transport | When agents use it | Documented users | Status | Why it matters for agents |
|---|---|---|---|---|
| **stdio** (standard streams of a child process) | The client starts the server or agent itself, on the same machine | [MCP][mcp-stdio]; [ACP][acp-transports] (editor launches the agent); [Codex app-server][codex-app-server] (default) | Documented | No listening port or socket file to protect |
| **Unix domain socket** | Separate, already running processes on one machine | [Claude Code cross-session messaging](../../cc-native/agents-skills/CC-cross-session-messaging-analysis.md#the-inbox-socket-and-messaging-env-vars) (macOS, Linux, WSL 2); [Codex app-server][codex-app-server] (`--listen unix://`) | Shipped | Access can be limited by operating-system user |
| **Named pipe** (Windows) | The same role on native Windows | [Claude Code cross-session messaging](../../cc-native/agents-skills/CC-cross-session-messaging-analysis.md#the-inbox-socket-and-messaging-env-vars) | Shipped | The Windows counterpart needs its own authentication check (our reading) |
| **WebSocket on loopback** | A two-way channel to a local editor or app process | [Claude Code IDE integration](../../cc-native/configuration/CC-ide-integration-protocol.md) (VS Code); [Codex app-server][codex-app-server] (`ws://`, experimental and unsupported) | Shipped; experimental in Codex | Any local process, and possibly a web page, can try to connect |
| **HTTP on loopback** | A local server that several clients connect to | [MCP Streamable HTTP][mcp-http] run locally | Documented | Exposed to DNS rebinding unless the server checks `Origin` |
| **HTTP across machines** | Remote tool servers and remote agents | [MCP Streamable HTTP][mcp-http]; [A2A][a2a-spec] JSON-RPC and HTTP+JSON (REST) bindings | Documented | Passes ordinary web infrastructure; needs TLS and authentication |
| **gRPC** (remote procedure calls over HTTP/2) | Typed, streaming calls between services | [A2A][a2a-spec] gRPC binding; [AutoGen distributed runtime][autogen-grpc] (experimental, and the repository is archived) | Documented | Schema-first alternative to JSON over HTTP |
| **Publish/subscribe message broker** | Asynchronous, decoupled agent-to-agent events | [Dapr Agents][dapr-agents] (pub/sub through Dapr) | Documented | The sender does not call the receiver directly |
| **WebSocket or MQTT to a device** (custom MCP transport) | A backend calls tools on a microcontroller that opens the connection itself (on WebSocket, only for a voice session); the device is the MCP server | [XiaoZhi firmware][xiaozhi-mcp] (read 2027-01-02; details in [Human-Agent Interfaces](human-agent-interfaces-landscape.md)) | Shipped (v2.8.1, read 2027-01-02) | JSON-RPC inside a `type: "mcp"` message, sent as JSON text over WebSocket (beside the binary audio) or on the MQTT control topics, never over the UDP audio channel; MQTT [supports TLS][xiaozhi-udp]. The firmware accepts 2024-11-05 and [2026-07-28][xiaozhi-src]; its protocol doc reports hardware tests only for the older (our reading) |

**Coverage limits**: the A2A v1.0.1 specification text defines JSON-RPC, gRPC, HTTP+JSON and custom
bindings, and we found no stdio or Unix socket binding in it ([spec][a2a-spec], read 2026-12-23). The ACP
page lists stdio, says a Streamable HTTP transport is still being drafted, and allows custom transports
([transports][acp-transports], read 2026-12-23). AGNTCY's [SLIM](ag-ui-protocol-landscape.md#agntcy-internet-of-agents) is a
separate messaging layer for carrying A2A and MCP traffic, not covered in detail here.

## Security Properties

- **stdio**: the channel is private to the parent and child processes. The risk is the launch itself: the
  client runs a local program with the client's own user rights (our reading, not a statement from the specs
  above).
- **Unix domain sockets and named pipes**: Claude Code restricts its inbox socket to the operating-system
  user on macOS and Linux, refuses a socket directory it cannot accept, and on native Windows requires each
  connection to authenticate with a key only that user can read ([docs][cc-xsm], read 2026-12-23; details in
  [cross-session messaging](../../cc-native/agents-skills/CC-cross-session-messaging-analysis.md#the-inbox-socket-and-messaging-env-vars)). File and pipe permissions separate users, not processes of the same user
  (our reading).
- **Loopback (127.0.0.1)**: binding to loopback keeps other machines out, but not other local processes,
  so an authentication token still matters. Claude Code's VS Code integration binds to `127.0.0.1` and
  sends a random token in a request header ([VS Code settings page][vscode-settings], read 2026-12-23).
  The health-probe section of the Codex docs says requests with an `Origin` header are rejected with HTTP 403.
  The same docs warn that non-loopback WebSocket listeners currently accept unauthenticated connections by
  default ([docs][codex-app-server], read 2026-12-23).
- **DNS (Domain Name System) rebinding**: a web page can use it to reach a local server. The MCP
  specification says servers **MUST** validate the `Origin` header and answer an invalid one with HTTP 403;
  local servers **SHOULD** bind only to 127.0.0.1, and servers **SHOULD** authenticate connections
  ([Streamable HTTP security][mcp-http], read 2026-12-23).
- **Across machines**: A2A v1.0.1 says production deployments **MUST** use encryption (HTTPS, or TLS
  (Transport Layer Security) for gRPC) ([spec][a2a-spec], read 2026-12-23).

## Choosing (Our Reading)

- One client, one local tool server: stdio.
- Running processes on one machine that must find each other: a Unix socket or named pipe with user-only
  permissions, before a loopback port.
- A browser or editor that needs a port: loopback only, with `Origin` checking and a token.
- Across machines: HTTP or gRPC with TLS and authentication; a broker when sender and receiver should stay decoupled.

## Not included

| Name | Reason | Date | Link |
|---|---|---|---|
| Shared memory and memory-mapped files (mmap) | We found no framework that documents it as an agent-to-agent or agent-to-tool channel (one web search for agent framework documentation on shared memory or memory-mapped IPC between agents). Reassess: a framework or protocol spec documents it | 2026-12-23 | (none) |

## Sources

| Source | Content |
|---|---|
| [MCP transports, 2026-07-28][mcp-transports] · [stdio][mcp-stdio] · [Streamable HTTP][mcp-http] | Standard and custom transports, framing, security rules |
| [JSON-RPC 2.0][jsonrpc] | Message format |
| [A2A specification v1.0.1][a2a-spec] | Protocol bindings and transport security |
| [Agent Client Protocol transports][acp-transports] | stdio, draft HTTP transport, custom transports |
| [Codex app-server][codex-app-server] | stdio, Unix socket and WebSocket listeners |
| [Claude Code cross-session messaging][cc-xsm] | Inbox socket and named pipe |
| [Claude Code VS Code settings][vscode-settings] | IDE server address, lock file and token |
| [AutoGen distributed agent runtime][autogen-grpc] · [repository][autogen-repo] | gRPC host and workers; archive status |
| [Dapr Agents core concepts][dapr-agents] | Pub/sub subscriptions for agents |
| [XiaoZhi MCP protocol][xiaozhi-mcp] · [MQTT + UDP protocol][xiaozhi-udp] · [firmware source][xiaozhi-src] | MCP over WebSocket and MQTT on a device; supported protocol versions |

[jsonrpc]: https://www.jsonrpc.org/specification
[mcp-transports]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports
[mcp-stdio]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio
[mcp-http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[a2a-spec]: https://github.com/a2aproject/A2A/blob/v1.0.1/docs/specification.md
[acp-transports]: https://agentclientprotocol.com/protocol/v1/transports
[codex-app-server]: https://learn.chatgpt.com/docs/app-server
[cc-xsm]: https://code.claude.com/docs/en/cross-session-messaging
[vscode-settings]: https://code.claude.com/docs/en/vs-code-settings
[autogen-grpc]: https://microsoft.github.io/autogen/stable/user-guide/core-user-guide/framework/distributed-agent-runtime.html
[autogen-repo]: https://github.com/microsoft/autogen
[dapr-agents]: https://docs.dapr.io/developing-ai/dapr-agents/dapr-agents-core-concepts/
[xiaozhi-mcp]: https://github.com/78/xiaozhi-esp32/blob/537f1d4c3ea5350f449fc425bca20489f2164332/docs/mcp-protocol.md
[xiaozhi-udp]: https://github.com/78/xiaozhi-esp32/blob/537f1d4c3ea5350f449fc425bca20489f2164332/docs/mqtt-udp.md
[xiaozhi-src]: https://github.com/78/xiaozhi-esp32/blob/537f1d4c3ea5350f449fc425bca20489f2164332/main/mcp_server.cc
