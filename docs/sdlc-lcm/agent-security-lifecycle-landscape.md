---
title: Agent Security Across the Lifecycle
purpose: Map of the security question each lifecycle stage of an agent answers, where this corpus covers it, which credentials name it, and what the corpus does not cover yet.
created: 2026-12-07
updated: 2026-12-29
status: reference
---

**Details:** a synthesis of existing corpus sections, read 2026-12-07. It adds no new external research and restates no figures; every number, date, licence and release status stays in the owner section it links.

## What It Is

A map with one spine: five stages in the life of an agent deployment, the security question each stage answers, the corpus sections that own the detail, and what each stage hands to the next. On top of the spine sit a table of which credentials name each stage, a short list of practices that recur across owner sections, and the gaps we found.

What it is not:

- **Not a second hub.** The [security hub][hub] lists every pointer by topic. This doc orders a subset of them by lifecycle stage and adds judgment about how they connect.
- **Not legal or audit advice.** The governance stage links readings of the EU AI Act, SOC 2 and ISO/IEC 42001 that are this corpus's own and carry the caveats stated in their owner sections.
- **Not a ranking.** No tool, benchmark or credential is recommended here.

How to read it: the stage questions, the hand-offs between stages and every table cell are **our synthesis**. A statement about a tool, paper or law is the owner section's, at the evidence level that section gives (documented, paper result, vendor claim, practitioner talk), and the link goes there. The hand-offs are a reading aid, not an observed workflow.

## The stage spine

| Stage | Question it answers (our wording) | Hands to the next stage |
|---|---|---|
| Build-time analysis | What is wrong in the code, skills and tool definitions before anything runs? | Findings and a scanned artefact |
| Pre-deployment evaluation | How does the assembled agent behave under attack, measured before users see it? | Measured weaknesses to gate or contain |
| Runtime enforcement | What may the agent do, and what stops it when the model chooses badly? | Decisions and denials worth recording |
| Runtime observation and incident response | What did the agent do, and how would anyone notice a failure? | Evidence, incidents and new test cases |
| Governance and assurance | Who is accountable, against which framework, and what evidence shows it? | Requirements that become checks in the earlier stages |

### Build-time analysis

- **Question:** what can be found in agent-written code, skills and Model Context Protocol (MCP) tool surfaces without running them, or by probing them in a test setting?
- **Owner sections:** [static analysis][ca-static] for scanners of agent code; [AI-assisted commercial SAST/DAST][ca-sast] for static and dynamic application security testing (SAST, DAST) products with AI triage and autofix, and for the posture-platform comparison; [structural code navigation][ca-nav] for code property graphs (CPG); [threat categories of AI-generated code][ca-threats]; [CI-forge integration][ca-ci] for where scans run; [vendor discovery and remediation systems][vuln-vendor] for skill scanners and vendor discovery systems.
- **Hands on:** findings to fix and an artefact that has been scanned. Our reading: the stage also names the surfaces (tools, skills, MCP servers) that the evaluation stage should attack.
- **Known limits:** the owner doc's opening cites a paper arguing that static and dynamic analysis are both needed, because the same action can be legitimate or a violation depending on who commanded it ([What It Is][ca-what]). The commercial platforms are compared from vendor pages and not benchmarked there, and the autofix vendors tell the reader to review the output ([same section][ca-sast]). A scan sees what is written, not what a model later does with it (the owner's reading in the [defenses table][vuln-defenses]).

### Pre-deployment evaluation

- **Question:** when the agent is attacked through its inputs and tools, how often does the attack succeed, and what does a defense cost in task completion?
- **Owner sections:** [agent-security benchmarks][ev-secbench]; the prompt-injection [benchmarks table][vuln-bench] and [attack and defense taxonomy][vuln-pi]; [meta-benchmarking for indirect prompt injection (IPI)][ev-metapi]; the [update-regression gate][ev-gate] for changes to an agent's own instructions; [LLM evaluator vulnerability][ev-judge] for the judge itself; [offensive-security agents][vuln-offsec] for authorized testing; [dynamic analysis][ca-dynamic] for probe scanners.
- **Hands on:** a measured list of weaknesses. Our reading: what cannot be fixed before release becomes a rule, a sandbox boundary or an approval step in the next stage.
- **Known limits:** benchmark scores are the authors' own, are not comparable across benchmarks and were not re-run in the corpus; the suites test fixed attack templates ([agent-security benchmarks][ev-secbench], [benchmarks][vuln-bench]). A paper result in the guardrail section reports that attackers who tune to a defense bypass most of the published defenses it tested ([evaluating a guardrail][vuln-eval]). The meta-benchmark's results are self-reported and its code was not yet released when the owner section was written ([owner][ev-metapi]).

### Runtime enforcement

- **Question:** which actions may run, who or what decides, and what still holds if that decision is wrong?
- **Owner sections:** the [permission-enforcement matrix][ev-matrix] across coding agents; [guardrail layers][vuln-layers], which sorts filters, classifiers, rails, policy engines, approval, sandboxes and monitors by where they sit; guardrail [libraries][fw-guard]; the Claude Code sandbox [security model][sb-model] and the [sandbox platform comparison][sb-platforms]; [sandboxing as an analysis boundary][ca-sandbox]; [execution brokers][seb-arch]; [defensive tooling][gov-defensive] for open-source tools that intercept tool calls, apply policy and keep tamper-evident records (figures there are the projects' own); agent identity, split into [authenticating the agent][id-authn], [authorizing it for a person][id-authz] and [just-in-time permissions][id-jit]; and [harness building blocks][harness-blocks] for the loop and tool-calling terms these controls attach to.
- **Hands on:** allow, ask and deny decisions, sandbox violations and approvals. Our reading: these are the events the observation stage most needs to record.
- **Known limits:** in the matrix, "not documented" means the vendor pages read were silent, never that the control is absent, and two columns carry product-status notes ([matrix][ev-matrix]). The same section relays Claude Code's own statement that deny and ask rules are not a security boundary around a program, so the rule row is read together with the sandbox row. Each guardrail layer has a characteristic failure listed beside it ([layers][vuln-layers]). The Claude Code sandbox does not inspect traffic to allowed domains ([known limitations][sb-limits]). The execution broker is a paper proposal with a prototype, not a product ([owner][seb-arch]).

### Runtime observation and incident response

- **Question:** what did the agent do, can a person see it in usable form, and how is a failure classified, scored and shared?
- **Owner sections:** [agent observability methods][obs-summary], including the OpenTelemetry (OTel) [GenAI semantic conventions][obs-otel] and their [status][obs-status]; the practitioner [design stance][obs-stance] on instrumenting first; Claude Code [telemetry][cc-telemetry]; the [silent-failure taxonomy][sf-tax] and its [defense framework][sf-pillars]; runtime detection in [Uber ADR][vuln-adr]; [scoring and classification standards][vuln-scoring] (classify with MITRE ATLAS, score with OWASP AIVSS, per that doc's takeaways) and [MITRE AI Incident Sharing][vuln-incidents].
- **Hands on:** traces and incident records. Our reading: these are the evidence the governance stage asks for, and each incident is a candidate regression case for the evaluation stage.
- **Known limits:** runtime monitors act on what they see, not before it happens (the monitor row of the [layers table][vuln-layers]). The silent-failure taxonomy is a single-author case study of one runtime; it reports that most of its silent failures were caught by a person watching output, not by tests or audits ([key findings][sf-findings]). The ADR assessment rests on vendor claims, and its open-source release leaves out the prevention component ([owner][vuln-adr]). The corpus has no owner section for the response half of this stage; see [Gaps](#gaps).

### Governance and assurance

- **Question:** which framework names the threat, which one manages the risk, which law or examination applies, and what evidence would satisfy it?
- **Owner sections:** [MAESTRO][gov-maestro] with its layer-by-layer [threats and mitigations][mas-layers]; [MITRE ATLAS][gov-atlas]; the [NIST AI Risk Management Framework][gov-nist]; [ISO/IEC 42001 and ISO/IEC 23894][gov-iso]; the [EU AI Act][gov-eu]; [SOC 2][gov-soc]; the [cross-framework mapping][gov-xmap]; [privacy-law touchpoints][priv-kb]; and [MCP ecosystem security][gov-mcp] with its mitigations.
- **Hands on:** requirements. Our reading: a governance requirement is only testable once it is rewritten as a scan rule, an evaluation case, a permission rule or a logged event in one of the four stages above.
- **Known limits, carried from the owner sections at full strength:**
  - **ISO/IEC 42001:** the published control annex was not read, so the owner section names controls by topic only (impact assessment, verification and validation, data, responsibilities and suppliers) and warns against citing control identifiers without a purchased copy ([owner][gov-iso]).
  - **EU AI Act:** agents are not a category in the regulation; the "for agents" readings are this corpus's own interpretation and not legal advice. Application dates, including which ones an amending regulation moved, are in the owner section and are not repeated here ([owner][gov-eu]).
  - **SOC 2:** the criteria text was not read at source. The list of what an auditor would likely probe on an agent deployment is this corpus's own mapping, unverified against the Trust Services Criteria ([owner][gov-soc]).
  - **Privacy law:** the "how" column of the touchpoints table is the owner doc's synthesis, not a legal conclusion ([owner][priv-kb]).
  - **Cross-framework mapping:** the corpus's own reading, not a published crosswalk ([owner][gov-xmap]).

## Certifications by stage

**Our mapping**, derived only from the rows of the [certifications landscape][cert-what]. A ✓ means that doc's row for the credential (its agent-related content or its domain names) names a topic we place in that stage. It does not mean the exam tests the stage in depth, and an empty cell means the pages read for that doc were silent, not that the exam omits the topic (that doc's own stated [limit][cert-traj]). Exam status, dates, prices and weights are in the linked tables.

| Credential | Build-time analysis | Pre-deployment evaluation | Runtime enforcement | Observation and response | Governance and assurance |
|---|---|---|---|---|---|
| [CompTIA SecAI+][cert-neutral] | | | | | ✓ |
| [CompTIA AgentOps+][cert-neutral] (a) | | ✓ (b) | ✓ | ✓ | ✓ |
| [CompTIA AI Agent Essentials][cert-neutral] | | ✓ (b) | ✓ | ✓ | |
| [IAPP AIGP][cert-neutral] | | | | | ✓ |
| [ISACA AAIA, AAISM, AAIR][cert-neutral] (g) | | | | | ✓ |
| [ISACA AAIG][cert-neutral] | | | | | |
| [GIAC GASAE][cert-neutral] (c) | | | | | |
| [GIAC GAIPT][cert-neutral] (d) | | ✓ | | | |
| [Linux Foundation MCPA][cert-neutral] | | | | | ✓ |
| [CSA TAISE][cert-neutral] (h) | | | | | |
| [CSA TAISE Agentic][cert-neutral] (a) | ✓ | | ✓ | | ✓ |
| [AWS AIP-C01][cert-vendor] | | ✓ (b) | ✓ | | ✓ |
| [Microsoft AI-103][cert-vendor] | | ✓ (b) | ✓ | ✓ | |
| [NVIDIA NCP-AAI][cert-vendor] (a) | | ✓ (b) | ✓ | ✓ | ✓ |
| [Databricks Context Engineer Associate][cert-vendor] (i) | | | | | ✓ |
| [Databricks Generative AI Engineer Associate][cert-vendor] (e) | | ✓ (b) | | ✓ | ✓ |
| [Anthropic Claude Certified Architect: Foundations][cert-vendor] | | | | | |
| [Anthropic Developer, Associate, Architect: Professional][cert-vendor] (f) | | ✓ (b) | | | ✓ |
| [OpenAI Academy courses][cert-vendor] | | | | | |
| [OpenAI Certifications][cert-vendor] | | | | | |
| [Hugging Face Agents Course certificates][cert-vendor] | | | | | |

Notes:

- (a) Not a live exam in the owner row (announced, "coming soon" or a draft body of knowledge), so the marks describe a published plan, not a tested blueprint.
- (b) The owner row names evaluation or testing in general (evaluation gates, tracing and evaluation, testing and troubleshooting). It does not say security evaluation.
- (c) The owner row describes applying AI to detection and response, which is using AI for defence, not securing or observing an agent; no stage is marked.
- (d) Rests on catalogue text only in the owner row (offensive testing of AI systems).
- (e) The owner row says the page text has no agent mention; the marks are for generative-AI applications.
- (f) Both marks come from the Architect: Professional description only.
- (g) The owner row covers all three add-ons and says no page mentions agents; the mark rests on the AAISM domain names it quotes (governance, AI risk management).
- (h) The owner row's one agent mention is a module heading on securing the agentic control plane; a heading alone is not marked.
- (i) The mark rests on one word, governance, at the end of the owner row's content list; it is weaker than the other governance marks.

Reading the table (our inference): only one row names a build-time topic, the draft TAISE Agentic domain on secure development and deployment, and no row names scanning, SAST or DAST; governance is the stage most rows name, and the runtime enforcement marks rest on specific topics (approval, tool-access limits, guardrails, identity) where most evaluation marks rest on general wording. Compare the recurring themes the owner doc lists in its own [trajectory][cert-traj]; this reading inherits that doc's limits: a sample of credentials, partly read. Agent credentials that the certifications doc hands to other docs (Microsoft's and GitHub's further agent exams) are left out here for the same reason; follow its [cross-references][cert-xref].

## Cross-cutting practices

**Our synthesis.** Each practice restates what the linked owner sections say, at their evidence level; none is a measurement of our own, and none is a compliance requirement.

1. **Stack controls that fail differently.** Claude Code's docs call sandboxing and permissions complementary layers, and command rules alone are not a boundary (documented, via [guardrail layers][vuln-layers] and the [matrix][ev-matrix] caveat).
2. **Limit what a hijacked agent can reach, starting with outbound network.** Removing one leg of private data, untrusted content and external communication is a practitioner recommendation ([defenses][vuln-defenses]); one vendor's report of one rare event shows a no-egress sandbox stopping an upload ([owner][vuln-cohere]); allowed domains are still uninspected ([limitations][sb-limits]).
3. **Bind an approval to the exact operation that runs.** A single-author paper reproduces approvals reused for a different operation in several frameworks ([Loopjacking][vuln-loop]), and a vendor reports that users accept most manual prompts ([approval fatigue][vuln-fatigue]).
4. **Keep authority outside the model's reasoning.** A paper proposal gates each mutating action on an externally verified, revocable grant ([execution brokers][seb-arch]); in the [layers table][vuln-layers], an OS sandbox holds whatever the model chose, while a policy engine is only as good as the request description it is given.
5. **Judge a defense on utility cost and against attackers who adapt.** Self-reported meta-benchmark results show a defense with low attack success losing task utility ([owner][ev-metapi]); a paper result shows published defenses bypassed by tuned attacks ([evaluating a guardrail][vuln-eval]).
6. **Keep authenticating the agent apart from authorizing it for a human, and keep grants short-lived.** The split is the identity doc's takeaway; short-lived grants are a pattern its just-in-time section takes from a vendor page, in a field that doc rates as early and fragmented ([authenticate][id-authn], [authorize][id-authz], [just-in-time][id-jit]); for MCP servers, require authentication and audit tool combinations ([MCP ecosystem security][gov-mcp]).
7. **Instrument before the incident, redact in the pipeline, and treat traces as personal data.** A single practitioner talk argues the first two, and the owner section notes OpenTelemetry's guidance agrees on redaction ([design stance][obs-stance]); the third is the privacy doc's synthesis ([touchpoints][priv-kb]).
8. **Expect audits to catch recurrences, not predict new failures, and prove each guard fires.** One single-author case study ([defense framework][sf-pillars]); the [update-regression gate][ev-gate] applies the replay idea to instruction changes (self-reported papers).

## Gaps

What the corpus does not yet cover across these stages, as of this branch on 2026-12-07. Each line is about this corpus, not about the field, and says where the topic is mentioned without being owned.

- **Incident response for agent deployments.** No doc owns containment, credential revocation, forensics or post-incident review for an agent. The topic appears as named items, for example an exam objective in the [certifications tables][cert-neutral], a line in the SOC 2 mapping ([owner][gov-soc]) and a required artefact in the [lifecycle spec][sdlc-maintain]. The stage above therefore covers observation far better than response.
- **Provenance and signing of agent artefacts.** Skill and MCP scanning is covered ([vendor systems][vuln-vendor], [defenses][vuln-defenses]), but no section owns signing or attesting models, skills or MCP servers. Signature verification is one mitigation row in the MAESTRO [layer tables][mas-layers], and build attestation appears only as a GitHub platform feature in the [platform-capabilities doc][gh-actions].
- **The OWASP agentic top-ten list.** Its ten categories, ASI01 to ASI10, are listed in the vulnerability doc's [OWASP section][vuln-asi], which the code-analysis doc's [frameworks section][ca-frameworks] points to; the list is also named in one tool description in the governance doc's [references][gov-refs]; no doc maps its categories to stages or controls.
- **Secrets handling inside agent runtimes.** Secrets are handled piecemeal: single rows or bullets in the MAESTRO [layer tables][mas-layers], workload identity in [authenticate the agent][id-authn], a key-helper setting in the [Claude Code auth doc][cc-keyhelper], a "don't mount secrets" row in the Claude Code [security considerations][cc-perm-sec], and secret scanning and push protection as GitHub [platform features][gh-org]. Detecting secrets that leave through tool calls is covered by a tool in [defensive tooling][gov-defensive]. No section owns vaulting and rotation of the credentials an agent holds at run time.
- **The AIUC-1 standard.** The SOC 2 section describes it in one line, as a standard for agent safety, security and reliability with periodic retesting, and the scoring section mentions a crosswalk ([SOC 2][gov-soc], [scoring standards][vuln-scoring]); its requirements are not described anywhere.
- **Unread primary texts.** The ISO/IEC 42001 control annex and the Trust Services Criteria text were not read at source, as their owner sections state ([ISO][gov-iso], [SOC 2][gov-soc]).
- **Independent adaptive-attack measurements of a coding agent's own layers.** The guardrail section states this gap for Claude Code itself ([evaluating a guardrail][vuln-eval]).
- **Build-time analysis in credentials.** See the reading under [Certifications by stage](#certifications-by-stage).

## Cross-References

- [Security hub][hub]: the full pointer list by topic, including sections this map leaves out (browser and computer-use safety, cache side channels, database write safety).
- [Certifications landscape][cert-what]: what each credential tests, with dates and status.
- [Skills and certifications][disc-certs]: adjacent credentials and where they sit.
- [AI security and governance][gov-xmap]: how the frameworks relate to each other.
- [Industrial and OT security standards][ot-map]: what changes when an agent is near plant systems, with government advice on fallback and incident-response plans.

## Sources

All sources are corpus docs; no external page is cited here. Each was read on this branch on 2026-12-07.

| Source | Content used |
|---|---|
| [agent-code-analysis-landscape.md][ca-what] | Static and dynamic analysis, SAST/DAST and posture platforms, code property graphs, CI integration, sandbox as analysis boundary |
| [agent-evaluation-metrics-landscape.md][ev-secbench] | Agent-security benchmarks, meta-benchmarking, update-regression gate, permission-enforcement matrix |
| [agentic-ai-vulnerability-landscape.md][vuln-pi] | Prompt-injection defenses and benchmarks, guardrail layers, scoring standards, incident sharing, runtime detection, approval integrity |
| [ai-security-governance-analysis.md][gov-xmap] | MAESTRO, MITRE ATLAS, NIST AI RMF, ISO/IEC 42001, EU AI Act, SOC 2, MCP ecosystem security |
| [mas-security-framework.md][mas-layers] | Layer threats and mitigations |
| [ai-certifications-landscape.md][cert-what] | Credential rows behind the stage table |
| [agent-identity-auth-landscape.md][id-authn] | Agent authentication, delegated authorization, just-in-time permissions |
| [sovereign-execution-brokers-analysis.md][seb-arch] | Proposal, admission and execution phases |
| [agent-silent-failure-taxonomy-analysis.md][sf-tax] | Silent-failure classes, findings and defenses |
| [privacy-law-touchpoints-landscape.md][priv-kb] | Privacy duties mapped to corpus topics |
| [agentic-engineering-disciplines-landscape.md][harness-blocks] | Harness building blocks; skills and certifications |
| [agent-observability-methods-analysis.md][obs-summary] | Tracing patterns, OpenTelemetry conventions, design stance |
| [agent-frameworks-infrastructure-landscape.md][fw-guard] | Guardrail libraries |
| [CC-sandboxing-analysis.md][sb-model] · [CC-sandbox-platforms-landscape.md][sb-platforms] | Sandbox security model, limits and platform comparison |
| [CC-monitoring-telemetry-analysis.md][cc-telemetry] | Claude Code telemetry |
| [Security hub][hub] | Pointer list used to find owner sections |

[hub]: ../_topics/security.md#topic-hub-security
[ot-map]: industrial-ot-security-standards-landscape.md#mapping-to-agent-controls
[ca-what]: agent-code-analysis-landscape.md#what-it-is
[ca-static]: agent-code-analysis-landscape.md#1-static-analysis-sca--analyzing-agent-code
[ca-sast]: agent-code-analysis-landscape.md#ai-assisted-commercial-sastdast
[ca-threats]: agent-code-analysis-landscape.md#threat-categories-of-ai-generated-code
[ca-dynamic]: agent-code-analysis-landscape.md#2-dynamic-analysis-dca--observing-agent-behavior-at-runtime
[ca-nav]: agent-code-analysis-landscape.md#structural-code-navigation-and-reverse-engineering-servers
[ca-ci]: agent-code-analysis-landscape.md#4-ci-forge-integration-verified-first-party
[ca-sandbox]: agent-code-analysis-landscape.md#5-sandboxing-as-an-analysis-boundary
[ca-frameworks]: agent-code-analysis-landscape.md#6-frameworks--standards-cross-ref-not-duplicated
[ev-secbench]: agent-evaluation-metrics-landscape.md#agent-security-benchmarks
[ev-metapi]: agent-evaluation-metrics-landscape.md#meta-benchmarking-for-indirect-prompt-injection
[ev-gate]: agent-evaluation-metrics-landscape.md#update-regression-gate
[ev-judge]: agent-evaluation-metrics-landscape.md#llm-evaluator-vulnerability
[ev-matrix]: agent-evaluation-metrics-landscape.md#permission-enforcement-matrix-across-coding-agents
[vuln-scoring]: agentic-ai-vulnerability-landscape.md#1-scoring--classification-standards
[vuln-incidents]: agentic-ai-vulnerability-landscape.md#mitre-ai-incident-sharing
[vuln-vendor]: agentic-ai-vulnerability-landscape.md#2-vendor-discovery--remediation-systems
[vuln-adr]: agentic-ai-vulnerability-landscape.md#uber-adr--open-source-detectionresponse-for-enterprise-ai-agents
[vuln-offsec]: agentic-ai-vulnerability-landscape.md#7-offensive-security-agents-authorized-testing
[vuln-pi]: agentic-ai-vulnerability-landscape.md#prompt-injection-attacks-and-defenses
[vuln-defenses]: agentic-ai-vulnerability-landscape.md#defenses
[vuln-bench]: agentic-ai-vulnerability-landscape.md#benchmarks
[vuln-layers]: agentic-ai-vulnerability-landscape.md#guardrail-layers-a-comparison
[vuln-eval]: agentic-ai-vulnerability-landscape.md#evaluating-a-guardrail
[vuln-fatigue]: agentic-ai-vulnerability-landscape.md#approval-fatigue
[vuln-loop]: agentic-ai-vulnerability-landscape.md#loopjacking--approval-granted-for-one-operation-used-for-another
[vuln-cohere]: agentic-ai-vulnerability-landscape.md#open-weight-model-attempted-an-upload-from-an-evaluation-sandbox--cohere-report
[vuln-asi]: agentic-ai-vulnerability-landscape.md#owasp-top-10-for-agentic-applications-asi01-to-asi10
[gov-maestro]: ai-security-governance-analysis.md#1-maestro-cloud-security-alliance
[gov-atlas]: ai-security-governance-analysis.md#2-mitre-atlas
[gov-nist]: ai-security-governance-analysis.md#3-nist-ai-risk-management-framework
[gov-iso]: ai-security-governance-analysis.md#4-isoiec-42001-and-isoiec-23894
[gov-eu]: ai-security-governance-analysis.md#5-eu-ai-act-regulation-eu-20241689
[gov-soc]: ai-security-governance-analysis.md#6-soc-2-aicpa-trust-services-criteria
[gov-xmap]: ai-security-governance-analysis.md#cross-framework-mapping
[gov-defensive]: ai-security-governance-analysis.md#defensive-tooling
[gov-mcp]: ai-security-governance-analysis.md#mcp-ecosystem-security
[gov-refs]: ai-security-governance-analysis.md#references
[mas-layers]: mas-security-framework.md#layer-threats-and-mitigations
[sdlc-maintain]: sdlc-spec.md#7-maintain
[gh-actions]: github-platform-capabilities-analysis.md#actions-and-workflows
[gh-org]: github-platform-capabilities-analysis.md#org-business-and-enterprise-features
[cc-perm-sec]: ../cc-native/sandboxing/CC-permissions-bypass-analysis.md#security-considerations
[cc-keyhelper]: ../cc-native/ci-remote/CC-web-auth-setup-analysis.md#apikeyhelper-for-dynamic-credentials
[cert-what]: ai-certifications-landscape.md#what-it-is
[cert-neutral]: ai-certifications-landscape.md#neutral-and-governance-bodies
[cert-vendor]: ai-certifications-landscape.md#platform-vendors
[cert-traj]: ai-certifications-landscape.md#trajectory-our-inference-not-stated-by-any-source
[cert-xref]: ai-certifications-landscape.md#cross-references
[id-authn]: agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal
[id-authz]: agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable
[id-jit]: agent-identity-auth-landscape.md#one-time--just-in-time-permissions
[seb-arch]: sovereign-execution-brokers-analysis.md#architecture-proposal--admission--execution
[sf-tax]: agent-silent-failure-taxonomy-analysis.md#the-five-class-taxonomy
[sf-findings]: agent-silent-failure-taxonomy-analysis.md#key-quantitative-findings
[sf-pillars]: agent-silent-failure-taxonomy-analysis.md#the-5-pillar-defense-framework
[priv-kb]: privacy-law-touchpoints-landscape.md#kb-touchpoints
[harness-blocks]: agentic-engineering-disciplines-landscape.md#harness-building-blocks
[disc-certs]: agentic-engineering-disciplines-landscape.md#skills-and-certifications
[obs-summary]: ../non-cc/protocols/agent-observability-methods-analysis.md#executive-summary
[obs-stance]: ../non-cc/protocols/agent-observability-methods-analysis.md#design-stance-practitioner-talk-instrument-before-the-bug
[obs-otel]: ../non-cc/protocols/agent-observability-methods-analysis.md#opentelemetry-genai-semantic-conventions
[obs-status]: ../non-cc/protocols/agent-observability-methods-analysis.md#status-and-hosting
[fw-guard]: ../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#guardrails--policy
[sb-model]: ../cc-native/sandboxing/CC-sandboxing-analysis.md#security-model
[sb-limits]: ../cc-native/sandboxing/CC-sandboxing-analysis.md#known-limitations
[sb-platforms]: ../cc-native/sandboxing/CC-sandbox-platforms-landscape.md#platform-comparison
[cc-telemetry]: ../cc-native/configuration/CC-monitoring-telemetry-analysis.md#what-it-is
