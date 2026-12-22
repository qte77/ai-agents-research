---
title: Hermes Agent Analysis
source: https://github.com/nousresearch/hermes-agent
purpose: Analysis of Hermes as a self-improving autonomous agent by Nous Research with multi-platform presence and skill creation.
created: 2026-04-09
updated: 2026-12-22
status: assess
---

**Details:** Open-source (MIT), active development by [Nous Research][nous] | **Version**: v1.0.8 (2026-12-20, checked 2026-12-22). Also runs on or integrates with: `cli`, `telegram`, `discord`, `slack`, `whatsapp`, `signal`, `email`, `simplex`.

## What It Is

Hermes is a **self-improving AI agent** by Nous Research that operates
autonomously across multiple platforms. It features a built-in learning loop for
autonomous skill creation, persistent user models, and cross-session conversation
search. Second-largest open always-on agent by star count after OpenClaw (275,448 stars, `gh api` 2026-12-22).

**Key distinction**: Unlike coding-focused agents (CC, Goose) or research agents
(Feynman), Hermes is a **general-purpose autonomous agent** with multi-platform
presence (7 messaging channels + CLI), self-improving skills, and scheduled task
execution.

## Core Architecture

### Self-Improvement Loop

1. Agent encounters complex task
2. Autonomously generates reusable skill
3. Skill refined during subsequent use
4. Agent-curated memory with periodic reinforcement nudges
5. FTS5 full-text search across past conversations

### Memory Design (Compared with Claude Code)

Documented in the [Hermes memory docs][hermes-mem] (read 2026-11-20; documented behaviour, not tested here).

- **Two small curated files**: `MEMORY.md` (agent notes, 2,200 characters) and `USER.md` (user profile, 1,375 characters) in `~/.hermes/memories/`, entries separated by `§`. A write over the limit errors and the agent must consolidate first; nothing auto-compacts.
- **Frozen snapshot**: loaded into the system prompt at session start (keeps the prompt cache valid); mid-session writes reach disk at once but show in the prompt only next session.
- **Recall by search, not by index**: all sessions go to a local SQLite store with FTS5; `session_search` returns stored messages without LLM summarisation.
- **Background review**: after a turn an agent pass may save memory or create skills, paced by `memory.nudge_interval` / `skills.creation_nudge_interval`. `write_approval` (default off) holds writes for `/memory approve` or `reject` outside the interactive CLI.
- **External providers run alongside**: RetainDB and ByteRover ship as plugins; Honcho, Hindsight, Mem0 and Supermemory are installable.

| Aspect | Hermes | Claude Code ([CC memory][cc-mem-doc]) | [§ 4 engines][fw-mem] (Mem0, Graphiti, Zep, ...) |
|---|---|---|---|
| Always-loaded budget | ~2.2k + ~1.4k characters, hard error when full | First 200 lines or 25 KB of `MEMORY.md` index, rest silently not loaded | Retrieved per query, no fixed resident set |
| Topic detail | None; use session search | Topic files read on demand | Vector / graph / temporal store |
| Past-conversation recall | FTS5 over raw messages | Transcripts exist; only the feature-flagged, source-derived Auto-Dream searches them, no built-in recall tool | Per-engine extraction and retrieval |
| Consolidation | Agent edits within the size cap; background review nudges | Auto-Dream between sessions (feature-flagged, source-derived) | Engine-side (invalidation, merging) |
| Write gate | Optional approval (`write_approval`) | Plain markdown, human-editable | Varies |
| Extension | Pluggable provider alongside built-in | No built-in plug-in point; community tools in [CC memory tooling](../../cc-community/CC-memory-tooling-landscape.md) | These are the providers |

Reading: Hermes and Claude Code share the "small always-loaded notes plus on-demand recall" shape; Hermes bounds the resident set by hard character caps and recalls by full-text search, Claude Code by an index with topic files. Anthropic's layered framing is summarised in [CC memory](../../cc-native/context-memory/CC-memory-system-analysis.md#anthropics-components-of-agent-memory-2026-11-06).

### Multi-Platform Presence (7 channels)

| Channel | Features |
|---------|----------|
| CLI | Primary interface |
| Telegram | Voice memo transcription |
| Discord | Server integration |
| Slack | Workspace integration |
| WhatsApp | Messaging |
| Signal | Encrypted messaging |
| Email | Unified gateway |

Cross-platform conversation continuity — context carries across channels.

> **Update (2026-06-27):** The channel roster has grown well past these seven
> since the early v0.8.0 baseline. The current [integrations index][hermes-int] (Hermes
> at v0.17.0 "The Reach Release", 2026-06-19; latest release now v1.0.8) lists 27+ messaging platforms —
> among them [SimpleX][simplex], Matrix, Mattermost, ntfy, and Microsoft Teams.
> [SimpleX][simplex] is the most privacy-preserving channel of the set: a
> decentralized messenger with **no user identifiers of any kind** and
> double-ratchet end-to-end encryption (AGPLv3), which Hermes reaches via SimpleX's
> bot/WebSocket client library. (The integrations index lists SimpleX; the release
> notes do not attribute it to a specific version.)

### Terminal Backends (6)

| Backend | Use Case |
|---------|----------|
| Local | Default execution |
| Docker | Containerized isolation |
| SSH | Remote server execution |
| Daytona | Cloud workspace (hibernation) |
| Singularity | HPC containers |
| Modal | Serverless (cost-optimized hibernation) |

### LLM Provider Support

[Nous Portal][nous], OpenRouter (200+ models), z.ai/GLM, Kimi/Moonshot, MiniMax,
OpenAI, custom endpoints. Model switching via `hermes model` command.

### Task Automation

Built-in cron scheduler with delivery to any platform. Subagent spawning for
parallel workstreams in isolated contexts.

## Always-on Teammate Agents

Hermes belongs to the category of always-on agents with their own computer that people reach through chat.
The products, projects, use cases, shared principles and trends are now in the
[always-on teammate agents landscape](always-on-teammate-agents-landscape.md).
Compared with the other open rows there, Hermes stands out for its self-improving skill loop. By stars it is
second only to OpenClaw (275,448 against 396,620, `gh api` 2026-12-22).

## Hermes Index (leaderboard)

The Nous Research community portal hosts a [Hermes Index][hermes-index] page, described on the page as an opinionated index of agentic capability
that runs inside Hermes Agent and reports task completion and cost per task across four suites; the page names the
suites as Hermes Bench, TerminalBench 4, TerminalBench Science and SkillsBench, and shows an average Index score and average
dollars per task per model (read 2026-12-03). Evidence level: vendor-run leaderboard, with
no method page read; the top row shows Claude Opus 5.5 at a 63.31 Index score (76.73 on Hermes Bench alone) and $4.99 per
task, a cost the page marks as provisional ("partial run or cost estimate, pending a full rerun").
The vLLM Semantic Router README calls its v0.4 release "Hermes"; that project is unrelated to Nous Research.

## Adoption Decision

| Dimension | Assessment |
|-----------|------------|
| **Use case** | General-purpose autonomous agent with multi-platform presence |
| **Self-improvement** | Autonomous skill creation and refinement |
| **Platforms** | CLI + 6 messaging channels |
| **Compute** | 6 terminal backends (local → serverless) |
| **Maturity** | Active (275,448 stars, v1.0.8; `gh api` 2026-12-22) |
| **License** | MIT |

**Strengths**: Large community (275,448 stars, 2026-12-22; second to OpenClaw). Self-improving skill loop (compare
[MOSS](moss-self-evolving-agent-analysis.md) and the
[skill-evolution landscape](../frameworks/agent-skill-evolution-research-landscape.md)). Broadest platform coverage (7 channels). 6 compute
backends from local to serverless. MIT licensed. [Skills Hub][skills-hub] for
community skill sharing.

**Risks**: v1.0.0 shipped 2026-12-08, and three patch releases followed by 2026-12-12; the 1.x line is young. General-purpose scope may mean shallow
specialization. Nous Research dependency for portal/models. Overlaps with GoClaw
on multi-channel deployment but different architecture.

## Cross-References

- [goclaw-analysis.md](../infrastructure/goclaw-analysis.md) — also multi-channel agent platform (Go, different architecture)
- [deerflow-analysis.md](../orchestrators/deerflow-analysis.md) — general-purpose agent harness (LangGraph, no messaging channels)
- [CC-community-skills-landscape.md](../../cc-community/CC-community-skills-landscape.md) — CC skill creation (manual vs Hermes autonomous)

## Sources

| Source | Content |
|---|---|
| [Hermes Agent repo][hermes] | Self-improving autonomous agent (275,448 stars, 2026-12-22) |
| [Hermes docs][hermes-docs] | CLI, config, messaging, security, tools, skills, memory |
| [Hermes memory docs][hermes-mem] | File sizes, snapshot injection, FTS5 session search, providers, review nudges |
| [Hermes integrations index][hermes-int] | Full channel roster (27+ platforms incl. SimpleX) |
| [SimpleX Chat repo][simplex] | Privacy-preserving messaging transport (no user identifiers; AGPLv3) — a Hermes channel |
| [Hermes Index][hermes-index] | Leaderboard description, four suites, top-row score and cost (marked provisional), read 2026-12-03 |

[hermes]: https://github.com/nousresearch/hermes-agent
[hermes-docs]: https://hermes-agent.nousresearch.com/docs/
[hermes-int]: https://hermes-agent.nousresearch.com/docs/integrations/
[simplex]: https://github.com/simplex-chat/simplex-chat
[nous]: https://nousresearch.com
[skills-hub]: https://agentskills.io/home
[hermes-mem]: https://hermes-agent.nousresearch.com/docs/user-guide/features/memory
[cc-mem-doc]: ../../cc-native/context-memory/CC-memory-system-analysis.md#auto-memory-architecture
[fw-mem]: ../frameworks/agent-frameworks-infrastructure-landscape.md#4-agent-memory-infrastructure
[hermes-index]: https://portal.nousresearch.com/bench
