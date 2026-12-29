# Non-CC Agent and Orchestrator Analyses

Standalone analyses of coding agents and orchestration tools beyond Claude Code.

## Orchestrators

| Document | Type | Headless | Open Source |
|---|---|---|---|
| [orchestrators-landscape.md](orchestrators/orchestrators-landscape.md) | Landscape: the five orchestrators by coordination shape, state hand-off and escalation; Claude Code primitives vs non-CC equivalents; multi-agent failure modes (MAST and 2026 papers); AgentRun beyond the five | — | — |
| [air-analysis.md](orchestrators/air-analysis.md) | JetBrains Air (GUI) | No | No |
| [deerflow-analysis.md](orchestrators/deerflow-analysis.md) | ByteDance DeerFlow (LangGraph) | Yes | Yes (MIT) |
| [omnigent-analysis.md](orchestrators/omnigent-analysis.md) | Omnigent (Databricks/Neon meta-harness; unifies Claude Code, Codex, Pi, custom agents) | Yes | Yes (Apache-2.0) |
| [qm-analysis.md](orchestrators/qm-analysis.md) | QM (Y Combinator; multiplayer, multi-scope agent harness for Slack + web; harness-agnostic across Pi/OpenCode/Codex/Claude Code) | No | Yes (MIT) |
| [raven-analysis.md](orchestrators/raven-analysis.md) | Raven (EverMind-AI "harness of harnesses"; multi-agent orchestrator with benchmark-gated self-evolution loop, EverOS memory, SkillForge) | Yes | Yes (Apache-2.0) |

## Agents

| Document | Type | Headless | Open Source |
|---|---|---|---|
| [goose-analysis.md](agents/goose-analysis.md) | Goose (AAIF; MCP co-creator, reference impl) | Yes | Yes (Apache-2.0) |
| [feynman-analysis.md](agents/feynman-analysis.md) | Companion AI Feynman (research agent, multi-agent investigation) | Yes | Yes (MIT) |
| [hermes-agent-analysis.md](agents/hermes-agent-analysis.md) | Nous Research Hermes (self-improving, multi-platform, 275K stars) | Yes | Yes (MIT) |
| [always-on-teammate-agents-landscape.md](agents/always-on-teammate-agents-landscape.md) | Landscape: always-on teammate agents with their own computer, reached through chat — hosted (Grok Bot, Muse, Claude Duet, dots, Cue, Devin Bots) and open (OpenClaw, Hermes, nanobot, ZeroClaw, NanoClaw and others); OpenClaw security model and advisories, use cases, principles, 2026-H2 trends | — | Mixed |
| [rowboat-analysis.md](agents/rowboat-analysis.md) | Rowboat (AI coworker, knowledge graph from comms) | No | Yes (Apache-2.0) |
| [github-copilot-cli-analysis.md](agents/github-copilot-cli-analysis.md) | GitHub Copilot CLI (terminal agent, same harness as Copilot coding agent) | Yes | No (proprietary) |
| [github-copilot-cloud-agent-analysis.md](agents/github-copilot-cloud-agent-analysis.md) | GitHub Copilot on github.com: cloud agent, automations (schedule/issue/PR triggers), MCP config (GitHub + Playwright MCP by default), AGENTS.md/CLAUDE.md instructions, automatic code review | No (hosted) | No (proprietary) |
| [odysseus-analysis.md](agents/odysseus-analysis.md) | Odysseus (self-hosted all-in-one AI workspace: chat, agents, research, email, calendar) | Yes | Yes (AGPL-3.0) |
| [databricks-genie-analysis.md](agents/databricks-genie-analysis.md) | Databricks Genie One (agentic data coworker; Genie Ontology semantic graph + Genie Agents) | Partial (Slack/Teams/mobile) | No (proprietary; OSS lakehouse base) |
| [apache-maka-analysis.md](agents/apache-maka-analysis.md) | Apache Maka (Incubating; local-first, event-sourced agent workspace — "the log is the runtime"; Desktop/TUI/CLI) | Partial | Yes (Apache-2.0; ASF podling, no approved release yet) |
| [openworker-analysis.md](agents/openworker-analysis.md) | OpenWorker (local-first desktop AI coworker with tiered approvals and an OpenShell sandbox; Harness SDK in TypeScript and Rust) | Partial | Yes (MIT) |
| [qwenpaw-analysis.md](agents/qwenpaw-analysis.md) | QwenPaw (AgentScope + Qwen; self-hosted personal AI assistant, multi-channel, three-tier memory) | Partial | Yes (Apache-2.0) |
| [moss-self-evolving-agent-analysis.md](agents/moss-self-evolving-agent-analysis.md) | MOSS (HKGAI, on OpenClaw; self-evolving assistant that rewrites its own TypeScript source via a 7-stage benchmark-gated pipeline) | Yes | Yes (Apache-2.0; OpenClaw vendored MIT) |
| [openresearch-analysis.md](agents/openresearch-analysis.md) | OpenResearch (alphaXiv; local-first, git-native workspace turning coding agents into autonomous research/experiment agents) | Yes | Yes (MIT) |
| [octop-analysis.md](agents/octop-analysis.md) | Octop (TencentCloud; self-hosted multi-user, multi-agent assistant — single-process LangGraph harness, AgentTeams Beta coordinator, outbound ACP delegation to Claude Code/OpenCode/CodeBuddy/Codex) | Yes | Yes (MIT) |
| [microsoft-365-copilot-analysis.md](agents/microsoft-365-copilot-analysis.md) | Microsoft 365 Copilot (Copilot in SharePoint Skills, Copilot Studio, Work IQ, Agent 365 governance; EU Data Boundary residency, contractual postures, encryption, operational scenarios, guardrails for agent skills, pricing pointers, training and certification; first-party fact-check + practitioner how-to) | No (hosted) | No (proprietary) |
| [microsoft-365-copilot-agents-analysis.md](agents/microsoft-365-copilot-agents-analysis.md) | Microsoft 365 Copilot agent surfaces (Copilot Cowork, Copilot Code/Autopilot, Copilot Managed Runtime, declarative agents, Researcher/Analyst, build-path SDKs, Graph Copilot APIs, SPFx UX components; first-party read) | No (hosted) | No (proprietary) |
| [skill-recorder-analysis.md](agents/skill-recorder-analysis.md) | Microsoft Skill Recorder (desktop app; records or imports a screen session, reconstructs it via the GitHub Copilot CLI into a reusable Skill or scheduled Automation for Scout/Cowork/Copilot Studio) | No (desktop) | Yes (MIT) |
| [computer-use-agents-landscape.md](agents/computer-use-agents-landscape.md) | Landscape: computer-use agents — Claude computer use tool, Claude Desktop and Cowork (beta on Team/Enterprise), OpenAI and Gemini computer-use tools, open models (Agent S, OpenCUA, UI-TARS), OSWorld-Verified and OSWorld 2.0 results dated 2026-11-19, screenshot vs accessibility-tree input, safety | — | Mixed |
| [browser-agents-landscape.md](agents/browser-agents-landscape.md) | Landscape: browser agents — agentic browsers, Claude in Chrome vs Chrome DevTools MCP vs Playwright MCP, WebMCP (W3C community-group draft, origin trials), hosted agent browsers, browser benchmarks dated 2026-11-19, record-and-replay and self-healing automation, QA agents, prompt injection from web content | — | Mixed |
| [salesforce-agentforce-analysis.md](agents/salesforce-agentforce-analysis.md) | Salesforce Agentforce 360 (Agentforce Builder, Agent Script, Agentforce DX, Data 360, Headless 360, Agentforce Registry, MuleSoft Agent Fabric; Claude via Amazon Bedrock inside the Salesforce trust boundary/Claudeforce; Flex Credits rate card, EU Operating Zone, data-masking behavior for agents; Copilotforce and Microsoft's Salesforce integrations, AgentExchange, Einstein lineage, licences and roles; first-party fact-check) | No (hosted) | No (proprietary; Agent Script authoring toolchain Apache-2.0, runtime excluded) |
| [microsoft-agent-stack-analysis.md](agents/microsoft-agent-stack-analysis.md) | Microsoft agent stack: Foundry Agent Service, Copilot Studio, Agent Builder, declarative agents, Agent 365, Frontier programs, computer-using agents, Microsoft IQ grounding layers; "what each name is" table, roles, identity, Microsoft 365 licences incl. E7, dated status | Cloud | No |
| [aws-agent-stack-analysis.md](agents/aws-agent-stack-analysis.md) | AWS agent stack: Bedrock AgentCore (Runtime, Gateway, Identity, Memory, Registry), Bedrock Agents (classic), Amazon Quick, Claude paths, IAM roles, IdP, licences, regions, dated status | Cloud | No |
| [google-cloud-agent-stack-analysis.md](agents/google-cloud-agent-stack-analysis.md) | Google Cloud agent stack: Gemini Enterprise Agent Platform (formerly Vertex AI; Agent Runtime, ADK, Agent Identity, Registry and Gateway), Gemini Enterprise seats, Claude paths, roles, IdP, licences, regions, dated status | Cloud | Partial (ADK Apache-2.0) |
| [oracle-cloud-agent-stack-analysis.md](agents/oracle-cloud-agent-stack-analysis.md) | Oracle agent stack: OCI Generative AI Agents and Enterprise AI Agents, AI Agent Studio for Fusion Applications; OCI IAM verbs and resource types, Fusion duty roles, licences (planned Custom AI Agent subscription), Claude availability, MCP/A2A, regions, dated status | Cloud | No |
| [ibm-agent-stack-analysis.md](agents/ibm-agent-stack-analysis.md) | IBM agent stack: watsonx Orchestrate and its ADK, Claude via Bedrock (preview), MCP/A2A, identity and connections, MAU-based plans, regions, dated status | Cloud / on-prem | Partial (ADK MIT) |
| [alibaba-cloud-agent-stack-analysis.md](agents/alibaba-cloud-agent-stack-analysis.md) | Alibaba Cloud agent stack: Model Studio (Bailian) apps, AgentRun, AgentBay / Agent Sandbox, Agent Identity, Qwen-Agent; RAM policies, licences (pay-as-you-go, Token Plan Team), Claude availability, regions, dated status | Cloud | Partial (Qwen-Agent Apache-2.0) |
| [world-models-landscape.md](agents/world-models-landscape.md) | Landscape: world models for agents — World Labs Atlas (now AMD; hosted, MCP server, weights planned early 2027), Genie 4, Cosmos 3, V-JEPA 2-AC, Runway GWM-1, HunyuanWorld-Voyager, Matrix-Game; trajectory and estate fit | Mixed | Mixed |

## Coding Agents & IDEs

Terminal/CLI agents and agentic IDEs beyond Claude Code — the former "Planned" backlog, now analyzed (access date 2026-06-16; Gemini CLI and Antigravity re-checked 2026-11-18).

| Document | Type | Headless | Open Source |
|---|---|---|---|
| [cline-analysis.md](coding-agents/cline-analysis.md) | Cline (autonomous coding agent; VS Code, CLI, SDK) | Yes | Yes (Apache-2.0) |
| [opencode-analysis.md](coding-agents/opencode-analysis.md) | opencode (terminal agent; TUI + headless CLI, 75+ providers) | Yes | Yes (MIT) |
| [codebuff-analysis.md](coding-agents/codebuff-analysis.md) | Codebuff (terminal agent; shut down 2026-12-01, succeeded by the free Freebuff) | Yes | Yes (Apache-2.0) |
| [gemini-cli-analysis.md](coding-agents/gemini-cli-analysis.md) | Gemini CLI (Google; no longer served for free, AI Pro, AI Ultra or Google One users since 2026-06-18, replaced by Antigravity CLI; Standard/Enterprise on a separate deprecation schedule per the Code Assist FAQ; re-checked 2026-11-18) — **Hold** | Yes | Yes (Apache-2.0) |
| [cursor-analysis.md](coding-agents/cursor-analysis.md) | Cursor, now Grok Build (GUI AI editor, VS Code fork; Composer agent + CLI; rename read 2026-12-07) | Partial | No |
| [antigravity-analysis.md](coding-agents/antigravity-analysis.md) | Google Antigravity (agent-first IDE + CLI; preview) | Partial | No |
| [kiro-analysis.md](coding-agents/kiro-analysis.md) | Kiro (AWS spec-driven agentic IDE) | Partial | No |
| [codex-cli-analysis.md](coding-agents/codex-cli-analysis.md) | OpenAI Codex CLI (terminal agent; sandbox, headless CI) | Partial | Yes (Apache-2.0) |
| [vscode-copilot-chat-analysis.md](coding-agents/vscode-copilot-chat-analysis.md) | VS Code Copilot Chat (GA agent mode) | No | Yes (MIT) |
| [devin-cli-analysis.md](coding-agents/devin-cli-analysis.md) | Devin CLI (Cognition; local agent + cloud handoff) | Partial | No |
| [windsurf-analysis.md](coding-agents/windsurf-analysis.md) | Windsurf (now Devin Desktop; Cognition-acquired) | No | No |
| [aider-analysis.md](coding-agents/aider-analysis.md) | Aider (OSS terminal pair-programmer; git-native, multi-LLM) | Yes | Yes (Apache-2.0) |
| [amazon-q-developer-analysis.md](coding-agents/amazon-q-developer-analysis.md) | Amazon Q Developer (CLI + IDE; deprecated 2026-04-30 → Kiro) — **Hold** | Partial | Yes (Apache-2.0 / MIT CLI) |
| [codebuddy-analysis.md](coding-agents/codebuddy-analysis.md) | CodeBuddy (Tencent Cloud AI coding agent; IDE + CLI) | Yes | No |
| [kilo-code-analysis.md](coding-agents/kilo-code-analysis.md) | Kilo Code (OSS agentic coding; VS Code/JetBrains/CLI, 500+ models) | Yes | Yes (MIT) |
| [trae-analysis.md](coding-agents/trae-analysis.md) | Trae (ByteDance VS Code-based agentic IDE) | No | No |
| [kimi-code-analysis.md](coding-agents/kimi-code-analysis.md) | Kimi Code (Moonshot terminal agent; Kimi K2.7-Code) | Yes | Yes (MIT) |
| [amp-analysis.md](coding-agents/amp-analysis.md) | Amp (Sourcegraph terminal-first multi-model agent) | Yes | No |
| [pi-analysis.md](coding-agents/pi-analysis.md) | Pi (minimal terminal coding agent CLI, 15+ providers; Omnigent harness) | Yes | Yes (MIT) |
| [deepcode-analysis.md](coding-agents/deepcode-analysis.md) | DeepCode (HKUDS; open agentic coding harness, Paper2Code origin, Loop Engineering; CLI/Desktop/Web/TUI) | Partial | Yes (MIT) |
| [deepseek-harness-analysis.md](coding-agents/deepseek-harness-analysis.md) | DeepSeek Harness (`dsh`; plugin-native "everything-is-a-plugin" harness; developer preview) | Partial | Yes (MIT) |
| [goal-loops-landscape.md](coding-agents/goal-loops-landscape.md) | Goal loops across coding agents (`/goal` in Codex, Antigravity, Kiro, Copilot CLI, Cursor; VS Code Advanced Autopilot; Stop-style hooks) | n/a | n/a |
| [coding-agents-comparison-landscape.md](coding-agents/coding-agents-comparison-landscape.md) | 15 coding agents and harnesses compared from vendor docs (2026-11-22): image, PDF, video and voice input; model access and billing; terminal-native agent environments (Warp, Wave, iTerm2) | n/a | n/a |
| [prime-agent-analysis.md](coding-agents/prime-agent-analysis.md) | Prime Agent (Prime Intellect; self-improving coding harness on the Recursive Language Model abstraction) | Yes | Yes (MIT) |
| [zed-analysis.md](coding-agents/zed-analysis.md) | Zed (Rust editor; Zed Agent, external agents incl. Claude Agent SDK over ACP, terminal threads; ACP spec) | No | Yes (GPL-3.0-or-later + Apache-2.0) |

## Knowledge Management

| Document | Type | Headless | Open Source |
|---|---|---|---|
| [karpathy-llm-kb-analysis.md](knowledge-management/karpathy-llm-kb-analysis.md) | Karpathy LLM Knowledge Base (markdown-first wiki) | Yes | Gist only |
| [deepwiki-analysis.md](knowledge-management/deepwiki-analysis.md) | DeepWiki (Cognition/Devin auto-generated repo wikis + chat Q&A) | No (hosted) | No |
| [onyx-analysis.md](knowledge-management/onyx-analysis.md) | Onyx (DanswerAI, Inc.; self-hostable company knowledge/context layer: 50+ connectors, agentic RAG, MCP server for coding agents) | Yes (self-host) | Open core (MIT + `ee/` Enterprise License) |
| [repo-to-docs-tools-landscape.md](knowledge-management/repo-to-docs-tools-landscape.md) | Repo-to-docs AI tools catalog (DeepWiki, Code2Tutorial, Understand Anything); multi-platform | — | Mixed |
| [research-agents-landscape.md](knowledge-management/research-agents-landscape.md) | Research/discovery agents catalog (STORM, GPT-Researcher, Elicit, FutureHouse, OpenScholar, PaperQA2) + mapping to CC's /deep-research harness | — | Mixed |
| [open-knowledge-format-analysis.md](knowledge-management/open-knowledge-format-analysis.md) | Open Knowledge Format (Google Cloud agent-readable data-catalog spec, v0.2) | — (spec) | Yes (Apache-2.0) |
| [opennote-analysis.md](knowledge-management/opennote-analysis.md) | Opennote (AI tutor in notes; video lessons; YC S25, Llama-backed) | No (hosted) | Partial (MIT SDKs; closed core) |
| [knowledge-organisation-methods-landscape.md](knowledge-management/knowledge-organisation-methods-landscape.md) | Knowledge-organisation methods (maps of content, backlinks, Zettelkasten, PARA, Diátaxis, Obsidian, Logseq) and frontmatter schemas compared | n/a | n/a |

## Reference & Background

| Document | Topic | Access |
|---|---|---|
| [intro-autonomous-robots-analysis.md](reference/intro-autonomous-robots-analysis.md) | Introduction to Autonomous Robots (open textbook, MIT Press) | Open access |
| [harnessx-analysis.md](reference/harnessx-analysis.md) | HarnessX — composable/evolvable agent harness foundry (arXiv 2606.14249) | Preprint (code TBD) |
| [karpathy-agentic-coding-analysis.md](reference/karpathy-agentic-coding-analysis.md) | Karpathy's agentic-coding arc (vibe coding → Software 3.0 / autonomy slider → agentic engineering) | Blog + talks |
| [ecdysis-analysis.md](reference/ecdysis-analysis.md) | Ecdysis — failure-aggregation training method for self-evolving LLM-agent runtime harnesses (arXiv:2609.11677) | Preprint + reference impl (unlicensed) |
| [frognano-analysis.md](reference/frognano-analysis.md) | FrogNano — 4B coding agent trained via RL-only online task synthesis (Microsoft Research Montréal, arXiv:2609.07925) | Preprint (no code/weights released) |
| [shepherd-analysis.md](reference/shepherd-analysis.md) | Shepherd — reversible, Git-like execution traces for meta-agent inspect/fork/replay/revert (arXiv:2605.10913) | Preprint + code (MIT) |
| [weco-aide-recursive-self-improvement-analysis.md](reference/weco-aide-recursive-self-improvement-analysis.md) | AIDE² — Weco AI's outer-loop-rewrites-inner-loop recursive self-improvement experiment (100 iterations); also covers RRSI (Google, code available), ROFT (arXiv 2609.35741, paper only, code release promised upon acceptance), FineEnvs multi-harness RL training (OpenEnv/Harbor/TRL, Apache-2.0 companion repo), and the agentic meta-reasoning paper (arXiv 2609.38147, paper only) | Blog + arXiv technical reports + HF Space (mixed, no public code found for AIDE²/ROFT/meta-reasoning) |
| [poolside-laguna-analysis.md](reference/poolside-laguna-analysis.md) | Poolside Laguna S 2.1 — 118B-MoE frontier agentic-coding model, 1M-token context, long-horizon autonomous coding | Blog (vendor-reported benchmarks; license unstated) |
| [ai-trend-signals-landscape.md](reference/ai-trend-signals-landscape.md) | Trend signals: AI prediction markets (Kalshi, Polymarket, Manifold), investor requests (YC RFS, Sequoia), arXiv paper counts, GitHub Trending and the GH Archive event history; what each measures, dated snapshot | Venue, investor and platform pages |
| [orcareplay-analysis.md](reference/orcareplay-analysis.md) | OrcaReplay — record/replay/fork debugger for coding-agent runs, byte-for-byte deterministic offline replay | Repo + docs (Apache-2.0 code / CC BY 4.0 trace spec) |
| [system-1-decision-models-landscape.md](reference/system-1-decision-models-landscape.md) | System-1 decision models landscape: what a Jev-style typed decision model is, six agent-pipeline use cases, the October 2026 vendor models (OpenAI, Perplexity, Microsoft, Cloudflare Clef with this repo's own eval, and others), the November and December models (NVIDIA, Google, Salesforce, Subquadratic, Sciforium, Baseten) and the Artificial Analysis Decision Index | Vendor docs + benchmarks (Mixed) |
| [open-decision-models-landscape.md](reference/open-decision-models-landscape.md) | Open-weight, research and independent Jev alternatives (Laya, Vega, kev, CLM/CLM-8B, GLiNER2.5-Decide, RuVector, Drex, JevK5, SemIf, AnyJev, and 25 more compared on two community boards), training and serving your own, tools built on Jev, and the JevSpawn paper; rubric-scored | Repos + papers (Mixed: mostly Apache-2.0/MIT open weights, some non-commercial or research-only) |
| [micro-language-models-landscape.md](reference/micro-language-models-landscape.md) | Micro and small language models in agent systems: 8M–30M on-device openers (arXiv 2604.19642), SPREAD's fine-tuned Nemotron (vendor claim), llama2.c, a bare-metal inference experiment | Paper, repos and a vendor story (MIT code repos; vendor claims labelled) |
| [ai100-report-analysis.md](reference/ai100-report-analysis.md) | Stanford AI100 2026 panel report: takeaways on agents, work and governance | Open access |

## Context & Memory Infrastructure

| Document | Type | Headless | Open Source |
|---|---|---|---|
| [openviking-analysis.md](context-memory/openviking-analysis.md) | ByteDance OpenViking (filesystem-based context DB) | Yes | Yes (AGPL-3.0) |
| [fastcontext-analysis.md](context-memory/fastcontext-analysis.md) | Microsoft FastContext (Qwen3-4B repo-exploration subagent; parallel READ/GLOB/GREP) | Yes | Yes (MIT) |
| [cocoindex-analysis.md](context-memory/cocoindex-analysis.md) | CocoIndex (incremental ETL for AI context/RAG; MCP code-search variant) | Yes | Yes (Apache-2.0) |
| [opensrc-analysis.md](context-memory/opensrc-analysis.md) | opensrc (Vercel Labs; fetches npm package source code for agent context) | Yes | Yes (Apache-2.0) |
| [helixdb-analysis.md](context-memory/helixdb-analysis.md) | HelixDB (Rust graph-vector database for knowledge graphs and AI-agent memory) | Yes | Yes (Apache-2.0) |
| [latticedb-analysis.md](context-memory/latticedb-analysis.md) | LatticeDB (Zig; embedded single-file graph + HNSW vector + BM25 full-text database) | Yes | Yes (MIT) |
| [mex-analysis.md](context-memory/mex-analysis.md) | mex (Git-shared, human-approval-gated project memory + drift-detection CLI for coding agents) | Yes | Yes (MIT) |
| [ripwire-analysis.md](context-memory/ripwire-analysis.md) | Ripwire (Red Hat Emerging Technologies; deterministic repo-context CLI — call graphs, blast-radius, code-quality) | Yes | Yes (Apache-2.0) |
| [on-device-semantic-search-landscape.md](context-memory/on-device-semantic-search-landscape.md) | On-device/local-first semantic search landscape: embedder + embedded-vector-store stack survey | — | Mixed |
| [mitosis-cortex-analysis.md](context-memory/mitosis-cortex-analysis.md) | Mitosis Labs Cortex (hosted per-team knowledge-graph memory; kNN + full-text + graph fusion, no LLM at query time) | Yes | No (hosted; engine closed, MIT client skills separate) |
| [hyperspell-analysis.md](context-memory/hyperspell-analysis.md) | Hyperspell (hosted company-data memory platform; ingests Slack/email/drive/CRM into a per-company knowledge model) | Yes | No (hosted; MIT client SDKs only) |
| [redis-iris-analysis.md](context-memory/redis-iris-analysis.md) | Redis Iris (AI context-engine suite: Intent Router, Agent Playbooks, Agent Memory, Context Gateway, Lens, Agent Mesh and Data Integration) | Yes | Partial (self-managed option; Agent Memory's OSS impl `redis/agent-memory-server` is Apache-2.0) |
| [minigraf-analysis.md](context-memory/minigraf-analysis.md) | Minigraf (embedded bi-temporal Datalog graph database; Rust/Python/WASM/mobile; pitched as agent memory) | Yes | Yes (dual MIT/Apache-2.0) |
| [ontology-anything-analysis.md](context-memory/ontology-anything-analysis.md) | Ontology Anything (agent pipeline that turns documents into an ontology-checked knowledge graph, keeping text facts only when their quote is found in the source) | Yes | Yes (Apache-2.0) |
| [fluree-analysis.md](context-memory/fluree-analysis.md) | Fluree (versioned graph database: RDF/SPARQL, time travel, MCP server) | Yes | No (BUSL-1.1, source-available) |

## Infrastructure

| Document | Type | Headless | Open Source |
|---|---|---|---|
| [insforge-analysis.md](infrastructure/insforge-analysis.md) | InsForge (backend platform for agentic development) | Yes | Yes (Apache-2.0) |
| [goclaw-analysis.md](infrastructure/goclaw-analysis.md) | GoClaw (multi-tenant agent gateway, Go, 7 channels) | Yes | Yes (CC BY-NC 4.0) |
| [searxng-analysis.md](infrastructure/searxng-analysis.md) | SearXNG (self-hostable metasearch for agent web-search) | Yes | Yes (AGPL-3.0) |
| [web-scraping-extraction-landscape.md](infrastructure/web-scraping-extraction-landscape.md) | Scraping / crawling / extraction tool catalog (SSOT; HTTP clients, browser automation, AI-native scrapers, search APIs, managed platforms, doc extraction, anti-bot) | — | Mixed |
| [ai-crawlers-discoverability-landscape.md](infrastructure/ai-crawlers-discoverability-landscape.md) | AI crawler robots.txt tokens (OpenAI, Anthropic, Google, Perplexity, Apple, Common Crawl), Cloudflare AI Crawl Control / pay per crawl / Content Signals, what answer engines say about appearing in AI answers | — | — |
| [code-review-products-landscape.md](infrastructure/code-review-products-landscape.md) | Standalone SaaS PR-review products (CodeRabbit, Greptile, Sourcery, Qodo Merge, Graphite, Cursor Bugbot, Cubic, Bito, Korbit) plus open-code-review (hybrid deterministic + LLM, rubric-scored); multi-platform, not CC-specific | — | Mixed (open-code-review: Apache-2.0) |
| [jev-analysis.md](infrastructure/jev-analysis.md) | Jev (TypeSafe AI) "System One" decision model (`noul`/`choice`/`score`, plus Box on 1.14 and later), rubric-scored; measured qte77/feelings pre-CI code-review-gate pilot | Yes (hosted API) | No (hosted, proprietary) |
| [agent-design-formats-landscape.md](infrastructure/agent-design-formats-landscape.md) | Agent-consumable design formats (awesome-design-md corpus; Google Labs DESIGN.md spec + CLI; Figma/W3C token chain); multi-platform, not CC-specific | — | Mixed |
| [llm-routers-gateways-landscape.md](infrastructure/llm-routers-gateways-landscape.md) | LLM routers / gateways / aggregators catalog (29 tools: OpenRouter, LiteLLM, Portkey, Bifrost, Vercel/Cloudflare AI Gateway, OpenRouter Fusion); MCP gateways as a category (agentgateway, ContextForge, Agent Router, ToolHive) | — | Mixed |
| [kv-cache-serving-landscape.md](infrastructure/kv-cache-serving-landscape.md) | KV-cache serving: vendor prompt-caching (Anthropic/OpenAI/Gemini) + serving internals (PagedAttention, RadixAttention, quantization, MLA/GQA, offload/disaggregation) | — | Mixed |
| [agentic-database-access-landscape.md](infrastructure/agentic-database-access-landscape.md) | Landscape: agents on databases — database MCP servers and their read-only modes, text-to-SQL benchmarks (BIRD, Spider 2.0), write safety (read-only roles, branching, incidents, injection through MCP), migrations, data quality and lineage | — | Mixed |
| [graph-databases-query-languages-landscape.md](infrastructure/graph-databases-query-languages-landscape.md) | Landscape: graph query languages (Cypher/openCypher, ISO GQL, SPARQL, Gremlin, Datalog), graph databases for agents with licences and status as of 2026-11-19, text-to-query evidence, vendor and vendor-labs graph MCP servers and their read-only modes; the QLever SPARQL engine and geospatial graph tools (City2Graph, RustGIS) | — | Mixed |
| [data-platforms-lakehouse-landscape.md](infrastructure/data-platforms-lakehouse-landscape.md) | Landscape: lakes, warehouses and lakehouses for agents — open table formats (Iceberg, Delta, Hudi, DuckLake), catalog and storage branching (Nessie, lakeFS), open catalogs, warehouse-native agents (Snowflake, Databricks, BigQuery, Fabric), local engines as agent scratch space, cost and permission controls | — | Mixed |
| [cloud-agent-platforms-landscape.md](infrastructure/cloud-agent-platforms-landscape.md) | Landscape: six cloud agent stacks compared (AWS, Google Cloud, Azure, Oracle, IBM, Alibaba): runtime, Claude availability, MCP/A2A, memory, agent identity, least-privilege roles, licence models, regions, release status; no prices | — | — |
| [cloud-landing-zones-landscape.md](infrastructure/cloud-landing-zones-landscape.md) | Cloud landing zones (Azure, AWS, Google Cloud): definitions, IaC cornerstones (desired state, idempotency, drift, policy as code), per-cloud offers and the agentic and AI infrastructure on top | — | — |
| [semantic-layers-data-catalog-landscape.md](infrastructure/semantic-layers-data-catalog-landscape.md) | Semantic-layer + data-catalog substrate for agentic data access (Cube, dbt MetricFlow, Malloy, AtScale, DataHub, OpenMetadata, Unity Catalog, Atlas, Dataplex) — MCP/SDK agent surfaces; cross-refs Genie Ontology + OKF | — | Mixed |
| [ai-trader-analysis.md](infrastructure/ai-trader-analysis.md) | AI-Trader (ai4trade.ai; agent-native trading-signal platform — root SKILL.md onboarding surface for AI agents) | — | No (no repo/license published) |
| [corsair-analysis.md](infrastructure/corsair-analysis.md) | Corsair (unified managed-OAuth integration API layer for agents, backends, and multi-tenant dashboards) | Yes | Yes (Apache-2.0) |
| [auto-agi-compiler-analysis.md](infrastructure/auto-agi-compiler-analysis.md) | AUTO (RightNow AI; compiles deterministic agent-execution spans into sandboxed WASM binaries — "frontier models as interpreters") | Yes | Yes (Apache-2.0) |
| [nvidia-openshell-analysis.md](infrastructure/nvidia-openshell-analysis.md) | NVIDIA OpenShell (kernel-enforced, formally-verified policy runtime for fleets of autonomous agents) | Yes | Yes (Apache-2.0) |
| [microsoft-mxc-analysis.md](infrastructure/microsoft-mxc-analysis.md) | Microsoft MXC (Execution Containers; policy-driven sandbox SDK for agent code — AppContainer/Seatbelt/Bubblewrap, deny-by-default JSON policy; Claude Code support announced by Microsoft only) | Yes | Yes (MIT) |
| [rea-analysis.md](infrastructure/rea-analysis.md) | REA (MCP server + CLI giving coding agents reverse-engineering tools for native binaries, JS/Electron apps, .NET assemblies, websites; multi-agent — Claude Code, Codex, Cursor, Gemini CLI, Grok Build) | Yes | Yes (MIT) |

## Frameworks

| Document | Type | Headless | Open Source |
|---|---|---|---|
| [simpleagents-analysis.md](frameworks/simpleagents-analysis.md) | CraftsMan-Labs/SimpleAgents (Rust LLM SDK) | Yes | Yes (Apache-2.0) |
| [autoagent-analysis.md](frameworks/autoagent-analysis.md) | HKUDS/AutoAgent (zero-code agent OS) | Yes | Yes (MIT) |
| [deepagents-analysis.md](frameworks/deepagents-analysis.md) | langchain-ai/deepagents (deep-agents: planning + subagents + virtual FS, on LangGraph) | Yes | Yes (MIT) |
| [openharness-analysis.md](frameworks/openharness-analysis.md) | HKUDS/OpenHarness (open Python agent harness; 10 subsystems, CC-convention compatible, multi-provider) | Yes | Yes (MIT) |
| [agent-frameworks-infrastructure-landscape.md](frameworks/agent-frameworks-infrastructure-landscape.md) | Landscape catalog: orchestration frameworks, LLM routing, memory infrastructure, agent models | — | Mixed |
| [agentic-enterprise-os-landscape.md](frameworks/agentic-enterprise-os-landscape.md) | "Agentic enterprise OS" landscape: vendor platforms (Agentforce 360, M365 Copilot Studio, ServiceNow Otto, SAP Joule, Databricks Genie) + OSS self-operating workspaces (AutoAgent, Odysseus, Goose, multica) + estate orchestrators; the agent-native goal-attribution gap; agent registries compared | — | Mixed |
| [workflow-frameworks-landscape.md](frameworks/workflow-frameworks-landscape.md) | Agentic workflow frameworks: Anthropic's 5 patterns, durable execution (Temporal/Inngest/Restate), 8 anti-patterns; the workflows-vs-agents distinction | — | Mixed |
| [spec-driven-frameworks-landscape.md](frameworks/spec-driven-frameworks-landscape.md) | Spec-driven development frameworks (spec-kit, OpenSpec, BMAD, Agent-OS, Kiro, Tessl), stats as of 2026-11-19, Tessl status re-checked; standalone deep-dive behind the disciplines §3 synthesis | — | Mixed |
| [openai-swarm-analysis.md](frameworks/openai-swarm-analysis.md) | OpenAI Swarm (deprecated educational multi-agent; superseded by Agents SDK) | Yes | Yes (MIT) |
| [openai-agents-sdk-analysis.md](frameworks/openai-agents-sdk-analysis.md) | OpenAI Agents SDK (multi-agent: handoffs, guardrails, sessions, tracing; GA successor to Swarm) | Yes | Yes (MIT) |
| [agents-cli-analysis.md](frameworks/agents-cli-analysis.md) | Google agents-cli (skill-pack that upskills a coding agent — Claude Code/Antigravity/Codex — to build/eval/deploy ADK agents on Gemini Enterprise) | — | Yes (Apache-2.0) |
| [nooa-analysis.md](frameworks/nooa-analysis.md) | NOOA (NVIDIA-NeMo; object-oriented Python agent framework — state/capabilities/prompts as class fields/methods/docstrings) | Yes | Yes (Apache-2.0) |
| [openrath-analysis.md](frameworks/openrath-analysis.md) | OpenRath (PyTorch-like multi-agent/multi-session runtime; Session/Sandbox/Memory/Tool/Agent/Workflow abstractions) | Yes | Yes (BSD-3-Clause) |
| [agent-skill-evolution-research-landscape.md](frameworks/agent-skill-evolution-research-landscape.md) | Agent skill evolution research (SkillLift and NVlabs Skill2Env, rubric-scored; Adaptive Skill Granularity; SkillNet; harness evolution: RSI-Galaxy, a Meta-Harness legal-benchmark run; O-Machine) | — | Mixed |
| [process-mining-landscape.md](frameworks/process-mining-landscape.md) | Landscape: process-mining platforms, agent access over MCP and skills, open-source libraries, standards, mining of agent traces | Partly (libraries, APIs, MCP) | Mixed |

## Protocols & Interfaces

| Document | Scope |
|---|---|
| [ag-ui-protocol-landscape.md](protocols/ag-ui-protocol-landscape.md) | AG-UI (Agent-User Interaction protocol), A2UI (Google declarative generative-UI spec), OpenGenerativeUI (CopilotKit reference framework); 2026 ecosystem adoption + Salesforce non-adoption note |
| [agentcanvas-analysis.md](protocols/agentcanvas-analysis.md) | AgentCanvas — renders Pydantic AI + Logfire execution traces as interactive HTML diagrams (OTel agent observability) |
| [agent-observability-methods-analysis.md](protocols/agent-observability-methods-analysis.md) | Survey of 18 OTel observability platforms + 5 tracing patterns for agent behavior (Langfuse, Arize Phoenix, Logfire, …); CC's own first-party telemetry split to cc-native |
| [agentic-payments-landscape.md](protocols/agentic-payments-landscape.md) | Machine-native agent payment rails: x402 (Coinbase/Linux Foundation), Google AP2, Stripe MPP, Fetch.ai |
| [agent-transports-ipc-landscape.md](protocols/agent-transports-ipc-landscape.md) | Agent transports and local IPC: stdio, Unix domain sockets and named pipes, HTTP and SSE, WebSocket, gRPC; which products document which, and their security properties |
| [agent-plugins-standard-analysis.md](protocols/agent-plugins-standard-analysis.md) | Agent Plugins — open standard (v1.0.0) for packaging Agent Skills + MCP servers into one cross-client plugin directory format |
| [agents-md-cookbook-analysis.md](protocols/agents-md-cookbook-analysis.md) | agents-md-cookbook — tool-agnostic AGENTS.md template kit (15 stack templates, CI linter, migrator from CLAUDE.md/.cursorrules/etc.) |
| [human-agent-interfaces-landscape.md](protocols/human-agent-interfaces-landscape.md) | Human-agent interfaces by where the person stands: approval and escalation, voice, glasses, accessibility, agents hiring people, brain-computer interfaces |
| [openai-apps-plugins-analysis.md](protocols/openai-apps-plugins-analysis.md) | OpenAI's unified ChatGPT + Codex plugin system (manifest, marketplace, pinning, review) vs. CC plugin packaging and the Agent Plugins standard; keeps the 2023 plugins beta and 2024 GPT Store legacy eras apart; rubric-scored |
| [programmatic-tool-calling-analysis.md](protocols/programmatic-tool-calling-analysis.md) | Programmatic and speculative tool calling (PTC/sPTC) — typed function-stub tool calls vs. JSON schema matching, evaluated across 14 models |

## CAx (CAD, CAE, BIM)

Copied from agentic-cax-gauge on 2026-12-27; each file names its source commit in `source:`.

| Document | Scope |
|---|---|
| [cax-landscape.md](cax/cax-landscape.md) | AI-driven CAx evidence: VLM spatial judgment, mitigations, related tools, code-CAD backends, CAD MCP servers, upstream text-to-CAD |
| [cax-adjacent-landscape.md](cax/cax-adjacent-landscape.md) | Related CAD and CAE agent tools and how they check geometry |
| [bim-landscape.md](cax/bim-landscape.md) | BIM checking regimes, IFC tooling and BIM AI agents |
| [cad-vendor-ai-analysis.md](cax/cad-vendor-ai-analysis.md) | CAD vendors' AI tools and what checks them |
| [cad-benchmarking-landscape.md](cax/cad-benchmarking-landscape.md) | Benchmark principles and published CAD benchmarks |
| [engineering-ai-map-landscape.md](cax/engineering-ai-map-landscape.md) | Engineering-AI companies outside geometry checking, grouped by type |

## Backlog status

The former coding-agent backlog — Cline, opencode, Codebuff, Gemini CLI, Cursor,
Antigravity, Kiro, Codex CLI, VS Code Copilot Chat, Devin CLI, Windsurf, Aider,
Amazon Q, CodeBuddy, Kilo Code, Trae, Kimi Code, Amp, Pi — is now analyzed under
[Coding Agents & IDEs](#coding-agents--ides) above. See the
[coding-harness-eval plan](https://github.com/qte77/coding-harness-eval) for the
broader comparison landscape.

**Disambiguation.** [GitHub Copilot CLI](agents/github-copilot-cli-analysis.md)
(analyzed above) and *Devin CLI* are interactive terminal agents. They share
branding — but not surface — with the *GitHub Copilot Coding Agent* (cloud;
assign an issue, it opens a PR) and *autonomous Devin*, which are covered
separately under CI automation in
[CC-github-actions-analysis.md](../cc-native/ci-remote/CC-github-actions-analysis.md#issue-lifecycle-automation-landscape).
