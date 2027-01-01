---
title: Glossary and concept owners
purpose: Where each recurring term and abbreviation is defined in this corpus, so a doc links its owner instead of defining it again.
created: 2026-11-21
updated: 2026-12-29
status: reference
---

Each row names a term, its expansion if it is an abbreviation, and the one section that owns its
definition. This page holds no definitions: read the owner. When a doc uses a term from this list,
it expands an abbreviation on first use and links the owner section rather than restating it
(owner decision D7, plan 0015). Before defining a new concept, search the corpus for an existing
definition first; if one exists, link it, and if not, add the term here with its new owner.

## Agents and protocols

| Term | Expansion | Owner |
|---|---|---|
| A2A | Agent2Agent Protocol | [ag-ui-protocol-landscape.md § A2A][a2a] |
| AG-UI | Agent-User Interaction Protocol | [ag-ui-protocol-landscape.md § AG-UI][ag-ui] |
| MCP | Model Context Protocol | [ag-ui-protocol-landscape.md § MCP as a Protocol Spec][mcp] |
| ACP (four protocols share the acronym; write the full name on first use) | — | [ag-ui-protocol-landscape.md § ACP: Four Protocols, One Acronym][acp] |
| IPC, UDS | Inter-process communication; Unix domain socket | [agent-transports-ipc-landscape.md § What It Is][transports] |
| BCI | Brain-computer interface | [human-agent-interfaces-landscape.md § Brain-computer interfaces][bci] |
| Copilot (brand) | GitHub Copilot (CLI, cloud agent, VS Code Copilot Chat) versus the Microsoft 365 Copilot family | [microsoft-365-copilot-analysis.md][copilot-m365] (disambiguation note at the top; also separates Microsoft Copilot Cowork from Claude Cowork); GitHub's CLI versus its cloud agent: [non-cc README § Backlog status][copilot-gh] |
| Prompt, context, harness, loop, graph, flow and spec engineering | — | [agentic-engineering-disciplines-landscape.md § 1][disciplines-1] |
| Agent identity, delegated authorization | — | [agent-identity-auth-landscape.md § 1][identity-1] and [§ 2][identity-2] |
| Estate engineering, estate factory (our terms) | — | [agentic-engineering-disciplines-landscape.md § Above the loop][estate-eng] and [software-factory-landscape.md § Estate factory][estate-factory] |

## Harness

| Term | Expansion | Owner |
|---|---|---|
| Agent loop, turn | — | [agentic-engineering-disciplines-landscape.md § Harness building blocks][harness-blocks] |
| Tool calling, tool use, function calling | — | [same section][harness-blocks] |
| Framework, harness, runtime, builder (kinds of agent product) | — | [agentic-engineering-disciplines-landscape.md § Framework, harness, runtime and builder][agent-kinds] |
| Context management, compaction | — | [CC-agentic-harness-patterns-analysis.md § Category 1: Memory and Context][harness-context] |
| Checkpointing, resume | — | [workflow-frameworks-landscape.md § Checkpoint and resume matrix][checkpoint] |
| Permission modes | — | [CC-permissions-bypass-analysis.md § The Six Permission Modes][perm-modes] (Claude Code) |
| Sandbox | — | [CC-sandboxing-analysis.md § How It Works][sandbox] (Claude Code) |
| Guardrails | — | [agentic-ai-vulnerability-landscape.md § Guardrail layers: a comparison][guardrails] |
| System-one decision model | — | [system-1-decision-models-landscape.md § What It Is][decision-model] |
| ICM, MWP | Interpretable Context Methodology; Model Workspace Protocol (the paper abstract's name for it) | [CC-community-skills-landscape.md § RinDig/icm-architect][icm] |
| Cognitive surrender, orchestration tax, review by blast radius | — | [agentic-engineering-disciplines-landscape.md § Loop engineering in practice][loop-practice] |
| Harness ratchet (every agent mistake becomes a harness rule) | — | [agentic-engineering-disciplines-landscape.md § Harness building blocks][harness-blocks] |

## Observability

| Term | Expansion | Owner |
|---|---|---|
| OTel, OTLP | OpenTelemetry; OpenTelemetry Protocol | [agent-observability-methods-analysis.md § 3. OpenTelemetry Standard Implementation Pattern][otel] |
| GenAI semantic conventions | OpenTelemetry semantic conventions for generative AI | [agent-observability-methods-analysis.md § OpenTelemetry GenAI Semantic Conventions][genai-semconv] |
| OpenInference, W3C Trace Context | — | [agent-observability-methods-analysis.md § OpenTelemetry Complements and Alternatives][otel-alt] |
| Claude Code traces, `TRACEPARENT` | — | [CC-monitoring-telemetry-analysis.md § Span Hierarchy (Beta Traces)][cc-traces] (Claude Code) |

## Memory and retrieval

| Term | Expansion | Owner |
|---|---|---|
| Episodic, semantic, procedural memory | — | [CC-memory-tooling-landscape.md § Memory Taxonomy][memory] |
| RAG | Retrieval-Augmented Generation | [agent-frameworks-infrastructure-landscape.md § RAG patterns at a glance][rag] |
| GraphRAG | Graph-based retrieval-augmented generation | [agent-frameworks-infrastructure-landscape.md § GraphRAG family][graphrag] |
| Hybrid search, RRF | RRF = Reciprocal Rank Fusion | [agent-frameworks-infrastructure-landscape.md § Hybrid search & query transforms][hybrid] |
| Reranker | — | [agent-frameworks-infrastructure-landscape.md § Rerankers][rerankers] |
| HybridRAG | Knowledge-graph plus vector retrieval (not hybrid search) | [agent-frameworks-infrastructure-landscape.md § RAG patterns at a glance][rag] |

## Knowledge structures

| Term | Expansion | Owner |
|---|---|---|
| Tag, controlled vocabulary, taxonomy, thesaurus, ontology, knowledge graph | — | [semantic-layers-data-catalog-landscape.md § Choosing a Structure][structure] |
| RDF | Resource Description Framework | [semantic-layers-data-catalog-landscape.md § Formal Ontologies & Semantic Web][formal] |
| OWL | Web Ontology Language | [same section][formal] |
| Semantic model | dbt/MetricFlow term: entities, measures and dimensions over a dbt model | [semantic-layers-data-catalog-landscape.md § Semantic model, ontology and knowledge graph][semmodel] |
| SKOS | Simple Knowledge Organization System | [same section][formal] |
| RDFS | RDF Schema | [same section][formal] |
| Triple, entailment | — | [same section][formal] (triple: the RDF bullet; entailment: the LeanRDF entry) |
| Lean, Elpi | — | [same section][formal] (the LeanRDF entry) |
| SHACL | Shapes Constraint Language | [same section][formal] |
| SPARQL | The W3C query language for RDF | [same section][formal] |
| JSON-LD | The W3C JSON format for Linked Data | [same section][formal] |
| Property graph | — | [graph-databases-query-languages-landscape.md § Property Graph vs RDF][pg-rdf] |
| Hypergraph, hyperedge | — | [agent-frameworks-infrastructure-landscape.md § GraphRAG vs vector RAG and KG construction evidence][hyper] |
| N-ary relation, multilayer network | — | [graph-databases-query-languages-landscape.md § Higher-order and layered relationships][higher-order] |
| Cypher, GQL | GQL = the ISO graph query language (ISO/IEC 39075) | [graph-databases-query-languages-landscape.md § Query Languages][query] |
| Data lake, lakehouse, data warehouse | — | [data-platforms-lakehouse-landscape.md § Data lake vs lakehouse vs data warehouse][lakehouse] |
| MOC, Zettelkasten, PARA, Diátaxis | MOC = Map of Content; PARA = Projects, Areas, Resources, Archives | [knowledge-organisation-methods-landscape.md § Methods at a glance][methods] |

## Evaluation

| Term | Expansion | Owner |
|---|---|---|
| BLEU | Bilingual Evaluation Understudy | [agent-evaluation-metrics-landscape.md § BLEU][bleu] |
| ROUGE | Recall-Oriented Understudy for Gisting Evaluation | [agent-evaluation-metrics-landscape.md § ROUGE][rouge] |
| LLM-as-a-judge | — | [agent-evaluation-metrics-landscape.md § LLM-as-a-Judge Quality Assessment][judge] |
| RLVR | Reinforcement Learning with Verifiable Rewards | [agent-evaluation-metrics-landscape.md § Verifiable rewards (RLVR)][rlvr] |
| RSI | recursive self-improvement | [weco-aide-recursive-self-improvement-analysis.md][rsi] |

## Security and code analysis

| Term | Expansion | Owner |
|---|---|---|
| ASI | Agentic Security Initiative | [agentic-ai-vulnerability-landscape.md § OWASP Top 10 for Agentic Applications][owasp-asi] |
| ASPM | application security posture management | [agent-code-analysis-landscape.md § AI-assisted commercial SAST/DAST][sast-dast] |
| CNAPP | cloud-native application protection platform | [same section][sast-dast] |
| CPG | code property graph | [agent-code-analysis-landscape.md § Structural code navigation][code-nav] |
| IPI | indirect prompt injection | [agent-evaluation-metrics-landscape.md § Meta-benchmarking for indirect prompt injection][ipi] |

## Privacy law

| Term | Expansion | Owner |
|---|---|---|
| GDPR | General Data Protection Regulation | [privacy-law-touchpoints-landscape.md § Requirements at a glance][privacy] |
| CCPA | California Consumer Privacy Act | [same section][privacy] |
| CPRA | California Privacy Rights Act | [same section][privacy] |
| PIPEDA | Personal Information Protection and Electronic Documents Act | [same section][privacy] |

## Sources

This page cites only corpus docs; each owner section carries its own sources.

[a2a]: non-cc/protocols/ag-ui-protocol-landscape.md#a2a-agent2agent-protocol
[ag-ui]: non-cc/protocols/ag-ui-protocol-landscape.md#ag-ui-agent-user-interaction-protocol
[mcp]: non-cc/protocols/ag-ui-protocol-landscape.md#mcp-as-a-protocol-spec
[acp]: non-cc/protocols/ag-ui-protocol-landscape.md#acp-four-protocols-one-acronym
[transports]: non-cc/protocols/agent-transports-ipc-landscape.md#what-it-is
[bci]: non-cc/protocols/human-agent-interfaces-landscape.md#brain-computer-interfaces
[copilot-m365]: non-cc/agents/microsoft-365-copilot-analysis.md
[decision-model]: non-cc/reference/system-1-decision-models-landscape.md#what-it-is
[icm]: cc-community/CC-community-skills-landscape.md#rindigicm-architect-interpretable-context-methodology
[copilot-gh]: non-cc/README.md#backlog-status
[identity-1]: sdlc-lcm/agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal
[identity-2]: sdlc-lcm/agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable
[disciplines-1]: sdlc-lcm/agentic-engineering-disciplines-landscape.md#1-the--engineering-ladder
[estate-eng]: sdlc-lcm/agentic-engineering-disciplines-landscape.md#above-the-loop-estate-engineering-our-extension
[estate-factory]: sdlc-lcm/software-factory-landscape.md#estate-factory-the-factory-across-a-repo-set
[memory]: cc-community/CC-memory-tooling-landscape.md#memory-taxonomy
[rag]: non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#rag-patterns-at-a-glance
[graphrag]: non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-family
[hybrid]: non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#hybrid-search--query-transforms
[rerankers]: non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#rerankers
[structure]: non-cc/infrastructure/semantic-layers-data-catalog-landscape.md#choosing-a-structure
[hyper]: non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-vs-vector-rag-and-kg-construction-evidence
[higher-order]: non-cc/infrastructure/graph-databases-query-languages-landscape.md#higher-order-and-layered-relationships
[privacy]: sdlc-lcm/privacy-law-touchpoints-landscape.md#requirements-at-a-glance
[formal]: non-cc/infrastructure/semantic-layers-data-catalog-landscape.md#formal-ontologies--semantic-web
[semmodel]: non-cc/infrastructure/semantic-layers-data-catalog-landscape.md#semantic-model-ontology-and-knowledge-graph-as-a-context-layer
[pg-rdf]: non-cc/infrastructure/graph-databases-query-languages-landscape.md#property-graph-vs-rdf
[query]: non-cc/infrastructure/graph-databases-query-languages-landscape.md#query-languages
[lakehouse]: non-cc/infrastructure/data-platforms-lakehouse-landscape.md#data-lake-vs-lakehouse-vs-data-warehouse
[methods]: non-cc/knowledge-management/knowledge-organisation-methods-landscape.md#methods-at-a-glance
[bleu]: sdlc-lcm/agent-evaluation-metrics-landscape.md#bleu-bilingual-evaluation-understudy
[rouge]: sdlc-lcm/agent-evaluation-metrics-landscape.md#rouge-recall-oriented-understudy-for-gisting-evaluation
[judge]: sdlc-lcm/agent-evaluation-metrics-landscape.md#llm-as-a-judge-quality-assessment
[rlvr]: sdlc-lcm/agent-evaluation-metrics-landscape.md#verifiable-rewards-rlvr
[rsi]: non-cc/reference/weco-aide-recursive-self-improvement-analysis.md
[harness-blocks]: sdlc-lcm/agentic-engineering-disciplines-landscape.md#harness-building-blocks
[agent-kinds]: sdlc-lcm/agentic-engineering-disciplines-landscape.md#framework-harness-runtime-and-builder
[loop-practice]: sdlc-lcm/agentic-engineering-disciplines-landscape.md#loop-engineering-in-practice
[harness-context]: cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#category-1-memory-and-context-5-patterns
[checkpoint]: non-cc/frameworks/workflow-frameworks-landscape.md#checkpoint-and-resume-matrix
[otel]: non-cc/protocols/agent-observability-methods-analysis.md#3-opentelemetry-standard-implementation-pattern
[genai-semconv]: non-cc/protocols/agent-observability-methods-analysis.md#opentelemetry-genai-semantic-conventions
[otel-alt]: non-cc/protocols/agent-observability-methods-analysis.md#opentelemetry-complements-and-alternatives
[cc-traces]: cc-native/configuration/CC-monitoring-telemetry-analysis.md#span-hierarchy-beta-traces
[perm-modes]: cc-native/sandboxing/CC-permissions-bypass-analysis.md#the-six-permission-modes
[sandbox]: cc-native/sandboxing/CC-sandboxing-analysis.md#how-it-works
[guardrails]: sdlc-lcm/agentic-ai-vulnerability-landscape.md#guardrail-layers-a-comparison
[sast-dast]: sdlc-lcm/agent-code-analysis-landscape.md#ai-assisted-commercial-sastdast
[code-nav]: sdlc-lcm/agent-code-analysis-landscape.md#structural-code-navigation-and-reverse-engineering-servers
[ipi]: sdlc-lcm/agent-evaluation-metrics-landscape.md#meta-benchmarking-for-indirect-prompt-injection
[owasp-asi]: sdlc-lcm/agentic-ai-vulnerability-landscape.md#owasp-top-10-for-agentic-applications-asi01-to-asi10
