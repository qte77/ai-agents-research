# Agents & Skills

CC agent teams, recursive spawning, skills system, and autonomous loop patterns.

| Document | Content |
|----------|---------|
| [CC-agent-teams-orchestration.md](CC-agent-teams-orchestration.md) | Agent teams: parallel orchestration, artifact parsing, token cost, UDS Inbox, Coordinator Mode |
| [CC-cross-session-messaging-analysis.md](CC-cross-session-messaging-analysis.md) | Cross-session messaging: `ListAgents`/`SendMessage`, `/list-agents`, delivery/trust model, `crossSessionInbound`, `isolatePeerMachines`, `notify_when_idle`, cross-machine Remote Control, inbox socket env vars, limits, version gates |
| [CC-recursive-spawning-patterns.md](CC-recursive-spawning-patterns.md) | Recursive CC subprocess spawning and depth limits |
| [CC-skills-adoption-analysis.md](CC-skills-adoption-analysis.md) | Skills format adoption, progressive disclosure, auto-discovery, `context: fork` mechanics and economics |
| [CC-plans-as-skill-rule-templates.md](CC-plans-as-skill-rule-templates.md) | Extracting plans into reusable skills and rules; UltraPlan (removed) |
| [CC-ralph-enhancement-research.md](CC-ralph-enhancement-research.md) | Ralph autonomous loop enhancement research; history and naming |
| [CC-cli-anything-analysis.md](CC-cli-anything-analysis.md) | CC CLI invocation patterns and capabilities |
| [CC-agentic-harness-patterns-analysis.md](CC-agentic-harness-patterns-analysis.md) | 12 agentic harness patterns (Bilgin Ibryam): memory, orchestration, tools, automation |
| [CC-dynamic-workflows-analysis.md](CC-dynamic-workflows-analysis.md) | Dynamic workflow orchestration tool + script API, ultracode effort, bundled /deep-research |
| [CC-output-verification-analysis.md](CC-output-verification-analysis.md) | Verifying CC's own outputs: per-mechanism matrix, hooks backbone (Stop/SubagentStop/TaskCompleted), `--json-schema` validation, DIY headless asserts |
| [CC-managed-agents-analysis.md](CC-managed-agents-analysis.md) | Claude Managed Agents (Claude API, beta): agents, environments, sessions, events; sandbox and toolset, multi-agent limits, platforms and data handling; links to memory, pricing and advisor owners |
