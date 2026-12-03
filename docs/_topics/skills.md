# Topic Hub: Skills

Packaged agent capabilities (SKILL.md and equivalents), their distribution and optimization across the
corpus. Pointers only; see [the hub index](README.md).

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-skills-adoption-analysis.md](../cc-native/agents-skills/CC-skills-adoption-analysis.md) | Native CC Skills format, SKILL.md, progressive disclosure, `context: fork`; organization-level skill provisioning (Team/Enterprise), scored on the rubric | cc-native |
| [CC-cowork-skills-api-workflows.md](../cc-native/plugins-ecosystem/CC-cowork-skills-api-workflows.md) | Skills API (`/v1/skills`), cross-surface availability | cc-native |
| [CC-office-document-skills.md § Layer 3: Community CC Skills](../cc-native/plugins-ecosystem/CC-office-document-skills.md#layer-3-community-cc-skills) | Community-built office-document skills | cc-native |
| [CC-plans-as-skill-rule-templates.md](../cc-native/agents-skills/CC-plans-as-skill-rule-templates.md) | Extracting reusable skills and rules from recurring plan files | cc-native |
| [CC-community-skills-landscape.md](../cc-community/CC-community-skills-landscape.md) | Community-built CC skill libraries, plus excalidraw-diagram-skill, cloudflare/security-audit-skill, GoogleChrome/modern-web-guidance, pid-to-knowledge-graph and unslop-anything (rule-based detector for AI-looking UI in app code) | cc-community |
| [CC-skills-adoption-analysis.md § Bundled reference skill: `/claude-api`](../cc-native/agents-skills/CC-skills-adoption-analysis.md#bundled-reference-skill-claude-api-2026-11-25) | The `/claude-api` skill built into Claude Code: folder layout, subcommands and where it is unpacked on disk (observed) | cc-native |
| [agent-plugins-standard-analysis.md § Concrete implementation](../non-cc/protocols/agent-plugins-standard-analysis.md#concrete-implementation-mitosis-memory-mitosis-agent-plugin) | Mitosis `mitosis-agent-plugin` / `mitosis-memory-skills` — a real cross-client Agent Plugins 1.0.0 implementation bundling seven memory skills | non-cc |
| [agent-frameworks-infrastructure-landscape.md § 1](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md) | `runtypelabs/skills` — official Runtype platform + tool-design skills | non-cc |
| [agent-skill-evolution-research-landscape.md](../non-cc/frameworks/agent-skill-evolution-research-landscape.md) | Skill-construction/evolution research: SkillLift, NVlabs Skill2Env and Adaptive Skill Granularity (runtime macro/micro routing); CASD (coding-agent prompt optimisation, arXiv 2609.26261) and EvolveTrade (policy-agent prompt rewriting, arXiv 2609.17632) | non-cc |
| [goose-analysis.md § AAIF](../non-cc/agents/goose-analysis.md#agentic-ai-foundation-aaif-governance-and-hosted-projects) | Agentic AI Foundation governance/hosted-projects; relevance to skill standards is indirect (no dedicated AAIF skills spec) | non-cc |
| [agent-frameworks-infrastructure-landscape.md § 1](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#1-multi-agent-orchestration-frameworks) | ACM (Agentic Configuration Management, arXiv:2608.11166) — general agentic-config governance paper naming "skills" as one configuration-item type with no distinct treatment; checked for skills·Shared/Distributed, does not fill either cell | non-cc |
| [microsoft-365-copilot-analysis.md § Skills boundary](../non-cc/agents/microsoft-365-copilot-analysis.md#skills-boundary-what-copilot-in-sharepoint-skills-can-and-cannot-do) | Copilot in SharePoint Skills (SKILL.md-style personal/site skills); distinguished from the separate "custom skills in declarative agents" feature | non-cc |
| [microsoft-365-copilot-analysis.md § Declarative agents](../non-cc/agents/microsoft-365-copilot-analysis.md#declarative-agents) | Declarative agent manifest 1.9's top-level `agent_skills` property (SKILL.md, max 8) — explicitly adopts the open Agent Skills standard; mechanism now confirmed, GA-by-date claim still unconfirmed | non-cc |
| [microsoft-365-copilot-analysis.md § Copilot UX components (SPFx)](../non-cc/agents/microsoft-365-copilot-analysis.md#copilot-ux-components-spfx) | SharePoint Framework (SPFx) 1.24 UI components that render inside Copilot, shipped in one `.sppkg` with a declarative agent; GA 2026-10-28 | non-cc |
| [microsoft-365-copilot-analysis.md § Microsoft Copilot Cowork](../non-cc/agents/microsoft-365-copilot-analysis.md#microsoft-copilot-cowork-ga-june-2026) | Copilot Cowork's own `SKILL.md`-based custom skills (up to 50, `Documents/Cowork/skills/{name}/SKILL.md`) — a third, unrelated Microsoft "skill" mechanism | non-cc |
| [skill-recorder-analysis.md](../non-cc/agents/skill-recorder-analysis.md) | Microsoft Skill Recorder: records or imports a screen session and reconstructs it via the GitHub Copilot CLI into a reusable `SKILL.md`-style Skill or scheduled Automation | non-cc |
| [agent-evaluation-metrics-landscape.md § Evaluation Platform Integration](../sdlc-lcm/agent-evaluation-metrics-landscape.md#evaluation-platform-integration) | Waza (Microsoft): Go CLI authoring and grading eval scenarios for agent skills and custom agents | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § LatentTriad](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#latenttriad--malicious-skill-detection-from-hidden-states) | Malicious-skill detection from hidden states; white-box only (arXiv 2611.05088) | sdlc-lcm |
| [CC-book-to-skill-analysis.md](../cc-community/CC-book-to-skill-analysis.md) | Converting technical books and documents into on-demand Skills | cc-community |
| [ai-trader-analysis.md](../non-cc/infrastructure/ai-trader-analysis.md) | ai4trade.ai's SKILL.md onboarding for agents trading on live signals | non-cc |

Related hubs: [plugins.md](plugins.md), [harness.md](harness.md).
