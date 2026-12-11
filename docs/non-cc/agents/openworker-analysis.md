---
title: OpenWorker Analysis
source: https://github.com/andrewyng/openworker
purpose: Analysis of OpenWorker, a local-first desktop AI coworker with tiered approvals and an OpenShell sandbox, and its Harness SDK for building agentic apps.
created: 2026-12-07
updated: 2026-12-11
status: assess
---

**Details:** Open source (MIT; the `LICENSE` file reads "Copyright (c) 2024 Andrew Ng"), repo
`andrewyng/openworker`, 21,655 stars, created 2026-07-20, eight app and SDK releases from v0.1.4 (2026-07-22) to
v0.3.1 (2026-10-05) plus a `skills-v0.1.0-beta.2` prerelease (2026-11-07), pushed 2026-12-07 (`gh api`, read 2026-12-07). All facts below are from the
[README][ow-readme] unless marked.

## What It Is

OpenWorker has two parts:

- **Desktop App** (open beta): an AI coworker that runs on the user's machine. It researches and
  writes from local files, reviews code and security findings, works across connected apps (GitHub,
  Slack, email, calendars; more through Model Context Protocol (MCP) servers), takes tasks mentioned in Slack and runs scheduled jobs
  with transcripts. Downloads exist for macOS on Apple Silicon (signed and notarised) and Windows x64
  (not yet code-signed).
- **Harness SDK**: the agent loop, tool calls, approvals, streaming and durable sessions as a library,
  as a TypeScript package on npm (`@openworkerai/harness-sdk`) or an embeddable Rust engine. The
  README says sub-agents, teams, OpenShell sandboxing and observability can be added as an app grows.

The Desktop App's engine is a local Python server built on [aisuite][aisuite] (the same author's
unified provider library); the SDK uses a separate Rust engine.

**Models:** OpenAI, Anthropic, Google Gemini, OpenRouter and other providers with the user's own key,
or local models through Ollama, LM Studio, llama.cpp or vLLM.

## Governance Design

The README describes four tiers, all in the repo:

| Tier | What the README says it does |
|---|---|
| Hard floors | A set of dangerous and irreversible operations always goes to the human, in every mode, including full auto-approve |
| Earned autonomy | Actions need approval by default; one-off approvals can become standing rules, then config allowlists. In auto-approve mode a reviewer model passes routine actions and escalates the rest; repeated denials trip a circuit breaker that hands control back |
| Audit trail | Every tool call is stored with its approval provenance (auto-approved, user-approved or denied, with the reviewer's reasoning) |
| Sandbox | Commands and file tools can run in an [NVIDIA OpenShell](../infrastructure/nvidia-openshell-analysis.md) container per agent that holds only the session's folders and an allow list of network hosts; on macOS the built-in sandbox, on Windows a hidden local account |

The README says unattended runs never approve themselves: their requests wait in an inbox for a human. The README
itself hedges the reviewer tier: "Reviewer verdicts are judgments, not guarantees." Its headline claim
that "no prompt can talk it past a gate" is a design statement; the README cites no tests or
evaluations for it, and we have not tested it.

**Privacy:** the README calls the app local-first. The agent loop, conversations, connector tokens and
model keys stay in the app's local secret store; the one cloud piece is a small service that brokers
OAuth handshakes for connectors, and connectors also work with manually created credentials.

## DeepLearning.AI Course on the Harness SDK

DeepLearning.AI's short course *Agent Harness Engineering* (beginner level, about an hour: five
video lessons, one code example and a graded assignment) teaches the Harness SDK.
Its page names Andrew Ng and a co-builder of the SDK as teachers. The live page
(`www.deeplearning.ai/courses/agent-harness-engineering`) refuses every fetcher we have, so it was read
through a Wayback Machine capture we made on 2026-12-11 ([capture][dlai-capture]). That page:

- frames a harness as the code that calls a model in a loop and lets it pick the next tool call or
  action, and argues that agents differ mostly in instructions and tools (a coding agent and a
  customer-support agent are the examples);
- builds one running example, an agent that sorts a Downloads folder into subfolders. Learners first
  build it with one prompt to a coding agent after installing the OpenWorker skill, then build it
  themselves in a guided "Practice Build";
- adds guardrails on both sides of a tool call: blocking reads of sensitive files, redacting API keys
  before the model sees them, and asking before confidential files move. We read this as a small-scale
  counterpart of the approval tiers above; the page doesn't make that link;
- adds memory that keeps a preference after asking once, and touches on other memory designs and
  context compaction.

We read the course description only, not the videos or the code example.

## Where It Fits

- Same niche as [Rowboat](rowboat-analysis.md) and [Apache Maka](apache-maka-analysis.md): a
  local-first coworker for knowledge work, not a coding agent. OpenWorker's difference is the tiered
  approval model and the sandbox, not a knowledge graph.
- The approval ladder is comparable to coding-agent permission modes; see the
  [permission-enforcement matrix](../../sdlc-lcm/agent-evaluation-metrics-landscape.md#permission-enforcement-matrix-across-coding-agents).
- Claude Code appears only as one of the coding agents its app-building skill supports for building
  apps on the SDK; the README documents no Claude Code plugin or integration of the product itself.

## Adoption Decision

| Dimension | Assessment |
|---|---|
| **Use case** | Desktop knowledge work and security review; SDK for teams building their own agent apps |
| **Maturity** | Open beta; 21,655 stars (2026-12-07); last app release v0.3.1 (2026-10-05); default branch pushed 2026-12-07 |
| **License** | MIT |
| **Platforms** | macOS (Apple Silicon), Windows x64; from source with Python 3.10+, Node 20+, Rust |
| **Risks** | Beta; the Windows build is unsigned; governance claims are the project's own; the README warns that feature PRs outside its internal plan may be declined |

## Sources

| Source | Content |
|---|---|
| [OpenWorker README][ow-readme] | Desktop App, Harness SDK, governance tiers, models, privacy, layout (read 2026-12-07) |
| [OpenWorker repo][ow-repo] | `LICENSE` (MIT), stars, releases via `gh api` (read 2026-12-07) |
| [aisuite][aisuite] | The provider library the Desktop App's engine is built on |
| [DeepLearning.AI course page, Wayback capture][dlai-capture] | Course outline, format and teachers; captured and read 2026-12-11 because the live page returns 403 to every fetcher |

[ow-readme]: https://github.com/andrewyng/openworker/blob/main/README.md
[ow-repo]: https://github.com/andrewyng/openworker
[aisuite]: https://github.com/andrewyng/aisuite
[dlai-capture]: https://web.archive.org/web/20261211175428/https://www.deeplearning.ai/courses/agent-harness-engineering
