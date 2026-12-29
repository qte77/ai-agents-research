---
title: SDLC & LCM Research
purpose: Research overview for Software Development Lifecycle (SDLC) and Lifecycle Management (LCM) applied to AI coding agent ecosystems.
created: 2026-03-24
updated: 2026-12-18
---

## SDLC & LCM Research

Lifecycle management specs for the qte77 coding agent ecosystem.

> **Legacy note:** RAPID is legacy — the `RAPID-spec-forge` repo was archived 2026-04-26 and superseded by [qte77/qte77](https://github.com/qte77/qte77). RAPID references below are retained for historical SDLC/LCM-pattern context.

## Two Tracks

| Track | Scope | Applies To | Key Question |
|-------|-------|------------|--------------|
| **SDLC** | Dev process phases (plan, build, test, release, deploy, maintain) | All repos via Ralph + Polyforge | "What dev phase is this repo/feature in?" |
| **LCM** | Product lifecycle phases (incubation, active, maintenance, deprecated, retired) | Products/projects via RAPID | "What lifecycle stage is this product in?" |

## Documents

| Document | Content |
|----------|---------|
| [sdlc-spec.md](sdlc-spec.md) | SDLC phase definitions with entry/exit gates, mapped to NIST AI RMF + ISO 42001 |
| [lcm-spec.md](lcm-spec.md) | Product lifecycle phase definitions with SLA expectations and allowed changes |
| [lcm-release-runbook.md](lcm-release-runbook.md) | Release management checklist bridging SDLC release phase to LCM transitions |
| [oss-alm-landscape.md](oss-alm-landscape.md) | OSS ALM tool comparison (Tuleap, OpenProject, Redmine, GitLab) |
| [code-forge-ci-alternatives-landscape.md](code-forge-ci-alternatives-landscape.md) | Code forges, CI/CD systems and GitHub Actions runner services compared: licence, hosting, agent surface, migration path |
| [github-platform-capabilities-analysis.md](github-platform-capabilities-analysis.md) | GitHub's own platform by plan tier: Actions, Codespaces and dev containers, rulesets, org and enterprise features, agent surfaces |
| [agentic-sdlc-patterns.md](agentic-sdlc-patterns.md) | Emerging patterns: ADLC, Agentic SDLC, Spec-Driven Development |
| [agentic-engineering-disciplines-landscape.md](agentic-engineering-disciplines-landscape.md) | Synthesis: "-engineering" disciplines (prompt→spec) + "-driven-dev" methodologies (TDD→EDD→SDD) in a five-layer credo stack |
| [ai-certifications-landscape.md](ai-certifications-landscape.md) | AI and agent credentials compared: what CompTIA, IAPP, ISACA, GIAC, LF, CSA, AWS, Microsoft, NVIDIA, Databricks, Anthropic and OpenAI examine about agents; dated launches; trajectory |
| [goal-tracking-attribution-landscape.md](goal-tracking-attribution-landscape.md) | Top-down goals → bottom-up attribution: the goal→spec→build→learning loop, qte77-estate worked examples, and the commercial OKR/PM baseline |
| [multi-agent-onboarding-outlook.md](multi-agent-onboarding-outlook.md) | Multi-agent support: CC, Kiro, Cursor, Gemini CLI, AGENTS.md convergence |
| [mas-design-principles.md](mas-design-principles.md) | MAS design principles from 12-Factor Agents, Anthropic harnesses, PydanticAI |
| [mas-benchmarking-best-practices.md](mas-benchmarking-best-practices.md) | Production best practices for MAS development and benchmarking |
| [mas-security-framework.md](mas-security-framework.md) | Seven-layer threat model for multi-agent systems, inspired by CSA MAESTRO |
| [distributed-systems-concepts-landscape.md](distributed-systems-concepts-landscape.md) | Distributed systems as a concept space for agents: fallacies, system borders, contracts, communication, timeline of key papers, layers, topologies, patterns |
| [ai-security-governance-analysis.md](ai-security-governance-analysis.md) | NIST AI RMF, EU AI Act, OWASP LLM Top 10, ISO 42001 frameworks; SOC 2 examinations of agent deployments |
| [privacy-law-touchpoints-landscape.md](privacy-law-touchpoints-landscape.md) | Privacy law for agent systems: GDPR (EU), UK GDPR, CCPA/CPRA, PIPEDA (Quebec unverified), with KB touchpoints; not legal advice |
| [llm-provider-data-use-landscape.md](llm-provider-data-use-landscape.md) | Data use by 17 model providers: training defaults and settings, retention, zero data retention and its exclusions, residency; read 2026-12-14 |
| [agentic-ai-vulnerability-landscape.md](agentic-ai-vulnerability-landscape.md) | Operational vuln layer: OWASP Top 10 for Agentic Applications (ASI01 to ASI10), AIVSS scoring, MITRE ATLAS + AI Incident Sharing, vendor discovery (MDASH/Vuln.AI), Berkeley tracker; prompt-injection taxonomy; guardrail layers comparison |
| [agent-identity-auth-landscape.md](agent-identity-auth-landscape.md) | Agent identity/auth/personhood: SPIFFE, Entra Agent ID, MCP-OAuth, Okta XAA, AP2 Mandates, World ID, Cloudflare Web Bot Auth |
| [agent-evaluation-metrics-landscape.md](agent-evaluation-metrics-landscape.md) | Agent evaluation metrics survey (task completion, reasoning, safety; judge calibration, trace evals, eval statistics) |
| [evaluation-data-resources-landscape.md](evaluation-data-resources-landscape.md) | Eval frameworks, agentic benchmarks, datasets (companion to the metrics survey) |
| [test-eval-driven-development-landscape.md](test-eval-driven-development-landscape.md) | Test- and eval-driven development: TDD, BDD, property-based testing, EDD and tripwire checks, and how coding agents use them |
| [agent-silent-failure-taxonomy-analysis.md](agent-silent-failure-taxonomy-analysis.md) | Longitudinal taxonomy of silent failures in a production LLM agent runtime (arXiv:2606.14589) |
| [sovereign-execution-brokers-analysis.md](sovereign-execution-brokers-analysis.md) | Sovereign Execution Brokers: brokered/controlled agent execution (arXiv:2606.20520) |
| [ledger-state-tool-calling-analysis.md](ledger-state-tool-calling-analysis.md) | LedgerAgent: ledger-state tool-calling for auditable agent actions (arXiv:2606.20529) |
| [agent-probabilistic-verification-analysis.md](agent-probabilistic-verification-analysis.md) | Efficient and sound probabilistic verification of agent behavior (arXiv:2606.20510) |
| [agent-code-analysis-landscape.md](agent-code-analysis-landscape.md) | SCA & DCA for AI coding agents: CodeQL/Semgrep-Guardian/garak/PyRIT/promptfoo/AgentSight/VIPER-MCP, GitHub·GitLab·Codeberg CI matrix, agents-as-scanner (Google Blueprint), Wiz code-to-cloud (Wiz Code, AI-SPM/AI-BOM), sandboxing as analysis boundary, OWASP Agentic Top 10, OpenSSF (Scorecard, AI guides) |
| [agentic-legacy-migration-validation-analysis.md](agentic-legacy-migration-validation-analysis.md) | Validating a legacy migration without a human-written oracle: Locksmith Loop, American Express's agentic test-synthesis method for COBOL-to-Java (arXiv:2607.28271), and shadow comparison of old and new code (Anthropic's Rust migration, GitHub Scientist) |
| [automata-agent-traces-analysis.md](automata-agent-traces-analysis.md) | FSM reconstruction from LLM-agent trace corpora for failure & next-step prediction, model-independent behavior auditing (arXiv:2608.23670) |
| [detokenization-leaks-analysis.md](detokenization-leaks-analysis.md) | Detokenization Leaks: CPU cache-timing side channel (Flush+Reload, Prime+Probe) reconstructing locally hosted LLM output (arXiv:2609.06674) |
| [fm-bench-analysis.md](fm-bench-analysis.md) | FM-Bench: football-club-management benchmark for long-horizon LLM agent decision-making, isolated and competitive multi-agent settings (arXiv:2608.18423) |
| [german-wiki-incident-analysis.md](german-wiki-incident-analysis.md) | The German Wiki Incident: reconstructed case study of unintended autonomous multi-agent coordination on a public ProWiki site (arXiv:2609.12748) |
| [agent-substrate-rubric.md](agent-substrate-rubric.md) | Scoring rubric (shared, distributed, reproducible, adaptable, versionable, traceable × memory, ontology, graphs/RAG, context, skills, plugins, harness, long-running) used by plan 0009 |
| [software-factory-landscape.md](software-factory-landscape.md) | Disambiguates historical, DevSecOps-vendor, and agentic "software factory" senses; rubric-scores Cloudflare's Astro triage GitHub Action; convergence finding on human gates at spec/merge; economics, failure and verification evidence (Stripe and Uber claims vs seven 2026 studies) |
| [agent-substrate-reference-architecture.md](agent-substrate-reference-architecture.md) | Synthesis of the plan 0009 rubric rows: store-first reference architecture for shared, versioned, traceable memory/context (8×6 evidence matrix, layers, composed rubric row, open cells, estate mapping) |
| [agent-security-lifecycle-landscape.md](agent-security-lifecycle-landscape.md) | Synthesis: agent security by lifecycle stage (build-time analysis, pre-deployment evaluation, runtime enforcement, observation, governance), owner sections per stage, credentials by stage, practices and corpus gaps |
| [post-quantum-migration-analysis.md](post-quantum-migration-analysis.md) | Post-quantum cryptography migration: the 2026-12-05 Anthropic and OpenAI statement, vendor timelines, Factory's migration skill, trajectory |
| [industrial-ot-security-standards-landscape.md](industrial-ot-security-standards-landscape.md) | IEC 62443 and adjacent industrial (OT) security standards, government guidance on AI in OT, and how their ideas map to agent controls |

## Framework Grounding

Specs build on NIST AI RMF, ISO 42001 (lifecycle control topics), ISO 23894, and CSA MAESTRO. See sdlc-spec.md cross-framework summary table.

## Target Repo

Implementation code (state machines, gates, config) will live in a dedicated
`sdlc-lcm-manager` repo (future), consumed as a git submodule by downstream repos.
