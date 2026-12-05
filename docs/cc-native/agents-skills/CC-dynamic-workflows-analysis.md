---
title: CC Dynamic Workflows, Ultracode & deep-research
source: https://code.claude.com/docs/en/workflows
purpose: Document Claude Code's dynamic workflow orchestration tool, the ultracode effort setting, and the bundled /deep-research workflow, with first-party sourcing.
created: 2026-06-11
updated: 2026-12-05
validated_links_on: 2026-11-09
status: trial
---

**Details:** GA since CC v2.1.154; paid plans + API/Bedrock/Google Cloud's Agent Platform/Foundry

## What It Is

A **dynamic workflow** is a JavaScript script that orchestrates [subagents][cc-subagents] at scale — "Claude writes the script for the task you describe, and a runtime executes it in the background while your session stays responsive" ([workflows][cc-workflows]). The loop, branching, and intermediate results live in the script, so only the final answer returns to Claude's context. Built for codebase-wide audits, large (500-file) migrations, and cross-checked research.

Surfaced as the feature-gated `WorkflowTool` (`WORKFLOW_SCRIPTS` flag) in [CC-tools-inventory.md](../configuration/CC-tools-inventory.md); this doc is the first-party-documented analysis of that tool.

**Availability**: CC **v2.1.154+**, all paid plans, plus Anthropic API, Amazon Bedrock, Google Cloud's Agent Platform, and Microsoft Foundry. On Pro, enable via the *Dynamic workflows* row in `/config` ([workflows][cc-workflows]).

## When to Use vs Subagents / Skills / Agent Teams

The dividing line is **who holds the plan** ([workflows][cc-workflows]):

| | Subagents | Skills | Agent teams | Workflows |
|---|---|---|---|---|
| What it is | A worker Claude spawns | Instructions Claude follows | A lead agent supervising peers | A script the runtime executes |
| Who decides next | Claude, turn by turn | Claude, per prompt | The lead agent | The script |
| Intermediate results | Context window | Context window | Shared task list | Script variables |
| Scale | A few per turn | Same | A handful of peers | Dozens–hundreds per run |
| Interruption | Restarts turn | Restarts turn | Teammates keep running | Resumable in session |

Moving the plan into code also lets a workflow apply a repeatable **quality pattern** — e.g. independent agents adversarially reviewing each other's findings before they are reported.

## The Workflow Tool & Script API

Invoke a saved workflow as `Workflow({ scriptPath, args })`, or have Claude author one for a task. The runtime provides these script primitives ([workflows][cc-workflows]):

- `agent()` — spawn a subagent (optionally structured-output / model / worktree)
- `parallel()` — barrier: run thunks concurrently, await all
- `pipeline()` — run items through stages with no barrier between stages
- `phase()`, `log()` — progress grouping and narration
- `budget` — the run's token target
- `meta` export — name / description / phases (required script header)

**Saving & args**: `/workflows` → `s` saves a run's script to `.claude/workflows/` (project, shared) or `~/.claude/workflows/` (personal); project beats personal on a name clash. Saved workflows run as `/<name>`. Input is passed via the `args` parameter and read inside the script as the `args` global (structured data, not a string).

**Execution model**: the runtime runs the script in an isolated environment; intermediate results stay in script variables; the script is written to a file under `~/.claude/projects/` (readable/editable). Runs are **resumable within the same session** (completed agents return cached results); exiting CC does not continue or restart the run on its own: saved results stay under `~/.claude/projects/`, and after `claude --resume` asking Claude to relaunch replays the run.

**Limits** ([workflows][cc-workflows]): no mid-run user input (agent permission prompts pause it, and a run can also pause on its own to wait out a usage limit, then continue automatically: v2.1.271+, v2.1.319+ in the Desktop Code tab; needs `autoContinueAtUsageLimit` on, a reset within 24h and at most two waits per run; earlier versions fail the affected agents); no direct filesystem/shell from the script itself (agents do that); **16 concurrent agents by default** (fewer on limited CPUs; `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`, 1 to 256, v2.1.269+); **1,000 agents total per run**; 4,096 items per `parallel()`/`pipeline()` call. Workflow subagents use the user's permission rules and Claude Code picks their permission mode by the sub-agents rules; add needed tools to allow rules first to avoid prompts on long runs ([approve the plan][cc-workflows]).

## Ultracode (effort setting)

`ultracode` is a Claude Code setting, not a model effort level: with it on, Claude orchestrates dynamic workflows for substantive tasks at whatever effort level the session runs at ([model config — effort][cc-effort], checked 2026-11-19). From v2.1.284 turning it on or off leaves the effort level unchanged; before that, turning it on set the session to `xhigh` and picking another level turned it off. Set it with `/effort ultracode` (`/effort ultracode off`, or the slider's Ultracode toggle, to drop it) for the session, or persistently with the `ultracode` setting; `--effort ultracode` turns it on *and* sets `xhigh`. With it on, "a single request can turn into several workflows in a row: one to understand the code, one to make the change, and one to verify it" ([workflows][cc-workflows]).

The `effortLevel` setting and `CLAUDE_CODE_EFFORT_LEVEL` do not accept it; `"ultracode": true` goes in a settings file, `--settings`, or an Agent SDK control request ([model config — effort][cc-effort]). It is unavailable when workflows are turned off or the model does not support `xhigh` (see [Effort Levels](../configuration/CC-model-provider-configuration.md#effort-levels) for which models do).

**Keyword trigger** (single task, without changing session effort): include `ultracode` in a prompt — or just ask "use a workflow". Before v2.1.160 the literal keyword was `workflow`. Disable via *Ultracode keyword trigger* in `/config`. Distinct from `ultrathink` (one-off deeper reasoning — no workflow, no effort change).

## Bundled Workflow: /deep-research

The one built-in workflow Claude Code ships ([bundled workflows][cc-bundled]):

> `/deep-research <question>` — Fans out web searches on a question across several angles, fetches and cross-checks the sources it finds, votes on each claim, and returns a cited report with claims that didn't survive cross-checking filtered out. Requires the [WebSearch tool][cc-tools-ref] to be available.

**Workflow vs harness**: `/deep-research` is the **only** bundled workflow Claude Code currently ships, and it is a *workflow* — not a skill. "Harness" describes its *pattern* (fan-out → cross-check → vote → synthesize), not its mechanism; the mechanism is a dynamic workflow. A project may also define a same-named custom `deep-research` **skill** that labels itself a "harness" and mirrors the behavior, but the first-party artifact is the bundled workflow.

**Third-party equivalents**: for deep-research agents outside CC (local-deep-research, GPT-Researcher, OpenAI/Gemini Deep Research, AutoScientists — the last built *on* CC subagents) mapped to this fan-out → cross-check → synthesize pattern, see [research-agents-landscape.md § Mapping to the CC /deep-research Harness](../../non-cc/knowledge-management/research-agents-landscape.md#mapping-to-the-cc-deep-research-harness).

## Managing Runs (`/workflows`)

Runs execute in the background, so the session stays responsive. Run `/workflows` to **list running and completed runs** and open a progress view showing each phase with its agent count, token total, and elapsed time; a one-line summary also appears in the task panel below the input box ([watch the run][cc-watch]).

Progress-view controls ([watch the run][cc-watch]):

| Key | Action |
|---|---|
| `↑` / `↓` | Select a phase or agent |
| `Enter` / `→` | Drill into a phase, then an agent (its prompt, recent tool calls, result) |
| `Esc` | Back out one level |
| `j` / `k` | Scroll within the agent detail |
| `p` | Pause or resume the run |
| `x` | Stop the selected agent, or the whole workflow |
| `r` | Restart the selected running agent |
| `s` | Save the run's script as a `/<name>` command |

**Resume**: a paused or stopped run resumes with completed agents returning saved results and the rest running live (select it and press `p`, or ask Claude to relaunch). Exiting Claude Code does not continue the run on its own; saved results stay under `~/.claude/projects/`, and after `claude --resume` asking Claude to relaunch replays the run. In a fresh session Claude has no earlier run to relaunch and starts over, and if the saved results are missing the relaunch fails with `nothing to resume`. A Failed or edited agent reruns every agent after it. From v2.1.305 completed agents no longer rerun on an unedited script (scoped to `pipeline()` items or `parallel()` tasks that ran more than one agent each); from v2.1.318 usage-limit failures rerun while completed agents keep results, but if another agent ran after the failed one and returned a result, every agent started after the failed one also reruns ([manage runs][cc-manage]).

## Across surfaces: interactive, headless (`claude -p`), Agent SDK

Dynamic workflows run on **every** Claude Code surface — interactive CLI, Desktop, IDE extensions, headless `claude -p`, and the [Agent SDK][cc-agent-sdk] ([workflows][cc-workflows]). Availability is uniform; execution and discovery differ:

- **Headless awaits the run.** A workflow's background agents are part of the final output, so `claude -p` waits for background work (background commands, subagents and workflows, Monitor watches, pending `/loop` wakeups) and stops waiting after **10 minutes** of continuous idle waiting, dropping the partial result; the cap does not end the wait while a background command the main conversation started is still running (the v2.1.182 gate is not stated on the headless page, unverified) — adjust via `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS` (`0` = unlimited) ([headless][cc-headless]).
- **`--bare` skips auto-discovery.** `--bare` (recommended for scripted/SDK runs, and slated to become the `-p` default) skips hooks, skills, plugins, Model Context Protocol (MCP) servers, auto-memory, and `CLAUDE.md` — so a workflow **saved as a `/<name>` command won't auto-load**; pass what's needed explicitly (`--agents`, `--settings`, `--mcp-config`) ([headless][cc-headless]).
- **The primitives are headless-capable.** Subagents run and are awaited as above; **user-invoked skills and custom commands work in `-p`** since **v2.1.181** (put `/skill-name` in the prompt string) — but built-in interactive-dialog commands (e.g. `/login`) are not ([headless][cc-headless]).
- **SDK control.** From the Agent SDK, workflows and their subagents are driven programmatically (the `agents` option, hook callbacks, and `ultracode` via `--settings` or a control request — see [Ultracode](#ultracode-effort-setting)).

### Collecting results (observed, undocumented)

Neither file below is in the public docs, so names and fields may change between releases. Observed on CC 2.1.316 (2026-11-02, a 201-batch headless run; [#743][issue-743]) and re-checked on 2.1.319 (2026-11-09). Each run leaves two files under `~/.claude/projects/<cwd-slug>/<session-id>/`:

- `workflows/<runId>.json`: the run record, with `status`, `args`, `logs`, `totalTokens`, `agentCount`, `durationMs` and the script's return value in `result`. It is written for interactive and headless runs.
- `subagents/workflows/<runId>/journal.jsonl`: one line per agent event (`started` with its label, then `result` or `failed`), appended as agents finish.

| Run outcome | Run record | Journal |
| --- | --- | --- |
| Completed | `status: completed`, full `result` | all agent results |
| Some agents timed out | still `completed`; `logs` name them (e.g. `failed: Request timed out`) | `failed` entries |
| Stopped by the `-p` wait limit | `status: killed`, `result: null` | finished agents only |
| Container stopped | no record | finished agents only |

So a `completed` run can still be missing agents: a collector should check coverage against its inputs, and fall back to the journal when the run record is missing or `killed`. A `-p` run cut off by the wait limit prints "Background tasks still running 10m after the last turn ... stopping them" on stderr.

**Bottom line:** workflows work in the SDK, headless `-p`, *and* interactive — the only headless caveats are that background agents are awaited (10-min default cap) and `--bare` requires passing skills/hooks/MCP explicitly.

## Observability & tracing

Workflow and subagent execution is observable via Claude Code's OpenTelemetry export (opt-in: `CLAUDE_CODE_ENABLE_TELEMETRY=1`) — **metrics** and **log events** are GA; **traces (spans)** are **beta** (`CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` + `OTEL_TRACES_EXPORTER`) ([monitoring][cc-monitoring]).

- **Per-subagent spans.** With beta traces on, a spawned subagent's `claude_code.llm_request` and `claude_code.tool` spans **nest under the parent `claude_code.tool` (Agent tool) span**, carrying `agent_id` / `parent_agent_id` — a real agent-trajectory trace, not just session metrics. There is **no dedicated "workflow phase" span**, but spans of agents spawned by a Workflow run carry `workflow.run_id` (prefixed `wf_`) and `workflow.name` attributes (user-authored names report as `custom` unless `OTEL_LOG_TOOL_DETAILS=1`), so run grouping needs no inference from Agent-tool nesting. Without beta traces you still get per-subagent attribution on metrics/log events (`query_source` = `main`/`subagent`/`auxiliary`, `agent.name`, token/cost) but no span waterfall.
- **GenAI conventions (partial):** CC uses its own `claude_code.*` span namespace, not the `invoke_agent` naming; the borrowed `gen_ai.*` attributes are listed in [CC-monitoring-telemetry-analysis.md](../configuration/CC-monitoring-telemetry-analysis.md#genai-attributes-and-export-defaults). The in-session `/workflows` progress view is a **TUI**, not OTel export.
- **Backends:** the output is standard **OTLP**, so any OTLP backend ingests it — Arize Phoenix, Pydantic Logfire, Grafana/Tempo, Honeycomb, Datadog, Langfuse. **None has a CC-specific integration for this OTLP output** (Langfuse's Claude Code integration reads transcripts through a `Stop` hook instead; see [CC-agent-teams-orchestration.md](CC-agent-teams-orchestration.md)) — it's generic OTLP, so you get the span waterfall but not bespoke CC topology rendering. Datadog's support for the GenAI semantic conventions (convention version v1.37 and up) parses the `gen_ai.*` attributes closest to CC-aware; Logfire's "zero-config CC" path is CC→Logfire-as-MCP-server, not Logfire parsing CC's OTel. Full platform + OTel-attribute detail: [agent-observability-methods-analysis.md](../../non-cc/protocols/agent-observability-methods-analysis.md).

## Disabling

Workflows run in the CLI, Desktop, IDE extensions, headless (`claude -p`), and the [Agent SDK][cc-agent-sdk]. Disable via *Dynamic workflows* off in `/config`, `"disableWorkflows": true` in settings, or `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. When disabled, bundled workflow commands are unavailable, the `ultracode` keyword stops triggering, and `ultracode` is removed from the `/effort` menu ([workflows][cc-workflows]).

## Relevance to this repo

- **Doc audits at scale** — a workflow could fan the `enforcing-doc-hierarchy` audit across all of `docs/` in one resumable run instead of turn-by-turn (Fork-Join ≈ `parallel()`, Context-Isolated Subagents ≈ `agent()` — see [CC-agentic-harness-patterns-analysis.md](CC-agentic-harness-patterns-analysis.md)).
- **Cross-checked research** — `/deep-research` is the canonical fan-out → verify → synthesize pattern this research catalog depends on.
- **Cost discipline** — a run can spend meaningfully more tokens than a conversation; the docs advise scoping to one directory / narrow question first and watching `/workflows` token totals.

## Cross-References

- [CC-tools-inventory.md](../configuration/CC-tools-inventory.md) — `WorkflowTool` / `WORKFLOW_SCRIPTS` feature gate (leak-derived name)
- [CC-agentic-harness-patterns-analysis.md](CC-agentic-harness-patterns-analysis.md) — harness patterns that map to `parallel()` / `agent()`
- [CC-agent-teams-orchestration.md](CC-agent-teams-orchestration.md) — the agent-teams alternative (a lead agent holds the plan)
- [CC-plans-as-skill-rule-templates.md](CC-plans-as-skill-rule-templates.md) — UltraPlan (cloud planning), no longer available (removed; see the doc for the replacement guidance)
- [CC-skills-adoption-analysis.md](CC-skills-adoption-analysis.md) — skills, the lighter alternative

## Sources

| Source | Content |
|---|---|
| [Dynamic workflows][cc-workflows] | Workflow tool, script API, ultracode triggers, limits, disabling |
| [Bundled workflows][cc-bundled] | The `/deep-research` table + walkthrough |
| [Watch the run][cc-watch] | `/workflows` progress view + key controls |
| [Manage runs][cc-manage] | Resume / pause / stop after launch |
| [Model configuration — effort][cc-effort] | ultracode effort setting definition and constraints |
| [Subagents][cc-subagents] | The worker primitive workflows orchestrate |
| [Run agents in parallel][cc-agents] | Subagents vs skills vs teams vs workflows |
| [Agent SDK overview][cc-agent-sdk] | Workflows on the SDK surface |
| [Headless mode][cc-headless] | `-p` skills/subagents/hooks behavior, `--bare`, background-agent wait cap |
| [Monitoring usage][cc-monitoring] | OTel signals (metrics/logs GA, traces beta), per-subagent span nesting, `gen_ai.*` attributes |
| [#743][issue-743] · runtime observation (CC 2.1.316, 2026-11-02; re-checked CC 2.1.319, Codespaces, 2026-11-09) | On-disk run record + journal layout per run outcome (undocumented) |
| [Tools reference — WebSearch][cc-tools-ref] | `/deep-research` dependency |

[cc-workflows]: https://code.claude.com/docs/en/workflows
[cc-bundled]: https://code.claude.com/docs/en/workflows#bundled-workflows
[cc-watch]: https://code.claude.com/docs/en/workflows#watch-the-run
[cc-manage]: https://code.claude.com/docs/en/workflows#manage-runs
[cc-effort]: https://code.claude.com/docs/en/model-config#adjust-effort-level
[cc-subagents]: https://code.claude.com/docs/en/sub-agents
[cc-agents]: https://code.claude.com/docs/en/agents
[cc-agent-sdk]: https://code.claude.com/docs/en/agent-sdk/overview
[cc-headless]: https://code.claude.com/docs/en/headless
[cc-monitoring]: https://code.claude.com/docs/en/monitoring-usage
[cc-tools-ref]: https://code.claude.com/docs/en/tools-reference#websearch-tool-behavior
[issue-743]: https://github.com/qte77/ai-agents-research/issues/743
