# Topic Hub: Context

What enters the context window: repo context, compression, retrieval-for-context, and context-budget
patterns across the corpus. Pointers only; see [the hub index](README.md).

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-extended-context-analysis.md § Context Quality Degradation](../cc-native/context-memory/CC-extended-context-analysis.md#context-quality-degradation) | 1M-token window smart-zone/dumb-zone degradation and mitigation | cc-native |
| [CC-extended-context-analysis.md § Context failure modes](../cc-native/context-memory/CC-extended-context-analysis.md#context-failure-modes) | Four named ways long contexts fail (poisoning, distraction, confusion, clash), with the two papers behind them | cc-native |
| [CC-extended-context-analysis.md § Setting the auto-compact window (`/autocompact`)](../cc-native/context-memory/CC-extended-context-analysis.md#setting-the-auto-compact-window-autocompact) | When auto-compaction fires: the window setting, its precedence and per-model values | cc-native |
| [coding-agents-comparison-landscape.md § Context compaction by harness](../non-cc/coding-agents/coding-agents-comparison-landscape.md#context-compaction-by-harness) | Auto compaction, manual command and trigger setting names across 14 other harnesses | non-cc |
| [agentic-engineering-disciplines-landscape.md § 1](../sdlc-lcm/agentic-engineering-disciplines-landscape.md#1-the--engineering-ladder) | Context engineering as a rung of the prompt-to-loop ladder, with its first-party anchors (Anthropic, LangChain), the four-ring simplification and LangChain's late-2026 list of six open problems (vendor opinion) | sdlc-lcm |
| [CC-memory-system-analysis.md § Context Engineering Workflow (ACE-FCA)](../cc-native/context-memory/CC-memory-system-analysis.md#context-engineering-workflow-ace-fca) | Frequent-compaction methodology, context-quality ranking | cc-native |
| [CC-memory-system-analysis.md § Large Codebases](../cc-native/context-memory/CC-memory-system-analysis.md#large-codebases-anthropics-advice-2026-05-14) | Anthropic's advice for large code bases: search without an index, layered CLAUDE.md, build order, regular pruning | cc-native |
| [CC-memory-system-analysis.md § CLAUDE.md Growth and Catastrophic Remembering (arXiv 2608.11095)](../cc-native/context-memory/CC-memory-system-analysis.md#claudemd-growth-and-catastrophic-remembering-arxiv-260811095) | Empirical study of instruction-file bloat; rationale-comment mitigation | cc-native |
| [CC-memory-system-analysis.md § Practitioner Template: context-engineering-intro](../cc-native/context-memory/CC-memory-system-analysis.md#practitioner-template-context-engineering-intro) | PRP (Product Requirements Prompt) starter template for CLAUDE.md-driven development | cc-native |
| [CC-memory-system-analysis.md § Scored on the Agent Substrate Rubric](../cc-native/context-memory/CC-memory-system-analysis.md#scored-on-the-agent-substrate-rubric) | CC's CLAUDE.md/auto memory scored Shared/Distributed/Versionable/Traceable | cc-native |
| [CC-memory-system-analysis.md § A Non-CC Comparison: Topic-Label Gating (TrackPoint)](../cc-native/context-memory/CC-memory-system-analysis.md#a-non-cc-comparison-topic-label-gating-trackpoint) | Vendor pattern compared to CC's MEMORY.md-index/topic-file split; self-reported, unverified | cc-native |
| [CC-agentic-harness-patterns-analysis.md § Category 1: Memory and Context (5 patterns)](../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#category-1-memory-and-context-5-patterns) | Harness patterns for scoped context assembly and progressive compaction | cc-native |
| [CC-skills-adoption-analysis.md § Skill Context Budgets](../cc-native/agents-skills/CC-skills-adoption-analysis.md#skill-context-budgets) | Progressive disclosure and context-fork budgets for skills | cc-native |
| [CC-repo-guidance-probe-refine-analysis.md](../cc-native/context-memory/CC-repo-guidance-probe-refine-analysis.md) | Iteratively tuning a repo's AGENTS.md/CLAUDE.md guidance file | cc-native |
| [fastcontext-analysis.md](../non-cc/context-memory/fastcontext-analysis.md) | Dedicated repo-exploration subagent | non-cc |
| [ripwire-analysis.md](../non-cc/context-memory/ripwire-analysis.md) | Deterministic repo-context CLI for coding agents | non-cc |
| [opensrc-analysis.md](../non-cc/context-memory/opensrc-analysis.md) | Fetches dependency source code into agent context | non-cc |
| [redis-iris-analysis.md § Capabilities and release state](../non-cc/context-memory/redis-iris-analysis.md#capabilities-and-release-state) | Redis Iris's six capabilities (Intent Router, Agent Playbooks, Agent Memory, Context Gateway, Lens, Agent Mesh) with the release state the vendor gives each | non-cc |
| [redis-iris-analysis.md § Context Retriever](../non-cc/context-memory/redis-iris-analysis.md#context-retriever) | Auto-generated MCP tools over business data, shared read access across agents; first row to score `partial` on context·Shared and context·Distributed (plan 0010) | non-cc |
| [CC-agentic-harness-patterns-analysis.md § 5. Progressive Context Compaction](../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#5-progressive-context-compaction) | ARCBench (rules after compaction) and unsupported policy in hand-off summaries (arXiv 2611.03223, 2611.06545) | cc-native |
| [agents-md-cookbook-analysis.md](../non-cc/protocols/agents-md-cookbook-analysis.md) | A tested AGENTS.md template, linter and migrator kit | non-cc |
| [agent-design-formats-landscape.md](../non-cc/infrastructure/agent-design-formats-landscape.md) | Design-system formats agents consume (DESIGN.md, design-token chain) | non-cc |
| [multi-agent-onboarding-outlook.md](../sdlc-lcm/multi-agent-onboarding-outlook.md) | Context fragmentation across coding agents and the move to AGENTS.md | sdlc-lcm |
| [CC-vlm-screen-sharing-landscape.md](../cc-community/CC-vlm-screen-sharing-landscape.md) | Vision language models, image token maths and screen-sharing workflows with Claude Code | cc-community |
| [CC-prompt-caching-behavior.md § Idle compaction (before the cache expires)](../cc-native/context-memory/CC-prompt-caching-behavior.md#idle-compaction-before-the-cache-expires) | Idle compaction's two documented thresholds, resume behaviour, and why it can't run while the host is stopped | cc-native |

Related hubs: [memory.md](memory.md), [code-tooling.md](code-tooling.md), [rag.md](rag.md), [cost.md](cost.md).
