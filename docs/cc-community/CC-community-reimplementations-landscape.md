---
title: CC Community Reimplementations Landscape
purpose: Survey of community reimplementations and educational deconstructions of Claude Code — cleanroom rebuilds, spec-derived ports, educational courses, and leak-derived alternatives.
status: research
created: 2026-04-04
updated: 2026-12-23
---

## Summary

Multiple community projects have reimplemented or deconstructed Claude Code's architecture following the March 2026 npm sourcemap exposure. These range from cleanroom educational rebuilds to direct forks of leaked source. This landscape doc catalogs them with provenance classification to guide citation decisions.

## Overview

| Repo | Language | Approach | Stars | License | Risk |
|------|----------|----------|-------|---------|------|
| [ultraworkers/claw-code][claw] | Rust 93% / Python 7% | Cleanroom | 194K | MIT | LOW |
| [Kuberwastaken/claurst][claurst] (CLAURST; renamed, old URL redirects) | Rust | Spec-derived | 10.3K (checked 2026-11-26) | GPL-3.0 | MEDIUM |
| [shareAI-lab/learn-claude-code][learn] | Python / TypeScript | Educational | 80.9K (checked 2026-11-26) | MIT | LOW |
| [Twigpine/openclaude][openclaude] (formerly Gitlawb) | TypeScript 99.7% | Leak-derived | 34.5K (checked 2026-11-26) | NOTICE: Anthropic-proprietary derived code; contributors' changes MIT where permissible | MEDIUM |
| [coder/claudecode.nvim][nvim] | Lua | Cleanroom | 3.2K (checked 2026-11-26) | MIT | LOW |
| [agentforce314/clawcodex][clawcodex] | TypeScript and Python (by bytes, checked 2026-11-26) | Leak-derived (inferred: README says "Based on Claude Code TypeScript source", which Anthropic does not publish; no leak named, read 2026-12-01) | 927 | MIT | MEDIUM |
| [razakiau/claude-code][zack] (formerly zackautocracy) | TypeScript | Leak-derived (snapshot) | 1.0K | — | **HIGH** |

## Provenance & Risk Classification

| Classification | Definition | Citation Policy |
|----------------|------------|-----------------|
| **Cleanroom** | Built from public docs and observed behavior only | Safe to cite and analyze |
| **Spec-derived** | Built from specifications that may include reverse-engineered details | Cite with provenance note; do not reproduce internal feature names as confirmed |
| **Educational** | Deconstructs architecture for learning; built from public behavior | Safe to cite |
| **Leak-derived** | Built from or containing alleged proprietary source code | Reference existence only; do not cite code or link to specific files |

## instructkr/claw-code

**Repo**: [ultraworkers/claw-code][claw] (formerly `instructkr/claw-code`; org renamed, old URL redirects) | **Stars**: 194.7K (checked 2026-11-26) | **License**: MIT | **Approach**: Cleanroom

Cleanroom reimplementation of an AI agent harness in Rust and Python. Described as the fastest repo to surpass 50K stars (2 hours after publication) (unverified).

**Architecture**: Rust workspace with modular crates (API client, runtime, tools, commands, plugins, CLI, LSP). Python workspace for porting infrastructure and parity auditing.

**Key features**: Interactive REPL, OAuth and multi-provider API abstraction, plugin system with hook pipelines, session state compaction, Model Context Protocol (MCP) orchestration.

**Note**: Repository describes itself as studying a different AI agent harness system, not explicitly Claude Code. Temporary ownership transfer noted with maintenance continuing at a parity repo.

## Kuberwastaken/claurst (CLAURST)

**Repo**: [Kuberwastaken/claurst][claurst] (formerly `Kuberwastaken/claude-code`) | **Stars**: 10.3K (checked 2026-11-26) | **License**: GPL-3.0 | **Version**: v0.2.1 (2026-10-26) | **Approach**: Spec-derived

Two-phase clean-room project by Kuber Mehta: (1) an AI agent analyzed the leaked source and produced behavioral **specs** (`spec/`), (2) a separate AI agent implemented from specs alone in idiomatic Rust (`src-rust/`). Claims 100% behavioral coverage. Claims legal precedent via Phoenix Technologies v. IBM (1984) clean-room pattern. The README doubles as the **most detailed public technical breakdown** of CC internals from the `@anthropic-ai/claude-code@2.1.88` npm sourcemap exposure (2026-03-31).

### Documented Features (unverified internal feature names)

| Feature | Details |
|---------|---------|
| **BUDDY** | Tamagotchi companion: 18 species via Mulberry32 PRNG (seed: `userId` + `'friend-2026-401'`). Rarity tiers (Common 60% → Legendary 1%), 1% shiny chance. 5 stats (DEBUGGING, PATIENCE, CHAOS, WISDOM, SNARK). ASCII sprites, soul prompt. `/buddy` shipped v2.1.89 (April 1, 2026) |
| **KAIROS** | Always-on proactive assistant: tick engine with 15-second blocking budget, max 2 proactive messages per evaluation. Append-only daily logs. Brief output mode. 3 exclusive tools: `SendUserFile`, `PushNotification`, `SubscribePR`. Feature flags: `PROACTIVE` + `KAIROS` (both disabled) |
| **Auto-Dream** | Background memory consolidation: three-gate trigger (24h + 5 sessions + lock), four phases (Orient → Gather Signal → Consolidate → Prune & Index). Read-only bash. Forked subagent. Telemetry: `tengu_auto_dream_fired/completed/failed` |
| **Coordinator Mode** | Multi-agent orchestration via `CLAUDE_CODE_COORDINATOR_MODE=1`. Four phases: Research → Synthesis → Implementation → Verification. Shared scratchpad (`tengu_scratch`). UDS Inbox for inter-session IPC. `<task-notification>` XML protocol. Anti-lazy-delegation prompt rule |
| **UltraPlan** | Cloud-offloaded planning: remote CCR session running Opus 4.6, 30-min budget, 3s polling. `__ULTRAPLAN_TELEPORT_LOCAL__` sentinel. **Officially documented, then removed**: [code.claude.com/docs/en/ultraplan][ultraplan] now states the research preview is no longer available and points to plan mode or cloud sessions (checked 2026-11-26) |
| **Undercover Mode** | Prevents `USER_TYPE === 'ant'` employees from leaking codenames in public commits. No force-OFF. Suppresses: animal codenames (Capybara, Tengu, Fennec), unreleased model versions, internal tooling names, "Claude Code" attribution |
| **Penguin Mode** | Fast mode internal codename. API endpoint: `api/claude_code_penguin_mode`. Kill switch: `tengu_penguins_off`. Config: `penguinModeOrgEnabled` |

### Additional Coverage

- **40+ tool registry** including internal-only tools (ConfigTool, TungstenTool, SuggestBackgroundPRTool) and feature-gated tools — cross-ref: [CC-tools-inventory.md](../cc-native/configuration/CC-tools-inventory.md)
- **15 API beta headers** (unverified: third-party count) including unreleased: `redact-thinking`, `afk-mode`, `advisor-tool`, `token-efficient-tools` — `advisor-tool` has since shipped as the beta header `advisor-tool-2026-03-01`; see [CC-advisor-tool-analysis.md](../cc-native/configuration/CC-advisor-tool-analysis.md)
- **12 compile-time feature flags** (PROACTIVE, KAIROS, DAEMON, BRIDGE_MODE, VOICE_MODE, COORDINATOR_MODE, BUDDY, etc.)
- **Upcoming models**: Capybara v2 (with fast tier, 1M context), Opus 4.7, Sonnet 4.8 referenced in code (unverified third-party claim)
- **System prompt architecture**: `SYSTEM_PROMPT_DYNAMIC_BOUNDARY` marker splitting static (cacheable) vs dynamic (per-user) sections
- **Model codename history**: Fennec→Opus, Sonnet 1M→Sonnet 4.5→Sonnet 4.6
- **Computer Use "Chicago"**: `@ant/computer-use-mcp`, screenshot/click/keyboard, Max/Pro gated

### Provenance Assessment

Despite the "clean-room" claim, the specs were **AI-generated from leaked source** — the separation is AI-to-AI, not human-to-human. The GPL-3.0 license does not resolve the underlying IP question. Feature names and specs are reverse-engineered from the `@anthropic-ai/claude-code@2.1.88` npm sourcemap exposure ([2026-03-31][register-leak]; the version number is not named by that article, unverified there). Do not treat these as confirmed CC features in other docs.

## shareAI-lab/learn-claude-code

**Repo**: [shareAI-lab/learn-claude-code][learn] | **Stars**: 80.9K (checked 2026-11-26) | **License**: MIT | **Approach**: Educational

Comprehensive educational project teaching "harness engineering" — building infrastructure for AI agents to operate in specific domains. Deconstructs CC architecture through progressive sessions (the README's canonical track is now s01–s17; an older 12-session track is kept as legacy).

**Sessions** (s01–s17 in the current track; s01–s12 earlier): Basic agent loops → tools → planning → context management → task systems → multi-agent team coordination.

**Platform**: Interactive Next.js web interface, docs in EN/CN/JP.

**Philosophy**: "Prompt plumbing agents are the fantasy of programmers who don't train models." Focus on harness engineering, not prompt-chaining.

**Companion projects**: Kode-cli (open-source agent CLI), Kode-agent-sdk (embeddable agent library), claw0 (always-on assistant patterns).

## Twigpine/openclaude

**Repo**: [Twigpine/openclaude][openclaude] (formerly `Gitlawb/openclaude`; old URL redirects) | **Stars**: 34.5K (checked 2026-11-26) | **License**: not plain MIT: its LICENSE file is a NOTICE saying the code is derived from Anthropic's proprietary Claude Code and that contributors' changes are MIT "where legally permissible" (GitHub reports no SPDX match; read 2026-11-22) | **Version**: v0.37.0 (2026-11-17) | **Approach**: Leak-derived

Open-source multi-provider CLI derived from the March 2026 Claude Code source exposure. Strips telemetry and adds provider-agnostic functionality.

**Multi-provider support**: Anthropic (Bedrock/Vertex), OpenAI and OpenAI-compatible endpoints, Google Gemini, GitHub Models (retired by GitHub on 2026-07-30), DeepSeek, Groq, Mistral, Ollama, Xiaomi MiMo, OpenCode Zen/Go. Provider selection via `/provider` command or environment variables.

**Features**: Bash/file tools, grep/glob, slash commands, MCP integration, web search (DuckDuckGo/Firecrawl), per-task agent routing for cost optimization, and a headless gRPC server mode for embedding in other apps.

**Provenance note**: Explicitly acknowledges derivation from leaked source. "Not an authorized fork or open-source release by Anthropic." Claude remains trademarked by Anthropic. About 1,477 commits (checked 2026-11-26), actively maintained.

## coder/claudecode.nvim

**Repo**: [coder/claudecode.nvim][nvim] | **Stars**: 3.2K (checked 2026-11-26) | **License**: MIT | **Version**: v0.4.0 (2026-11-09) | **Approach**: Cleanroom

Pure Lua Neovim plugin that reverse-engineered the Claude Code IDE integration protocol (WebSocket JSON-RPC 2.0 / MCP). Achieved 100% compatibility with the VS Code extension protocol without accessing proprietary source.

**Key contribution**: First public documentation of the IDE integration protocol — WebSocket transport (not SSE despite `CLAUDE_CODE_SSE_PORT` name), per-session auth tokens at `~/.claude/ide/<port>.lock`, localhost-only binding, and the complete tool interface (selection tracking, native diff, file context).

**Provenance note**: Built entirely from observed behavior and public API contracts. No leaked source involved.

Cross-ref: [CC-ide-integration-protocol.md](../cc-native/configuration/CC-ide-integration-protocol.md)

## agentforce314/clawcodex (ClawCodex)

**Repo**: [agentforce314/clawcodex][clawcodex] | **Stars**: 927 (`gh api`, checked 2026-11-26) | **License**: MIT | **Approach**: Leak-derived (inferred)

Production-oriented Python rebuild of a Claude Code-style agent harness, described as "real architecture, reliable CLI agent" with new features released weekly. ~233,520 lines across 1,093 Python files (Python 3.10+), accessed 2026-06-16.

**Architecture**: Interactive REPL with optional Textual UI, streaming agent loop, skill-based command system (SKILL.md format), session persistence, and multi-turn tool-calling loops.

**Tools**: 30+ tools organized by category — file operations (Read, Write, Edit, Glob, Grep), Bash execution, web interactions (WebFetch, WebSearch), task management (TodoWrite, TaskManager), and agent tools (Agent, Brief, Team).

**Multi-LLM support**: Anthropic, OpenAI, Zhipu GLM, Minimax, OpenRouter, DeepSeek — a significant departure from the original's Claude-only model support.

**Benchmarks (self-reported)**: the repository README now reports Terminal-Bench 2.1 at 80.9% (72 of 89 tasks, pass@1) on Claude Opus 5, and an `/eco` mode that cut Bash-output tokens by 80% (92,989 → 17,767 across 27 replayed command outputs) (README, read 2026-11-22). The SWE-bench Verified figure the June README gave is no longer stated there.

**Provenance note**: Leak-derived by inference, not cleanroom. The README (read 2026-12-01) says the project was "Ported from the TypeScript reference implementation" and is "Based on Claude Code TypeScript source". Anthropic's public `anthropics/claude-code` repository holds plugins, mods, examples and scripts but no CLI source tree (top level checked 2026-12-01), and the source was otherwise exposed only through the March 2026 npm sourcemap this landscape opens with, so this fits the "built from alleged proprietary source code" definition better than "specifications"; the README itself names no leak, and the TypeScript files in the repository at HEAD are its own UI packages, not a copy of that source (checked 2026-12-01). This doc earlier listed it as a "self-described cleanroom rebuild with no stated derivation from leaked source", but the README does not use the word cleanroom. Reference existence and architectural observations only; do not cite code or link to specific files. MEDIUM risk for citation, as for openclaude: an inferred derivation, with no snapshot of the source in the repository, ranks below razakiau's HIGH source snapshot.

**Adoption**: **Assess** — Benchmark numbers are self-reported, and 927 stars and no external validation of its benchmark methodology warrant monitoring before deeper integration. The multi-LLM angle distinguishes it from other reimplementations in this landscape.

## zackautocracy/claude-code

**Repo**: [razakiau/claude-code][zack] (formerly `zackautocracy/claude-code`; old URL redirects) | **Stars**: 1.0K | **Approach**: Leak-derived (snapshot)

Read-only source snapshot from the `@anthropic-ai/claude-code@2.1.88` npm sourcemap exposure ([2026-03-31][register-leak]; the version number is not named by that article, unverified there). Not a reimplementation — a navigable archive maintained for *"educational, defensive security research, and software supply-chain analysis"* by a university student (autocracy101).

Powers [ccunpacked.dev][ccunpacked] — a visual architecture explorer with interactive codebase tiles, agent loop walkthrough, tool/command catalogs, and hidden features documentation.

**Provenance note**: Contains alleged proprietary source (~512K LOC TypeScript, ~1,906 files). Reference existence and architectural observations only; do not cite code.

Cross-ref: [CC-reverse-engineering-landscape.md](CC-reverse-engineering-landscape.md) — ccunpacked.dev visual guide entry

## Cross-References

- [CC-community-tooling-landscape.md](CC-community-tooling-landscape.md) — community dev tooling (RTK, everything-claude-code)
- [CC-community-plugins-landscape.md](CC-community-plugins-landscape.md) — community plugin catalogs
- [CC-reverse-engineering-landscape.md](CC-reverse-engineering-landscape.md) — ccunpacked.dev and other RE tools
- [CC-sandboxing-analysis.md](../cc-native/sandboxing/CC-sandboxing-analysis.md) — what reimplementations may miss in sandbox behavior
- [CC-tools-inventory.md](../cc-native/configuration/CC-tools-inventory.md) — internal/gated tools appendix (sourced from CLAURST)
- [CC-memory-system-analysis.md](../cc-native/context-memory/CC-memory-system-analysis.md) — Auto-Dream section
- [CC-agent-teams-orchestration.md](../cc-native/agents-skills/CC-agent-teams-orchestration.md) — UDS Inbox and Coordinator Mode
- [agent-transports-ipc-landscape.md](../non-cc/protocols/agent-transports-ipc-landscape.md#transports-and-their-documented-users) — Unix domain sockets, named pipes and the IDE WebSocket beside other agent transports
- [CC-plans-as-skill-rule-templates.md](../cc-native/agents-skills/CC-plans-as-skill-rule-templates.md) — UltraPlan section

## Not included

Entries removed under the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| leaked-claude-code/leaked-claude-code | Criterion 1: no usable artifact; the repo returns 404 (`gh api` 2026-11-22). Its only role here was an excluded alleged-source mirror. Reassess: never; kept only to record the exclusion | 2026-11-22 | — (the repo returns 404; its former URL was `github.com/leaked-claude-code/leaked-claude-code`) |

## Sources

| Source | Content |
|---|---|
| [instructkr/claw-code][claw] | Cleanroom Rust/Python reimplementation |
| [Kuberwastaken/claude-code][claurst] | Spec-derived Rust reimplementation (CLAURST) |
| [shareAI-lab/learn-claude-code][learn] | Educational harness engineering course |
| [Twigpine/openclaude][openclaude] | Multi-provider CLI (leak-derived) |
| [coder/claudecode.nvim][nvim] | Cleanroom Neovim IDE integration (Lua, MIT) |
| [agentforce314/clawcodex][clawcodex] | Python reimplementation (leak-derived, inferred); Terminal-Bench and token-compression results, tool inventory, multi-LLM support |
| [razakiau/claude-code][zack] | Source snapshot powering ccunpacked.dev (leak-derived) |

[claw]: https://github.com/ultraworkers/claw-code
[claurst]: https://github.com/Kuberwastaken/claurst
[learn]: https://github.com/shareAI-lab/learn-claude-code
[openclaude]: https://github.com/Twigpine/openclaude
[nvim]: https://github.com/coder/claudecode.nvim
[clawcodex]: https://github.com/agentforce314/clawcodex
[zack]: https://github.com/razakiau/claude-code
[ccunpacked]: https://ccunpacked.dev/
[ultraplan]: https://code.claude.com/docs/en/ultraplan
[register-leak]: https://www.theregister.com/2026/03/31/anthropic_claude_code_source_code/
