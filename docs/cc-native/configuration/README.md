# Configuration

CC configuration features: hooks, model routing, execution modes.

| Document | Content |
|----------|---------|
| [CC-cli-reference.md](CC-cli-reference.md) | Canonical CLI flags, subcommands, constraints, first-party URLs |
| [CC-hooks-system-analysis.md](CC-hooks-system-analysis.md) | Hook lifecycle events and integration patterns |
| [CC-model-provider-configuration.md](CC-model-provider-configuration.md) | Model and provider configuration options |
| [CC-fast-mode-analysis.md](CC-fast-mode-analysis.md) | Fast mode behavior and trade-offs |
| [CC-bash-mode-analysis.md](CC-bash-mode-analysis.md) | Bash mode capabilities and sandbox interaction |
| [CC-loop-cron-analysis.md](CC-loop-cron-analysis.md) | Loop and cron scheduling patterns |
| [CC-env-vars-reference.md](CC-env-vars-reference.md) | Consolidated CLAUDE_CODE_* env vars reference |
| [CC-monitoring-telemetry-analysis.md](CC-monitoring-telemetry-analysis.md) | First-party OTel telemetry: span hierarchy, trace propagation, privacy gates, cardinality controls, cost attribution |
| [CC-data-usage-controls-analysis.md](CC-data-usage-controls-analysis.md) | What Claude Code sends to Anthropic: training choice by account type, retention, telemetry, error reports, feedback, provider defaults, opt-out env vars, DPP and ZDR |
| [CC-managed-settings-fleet-analysis.md](CC-managed-settings-fleet-analysis.md) | Fleet policy: managed-settings delivery channels, ranking, Enterprise group configs, fail-closed startup, managed-only keys, verification |
| [CC-tools-inventory.md](CC-tools-inventory.md) | 28 public tools (CC 2.1.83) + internal/gated tools appendix, feature flags |
| [CC-models-reference.md](CC-models-reference.md) | Newest Claude model (Fable 5.2), 5.x lifecycle and per-model pricing; provider facts live in the provider-configuration doc |
| [CC-binary-architecture.md](CC-binary-architecture.md) | CLI binary + VS Code extension internals: build system, shared codebase, internal API endpoints, model IDs |
| [CC-stream-json-protocol.md](CC-stream-json-protocol.md) | NDJSON event format for the stream-json output mode: event types, stream chaining, community parsers |
| [CC-ide-integration-protocol.md](CC-ide-integration-protocol.md) | WebSocket-based MCP protocol between the CC CLI and IDE extensions: discovery, auth, transport |
| [CC-inline-visuals-analysis.md](CC-inline-visuals-analysis.md) | Claude's inline visualization capabilities (charts, diagrams, interactive visuals in conversation) |
| [CC-changelog-feature-scan.md](CC-changelog-feature-scan.md) | Actionable features from recent CC releases (v2.1.0–2.1.168) not yet covered by other analysis docs |
| [CC-advisor-tool-analysis.md](CC-advisor-tool-analysis.md) | Advisor tool: API beta mechanics (params, model pairing, billing), Claude Code `/advisor` surface, platform-availability conflict |
