---
title: CC Monitoring & Telemetry (First-Party OTel)
purpose: Claude Code's first-party OpenTelemetry integration — span hierarchy, distributed-trace propagation, privacy-default gates, and metric cardinality controls for monitoring CC agent behavior.
created: 2026-06-27
updated: 2026-12-18
status: assess
---

## What It Is

Claude Code is itself an OTel-instrumented client. Enabling `CLAUDE_CODE_ENABLE_TELEMETRY=1` emits metrics (time series) and logs/events via standard OTLP; distributed tracing is available in beta via `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` + `OTEL_TRACES_EXPORTER`. This makes every OTel-native backend a candidate CC observability backend out of the box. Source: [Claude Code — Monitoring usage][cc-monitoring] (first-party). Extracted from the broader [agent-observability-methods-analysis.md](../../non-cc/protocols/agent-observability-methods-analysis.md) platform catalog so CC's own telemetry surface has a first-party home.

## Span Hierarchy (Beta Traces)

```text
claude_code.interaction                        # root span: one per user prompt
├── claude_code.llm_request                    # API call to Anthropic Messages
├── claude_code.hook                           # requires detailed beta tracing
└── claude_code.tool
    ├── claude_code.tool.blocked_on_user       # permission-wait time
    ├── claude_code.tool.execution             # actual tool run
    └── (Agent tool, legacy name Task) subagent claude_code.llm_request / claude_code.tool spans
```

- Agent-tool (legacy Task) spawned subagents nest their own `llm_request` and `tool` spans under the parent's `claude_code.tool` span
- Retries on `claude_code.llm_request` are recorded as `gen_ai.request.attempt` span events with `attempt` and `client_request_id` attributes
- Tool span attributes include `file_path` (Read/Edit/Write), `full_command` (Bash), `skill_name` (Skill tool), `mcp_server_name`/`mcp_tool_name` (MCP tools), `subagent_type` (Agent tool or legacy Task tool) — all gated behind `OTEL_LOG_TOOL_DETAILS`. Note this plain tool-span namespace is distinct from the redacted `attribution` namespace on metrics/events (see [Attribution Chain](#attribution-chain-skillpluginmcp))
- The `claude_code.hook` span (fields: `hook_event`, `hook_name`, `num_hooks`, gated `hook_definitions`, `duration_ms`, success/blocking/non-blocking-error/cancelled counts) sits behind a **second beta tier**: beyond `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`, detailed tracing requires `ENABLE_BETA_TRACING_DETAILED=1` + `BETA_TRACING_ENDPOINT`, and in **interactive CLI sessions additionally org-level allowlisting** (Agent SDK / `claude -p` sessions are not org-gated). Content-bearing attrs (`new_context`, `system_prompt_preview`, `tool_input`, `response.model_output`; `user_system_prompt` also needs `OTEL_LOG_USER_PROMPTS`) live in this tier. A report of missing interaction/tool spans in streaming/Agent-SDK mode ([#53954][gh-53954]) was closed as not planned on 2026-05-29; whether the gap persists is unverified. Verified against live docs 2026-07-23 and re-read 2026-12-05 (the page does not give the `BETA_TRACING_ENDPOINT` value); introduction versions not pinned in the public changelog — no version gate asserted

## GenAI Attributes and Export Defaults

Documented, read 2026-12-05 ([monitoring][cc-monitoring]). CC keeps its own `claude_code.*` span names; it borrows only a few `gen_ai.*` attribute names and does not follow the OpenTelemetry `invoke_agent` / `execute_tool` span naming (those conventions are at Development status in [open-telemetry/semantic-conventions-genai](https://github.com/open-telemetry/semantic-conventions-genai), read 2026-12-05; context in the [observability doc](../../non-cc/protocols/agent-observability-methods-analysis.md)).

- `gen_ai.system` (always `anthropic`, on `llm_request`), `gen_ai.request.model` (same as `model`), `gen_ai.response.id` (same as `request_id`), `gen_ai.response.finish_reasons` (same as `stop_reason`, a string array), `gen_ai.tool.call.id` (same as `tool_use_id`, on `tool` and `tool.execution`).
- Enabling: `CLAUDE_CODE_ENABLE_TELEMETRY=1`, `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` (alias `ENABLE_ENHANCED_TELEMETRY_BETA`) and `OTEL_TRACES_EXPORTER` (`console`, `otlp`, `none`). Tracing is off by default.
- Export interval defaults: metrics `OTEL_METRIC_EXPORT_INTERVAL` 60000 ms, logs `OTEL_LOGS_EXPORT_INTERVAL` 5000 ms, traces `OTEL_TRACES_EXPORT_INTERVAL` 5000 ms.
- `tool.output` span events need `OTEL_LOG_TOOL_CONTENT=1`; `CLAUDE_CODE_OTEL_CONTENT_MAX_LENGTH` sets the truncation limit (default 61440 UTF-16 code units).
- The page warns to set `ENABLE_BETA_TRACING_DETAILED` only for debugging, not production: export volume is high and its content attributes are outside the stable schema.

## Privacy-First Defaults

All sensitive attributes are **redacted unless explicitly unlocked**:

| Gate | What it reveals |
|---|---|
| `OTEL_LOG_USER_PROMPTS` | Prompt text on `user_prompt` events / interaction span |
| `OTEL_LOG_TOOL_DETAILS` | Bash command, Model Context Protocol (MCP) tool name, Skill name, file path, subagent type |
| `OTEL_LOG_TOOL_CONTENT` | Tool input/output content in span events (60 KB truncation) |
| `OTEL_LOG_RAW_API_BODIES` | Full Anthropic API request/response JSON (`1` inline / `file:<dir>` to disk with `body_ref`) |

This is notably stricter than most third-party LLM observability platforms, which default to capturing prompts and tool I/O.

## Log Events

Beyond the long-known content events (`user_prompt`, `assistant_response`, `tool_result`, `api_request`, `api_error`, `api_request_body`, `api_response_body`, `tool_decision`, `auth`, `mcp_server_connection`, `internal_error`, `plugin_installed`, `plugin_loaded`), two operationally significant events (verified live docs, 2026-07-23; introduction versions unpinned):

- **`claude_code.api_refusal`** — fired when the API refuses a request. Fields: `model`, `request_id`, `query_source`, `speed` (fast/normal), `attempt`, `effort`, `server_fallback_hop`, `has_category`, `has_explanation`, and (gated by `OTEL_LOG_TOOL_DETAILS`) `category` ∈ cyber/bio/frontier_llm/reasoning_extraction — plus the full [attribution chain](#attribution-chain-skillpluginmcp) below.
- **`claude_code.permission_mode_changed`** — fields `from_mode`/`to_mode` (default/plan/acceptEdits/auto/bypassPermissions) and `trigger` (shift_tab/exit_plan_mode/auto_gate_denied are the documented examples; auto_opt_in is unverified; absent for SDK/bridge-originated transitions). Useful for auditing when sessions escalate permissions.

From v2.1.349, `api_request` events can carry **`request_status`**: `cancelled` when Claude Code stopped
reading the response, `failed` when the response stream broke, absent otherwise. With either value
`output_tokens` can be an estimate. The same version logs requests that earlier ones left out (cancelled or
failed responses, and background requests such as model validation, quota and API key checks), so request
counts, token totals and costs on a dashboard can rise after the upgrade without more use
([monitoring][cc-monitoring], read 2026-12-18).

## Attribution Chain (Skill/Plugin/MCP)

The **Cost Metric** and `api_refusal` event carry a redacted attribution namespace answering "which extension caused this spend/refusal": `agent.name`, `skill.name`, `plugin.name`, `marketplace.name`, `mcp_server.name`, `mcp_tool.name`. Redaction rules are non-obvious: built-in / bundled / user-authored / official-marketplace names pass **verbatim**; third-party plugin skills and plugins collapse to `"third-party"`; user-defined agents and user-configured MCP servers collapse to `"custom"`; `marketplace.name` appears only for official-marketplace plugins. With `OTEL_LOG_TOOL_DETAILS=1` (and Claude Code v2.1.273 or later) the real agent, skill, plugin and MCP names are carried on the cost and token counters and on `api_request`/`api_error`/`api_refusal` events instead of the redacted values; before v2.1.273 those stayed redacted even with the flag set (checked 2026-11-26). This namespace is separate from (and more elaborate than) the plain `skill_name`/`mcp_server_name`/`mcp_tool_name`/`subagent_type` attrs on tool spans. Verified live docs, 2026-07-23.

## Cost attribution

Documented building blocks for charging Claude Code spend to people, teams and agents (read
2026-11-20):

- **Team and cost-centre tags**: `OTEL_RESOURCE_ATTRIBUTES="department=engineering,team.id=platform,cost_center=eng-123"`
  adds custom attributes to every metric and event; values can't contain spaces. Admins can set it
  for the whole fleet in the managed-settings `env` block ([CC-managed-settings-fleet-analysis.md][fleet]).
  Each key becomes a label on every metric series, so high-cardinality values raise backend storage
  cost; `OTEL_METRICS_INCLUDE_RESOURCE_ATTRIBUTES=false` keeps them in the resource block only
  ([monitoring][cc-monitoring-tags]).
- **Per agent**: from v2.1.310, events from a subagent carry `agent_id` (absent on main-session and
  in-process teammate events) and `parent_agent_id` (absent when the parent is the main session). The `claude_code.api_request` event carries `cost_usd`, so summing
  it by `agent_id` gives estimated per-subagent spend. That aggregation is ours; the docs list the
  fields, not the recipe. `agent_id` is never attached to metrics (cardinality), so the
  `claude_code.cost.usage` metric attributes cost to an agent only through `agent.name` (see
  [Attribution Chain](#attribution-chain-skillpluginmcp) above).
- **Per user, by billing path** ([costs][cc-costs-tools]): Teams and Enterprise get a spend report in
  org analytics and, on Enterprise, the Enterprise Analytics API; Console (API) organizations get the
  Console dashboard and the Claude Code Analytics API; on Bedrock, Google Cloud's Agent Platform and
  Foundry, where Claude Code sends no usage back to Anthropic, the docs give three options: OTel export, a self-hosted
  Claude apps gateway (per-user attribution and [spend limits][cc-gateway-spend]), or an LLM gateway
  such as LiteLLM that tracks spend per key. Org-wide spend by key and workspace through the Usage and
  Cost Admin API is in
  [CC-web-auth-setup-analysis.md § Monitoring Org Spend][web-auth-spend].

## Distributed Trace Propagation

`TRACEPARENT` is auto-injected into Bash and PowerShell subprocesses so any W3C-compliant child can parent its spans under the active tool execution span. In Agent SDK and headless (`claude -p`) sessions, CC **reads** `TRACEPARENT` + `TRACESTATE` from its own environment so an embedding process can pass in its active context. Interactive sessions deliberately ignore inbound `TRACEPARENT` to prevent accidental inheritance from CI/container ambient values.

**Outbound proxy propagation**: when running through a custom `ANTHROPIC_BASE_URL` proxy, the `traceparent` header is suppressed by default (some proxies reject unrecognized headers); set `CLAUDE_CODE_PROPAGATE_TRACEPARENT=1` to propagate it to model and HTTP-MCP requests (also gates the subprocess `TRACEPARENT` var). Verified live docs, 2026-07-23, re-read 2026-12-05 (the docs add that model requests to the Anthropic API carry `traceparent`, the `traceresponse` header is recorded as a span link, and outbound HTTP MCP requests carry `traceparent`); introduction version unpinned.

## Cardinality Controls

Toggle metric attributes to trade granularity for storage cost:

| Variable | Default | Attribute toggled |
|---|---|---|
| `OTEL_METRICS_INCLUDE_SESSION_ID` | `true` | `session.id` |
| `OTEL_METRICS_INCLUDE_VERSION` | `false` | `app.version` |
| `OTEL_METRICS_INCLUDE_ACCOUNT_UUID` | `true` | `user.account_uuid`, `user.account_id` |

## Cross-References

- [CC-data-usage-controls-analysis.md](CC-data-usage-controls-analysis.md): Anthropic's own telemetry, error reports and feedback, as opposed to the export to your collector described here
- [CC-env-vars-reference.md § OpenTelemetry Exporter Configuration](CC-env-vars-reference.md#opentelemetry-exporter-configuration) — the full OTel exporter env-var surface
- [CC-managed-settings-fleet-analysis.md][fleet] — deploying telemetry settings fleet-wide through managed settings
- [agent-observability-methods-analysis.md](../../non-cc/protocols/agent-observability-methods-analysis.md) — third-party observability platforms that ingest CC's OTel output (Logfire's "zero-config CC" path is CC→Logfire-as-MCP-server, not Logfire parsing CC's OTel)

## Sources

| Source | Content |
|---|---|
| [Claude Code — Monitoring usage][cc-monitoring] | First-party OTel: metrics, logs, events, attribution chain, beta distributed traces, privacy gates, cardinality controls (re-fetched 2026-07-23; cost-attribution facts read 2026-11-20; traces, intervals and propagation re-read 2026-12-05) |
| [Claude Code — Manage costs][cc-costs-tools] | Usage and cost tools per billing path; the three per-user attribution options on cloud providers (read 2026-11-20) |
| [Claude apps gateway spend limits][cc-gateway-spend] | Per-user spend caps on a self-hosted gateway |
| [anthropics/claude-code#53954][gh-53954] | Beta-tracing gap in streaming/Agent-SDK mode (issue closed 2026-05-29 as not planned; whether the gap persists is unverified, checked 2026-11-26) |
| [CC-env-vars-reference.md](CC-env-vars-reference.md) | Full OTel exporter env-var configuration |

[cc-monitoring]: https://code.claude.com/docs/en/monitoring-usage
[gh-53954]: https://github.com/anthropics/claude-code/issues/53954
[cc-monitoring-tags]: https://code.claude.com/docs/en/monitoring-usage#multi-team-organization-support
[cc-costs-tools]: https://code.claude.com/docs/en/costs
[cc-gateway-spend]: https://code.claude.com/docs/en/claude-apps-gateway-spend-limits
[fleet]: CC-managed-settings-fleet-analysis.md
[web-auth-spend]: ../ci-remote/CC-web-auth-setup-analysis.md#monitoring-org-spend--usage-and-cost-admin-api
