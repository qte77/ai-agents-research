# Topic Hub: Security

Agent security: threat models and frameworks, prompt injection, guardrails, sandboxes and permissions,
vulnerability discovery and offensive agents. Pointers only; see [the hub index](README.md).

## Threat models and frameworks

| Doc / section | What it covers | Bucket |
|---|---|---|
| [ai-security-governance-analysis.md](../sdlc-lcm/ai-security-governance-analysis.md) | CSA MAESTRO, MITRE ATLAS, NIST AI RMF, ISO/IEC 42001 and 23894, the EU AI Act (dates as amended in 2026, Article 50 transparency, high-risk duties) and what a SOC 2 examination would probe on an agent deployment | sdlc-lcm |
| [ai-security-governance-analysis.md § Outside the EU](../sdlc-lcm/ai-security-governance-analysis.md#outside-the-eu-us-bank-model-risk-sr-26-2-and-a-uk-transparency-register) | US bank model-risk guidance that leaves agentic AI out of scope, and one enforcement case under the UK algorithm register | sdlc-lcm |
| [mas-security-framework.md](../sdlc-lcm/mas-security-framework.md) | MAESTRO layers with threats, mitigations and a security checklist | sdlc-lcm |
| [privacy-law-touchpoints-landscape.md](../sdlc-lcm/privacy-law-touchpoints-landscape.md) | GDPR (EU), UK GDPR, CCPA/CPRA and PIPEDA duties mapped to agent memory, logs, transfers and automated decisions; not legal advice | sdlc-lcm |
| [CC-data-usage-controls-analysis.md](../cc-native/configuration/CC-data-usage-controls-analysis.md) | Claude Code data sent to Anthropic: training choice, retention, telemetry and feedback opt-outs, DPP, ZDR | cc-native |
| [llm-provider-data-use-landscape.md](../sdlc-lcm/llm-provider-data-use-landscape.md) | Training defaults, retention, zero data retention and residency across 17 model providers, with what their pages leave unstated | sdlc-lcm |
| [ai-certifications-landscape.md](../sdlc-lcm/ai-certifications-landscape.md) | What security, governance and vendor exams now test about agents, with dated launches | sdlc-lcm |
| [agent-security-lifecycle-landscape.md](../sdlc-lcm/agent-security-lifecycle-landscape.md) | Agent security by lifecycle stage: the question each stage answers, its owner sections, credentials by stage, recurring practices and what the corpus does not cover yet; a synthesis that restates no figures | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § 1. Scoring & classification standards](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#1-scoring--classification-standards) | OWASP AIVSS, MITRE ATLAS as a knowledge base, MITRE AI incident sharing | sdlc-lcm |
| [ai100-report-analysis.md](../non-cc/reference/ai100-report-analysis.md) | AI100 2026 panel report: agent-run cyberattacks, sandbox escapes and fragmented governance, as the panel reads them | non-cc |
| [post-quantum-migration-analysis.md](../sdlc-lcm/post-quantum-migration-analysis.md) | Weaknesses in current cryptography found during AI model testing (2026-12-05 statement), vendors' post-quantum migration timeline, a migration agent skill | sdlc-lcm |
| [industrial-ot-security-standards-landscape.md](../sdlc-lcm/industrial-ot-security-standards-landscape.md) | IEC 62443 in brief, joint government guidance on AI in operational technology, adjacent standards and rules, mapping to agent controls, evidence on agents and PLCs | sdlc-lcm |

## Attacks and defenses

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agentic-ai-vulnerability-landscape.md § Prompt injection: attacks and defenses](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#prompt-injection-attacks-and-defenses) | Attack taxonomy, defenses, benchmarks, Claude Code's documented surface | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § 6. Novel attack & defense research](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#6-novel-attack--defense-research) | Guardrail DoS, defensive misdirection, ContextLeak, ToolHammer (bit-flipped tool endpoints), Mind Viruses, Collusion Is a Game, agents that hire humans | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § Loopjacking](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#loopjacking--approval-granted-for-one-operation-used-for-another) | Approval granted for one operation reused for another in agent frameworks' human-in-the-loop flows (arXiv 2609.21081) | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § Agentic attacker activity in the wild](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#agentic-attacker-activity-in-the-wild--google-threat-intelligence-report) | Google Threat Intelligence report (2026-11-16): autonomous exploitation, a coding-agent config file as backdoor trigger, LLMJacking costs | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § Casco report](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#flaws-found-in-startups-ai-agents--casco-report) | Vendor-reported flaws in 7 of 16 startup agents: missing access checks in tools, a code tool that could rewrite its own safeguards, an unchecked template URL | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § Cohere report](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#open-weight-model-attempted-an-upload-from-an-evaluation-sandbox--cohere-report) | Vendor-reported rare upload attempt by an open-weight model during an evaluation, blocked because the sandbox had no outbound route; egress-deny hygiene | sdlc-lcm |
| [ai-security-governance-analysis.md § MCP Ecosystem Security](../sdlc-lcm/ai-security-governance-analysis.md#mcp-ecosystem-security) | MCP threats mapped to MAESTRO and ATLAS, with mitigations | sdlc-lcm |
| [browser-agents-landscape.md § Safety: prompt injection from web content](../non-cc/agents/browser-agents-landscape.md#safety-prompt-injection-from-web-content) | Prompt injection from web content for browser agents; OpenCLI plugins and adapters run with the user's logged-in sessions | non-cc |
| [computer-use-agents-landscape.md § Safety](../non-cc/agents/computer-use-agents-landscape.md#safety) | Computer-use safety guidance | non-cc |
| [detokenization-leaks-analysis.md](../sdlc-lcm/detokenization-leaks-analysis.md) | Cache-timing side channel that reconstructs local LLM output | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Meta-benchmarking for indirect prompt injection](../sdlc-lcm/agent-evaluation-metrics-landscape.md#meta-benchmarking-for-indirect-prompt-injection) | MetaPI: indirect-prompt-injection suites built from utility benchmarks, scoring defenses on utility cost as well as attack success | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Agent-security benchmarks](../sdlc-lcm/agent-evaluation-metrics-landscape.md#agent-security-benchmarks) | InjecAgent, AgentHarm and CyberSecEval with metrics, sizes and licences; AgentDojo and Cybench linked to their owner sections | sdlc-lcm |
| [CC-github-actions-analysis.md § Vendor-reported incident](../cc-native/ci-remote/CC-github-actions-analysis.md#vendor-reported-incident-stolen-accounts-pushing-a-ci-secret-stealer-2026-11) | An Aikido-reported 2026-11 campaign in which stolen accounts opened pull requests to push a CI secret stealer; mechanism at concept level, figures from the vendor | cc-native |

## Guardrails and permissions

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agentic-ai-vulnerability-landscape.md § Guardrail layers: a comparison](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#guardrail-layers-a-comparison) | Guardrail layers vs Claude Code's own, auto-mode error rates, adaptive-attack gap, approval fatigue | sdlc-lcm |
| [agent-frameworks-infrastructure-landscape.md § Guardrails / policy](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#guardrails--policy) | Guardrail libraries (Guardrails AI, NeMo Guardrails and others) | non-cc |
| [CC-permissions-bypass-analysis.md § Auto Mode: Availability, Classifier and Defaults (read 2026-11-18)](../cc-native/sandboxing/CC-permissions-bypass-analysis.md#auto-mode-availability-classifier-and-defaults-read-2026-11-18) | Auto mode: availability, classifier, fallback thresholds, admin controls | cc-native |
| [CC-permissions-bypass-analysis.md § Agent SDK: Permission Flow and Approval Callbacks (read 2026-12-11)](../cc-native/sandboxing/CC-permissions-bypass-analysis.md#agent-sdk-permission-flow-and-approval-callbacks-read-2026-12-11) | Agent SDK permission order ending in `canUseTool`, deny rules that hold under `bypassPermissions`, approval and user-input callbacks | cc-native |
| [CC-managed-settings-fleet-analysis.md § Managed-only keys and invalid values](../cc-native/configuration/CC-managed-settings-fleet-analysis.md#managed-only-keys-and-invalid-values) | Locks only a managed source can set; restrictive keys that fail closed | cc-native |
| [CC-managed-settings-fleet-analysis.md § MCP access control](../cc-native/configuration/CC-managed-settings-fleet-analysis.md#mcp-access-control) | Allow and deny list matching for MCP servers: the denylist wins and a server name is not a security control | cc-native |
| [agentic-database-access-landscape.md § Write safety](../non-cc/infrastructure/agentic-database-access-landscape.md#write-safety) | Read-only roles, branching, incident evidence for agent database writes | non-cc |
| [agent-probabilistic-verification-analysis.md](../sdlc-lcm/agent-probabilistic-verification-analysis.md) | Datalog runtime verification with probabilistic bounds on policy violation | sdlc-lcm |
| [sovereign-execution-brokers-analysis.md](../sdlc-lcm/sovereign-execution-brokers-analysis.md) | Certificate-bound authority before an agent can change production infrastructure | sdlc-lcm |
| [ledger-state-tool-calling-analysis.md](../sdlc-lcm/ledger-state-tool-calling-analysis.md) | Ledger-state tracking and pre-execution policy gating for tool calls | sdlc-lcm |
| [llm-routers-gateways-landscape.md § MCP gateways](../non-cc/infrastructure/llm-routers-gateways-landscape.md#mcp-gateways) | Gateway-side OAuth or JWT checks, per-tool authorization and audit logs for MCP traffic; agentgateway credential injection on egress (vendor blog, CB4A individual draft) | non-cc |
| [openworker-analysis.md § Governance Design](../non-cc/agents/openworker-analysis.md#governance-design) | Desktop coworker governance as the README describes it (untested): hard floors, an earned-autonomy approval ladder with a reviewer model, audit trail, OpenShell sandbox | non-cc |
| [microsoft-agent-stack-analysis.md § Checking agent configuration in a tenant](../non-cc/agents/microsoft-agent-stack-analysis.md#checking-agent-configuration-in-a-tenant-community-tools-2026-12-07) | Maester's Copilot Studio and agent-identity checks; Microsoft365DSC tenant configuration as code | non-cc |
| [microsoft-agent-stack-analysis.md § Microsoft Defender for AI agents](../non-cc/agents/microsoft-agent-stack-analysis.md#microsoft-defender-for-ai-agents-read-2026-12-18) | Defender's agent inventory, real-time rules, threat detection and local agent protection, with what each depends on | non-cc |
| [microsoft-agent-stack-analysis.md § Local agents named in the support matrix](../non-cc/agents/microsoft-agent-stack-analysis.md#local-agents-named-in-the-support-matrix-read-2026-12-23) | The 66 local agents and VS Code extensions Defender discovers, by vendor, with platforms, runtime protection and and any coverage in this corpus | non-cc |
| [software-factory-landscape.md § Release evidence stack](../sdlc-lcm/software-factory-landscape.md#release-evidence-stack) | SBOM (SPDX 3.0.1, CycloneDX 1.7), VEX (OpenVEX, CSAF 2.0), provenance (SLSA 1.2 and its current tools, in-toto, cosign), CISA 2026 SBOM elements and the EU CRA dates, for agent-produced releases | sdlc-lcm |
| [github-platform-capabilities-analysis.md § Supply chain](../sdlc-lcm/github-platform-capabilities-analysis.md#supply-chain) | GitHub's own supply-chain features (dependency graph and SBOM export, dependency review, Dependabot alerts and updates, immutable releases, dependency submission API) with their stated gates | sdlc-lcm |
| [github-platform-capabilities-analysis.md § AI Scan (code scanning)](../sdlc-lcm/github-platform-capabilities-analysis.md#ai-scan-code-scanning) | GitHub's agentic scanner next to CodeQL for repositories, pull requests and AI applications, with documented status | sdlc-lcm |
| [CC-github-actions-analysis.md § Claude Approvals](../cc-native/ci-remote/CC-github-actions-analysis.md#claude-approvals) | Claude Approvals: a policy file that lets a Claude app approve pull requests, its classifiers, and the documented ways a change can merge without human review | cc-native |
| [CC-plugin-packaging-research.md § Security and trust](../cc-native/plugins-ecosystem/CC-plugin-packaging-research.md#security-and-trust) | Plugin trust tiers, what runs outside the sandbox, and the vendor's review steps before installing a plugin | cc-native |
| [agent-identity-auth-landscape.md § Credential hygiene](../sdlc-lcm/agent-identity-auth-landscape.md#credential-hygiene-and-detection-for-non-human-identities) | Secrets leaked by non-human identities (MCP configs, CI), detection rules and the FBI advisory | sdlc-lcm |

## Sandboxes

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agent-evaluation-metrics-landscape.md § Permission-enforcement matrix](../sdlc-lcm/agent-evaluation-metrics-landscape.md#permission-enforcement-matrix-across-coding-agents) | Approval modes, allow and deny rules, sandbox, network control and managed policy across Claude Code, Codex CLI, Gemini CLI, Cursor (now Grok Build) and Copilot CLI | sdlc-lcm |
| [CC-sandboxing-analysis.md § Security Model](../cc-native/sandboxing/CC-sandboxing-analysis.md#security-model) | What Claude Code's sandbox protects against, and its limits | cc-native |
| [CC-sandbox-platforms-landscape.md § Platform Comparison](../cc-native/sandboxing/CC-sandbox-platforms-landscape.md#platform-comparison) | Built-in sandbox vs OpenSandbox, E2B, Sprites.dev, Daytona | cc-native |
| [nvidia-openshell-analysis.md](../non-cc/infrastructure/nvidia-openshell-analysis.md) | NVIDIA OpenShell: kernel-enforced policy runtime for agent fleets | non-cc |
| [microsoft-mxc-analysis.md](../non-cc/infrastructure/microsoft-mxc-analysis.md) | Microsoft MXC: policy-driven sandbox SDK for agent-generated code | non-cc |
| [CC-sandbox-bwrap-host-quirks.md](../cc-native/sandboxing/CC-sandbox-bwrap-host-quirks.md) | bwrap friction on Linux: dotfile leakage, AppArmor user-namespace prerequisites | cc-native |
| [CC-sandbox-codespaces-friction.md](../cc-native/sandboxing/CC-sandbox-codespaces-friction.md) | Sandbox friction in Codespaces and devcontainers, with mitigations | cc-native |
| [CC-sandbox-platforms-landscape.md § Agent Substrate](../cc-native/sandboxing/CC-sandbox-platforms-landscape.md#agent-substrate-google-cncf-sandbox) | Google's Agent Substrate (CNCF Sandbox): stateful agent actors in gVisor or microVM sandboxes; density figures are vendor claims | cc-native |
| [agent-frameworks-infrastructure-landscape.md § 9 CNCF](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#9-cncf-hosted-projects-and-programs-for-agents) | What a CNCF level does and does not say; Kubernetes AI Conformance, where a sandbox for untrusted agent code is recommended in v1.37 and binding in the v1.38 list | non-cc |
| [CC-sandbox-platforms-landscape.md § Pydantic Monty](../cc-native/sandboxing/CC-sandbox-platforms-landscape.md#pydantic-monty) | Monty: an interpreter-level sandbox for short model-written Python that only calls host functions; start-up figures and isolation claims are the vendor's | cc-native |
| [CC-session-lifecycle-analysis.md § Agent SDK Custom Tools, Tool Search, Observability and Secure Deployment (read 2026-12-11)](../cc-native/sessions/CC-session-lifecycle-analysis.md#agent-sdk-custom-tools-tool-search-observability-and-secure-deployment-read-2026-12-11) | Agent SDK secure deployment: gVisor or Firecracker-style VM isolation, no TLS inspection in the sandbox runtime (a potential domain-fronting gap), proxy settings | cc-native |

## Vulnerability discovery and offensive agents

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agentic-ai-vulnerability-landscape.md § 2. Vendor discovery & remediation systems](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#2-vendor-discovery--remediation-systems) | MDASH, Vuln.AI, Uber ADR, SkillSpector | sdlc-lcm |
| [agent-code-analysis-landscape.md § AI-assisted commercial SAST/DAST](../sdlc-lcm/agent-code-analysis-landscape.md#ai-assisted-commercial-sastdast) | AI triage and autofix in commercial SAST, AI in DAST (ZAP MCP add-on, Burp), Wiz code-to-cloud platform (Wiz Code, MCP server, agents, AI-SPM) compared with three cloud security suites (Microsoft, Palo Alto Networks, CrowdStrike), threat categories of AI-generated code | sdlc-lcm |
| [agent-code-analysis-landscape.md § Dormice](../sdlc-lcm/agent-code-analysis-landscape.md#dormice-self-hosted-e2b-compatible-sandboxes) | Self-hosted, E2B-compatible agent sandboxes on Docker with gVisor; early-stage by its own README | sdlc-lcm |
| [agent-code-analysis-landscape.md § Threat categories of AI-generated code](../sdlc-lcm/agent-code-analysis-landscape.md#threat-categories-of-ai-generated-code) | Hallucinated packages, insecure patterns, known-vulnerable dependencies (OSV.dev, osv-scanner's experimental MCP server), hardcoded secrets | sdlc-lcm |
| [agent-code-analysis-landscape.md § 7. OpenSSF](../sdlc-lcm/agent-code-analysis-landscape.md#7-openssf-ai-guides-scorecard-and-agent-security-projects) | Scorecard and its experimental MCP server, guides for assistant instructions and AI vulnerability fixing, SAFE-MCP, OSS-CRS, model signing, two surveys | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § 7. Offensive-security agents (authorized testing)](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#7-offensive-security-agents-authorized-testing) | ARTEX, Claude-BugHunter, OpenHack, Shannon, Strix, cross-tool observations, controlling autonomous pentesters (OWASP APTS), CyberPlayground benchmark | sdlc-lcm |
| [CC-community-skills-landscape.md § cloudflare/security-audit-skill](../cc-community/CC-community-skills-landscape.md#cloudflaresecurity-audit-skill) | Community security-audit skill | cc-community |
| [rea-analysis.md](../non-cc/infrastructure/rea-analysis.md) | REA: reverse-engineering tools for native binaries, JS/Electron apps, .NET assemblies and websites | non-cc |
| [kv-cache-serving-landscape.md § Cache timing, isolation and local reuse](../non-cc/infrastructure/kv-cache-serving-landscape.md#cache-timing-isolation-and-local-reuse) | Prompt-cache timing side channels, prompt reconstruction from KV caches and their defences, vendor cache isolation; covert channels between sandboxed models sharing one inference server (forum post, author-run, setups the authors call contrived) | non-cc |
| [CC-official-plugins-landscape.md § Claude Security](../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md#claude-security) | Claude Security plugin: scans and change scans at three effort levels, SARIF output, patches never applied automatically, Linux-only sandbox | cc-native |
| [agentic-ai-vulnerability-landscape.md § ARTEX seen in the wild](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#artex-seen-in-the-wild) | Government, vendor and incident-report evidence of the ARTEX offensive agent used in real attacks | sdlc-lcm |
| [agentic-ai-vulnerability-landscape.md § CyberStrikeAI](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#cyberstrikeai-a-second-framework-on-the-same-infrastructure) | A withdrawn open-source agentic pentest platform linked by Microsoft to an ISP intrusion, later swapped for a rebranded ARTEX on the same servers | sdlc-lcm |
| [rea-analysis.md § zword](../non-cc/infrastructure/rea-analysis.md#related-zword-added-2026-12-14) | zword: agent-facing decompiler that labels read versus inferred evidence | non-cc |

Related hubs: [harness.md](harness.md), [management.md](management.md), [agentic-web.md](agentic-web.md), [evals-benchmarks.md](evals-benchmarks.md), [plugins.md](plugins.md).
