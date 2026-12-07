# Topic Hub: Long-Running

Hands-off, offloaded, multi-hour or scheduled agent work: durability, resume, remote execution across
the corpus. Pointers only; see [the hub index](README.md).

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-cloud-sessions-analysis.md](../cc-native/ci-remote/CC-cloud-sessions-analysis.md) | Claude Code on the Web: cloud VMs, self-hosted runners, teleport | cc-native |
| [CC-web-scheduled-tasks-analysis.md](../cc-native/ci-remote/CC-web-scheduled-tasks-analysis.md) | Cloud scheduled tasks (formerly routines): schedule, API and GitHub triggers; permission posture in unattended runs | cc-native |
| [CC-managed-agents-analysis.md](../cc-native/agents-skills/CC-managed-agents-analysis.md) | Claude Managed Agents: API-hosted sessions for long-running, asynchronous agent work; runtime billed per session-hour | cc-native |
| [workflow-frameworks-landscape.md § Durable execution](../non-cc/frameworks/workflow-frameworks-landscape.md#durable-execution-the-layer-the-catalog-omits) | Durable-execution runtimes compared (Temporal, Trigger.dev, LangGraph persistence, Hatchet, Cloudflare, Inngest, Restate, Vercel Workflow, DBOS, AWS, Azure): license, hosting, agent framework integrations, waiting for a human, billing unit | non-cc |
| [workflow-frameworks-landscape.md § Checkpoint and resume matrix](../non-cc/frameworks/workflow-frameworks-landscape.md#checkpoint-and-resume-matrix) | What a resume restores across Claude Code, Codex, Gemini CLI, OpenCode, Copilot CLI, VS Code Copilot Chat, Cursor, Cline, Aider, Amp, Windsurf and durable-execution engines (Temporal, DBOS, Restate, Inngest), plus Pydantic AI's Temporal integration | non-cc |
| [workflow-frameworks-landscape.md § Watchdog and liveness design](../non-cc/frameworks/workflow-frameworks-landscape.md#watchdog-and-liveness-design) | Heartbeats, turn and budget caps, stuck-on-prompt runs, green-but-idle detection; long-run failure evidence from 2026 papers | non-cc |
| [workflow-frameworks-landscape.md § Data orchestrators with an AI surface](../non-cc/frameworks/workflow-frameworks-landscape.md#data-orchestrators-with-an-ai-surface-2026-11-25) | Prefect, Dagster and Apache Airflow: their MCP servers, agent skills and LLM operator providers | non-cc |
| [CC-session-keepalive-analysis.md](../cc-native/sessions/CC-session-keepalive-analysis.md) | Keeping CC sessions alive locally, in containers, in Codespaces | cc-native |
| [CC-goal-analysis.md](../cc-native/sessions/CC-goal-analysis.md) | `/goal`: keep a session working until a completion condition holds; one of three documented keep-running mechanisms with `/loop` and Stop hooks | cc-native |
| [goal-loops-landscape.md](../non-cc/coding-agents/goal-loops-landscape.md) | Goal loops across coding agents: who judges completion, bounds, and Stop-style hooks in Codex, Antigravity, Kiro, Copilot, Cursor, VS Code, Devin, Amp | non-cc |
| [goal-loops-landscape.md § Plan files across agents](../non-cc/coding-agents/goal-loops-landscape.md#plan-files-across-agents-re-checked-2026-11-18) | Where Claude Code, Kiro, Cursor, Copilot and Codex keep plans, and paper evidence on replanning and plan drift | non-cc |
| [goal-tracking-attribution-landscape.md § Plan state as the goal predicate](../sdlc-lcm/goal-tracking-attribution-landscape.md#plan-state-as-the-goal-predicate-2026-11-refresh) | Tying a goal's done-condition to plan or tracker state (issues, backlog, acceptance criteria) | sdlc-lcm |
| [CC-cowork-skills-api-workflows.md § Long-Running Tasks Without Keep-Alive](../cc-native/plugins-ecosystem/CC-cowork-skills-api-workflows.md#long-running-tasks-without-keep-alive) | Durable scheduling via GitHub Actions as a keep-alive alternative | cc-native |
| [orcareplay-analysis.md](../non-cc/reference/orcareplay-analysis.md) | Byte-for-byte deterministic replay and model-fork of a recorded long-running agent run — direct evidence for reproducible/traceable offloaded work | non-cc |
| [agent-frameworks-infrastructure-landscape.md §1](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#1-multi-agent-orchestration-frameworks) | google/ax `ax suspend` / `ax resume` (checkpoint and resume an idle agent); Paperclip's heartbeat-scheduled 24/7 agents with state persisting across reboots | non-cc |
| [agent-frameworks-infrastructure-landscape.md § Infinity](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#agent-execution-runtime-infinity-hydro) | Infinity (Hydro, AWS and UC Berkeley; early research release): agents suspend at every tool call and resume from stored history, locally or one Lambda step per queue message | non-cc |
| [agent-frameworks-infrastructure-landscape.md §3](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#3-lightweight--specialized-frameworks) | Rivet: actor runtime where each agent or session is a long-lived actor with its own state and SQLite database, hibernating when idle and waking on request | non-cc |
| [software-factory-landscape.md](../sdlc-lcm/software-factory-landscape.md) | Cloudflare's nightly, GHA-hosted issue-triage pipeline (reproduce/diagnose/verify/fix) as a hands-off long-running agent workflow | sdlc-lcm |
| [CC-claude-science-analysis.md](../cc-native/plugins-ecosystem/CC-claude-science-analysis.md) | Claude Science: remote jobs on SSH/Slurm hosts or Modal GPUs; sessions pause and resume at usage limits | cc-native |
| [CC-remote-access-landscape.md](../cc-native/ci-remote/CC-remote-access-landscape.md) | Monitoring and steering long-running CC sessions from phone or web (Remote Control, Happy Coder, Omnara, CloudCLI, Emdash, DIY tmux + Tailscale incl. Tailnet Preview) | cc-native |
| [CC-web-auth-setup-analysis.md § Terms That Apply to Scripted Runs](../cc-native/ci-remote/CC-web-auth-setup-analysis.md#terms-that-apply-to-scripted-runs) | Sign-in, billing and terms for unattended `claude -p`, Agent SDK and scheduled runs, with Codex, Gemini CLI, Copilot CLI, Cursor CLI and opencode compared | cc-native |
| [hermes-agent-analysis.md § Always-on Teammate Agents](../non-cc/agents/hermes-agent-analysis.md#always-on-teammate-agents) | Always-on agents with their own computer, reached through chat: Hermes, Claude Duet, OpenAI dots, Cue, Grok Bot, Muse and open-source peers | non-cc |
| [pi-analysis.md § Pi Durable](../non-cc/coding-agents/pi-analysis.md#pi-durable-experimental) | Experimental durable agent harness: state is committed to storage first, so work resumes after a crash | non-cc |
| [CC-github-actions-analysis.md](../cc-native/ci-remote/CC-github-actions-analysis.md) | Claude Code GitHub Actions: PR automation, review, issue triage, scheduled workflows | cc-native |
| [CC-remote-control-analysis.md](../cc-native/ci-remote/CC-remote-control-analysis.md) | Remote Control: watch long sessions from mobile and continue across devices | cc-native |
| [CC-version-pinning-resilience.md](../cc-native/ci-remote/CC-version-pinning-resilience.md) | Version pinning for reproducible CI and containers; resilience to API outages | cc-native |
| [CC-status-monitoring-analysis.md](../cc-native/ci-remote/CC-status-monitoring-analysis.md) | Claude platform incident monitoring via the Statuspage API and webhooks | cc-native |
| [CC-loop-cron-analysis.md](../cc-native/configuration/CC-loop-cron-analysis.md) | `/loop` and the cron tools for recurring tasks | cc-native |
| [CC-print-mode-gotchas.md](../cc-native/sessions/CC-print-mode-gotchas.md) | Pitfalls of `claude -p` in headless and CI runs | cc-native |
| [CC-session-lifecycle-analysis.md](../cc-native/sessions/CC-session-lifecycle-analysis.md) | Session creation, naming, persistence and `/resume` | cc-native |

Related hubs: [harness.md](harness.md).
