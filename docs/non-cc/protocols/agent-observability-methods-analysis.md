---
title: "Agent Observability Methods Analysis"
purpose: Technical analysis of 21 observability tools in seven categories (five tracing patterns, multi-agent, lightweight) for AI agent behavior.
created: 2025-08-24
updated: 2026-12-29
status: assess
---

## Executive Summary

This analysis examines the technical mechanisms 21 observability tools use to trace and observe AI agent behavior. They fall into seven categories: five tracing patterns (decorator-based instrumentation, proxy-based interception, OpenTelemetry standard implementation, native framework integration, specialized statistical approaches), emerging multi-agent observability, and lightweight development tools.

**Adoption statistic**: in [LangChain's State of Agent Engineering][lc-survey] survey (a public survey LangChain ran from 18 Nov to 2 Dec 2025, 1,340 responses, 63% of them in technology; a vendor's survey, not an industry-wide rate), about 89% of respondents said they had implemented observability for their agents and about a third (32%) named quality as a top barrier (read 2026-12-05). The survey says nothing about which tracing standard respondents use.

**OpenTelemetry**: the GenAI semantic conventions for agents have Development status and moved to their own repository; see [Status and hosting](#status-and-hosting).

**Key Developments**: Six tools added (Braintrust, Maxim AI, AgentOps, Datadog LLM Observability, Pydantic Logfire, otel-tui), six existing tools received major feature updates (Langfuse v2 APIs, MLflow TypeScript support, Arize Phoenix continuous releases, enhanced multi-agent observability across platforms).

**See**: [agent-frameworks-infrastructure-landscape.md](../frameworks/agent-frameworks-infrastructure-landscape.md)

## Key Features of the Analysis

1. **Detailed Technical Patterns**: Five tracing patterns plus multi-agent and lightweight-tool categories with specific implementation details
2. **Primary Source Citations**: All claims backed by official documentation, GitHub repositories, and technical sources
3. **Implementation Specifics**: Actual decorator names, API calls, configuration methods, and performance characteristics
4. **OpenTelemetry Standards**: Coverage of GenAI semantic conventions for agent applications and frameworks
5. **2026 Updates**: Recent feature releases and performance figures (unverified where marked)
6. **Research Methodology**: Transparent verification process and source validation

## Design Stance (Practitioner Talk): Instrument Before the Bug

The platform sections below catalogue tools; a practitioner talk ([ai-that-works ep. #64, 2026-07-07][aiw-obs]; practitioner talk, single-source, hosts build BAML and HumanLayer, so product-adjacent) argues for a stance on how to use them. Three points change what a team would do, each labelled by evidence:

- **Instrument before the bug exists.** Tracing helps in hindsight, after a user reports a failure you could not predict, so its usefulness is bounded by how much was tagged when the code shipped. When agents write most of the code, the hosts argue, instrumentation has to be automatic (every outbound call and every model input and output captured by default) because an agent will not reliably remember to add it. A rising error count may also reflect rising user expectations rather than a worse system (the hosts' interpretation, not measured).
- **Automatic redaction, not per-call judgment.** Redact headers, environment variables and keys in the pipeline so logging is not a choice made function by function. [OpenTelemetry's guidance on sensitive data][otel-sensitive] agrees on the direction: do not collect what might be sensitive, review what instrumentation libraries emit, and filter or redact in Collector processors (`attribute`, `filter`, `redaction`, `transform`); it also warns that hashing small, predictable values such as numeric IDs may not anonymize them.
- **Wide, typed events over flattened strings.** The talk claims OpenTelemetry forces complex values into JSON strings, which loses queryability and inflates payloads (the host's example was 100 bytes growing to about 800; unverified). Check this against the current specification before adopting the premise: the [OpenTelemetry common specification][otel-common] (read 2026-11-22) lists maps and arrays of `AnyValue` as allowed attribute values, with a default nesting depth limit of 64 and a documented performance-overhead caveat, so the constraint depends on the SDK, exporter and backend in use rather than on the standard alone. The durable point is the one the talk builds on it: typed traces let an agent write its own queries against production behavior, such as filtering by argument size and latency.

A further pattern from the talk, single-source: trace design, code and execution, then feed the execution trace back to the model and ask what the design missed.

## Technical Insights Documented

- **21 tools analyzed** across 7 categories (five tracing patterns, multi-agent, lightweight development tools)
- **Specific implementation mechanisms** rather than generic feature descriptions
- **Performance characteristics** (latency, scalability, storage backends) with updated benchmarks
- **Export capabilities** for offline analysis and graph construction
- **Integration complexity** assessment for each approach
- **OpenTelemetry** conventions support, from first-party sources
- **Multi-agent observability** patterns for distributed agent coordination

## Claude Code (First-Party OTel Integration)

Claude Code's own first-party OTel telemetry — span hierarchy, distributed-trace propagation, privacy-default gates, and metric cardinality controls — now lives in [CC-monitoring-telemetry-analysis.md](../../cc-native/configuration/CC-monitoring-telemetry-analysis.md). The OTel-native backends catalogued below can ingest CC's OTLP output directly (Logfire advertises a "zero-config" Claude Code path via its MCP server).

## OpenTelemetry GenAI Semantic Conventions

The OpenTelemetry community maintains semantic conventions for generative AI and agent telemetry, a vendor-neutral naming scheme for spans, metrics and events. The agent conventions came out of a 2025 effort described in the [OpenTelemetry blog][otel-blog] (dated 2025-03-06 in the post's [front matter][otel-blog-src], authors from IBM and Google; the rendered page shows no date; read 2026-12-29): the initial agent convention was based on Google's AI agent [white paper][kaggle-agents], and the blog named IBM Bee Stack, IBM wxFlow, CrewAI, AutoGen, LangGraph and others as targets of a framework-conventions effort. Those are the 2025 stated targets, not a current status.

### Status and hosting

- **Status**: every GenAI convention page read carries Status: Development (README, agent spans, invoke agent, execute tool, MCP, Agent2Agent Protocol (A2A); read 2026-12-05). OpenTelemetry's [status levels][otel-status] run from Development through Alpha, Beta and Release Candidate to Stable.
- **Hosting**: the conventions moved out of the core `semantic-conventions` repo into [`semantic-conventions-genai`][semconv-genai] (the old pages in the core repo now hold only a moved notice). Its first standalone release, v0.1.0 (2026-11-21), lists changes since core v1.41.0, the last core release before the move, and depends on core v1.45.0. v0.1.0 has breaking changes, for example the workflow span was merged into the internal invoke-agent span.
- **Agent spans**: the conventions define spans for creating an agent ([create agent][otel-create-agent]), invoking one (a [client span][otel-client-agent] for remote agents, an [internal span][otel-agent-spans] for in-process agents), [planning][otel-plan] and [executing a tool][otel-tool]. A change of 2026-12-16 replaced the former combined agent-spans page with one page per operation ([change][otel-split]). Both invoke-agent spans are named `{gen_ai.operation.name} {gen_ai.agent.name}` when the agent name is known, else `{gen_ai.operation.name}`. The operation is `invoke_agent`; the in-process span uses `invoke_workflow` instead when the application, not the model, defines the control flow. MCP and A2A have their own convention pages.
- **Open work**: the umbrella issue [#2664][otel-2664] on agentic-systems conventions is open (read 2026-12-05).

**Primary Sources**:

- [OpenTelemetry AI Agent Observability Blog][otel-blog]
- [OpenTelemetry GenAI semantic conventions, index page][otel-genai-index]
- [GenAI Semantic Conventions Issue #2664][otel-2664]

## Who emits OpenTelemetry for agents

What each agent product or framework documents emitting, as read in its own docs on 2026-12-05. Products absent from this table were not checked or the page read did not cover them; absence here is not a claim that they lack OpenTelemetry.

| Product | Emits | Conventions | Status | Source |
|---|---|---|---|---|
| Claude Code | spans, metrics, logs | own `claude_code.*` spans, a few `gen_ai.*` attributes | traces beta, off by default | [docs][cc-monitor]; [our analysis](../../cc-native/configuration/CC-monitoring-telemetry-analysis.md#span-hierarchy-beta-traces) |
| Codex CLI | logs, metrics (the page configures log and metric exporters; it names traces only where its auth-header helper lists OTLP/HTTP logs, traces and metrics) | not stated on the page | export opt-in via `[otel]` | [docs][codex-otel] |
| Gemini CLI | logs, metrics, traces | own `gemini_cli.*`; two `gen_ai.client.*` metrics follow the GenAI conventions; span attributes use `gen_ai.*`, detailed trace attributes off by default (`telemetry.traces`) | documented | [docs][gemini-otel] |
| Pydantic AI | spans per run, model request and tool call; histogram metrics | GenAI conventions 1.37.0 (docs call them experimental) | documented | [docs][pai-logfire] |
| LangChain, LangGraph | spans, via LangSmith's OTel switch | LangSmith attribute mapping incl. GenAI attributes | documented | [docs][ls-otel] |
| Strands Agents | traces; metrics on a separate page | GenAI conventions; opt-in variable for the latest | documented | [docs][strands-traces] |
| Microsoft Agent Framework | traces, logs, metrics | GenAI conventions (`invoke_agent`, `chat`, `execute_tool` spans) | documented (page updated 2026-12-18, read 2026-12-29); in Python, trace context goes to MCP servers in `params._meta` of `tools/call` (W3C format by default), not to hosted MCP tools | [docs][maf-obs] |
| Google ADK | traces over OTLP in the Kotlin quick start; page also lists logs and metrics | none named on the page | documented | [docs][adk-obs] |
| LiteLLM proxy | operational spans; opt-in metrics and events | default spans are infrastructure spans; opt-in variable switches to the latest GenAI conventions | documented | [docs][litellm-otel] |
| MCP | convention page only (not a product) | own page in the GenAI conventions repo | Development | [spec page][otel-mcp] |

Checked and left out: GitHub Copilot (the Copilot CLI docs page read had no OpenTelemetry text), CrewAI (its observability overview names OpenLIT as OTel-native, no own export documented there).

## OpenTelemetry Complements and Alternatives

**Complements built on OpenTelemetry** (they add instrumentation or conventions on top of it; stars and push dates from `gh api`, licence from each LICENSE file, read 2026-12-05):

| Project | What it adds | Licence | Stars | Last push |
|---|---|---|---|---|
| [OpenInference][oi-repo] | its own semantic conventions and instrumentors on OTel (used by [Phoenix](#arize-phoenix)) | Apache-2.0 | 1,353 | 2026-12-05 |
| [OpenLLMetry][ollm-repo] | extensions on OTel; README says its conventions are now part of OpenTelemetry | Apache-2.0 | 7,568 | 2026-12-02 |
| [OpenLIT][olit-repo] | platform that exports OTel traces and metrics over OTLP | Apache-2.0 | 3,134 | 2026-12-04 |
| [opentelemetry-python-contrib][otel-contrib] | hosts OpenTelemetry's own `instrumentation-genai` packages | Apache-2.0 | 1,133 | 2026-12-04 |

**True alternatives** (capture without OTel as the base; of the three, only LangSmith documents an OTel bridge on the pages read):

- **Vendor SDK tracing, OpenAI Agents SDK**: traces go in batches to the OpenAI backend by default; `add_trace_processor()` adds and `set_trace_processors()` replaces processors. The [tracing page][oai-tracing] lists many third-party processors (for example Datadog, Pydantic Logfire, Langfuse) and does not mention OpenTelemetry. See [openai-agents-sdk-analysis.md](../frameworks/openai-agents-sdk-analysis.md).
- **Vendor SDK tracing, [LangSmith](#langsmith)**: own `@traceable` SDK; also ingests OTLP and can export from LangChain or LangGraph ([docs][ls-otel]).
- **Proxy capture, [Helicone](#helicone)**: change the base URL to its gateway; no app instrumentation. The gateway page read does not mention OpenTelemetry. For gateways generally see [llm-routers-gateways-landscape.md](../infrastructure/llm-routers-gateways-landscape.md).

**History and propagation**: OpenTelemetry is a CNCF project formed by merging OpenTracing and OpenCensus ([OpenTelemetry docs][otel-what]); cross-service trace propagation uses the W3C Trace Context `traceparent` header, a W3C Recommendation (2021-11-23 edition, [W3C][w3c-tc]).

**Hosted backends that ingest agent OpenTelemetry** (added 2026-12-29; outside the 21-tool comparison below; vendor-stated, not tested here):

- **Grafana Cloud Agent Observability**: captures LLM generations, tool calls, workflow steps, token usage and cost ([docs][grafana-agent-obs]). The [get-started page][grafana-agent-start] lists four ingest paths: Grafana's own SDKs, OpenTelemetry, traces of Claude Platform Messages API requests without an SDK, and sessions from supported coding agents. OpenTelemetry ingest is in public preview ([what's new][grafana-otel-new], dated 2026-10-19 in its URL). Status: public preview announced 2026-04-21 as AI Observability; an update note on the [launch post][grafana-blog] says it became generally available on 2026-07-30 and was renamed Agent Observability. The pages read do not name the GenAI semantic conventions (all read 2026-12-29).
- **Google Cloud Application Monitoring**: the [agent observability page][gcp-agent-obs] (no date on the page, read 2026-12-29) says Application Monitoring provides both agent and application observability. Aggregation uses labels and events that follow the GenAI semantic conventions, and metrics such as model-call count and token usage are derived from trace data. It recommends the Agent Development Kit, whose telemetry it calls consistent with those conventions; the ADK row above cites an ADK page that names no convention. The page names no pricing.

**The `agent-observability` GitHub topic** lists 754 repositories (`gh api` search, read 2026-12-29). Owners tag themselves, so it mixes tracing platforms, control planes and traffic inspectors, and Langfuse's repository does not carry the tag (its topics via `gh api`; [topic page][gh-topic-obs]). Use it to find candidates, not as a complete list; stars are not adoption evidence.

## Correlating Agent Telemetry with IT and Network Logging

Agent observability reuses established logging practice; it does not replace it. A run is a trace, a step is a span, a message or decision is a log record, and tokens and latency are metrics, all carried by signals that IT operations already collect (our mapping, in line with the GenAI conventions under [Status and hosting](#status-and-hosting)). Four things matter more for agents than the older standards spell out (our reading):

- **Model and tool spans**: named operations such as `invoke_agent` and `execute_tool`, not just HTTP calls.
- **Prompt and response content**: free text that may hold personal or confidential data, so more sensitive than a classic log line.
- **Tokens and cost**: usage counts per model call.
- **Multi-agent handoffs and delegation**: which agent acted, and on whose authority.

Much of the rest maps onto old practice: severities, timestamps, host and process identity, trace IDs, retention, access control and audit content. The table shows where each established practice meets agent telemetry. "Stated" means the standard or convention says it; "inference" means the mapping is ours and no source read states it.

Two outside framings point the same way. An IBM [explainer][ibm-agent-obs] groups agent telemetry as MELT (metrics, events, logs, traces), the classic observability split, and names OpenTelemetry as the collection framework (no date on the page, read 2026-12-29). The AgentOps taxonomy paper ([arXiv 2411.05285][arxiv-agentops], Data61 CSIRO, v2 of 2024-11-30) proposes span types for agent, reasoning, planning, workflow, task, tool, evaluation, guardrail and LLM steps under one trace, and ties guardrail tracing to auditing; the authors state that the taxonomy has not yet been validated in case studies or a prototype.

| Established practice | What it records | Agent-telemetry counterpart | How they connect | Status/evidence |
|---|---|---|---|---|
| Syslog ([RFC 5424][rfc5424]) | One message per event: priority (facility x 8 + severity, severities 0-7), timestamp, hostname, app name, process ID, message ID, structured data, free text | An agent event as an OpenTelemetry log record with a severity | The OpenTelemetry [log data model][otel-logs-dm] names syslog as a system format it must be able to represent. Its [appendix][otel-logs-appendix] gives an example mapping (HOSTNAME to `host.name`, APP-NAME to `syslog.identifier`, MSG to Body, severities to `SeverityNumber`); the appendix says of itself that it is not a spec | Stated: data model Stable, appendix mapping non-normative (read 2026-12-29). Inference: that agent events should flow through a syslog pipeline |
| W3C Trace Context ([Recommendation][w3c-tc]) | `traceparent`: version, trace ID, parent ID, flags; `tracestate` for vendor data | One trace ID across the model call, the MCP tool call and the downstream service | The [MCP convention][otel-mcp] says instrumentations SHOULD inject `traceparent`, `tracestate` and `baggage`, unprefixed, into the MCP request `params._meta`, and servers SHOULD by default use the extracted context as parent | Stated: MCP convention at Development (read 2026-12-29) |
| OpenTelemetry [log data model][otel-logs-dm] | Timestamp, severity, body, resource, attributes, plus optional `TraceId`, `SpanId` and `TraceFlags` as W3C defines them | Agent log records and events that carry the ID of the span they belong to | A log line from any system that carries the same trace ID joins the agent's trace in the backend | Stated: fields and Stable status (read 2026-12-29). Inference: the join across agent and infrastructure logs |
| NetFlow and IPFIX ([RFC 7011][rfc7011]) | Flows: sets of packets seen at an observation point that share properties, exported by templates to a collector | Network egress of an agent's tool calls | IPFIX has no notion of an agent or a tool, so attribution needs correlation by time window plus address and port, or one process or container per tool. Flow records can show traffic that the agent's own instrumentation did not report | Inference (the RFC predates agents and says nothing about them) |
| Log management and SIEM ([NIST SP 800-92][sp800-92]) | Enterprise practice for log infrastructure and processes; the [Rev. 1 draft][sp800-92r1] covers generating, transmitting, storing, accessing and disposing of log data | Agent traces and logs as one more log source | Same retention, access and disposal rules as other logs; prompt content raises the sensitivity class | Inference. SP 800-92 is final (September 2006); Rev. 1 is an initial public draft of 2023-10-11 with no later version on its page (read 2026-12-29) |
| Audit records ([NIST SP 800-53 Rev. 5][sp800-53], AU family, read in the [OSCAL catalog][sp800-53-oscal] 5.2.0) | AU-2 selects event types to log; AU-3 sets record content (event type, time, place, source, outcome, identities involved); AU-12 generates the records; AU-9 protects them from unauthorized change and deletion | One record per agent action: operation and tool, time, host, agent and user identity, outcome | A tool-call span holds most AU-3 fields, but arguments and results are opt-in on the [execute-tool span][otel-tool-span], and a sampled trace is not a complete audit trail | Inference (the controls do not mention AI agents). AU-10 covers a "process acting on behalf of an individual" |
| OCSF ([`ai_operation` profile][ocsf-ai-profile]) | Vendor-neutral security event schema; the profile adds `ai_agent`, `ai_model`, `ai_capability`, `ai_status`, `delegation` and `message_context` | The SIEM-side record of who (agent, model) did what (tool, resource or prompt) under which authority | Emit or map agent actions as OCSF events with the profile; the [`trace` profile][ocsf-trace-profile] holds trace IDs and span relationships | Stated: profile added in 1.8.0, `ai_agent` and `delegation` in 1.9.0, `ai_capability` and `ai_status` in 1.10.0 ([changelog][ocsf-changelog], read 2026-12-29). Inference: joining OCSF events to OpenTelemetry traces (the trace profile does not name OpenTelemetry) |

Two naming traps: the OCSF `agent` object means a security sensor such as EDR or DLP, and AI agents are `ai_agent` ([changelog][ocsf-changelog], 1.9.0). And the W3C fields are for correlation only: the [Recommendation][w3c-tc] says vendors must not use them for personally identifiable or otherwise sensitive information, and warns that trusting a caller's sampled flag can be abused to inflate tracing load and cost.

### Practical approaches

- **Propagate `traceparent` through MCP `params._meta`**, so client and server spans form one trace. Backed by the [MCP convention][otel-mcp] (SHOULD, Development); HTTP headers alone do not cover individual MCP messages. Microsoft Agent Framework documents this for Python ([docs][maf-obs]), and Langfuse's [agent observability guide][lf-agent-obs] links MCP client and server traces through the `_meta` field the same way (read 2026-12-29).
- **Send agent spans and logs over OTLP to the collector that already takes infrastructure logs**, so one trace ID joins both. Our suggestion; the join rests on the `TraceId` field of the [log data model][otel-logs-dm]. For what each product emits see [Who emits OpenTelemetry for agents](#who-emits-opentelemetry-for-agents).
- **Keep content capture off, and route prompts and responses to a restricted store when it is on.** The default is backed by the [GenAI conventions][otel-genai-index] (see caveats below); the separate store is our suggestion. Redaction in the collector is covered under [Design Stance](#design-stance-practitioner-talk-instrument-before-the-bug).
- **Map each agent tool call to an audit event** with the AU-3 fields, written where the agent cannot change or delete it (AU-9). Our suggestion, built on [SP 800-53][sp800-53]; use the OCSF [`ai_operation` profile][ocsf-ai-profile] if the SIEM takes OCSF.
- **Correlate agent egress with flow records** as an independent check on what a tool contacted. Our suggestion; [RFC 7011][rfc7011] notes that flow data can itself be personal data and needs protection.
- **Sample traces, never audit records.** Our suggestion: if traces are sampled, write the audit event separately and unsampled.

### Status caveats

- **GenAI conventions are at Development status**: the conventions README, the MCP page and the execute-tool span page each say so (read 2026-12-29). Names and attributes can still change; see [Status and hosting](#status-and-hosting) and OpenTelemetry's [status levels][otel-status].
- **Content capture is opt-in.** For model instructions, user messages and model outputs the [conventions][otel-genai-index] say instrumentations "SHOULD NOT capture them by default, but SHOULD provide an option for users to opt in". The environment variable is `OTEL_INSTRUMENTATION_GENAI_CAPTURE_CONTENT`, default `NO_CONTENT` (read 2026-12-29). Tool-call arguments and results are Opt-In attributes on the [execute-tool span][otel-tool-span]. A trace from instrumentation that keeps this default therefore shows that a tool ran, not what it was given or returned.
- **The SIEM side can hold content too**: OCSF `message_context` gained `prompt_text` and `response_text` in 1.9.0 ([changelog][ocsf-changelog], read 2026-12-29), so the same access rules apply there.

## Technical Patterns Overview

### Pattern Distribution

- **Decorator-Based Instrumentation**: 7 of 21 tools - AgentNeo, Comet Opik, MLflow, Langfuse, W&B Weave, Braintrust, AgentOps
- **OpenTelemetry Standard**: 5 - Arize Phoenix, LangWatch, Uptrace, Langtrace, Datadog Agent Observability (formerly LLM Observability)
- **Proxy-Based Interception**: 1 - Helicone
- **Native Framework Integration**: 2 - LangSmith, Pydantic Logfire
- **Specialized Approaches**: 3 - Neptune.ai, Evidently AI, Maxim AI (Neptune's hosted service shut down on 2026-03-05; see its status note)
- **Multi-Agent Observability**: 1 - Superlog
- **Lightweight Development Tools**: 2 - otel-tui, AgentCanvas

**Note**: Counts are tool sections in this document (21 in total); a tool appears under one pattern only. Pydantic Logfire is notable as the first-party observability solution for PydanticAI, the framework used by this project.

## Detailed Technical Analysis

### 1. Decorator-Based Instrumentation Pattern

This pattern uses Python decorators to intercept function calls and capture execution context without modifying application code.

#### AgentNeo

**Technical Mechanism**: Python decorator instrumentation with three specialized decorator types

- `@tracer.trace_llm()` - Captures LLM interactions
- `@tracer.trace_tool()` - Monitors tool usage
- `@tracer.trace_agent()` - Tracks agent state transitions

**Data Storage**: SQLite databases and JSON log files  
**Implementation**: Function call interception with automatic context capture

**Primary Sources**:

- [AgentNeo GitHub Repository](https://github.com/raga-ai-hub/RagaAI-Catalyst) (the former `raga-ai-hub/agentneo` repo now redirects to RagaAI Catalyst, read 2026-12-07)
- [RagaAI Documentation](https://docs.raga.ai/agentneo)
- [AgentNeo v1.0 Technical Overview](https://medium.com/@asif_rehan/agentneo-v1-0-open-source-monitoring-for-multi-agent-systems-7d2071ddb9e0)

#### Comet Opik

**Technical Mechanism**: SDK-based instrumentation using `@track` decorators

- Creates OpenTelemetry-compatible spans with automatic hierarchical nesting
- Context managers capture input parameters, outputs, execution time, and errors
- Real-time tracking support via `OPIK_LOG_START_TRACE_SPAN=True`

**Implementation**: Automatic detection of nested function calls for parent-child span relationships

**2025-2026 Updates**:

- **Benchmarking**: LLM application benchmarking capabilities for systematic performance evaluation
- **Prompt Optimization**: Four types of prompt packages for comprehensive prompt engineering workflows
- **Guardrails**: Built-in guardrails for screening inputs/outputs enabling faster LLM application deployment with safety controls
- **Standards Support**: OTEL and OpenInference to unify observability stack across various services
- **License**: Apache 2.0 for open-source accessibility

**Primary Sources**:

- [Comet Opik GitHub Repository](https://github.com/comet-ml/opik)
- [Comet Opik Tracing Documentation](https://www.comet.com/docs/opik/tracing/advanced/export-data)
- [Best AI Observability Tools 2025](https://www.firecrawl.dev/blog/best-llm-observability-tools)

#### MLflow

**Technical Mechanism**: `@mlflow.trace()` decorators with span type specification

- Span type specification: `SpanType.AGENT`
- Native auto-logging: `mlflow.openai.autolog()`, `mlflow.autogen.autolog()`
- Thread-safe asynchronous logging in background threads

**Performance**: Zero performance impact through background processing
**Export**: OpenTelemetry export capabilities

**2026 Updates**:

- **TypeScript Support**: auto-tracing for TypeScript agent frameworks, listed as LangChain, LangGraph, Vercel AI SDK, Mastra, VoltAgent, Claude Agent SDK, Cloudflare Agents and Flue ([integrations][mlflow-integrations], read 2026-12-07)
- **Chat Sessions Tab**: Dedicated view for organizing and analyzing related traces at session level for conversational workflows
- **OpenTelemetry Metrics**: Exports span-level statistics as OpenTelemetry metrics for enhanced monitoring capabilities
- **Integration**: 40+ LLM and agent libraries and frameworks, including OpenAI, LangChain, LlamaIndex, DSPy and Pydantic AI ([integrations][mlflow-integrations], read 2026-12-07)
- **Open Source**: 100% FREE with no SaaS costs, providing cost-effective observability for GenAI stack

**Primary Sources**:

- [MLflow GitHub Repository](https://github.com/mlflow/mlflow)
- [MLflow LLM Tracing Documentation](https://mlflow.org/docs/latest/genai/tracing/)
- [MLflow Tracing (v2.19.0)](https://www.mlflow.org/docs/2.19.0/llms/tracing/index.html)

#### Langfuse

**Technical Mechanism**: OpenTelemetry-based SDK v3 with `@observe()` decorators

- Automatic context setting and span nesting
- Python contextvars for async-safe execution context
- Batched API calls for performance optimization

**Architecture**: Hierarchical structure: TRACE → SPAN → GENERATION → EVENT

**2025-2026 Updates**:

- **January 2026**: Inline comments on traces/observations with text selection anchoring for collaborative debugging
- **December 2025**: Tool usage filtering, table columns, and dashboard widgets for comprehensive tool analysis
- **December 2025**: High-performance v2 APIs with cursor-based pagination, selective field retrieval, optimized data architecture
- **December 2025**: Dataset item versioning and OpenAI GPT-5.2 support
- **Performance**: 15% overhead (unverified; moderate trade-off between observability features and performance impact)

**Primary Sources**:

- [Langfuse GitHub Repository](https://github.com/langfuse/langfuse)
- [Langfuse Changelog](https://langfuse.com/changelog)
- [Langfuse Tracing Documentation](https://langfuse.com/docs/observability/overview)
- [Langfuse Export to Blob Storage](https://langfuse.com/docs/api-and-data-platform/features/export-to-blob-storage)

#### Weights & Biases (Weave)

**Status (read 2026-12-07)**: the [Weave docs][weave-docs] now sit on CoreWeave's docs site and name CoreWeave Agent Lens "the successor to Weights & Biases Weave" for agent tracing. The [quickstart][weave-quickstart] still documents `weave.init()`, `@weave.op()` and automatic tracking of OpenAI, Anthropic and other LLM libraries.

**Technical Mechanism**: `weave.init()` with automatic library tracking

- Monkey patching for automatic library support (openai, anthropic, cohere, mistral)
- `@weave.op()` decorators create hierarchical call/trace structures
- Similar to OpenTelemetry spans with automatic metadata logging

**Metadata**: Automatic token usage, cost, and latency tracking

**Primary Sources**:

- [Weights & Biases Weave](https://wandb.ai/site/traces/)
- [W&B Weave Documentation][weave-docs]

#### Braintrust

**Technical Mechanism**: Full-stack observability with comprehensive LLM call and tool invocation logging

- Logs every call to an LLM including tool calls in agent workflows
- Blurs lines between monitoring and development for integrated workflow
- Designed to help teams fix issues with complete execution visibility

**Architecture**: Combines evaluation, experimentation, and observability in unified platform

**Primary Sources**:

- [Braintrust Articles](https://www.braintrust.dev/articles/infrastructure-behind-ai-development)
- [Braintrust Observability Integration](https://ai-sdk.dev/providers/observability/braintrust)
- [CrewAI Braintrust Integration](https://docs.crewai.com/en/observability/braintrust)

#### AgentOps

**Technical Mechanism**: Lightweight SDK-based monitoring with minimal performance overhead

- Session replay capabilities for post-execution analysis
- Cost tracking. The agentops.ai homepage lists "LLM Cost Tracking (400+ LLMs)" and says saved completions can fine-tune specialized LLMs "up to 25x cheaper", with no method or baseline; neither figure is in the GitHub README or the docs pages [Introduction](https://docs.agentops.ai/v2/introduction) and [Tracking LLM calls](https://docs.agentops.ai/v2/usage/tracking-llm-calls) (all read 2026-12-07), so both are vendor marketing claims
- Agent-to-agent communication tracking for multi-agent coordination quality
- Resource usage monitoring and behavioral deviation detection

**Performance**: 12% overhead (unverified; moderate trade-off between features and performance)
**Framework Support**: the [docs introduction](https://docs.agentops.ai/v2/introduction) lists 10 agent frameworks and 8 LLM providers (read 2026-12-07)

**Primary Sources**:

- [AgentOps Learning Path](https://www.analyticsvidhya.com/blog/2025/12/agentops-learning-path/)
- [AgentOps Observability Comparison](https://research.aimultiple.com/agentic-monitoring/)

### 2. Proxy-Based Interception Pattern

This pattern routes requests through proxy servers to automatically capture all interactions without code modification.

#### Helicone

**Technical Mechanism**: Proxy-based middleware architecture using Cloudflare Workers

- Routes requests through the gateway base URL `https://gateway.helicone.ai`; the docs list `oai.helicone.ai` only as OpenAI's dedicated domain ([gateway docs][helicone-gw], read 2026-12-07)
- Automatically captures all requests/responses, metadata, latency, and tokens
- No code changes required beyond URL modification

**Performance**: <80ms latency overhead  
**Scale**: ClickHouse/Kafka backend processing 2+ billion interactions  
**Architecture**: Global distribution via Cloudflare Workers

**Primary Sources**:

- [Helicone GitHub Repository](https://github.com/Helicone/helicone)
- [Helicone Self-Deploy Documentation](https://docs.helicone.ai/getting-started/self-deploy-docker)

### 3. OpenTelemetry Standard Implementation Pattern

This pattern leverages the OpenTelemetry standard for vendor-neutral observability.

#### Arize Phoenix

**Technical Mechanism**: OpenTelemetry Trace API with OTLP (OpenTelemetry Protocol) ingestion

- BatchSpanProcessor for production environments
- SimpleSpanProcessor for development environments
- Automatic framework detection (LlamaIndex, LangChain, DSPy)

**Standards**: OpenInference conventions complementary to OpenTelemetry

**2025-2026 Updates**:

- **Continuous Releases**: latest release `arize-phoenix-v22.1.0`, published 2026-11-26 ([releases](https://github.com/Arize-ai/phoenix/releases), read 2026-12-07)
- **OpenInference in other tools**: Comet Opik documents reading OpenInference conventions ([Opik docs][opik-otel]) and LangSmith documents an OpenInference attribute mapping when ingesting OTLP ([LangSmith docs][ls-otel]), both read 2026-12-05
- **Enhanced Features**: Evaluation, versioned datasets, experiments tracking, playground for prompt optimization, prompt management with version control
- **Framework Support**: Framework-agnostic with extensive support for LlamaIndex, LangChain, Haystack, DSPy, smolagents, and LLM providers (OpenAI, Bedrock, MistralAI, VertexAI)

**Primary Sources**:

- [Arize Phoenix GitHub](https://github.com/Arize-ai/phoenix)
- [Phoenix Releases](https://github.com/Arize-ai/phoenix/releases)
- [Phoenix Documentation](https://arize.com/docs/phoenix)
- [Phoenix Tracing Documentation](https://docs.arize.com/phoenix/tracing/how-to-tracing/importing-and-exporting-traces/extract-data-from-spans)

#### LangWatch

**Technical Mechanism**: OpenTelemetry standard collection

- Automatic framework detection
- Conversation tracking and structured metadata extraction
- Agent interaction analysis capabilities

**Integration**: Docker Compose deployment with REST API access

**Primary Sources**:

- [LangWatch GitHub Repository](https://github.com/langwatch/langwatch)
- [LangWatch API Documentation](https://langwatch.ai/docs/api-reference)

#### Uptrace

**Technical Mechanism**: Standard OpenTelemetry protocol collection

- Automatic service discovery
- Distributed tracing correlation
- Real-time metrics aggregation through vendor-neutral instrumentation

**Architecture**: Docker-based deployment with comprehensive language support

**Primary Sources**:

- [Uptrace GitHub Repository](https://github.com/uptrace/uptrace)
- [Uptrace OpenTelemetry Integration](https://uptrace.dev/opentelemetry/distributed-tracing)

#### Langtrace

**Technical Mechanism**: Standard OpenTelemetry instrumentation

- Automatic trace correlation
- Span attributes for LLM metadata
- ClickHouse-powered analytics for complex queries across distributed traces

**Backend**: ClickHouse database for analytical capabilities

**Primary Sources**:

- [Langtrace (Scale3-Labs)](https://github.com/Scale3-Labs/langtrace)
- [Langtrace Local Setup Documentation](https://docs.langtrace.ai/hosting/using_local_setup)

#### Datadog Agent Observability (formerly LLM Observability)

**Technical Mechanism**: Enterprise-grade OpenTelemetry implementation with native GenAI semantic conventions support

- Native support for OpenTelemetry GenAI Semantic Conventions at OTel semantic-conventions version 1.37 and up, announced in a [Datadog blog][dd-blog] dated 2025-12-01 (the version number is the OTel conventions version, not a Datadog product version)
- Monitors agentic systems with structured LLM experiments
- Evaluates usage patterns and impact of both custom and third-party agents
- Part of comprehensive Datadog observability platform integrating with infrastructure monitoring
- **New name, billed per LLM span** (read 2026-12-29): the [product page][dd-agent-obs] calls the product Agent Observability and the old LLM Observability URL shows that name; the page states no rename, so "formerly" in the heading is our reading. Free up to 40K LLM spans a month; Pro from $160 a month including 100K LLM spans, then on demand. Only LLM spans are billed; tool, workflow, agent, embedding and retrieval spans are not. Custom frameworks and other languages can send data through OpenTelemetry or an HTTP API. Vendor pricing, not tested here

**Architecture**: Enterprise platform with unified infrastructure and application monitoring
**Standards Compliance**: Native GenAI semantic conventions support (OTel conventions v1.37+). Ingestion paths documented in the blog: OTLP exporter direct to Datadog, the Datadog Agent with OTLP ingest, or an OpenTelemetry Collector (read 2026-12-05)

**Primary Sources**:

- [Datadog Agent Observability][dd-agent-obs]
- [Datadog OTel GenAI Semantic Conventions Blog](https://www.datadoghq.com/blog/llm-otel-semantic-convention/)
- [Datadog Agentic AI Monitoring](https://www.apmdigest.com/datadog-introduces-new-capabilities-monitor-agentic-ai)

### 4. Native Framework Integration Pattern

This pattern provides deep integration with specific frameworks or ecosystems.

#### LangSmith

**Technical Mechanism**: Callback handler system

- Sends traces to distributed collector via background threads
- Uses `@traceable` decorators and environment variables (`LANGSMITH_TRACING=true`)
- Framework wrappers: `wrap_openai()` for direct SDK integration

**Context Propagation**: Custom headers (`langsmith-trace`) for distributed tracing

**2025-2026 Updates**:

- **Performance**: virtually no measurable overhead (unverified; from a third-party comparison). The LangSmith docs pages [Observability](https://docs.langchain.com/langsmith/observability), [Observability concepts](https://docs.langchain.com/langsmith/observability-concepts) and [Trace with OpenTelemetry](https://docs.langchain.com/langsmith/trace-with-opentelemetry) and the `langsmith-sdk` README make no overhead claim (read 2026-12-07)
- **OpenTelemetry Support**: Supports OpenTelemetry (OTel) to unify observability stacks across services
- **LangSmith Engine**: a LangChain [explainer][lc-agent-obs] dated 2026-12-03 says Engine surfaces recurring issues in production traces and, with a connected GitHub or GitLab repository, can open pull or merge requests for the team to review (read 2026-12-29; vendor-stated, not tested here)
- **Production Grade**: Complete visibility into agent behavior with tracing, real-time monitoring, alerting, and high-level usage insights
- **Enterprise Adoption**: Proven enterprise deployment with production-grade reliability

**Primary Sources**:

- [LangSmith Observability](https://www.langchain.com/langsmith/observability)
- [LangSmith Data Export Documentation](https://docs.langchain.com/langsmith/data-export)

#### Pydantic Logfire

**Technical Mechanism**: First-party OpenTelemetry-based observability platform built by the Pydantic team

- `logfire.configure()` + `logfire.instrument_pydantic_ai()` for zero-config instrumentation
- `Agent.instrument_all()` for global PydanticAI agent instrumentation
- `InstrumentationSettings(tracer_provider=..., logger_provider=...)` for custom OTel providers
- Pydantic AI documents that its instrumentation follows version 1.37.0 of the GenAI conventions (default `version=5`; the docs call the conventions experimental; [Pydantic AI docs][pai-logfire], read 2026-12-05)
- Can route traces to any OTel backend via `logfire.configure(send_to_logfire=False)`

**PydanticAI Integration**: Native, first-party. Three instrumentation paths:

1. Logfire cloud: `logfire.configure()` + `logfire.instrument_pydantic_ai()`
2. Raw OpenTelemetry: `Agent.instrument_all()` with custom `TracerProvider`
3. Hybrid: Logfire SDK as OTel configurator pointing to alternative backend

**MAS Tracing**: Agent runs with parent-child span hierarchy, tool calls (inputs, outputs, duration), structured outputs, system prompts. Custom spans via `logfire.span()` for agent-to-agent communication.

**Deployment**:

- Cloud (free tier): `pip install logfire` — zero infrastructure
- Self-hosted: Enterprise plan required — Kubernetes (Helm chart), PostgreSQL (three databases), object storage, managed Redis and a Dex-supported identity provider (heavier than Opik; [overview](https://pydantic.dev/docs/logfire/deploy/self-hosted-deployment/overview/), read 2026-12-07)
- Local development: Cloud free tier or route to local OTel backend (Phoenix, otel-tui)

**License**: Proprietary SaaS (cloud), Enterprise license (self-hosted)

**Remote MCP server (read 2026-12-04).** The standalone [logfire-mcp repo][lf-mcp-repo] (stdio server, MIT, last release v0.9.0 on 2026-07-13) is retired in its README, which says the repository is archived and the stdio server is no longer updated in favour of a remote one (GitHub's archived flag was not set, read 2026-12-04). The [remote server docs][lf-mcp-docs] give regional endpoints (`logfire-us` and `logfire-eu` `.pydantic.dev/mcp`, or `<self-hosted instance>/mcp`), browser OAuth by default, or an API key with at least `project:read` as a Bearer token. Tool families listed: SQL query and schema, projects and auth context, dashboards (with version history), alerts and notification channels, exception issue tracking, managed variables (feature flags), a local-dev telemetry bootstrap, and agent feedback to Pydantic (Enterprise and self-hosted, where the organisation allows). Org admins can restrict every external MCP client to read-only tools.

**Coding-harness tracing.** A [Pydantic article][lf-harness] by Duncan McKinnon (2026-11-13) describes tracing coding harnesses (its cost chart covers Claude Code, Codex, Cursor and Copilot) into Logfire, then having an agent query those traces through the MCP server to build dashboards, mine repeated errors for skills and run harness or model experiments. It reports roughly $132 for one example pipeline (review-fix $43.30, review $36.80); these are the vendor's own figures from one example run, not a benchmark. The article's reviewer comparison was not used here.

**Primary Sources**:

- [Pydantic Logfire Documentation](https://logfire.pydantic.dev/)
- [PydanticAI Logfire Integration][pai-logfire]
- [Logfire Self-Hosted Overview](https://pydantic.dev/docs/logfire/deploy/self-hosted-deployment/overview/)
- [Logfire Self-Hosting Announcement](https://pydantic.dev/articles/logfire-self-hosting-announcement)

### 5. Specialized Approaches Pattern

This pattern uses domain-specific methods for particular use cases.

#### Neptune.ai

**Status (read 2026-12-07)**: Neptune's [transition hub][neptune-transition] says it agreed to be acquired by OpenAI, "subject to closing conditions", and that the hosted (SaaS) service shut down on 2026-03-05, with remaining hosted data deleted. Its Helm and container image repositories were to be deleted on 2026-03-08; self-hosted customers are handled individually. The section below describes the product as it was and is kept for the pattern only.

**Technical Mechanism**: SDK-based fault-tolerant data ingestion

- Real-time per-layer metrics monitoring
- Gradient tracking and activation profiling
- Optimized for foundation model training

**Initialization**: Automatic experiment metadata logging via `neptune.init()`

**Primary Sources**:

- [Neptune.ai](https://neptune.ai/)
- [Neptune LLM Features](https://neptune.ai/product/llms)

#### Evidently AI

**Technical Mechanism**: Batch-based data profiling and monitoring

- Statistical analysis with 20+ statistical tests
- Drift detection algorithms
- Comparative reporting through data snapshots and reference datasets

**Approach**: Post-processing statistical analysis rather than real-time tracing

**Primary Sources**:

- [Evidently AI GitHub Repository](https://github.com/evidentlyai/evidently)
- [Evidently AI Documentation](https://www.evidentlyai.com/evidently-oss)

#### Maxim AI

**Technical Mechanism**: Comprehensive full-stack approach combining experimentation, simulation, evaluation, and observability

- End-to-end agent observability with simulation capabilities for pre-production testing
- Real-time debugging with evaluation framework integration
- Claims 5x faster AI delivery through integrated workflow

**Architecture**: Full-stack platform designed specifically for AI agent development lifecycle
**Focus**: Blurs boundaries between development, testing, and production observability

**Primary Sources**:

- [Maxim AI Platform](https://www.getmaxim.ai/)
- [Top 5 AI Observability Tools 2025](https://www.getmaxim.ai/articles/top-5-tools-for-monitoring-and-improving-ai-agent-reliability-2026/)
- [Top 9 AI Observability Platforms](https://www.getmaxim.ai/articles/top-9-ai-observability-platforms-to-track-for-agents-in-2025/)

### 6. Multi-Agent Observability Pattern (Emerging 2025-2026)

This emerging pattern addresses the specific challenges of distributed multi-agent coordination and collaboration.

**Key Characteristics**:

- **Agent-to-Agent Communication Tracking**: Monitor inter-agent message passing, data exchange, and coordination protocols
- **Coordination Quality Metrics**: Evaluate how effectively agents collaborate, including handoff success rates and task delegation patterns
- **Resource Usage Distribution**: Track computational resources, API calls, and token usage across multiple agents
- **Behavioral Deviation Detection**: Identify when individual agents deviate from expected behaviors affecting overall system performance
- **Session-Level Organization**: Group related traces across distributed agents for holistic workflow analysis (MLflow chat sessions tab)

**Tools with Multi-Agent Capabilities**:

- **AgentOps**: Specialized tracking for multi-agent coordination quality and communication patterns
- **MLflow**: Chat sessions tab for organizing multi-agent conversational workflows
- **Semantic Kernel/Microsoft Agent Framework**: Documents traces, logs and metrics per the GenAI semantic conventions (docs updated 2026-12-18, read 2026-12-29); see [Who emits OpenTelemetry for agents](#who-emits-opentelemetry-for-agents)
- **AgentNeo**: Agent state transition tracking with specialized agent metadata capture
- **Datadog**: Agentic system monitoring evaluating both custom and third-party agent interactions

**Why it matters**: In LangChain's survey, respondents named quality as a top production barrier (Executive Summary has scope and caveats), which is the motivation usually given for multi-agent observability; the survey does not measure multi-agent observability itself.

**Primary Sources**:

- [Microsoft Agent Framework Observability][maf-obs]
- [AgentOps Multi-Agent Tracking](https://research.aimultiple.com/agentic-monitoring/)

#### Superlog

**Technical Mechanism**: Open-source, self-hosted OTel ingestion and incident-correlation platform aimed at coding-agent-driven production debugging.

- Ingests OpenTelemetry traces, logs, and metrics; groups noisy signals into correlated incidents rather than a raw event stream
- Exposes a Model Context Protocol (MCP) server ("Superlog MCP") a coding agent queries directly — the `superlog-debug` skill lets an agent "pull production telemetry through the Superlog MCP to debug incidents, regressions, and 'how is this behaving in prod right now?' questions" (exact MCP tool count not stated in the repo's README or skills repo as of 2026-09-24)
- Postgres/ClickHouse-backed storage; pluggable agent-runner interface; local-first workspace in the self-hosted community edition, plus a hosted Superlog Cloud tier

**License**: Apache-2.0 (community edition) | **Stars**: 1,452 (verified 2026-09-24)

**Primary Sources**:

- [Superlog GitHub Repository](https://github.com/superloglabs/superlog)
- [Superlog Skills Repository](https://github.com/superloglabs/skills)

## Technical Implementation Analysis

### Technical Considerations

#### Data Export Capabilities

- **Direct Database Access**: AgentNeo (SQLite), Langtrace (ClickHouse)
- **API Export**: LangWatch (REST), Phoenix (programmatic), Langfuse (blob storage)
- **Standard Formats**: MLflow (OpenTelemetry), Uptrace (OpenTelemetry)
- **Proprietary Formats**: Helicone (JSONL), LangSmith (limited export)

#### Technical Characteristics

- **Hierarchical Data Structures**: Comet Opik, Langfuse, MLflow, Arize Phoenix, Braintrust provide nested span/trace architectures
- **Agent-Specific Metadata**: AgentNeo, Comet Opik, AgentOps, Datadog include specialized agent tracking capabilities
- **Tool Usage Monitoring**: AgentNeo, MLflow (auto-logging), Helicone (proxy capture), Langfuse (tool usage filtering), Braintrust track tool interactions
- **Execution Context Capture**: All decorator-based tools capture detailed function-level execution context
- **Performance Benchmarks**: LangSmith (0% overhead), AgentOps (12% overhead), Langfuse (15% overhead) (all unverified) enabling informed tradeoff decisions
- **Multi-Agent Coordination**: AgentOps, MLflow, Datadog, AgentNeo provide specialized multi-agent observability features
- **OpenTelemetry GenAI conventions support, first-party sources only (read 2026-12-05)**: Datadog (native, semantic-conventions v1.37 and up), Comet Opik (documents the GenAI conventions and OpenInference), LangSmith (accepts OTLP and documents a GenAI attribute mapping), Pydantic Logfire via Pydantic AI (follows version 1.37.0 of the conventions). Phoenix builds on OpenTelemetry and OpenInference instrumentation (README) and Langtrace states its traces adhere to OpenTelemetry standards (README; repo last pushed 2025-11-17), but neither README names the GenAI conventions. LangWatch and Uptrace: GenAI conventions support not verified.

### 7. Lightweight Development Tools

#### otel-tui

**Technical Mechanism**: Terminal-based OpenTelemetry trace viewer

- Single binary, no dependencies — accepts OTLP traces on ports 4317 (gRPC) and 4318 (HTTP)
- Renders trace waterfall diagrams, span details, and attributes in the terminal
- Explicitly referenced in PydanticAI documentation as an alternative local backend

**Setup**: `brew install ymtdzzz/tap/otel-tui` or `go install` — zero containers, no browser needed

**Use Case**: Quick local debugging during development. No persistence, no web UI.

**License**: Apache-2.0

**Primary Sources**:

- [otel-tui GitHub Repository](https://github.com/ymtdzzz/otel-tui)
- [PydanticAI Alternative OTel Backends](https://pydantic.dev/docs/ai/integrations/logfire/#using-opentelemetry)

#### AgentCanvas

**Technical Mechanism**: Python CLI (>=3.12) that visualizes previously-captured agent runs — it queries [Pydantic Logfire](#pydantic-logfire) for OpenTelemetry GenAI spans (`invoke_agent`, `chat`, `execute_tool`) and renders them as a self-contained, interactive HTML block diagram. It is a trace *consumer/visualizer*, not a live tracing backend (it reads history post-execution rather than instrumenting code).

- Pan/zoom/drag block diagram of the agent workflow; nested agents render as recursive frames
- Full multi-turn conversation transcripts with per-step reasoning and token counts
- Exact cost calculation via the `genai-prices` library; deep-inspection panel (provider details, finish reasons, available tools)
- Guided auto-walkthrough "tour" mode for demos
- Output is a single offline-capable HTML file — no server required, shareable as a standalone artifact

**Setup**: `pip install agentcanvas`; requires a `LOGFIRE_READ_TOKEN` to query historical traces

**Use Case**: Turn one PydanticAI agent run into a portable, shareable HTML report. Complements otel-tui (live terminal viewer) with a persistent post-hoc visualization. Because it consumes Logfire/OTel GenAI spans, any PydanticAI-instrumented agent (regardless of underlying LLM provider) is in scope.

**License**: MIT (early-stage — v0.1.1 as of June 2026)

**Primary Sources**:

- [AgentCanvas GitHub Repository](https://github.com/vstorm-co/agentcanvas)
- [AgentCanvas on PyPI](https://pypi.org/project/agentcanvas/)

## Related: Debugging Agents and Trace Storage

- **Sentry Seer Agent.** Sentry's [GA post](https://blog.sentry.io/babysitting-the-software-factory-with-sentry/) of 2026-12-08 says "Seer Agent is officially generally available (GA) today" (read 2026-12-16). It investigates errors, latency changes, session replays and connected third-party data (connectors listed: Linear, Supabase, Grafana, Datadog, Google Cloud), and it can act: resolve or assign issues, tune alerts, create dashboards and monitors. Sentry says each action gets a short-lived, organization-scoped token, and that it asks first when it needs broader access; its sample cleanup prompts tell the agent to show a list or ask before changing anything. GA moves it to usage billing: a Seer Wallet, with $5 of free credit a month on every paid plan. The post does not name traces; the [Seer docs page](https://docs.sentry.io/product/ai-in-sentry/seer/) lists tracing data among Seer's inputs, and still says "currently in open beta" (read 2026-12-16), which the post contradicts. All of this is vendor-stated, not tested here. Concept: a debugging agent that works from the telemetry a team already collects, with write access gated by approval. Trajectory: Seer, the debugger, went [GA in June 2025](https://blog.sentry.io/seer-sentrys-ai-debugger-is-generally-available/); the agent that also acts had its open beta in April and went GA in December 2026; next steps unknown.
- **Azure Copilot Observability Agent.** Microsoft's [overview][az-obs-agent] calls it an "AI-powered operational companion in Azure Monitor" (read 2026-12-29). It answers questions over logs, metrics and related telemetry, investigates incidents, and in autonomous operations (preview) correlates alerts into Azure Monitor issues. The page says the agent "doesn't restart resources, change configuration, or resolve issues on its own". General availability was announced on 2026-06-23, with autonomous operations in public preview ([GA post][az-obs-ga]). It is an agent that does observability work, not an instrumentation layer for agents. Concept: like Seer, an agent that works from telemetry a team already collects, here without changing resources or resolving issues on its own. Trajectory: GA in June 2026; autonomous operations still in preview.
- **Traces in plain Postgres (TimescaleDB Enterprise).** Tiger Data announced a commercially licensed, self-managed TimescaleDB Enterprise on 2026-04-20; the [release](https://www.tigerdata.com/newsroom/tiger-data-launches-timescaledb-enterprise-a-self-managed-time-series-database-built-for-on-premises-and-edge-deployment) mentions neither agents nor traces, so using it for agent traces is an inference made here, not a vendor claim. Status: the release said waitlist, with general availability "planned for later this year"; the [product page](https://www.tigerdata.com/timescaledb-enterprise) now says "Available now in public preview" (read 2026-12-16). Concept: keep traces in the database a team already runs instead of adding a tracing store. Trajectory: waitlist in April, public preview by December 2026; GA not confirmed.

## Local Development Deployment Comparison

Setup complexity for local MAS tracing (most relevant to development workflows):

| Tool | Setup | Containers | Local UI | Persistence | PydanticAI Native |
|------|-------|------------|----------|-------------|-------------------|
| **Comet Opik** | `docker-compose up` | 11 | Web (5173) | Yes (MySQL+ClickHouse) | SDK wrapper |
| **Arize Phoenix** | `pip install arize-phoenix && phoenix serve` | 0 | Web (6006) | Yes (SQLite) | Via OpenInference |
| **Logfire cloud** | `pip install logfire` | 0 | Web (cloud) | Yes (cloud) | First-party |
| **Logfire + Phoenix** | `pip install logfire arize-phoenix` | 0 | Web (6006) | Yes (SQLite) | First-party + OpenInference |
| **otel-tui** | Single binary | 0 | Terminal | No | Via OTel OTLP |
| **Langfuse v3** | `docker compose up` | 3+ | Web (3000) | Yes (PostgreSQL+ClickHouse) | Via OTel OTLP |
| **Logfire self-hosted** | Kubernetes + Helm | Many | Web | Yes | First-party |

**Recommended local MAS tracing stack**: Logfire SDK for PydanticAI instrumentation (`logfire.instrument_pydantic_ai()`) sending traces to a local Phoenix instance via OTLP. This combines PydanticAI's first-party span generation with Phoenix's multi-agent-aware web UI, all with zero Docker containers.

## Research Methodology

### Source Verification Process

1. **Primary Sources**: Official documentation, GitHub repositories, technical blogs from tool creators
2. **Implementation Details**: Examined source code examples, API references, and architectural documentation
3. **Technical Claims**: Cross-referenced multiple sources for accuracy verification
4. **Performance Data**: Sourced from official benchmarks and case studies where available

### Tools Examined

21 observability tools were analyzed across 7 categories (five tracing patterns, emerging multi-agent observability, and lightweight development tools), focusing on:

- Actual implementation mechanisms (not just feature descriptions)
- Data capture and storage approaches
- Export capabilities for offline analysis
- Integration complexity and technical requirements
- OpenTelemetry GenAI semantic conventions compliance
- Multi-agent coordination and collaboration tracking
- Performance overhead benchmarks and production readiness

## Conclusions

The landscape in 2026 shows maturation in tooling and standards (adoption statistic: see the Executive Summary). The analysis of 21 tools finds decorator-based instrumentation the most common pattern (7 of 21), with five tools in the OpenTelemetry-standard pattern. Native framework integration gained significance with the addition of Pydantic Logfire, the first-party observability solution for PydanticAI.

### Key 2026 Developments

**OpenTelemetry Standardization**: GenAI semantic conventions are in Development status and now live in a standalone repository (see [Status and hosting](#status-and-hosting)). Datadog documents native support for the conventions at OTel semantic-conventions version 1.37 and up ([blog][dd-blog], read 2026-12-05), which shows vendor uptake of the standard.

**Multi-Agent Observability Emerges**: New pattern addressing distributed agent coordination, with specialized tracking for agent-to-agent communication, coordination quality metrics, and behavioral deviation detection. Tools like AgentOps, MLflow (chat sessions), and Datadog now provide dedicated multi-agent capabilities.

**Performance Benchmarks Established**: Performance profiles (overhead figures unverified) enable informed tradeoffs: LangSmith (0% overhead) for production-critical environments, AgentOps (12% overhead) for multi-agent tracking, Langfuse (15% overhead) for comprehensive feature sets.

**Enterprise Tool Combinations**: Organizations deploy 2-3 tool combinations rather than single platforms: open-source loggers (Helicone, Langfuse) for raw data, evaluation platforms (Braintrust, Maxim AI) for advanced analysis, infrastructure monitoring (Datadog) for alerts. This multi-tool strategy addresses diverse observability needs across development and production environments.

**Quality Issues Drive Adoption**: In LangChain's survey, respondents cited quality as a top barrier (see the Executive Summary for scope and caveats). Enhanced features include Langfuse v2 high-performance APIs, MLflow TypeScript support expanding observability to JavaScript frameworks, and comprehensive guardrails in Comet Opik for safer deployments.

### Technical Implementation Patterns

- **Decorator-based tools** (7 of 21): Provide fine-grained control with minimal code changes
- **OpenTelemetry implementations** (5 of 21): Standardized, vendor-neutral tracing; see [Who emits OpenTelemetry for agents](#who-emits-opentelemetry-for-agents) for first-party conventions support
- **Proxy-based approaches** (1 of 21): Capture comprehensive data without code modification through middleware interception
- **Framework-specific integrations** (2 of 21): Deep, native functionality within specific ecosystems
- **Specialized tools** (3 of 21): Address specific use cases with domain-optimized approaches, including full-stack platforms blurring development and monitoring boundaries
- **Multi-agent observability** (1 of 21, Superlog; the pattern itself is cross-cutting): Addresses distributed coordination challenges
- **Lightweight development tools** (2 of 21): otel-tui and AgentCanvas

**Local Development Simplification**: A notable trend is the shift toward zero-infrastructure local tracing. Tools like Arize Phoenix (`pip install && phoenix serve`) and Pydantic Logfire eliminate the multi-container Docker setups (e.g., Opik's 11 containers) that create friction in local development. The combination of Logfire SDK instrumentation with Phoenix as a local OTLP receiver provides first-party PydanticAI span generation with a full web UI, all without Docker.

### Future Outlook

The observability landscape is moving toward standardization (OpenTelemetry), specialization (multi-agent coordination) and integration (development to production workflows). The GenAI conventions are in Development status with breaking changes between releases (see [Status and hosting](#status-and-hosting)), so treat convention-level details as provisional; multi-agent capabilities may become standard rather than specialized features, a forecast and not a measured trend.

## Sources

Each of the 21 tools cites its official docs/repo inline across the five tracing-pattern sections above. Claude Code's own first-party OTel telemetry is documented separately in [CC-monitoring-telemetry-analysis.md](../../cc-native/configuration/CC-monitoring-telemetry-analysis.md).

Design-stance sources: [ai-that-works ep. #64, "agent observability" (2026-07-07)][aiw-obs] (practitioner talk, a conversation rather than shipped code); [OpenTelemetry: handling sensitive data][otel-sensitive]; [OpenTelemetry common specification (attributes)][otel-common].

Logfire MCP sources (read 2026-12-04): [remote MCP server guide][lf-mcp-docs] (endpoints, auth, tool families, read-only admin option), [pydantic/logfire-mcp][lf-mcp-repo] (archived stdio server, MIT, v0.9.0 2026-07-13, `gh api`) and the [coding-harness tracing article][lf-harness] (2026-11-13).

Refresh sources (read 2026-12-07, plan 0023 N187): [Helicone gateway docs][helicone-gw], [Neptune transition hub][neptune-transition], Phoenix and RagaAI Catalyst repos (`gh api`), [Weave docs][weave-docs] and [quickstart][weave-quickstart], [MLflow integrations][mlflow-integrations], [Gemini CLI telemetry][gemini-otel], AgentOps docs, and the moved Langfuse, LangSmith and Logfire pages.

Correlation, hosted-backend and vendor-refresh sources (all read 2026-12-29, plan 0024 N503): [RFC 5424 (syslog)][rfc5424], [RFC 7011 (IPFIX)][rfc7011], [OpenTelemetry log data model][otel-logs-dm] and its [appendix][otel-logs-appendix], [execute-tool span registry page][otel-tool-span], [NIST SP 800-92][sp800-92] and its [Rev. 1 draft][sp800-92r1], [NIST SP 800-53 Rev. 5][sp800-53] and its [OSCAL catalog][sp800-53-oscal], OCSF [`ai_operation` profile][ocsf-ai-profile], [`trace` profile][ocsf-trace-profile] and [changelog][ocsf-changelog], [OpenTelemetry blog front matter][otel-blog-src], [Grafana Agent Observability docs][grafana-agent-obs], [get-started page][grafana-agent-start], [what's new][grafana-otel-new] and [launch post][grafana-blog], [Google Cloud agent observability][gcp-agent-obs], [Datadog Agent Observability][dd-agent-obs], [LangChain agent observability explainer][lc-agent-obs], [Azure Copilot Observability Agent overview][az-obs-agent] and [GA post][az-obs-ga], [Microsoft Agent Framework observability][maf-obs], [IBM explainer][ibm-agent-obs], [AgentOps taxonomy, arXiv 2411.05285][arxiv-agentops], [Langfuse agent observability guide][lf-agent-obs], [`agent-observability` GitHub topic][gh-topic-obs].

OpenTelemetry and usage sources (all read 2026-12-05):

- GenAI conventions: [semantic-conventions-genai repo and v0.1.0 release][semconv-genai], [core semantic-conventions releases][semconv-core], [OpenTelemetry blog on agent observability (2025)][otel-blog], [Kaggle agents white paper][kaggle-agents], [issue #2664][otel-2664], [OpenTelemetry document status levels][otel-status].
- Survey: [LangChain, State of Agent Engineering][lc-survey] (a vendor's public survey, 1,340 responses, 18 Nov to 2 Dec 2025).
- Vendor docs: [Datadog blog (2025-12-01)][dd-blog], [Pydantic AI Logfire integration][pai-logfire], [Gemini CLI telemetry][gemini-otel], [Codex advanced configuration][codex-otel], [Strands traces][strands-traces], [Microsoft Agent Framework observability][maf-obs], [Google ADK observability][adk-obs], [LiteLLM OpenTelemetry callback][litellm-otel], [LangSmith OpenTelemetry tracing][ls-otel], [Opik OpenTelemetry][opik-otel], [OpenAI Agents SDK tracing][oai-tracing], [Helicone gateway][helicone-gw], [Claude Code monitoring][cc-monitor].
- History and propagation: [What is OpenTelemetry][otel-what], [W3C Trace Context][w3c-tc].
- Repos (licence from each LICENSE file, stars and push dates from `gh api`): [OpenInference][oi-repo], [OpenLLMetry][ollm-repo], [OpenLIT][olit-repo], [opentelemetry-python-contrib][otel-contrib], [Langtrace][langtrace-repo].

[aiw-obs]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-07-07-agent-observability
[otel-sensitive]: https://opentelemetry.io/docs/security/handling-sensitive-data/
[otel-common]: https://opentelemetry.io/docs/specs/otel/common/
[otel-genai-index]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/README.md
[otel-agent-spans]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/invoke-agent.md
[otel-client-agent]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-invoke-agent.md
[otel-create-agent]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-create-agent.md
[otel-plan]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/plan.md
[otel-tool]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/execute-tool.md
[otel-split]: https://github.com/open-telemetry/semantic-conventions-genai/pull/797
[otel-mcp]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/mcp/README.md
[lf-mcp-docs]: https://pydantic.dev/docs/logfire/guides/mcp-server/
[lf-mcp-repo]: https://github.com/pydantic/logfire-mcp
[lf-harness]: https://pydantic.dev/articles/coding-harness-tracing

[semconv-genai]: https://github.com/open-telemetry/semantic-conventions-genai
[semconv-core]: https://github.com/open-telemetry/semantic-conventions/releases
[otel-blog]: https://opentelemetry.io/blog/2025/ai-agent-observability/
[kaggle-agents]: https://www.kaggle.com/whitepaper-agents
[otel-2664]: https://github.com/open-telemetry/semantic-conventions/issues/2664
[otel-status]: https://opentelemetry.io/docs/specs/otel/document-status/
[lc-survey]: https://www.langchain.com/state-of-agent-engineering
[dd-blog]: https://www.datadoghq.com/blog/llm-otel-semantic-convention/
[pai-logfire]: https://pydantic.dev/docs/ai/integrations/logfire/
[gemini-otel]: https://geminicli.com/docs/cli/telemetry/
[codex-otel]: https://learn.chatgpt.com/docs/config-file/config-advanced
[strands-traces]: https://strandsagents.com/latest/documentation/docs/user-guide/observability-evaluation/traces/
[maf-obs]: https://learn.microsoft.com/en-us/agent-framework/agents/observability
[adk-obs]: https://adk.dev/observability/
[litellm-otel]: https://docs.litellm.ai/docs/observability/opentelemetry_integration
[ls-otel]: https://docs.langchain.com/langsmith/trace-with-opentelemetry
[opik-otel]: https://www.comet.com/docs/opik/integrations/opentelemetry
[oai-tracing]: https://openai.github.io/openai-agents-python/tracing/
[helicone-gw]: https://docs.helicone.ai/getting-started/integration-method/gateway
[cc-monitor]: https://code.claude.com/docs/en/monitoring-usage
[otel-what]: https://opentelemetry.io/docs/what-is-opentelemetry/
[w3c-tc]: https://www.w3.org/TR/trace-context/
[oi-repo]: https://github.com/Arize-ai/openinference
[ollm-repo]: https://github.com/traceloop/openllmetry
[olit-repo]: https://github.com/openlit/openlit
[otel-contrib]: https://github.com/open-telemetry/opentelemetry-python-contrib
[langtrace-repo]: https://github.com/Scale3-Labs/langtrace
[neptune-transition]: https://docs.neptune.ai/transition_hub
[weave-docs]: https://docs.coreweave.com/weave
[weave-quickstart]: https://docs.coreweave.com/products/wandb/weave/quickstart
[mlflow-integrations]: https://mlflow.org/docs/latest/genai/tracing/integrations/
[rfc5424]: https://www.rfc-editor.org/rfc/rfc5424.html
[rfc7011]: https://www.rfc-editor.org/rfc/rfc7011.html
[otel-logs-dm]: https://opentelemetry.io/docs/specs/otel/logs/data-model/
[otel-logs-appendix]: https://opentelemetry.io/docs/specs/otel/logs/data-model-appendix/
[otel-tool-span]: https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/registry/spans/gen_ai.execute_tool.md
[sp800-92]: https://csrc.nist.gov/pubs/sp/800/92/final
[sp800-92r1]: https://csrc.nist.gov/pubs/sp/800/92/r1/ipd
[sp800-53]: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
[sp800-53-oscal]: https://github.com/usnistgov/oscal-content/blob/main/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json
[ocsf-ai-profile]: https://github.com/ocsf/ocsf-schema/blob/main/profiles/ai_operation.json
[ocsf-trace-profile]: https://github.com/ocsf/ocsf-schema/blob/main/profiles/trace.json
[ocsf-changelog]: https://github.com/ocsf/ocsf-schema/blob/main/CHANGELOG.md
[otel-blog-src]: https://github.com/open-telemetry/opentelemetry.io/blob/main/content/en/blog/2025/ai-agent-observability/index.md
[grafana-agent-obs]: https://grafana.com/docs/grafana-cloud/observe-and-act/agent-observability/
[grafana-agent-start]: https://grafana.com/docs/grafana-cloud/observe-and-act/agent-observability/get-started/
[grafana-otel-new]: https://grafana.com/whats-new/2026-10-19-send-opentelemetry-traces-to-agent-observability--no-sdk-required/
[grafana-blog]: https://grafana.com/blog/ai-observability-for-agents-in-grafana-cloud/
[gcp-agent-obs]: https://docs.cloud.google.com/stackdriver/docs/observability/agent-observability
[dd-agent-obs]: https://www.datadoghq.com/products/ai/agent-observability/
[lc-agent-obs]: https://www.langchain.com/resources/agent-observability
[az-obs-agent]: https://learn.microsoft.com/en-us/azure/azure-monitor/aiops/observability-agent-overview
[az-obs-ga]: https://techcommunity.microsoft.com/blog/azureobservabilityblog/azure-copilot-observability-agent-is-generally-available-with-autonomous-operati/4528213
[gh-topic-obs]: https://github.com/topics/agent-observability
[ibm-agent-obs]: https://www.ibm.com/think/insights/ai-agent-observability
[arxiv-agentops]: https://arxiv.org/abs/2411.05285
[lf-agent-obs]: https://langfuse.com/blog/2024-07-ai-agent-observability-with-langfuse
