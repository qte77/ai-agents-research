---
title: AG-UI / A2UI / OpenGenerativeUI Landscape
purpose: Disambiguates the agent-interoperability Protocol Triangle (AG-UI/A2UI frontend, A2A agent-to-agent, MCP model-to-tools) plus the AGNTCY stack, and tracks 2026 ecosystem adoption.
created: 2026-04-24
updated: 2026-12-26
status: research
---

## Summary

Three frequently-confused names occupy the agent↔user frontend layer in 2026: **AG-UI** is a transport protocol, **A2UI** is a declarative UI-payload spec, and **OpenGenerativeUI** is a CopilotKit reference framework. AG-UI carries A2UI (and other generative-UI specs) as payload. OpenGenerativeUI demonstrates the stack end-to-end but is not itself a protocol. Major framework vendors (Google ADK, Microsoft Agent Framework, AWS AgentCore, Oracle Agent Spec, PydanticAI) have adopted AG-UI; **Salesforce Agentforce 360 has not** — its protocol strategy centers on MCP via MuleSoft.

## The Protocol Triangle (CopilotKit framing)

| Layer | Protocol | Purpose |
|---|---|---|
| Model ↔ Tools | **MCP** (Model Context Protocol) | Context and tool exposure |
| Agent ↔ Agent | **A2A** | Cross-agent coordination |
| User/App ↔ Agent | **AG-UI** | Bi-directional event stream |
| UI payload format | **A2UI** (and others) | Declarative widget descriptions carried inside AG-UI events |

Source: [CopilotKit — AG-UI vs A2UI][ag-vs-a2]

## A2A (Agent-to-Agent Protocol)

The **agent ↔ agent** leg. Open protocol for interoperability between *opaque* agentic apps — agents on different frameworks discover each other, delegate tasks, and exchange results without exposing internal logic. Originally **Google**, donated to the **Linux Foundation** (2025; TSC spans AWS, Cisco, Google, IBM, Microsoft, Salesforce, SAP, ServiceNow). Spec at [a2a-protocol.org][a2a]; current **v1.0.1** (2026-05; v1.0.0 in 2026-03 broke from the v0.x line).

Core primitives ([spec][a2a-spec]):

- **Agent Card** — JSON discovery doc at `/.well-known/agent-card.json` (renamed from `agent.json` in v0.3.0): name, service URL, capabilities (streaming, push), auth schemes (Bearer / OAuth2 / mTLS / OIDC), skills; digitally signable.
- **Task** — stateful unit of work with a lifecycle (`submitted → working → input-required / auth-required → completed / failed / canceled / rejected`).
- **Message / Artifact / Part** — conversational turns, generated outputs, and the content container (text, bytes, URLs, structured JSON).
- **Transport** — JSON-RPC 2.0 over HTTP(S); SSE for streaming; gRPC and HTTP+JSON (REST) bindings ([agent transports](agent-transports-ipc-landscape.md)). v1.0.0 modernized auth to OAuth 2.0 (PKCE / device code).

Complementary to MCP, not competing: "encapsulating an agent as a simple [tool] is fundamentally limiting" ([spec][a2a-spec]) — MCP is agent↔tools, A2A is agent↔agent.

**Status** (release and `dev-1.1` work re-checked 2026-12-23; other bullets carry their own dates):

- **Release:** `v1.0.1` (published 2026-05-28) is still the latest GitHub release; its notes include
  "prefer `application/a2a+json` in HTTP binding" ([releases][a2a-releases], read 2026-12-23). The spec site still shows
  "**Latest Released Version** `1.0.0`" ([spec][a2a-spec], read 2026-12-23).
- **Governance:** A2A was "accepted as a Growth Stage project at the Agentic AI Foundation (AAIF)"
  ([2026-08-27][a2a-aaif]), and its technical steering committee now "has nine seats" — Bloomberg was
  added on 2026-10-20 ([GOVERNANCE.md][a2a-governance]).
- **Tooling:** an A2A CLI to "discover, message, and manage agents from your terminal"
  ([2026-10-01][a2a-cli]).
- **In progress, not released** (merged to the `dev-1.1` branch): `SendLiveMessage` for bidirectional
  interaction ([#2153][a2a-2153], 2026-10-19), and an AI Catalog at `/.well-known/ai-catalog.json` "as the
  preferred discovery mechanism, while keeping `/.well-known/agent-card.json` as a valid option"
  ([#2240][a2a-2240], 2026-10-21). Later `dev-1.1` work refines live streaming and task timestamps
  ([`dev-1.1` commits][a2a-dev11], read 2026-12-23).
- **Vendors lag the spec** (last checked 2026-10-24): Copilot Studio's A2A page still points to "`/.well-known/agent.json`" and
  uses `"method": "message/send"` (v0.x naming) ([Copilot Studio][a2a-copilot-studio]); AWS Bedrock
  AgentCore runs A2A servers on port 9000 with Agent Cards at `/.well-known/agent-card.json` and SigV4 or
  OAuth 2.0, but its sample pins `a2a-sdk[all]~=0.3.26` ([AgentCore][a2a-agentcore]); Google ADK's A2A
  support is badged "Experimental" ([ADK][a2a-adk]). Check which protocol version an integration
  actually speaks before relying on v1 features.

## AGNTCY ("Internet of Agents")

An open-source **infrastructure stack beneath** the semantic protocols — discovery, identity, messaging, observability — rather than a task-semantics protocol itself. **Cisco (Outshift)** first open sourced it in March 2025, with LangChain and Galileo, and the **Linux Foundation** welcomed
it as a project on 2025-07-29, with Cisco, Dell Technologies, Google Cloud, Oracle and Red Hat as formative
members; the release counts more than 65 supporting companies ([press release][agntcy-lf], read 2026-12-23). Components ([agntcy.org][agntcy], repositories read 2026-12-23):

| Component | Role | Status |
|---|---|---|
| **OASF** (Open Agentic Schema Framework) | Agent-description schema (OCSF-inspired); carries A2A agent cards + MCP server descriptions | [v1.2.0][oasf-repo] (2026-12-17) |
| **Agent Directory** | Federated, synchronized agent registry | [v1.9.2][dir-repo] (2026-11-25) |
| **SLIM** (Secure Low-Latency Interactive Messaging) | Transport (gRPC over HTTP/2, or WebSocket; optional MLS E2E encryption); carries A2A/MCP as payload | [v3.6.1][slim-repo] (2026-12-21); individual [IETF draft][slim-draft] |
| **Identity** | Agent/MCP identity via W3C Verifiable Credentials + DIDs | [v0.0.26][identity-repo] (2026-09-29) |
| **ACP** (Agent Connect Protocol) | REST interface to invoke remote agents | **archived** ([`agntcy/acp-spec`][acp-connect], last push 2025-05-23) |

Positioned as complementary infra *below* the semantic protocols (SLIM transports A2A/MCP; OASF and the Directory index both). Overlap with A2A's coordination role exists at different stack layers; independent overlap analysis is limited (vendor framing). Note: "AGP" (Agent Gateway Protocol) is informal naming — **SLIM** is the actual transport component.

## ANP (Agent Network Protocol)

An open-source protocol for agent-to-agent communication across the open internet, which "aims to become the
HTTP of the Agentic Web era" (the project's own aim). It layers identity based on decentralized identifiers
(DIDs, methods `did:wba` and `did:web`) and encrypted communication under application protocols for agent
description and discovery, on top of ordinary HTTP, DNS and TLS (Transport Layer Security)
([repository][anp-repo] · [site][anp-site], read 2026-12-23).

- **Status**: the site lists ANP 1.2 as latest; the repository is Apache-2.0, not archived, with 1,504 stars
  (read 2026-12-23). The meta-protocol part is still a draft.
- **Adoption**: we read no named independent adopter. Treat it as a specification to watch.

## IBM Agent Communication Protocol (BeeAI)

A REST-based agent-to-agent protocol that IBM Research launched in March 2025 for its BeeAI platform and
donated to the Linux Foundation. On 2025-08-29 the LF AI & Data Foundation announced that it is **merging into
A2A**: the team is winding down separate development and BeeAI uses A2A instead ([announcement][lfai-acp]).
The [repository][ibm-acp] is archived; its last release is v1.0.3 (2025-08-21) (read 2026-12-23). Do not
start new work on it.

## ACP: Four Protocols, One Acronym

Write the full name on first use. All four were checked at their owner's source on 2026-12-23.

| Name | Owner | Connects | Status |
|---|---|---|---|
| **Agent Client Protocol** | Its own GitHub organization ([repository][acp-client]); moved there from Zed's organization ([Zed analysis](../coding-agents/zed-analysis.md#agent-client-protocol-acp)) | Code editors to coding agents ([transports](agent-transports-ipc-landscape.md#transports-and-their-documented-users)) | Active; stable protocol version 1 |
| **Agent Communication Protocol** | IBM Research (BeeAI), then the Linux Foundation | Agent to agent | Merged into A2A; [archived][ibm-acp] |
| **Agent Connect Protocol** | AGNTCY | Callers to remote agents | [Archived][acp-connect] |
| **Agentic Commerce Protocol** | OpenAI and Stripe ([repository][acp-commerce]) | Buyers' agents to merchant checkout ([agentic payments](agentic-payments-landscape.md)) | Beta |

## MCP as a Protocol Spec

The **model ↔ tools** leg ([modelcontextprotocol.io][mcp]). Its stdio and Streamable HTTP transports are described in [agent-transports-ipc-landscape.md](agent-transports-ipc-landscape.md#mcp-transports). Spec revisions are date-stamped `YYYY-MM-DD`; the current protocol version is **2026-07-28** ([versioning][mcp-versioning], checked 2026-11-26; every request declares its version in `_meta` and `server/discover` is a mandatory RPC), and **2025-11-25** is a past handshake-based revision. Key additions of the 2025-11-25 revision over **2025-06-18** ([changelog][mcp-changelog]):

- **Tasks** (experimental) — durable requests with polling + deferred result retrieval (mirrors A2A's Task lifecycle at the tool layer).
- **Auth** — OpenID Connect Discovery, OAuth Client ID Metadata Documents, incremental scope consent via `WWW-Authenticate`.
- **Elicitation enhancements** — enum schemas (single/multi-select), URL-mode elicitation; plus **tool calling in sampling** (`tools` / `toolChoice`).
- **Icon metadata** for tools/resources/prompts; **JSON Schema 2020-12** as the default dialect; formalized governance + SDK tiering.

(The prior 2025-06-18 revision introduced elicitation, structured tool output, OAuth Resource-Server classification, and removed JSON-RPC batching.) Cross-ref: [CC-connectors-overview.md](../../cc-native/plugins-ecosystem/CC-connectors-overview.md) — CC's MCP connector surface.

## AG-UI (Agent-User Interaction Protocol)

**Repo**: [ag-ui-protocol/ag-ui][ag-ui-repo] | **Docs**: [docs.ag-ui.com][ag-ui-docs] | **Origin**: CopilotKit, incubated via LangGraph + CrewAI partnerships

An open, lightweight, bi-directional protocol between any user-facing application and any agentic backend.

### Wire Format

- Frontend sends **one HTTP POST** carrying the user's prompt or current state
- Backend replies with a **Server-Sent Events (SSE) stream** of typed JSON events
- Optional binary channel for high-throughput scenarios

### Core Event Types

| Event | Purpose |
|---|---|
| `TEXT_MESSAGE_CONTENT` | Streaming token output |
| `TOOL_CALL_START` | Agent invoked an external function/API |
| `STATE_DELTA` | Incremental state diff (table rows, document edits) merged by the UI |
| *Lifecycle / error events* | Timeouts, failures, done signals |

Each event type has a well-defined JSON schema ([source][ag-ui-docs]).

### Capabilities Out of the Box

- Live token streaming
- Tool-call progress updates
- Incremental state diffs (bi-directional read/write or read-only shared state)
- Explicit error and lifecycle events
- Multi-agent handoffs on a single channel

### 2026 Ecosystem Adoption

Confirmed integrations per the [ag-ui README][ag-ui-repo] and [CopilotKit AG-UI page][ag-ui-copilotkit]:

| Vendor / Framework | Source | Notes |
|---|---|---|
| **Google ADK** | [ag-ui README][ag-ui-repo] | Native integration — ADK agents collaborate via AG-UI |
| **Microsoft Agent Framework** | [Microsoft Learn — AG-UI Integration][ms-learn-agui] | Official docs page; CopilotKit supplies UI components |
| **AWS Strands Agents / Bedrock AgentCore** | [ag-ui README][ag-ui-repo] | Dedicated AG-UI endpoint in AgentCore + FAST template pattern (March 2026), per the AG-UI README, which now lists Strands under built-in integrations and AgentCore under deployment (checked 2026-11-26). Strands' own docs list AG-UI only as a community-tier integration page and still say "This feature is only supported in Python" (checked 2026-11-12); a TypeScript adapter merged into the ag-ui repo on 2026-05-26 (`ag-ui-protocol/ag-ui#1681`) and ships as the `@ag-ui/aws-strands` npm package, but Strands' own docs have not caught up to it |
| **Oracle Agent Spec** | [Oracle blog — Agent Spec + AG-UI][oracle-agui] (March 2026) | Three-way alignment with Oracle + CopilotKit + Google (AG-UI + A2UI) |
| **LangGraph**, **CrewAI** | [ag-ui README][ag-ui-repo] | Origin partnerships |
| **Mastra**, **Pydantic AI**, **Agno**, **LlamaIndex**, **AG2**, **Langroid** | [ag-ui README][ag-ui-repo] | Framework integrations |
| **Community SDKs** | [ag-ui README][ag-ui-repo] | Kotlin, Go, Dart, Java, Rust, Ruby, C++, Swift (.NET is now an official SDK alongside TypeScript and Python; checked 2026-11-26) |

As of 2026-11-26 the AG-UI README announces AG-UI 1.0 with a stable, frozen specification, from which the TypeScript, Python and .NET SDKs are generated ([ag-ui README][ag-ui-repo]).

Scale signals: about 21.8K GitHub stars on the ag-ui repo (`gh api`, checked 2026-11-26); an earlier CopilotKit-reported 120K weekly installs combined with CopilotKit and 2M agent↔user interactions/week are unverified (not on the [CopilotKit page][ag-ui-copilotkit] on 2026-11-26).

### Non-Adopters (as of 2026-04-24)

- **Salesforce Agentforce 360** — not listed on the [ag-ui README][ag-ui-repo] integrations. Salesforce's own [Agentforce 360 announcements][sf-agentforce] emphasize **MCP via MuleSoft** and the proprietary **MuleSoft Agent Fabric** for cross-platform agent discovery (spanning Agentforce + Amazon Bedrock + Google Vertex AI + Microsoft Copilot Studio). Frontend strategy is "Headless 360" (API/MCP/CLI exposure), not a frontend interaction protocol. See [Agentforce 360 for AWS][sf-aws]. Whether Agentforce Agents themselves have *direct* A2A support is unsettled across Salesforce's own documentation: an architecture recipe and MuleSoft's own A2A-bridge guide both premise "no direct A2A support on Agentforce Agents," while Salesforce's own Agentforce interoperability guide calls "Agentforce A2A Outbound... the native way for Agentforce agents to collaborate directly with a third party agent" — see [salesforce-agentforce-analysis.md][sf-agentforce-analysis] for the full first-party breakdown of this contradiction.

## A2UI (Agent-to-UI — Declarative Generative UI)

**Origin**: Google, launched 2026. CopilotKit is a launch partner.

A2UI is **not a transport** — it is a declarative spec describing UI widgets that an agent returns as part of its response. The transport is typically AG-UI, but A2UI is transport-agnostic.

- A2UI widgets can be carried inside AG-UI events (`TEXT_MESSAGE_CONTENT` or dedicated widget events)
- AG-UI natively supports all generative-UI specs — developers can also define custom ones
- CopilotKit claims "full support" for A2UI ([source][ag-vs-a2])

Source: [CopilotKit — Build with Google's new A2UI Spec][a2ui-blog]

### A2UI v1.0 (first-party, read 2026-12-04)

- **Status.** The spec lives in [a2ui-project/a2ui][a2ui-repo] (Apache-2.0 per the repo licence field, 19,306★, `gh api` read 2026-12-04). Its `specification/versions.json` marks v1.0 "current", v0.9.1 and v0.9 "previous" and v0.8 "deprecated" ([versions file][a2ui-versions], read 2026-12-04). The [v1.0 evolution guide][a2ui-v1] gives no release date. The commit "mark v1.0 as the current protocol version" (#3999) is dated 2026-11-06, so v1.0 became current on or about that day; **this date is inferred from the commit history, not announced** (`gh api` commits on the versions file, read 2026-12-04).
- **What changed in v1.0** (guide's executive summary, paraphrased, read 2026-12-04): agents and renderers can call functions on each other through role-specific messages, with catalogs defining who may call what; one surface can mix several catalogs, and components name their source catalog (or inherit a surface default); the `theme` property is removed, so layout and branding are separate; components and initial data can be sent inside the `createSurface` message; catalogs can constrain parent-child relationships; validation can return structured results; accessibility attributes are expanded; "client" and "server" are renamed "renderer" and "agent".
- **Renderers and SDKs.** The repo README lists Lit, Angular and React web renderers, a Flutter renderer (`a2ui_flutter`) and a SwiftUI renderer, plus agent-side packages; releases are per package (no repo-wide release; latest tag `python/a2ui-adk/v0.4.0`, 2026-12-01, `gh api` read 2026-12-04) ([README][a2ui-repo]). Community renderers are listed on the [site][a2ui-renderers], which was not read here.
- **Trust model (README).** The agent sends declarative data, not code; the renderer maps it onto native components the app has approved, so the schema acts as the boundary for remote or third-party agents (README, read 2026-12-04).

## OpenGenerativeUI (CopilotKit Reference Framework)

**Repo**: [CopilotKit/OpenIntelligentUI][ogui-repo] (renamed from OpenGenerativeUI; `gh api` 2026-11-22) | **Demo**: [opengenerativeui.copilotkit.ai][ogui-site]

Not a protocol — an end-to-end reference implementation:

- **Frontend**: Next.js 16 + React 19 + Tailwind CSS 4; components render as **sandboxed iframes** receiving HTML/SVG from the agent via the `useComponent` hook
- **Agent**: LangChain Deep Agents with skills-based progressive disclosure
- **MCP server**: design-system + skill resources + document-assembler exposed over MCP

Supported clients per the repo: Claude Desktop (stdio), Claude Code / HTTP clients, Cursor, Next.js. Uses MCP for tool exposure and HTTP for client communication — **not AG-UI directly**, though the patterns are compatible.

## OpenBot (CopilotKit Governed AI-Coworker Template)

**Repo**: [CopilotKit/openbot][openbot-repo] | **Site**: [copilotkit.ai/openbot][openbot-site]

A self-hosted template (MIT app; the memory service is separately licensed, below) for a governed "AI coworker" platform — distinct from the OpenGenerativeUI demo above, aimed at production deployment with policy enforcement rather than a UI-pattern showcase:

- **Governance**: every tool call passes through a single gateway enforcing a **CEL** (Common Expression Language) policy with fail-closed defaults — a missing policy denies by default, and a broken rule refuses rather than opens access. All permitted, refused, and failed actions are logged for audit.
- **Isolation**: each AI coworker runs in its own containerized environment (browser, files, workspace volume); credentials are stored write-only and never returned via API.
- **Framework-agnostic via AG-UI**: any AG-UI endpoint can be a Bot; the README lists first-class integrations for Claude Agent SDK, Microsoft Agent Framework, Google ADK, AWS Strands, LangChain, Mastra, Pydantic AI, Agno and CrewAI. CopilotKit Intelligence supplies durable threads, memory and "Automatic Learning".
- **Newer surface (README, 2026-11-20)**: scheduled routines (15-minute minimum interval), Slack and Microsoft Teams channels in the team edition, human take-over of a Bot's browser at a login or 2FA wall, reusable `/` skills, SSO (Google, Microsoft, Okta, SAML/OIDC), and desktop installers for Mac and Windows.
- **Stack**: React/Vite frontend, Hono API server, PostgreSQL, Docker Compose and Helm charts; tools via MCP and Composio.

**License**: MIT for the app; CopilotKit Intelligence (memory, threads) is **separately licensed** (free local license for personal use, paid for production, per the README). **Stars**: about 13.6K (`gh api` 2026-11-26; 13,018 on 2026-11-20, 5,483 on 2026-09-24). Latest release v1.2.0 (2026-11-25). Self-hosted (clone-and-customize, with Helm charts, a team edition with Slack/Teams and desktop installers per the README); no managed service was found in the README. It sits in the same "self-hostable alternative to closed always-on bots" class as the projects in [Always-on teammate agents landscape](../agents/always-on-teammate-agents-landscape.md).

**Sibling: OpenTag.** [CopilotKit/OpenTag][opentag-repo] is a smaller starter: a self-hosted
knowledge-work bot for Slack and Microsoft Teams, built on CopilotKit's [Channels SDK][channels-sdk] (which brings
any AG-UI agent into chat apps) with a Python LangGraph agent and a Node runtime. Per its README, writes to Linear
and Notion wait for a human approval in the thread, and Discord, Telegram and WhatsApp are "coming soon" (read 2026-12-26). The quick
start needs a CopilotKit account and an OpenAI API key, because a managed CopilotKit Intelligence channel handles delivery, state and
concurrency (free plan available); the other path is to run your own channel runner on the open-source SDK. MIT;
1,349 stars, v0.4.1 released 2026-08-18, last push 2026-12-22 (`gh api`, read 2026-12-26). The Channels SDK is MIT
with 964 stars (`gh api`, read 2026-12-26). By default the agent has no computer of its own; an optional coding
subagent edits code in a Daytona sandbox and opens a draft PR after approval. It has under 5,000 stars and we do not
count it as a major vendor's product, so it is not listed in the
[always-on teammate landscape](../agents/always-on-teammate-agents-landscape.md).

## OpenUI (Thesys — Generative UI Language and Renderers)

**Repo**: [thesysdev/openui][openui-repo] | **License**: MIT ("Copyright (c) 2011-2024 Thesys Inc.") |
**Stars**: 13,061, created 2024-12-02 (`gh api`, 2026-10-22). Released as per-package versions, not one
product version.

Where A2UI is a widget spec, OpenUI is a **payload language plus renderers**: "a full-stack,
framework-agnostic Generative UI framework built around a compact, streaming-first language"
([README][openui-repo]). You define the allowed components (props typed with Zod), OpenUI generates
the system prompt from that library, the model streams **OpenUI Lang**, and a renderer draws the UI
progressively "as tokens arrive", in React, Vue, Svelte or Angular, or from a CDN/iframe bundle.

It rides on the protocols above rather than replacing them: `@openuidev/langchain` provides "Agent
transformer and server helpers that stream OpenUI through AG-UI", and `@openuidev/a2ui` is a
"Framework-agnostic A2UI v1.0 protocol client with an optional React renderer" carrying OpenUI Lang
component payloads. The README claims OpenUI Lang uses "up to 67% fewer tokens than JSON" — a
self-reported benchmark from the vendor (its [`benchmarks/`][openui-repo] folder), not independently checked.
Thesys monetizes around it: `@openuidev/observability-cloud` ships events to "OpenUI Gateway" for
"Hosted observability in the Thesys console". OpenUI is one more occupant of the live-generative-UI
position described under § Agent Control-Surface Naming below.

## Decision Matrix

| Your need | Use |
|---|---|
| Stream agent events to any frontend | **AG-UI** (protocol) |
| Agent emits structured UI widgets | **A2UI** spec over AG-UI |
| End-to-end demo with generative HTML components | **OpenGenerativeUI** (reference) |
| Model streams UI restricted to your own component library, any frontend framework | **OpenUI** (OpenUI Lang over AG-UI or A2UI) |
| Claude Code observability over agent-user interactions | Use AG-UI-compatible backend + OTel (see [CC-monitoring-telemetry-analysis.md](../../cc-native/configuration/CC-monitoring-telemetry-analysis.md)) |

## Agent Control-Surface Naming (2026)

A wave of agent-management products has adopted **cockpit / "command center" / "flight deck" / "HUD"** framing. This is adjacent to — but distinct from — the generative-UI layer above: these are surfaces for *operating* agents, not protocols for agents to *render* UI. First-party-verified examples (June 2026):

| Product | Self-description (first-party) | What it actually is |
|---|---|---|
| Devin Desktop (Cognition) | "Agent Command Center" | Kanban board for local + cloud agents — see [windsurf-analysis.md](../coding-agents/windsurf-analysis.md#agent-command-center) |
| [Omnara][omnara] | "the command center for your coding agents… terminal, web, mobile" | Session-sync / notification layer — full analysis: [CC-remote-access-landscape.md](../../cc-native/ci-remote/CC-remote-access-landscape.md#omnara) |
| [Ralph TUI][ralph-tui] | "AI Agent Loop Orchestrator" | Task-loop TUI — see [CC-ralph-enhancement-research.md](../../cc-native/agents-skills/CC-ralph-enhancement-research.md) |
| [Vibe Kanban][vibe-kanban] | kanban board (sunsetting) | Orchestrator board — see [CC-office-worker-workflows.md](../../cc-community/CC-office-worker-workflows.md) |

**The positioning gap.** All of the above are **orchestration-board or session-sync** surfaces. None is a *live generative-UI* surface — one where the agent streams and renders UI components in real time. That capability is precisely what the AG-UI + A2UI + OpenGenerativeUI stack on this page provides, and **not** what the "command center" products do. So the cockpit/HUD naming space is crowding with board/observability tools, while the live-generative-UI cockpit position remains largely unoccupied under those labels.

**Myth-busting (verified 2026-06-20).** Two widely-repeated "HUD" attributions are **third-party coinages, not first-party framings**: Nous Research's [Hermes][hermes-nous] uses no HUD terminology (it self-describes as a self-improving agent; `hermes-hudui` is an unofficial community monitor), and [Ralph][ralph-tui] self-describes as an "AI Agent Loop Orchestrator" ("heads-up display" appears only as a third-party reviewer's simile).

## Cross-References

- [agent-observability-methods-analysis.md](agent-observability-methods-analysis.md) — OTel observability patterns (AG-UI events can be modeled as OTel spans)
- [CC-connectors-overview.md](../../cc-native/plugins-ecosystem/CC-connectors-overview.md) — MCP connector landscape (the model↔tool leg of the Protocol Triangle)

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| flightdeckhq/flightdeck | Fails criterion 3 (adopted or proven): 31 stars (`gh api` 2026-11-22), though alive (last push 2026-11-19); README names no independent users, standards body or measured result. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://github.com/flightdeckhq/flightdeck> |

## Sources

| Source | Content |
|---|---|
| [ag-ui-protocol/ag-ui][ag-ui-repo] | Protocol spec, integrations list |
| [docs.ag-ui.com][ag-ui-docs] | Official AG-UI documentation |
| [CopilotKit AG-UI page][ag-ui-copilotkit] | Partner list, adoption metrics |
| [CopilotKit — AG-UI vs A2UI][ag-vs-a2] | Protocol Triangle framing, A2UI relationship |
| [Google A2UI launch (CopilotKit blog)][a2ui-blog] | A2UI spec origin |
| [Oracle Agent Spec + AG-UI (Oracle blog)][oracle-agui] | Three-way alignment announcement |
| [Microsoft Learn — AG-UI Integration][ms-learn-agui] | Microsoft Agent Framework integration |
| [CopilotKit/OpenIntelligentUI][ogui-repo] (formerly OpenGenerativeUI) | Reference framework |
| [CopilotKit/openbot][openbot-repo] · [site][openbot-site] | Governed AI-coworker template — CEL policy gateway, container isolation, AG-UI-agnostic |
| [CopilotKit/OpenTag][opentag-repo] · [Channels SDK][channels-sdk] | Slack/Teams starter on the Channels SDK: README, licence, release, stars (read 2026-12-26) |
| [thesysdev/openui][openui-repo] | OpenUI Lang, renderers, AG-UI and A2UI packages, self-reported token benchmark |
| [Salesforce Agentforce 360][sf-agentforce] | Salesforce protocol strategy (MCP, not AG-UI) |
| [Devin Desktop FAQ][devin-faq] | "Agent Command Center" framing (Kanban for local + cloud agents) |
| [Omnara (YC launch)][omnara] | "command center for AI agents: terminal, web, mobile" |
| [Ralph TUI][ralph-tui] | "AI Agent Loop Orchestrator" — no first-party HUD framing |
| [Nous Research — Hermes Agent][hermes-nous] | Self-improving agent — no HUD / "heads-up display" framing |
| [A2A protocol][a2a] · [spec][a2a-spec] | Agent-to-agent interop (Google → Linux Foundation), v1.0.1 |
| [AGNTCY][agntcy] | "Internet of Agents" infra stack (Cisco → Linux Foundation, 2025): OASF, Directory, SLIM, Identity |
| [LF AGNTCY press release][agntcy-lf] · [SLIM IETF draft][slim-draft] | AGNTCY launch dates and members; SLIM draft |
| [OASF][oasf-repo] · [Directory][dir-repo] · [SLIM][slim-repo] · [Identity][identity-repo] · [acp-spec][acp-connect] | AGNTCY releases and archive status |
| [A2A `dev-1.1` commits][a2a-dev11] | Unreleased A2A changes |
| [ANP repository][anp-repo] · [site][anp-site] | ANP layers, version and status |
| [LF AI & Data: ACP joins A2A][lfai-acp] · [i-am-bee/acp][ibm-acp] | IBM protocol history and archive |
| [Agent Client Protocol][acp-client] · [Agentic Commerce Protocol][acp-commerce] | Owners and status of the other two "ACP"s |
| [MCP spec][mcp] · [versioning][mcp-versioning] · [2025-11-25 changelog][mcp-changelog] | Model↔tools protocol; current revision 2026-07-28, 2025-11-25 revision cited for its feature list |
| [a2ui-project/a2ui][a2ui-repo] · [versions.json][a2ui-versions] | Licence, stars, per-package releases, version statuses (read 2026-12-04) |
| [A2UI v1.0 evolution guide][a2ui-v1] · [renderers page][a2ui-renderers] | v1.0 change summary; no release date given; renderer list not read (2026-12-04) |

[ag-ui-repo]: https://github.com/ag-ui-protocol/ag-ui
[ag-ui-docs]: https://docs.ag-ui.com/
[ag-ui-copilotkit]: https://www.copilotkit.ai/ag-ui
[ag-vs-a2]: https://www.copilotkit.ai/ag-ui-and-a2ui
[a2ui-blog]: https://www.copilotkit.ai/blog/build-with-googles-new-a2ui-spec-agent-user-interfaces-with-a2ui-ag-ui
[oracle-agui]: https://blogs.oracle.com/ai-and-datascience/announcing-agent-spec-for-a2ui-copilotkit-ag-ui
[ms-learn-agui]: https://learn.microsoft.com/en-us/agent-framework/integrations/ag-ui/
[ogui-repo]: https://github.com/CopilotKit/OpenIntelligentUI
[ogui-site]: https://opengenerativeui.copilotkit.ai/
[sf-agentforce]: https://www.salesforce.com/agentforce/what-is-new/
[sf-aws]: https://www.salesforce.com/news/stories/agentforce-360-for-aws-announcement/
[sf-agentforce-analysis]: ../agents/salesforce-agentforce-analysis.md
[devin-faq]: https://docs.devin.ai/desktop/devin-desktop-faq
[omnara]: https://www.ycombinator.com/launches/OCT-omnara-the-first-command-center-for-ai-agents-terminal-web-and-mobile
[ralph-tui]: https://ralph-tui.com/
[hermes-nous]: https://hermes-agent.nousresearch.com/
[vibe-kanban]: https://www.vibekanban.com/
[a2a]: https://a2a-protocol.org/
[a2a-spec]: https://a2a-protocol.org/latest/specification/
[a2a-releases]: https://github.com/a2aproject/A2A/releases
[a2a-aaif]: https://a2a-protocol.org/latest/blog/2026/08/27/a-new-chapter-for-a2a-joining-the-agentic-ai-foundation/
[a2a-governance]: https://github.com/a2aproject/A2A/blob/main/GOVERNANCE.md
[a2a-cli]: https://a2a-protocol.org/latest/blog/2026/10/01/introducing-a2a-cli/
[a2a-2153]: https://github.com/a2aproject/A2A/pull/2153
[a2a-2240]: https://github.com/a2aproject/A2A/pull/2240
[a2a-copilot-studio]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-agent-to-agent
[a2a-agentcore]: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-a2a.html
[a2a-adk]: https://adk.dev/a2a/
[agntcy]: https://agntcy.org/
[agntcy-lf]: https://www.linuxfoundation.org/press/linux-foundation-welcomes-the-agntcy-project-to-standardize-open-multi-agent-system-infrastructure-and-break-down-ai-agent-silos
[oasf-repo]: https://github.com/agntcy/oasf
[dir-repo]: https://github.com/agntcy/dir
[slim-repo]: https://github.com/agntcy/slim
[slim-draft]: https://datatracker.ietf.org/doc/draft-mpsb-agntcy-slim/
[identity-repo]: https://github.com/agntcy/identity
[acp-connect]: https://github.com/agntcy/acp-spec
[a2a-dev11]: https://github.com/a2aproject/A2A/commits/dev-1.1
[anp-repo]: https://github.com/agent-network-protocol/AgentNetworkProtocol
[anp-site]: https://agent-network-protocol.com/
[lfai-acp]: https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/
[ibm-acp]: https://github.com/i-am-bee/acp
[acp-client]: https://github.com/agentclientprotocol/agent-client-protocol
[acp-commerce]: https://github.com/agentic-commerce-protocol/agentic-commerce-protocol
[mcp]: https://modelcontextprotocol.io/
[mcp-changelog]: https://modelcontextprotocol.io/specification/2025-11-25
[mcp-versioning]: https://modelcontextprotocol.io/specification/versioning
[openbot-repo]: https://github.com/CopilotKit/openbot
[openbot-site]: https://copilotkit.ai/openbot
[opentag-repo]: https://github.com/CopilotKit/OpenTag
[channels-sdk]: https://github.com/CopilotKit/channels-sdk
[openui-repo]: https://github.com/thesysdev/openui
[a2ui-repo]: https://github.com/a2ui-project/a2ui
[a2ui-versions]: https://github.com/a2ui-project/a2ui/blob/main/specification/versions.json
[a2ui-v1]: https://a2ui.org/specification/v1.0-evolution-guide/
[a2ui-renderers]: https://a2ui.org/ecosystem/renderers/
