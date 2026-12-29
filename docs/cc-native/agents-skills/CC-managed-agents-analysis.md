---
title: Claude Managed Agents Analysis
purpose: Claude Managed Agents, Anthropic's beta API for a hosted agent harness: concepts, sandbox and tools, multi-agent limits, availability and data handling.
created: 2026-12-03
updated: 2026-12-29
status: assess
---

**Details:** Claude API product, beta (header `managed-agents-2026-04-01`), launched 2026-04-08. It is
not a Claude Code feature; it sits in `cc-native` because it is Anthropic's own agent runtime, and the
launch post names Claude Code as one way to build with it. All pages read 2026-12-03.

## What It Is

The overview calls Claude Managed Agents a "Pre-built, configurable agent harness that runs in managed
infrastructure" and states: "Claude Managed Agents is in beta. All Managed Agents endpoints require the
`managed-agents-2026-04-01` beta header. The SDK sets the beta header automatically." ([overview]). The
page compares it only with the Messages API; its table puts Managed Agents down for "Long-running tasks
and asynchronous work".

The launch post of 2026-04-08 describes "a suite of composable APIs for building and deploying
cloud-hosted agents at scale", "available today in public beta on the Claude Platform" ([launch]).

## Core concepts

| Concept | What the overview says | Endpoints ([llms-txt]) |
|---|---|---|
| Agent | "The model, system prompt, tools, MCP servers, and skills" | `/v1/agents` |
| Environment | "an Anthropic-managed cloud sandbox, or a self-hosted sandbox" ([sh-sandbox]) | `/v1/environments` |
| Session | "A running agent instance within an environment" | `/v1/sessions`, with `/events`, `/resources`, `/threads` |
| Events | "user turns, tool results, status updates", streamed over server-sent events ([events]) | `/v1/sessions/.../events` |

The API index also lists `/v1/memory_stores`, `/v1/dreams`, `/v1/deployments` and `/v1/vaults`
([llms-txt]); this doc does not cover deployments or vaults.

## Sandbox and tools

- **Isolation.** "Multiple sessions can share the same environment, but each session gets its own
  isolated sandbox (a fresh Linux container)." Environments are not versioned ([environments]).
- **Network default.** "a create request that omits it gets `unrestricted`"; the `limited` mode allows
  only the listed hosts, plus package-manager hosts if enabled ([environments]). Set it explicitly.
- **Built-in tools.** The toolset `agent_toolset_20260401` has `bash`, `read`, `write`, `edit`, `glob`,
  `grep`, `web_fetch` and `web_search`; "All are enabled by default when you include the toolset in the
  agent configuration." Tool output over 100,000 characters is written to a file in the sandbox
  ([tools]). There is no computer-use tool in it; see
  [computer-use-agents-landscape.md](../../non-cc/agents/computer-use-agents-landscape.md).
- **Custom tools.** "Claude does not run a custom tool itself": your code runs the call and returns the
  result to the session ([tools]).
- **MCP and skills.** Model Context Protocol (MCP) servers are configured on the agent ([mcp]); the reference page lists
  streamable HTTP, with an automatic fallback for SSE-only servers, and MCP tunnels for private
  servers ([reference]). Skills are attached through the agent's `skills` array or loaded from a
  GitHub repository mounted on the session ([skills]).
- **Research previews inside the beta.** "Within the beta, MCP tunnels and dreaming are in a more
  limited research preview." ([overview])

## Multi-agent and advisor

- The agent's `multiagent` block takes type `multiagent_20261001`; a `coordinator` type also exists
  and is the only one on Bedrock (below). Its `predefined_agents` list holds "up to 20 unique agents"; "Delegation is one level deep,
  and a session can have at most 25 child threads at a time, idle ones included." ([multiagent])
- The advisor is set inside that block, not as a tool; the differences from the advisor tool are in
  [CC-advisor-tool-analysis.md](../configuration/CC-advisor-tool-analysis.md#gotchas).
- Status: the multi-agent page is marked beta; the launch post of 2026-04-08 called multi-agent
  coordination a research preview. The two were not reconciled on any page read.

## Covered elsewhere

| Topic | Owner section |
|---|---|
| Memory stores and dreaming | [CC-memory-system-analysis.md § Enterprise Agent Memory Beyond CC](../context-memory/CC-memory-system-analysis.md#enterprise-agent-memory-beyond-cc) |
| Pricing: tokens plus USD0.08 per session-hour while `running` | [CC-session-cost-analysis.md § Price Modifiers](../sessions/CC-session-cost-analysis.md#price-modifiers-exposed-by-the-usage-object) ([pricing]) |
| Fast mode on Managed Agents | [CC-fast-mode-analysis.md § Platform availability](../configuration/CC-fast-mode-analysis.md#platform-availability-read-2026-11-08-cc-layer-re-read-2026-11-17) |
| Agent lifecycle beyond a Claude Code session | [CC-managed-settings-fleet-analysis.md § Fleet scope](../configuration/CC-managed-settings-fleet-analysis.md#fleet-scope-what-this-doesnt-give-you) |
| Deploying Cowork plugin agents through `/v1/agents` | [CC-cowork-plugins-enterprise-analysis.md](../plugins-ecosystem/CC-cowork-plugins-enterprise-analysis.md) |
| Registering these agents in Microsoft Agent 365 (connector in preview) | [microsoft-365-copilot-analysis.md § Governance](../../non-cc/agents/microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills) |

Not to be confused with Google Cloud's own "Managed Agents API" (a different vendor's product with
the same name), covered in
[google-cloud-agent-stack-analysis.md](../../non-cc/agents/google-cloud-agent-stack-analysis.md).

## Availability and data handling

- **Bedrock status differs by page (read 2026-12-24).** The [product page][ma-product] FAQ says "It’s in public preview on
  Amazon Bedrock, and in beta on Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed)"; the
  overview's platform table lists Amazon Bedrock as Beta ([overview]).
- **Platforms.** The overview lists the Claude API, Amazon Bedrock, Claude Platform on AWS and Claude
  Models on Google Cloud (Anthropic managed), all beta; Microsoft Foundry is not on that list
  ([overview]). On Bedrock, web fetch and web search are not available ([tools]), and "the agent's
  `multiagent` block takes only the `coordinator` type. The `multiagent_20261001` type and advisor
  models are not available." ([multiagent])
- **Retention.** "Managed Agents is not currently eligible for Zero Data Retention or HIPAA Business
  Associate Agreement (BAA) coverage." The same page names self-hosted Managed Agents under Legacy ZDR
  as the exception ([overview]). That is the [self-hosted service][self-hosted], where you host the
  service as well as the sandboxes and store the data yourself; with self-hosted sandboxes alone, Anthropic
  still runs the service (read 2026-12-29).
- **Rate limits.** 300 create requests and 1,200 read requests per minute per organization ([reference]).
- **Not found on the pages read:** a maximum session length, sandbox CPU, memory or disk sizes, a
  concurrent-session cap, and a region list.

## Relation to Claude Code

The launch post: "Developers can also use the latest version of Claude Code and built-in claude-api
Skill to build with Managed Agents." ([launch]) The pages read do not compare Managed Agents with
Claude Code or the Claude Agent SDK. In practice the harness shape is similar (file and shell tools,
MCP, skills, subagents), but it runs as an API-hosted session rather than a local CLI process.

## Adoption Decision

**Assess.** Relevant when an agent must run unattended in Anthropic's infrastructure, outside a
developer machine or CI runner. Watch points: the beta status, the `unrestricted` network default,
no ZDR (outside self-hosted Legacy ZDR) or HIPAA eligibility, and Microsoft Foundry's absence from the platform list.

## Sources

| Source | Content |
|---|---|
| [Managed Agents overview][overview] | Definition, beta header, core concepts, platform table, ZDR/HIPAA, research previews (read 2026-12-03) |
| [Launch post, 2026-04-08][launch] | Public beta, "composable APIs", Claude Code and claude-api skill (read 2026-12-03) |
| [Environments][environments] | Fresh Linux container per session, network default (read 2026-12-03) |
| [Tools][tools] | `agent_toolset_20260401`, custom tools, Bedrock gaps (read 2026-12-03) |
| [Multi-agent orchestration][multiagent] | `multiagent` block, limits, advisor placement (read 2026-12-03) |
| [MCP connector][mcp], [Skills][skills], [Events and streaming][events] | Feature pages (read 2026-12-03) |
| [Self-hosted sandboxes][sh-sandbox] | Sandboxes on your infrastructure, service run by Anthropic (read 2026-12-29) |
| [Self-hosted Managed Agents][self-hosted] | You host the service and the sandboxes (read 2026-12-29) |
| [Reference][reference] | Rate limits, supported MCP server types (read 2026-12-03) |
| [Pricing][pricing] | Session-runtime fee (read 2026-12-03) |
| [Docs llms.txt][llms-txt] | Endpoint list (read 2026-12-03) |

[overview]: https://platform.claude.com/docs/en/managed-agents/overview
[ma-product]: https://claude.com/platform/claude-managed-agents
[launch]: https://claude.com/resources/articles/claude-managed-agents
[environments]: https://platform.claude.com/docs/en/managed-agents/environments
[tools]: https://platform.claude.com/docs/en/managed-agents/tools
[multiagent]: https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration
[mcp]: https://platform.claude.com/docs/en/managed-agents/mcp-connector
[skills]: https://platform.claude.com/docs/en/managed-agents/skills
[events]: https://platform.claude.com/docs/en/managed-agents/events-and-streaming
[self-hosted]: https://platform.claude.com/docs/en/managed-agents/self-hosted
[sh-sandbox]: https://platform.claude.com/docs/en/managed-agents/self-hosted-sandboxes
[reference]: https://platform.claude.com/docs/en/managed-agents/reference
[pricing]: https://platform.claude.com/docs/en/about-claude/pricing
[llms-txt]: https://platform.claude.com/docs/en/llms.txt
