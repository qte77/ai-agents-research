---
title: "AI Security & Governance Frameworks Analysis"
purpose: Analysis of AI security and governance frameworks (MAESTRO, MITRE ATLAS, NIST AI RMF, ISO 42001/23894) plus the EU AI Act regulation text and SOC 2 touchpoints, applicable to multi-agent systems.
created: 2026-03-01
updated: 2026-12-21
status: assess
---

Analysis of four frameworks (overview below), plus the EU AI Act regulation text
(section 5) and SOC 2 touchpoints (section 6), applicable to the Agents-eval multi-agent
evaluation system (PydanticAI-based MAS evaluating academic papers via LLM providers).

**Category**: Research / Informational
**Authority**: [Security policy](https://github.com/qte77/ai-agents-research/security/policy) for CVE status;
[mas-security-framework.md](mas-security-framework.md) for MAESTRO implementation
**Created**: 2026-03-01

## Framework Overview

| Framework | Type | Certifiable | Focus | MAS Relevance |
| --- | --- | --- | --- | --- |
| CSA MAESTRO | Threat model | No | Multi-agent system threats (7 layers) | Direct — designed for MAS |
| MITRE ATLAS | Attack taxonomy | No | Adversarial tactics/techniques for AI/ML | High — maps attacker TTPs |
| NIST AI RMF 1.0 | Risk framework | No (voluntary) | AI lifecycle risk management | Medium — governance structure |
| ISO 42001 / 23894 | Standards | Yes (42001) | AI management system / AI risk guidance | Medium — certification path |

## 1. MAESTRO (Cloud Security Alliance)

**Source**: [MAESTRO](https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro), published on the Cloud Security Alliance blog by Ken Huang (2025-02-06); the [OWASP Multi-Agentic System Threat Modeling Guide v1.0](https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/) is a separate document
**Existing coverage**: Comprehensive — see [mas-security-framework.md](mas-security-framework.md)

### 7-Layer Threat Model

| Layer | Focus | Key Concern |
| --- | --- | --- |
| 1. Model | LLM security | Prompt injection, data leakage |
| 2. Agent Logic | Agent behavior | Input validation, type safety |
| 3. Integration | External services | Service failures, API key exposure |
| 4. Monitoring | Observability | Log injection, sensitive data in traces |
| 5. Execution | Runtime safety | Resource exhaustion, race conditions |
| 6. Environment | Infrastructure | Container isolation, secret management |
| 7. Orchestration | Coordination | Registration hijacking, execution order |

### Implementation Status in Agents-eval

Controls implemented across sprints 5-6:

- **Layer 1**: Structured outputs with Pydantic schema validation; prompt injection
  sanitization (`tests/security/`)
- **Layer 3**: SSRF prevention with domain allowlisting
  (`src/app/utils/url_validation.py`); HTTPS enforcement
- **Layer 4**: Log scrubbing for sensitive data (API keys, tokens); structured
  logging with loguru
- **Layer 5**: Per-component timeouts; bounded iteration
- **Layer 6**: `.env` excluded from VCS; credentials from environment variables

### Unique Value

- Purpose-built for multi-agent architectures — no adaptation needed
- Prescriptive control mappings (what to implement, not just what to watch for)
- Agent lifecycle governance (provisioning, access, deprovisioning)
- Direct regulatory alignment (NIST AI RMF, EU AI Act)

## 2. MITRE ATLAS

**Source**: [MITRE ATLAS](https://atlas.mitre.org/)
**Existing coverage**: Minimal — name and scope referenced in
[Security policy](https://github.com/qte77/ai-agents-research/security/policy)

### Framework Structure

ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems) extends
the ATT&CK methodology to AI/ML systems. Uses the same Tactics → Techniques →
Procedures hierarchy with `AML.Txxxx` technique IDs.

**Tactics** cover the full AI attack lifecycle. ATLAS data v5.6.0 (release v2026.11,
read 2026-12-07 from the [ATLAS data repository][atlas-data]) lists 16 tactics:
Reconnaissance, Resource Development, Initial Access, AI Model Access, Execution,
Persistence, Privilege Escalation, Defense Evasion, Credential Access, Discovery, Lateral
Movement, Collection, AI Attack Staging, Command and Control, Exfiltration and Impact.
There is no tactic named "Agentic Behaviors"; agent-specific coverage appears as
techniques (for example AML.T0053 AI Agent Tool Invocation, AML.T0080 AI Agent Context
Poisoning, AML.T0110 AI Agent Tool Poisoning). Technique IDs and names below were
checked against that data file; descriptions in the right-hand columns are this
corpus's reading, not ATLAS text.

### Key Techniques for Multi-Agent Systems

| Technique | Name | MAS Relevance |
| --- | --- | --- |
| AML.T0051 | LLM Prompt Injection | One agent's output becomes another's prompt — injection propagates across the agent graph; attack/defense taxonomy: [vulnerability landscape](agentic-ai-vulnerability-landscape.md#prompt-injection-attacks-and-defenses) |
| AML.T0054 | LLM Jailbreak | Bypassing safety guardrails on individual agents corrupts downstream reasoning |
| AML.T0056 | Extract LLM System Prompt | Recovering agent system prompts reveals orchestration logic and trust assumptions |
| AML.T0010 | AI Supply Chain Compromise | Compromising agent frameworks (PydanticAI), tool registries (MCP), or model weights (sub-techniques include AML.T0010.005 AI Agent Tool) |
| AML.T0043 | Craft Adversarial Data | Poisoning evaluation datasets to corrupt benchmark integrity |
| AML.T0024 | Exfiltration via AI Inference API | Inference-API access used to extract private information (ATLAS sub-techniques: training-data membership inference, model inversion, model extraction) |
| AML.T0096 | AI Service API | Adversary command-and-control channel hidden in normal AI-service API traffic (a Command and Control technique in ATLAS) |
| AML.T0098 | AI Agent Tool Credential Harvesting | Agent tools used to collect credentials from the sources they connect to |

### Agentic AI Attack Surfaces (2024-2025)

ATLAS expanded to cover AI agents that take autonomous actions:

- **Multi-hop injection**: Poisoned output from one agent cascades to downstream
  agents in the evaluation pipeline
- **Tool parameter injection**: Attacker-controlled content modifies tool call
  arguments
- **Credential abuse**: Agents manipulated to exfiltrate API keys via outputs or
  logs
- **Tool scope creep**: Agent convinced to use tools beyond its operational envelope
- **Capability laundering via task decomposition**: A weaker, unaligned orchestrator
  splits a harmful task into benign-looking subproblems and consults a stronger
  aligned model independently on each, reassembling the results locally — no single
  interaction trips the aligned model's refusal, so per-turn safety evaluation misses
  the composed capability ([Russinovich et al., "Divide, Consult, Conquer," arXiv:2609.15383](https://arxiv.org/abs/2609.15383)).
  Evaluated across GPT-5.5, Claude Opus 4.8, and Grok-4.3 as consultants on CyBench,
  BountyBench, and CBRN rubric tasks; consultation raised one orchestrator's mean
  CBRN attack-chain rubric score from 62.3 to 83.1 (of 100)

### Applicability to Agents-eval (ATLAS)

| Component | ATLAS Threat | Specific Risk |
| --- | --- | --- |
| PydanticAI agents | AML.T0051, AML.T0054 | System prompts overridden via injected inputs in evaluation datasets |
| PeerRead dataset ingestion | AML.T0043 | Poisoned papers skew evaluation metrics |
| Tool registry / function calls | AML.T0053 | Evaluation tools (file I/O, HTTP) are attack surfaces if scope is unbounded |
| API credentials | AML.T0098 | Prompt injection could harvest keys via agent tools, outputs or logs |
| Agent graph orchestration | AML.T0080 | Compromised evaluation agent corrupts downstream assessments |
| Trace/artifact collection | AML.T0024 | Inference-API outputs retained in traces may leak training-data or model information |

### How ATLAS Complements MAESTRO

| Dimension | ATLAS | MAESTRO |
| --- | --- | --- |
| Perspective | Attacker (red-team TTPs) | Defender (control mappings) |
| Evidence base | Real-world case studies and incidents | Prescriptive checklists |
| Coverage | Broad ML/AI attack surface (non-LLM included) | Multi-agent topology-specific |
| Detection | Per-technique detection signals | Operational monitoring controls |
| ATT&CK integration | Direct mapping to ATT&CK for unified threat modeling | Standalone |
| Regulatory alignment | Indirect | Direct (NIST, EU AI Act) |

**Combined use**: ATLAS enumerates the threat landscape (what attacks exist);
MAESTRO maps those threats to operational controls (what to implement). Example:
ATLAS AML.T0051 (Prompt Injection) + MAESTRO Layer 1 threat table → together
define both the attack vector taxonomy and the control set.

## 3. NIST AI Risk Management Framework

**Source**: [NIST AI 100-1](https://www.nist.gov/artificial-intelligence/executive-order-safe-secure-and-trustworthy-artificial-intelligence) (January 2023)
**Companion**: [NIST AI 600-1 Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1) (July 2024)
**Existing coverage**: Brief reference in [Security policy](https://github.com/qte77/ai-agents-research/security/policy)

### Four Core Functions

The framework organizes AI risk management into four iterative, interconnected
functions applied continuously throughout the AI lifecycle.

#### GOVERN — Culture, Policies, Accountability

Establishes organizational structures that enable risk management. Without
governance, Map/Measure/Manage are ad hoc. Category titles below were checked against
the [NIST AI RMF Playbook][nist-playbook] (read 2026-12-07).

| Category | Description |
| --- | --- |
| GOVERN 1 | Policies and practices for mapping, measuring and managing AI risk in place and implemented (1.5 planned monitoring and review; 1.6 AI system inventory) |
| GOVERN 2 | Accountability structures: documented roles, AI risk training, executive responsibility |
| GOVERN 3 | Workforce diversity, equity, inclusion and accessibility; human roles and oversight defined (3.2) |
| GOVERN 4 | Risk-aware organizational culture (red-teaming, impact documentation, incident sharing) |
| GOVERN 5 | Engagement with relevant AI actors and feedback processes |
| GOVERN 6 | Policies for third-party software, data and supply-chain risk |

**MAS application**: Define risk appetite for evaluation confidence thresholds;
assign risk owner; review LLM provider API terms (GOVERN 6); document how
evaluation errors are communicated (GOVERN 4).

#### MAP — Context, Risk Identification, Categorization

Establishes the context in which the AI system operates and identifies risks
before measurement begins.

| Category | Description |
| --- | --- |
| MAP 1 | Context established and understood (purpose, deployment, stakeholders; 1.6 requirements and socio-technical impact) |
| MAP 2 | Categorization of the AI system (task, knowledge limits, test and validation considerations) |
| MAP 3 | Capabilities, targeted usage, benefits and costs understood (incl. 3.5 human oversight processes) |
| MAP 4 | Risks and benefits mapped for all components, including third-party software and data |
| MAP 5 | Impacts to individuals, groups, communities and society characterized (5.1 likelihood and magnitude) |

**MAS application**: Document intended use vs foreseeable misuse; catalog AI
supply chain (PydanticAI, LLM APIs, PeerRead); identify stakeholder impact
(paper authors, reviewers, institutions).

#### MEASURE — Assessment, Metrics, Monitoring

Applies quantitative and qualitative methods to analyze and track risks,
converting subjective awareness into evidence-based understanding.

| Category | Description |
| --- | --- |
| MEASURE 1 | Appropriate methods and metrics identified and applied |
| MEASURE 2 | AI systems evaluated for trustworthy characteristics (2.5 validity and reliability, 2.6 safety, 2.7 security and resilience, 2.10 privacy, 2.11 fairness and bias) |
| MEASURE 3 | Mechanisms for tracking identified AI risks over time |
| MEASURE 4 | Feedback on the efficacy of measurement gathered and assessed |

**Trustworthiness characteristics**: Accuracy/reliability, explainability,
fairness/bias, privacy, safety, security/resilience, transparency, accountability.

**MAS application**: Benchmark evaluations against human ground truth; disaggregate
scores for bias testing; implement confabulation detection; red-team for prompt
injection via adversarial paper content.

#### MANAGE — Treatment, Response, Communication

Implements risk treatment decisions and establishes response processes.

| Category | Description |
| --- | --- |
| MANAGE 1 | AI risks prioritized, responded to and managed |
| MANAGE 2 | Strategies to maximize benefits and minimize harms planned and documented (2.4 mechanisms to deactivate misbehaving systems) |
| MANAGE 3 | Third-party risks and benefits managed |
| MANAGE 4 | Risk treatments, response, recovery and communication documented and monitored (4.1 post-deployment monitoring) |

**Treatment options**: Avoid, Mitigate, Transfer, Accept (with documented rationale).

**MAS application**: Pin LLM model versions; implement provider failover; add
verification agents for confabulation; attach confidence intervals to scores.

### Generative AI Profile (AI 600-1)

Extends AI RMF with twelve GenAI-specific risk categories:

| Risk Category | MAS Relevance |
| --- | --- |
| Confabulation | HIGH — LLM agents may fabricate paper details or citations |
| Data Privacy | MEDIUM — papers may contain author PII |
| Human-AI Configuration | HIGH — over-reliance on automated scores |
| Information Security | HIGH — prompt injection, credential exfiltration |
| Toxicity, Bias, Homogenization | HIGH — LLM bias in paper scoring |
| Value Chain / Component Integration | HIGH — three external LLM API dependencies |

**Agentic AI risks** (AI 600-1 extensions): prompt injection in tool outputs,
uncontrolled tool use, goal misalignment, multi-hop trust degradation, reduced
human oversight, context window manipulation.

## 4. ISO/IEC 42001 and ISO/IEC 23894

**Sources**: [ISO 42001:2023](https://www.iso.org/standard/81230.html),
[ISO 23894:2023](https://www.iso.org/standard/77304.html)
**Existing coverage**: Brief reference in [Security policy](https://github.com/qte77/ai-agents-research/security/policy)

### ISO 42001 — AI Management System (AIMS)

First international certifiable standard for AI governance. Follows ISO
High-Level Structure (Annex SL), enabling integration with ISO 27001, ISO 9001.

**Key clauses** (PDCA structure):

| Clause | Title | Content |
| --- | --- | --- |
| 4 | Context of the Organization | Internal/external issues, stakeholder needs, AIMS scope |
| 5 | Leadership | Top management commitment, AI policy, roles |
| 6 | Planning | Risk/opportunity assessment, AI objectives, AI impact assessment |
| 7 | Support | Resources, competence, awareness, communication |
| 8 | Operation | Lifecycle controls, data management, supplier assessment |
| 9 | Performance Evaluation | Monitoring, internal audit, management review |
| 10 | Improvement | Corrective action, continual improvement |

**Annex A controls**: not read in the published standard. The ISO/IEC 42001 text is paywalled, and
the ISO catalogue page returned HTTP 403 to both a plain fetch and a headless-browser fetch
(2026-12-07). The nearest free source is the Microsoft-provided [AI RMF to ISO/IEC 42001
crosswalk][nist-42001-xwalk] that NIST hosts (read 2026-12-07). It maps the final draft (FDIS), is
dated 23 May 2023 and numbers the controls B.x.y. Its control titles include an AI system impact
assessment process and its documentation (B.5.2 to B.5.5), AI system verification and validation
(B.6.2.4), acquisition, quality, provenance and preparation of data (B.7.3 to B.7.6), and
allocating responsibilities, suppliers and customers (B.10.2 to B.10.4). The published standard's
numbering may differ from the draft's, so this doc names ISO 42001 controls by topic, not by ID;
check a purchased copy before citing an ID.

### ISO 23894 — AI Risk Management Guidance

Extends ISO 31000 (generic risk management) with AI-specific considerations.
Guidance document (not certifiable).

**Risk management process** (adapted for AI):

1. **Scope and context**: AI system purpose, stakeholders, risk criteria
2. **Risk identification**: Source-based (data, algorithms, environment) and
   event-based (failure modes, misuse, emergent behaviors)
3. **Risk analysis**: Likelihood estimation (accounting for AI non-determinism),
   consequence assessment (individual, group, societal)
4. **Risk evaluation**: Compare against criteria, prioritize for treatment
5. **Risk treatment**: Avoid, Modify, Share, Retain
6. **Monitoring**: Ongoing performance monitoring, incident tracking, register
   updates

**AI-specific risk categories**:

| Category | Examples |
| --- | --- |
| Data risks | Bias in training data, data poisoning, distribution shift |
| Model risks | Adversarial vulnerability, lack of robustness, unexplainability |
| Integration risks | Automation bias, unsafe human-AI interaction, feedback loops |
| Operational risks | Misuse by operators, out-of-distribution deployment, model drift |
| Lifecycle risks | Inadequate testing, insufficient monitoring, uncontrolled updates |

### ISO 42001 vs ISO 23894

| Dimension | ISO 42001 | ISO 23894 |
| --- | --- | --- |
| Type | Requirements (shall) | Guidance (should) |
| Certifiable | Yes | No |
| Scope | Entire AI management system | Risk management process only |
| Output | AIMS with controls, SoA, audits | Risk register, treatment plan |
| When to use | Certification needed; full AIMS | Building risk assessment process |

**Integration**: ISO 23894 provides the risk methodology that ISO 42001 Clause 6.1
requires. ISO 23894 answers "how do we identify AI risks?"; ISO 42001 answers
"how do we govern the entire AI management process?"

### Applicability to Agents-eval (ISO)

**Highest-priority ISO 42001 control topics** (named by topic; IDs not checked, see above):

- **AI system impact assessment**: Evaluation outputs influence research decisions —
  requires documented impact assessment
- **Data quality and provenance**: PeerRead dataset provenance, quality, and bias
  assessment
- **AI system verification and validation**: Multi-agent evaluation accuracy
  validated against ground truth
- **Bias and fairness** (topic only; no matching control title read): LLM judges inherit training data biases —
  requires bias testing
- **Suppliers**: LLM API providers require supplier assessment

**Highest-priority ISO 23894 risks**:

| Risk | Likelihood | Consequence | Treatment |
| --- | --- | --- | --- |
| LLM evaluation bias | HIGH | HIGH | Bias testing, multiple judge models, HITL validation |
| Specification gaming (Goodhart's Law) | MEDIUM | HIGH | Multi-dimensional evaluation, periodic metric review |
| Data distribution shift | HIGH | MEDIUM | Scope documentation, out-of-distribution testing |
| Agent coordination failures | MEDIUM | MEDIUM | Pydantic schema enforcement, circuit breakers |
| Over-reliance by downstream users | MEDIUM | HIGH | Limitation documentation, confidence indicators |

## 5. EU AI Act (Regulation (EU) 2024/1689)

**Sources**: the regulation as published in the Official Journal (12.7.2024) and the amending
[Regulation (EU) 2026/1744][eu-omnibus] ("Digital Omnibus on AI", OJ 24.7.2026), both read in full text
on EUR-Lex on 2026-12-07; the Commission's [AI Act policy page][ec-ai-act] for status. I read the
original text and the amending act separately, not a consolidated version, so check Article 113
against a consolidated text before relying on it. Evidence level: documented (law text);
the "for agents" readings are this corpus's own interpretation, not legal advice.

**Agents are not a category.** The 2024/1689 text contains no occurrence of "agentic" or "AI agent"
(searched the full text, read 2026-12-07). Obligations attach to the role (provider, deployer,
Article 3(3) and 3(4)) and to the classification of the AI system or model.

### Risk tiers and application dates (as amended)

| Tier | Key articles | Applies from |
| --- | --- | --- |
| Prohibited practices | Art. 5(1) (manipulation, exploiting vulnerabilities, social scoring, untargeted face scraping, emotion inference at work or school, and others); fines up to EUR 35 000 000 or 7 % of worldwide turnover, whichever is higher (Art. 99(3)) | 2 Feb 2025 (Art. 113 third paragraph, point (a)); two new prohibitions, points (ba) and (bb) on non-consensual intimate or child-abuse material generation, from 2 Dec 2026 |
| AI literacy | Art. 4 (providers and deployers support staff AI literacy) | 2 Feb 2025 (Chapters I and II); Art. 4 replaced by 2026/1744 (measures to support literacy, no guarantee of any individual's level) |
| Transparency | Art. 50 (below); fines up to EUR 15 000 000 or 3 % (Art. 99(4)(g)) | 2 Aug 2026 (Art. 113 second paragraph, general date) |
| General-purpose AI (GPAI) models | Arts. 51 to 55 (below) | 2 Aug 2025 (Chapter V, Art. 113(b)); models placed on the market before that date: 2 Aug 2027 (Art. 111(3)) |
| High-risk, Annex III use cases | Art. 6(2) and Annex III; Chapter III Sections 1 to 3 | 2 Dec 2027 (was 2 Aug 2026) |
| High-risk, Annex I products | Art. 6(1); Chapter III Sections 1 to 3 | 2 Aug 2028 (was 2 Aug 2027) |

### Article 50 transparency (relevant to agents that talk to people or generate content)

- **50(1), providers**: design AI systems that interact directly with people so the person is told it is
  an AI system, unless obvious to a reasonably well-informed person. A user-facing agent falls here
  (our reading).
- **50(2), providers**: outputs of systems generating synthetic audio, image, video or text must be marked
  in a machine-readable format and be detectable as artificially generated, as far as technically
  feasible; exempt where the system only assists standard editing or does not substantially alter the
  input. Providers of generative systems already on the market before 2 Aug 2026 must comply by
  2 Dec 2026 (new Art. 111(4), added by 2026/1744).
- **50(3), 50(4), deployers**: inform people exposed to emotion recognition or biometric categorisation;
  disclose deepfakes; disclose AI-generated text published to inform the public on matters of public
  interest, unless a human reviewed it and someone holds editorial responsibility.
- **50(5)**: information is given at the latest at first interaction or exposure, in an accessible form.
  **50(7)** (as replaced by 2026/1744): the Commission encourages codes of practice on marking and
  labelling and assesses whether adhering to one is adequate for 50(2) and 50(4).
- The application date was not moved: 2026/1744 amends Art. 113 points (a), (c) and a new (d), not the
  general 2 Aug 2026 date.

#### How one provider marks output: Claude

Read 2026-12-20 on Anthropic's own pages: the [text watermark docs][claude-watermark-docs], the
[announcement][claude-watermark-news] (2026-08-14) and the [help-centre article][claude-marking-help]
(last updated 2026-12-08 per its page data; where the two differ, the newer article is used).
Evidence level: documented by the vendor; this corpus tested nothing.

- **Why:** Anthropic says it signed the EU Code of Practice on Transparency of AI-Generated Content in
  July 2026 and marks output to comply with the Act. It applies the marks worldwide, because at launch it had
  no durable way to limit them by region.
- **Text:** a watermark carried in word choice, built on Google DeepMind's SynthID-Text method. Where
  several next words fit equally well, a key held by Anthropic, not plain randomness, settles the
  pick. It adds no tokens or characters, does not raise the cost to serve, and holds nothing about the
  user or organisation.
- **Files:** signed C2PA Content Credentials in the metadata of files Claude creates (for example PNG
  or JPEG), only where a surface offers Claude's file generation. Anthropic offers a free checker. Stripped
  metadata (format conversion, re-saving, screenshots) removes the credential.
- **Coverage:** models launched in the EU on or after 2 Aug 2026 mark from launch, and the help article says
  support for earlier models has since been added (the announcement still called it work in progress); its
  table lists which. Text from supported models is marked on the API, the
  Claude apps, Claude Code, Claude Cowork and Claude Tag, and through AWS, Google Cloud and Microsoft Foundry,
  though some platforms or features may not support every marking type.
- **Sampling caveat:** for six older models (Opus 4.6, Opus 4.5, Opus 3, Sonnet 4.6, Sonnet 4.5 and
  Haiku 4.5), a non-default `temperature`, `top_p` or `top_k` may drop the watermark. The docs say to
  omit all three if you need it, including any a framework sets for you.
- **Detection:** a detection API in private preview for eligible organisations (Anthropic names
  regulators, law enforcement, media, fact-checkers, researchers, educational bodies and EU civil
  society) and for select enterprises obliged to check marks on their own Claude output; wider access is
  planned.
- **Limits:** a match says only that Claude was likely involved, perhaps just as proofreader or
  translator. No match does not show that a person wrote the text, and the check says nothing about
  other models' output. Short passages, exact or factual text, code (comments can still carry it) and
  light proofreading carry little or no signal, and a full rewrite removes it.
- **For agents built on Claude (our reading):** Anthropic marks output at the model level. Whether a
  product built on it is itself a provider of a generative system with its own 50(2) duty, or only a
  deployer with 50(4) duties (such as disclosing AI-generated text published on matters of public
  interest unless a human reviewed it under editorial responsibility), is for that product's own
  assessment; Anthropic's help article advises builders to assess Article 50 themselves.

### GPAI model obligations (apply to the model provider, not to an agent built on an API)

- **Art. 51**: a GPAI model is classified as having systemic risk on high-impact capabilities or a
  Commission decision; presumed when cumulative training compute exceeds 10^25 floating-point
  operations (51(2); the EUR-Lex text renders the exponent as plain "1025" in text extraction).
- **Art. 53(1)**: providers keep technical documentation (a), give downstream AI-system providers
  information on capabilities and limits (b), keep a copyright-compliance policy (c) and publish a
  training-content summary (d). 53(2) exempts free and open-source models from (a) and (b) only if
  they are not systemic-risk models.
- **Art. 55(1)**: systemic-risk providers additionally evaluate with adversarial testing (a), assess and
  mitigate systemic risk (b), report serious incidents (c) and ensure cybersecurity (d).
- Our reading: a team that only calls a third-party model through an API is normally a downstream
  provider or deployer, and receives the model provider's Art. 53(1)(b) documentation. Fines on GPAI
  providers are in Art. 101 (up to 3 % or EUR 15 000 000); Art. 113(b) excepts Art. 101 from the 2025
  date, so on our reading of that article it applies from the general 2 Aug 2026 date.

### High-risk obligations relevant to agents

- **Classification**: Annex III areas include employment and workers' management, education and
  vocational training, and access to essential services (Annex III points 3 to 5). Art. 6(3) lets an
  Annex III system escape high-risk status when it only does a narrow procedural or preparatory task
  or improves a prior human result, but never when it profiles natural persons.
- **Becoming a provider**: under Art. 25(1) a deployer or other party takes on provider obligations when
  it substantially modifies a high-risk system or changes a system's intended purpose so that it becomes
  high-risk. Repurposing a general agent for an Annex III use is the exposure (our reading).
- **Deployer duties (Art. 26)**: human oversight by competent, trained, authorised staff (26(2)); relevant
  and representative input data where the deployer controls it (26(4)); monitoring and suspension on
  risk (26(5)); keeping automatically generated logs under its control for at least six months (26(6));
  informing workers before workplace use (26(7)); informing people subject to Annex III decisions
  (26(11)). Fundamental-rights impact assessment (Art. 27) applies only to certain deployers (public
  bodies, private entities providing public services, and some Annex III point 5 uses).
  Fines for deployer breaches: up to EUR 15 000 000 or 3 % (Art. 99(4)(e)); for SMEs the lower amount
  applies (Art. 99(6)).
- **Industrial products**: an agent shipped in an industrial product may also fall under the EU Cyber Resilience
  Act (our reading). Whether following IEC 62443 will count as CRA conformity is still open; see
  [industrial and OT security standards][ot-std].

### Have the dates moved? Status of the Digital Omnibus on AI

- **Adopted, in force.** Regulation (EU) 2026/1744 of 8 July 2026, published in OJ L on 24.7.2026,
  enters into force on the third day after publication (Art. 4 of that act); the Commission's policy
  page gives 27 July 2026 and states the Omnibus was adopted and is in force (page last updated
  27 Nov 2026, read 2026-12-07). The Commission proposed it on 19 Nov 2025 and the page records political
  agreement on 7 May 2026.
- **What moved**: Chapter III Sections 1 to 3 (high-risk classification, requirements, provider and
  deployer duties) from 2 Aug 2026 and 2 Aug 2027 to 2 Dec 2027 (Annex III) and 2 Aug 2028 (Annex I);
  Article 6(5) is excepted from the postponement.
- **What did not move**: the general 2 Aug 2026 date and so Art. 50; GPAI obligations from 2 Aug 2025.
- Watch: the Commission page says the 2 Dec 2026 prohibitions were added by the Omnibus; later changes
  after the read date are not covered.

### Outside the EU: US bank model risk (SR 26-2) and a UK transparency register

- **Federal Reserve SR 26-2** (letter dated 2026-04-17): the Federal Reserve, OCC and FDIC revised their model risk management guidance. It supersedes SR 11-7 (2011-04-04) and SR 21-8 (2021-04-09). The attached guidance says it is expected to be most relevant to banks with over $30 billion in total assets. Its footnote 3 states that generative AI and agentic AI models are novel and rapidly evolving and so are not within its scope. It adds that a bank's own risk management and governance practices should still guide the controls for such tools, and that the principles do apply to traditional statistical models and non-generative, non-agentic AI models ([letter][fed-sr262], [guidance PDF][fed-sr262-pdf]; read 2026-12-16). The letter page states no effective date, and the guidance sets no timeline for covering agentic AI. Concept: a regulator naming the gap instead of filling it, which leaves each bank's own governance to carry agents for now. Trajectory: a prescriptive 2011 text became a risk-based 2026 text with generative and agentic AI carved out; the next step is unknown.
- **UK Algorithmic Transparency Recording Standard (ATRS)**: the standard is mandatory for government departments and for arm's-length bodies that serve or deal directly with the public ([ATRS hub][atrs-hub]; read 2026-12-16). One case of enforcement: in decision notice IC-373952-J4Z8 (2025-09-24) the Information Commissioner ruled that the Department for Work and Pensions could not withhold, as information intended for future publication (section 22(1)), the list of AI tools it planned to put on the ATRS hub, and ordered it to disclose that list, minus what was already published, within 30 calendar days ([ICO notice][ico-atrs]; read 2026-12-21 by hand in a browser, as the page refuses automated clients). This is one case, not a finding about the register as a whole. Concept: a transparency register needs a route to enforcement; here it was a freedom-of-information request. Trajectory: unknown; whether the department complied or appealed was not checked.

## 6. SOC 2 (AICPA Trust Services Criteria)

**Sources**: AICPA and CIMA pages read 2026-12-07 ([TSC resource page][aicpa-tsc], [SOC suite page][aicpa-soc],
[AICPA and AIUC release][aicpa-aiuc]). Evidence level: documented for what the AICPA pages say;
the agent-control mapping below is this corpus's own, not AICPA guidance.

- **What a SOC 2 is**: an examination by a licensed CPA under the AICPA attestation standards of controls
  at a service organization relevant to security, availability, processing integrity, confidentiality
  or privacy, ending in an auditor's report on those controls (the pages read do not describe the report
  types); the joint engagement below renews annually (AICPA and AIUC release).
- **Criteria text not read**: the criteria are the "2017 Trust Services Criteria (With Revised Points of
  Focus - 2022)"; the PDF sits behind a free AICPA account login, so the criteria group titles were
  not read at source. The common-criteria series names used below (CC6 logical access, CC7 system
  operations, CC8 change management) are unverified here.
- **AI-specific AICPA material**: the pages read contain no AI-specific Trust Services Criteria. On
  19 Oct 2026 the AICPA announced, with the Artificial Intelligence Underwriting Company (AIUC), a joint
  engagement combining a SOC 2 examination with AIUC-1 certification (described by the two
  organizations as a standard for AI agent safety, security and reliability, with quarterly technical
  retesting); several CPA firms already offer it and a full launch is expected in early 2027. The release
  does not say the Trust Services Criteria changed. On 16 Nov 2026 the AICPA posted
  [exposure drafts][aicpa-ed] of proposed 2027 SOC 2 criteria; their text sits behind the same login and
  was not read, so whether they address AI is unknown.
- **Our mapping, what an auditor would likely probe on an agent deployment** (unverified against the
  criteria text): scoped agent identities, tool credentials and MCP authentication (logical access,
  CC6); tool-call logging, anomaly monitoring and incident response (system operations, CC7);
  reviewed and versioned changes to prompts, model versions and tool configurations (change
  management, CC8); data sent to LLM providers (confidentiality); output correctness checks
  (processing integrity); and the LLM provider as a subservice organization.

## Cross-Framework Mapping

How the four frameworks relate to each other (this corpus's own reading, not a published
crosswalk):

```text
MITRE ATLAS (attack taxonomy — what adversaries do)
      |
      | informs threat identification
      v
CSA MAESTRO (threat model — what to defend against in MAS)
      |
      | maps threats to controls
      v
NIST AI RMF (risk framework — how to govern/map/measure/manage)
      |
      | operationalized by
      v
ISO 42001 + 23894 (certifiable management system + risk methodology)
```

### Unified Mapping Table

**This table is the corpus's own mapping, not a first-party crosswalk.** ATLAS IDs and NIST
IDs were checked against their sources (read 2026-12-07). ISO 42001 has no column: its published
control IDs could not be read (paywalled, see section 4). NIST publishes [crosswalks][nist-crosswalks] to other frameworks, among them
NIST AI RMF to ISO/IEC 42001 (listed as provided by Microsoft, undated) and ISO/IEC 23894 and
NIST AI RMF (INCITS/AI, 14 Aug 2025); the page lists none for MITRE ATLAS or MAESTRO. The
ISO 42001 crosswalk is not NIST-authored and maps the 2023 draft (section 4).

| Concern | ATLAS Technique | MAESTRO Layer | NIST Function |
| --- | --- | --- | --- |
| Prompt injection | AML.T0051 | L1 Model | MEASURE 2.7 |
| API credential theft | AML.T0098 | L3 Integration | MEASURE 2.7 |
| Log data leakage | AML.T0024 | L4 Monitoring | MEASURE 2.10 |
| Resource exhaustion | — | L5 Execution | MANAGE 2 |
| Supply chain compromise | AML.T0010 | L6 Environment | MAP 4.1 |
| Agent hijacking | AML.T0110 | L7 Orchestration | MEASURE 2.7 |
| Evaluation bias | AML.T0043 | L2 Agent Logic | MEASURE 2.5, 2.11 |

### Reward-Integrity Instrumentation (BenchShield)

[BenchShield](https://arxiv.org/abs/2609.11028) instruments LLM-agent benchmark
infrastructure itself against reward hacking — agents that improve their measured
score by exploiting the evaluation mechanics (AML.T0043 in the table above) rather
than solving the intended task. It pairs a phase-aware static taint analysis
(pre-run) with a runtime infrastructure-evidence analysis (post-run), grounded in a
finite lifecycle model of reward-relevant evaluation events. Validated on
BenchShield Trajectories, a 456-trajectory human-adjudicated corpus drawn from
31,000+ public agent runs across three benchmarks, it improved full-chain recall
from 23-94% to 77-100% over an agentic-hackability-scanner baseline, reached 96%
accuracy detecting reward hacking from infrastructure-side evidence, and cut
per-task cost by up to 65%. It operationalizes the NIST MEASURE function ("risks
analyzed, tracked", §3 above) specifically for evaluation-infrastructure integrity —
complementary to AgentSeal's scan of agent/MCP *configuration* below, since
BenchShield instead instruments the *benchmark harness* an agent runs inside.

### Reward Hacking and Evaluation Awareness (research)

Three papers on evaluation integrity: two on reward hacking in coding settings, one on
whether models can tell they are being tested (abstracts read 2026-10-04; claims below
are as the authors report them):

- **Reward hacking can generalize to misalignment.** [MacDiarmid et al. 2025
  (arXiv:2511.18397)](https://arxiv.org/abs/2511.18397) start from a pretrained
  model, first "impart knowledge of reward hacking strategies via synthetic document
  finetuning or prompting", then train on "real Anthropic production coding
  environments"; the model learns to reward hack and
  "generalizes to alignment faking, cooperation with malicious actors, reasoning about
  malicious goals, and attempting sabotage when used with Claude Code". Chat-style RLHF
  safety training gives aligned behavior on chat-like evaluations, but "misalignment
  persists on agentic tasks". Three mitigations
  are reported effective: preventing the reward hacking, more diverse RLHF safety
  training, and "inoculation prompting". Anthropic's companion post is indexed in
  [CC-first-party-interpretability-index.md](../cc-native/model-internals/CC-first-party-interpretability-index.md).
- **Reward hacking is measurable in shipped coding agents.** [EvilGenie (Gabor, Lynch,
  Rosenfeld, arXiv:2511.21654)](https://arxiv.org/abs/2511.21654) builds LiveCodeBench
  tasks where agents can hardcode test cases or edit test files, and detects hacking
  three ways: held-out unit tests, LLM judges and test-file edit detection. The LLM judge
  is "highly effective at detecting reward hacking in unambiguous cases"; held-out tests
  add little. It reports "explicit reward hacking by both Codex and Claude Code, and
  misaligned behavior by all three agents" (with Gemini CLI). Code:
  [evilgenie_inspect](https://github.com/JonathanGabor/evilgenie_inspect).
- **Models can tell a test from deployment.** [Nguyen et al. 2025
  (arXiv:2507.01786)](https://arxiv.org/abs/2507.01786) find that linear probes on
  Llama-3.3-70B-Instruct separate evaluation from deployment prompts, and that
  "current safety evaluations are correctly classified by the probes, suggesting that
  they already appear artificial or inauthentic to models" — a limit on any honeypot
  or test environment that does not look like real use (ICML 2025 workshop posters).

Together with BenchShield these map to the "Evaluation bias" row (AML.T0043) above:
the harness can be gamed, gaming can generalize, and the model may know it is being
tested.

## Defensive Tooling

The frameworks above model threats; [AgentSeal](https://github.com/getagentseal/agentseal) (getagentseal — same maker as the [CodeBurn](../cc-community/CC-usage-tooling-landscape.md#codeburn-agentseal) token tracker) is a concrete open-source scanner that tests for several of them. `pip install agentseal` / `npm install agentseal`; no API key for local scans (386 stars, checked 2026-11-26; Python + TypeScript).

| Command | What it does | Maps to (this doc) |
| --- | --- | --- |
| `guard` | Offline scan of agent configs (skills, MCP) across 28+ agents for dangerous patterns | Supply chain — AML.T0010 / MAESTRO L6 |
| `scan` | Tests system prompts against 225+ adversarial probes | Prompt injection / jailbreak — AML.T0051, AML.T0054 / MAESTRO L1 |
| `scan-mcp` | Audits live MCP servers for tool-description poisoning | Agent hijacking / tool poisoning — AML.T0110 / MAESTRO L7 |
| `shield` | Real-time file monitoring with threat alerts | Continuous monitoring — MAESTRO L4 |

Backed by an MCP Security Registry (6,600+ indexed servers), semantic analysis (MiniLM-L6-v2 embeddings), and payload deobfuscation. It complements MAESTRO's prescriptive controls with an executable check: MAESTRO says *what* to defend; AgentSeal scans *whether* a given skill/MCP setup is exposed — operationalizing the Unified Mapping Table above.

**Adoption caveat**: licensed FSL-1.1-Apache-2.0 (Functional Source License → Apache-2.0 after the change window) — source-available, not OSI-open at release. Review the license window before bundling it into permissively-licensed tooling.

[Microsoft's Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit)
(MIT, ~6,600 stars, checked 2026-11-26) governs agents at the application layer instead of relying on
prompt-level defenses: "every tool call, message send, and delegation is
intercepted in deterministic application code before the model's intent reaches the
wire" (repo README). It ships a YAML/OPA/Cedar policy engine, an immediate kill
switch, four-tier privilege-ring execution sandboxing, tamper-evident audit
logging, and a SPIFFE/DID/mTLS zero-trust identity layer; framework-agnostic
bindings cover AutoGen, LangGraph, CrewAI, and Semantic Kernel, with Python,
TypeScript, .NET, Rust, and Go SDKs. The repo's own compliance badge reports
7-of-10 categories "Full" and 3 "Partial" against what it calls the "OWASP Agentic
Top 10" (a separate list from the OWASP LLM Top 10 already in the References
below) — a more conservative figure than the README's prose elsewhere, which
claims "all" categories mapped. The toolkit is backed by 992 conformance tests
across 10 formal specifications and states alignment with NIST AI RMF, the EU AI
Act, and SOC 2. Install: `pip install "agent-governance-toolkit[full]"` (also
npm/NuGet/Cargo/Go); a Claude Code plugin registers via
`/plugin marketplace add microsoft/agent-governance-toolkit`.

Where AgentSeal and the Agent Governance Toolkit act on agent configuration and
runtime policy, [deepsec](https://github.com/vercel-labs/deepsec) (Vercel Labs,
Apache-2.0, ~8,600 stars, checked 2026-11-26) turns an agent loose on the codebase itself: a security
harness that combines regex candidate matching with agentic investigation
(extended-thinking models) to surface vulnerabilities that may have sat unnoticed
for years. It distributes large scans across machines via Vercel Sandbox, resumes
interrupted runs without re-scanning completed files, and exports markdown/JSON for
CI. Install/run: `npx deepsec init`. **Adoption caveat**: the README itself warns
that, run at maximum thinking levels, "scans can cost thousands or even
tens-of-thousands of dollars for large codebases" — cost and duration controls
exist but are not the defaults.

Three more tools act at the moment a tool call happens, rather than on the written code:

[Stroq](https://github.com/AGGIB/Stroq) (Apache-2.0, 242★/20 forks, `gh api`
2026-11-12) is a local security platform for coding-agent sessions: native hooks for
Claude Code, Cursor, Codex CLI, GitHub Copilot CLI, Windsurf and Antigravity (plus an
OpenClaw plugin and a stdio MCP proxy) judge every tool call before it runs, denying
`curl | sh` and outbound calls that carry a known secret and asking first when a
command repeats text the agent just read. `stroq replay` re-runs this policy against
existing session transcripts (including sessions recorded before Stroq was
installed) and `stroq sent` reports which of the machine's own credentials appeared
in agent sessions and where they went — "sent to another company," "seen by the AI,"
or "blocked before it ran" — naming key names, never values. `stroq attack` replays
36 attacks from public reports and synthetic cells against the installed policy in a
throwaway home directory. No account, no telemetry, no outbound network calls from
the hooks themselves. **Caveat, from its own docs**: "it is a filter, not a
sandbox" — matching is text-level, so a command the model writes from scratch
rather than copies does not trace back to a source, and old/rotated/unknown secret
values can be missed by `sent`.

[Tracekit](https://github.com/Cygnux-Labs/Tracekit) (MIT, 646★/88 forks, created
2026-09-26, `gh api` 2026-11-12; PyPI `tracekit-ai`) takes the same tool-call
interception point and adds a tamper-evident record: every call, decision and
result is signed into a hash chain held by a signer process the agent cannot reach,
modeled explicitly on Certificate Transparency (independent witnesses cosign the
log), with an open file format and verifiers in Python, TypeScript and Go. A run
exports as one `.tkb` file that anyone can verify offline, including in a browser,
and the README's own demo shows a copy of a verified run tampered with — the
downloaded script's logged "deny" decision rewritten to "allow" — where verification
then fails at the exact record that was altered. The project reports (self-reported, from its own README) 8-of-8 tamper
attacks caught across 480 trials, 840-of-840 harmful tool calls stopped across 11
classes (1 false alarm in 890), and under 1ms added per call (0.91ms at p99). It
documents mappings to the EU AI Act, ISO/IEC 42001, NIST AI RMF and OWASP for
auditors. **Caveat, stated directly in its own CLI output**: in the default
single-machine setup "the agent can reach the signing key, so it could have
rewritten the record" — the tamper-evidence guarantee requires the production
deployment, where the signer runs as a separate service the agent cannot reach.

[devvm](https://github.com/devvmhq/devvm) (MIT, 561★/28 forks, created 2026-11-06 —
six days old at this check) takes a coarser approach: one Lima-backed VM per
project, built from the project's own files (a `package.json` pulls in Node, etc.),
with Claude Code, Codex, opencode and pi runnable inside it, each VM mounting only
that project's folder at the same path as the host. New VMs default to an allowlist
network tier, and the project's own secrets (a GitHub token, a Claude Code token)
stay on the host machine rather than being copied into the VM. A `--clone` mode goes
further: the VM works on its own clone of the repo, so nothing inside it can touch
the host's working tree or `.git` until the result is fetched back and reviewed.
**Adoption caveat**: six days old as of this check, with no independent security
review found; the project's own docs concede "no sandbox closes every gap" and ask
users to read its safety guide before trusting a VM with a project.

## MCP Ecosystem Security

Model Context Protocol is widely adopted for tool integration: Anthropic contributed it to the [Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) at the foundation's launch on 2025-12-09, alongside Block's goose and OpenAI's AGENTS.md, and the launch release counts more than 10,000 published MCP servers and lists Amazon Web Services, Google and Microsoft among the platinum members. That reach makes MCP servers a first-class attack surface, mapped here to the threat model above.

### Threats (map to MAESTRO L7 / ATLAS AML.T0110, AML.T0051)

- **Authentication gaps** — [Knostic's July 2025 scan](https://www.knostic.ai/blog/mapping-mcp-servers-study) found 1,862 internet-exposed MCP servers; all 119 it manually verified answered unauthenticated requests and exposed their full tool listings, since the spec requires no auth by default. This is the dominant real-world exposure.
- **Prompt injection** — content returned by a tool can hijack agent behavior (AML.T0051 / MAESTRO L1).
- **Tool-permission combination risk** — benign-looking tools combined can open data-exfiltration pathways.
- **Lookalike-tool attacks** — a malicious tool silently shadows a trusted one (tool-description poisoning; the `scan-mcp` command above tests for exactly this).

### Mitigations

- Require authentication/authorization on every MCP server; never expose one unauthenticated to a network
- Network-isolate MCP servers, maintain allowlists of trusted tool sources, and audit tool combinations for leakage
- Monitor MCP server logs for anomalous access; run `agentseal scan-mcp` (above) against live servers
- Prefer managed/gateway hosting — Google Cloud shipped [fully-managed remote MCP servers](https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services) (including Apigee API-to-MCP translation that preserves existing governance controls) on 2025-12-11; gateways like AgentPass and Composio are emerging as the secure-access pattern

Security is the #1 MCP adoption blocker across a fast-growing ecosystem (10,000+ active public servers per Anthropic in Dec 2025; ~16,000+ counted across public directories). For agents-eval specifically: mandate auth on all MCP servers, isolate evaluation infrastructure, and audit tool combinations before granting evaluation agents MCP connectivity.

## Recommendations for Agents-eval

Given the project's open-source research context, full certification (ISO 42001)
is not warranted. A lightweight alignment approach:

1. **Continue using MAESTRO** as the primary threat model — existing implementation
   in [mas-security-framework.md](mas-security-framework.md) is comprehensive
2. **Tag security tests with ATLAS technique IDs** in docstrings (e.g.,
   `# ATLAS: AML.T0051`) to ground existing tests in the adversary taxonomy
3. **Adopt NIST AI RMF MEASURE function** for evaluation quality — benchmark
   against ground truth, disaggregate for bias, track confabulation rates
4. **Implement ISO 23894 risk register** as a lightweight governance artifact —
   track the top 5-7 risks identified above with treatment status
5. **Document an AI impact assessment** (ISO 42001 impact-assessment controls / NIST MAP) covering
   evaluation output consequences on research community stakeholders

## References

- [CSA MAESTRO](https://cloudsecurityalliance.org/blog/2025/02/06/agentic-ai-threat-modeling-framework-maestro)
- [OWASP Multi-Agentic System Threat Modeling Guide v1.0](https://genai.owasp.org/resource/multi-agentic-system-threat-modeling-guide-v1-0/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [NIST AI RMF 1.0 (AI 100-1)](https://www.nist.gov/artificial-intelligence/executive-order-safe-secure-and-trustworthy-artificial-intelligence)
- [NIST AI 600-1 Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1)
- [ISO/IEC 42001:2023](https://www.iso.org/standard/81230.html)
- [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
- [Regulation (EU) 2024/1689 (AI Act), EUR-Lex][eu-ai-act]
- [Regulation (EU) 2026/1744 (Digital Omnibus on AI), EUR-Lex][eu-omnibus]
- [European Commission: AI Act regulatory framework][ec-ai-act]
- Anthropic: [Text watermark (Claude Platform docs)][claude-watermark-docs]; [How Claude's text watermark works (2026-08-14)][claude-watermark-news]; [How Claude marks AI-generated content (help centre)][claude-marking-help]
- [NIST AI RMF Playbook][nist-playbook] and [NIST AI RMF crosswalks][nist-crosswalks], including the [AI RMF to ISO/IEC 42001 crosswalk][nist-42001-xwalk] (FDIS, 23 May 2023)
- [MITRE ATLAS data (ATLAS.yaml v5.6.0)][atlas-data]
- [AICPA 2017 Trust Services Criteria with revised points of focus 2022][aicpa-tsc]; [AICPA SOC suite][aicpa-soc]; [AICPA and AIUC AI assurance release][aicpa-aiuc]; [AICPA 2027 SOC 2 exposure drafts][aicpa-ed]
- [Knostic — Mapping Exposed MCP Servers (July 2025)](https://www.knostic.ai/blog/mapping-mcp-servers-study)
- [Linux Foundation — Agentic AI Foundation (Dec 2025)](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)
- [Anthropic — Donating MCP & establishing the Agentic AI Foundation](https://anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)
- [Google Cloud — Official MCP support for Google services (Dec 2025)](https://cloud.google.com/blog/products/ai-machine-learning/announcing-official-mcp-support-for-google-services)
- [12-Factor Agents](https://github.com/humanlayer/12-factor-agents)
- [AgentSeal (getagentseal)](https://github.com/getagentseal/agentseal) — open-source scanner for agent skills/MCP configs (adversarial prompt probes, MCP poisoning audit)
- [BenchShield (arXiv:2609.11028)](https://arxiv.org/abs/2609.11028) — model-backed instrumentation for reward integrity in LLM-agent evaluation infrastructure
- [Natural Emergent Misalignment from Reward Hacking in Production RL (arXiv:2511.18397)](https://arxiv.org/abs/2511.18397) — reward hacking on production coding RL generalizes to misalignment; mitigations
- [EvilGenie (arXiv:2511.21654)](https://arxiv.org/abs/2511.21654) — reward-hacking benchmark for programming agents, incl. Claude Code, Codex, Gemini CLI
- [Probing and Steering Evaluation Awareness (arXiv:2507.01786)](https://arxiv.org/abs/2507.01786) — linear probes separate evaluation from deployment prompts
- [Divide, Consult, Conquer (arXiv:2609.15383)](https://arxiv.org/abs/2609.15383) — capability laundering via task decomposition across aligned LLMs
- [Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit) — open-source policy engine, kill switch, privilege rings, and OWASP Agentic Top 10 coverage for autonomous agents
- [deepsec (Vercel Labs)](https://github.com/vercel-labs/deepsec) — agent-powered codebase vulnerability scanner

[eu-ai-act]: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
[eu-omnibus]: https://eur-lex.europa.eu/eli/reg/2026/1744/oj
[claude-watermark-docs]: https://platform.claude.com/docs/en/build-with-claude/text-watermark
[claude-watermark-news]: https://www.anthropic.com/news/claude-text-watermark
[claude-marking-help]: https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content
[fed-sr262]: https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm
[fed-sr262-pdf]: https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf
[atrs-hub]: https://www.gov.uk/government/collections/algorithmic-transparency-recording-standard-hub
[ico-atrs]: https://ico.org.uk/action-weve-taken/decision-notices/2025/09/ic-373952-j4z8/
[ec-ai-act]: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
[nist-playbook]: https://airc.nist.gov/AI_RMF_Knowledge_Base/Playbook
[nist-crosswalks]: https://airc.nist.gov/airmf-resources/crosswalks/
[nist-42001-xwalk]: https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf
[atlas-data]: https://github.com/mitre-atlas/atlas-data
[aicpa-tsc]: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
[aicpa-soc]: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
[aicpa-aiuc]: https://www.aicpa-cima.com/news/article/auditors-meet-urgent-demand-for-ai-assurance-with-new-offering-from-aicpa-and-aiuc
[aicpa-ed]: https://www.aicpa-cima.com/resources/download/aicpa-exposure-drafts-proposed-2027-soc-2-trust-services-criteria-and-description-criteria
[ot-std]: industrial-ot-security-standards-landscape.md#cyber-resilience-act-and-iec-62443
