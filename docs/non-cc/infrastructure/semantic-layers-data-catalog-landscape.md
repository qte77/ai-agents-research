---
title: Semantic Layers & Data Catalogs — Agentic Data Access Landscape
source: https://docs.cube.dev/docs/integrations/mcp-server
purpose: "The semantic-layer and data-catalog substrate that grounds agentic data access: what each tool exposes to an agent and how it relates to agent-native context layers. Verified 2026-06-22."
created: 2026-06-22
updated: 2027-01-01
status: assess
---

**Abbreviations:** RDF = Resource Description Framework; SKOS = Simple Knowledge Organization System; OWL = Web Ontology Language; SHACL = Shapes Constraint Language (all W3C); JSON-LD = the W3C JSON format for Linked Data; SPARQL = the W3C query language for RDF; GQL = the ISO graph query language (ISO/IEC 39075); IRI = a global web identifier, like a URL.

## Why Agents Need This

When an agent answers a data question ("Q2 revenue by region?"), free-form text-to-SQL over raw tables is unreliable — it hallucinates joins, misnames columns, and re-invents metric definitions on every call. Two substrate layers harden this:

- **Semantic / metrics layers** define metrics, dimensions, and joins *once*, so the agent queries governed definitions instead of authoring raw SQL.
- **Data catalogs** provide discovery, lineage, ownership, and permissions, so the agent knows *what exists* and *what it may touch*.

The agent-relevant question for each tool is: **what does it expose to an agent** — a Model Context Protocol (MCP) server, an SDK tool layer, or natural-language query? The agent-native evolution of this substrate is covered under [The Agent-Native Layer](#the-agent-native-layer) below.

## Choosing a Structure

"Add structure to the knowledge base" can mean six different things, at very different upkeep cost. Pick the cheapest rung that answers the questions an agent actually asks. Quoted phrases are verbatim from the W3C specifications (documented, read 2026-11-21); the plain-language definitions marked (inference), the upkeep column and the "needs it when" column are this corpus's own judgement, not measured. For metrics over tables see [Semantic / Metrics Layers](#semantic--metrics-layers), which is a different axis from this ladder.

| Structure | What it is | Upkeep cost (inference) | An agent-facing KB needs it when |
|---|---|---|---|
| Tag list | Free labels on items; no defined meaning, no relations (inference) | Near zero, drifts (synonyms, typos) | Filtering and grouping are enough |
| Controlled vocabulary | A fixed list of allowed terms, one spelling each (inference) | Low; someone owns the list | Agents must write and match the same labels |
| Taxonomy | Terms in a broader/narrower hierarchy (inference) | Medium; the tree needs review as the domain moves | "Everything under X" queries, navigation, scoped retrieval |
| Thesaurus ([SKOS][skos]) | A taxonomy plus synonyms and associative links (inference). SKOS is "a common data model for sharing and linking knowledge organization systems via the Web" and defines `broader`, `narrower` and `related` links (W3C Recommendation, 2009-08-18) | Medium | Query expansion over synonyms; publishing a vocabulary others can link to |
| Ontology ([OWL 2][owl]) | Classes, properties and individuals with "formally defined meaning" (Recommendation, second edition, 2012-12-11), so a reasoner can infer facts | High; needs a modeller and review | Correctness must be provable, see [Enhance](#formal-ontologies--semantic-web) below |
| Knowledge graph | Entities as nodes and typed relations as edges; Hogan et al. define it as "a graph of data intended to accumulate and convey knowledge of the real world, whose nodes represent entities of interest and whose edges represent relations between these entities" ([Hogan et al. 2021][kg-survey], documented, read 2026-11-27); RDF and property-graph forms: [Property Graph vs RDF](graph-databases-query-languages-landscape.md#property-graph-vs-rdf) | Medium to high; the cost is keeping facts current and sourced | Answers need multi-hop relations across documents or systems |

The rungs stack: a thesaurus is a taxonomy plus synonyms, an ontology adds logic on top, and a knowledge graph can be built from any of them (inference). Skipping rungs is the usual failure (inference): an OWL ontology over terms that are not yet consistent has nothing to stand on. For most agent-facing Markdown corpora the sensible stopping point is a controlled vocabulary or a SKOS-style hierarchy plus typed links (inference; see "Exclude" under [Formal Ontologies & Semantic Web](#formal-ontologies--semantic-web)).

**Typed links vs plain hyperlinks.** A plain hyperlink says only "these two pages are connected." A typed link also says how. HTML already has this: the `rel` attribute carries "link types" describing the kind of relationship, for example `author`, `license` or `canonical` ([WHATWG HTML, link types][html-rel], read 2026-11-21). In a graph the same idea is the edge label (RDF predicate, property-graph relationship type; see [Property Graph vs RDF](graph-databases-query-languages-landscape.md#property-graph-vs-rdf)). SKOS `broader`, `narrower` and `related` are a minimal typed-link set. For a Markdown KB the consequence (inference): a link that carries a type (a frontmatter field or a prefix such as "supersedes:") lets an agent follow only the relations it needs instead of every outbound link.

### Semantic model, ontology and knowledge graph as a context layer

Three terms come up when giving an agent governed meaning, and they sit at different levels. The semantic-model definition is first-party; ontology and knowledge graph are defined once, in the [Choosing a Structure](#choosing-a-structure) table; the contrast column is this corpus's own reading (inference).

| Term | First-party definition | What it answers for an agent (inference) | Where covered |
|---|---|---|---|
| Semantic model | dbt: the "foundation for data definition in MetricFlow"; each corresponds to a dbt model (one dbt model can back several), a node connected to others by entities, built from entities, measures and dimensions ([dbt docs source][dbt-sm], documented, read 2026-12-03) | "What does this metric mean, and how do tables join?" Governed numbers over one warehouse; no inference | [Semantic / Metrics Layers](#semantic--metrics-layers) |
| Ontology | See [Choosing a Structure](#choosing-a-structure) (OWL 2) | "What kinds of things exist, and what must be true of them?" Shared vocabulary and rules a reasoner or validator can check | [Formal Ontologies & Semantic Web](#formal-ontologies--semantic-web) |
| Knowledge graph | See [Choosing a Structure](#choosing-a-structure) (Hogan et al. 2021) | "Which specific entities exist and how are they related?" The instance data, which an ontology can describe | [Choosing a Structure](#choosing-a-structure) |

A semantic model describes tables and metrics, an ontology describes types and rules, and a knowledge graph holds the entities (inference). The enterprise-context products below combine two or three of them, for example [Helix Foundry](#agent-native-ontology-tools-2026-mcp-wave), whose agent drafts an ontology and loads it as a graph. Abbreviations and the cheapest-rung advice: [docs/glossary.md](../../glossary.md) and [Choosing a Structure](#choosing-a-structure).

**Practitioner example: Netflix's observability ontology** (Netflix's own account of an early internal system; no measured outcome published). In a [QCon London talk][netflix-obs-talk] (2026-03-17; transcript published by InfoQ 2026-10-09, read 2026-12-26), two Netflix engineers describe an ontology on RDF, OWL, SHACL and SPARQL that acts as the schema, rule set and shared agreement across telemetry, alerting, incident, deployment and chat tools that name the same thing differently. [InfoQ's report][netflix-obs-infoq] (2026-11-13, read 2026-12-26) on their later Netflix Tech Blog post adds detail. The system has four parts:

- **Graph.** "Enrichers" turn telemetry, logs and incident chat into typed triples, stored in QuipuDB, their in-house RDF database (per InfoQ, distributed and built on Rust's redb storage engine).
- **Identity.** Entities are checked against Netflix's software catalog before they are created.
- **Correlation.** An engine examines 13 types of signals and proposes ranked causal hypotheses; in the talk, the model attaches its own confidence to each chain.
- **Agents.** AutoRCA, which InfoQ calls Netflix's internal agentic AI system for root-cause analysis, is built on the graph.

Per InfoQ, humans keep approval authority over proposed changes and remediation, and automated remediation is a later goal; the talk also lists auto-remediation as future work. Neither source links code for QuipuDB or AutoRCA, and the Netflix GitHub organisation had no repository by either name (`gh api`, 2026-12-25). The talk's abstract on the [QCon session page][netflix-obs-qcon] uses other names: E2EGraph for the graph and AutoSRE for the analysis system. The Tech Blog post itself (2026-10-16) refuses automated link checks, so it is cited through InfoQ's report, which links to it.

## Semantic / Metrics Layers

Define metrics/dimensions once; query consistently across clients.

| Tool | License | Agent surface | Notes |
|---|---|---|---|
| [Cube][cube] | Apache-2.0 (default; some packages MIT) (~21k★, checked 2026-11-26) | **MCP server** (hosted, OAuth PKCE); outbound MCP connectors (unverified) | Most agent-ready of the group; `claude mcp add` documented |
| [dbt MetricFlow / Semantic Layer][metricflow] | Apache-2.0 (~1.9k★, checked 2026-11-26) | JDBC/GraphQL API; community MCP wrappers only | Engine behind dbt Cloud's Semantic Layer; part of the Open Semantic Interchange effort |
| [Malloy][malloy] | MIT (Google; ~2.5k★) | None official (one community MCP wrapper) | Semantic *query language* compiling to SQL; VS Code-first |
| AtScale ([`atscale.com`][atscale]) | Proprietary | None documented here (a third-party typed-query MCP wrapper moved to Not included) | Established semantic-layer vendor; homepage returned 404 on 2026-07-23 but loaded on 2026-11-22 |

## Catalogs / Metadata / Governance

Discovery, lineage, ownership, and permissions across the data estate.

| Tool | License | Agent surface | Notes |
|---|---|---|---|
| [OpenMetadata][openmetadata] | Apache-2.0 (~16k★, checked 2026-11-26) | **Official MCP** (OAuth PKCE, user-scoped perms) | Self-describes as "for humans, AI assistants, and agents" |
| [DataHub][datahub] | Apache-2.0 (~13k★, checked 2026-11-26) | **Official MCP** ([acryldata/mcp-server-datahub][datahub-mcp]) | NL search, column-level lineage, usage-grounded SQL generation |
| [Unity Catalog (OSS)][unity-catalog] | Apache-2.0 / LF (~3.6k★, checked 2026-11-26) | **SDK** (`unitycatalog-ai`) with Anthropic/LangChain/etc. integrations | UC functions as agent tools; LF project, distinct from Databricks' proprietary UC |
| [Apache Atlas][atlas] | Apache-2.0 (~2.1k★) | None (pre-MCP; REST only) | Hadoop-era lineage backend; no LLM-facing surface |
| [Google Dataplex / Universal Catalog][dataplex] | Proprietary (Google) | Gemini NL querying; underpins the OKF reference impl | Managed GCP governance + metadata |

## Formal Ontologies & Semantic Web

Before LLM-embedded knowledge graphs, the W3C Semantic Web stack formalized machine-readable meaning. These standards predate agents but increasingly **connect to, are excluded by, or enhance** the LLM-native layers below:

- **[RDF][rdf]**, **[OWL][owl]**, **[SKOS][skos]**: the triple data model (each statement is a subject, a predicate and an object: [RDF 1.1 Concepts § Triples][rdf-triples]), the ontology language and the thesaurus vocabulary; see [Choosing a Structure](#choosing-a-structure) and, for RDF 1.1 vs 1.2 status, [Property Graph vs RDF](graph-databases-query-languages-landscape.md#property-graph-vs-rdf).
- **[RDFS][rdfs]** (RDF Schema 1.1, W3C Recommendation, 2014-02-25): "a data-modelling vocabulary for RDF data" that extends the basic RDF vocabulary. It declares classes and their hierarchy (`rdfs:Class`, `rdfs:subClassOf`) and which classes a property links (`rdfs:domain`, `rdfs:range`); the spec leaves richer modelling to "ontology" languages such as OWL.
- **[SPARQL][sparql]** — the query language for RDF graphs (the "SQL of the Semantic Web"); an MCP-wrappable agent surface alongside the catalogs above. Comparison with Cypher, GQL and Gremlin: [graph-databases doc](graph-databases-query-languages-landscape.md#query-languages).
- **[JSON-LD][json-ld]** — "a JSON-based format to serialize Linked Data" (JSON-LD 1.1, W3C Recommendation 2020-07-16). It is "designed to be usable directly as JSON, with no knowledge of RDF", and also "usable as RDF" with tools like SPARQL. For agents it is the form they meet most: [schema.org][schema-org-gs] markup can be written in Microdata, RDFa or JSON-LD, and Google Search recommends JSON-LD "in most cases", embedded in a `<script>` tag of the page ([Google structured data][google-sd]). Whether such markup helps AI answers is disputed; see [ai-crawlers-discoverability-landscape.md](ai-crawlers-discoverability-landscape.md). [YAML-LD][yaml-ld] (a W3C Working Draft, 2026-10-24) "applies JSON-LD's data model and processing model to YAML".

**Open- vs closed-world.** OWL assumes an *open world*: the OWL 2 Primer says a fact missing from an OWL 2 document "may simply be missing (but possibly true)", unlike a database where absence usually means false ([OWL 2 Primer][owl-primer], read 2026-11-21). That fits the web's incompleteness but makes hard validation awkward; [SHACL][shacl] (W3C Recommendation, 2017-07-20) is "a language for validating RDF graphs against a set of conditions". SQL catalogs and most semantic layers above are closed-world — an agent reasoning across both must know which regime applies.

**connect / exclude / enhance** — how formal ontologies relate to the LLM-embedded KGs (Genie Ontology, GraphRAG) and the catalog/semantic layers above:

- **Connect** — an existing OWL/SKOS ontology can seed or constrain an LLM KG's entity/relation types instead of extracting them from scratch; a SPARQL endpoint is a queryable tool surface (MCP-wrappable) next to the catalogs above.
- **Exclude** — for many agent tasks full OWL reasoning is overkill: LLMs approximate semantic relations statistically, and a heavyweight ontology adds authoring/maintenance cost without payoff; the pragmatic stack often stops at SKOS + a catalog.
- **Enhance** — where correctness must be *provable* (compliance, finance, clinical), formal ontologies + SHACL give the deterministic backbone probabilistic LLM KGs lack; the two compose (LLM for recall/extraction, ontology for precision/validation).

This is the formal-semantics counterpart to [The Agent-Native Layer](#the-agent-native-layer) below: Genie Ontology and OKF are the *LLM-native* curation of the same verified business meaning that OWL/SKOS encode *formally*.

### Ontology generation and ontology-constrained extraction

Two separate LLM jobs sit between the formal standards above and the agent-native tools below: *drafting* an ontology, and *extracting* facts that must obey one. Evidence is from arXiv abstract pages read 2026-11-19; I did not re-run any benchmark.

- **Drafting an ontology.** [Lippolis et al.][ontogenia-paper] test whether LLMs can produce OWL ontology drafts from user stories and competency questions (CQs), using two prompting methods they introduce, Memoryless CQbyCQ and Ontogenia, on a benchmark of ten ontologies with 100 CQs and 29 user stories, across three LLMs. Authors' finding: OpenAI o1-preview with Ontogenia produced ontologies "of sufficient quality" for ontology engineers and outperformed novice engineers, while common mistakes and result variability remain, so treat output as a draft for expert review (authors' claim; one model generation, 2025). They also argue for three structural criteria plus expert evaluation rather than one score.
- **Ontology from competency questions, then extraction under it.** [Feng, Wu & Meng][wikidata-kgc] (KDD 2024 workshop) generate CQs over a knowledge base, extract relations from them, align equivalent relations to Wikidata, then constrain KG generation by that ontology; they report "competitive performance" on benchmark datasets (authors' claim; abstract gives no numbers).
- **Measuring conformance.** [Text2KGBench][text2kgbench] (ISWC 2023 resources track) gives an ontology plus sentences and scores fact extraction, ontology conformance (concepts, relations, domain/range) and hallucination with seven metrics, over Wikidata-TekGen (10 ontologies, 13,474 sentences) and DBpedia-WebNLG (19 ontologies, 4,860 sentences). Its Vicuna-13B and Alpaca-LoRA-13B baselines are 2023-era models; the abstract only says there is "room for improvement", so it shows how to measure, not where current models stand.
- **Practical read (inference, not from these papers).** A SHACL or OWL validator (see the standards list above) can check conformance after extraction instead of trusting the prompt. The graph-side counterpart (LLM-written edges, update and provenance) is in [§7 of the frameworks landscape][fw-kg-construction]; graph stores and query languages are in [graph-databases-query-languages-landscape.md](graph-databases-query-languages-landscape.md).

### Agent-native ontology tools (2026 MCP wave)

These 2026 tools expose an ontology as an MCP surface for coding agents — the same "connect the agent to governed meaning" goal as Genie Ontology and OKF above, but scoped to a single ontology store rather than a whole platform. Scored 2026-09-30 against the [agent substrate rubric][rubric].

**[Ontology Atlas][ontology-atlas]** (MIT, 139★, pushed 2026-09-28; 184★ and release `v2.23.0` on 2027-01-01, `gh api`) keeps a project's ontology as an `atlas/` folder of Markdown (`project`/`domain`/`capability`/`element`/`document` frontmatter types) that a desktop app, CLI, and MCP server read directly from disk — "local-first... no Atlas backend, account, or telemetry." Multiple coding agents (Claude Code, Codex, Cursor, Antigravity) connect via one MCP button each, and every proposed change to the ontology arrives as a Markdown diff a human reviews in Git before it lands, with unknowns surfaced as unknown rather than papered over. An `.ontology-atlas/llm-audit.jsonl` log records every model/provider transfer.

`subject: ontology`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [README][ontology-atlas] ("MCP — one button per agent," no documented write-concurrency model) | partial [README][ontology-atlas] ("local-first... no Atlas backend"; cross-machine sync is via git push/pull only) | no data [README][ontology-atlas] (ontology content is human/agent-curated, not a deterministic extraction pipeline) | yes [README][ontology-atlas] ("Extensions are files a git diff shows you"; one-button MCP support across 4 agent clients) | yes [README][ontology-atlas] ("Your disk is the database; Git is the history"; History screen shows exact diffs) | yes [README][ontology-atlas] (wiki pages cite sources; code-evidence paths on every node; llm-audit.jsonl) |

`scored 2026-09-30`

**[open-ontologies][open-ontologies]** (MIT, 3,188★, pushed 2026-12-01, `gh api` read 2026-12-03; 544★ at the 2026-09-30 scoring) is a Rust MCP server (Oxigraph 0.5 for RDF/SPARQL 1.1) built around one loop — `plan` a change to a production OWL/SHACL ontology, `apply` it, watch for `drift`, `certify` what the engine derived, `rollback` if wrong — and it backs every claim with a Lean-4-checked certificate: "two tab-separated files… An auditor, months later… [runs] the same command, on the archived files. That auditor does not need an instance of this software." The free engine is explicitly single-user: "The engine does not give you a place for the evidence" — a shared, multi-reviewer store is upsold to the proprietary hosted `tesseractsemantics.com`, not shipped in the OSS binary. `rmcp` serves MCP over streamable HTTP, so one running server can, in principle, take connections from more than one client over a network.

Since that read (`gh api`, release notes and README, read 2026-12-29): 3,618★, pushed 2026-12-29, latest release `v3.0.0`, MIT (2027-01-01: 3,705★, release `v3.0.1` of 2026-12-29). [v2.2.0][open-ontologies-220] (2026-12-20) adds installs of versioned ontology releases from ohi (ohi.dev), loading nothing if size or SHA-256 differ from the release metadata. It also makes `apply` refuse a plan that changes a locked IRI's statements in every mode but `force`, as it already did for removing one (before, `apply safe` wrote the change), and stops web pages from other origins driving a `serve-http` server that has no token (GHSA-4rr5-47cj-4j9c). [v3.0.0][open-ontologies-300] (2026-12-27) adds `read` and `conflicts`: documents go into the store, a fact is kept only if its sentence is in the document and its value is in that sentence, and contradictions between documents are listed with both sources (vendor's account, not tested). The README now leads with that document reading. It no longer carries the 2026-12-03 wording quoted above (no "place for the evidence" line, no paid "for teams" tier, only an enterprise-support link to tesseractsemantics.com), and `rmcp` now shows in `Cargo.toml`, not the README; the scoring row below rests on that earlier read and was not re-scored.

`subject: ontology`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [README][open-ontologies] (HTTP-transport MCP server can serve multiple clients, but the README states the OSS engine has no shared evidence store — that's the paid "for teams" tier) | partial [README][open-ontologies] ("`rmcp` for MCP over streamable HTTP" — a remote-reachable single node, not a documented multi-node deployment) | yes [README][open-ontologies] (Lean 4 v4.33.1 proof checker, pinned Oxigraph 0.5/Rust 1.85+, a `docs/determinism.md` page, "lost zero conclusions out of 2,583 differences") | yes [README][open-ontologies] (plugin marketplace; `--features embeddings,plugins,sql` build flags; alignment/crosswalk module) | yes [README][open-ontologies] (explicit plan/apply/drift/rollback loop over the ontology's own state) | yes [README][open-ontologies] (proof certificates re-checkable "months later… on the archived files," needing "the two files and a Lean build"; SQLite lineage store) |

`scored 2026-09-30`

**[LeanRDF (rdf-lean)][leanrdf]** (MIT or Apache-2.0, 47★, created 2026-10-29, pushed 2026-11-21; read 2026-11-22) writes the W3C semantics of RDF and RDFS (RDF Schema), plus OWL 2 RL/EL, SPARQL 1.1 and SHACL Core, as definitions in [Lean 4][lean4], a programming language and theorem prover ([README][leanrdf]; [project site and book][leanrdf-site]). It splits the work into an untrusted search and a small trusted checker:

- **Untrusted search.** [Elpi][elpi], an embeddable λProlog interpreter (run here through the author's own `lean-elpi`), forward-chains over the graph and emits a certificate: a list of steps, each a conclusion, the rule used and the earlier steps it rests on ([book: Elpi][leanrdf-elpi]).
- **Trusted checker.** `LeanRDF/Cert/Check.lean` accepts a step only if it is a fact of the graph or an instance of the named rule over earlier steps; its soundness theorem `checkQuery_sound` turns an accepted certificate into the Lean statement that the graph RDFS-entails the query ([Check.lean][leanrdf-check]). Entailment is the W3C notion: a graph entails another when every interpretation that satisfies the first also satisfies the second ([RDF 1.1 Semantics][rdf-semantics]). A search bug therefore yields a rejected certificate, never a wrong "entailed".
- **What is trusted.** The Lean kernel, the author's transcriptions of the W3C texts (RDF 1.1 Semantics, and likewise the OWL 2, SPARQL 1.1 and SHACL Core ones) and the rule statements, plus the Lean compiler and runtime for the command-line tools and `native_decide`; the search, the certificate generator and JSON parsing are not ([book: trust][leanrdf-trust]). No size in lines is stated.
- **Limits.** "Not derived" is not a claim of non-entailment, because the rules are proven sound but not complete ([book: trust][leanrdf-trust]); v0.5.0 adds checked countermodels (REFUTED) and clash certificates (INCONSISTENT) ([v0.5.0 release][leanrdf-rel]). One author, six releases in 22 days (v0.1.0 on 2026-10-30 to v0.5.0 on 2026-11-21), and no adoption yet (47 stars, no named users). It meets D8 criterion 3 only through a first-party measured result: the README reports W3C test-suite results such as SHACL Core 98/98, SPARQL 1.1 Query 257 evaluation tests passing and RDF 1.2 Semantics 16 of 20 run tests certified ([README][leanrdf]); these are the author's figures, not reproduced here. Added on owner request (2026-11-22), next to open-ontologies above, which also certifies derivations with Lean.

**[EvoOntology][evoontology]** (ruc-datalab; MIT, 539★, pushed 2026-09-29; [arXiv:2609.15779][evoontology-paper]) is a self-evolving Ontology Layer for data agents, installed as a Claude Code or Codex plugin. A builder constructs a typed semantic graph (Terms/Mappings/Constraints/**Evidence** node families) grounded against the workload; an evolution agent proposes bounded updates and will "publish a Candidate only when paired evaluation shows a reproducible improvement over its Parent," else retains the Parent — a named `ontology_v0` → `ontology_vN+1` lifecycle. The repo layout labels its own store "Deterministic core." Reported gains (BIRD, DDR-Bench, InsightBench, four-backbone subset) are the authors' own benchmark, so treat as self-reported pending independent replication.

`subject: ontology`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no data [README][evoontology] (single Claude Code/Codex session per ontology; no multi-agent concurrent-write semantics documented) | no [README][evoontology] (SQLite-backed local store; "read-only task replay" is local, not a network/cluster deployment) | partial [README][evoontology] (gated Candidate-vs-Parent evaluation on fixed data/agent/decoding settings, but the builder/evolution backbone LLM is demonstrably swappable — four backbones shown — not pinned, despite the repo layout labelling `evoontology/` "Deterministic core") | yes [README][evoontology] ("Continuous Self-Evolution" adapts Content/Schema/Tool layers without a rewrite; Claude Code + Codex plugins) | yes [README][evoontology] (named `ontology_v0`/`ontology_vN+1` versions; reject retains the prior Parent) | yes [README][evoontology] (dedicated Evidence node family; proposals verified against raw sources before commit) |

`scored 2026-09-30`

**[AWS context-ontology-accelerator][coa]** (Apache-2.0, 1,416★, pushed 2026-11-19, `gh api` read 2026-12-03; 885★ at the 2026-09-30 scoring; 1,557★, pushed 2026-12-23, release `v0.4.1` of 2026-12-18, read 2027-01-01) is a full semantic-context platform following a **Scan → Model → Serve** pipeline: ingest sources, induce an OWL 2 ontology (Bedrock Claude for concept extraction, Bedrock Cohere Embed v4 for grounding-ontology similarity, HermiT/ELK + OntoQA + OoPS! for three-tier validation), then serve it to agents via a Virtual Knowledge Graph (Ontop) over SPARQL and an MCP server. Access is namespace-isolated with RBAC: per-namespace roles (owner, maintainer, data-steward, data-analyst) plus cross-namespace `platform-admin`/`platform-viewer` roles — the clearest **Shared** evidence in this ontology set. It deploys as AWS CDK-provisioned microservices (control-plane, data-layer, ontology-engine, metric-service, vkg, mcp-server, context-manager), not a single local process. The repo is published as a **read-only mirror**: "We are not accepting pull requests at this time."

`subject: ontology`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| yes [README][coa] (namespace-isolated RBAC: owner/maintainer/data-steward/data-analyst plus cross-namespace platform-admin/platform-viewer roles) | yes [README][coa] (AWS CDK per-service stacks — control-plane, data-layer, ontology-engine, metric-service, vkg, mcp-server, context-manager — each independently deployed) | partial [ontology-engine README][coa-engine] (HermiT/ELK reasoners and OntoQA/OoPS! validation are deterministic; concept-extraction LLM "Amazon Bedrock Claude" has no pinned model ID) | yes [README][coa] (pluggable induction strategies; Athena federation connectors incl. a reference connector and Databricks) | no data [ontology-engine README][coa-engine] (a `proposals.py` review workflow gates changes, but no documented snapshot/diff/rollback of ontology state) | yes [ontology-engine README][coa-engine] (grounds against named foundational ontologies — Schema.org, Dublin Core, PROV-O, FOAF, FIBO — via three-tier formal validation reports) |

`scored 2026-09-30`

**[Utopia][utopia]** (DeepLethe; Apache-2.0, 7,972★, `gh api` 2026-09-30) is a single-binary (Rust + Postgres) "enterprise world model" that builds a **bitemporal knowledge graph** bottom-up from ingested documents rather than a hand-authored top-down ontology — its own README asks readers not to call it "an open-source take on Palantir," framing itself instead as "a different route to enterprise intelligence, built bottom up from knowledge governance to trustworthy decisions and simulation." A new knowledge base starts from one of five bundled vocabulary packs (schema.org, W3C Org, PROV-O, FOAF, IOF Core); a phrase is promoted to a relation only once it recurs across at least two documents, and every fact carries two clocks — `valid_from`/`valid_to` for when it held in the world, `recorded_at`/`invalidated_at` for when the system learned it — because corrections never overwrite, they supersede: "the change of mind is information" (verbatim from the project's own [`docs/decisions/README.md`][utopia-decisions] conventions). That `docs/decisions/` folder records real failures behind the design: decision [0012][utopia-0012] found 102 of 130 checkable facts written backwards under a naive domain/range check (schema.org's `employee(organization→person)` inverted to "Elon Musk employee Microsoft"), verdict "an empty predicate is honest silence; a reversed edge is a confident error." An MCP server exposes each knowledge base's read tools (facts-as-of-a-date, graph paths, "what changed last week") to Claude Desktop, Cursor and other clients with fine-grained permissions; anything an agent wants to record goes to a human review queue first.

Design lens — Lindenberg's *The Change of Mind Is Information* treats Utopia's bitemporal ledger as evidence that a four-week-old open-source project can already do "the knowledge half" of an ontology platform priced in the seven figures, provided it takes correction as seriously as its own decision records show — a reversed or superseded fact is never silently fixed in place, it is superseded and kept (Lindenberg, *The Change of Mind Is Information*, LinkedIn, 2026-09-05; `linkedin.com/pulse/change-mind-information-andré-lindenberg-uvcue`). That reframes **Versionable**/**Traceable** as properties a bottom-up ontology earns through its correction history, not just its schema.

`subject: ontology`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [README][utopia] (an MCP server "for every knowledge base" lets multiple agent clients — Claude Desktop, Cursor, Workbuddy — connect with fine-grained permissions, but writes funnel through one human review queue; no multi-writer concurrency documented) | no [README][utopia] ("One Rust binary and one Postgres... nothing else to run" — single-node deployment, no cluster/replica documented) | partial [README][utopia] · [decisions/README.md][utopia-decisions] (a term must recur in ≥2 documents before promotion to a relation — a deterministic gate — but the underlying LLM extraction itself is not pinned/seeded) | yes [README][utopia] (five swappable vocabulary packs at knowledge-base creation; ontology axioms are user-editable) | yes [decisions/README.md][utopia-decisions] ("a correction inserts a new row that supersedes the old one, because the change of mind is information"; every fact carries `valid_from`/`valid_to` + `recorded_at`/`invalidated_at`) | yes [README][utopia] · [decision 0012][utopia-0012] (Turtle/JSON-LD export with intervals; `docs/decisions/` records real extraction failures with verdicts, e.g. "102 of 130 checkable facts were written backwards") |

`scored 2026-09-30`

**[Helix Foundry][helix-foundry]** (Apache-2.0, 2,868★, created 2026-10-07, pushed 2026-12-31, latest release `local-0.1.15` of 2026-12-30; `gh api` read 2026-12-31) is, per its README, an open-source builder that connects databases, SaaS tools and documents, has an "ontology agent" draft an ontology (types, links, rules and the source tables or documents behind each), and loads it into [HelixDB](../context-memory/helixdb-analysis.md#helix-foundry) as one graph with Explorer and "Analyst" question-answering that cites sources (documented, README read 2026-12-22). Agents can also use the graph through a Helix MCP server, and in multi-user deployments an agent key carries its own source grants (documented, not tested). It runs hosted at foundry.helix-db.com or locally with Docker Compose, with Claude, OpenAI, Azure OpenAI, Amazon Bedrock, Cohere, Ollama, LM Studio or an OpenAI-compatible provider. Values that documents disagree on wait for human review before loading (README, vendor claim; not tested). The README and `local/README.md` do not mention DuckDB, so the "HelixDB plus DuckDB" description a lead used is unverified here and left out. The local install is single-user with no sign-in, and its own security model says never to expose it. No scoring against the [agent substrate rubric][rubric] was done.

These five give the [agent substrate rubric][rubric] its first ontology-doc evidence for **Shared** and **Distributed**, both previously unscored here: `open-ontologies` and `Ontology Atlas` are `partial` on both, `AWS context-ontology-accelerator` is `yes` on both, `EvoOntology` stays `no data`/`no` — a single-session plugin with no shared-store or multi-machine claim — and `Utopia` is `partial`/`no` (one shared knowledge base behind an MCP server, gated through a single human review queue; single-binary deployment, no cluster documented).

**[NVIDIA Auto Ontology][auto-ontology]** (Apache-2.0, 10.8k★ on 2026-11-09 and 11.8k★ on 2026-11-11, `gh api`; version 1.2.0 in `pyproject.toml` and the Helm chart on 2026-11-09; GitHub release v1.3.0 published 2026-11-24, 17,969★ on 2026-11-30; v1.5.0 released 2026-12-22, still the latest release, 21,144★, pushed 2026-12-29; read 2026-12-29, `gh api`; 21,227★ and v1.5.0 still the latest release on 2027-01-01) is the relational member of this wave (SQL-only as of 1.3.0). Its README sums it up as two stages: "it generates an ontology that people certify, and the agent answers questions from it." An ingestion service reads database schemas, profiles columns, extracts business terms table by table, infers joins and bridge tables, and suggests reusable SQL expressions from query history; terms, relationships and SQL attributes are stored "in Postgres with embeddings in pgvector". People then test, refine and certify that draft. At question time (as described for 1.2.0; see the 1.3.0 change below) a text-to-SQL agent retrieves certified terms, writes SQL, checks filter values and the query against the database, repairs it when a check fails, and returns the answer with its SQL; when the candidates can't support a query it says the question can't be answered. There is no RDF, OWL or SPARQL layer: the "graph" is the term/relationship graph shown in its UI. Agents reach it through a read-only MCP server, where "every call runs with that user's permissions", plus a CLI and REST API. Inference defaults to NVIDIA NIM models with an `nvapi-` key (1.4.0 made Claude Opus 5.5 the non-reasoning default for other or unset keys). An optional KumoRFM route for predictive questions, off by default behind a feature flag, sends the rows of the tables the agent's search found (up to 20 by default) to the endpoint you configure. Two cautions for release 1.5.0 from its [architecture doc][auto-ontology-arch]: the backend relies on the identity passed on by the web app, and the ingestion service "has no authentication of its own", so keep ports 3001 and 3002 on a private network. The main branch (unreleased on 2026-12-25) adds a shared `AUTH_SECRET`; its README says both services then reject requests that do not come from the web app, and still advises a private network. The README now welcomes contributions (read 2026-12-25).

Not rubric-scored: it is Ontology-subject and could not move the reference architecture's one open cell (Context·Reproducible).

Pointer, not a tool profile: for the KumoRFM route above, [NVIDIA Kumo Engine][kumo-engine] (Apache-2.0, 197★, `kumo-engine-v1.0.1` 2026-11-05; `gh api`, read 2026-11-24) is a separate open-source library, part of the NVIDIA Kumo family per its README, that trains predictive models on relational tables. It is not an agent tool or ontology layer: its README only adds an optional agent skill to help a coding agent write the workflow.

**[OntoBricks][ontobricks]** (`databrickslabs/ontobricks`; 505★, `v0.9.3` 2026-11-21, repo created 2026-04-07, `gh api`, read 2026-11-24) turns Unity Catalog tables into a knowledge graph through ontology design, mapping and SPARQL, executed as Spark SQL; each domain is published to agents over MCP, with the domain choosing which tools and datasets it exposes ([README][ontobricks]). Three constraints decide fit: it needs a Databricks workspace and deploys as a Databricks App (a documented local dev run still connects to a workspace; it reuses Databricks Unity Catalog, a SQL Warehouse and Databricks Lakebase, with Neo4j as an optional graph backend); its `LICENSE.txt` is the "Databricks License", which limits use to connection with Databricks Services, so it is source-available, not OSI-open, despite the Labs repo being public (GitHub reports NOASSERTION); and the README says Databricks Labs projects are exploration-only, AS-IS and without SLAs. Domain versions go through a draft, review and published lifecycle. Not rubric-scored, and unrelated to Genie Ontology (see [Databricks Genie analysis](../agents/databricks-genie-analysis.md)).

**[OpenBKN BKN Foundry][bkn-foundry]** (`openbkn-ai/bkn-foundry`; 2,948★, created 2026-05-26, latest GitHub release `v0.2.2` of 2026-12-03 while the `VERSION` file reads 0.3.1; `gh api`, read 2027-01-01) describes itself as the ontology back end of OpenBKN: it turns business semantics modelled as an ontology into runtime services for data, logic, actions, security governance and observability. Its modules include the BKN Engine, a Context Loader, VEGA data virtualisation and an Exec Factory; the built-in BKN Agent uses the engine over MCP ([README][bkn-foundry]). Not rubric-scored.

- **Licence: source-available, not open source.** The [licensing overview][bkn-foundry-license] assigns a licence per file. Files taken from the upstream kweaver-ai/kweaver-core project stay Apache-2.0, including OpenBKN's changes to them; files OpenBKN added are under the [OpenBKN License][bkn-foundry-license-obkn], a modified Apache-2.0 with additional conditions. Without written permission from OpenBKN, those conditions forbid running a shared or multi-tenant service for separate customers or offering the modules as a hosted platform (§1c), and commercial entitlements need a commercial subscription (§1b). GitHub reports the licence as NOASSERTION, and the upstream repository the overview names returned 404 (`gh api`, read 2027-01-01).
- **Editions.** Community, Professional and Enterprise. Ontology building (BKN Project), evaluation (BKN Eval) and the Exec Factory that publishes APIs, MCP tools and skills need Professional, as do external MCP servers and skills for the built-in agent; BKN Workshop needs Enterprise. VEGA, BKN Safe and BKN Trace are in Community, with extras in the paid tiers ([README][bkn-foundry]).
- **Evidence is the vendor's own.** The README's benchmark (145 HR questions over 118 PDFs, DeepSeek V3.2 and the same data on every platform) reports 99.31% accuracy (144/145) against 96.55% for Dify and 86.90% for BiSheng and RAGFlow, at an average 43.69 s and 21.36K tokens per answer against 19.52 s and 4.98K for BiSheng. It labels the tested build v0.3.0, a version with no GitHub release on 2027-01-01. Not checked independently here.

**TrustGraph** (Apache-2.0; RDF/OWL ontology-guided extraction, SHACL per-node query policies, PROV-O lineage, MCP server) is profiled in [agent-frameworks-infrastructure-landscape.md](../frameworks/agent-frameworks-infrastructure-landscape.md#agent-native-graph--hybrid-rag-platforms) as a vendor-described ontology runtime, not restated here.

**Semantica's decision-graph audit trail** is a candidate for this same "ontology as MCP surface" pattern; its full profile (decision-as-graph-node, PROV-O lineage, bi-temporal facts, point-in-time snapshots) lives elsewhere in this corpus and is not restated here: [agent-frameworks-infrastructure-landscape.md § Agent-native graph & hybrid RAG platforms][semantica-frameworks] (RAG = Retrieval-Augmented Generation). Two facts add to that profile. Timing matters here: [EU AI Act Article 12][ai-act-12] requires high-risk systems to "technically allow for the automatic recording of events (logs) over the lifetime of the system," and the currently amended Act sets that deadline at 2027-12-02 for Annex III systems (2028-08-02 for Annex I) — later than the original date Lindenberg's issue cites, which this entry could not independently re-verify against a primary pre-amendment source. Semantica's own [CHANGELOG][semantica-changelog] is harder evidence than the audit-trail pitch itself: v0.6.7 (2026-08-28) fixed `get_causal_chain()` silently returning an empty chain whenever a causal edge used the analyzer's present-tense vocabulary (`causes`/`influences`/`precedes`) rather than the canonical uppercase form — "silent, and in the dangerous direction for a compliance trace," in the project's own words — fixed a `SHACLGenerator` that produced shapes matching no data so `pySHACL` reported `conforms: True` on plainly violating input, and fixed every RDF export path except JSON-LD silently dropping an entity's source document, page, extractor and reviewer.

**1.3.0 replaced the pipeline with one ReAct loop** (release v1.3.0, 2026-11-24, read 2026-11-30). Pull request #488, merged 2026-11-16, swaps the LangGraph text-to-SQL implementation (intent classifier, separate information agent, SQL validator and repair loop) for a single ReAct agent; the PR shows 7,255 additions and 22,601 deletions across 133 files (`gh api`, read 2026-11-30). The model calls tools until it submits: `retrieve` (searches the semantic layer), `run_sql` (checks a read-only `SELECT` for unknown tables and columns, then runs it), `submit`, and optional `grep` and `predict` (KumoRFM). Defaults are 24 tool calls and 10 SQL runs per question, tunable by environment variable. Vendor claim: on BEAVER with Claude Opus 5.5, up to 20% higher accuracy, 4x lower token use, 82% of tokens from cache and 2x fewer model calls; the notes also say it ranked first on BEAVER and on BIRD-Interact-A and -C when they were prepared (all from the release notes, read 2026-11-30). The release gives no absolute scores or baseline, and does not say whether "20%" is relative or percentage points, so the figures are not comparable with other systems; [auto-ontology-eval][auto-ontology-eval] is the project's own harness for scoring your questions with and without the layer. The release also notes that "some earlier automatic SQL validation and repair behaviors are no longer available." [Lindenberg's 2026-11-28 newsletter][lindenberg-semantic-ontology] reads the change as the project keeping the layer that defines business terms and dropping the fixed pipeline around it; that framing, and his reading of the code below, are a single practitioner source.

**1.4.0 and 1.5.0** (release notes, read 2026-12-25; vendor's account, not tested). [1.4.0][auto-ontology-140] (2026-12-09) added answers from ingested conversation transcripts (off by default), a BigQuery connector, checks for inflated aggregates and empty results (both on by default) and validation of inferred foreign keys against stored values. [1.5.0][auto-ontology-150] (2026-12-22) added Oracle and Microsoft Fabric connectors, marks joins that the data does not back, and, as a breaking change, makes the frontend and pgAdmin Helm Services `ClusterIP` by default.

Design lens (practitioner view, not verified against the repo here) — the same newsletter, citing Jessica Talisman's six-stage ontology pipeline (vocabulary, metadata, taxonomy, thesaurus, ontology, knowledge graph; [her post][talisman-pipeline], not fetched here), places Auto Ontology around the first two stages and calls its output a lookup layer, not a reasoning ontology, since the repo has no class hierarchy, RDF or reasoner (consistent with the README summary above). Lindenberg offers three questions to put to anything sold as an ontology: what format does it export (he reports YAML, no OWL or Turtle), does human review change what the agent answers (he reports that certification flags are not read by retrieval), and does it read the definitions you already wrote (he reports no table or column comments from the Postgres, Snowflake and MySQL connectors). The questions are a reasonable buyer checklist; his answers for Auto Ontology are his code reading and were not re-checked here.

Design lens — Lindenberg's *The Join Nobody Approved* argues that a wrong join is valid SQL that runs and returns believable numbers, so a join check is only as good as the keys behind it (LinkedIn, 2026-11-01; practitioner framing, single source). His proposed order is measure, declare, then gate: for each inferred or drafted link, count how many child rows find a parent (a left join with `count(*)` against `count()` of the parent id) and confirm the parent key is unique (`count(*) = count(DISTINCT id)`), because a low match rate means the link is wrong and a non-unique parent makes sums inflate; where a key holds, declare it in PostgreSQL as a foreign key added `NOT VALID` and then validated, so the database proves it once. The `NOT VALID` / `VALIDATE CONSTRAINT` mechanism is documented in the [PostgreSQL `ALTER TABLE` reference][pg-altertable] (read 2026-11-23); the two queries are plain SQL, and the match-rate and uniqueness framing is his. He ties this to [NVIDIA Auto Ontology](#agent-native-ontology-tools-2026-mcp-wave), which takes a declared foreign key directly and otherwise infers edges; his claims about its join-path check being off by default were not verified against the repo here and are omitted.

Design lens — Lindenberg's *Audit the Auditor* treats a CHANGELOG, not a README pitch, as the real evidence a decision-audit-trail tool is used in earnest: "an audit trail does not fail by crashing; it fails by giving a reassuring answer" (Lindenberg, *Audit the Auditor*, LinkedIn, 2026-08-29; `linkedin.com/pulse/audit-auditor-andré-lindenberg-odvfe`).

## The Agent-Native Layer

The generic layers above solve the *plumbing* — governed APIs an agent can query. But an agent hitting a raw semantic API still re-derives business meaning on every call (and can still get it wrong). Two efforts go further, and are analyzed in depth elsewhere in this repo:

- **[Databricks Genie Ontology](../agents/databricks-genie-analysis.md#genie-ontology)** — a persistent, authority-ranked context graph (metric definitions, joins, synonyms, business logic) built from query history + workplace apps, **MCP-exposed** so external agents consume the same verified context instead of re-deriving it per query.
- **[Open Knowledge Format](../knowledge-management/open-knowledge-format-analysis.md)** — a vendor-neutral, Apache-2.0 spec (Google Cloud, v0.2) for portable "knowledge bundles" (markdown + YAML) with AI agents as first-class consumers — the platform-independent interchange format for that curated context.

Together they mark the shift from "query the catalog at runtime" to "pre-loaded, verified business context the agent can trust." [NVIDIA Auto Ontology](#agent-native-ontology-tools-2026-mcp-wave) is an open-source, self-hosted take on the same idea: an LLM-drafted, human-certified business ontology over relational sources, built partly from query history and exposed over MCP.

A complementary research direction formalizes *why* this grounding improves reliability: **[Symbolic Separation][symbolic-separation]** (Davletiyarov, Khan & Bartolini, arXiv:2609.17107, submitted 2026-09-15) lets a deep agent reason freely in natural language but restricts it to *act* on data only through an ontology-constrained Virtual Knowledge Graph with deterministic pre-execution validation — turning a multi-step question into one validated graph traversal instead of LLM-inferred joins. Instantiated as the "Neurosymbolic Deep Analyst" and evaluated on 49.9 TB of supercomputer telemetry against a rigid workflow and a non-symbolic ablation, it raised end-to-end task success from 43% to 86%, eliminated silent data-integrity errors no syntactic check catches, and cut token cost 2.4x — evidence for the agent-native layer's premise from the opposite direction: an *unconstrained* agent over raw telemetry fails multi-step composition, a *symbolically separated* one succeeds.

### Research papers: ontologies, knowledge graphs and graph retrieval (read 2027-01-01)

2026 papers on building, checking and using ontologies and knowledge graphs with LLMs, each read at
arXiv (abstract, and the latest HTML or PDF for figures; the date is v1's). Affiliations are from the paper; the code licence is
from the repository's LICENSE file (`gh api`, read 2027-01-01). More results comparing GraphRAG with vector
RAG are in [agent-frameworks § 2026 full-text results][fw-graphrag-2026].

| Paper (v1) | Setup | Result | Code |
|---|---|---|---|
| [Higher-order knowledge representations for agentic scientific reasoning][p-hypergraph] (MIT, 2026-01-08) | Hypergraph built from about 1,100 papers on biocomposite scaffolds | 161,172 nodes and 320,201 hyperedges | [Apache-2.0][p-hypergraph-code] |
| [SALT-KG][p-saltkg] (SAP, 2026-01-12) | Benchmark: prediction on enterprise tables with a metadata knowledge graph | Metadata gives modest gains: best average ΔMRR +0.03, single cells from −0.31 to +0.08 (Table 1) | [CC BY-NC-SA 4.0][p-saltkg-code] |
| [Temp-R1][p-tempr1] (Zhejiang University, Ant Group, 2026-01-26) | Temporal KG question answering agent trained with RL | MultiTQ multiple questions: 0.550 vs 0.459 for the best baseline (MemoTime), the abstract's 19.8% (a relative gain); behind PoK on single questions (0.888 vs 0.929) (Table 3) | [MIT][p-tempr1-code] |
| [WildGraphBench][p-wildgraph] (USTC, Metastone, 2026-02-02) | GraphRAG on wild-source corpora; the abstract says 1,100 questions, Table 1 totals 1,197 | Multi-fact: Microsoft GraphRAG (global) 47.64 vs naive RAG 35.08; summary questions: naive RAG has the best recall and F1 (15.84 vs 13.78) (Table 2) | [Apache-2.0][p-wildgraph-code] |
| [Benchmarking LLMs for KG validation][p-kgval] (Aalto, Padua; EDBT 2026; 2026-02-11) | LLMs judging knowledge graph facts, with and without retrieval | "not sufficiently stable and reliable" for real KG validation (abstract) | [MIT][p-kgval-code] |
| [Core-based hierarchies for efficient GraphRAG][p-core] (Buffalo; KDD 2026; 2026-03-05) | k-core hierarchies in place of Leiden communities | Theorem 1: on sparse graphs, modularity has exponentially many near-optimal partitions; the abstract reports reduced token use, without a figure there | [Zenodo][p-core-data], CC BY 4.0 (linked from v2) |
| [Better Later Than Sooner][p-oakmend] (Edinburgh, Samsung AI, 2026-05-27) | Ontology-grounded correction after extraction, not during it | Ontology consistency up to 98.4% for triples and 96.8% for qualifiers, where Wikontic reaches 99.0 for triples and reports no qualifier figure; token cost 59% to 79% of Wikontic's (computed from Table 1) | [MIT][p-oakmend-code] |
| [FITTER][p-fitter] (Stuttgart, SAP, Southampton; ISWC 2026 per arXiv; 2026-08-11) | Cross-domain inference on temporal KGs with no vocabulary of their own | Results not checked here | repository, no LICENSE file |
| [APOLO][p-apolo] (Bosch, Mannheim, Würzburg; ISWC 2026 Companion; 2026-09-28) | Automatic prompt optimisation (GEPA) for ontology learning | DOID axiom precision 0.569 to 0.838 for the Qwen3.5-27B autoregressive learner with GEPA (Table 1) | none linked in the HTML; not searched further |
| [Same Context, Different Agents][p-samecontext] (USC, Oracle AI, UPenn, 2026-10-14) | Semantic layer, multi-agent orchestration and memory compaction switched on and off; 7 models, 5 benchmarks, 1,514 tasks | Orchestration costs careful models 5 points (abstract) and gives models that answer before looking 23 points at four times the cost (introduction) | none linked in the pages read |
| [Prospector][p-prospector] (MIT, 2026-10-27) | A 4B graph traversal policy using three tools (find, expand, connect) on 195 held-out items | 0.839 ± 0.015 in one greedy pass vs 0.877 for gpt-6-astra and 0.846 for claude-opus-5.5; 0.913 with sampling and verifier selection (PDF) | none linked in the abstract |
| [OGDA][p-ogda] (HKUST, HKBU, 2026-11-09) | Ontology-grounded data agents over heterogeneous data lakes | Up to 10.82 points over the strongest baseline (KramaBench, DeepSeek-V4.1-Flash, against Reflexion) | repository, no LICENSE file |
| [SPARQL-planned single-hop traversal][p-sparqlhop] (Amazon, 2026-11-24) | Multi-hop question answering over a live KG | Executing the generated SPARQL instead of parsing it costs up to 11.4 EM (2Wiki; 0.3 on HotpotQA, 2.5 on MuSiQue) | none linked in the pages read |
| [OntologyBench][p-ontobench] (HKUST, HKBU, 2026-12-07) | How agents build, use and refine ontologies for enterprise data | Gold ontologies raise every solver by 8.2 to 13.2 points; built ontologies reach at most 0.59 (0.64 judged subjectively) with no statistically significant downstream gain; general coding agents beat the dedicated builders OGDA and Auto Ontology in every configuration | [LICENSE headed Apache 2.0, wording altered][p-ontobench-code] (GitHub shows NOASSERTION) |
| [GO-KGC][p-gokgc] (Amsterdam, VU Amsterdam, 2026-12-18) | Compact open LLMs, fine-tuned from Qwen3, for KG extraction from text | On multi-sentence documents, the 4-bit 8B model reaches 87.5 triple F1, 4.9 points above the best frontier model, Gemini 4 Neon (abstract) | [Apache-2.0][p-gokgc-code]; models and data CC BY-NC-SA 4.0 |

How to read it: OntologyBench comes from the group that built OGDA, one of the two builders it scores,
and it names no Auto Ontology version, so its result does not date [Auto Ontology](#agent-native-ontology-tools-2026-mcp-wave)
as profiled above. Its finding that gold ontologies help and built ones do not yet fits keeping a human review step
such as Auto Ontology's certify stage; the paper does not test that step. Two more papers from the same sweep,
arXiv:2601.13806 (knowledge-graph-assisted post-training for legal reasoning) and arXiv:2601.19447
(KG-CRAFT, fact-checking), were not checked at source here.

## Cross-References

- [databricks-genie-analysis.md](../agents/databricks-genie-analysis.md) — Genie One agentic data coworker + Genie Ontology (the agent-native semantic graph)
- [open-knowledge-format-analysis.md](../knowledge-management/open-knowledge-format-analysis.md) — OKF portable knowledge-bundle spec
- [agent-frameworks-infrastructure-landscape.md](../frameworks/agent-frameworks-infrastructure-landscape.md) — §7 RAG & retrieval infrastructure agents call as tools

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked with `gh api` on 2026-11-21 and 2026-11-22 (Ontolith and SLayer on 2026-12-03)).

| Name | Reason | Date | Link |
|---|---|---|---|
| Vault-LD | Markdown-vault-as-linked-data spec; 254 stars, below the adoption bar. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | [repo][vault-ld] |
| MQO-MCP (AtScale partner; a typed query grammar that checks every reference against a live catalog snapshot) | Criterion 3: 0 stars, no licence file, last push 2026-06-29 (`gh api` 2026-11-22); no standards body, named users or measured result found in the repo metadata. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [repo][atscale-mqo] |
| OaK (arXiv:2608.22974, "Toward Effective and Reliable LLM Agents via Dynamic Ontology") | Criterion 1: no usable artifact; arXiv HTML read 2026-11-22 shows no code link, and a GitHub search on 2026-10-06 found none (oaklib, the Ontology Access Kit, is an unrelated library that shares the name). Reassess: an official code release | 2026-11-22 | [paper][oak-paper] |
| SciToolAgent-Evo (arXiv:2607.28692) | Criterion 1: no usable artifact; arXiv HTML read 2026-11-22 shows no code link. A same-named repo, HICAI-ZJU/SciToolAgent (434 stars, MIT, last push 2025-08-26), is not stated to be this paper's code. Reassess: an official code release | 2026-11-22 | [paper][scitoolagent-paper] |
| Evo-DKD (arXiv:2507.21438) | Criterion 1: no usable artifact; arXiv HTML read 2026-11-22 shows no code link, and the authors say the dual decoder was only simulated with prompts. Reassess: an official code release | 2026-11-22 | [paper][evodkd-paper] |
| Ontolith (ontolith/ontolith; Python SDK for governed, bitemporal knowledge bases where agents propose and humans review, with an MCP interface in `src/ontolith/interfaces/mcp.py`) | Criterion 3: 14 stars (15 on 2026-12-08), far below the 1,000-star bar, Apache-2.0, v1.2.1 released 2026-11-09, created 2026-06-24 (`gh api` 2026-12-03); no named users or measured result found in the repo metadata. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-03 | [repo][ontolith] |
| SLayer (MotleyAI; embeddable semantic layer with expression queries and MCP/API use) | Criterion 3: 360 stars (366 on 2026-12-08), MIT, v2.2.0 released 2026-12-02 (`gh api` 2026-12-03); below the 1,000-star bar, no standards body or measured benefit read. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-03 | [repo][slayer] |
| ontology-driven-observability (FareedKhan-dev; third-party rebuild of [Netflix's design](#semantic-model-ontology-and-knowledge-graph-as-a-context-layer)) | Criterion 3: 106 stars, created and last pushed 2026-11-01; the README's measurements test Netflix's claims, not a benefit of this rebuild. Also not reusable: no `LICENSE` file, and the README says all rights are reserved (`gh api` and README 2026-12-29). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit, and a licence | 2026-12-29 | [repo][netflix-obs-rebuild] |
| Auto Ontology MCP (gogoymh) | Third-party port of NVIDIA Auto Ontology (the NVIDIA original stays above); 518 stars, below the adoption bar. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | [repo][auto-ontology-mcp] |

## Sources

| Source | Content |
|---|---|
| [Cube MCP server docs][cube] | Hosted MCP server, OAuth PKCE, connectors |
| [dbt MetricFlow][metricflow] | Metrics-layer engine; Open Semantic Interchange |
| [Malloy][malloy] | Semantic query language |
| [AtScale][atscale] | Proprietary semantic layer (homepage reachable 2026-11-22) |
| [OpenMetadata][openmetadata] | Catalog with official MCP module |
| [DataHub][datahub] · [MCP server][datahub-mcp] | Catalog with official MCP server |
| [Unity Catalog OSS][unity-catalog] | LF open catalog + `unitycatalog-ai` SDK |
| [Apache Atlas][atlas] | Hadoop-era governance framework |
| [Google Dataplex][dataplex] | GCP governance/metadata + Gemini |
| [RDF][rdf] · [RDFS][rdfs] · [OWL][owl] · [OWL 2 Primer][owl-primer] · [SKOS][skos] · [SPARQL][sparql] · [SHACL][shacl] · [JSON-LD 1.1][json-ld] · [YAML-LD (draft)][yaml-ld] | W3C Semantic Web standards — formal ontologies, query, validation; open- vs closed-world; connect/exclude/enhance vs LLM KGs |
| [Hogan et al., Knowledge Graphs (ACM Computing Surveys 2021)][kg-survey] | Knowledge-graph definition, quoted from the arXiv HTML text, read 2026-11-27 |
| [WHATWG HTML link types][html-rel] | `rel` link types (typed hyperlinks), read 2026-11-21 |
| [Neo4j graph concepts][neo4j-pg] | Property-graph model (vendor docs), read 2026-11-21 |
| [schema.org getting started][schema-org-gs] · [Google structured data intro][google-sd] | schema.org syntaxes (Microdata, RDFa, JSON-LD); Google's JSON-LD recommendation and `<script>` embedding (read 2026-11-09) |
| [Ontology Generation using LLMs (arXiv:2503.05388)][ontogenia-paper] · [Feng et al. (arXiv:2412.20942)][wikidata-kgc] · [Text2KGBench (arXiv:2308.02357)][text2kgbench] | LLM ontology drafting, ontology-grounded KG construction, ontology-conformance benchmark (abstract pages read 2026-11-19) |
| [Symbolic Separation (arXiv:2609.17107)][symbolic-separation] | Ontology-constrained Virtual Knowledge Graph + deterministic pre-execution validation for deep agents over operational telemetry |
| [QCon London talk transcript (InfoQ)][netflix-obs-talk] · [InfoQ report on the Netflix Tech Blog post][netflix-obs-infoq] · [QCon London 2026 session][netflix-obs-qcon] | Netflix engineers' own account: ontology stack, QuipuDB, enrichers, correlation, future work; InfoQ's report: QuipuDB storage, AutoRCA, human approval, remediation plans; talk abstract (read 2026-12-26) |
| [Helix Foundry README][helix-foundry] · [dbt semantic models docs source][dbt-sm] | Foundry's ontology agent, connectors, licence, agent keys and local security model (read 2026-12-22); dbt's semantic-model definition (read 2026-12-03) |
| [Ontology Atlas README][ontology-atlas] | MCP-native, git-versioned Markdown ontology; MIT license and star count verified 2026-09-30 |
| [open-ontologies README][open-ontologies] | Rust MCP server, Lean-4-certified ontology plan/apply/rollback; MIT license and star count verified 2026-09-30 |
| open-ontologies [v2.2.0][open-ontologies-220] and [v3.0.0][open-ontologies-300] release notes · [README][open-ontologies] | ohi.dev installs with hash check, locked-IRI and `serve-http` origin fixes, document `read`/`conflicts`, stars, push date, MIT `LICENSE` (read 2026-12-29) |
| [LeanRDF README][leanrdf] · [Check.lean][leanrdf-check] · [book: trust][leanrdf-trust] · [book: Elpi][leanrdf-elpi] · [v0.5.0 release][leanrdf-rel] | Lean 4 RDF/RDFS semantics, certificate checker and its soundness theorems, trusted base, "not derived" caveat, REFUTED/INCONSISTENT verdicts; licence files, stars and dates via the GitHub API, 2026-11-22 |
| [RDF 1.1 Semantics][rdf-semantics] · [RDF 1.1 Concepts § Triples][rdf-triples] · [Lean 4][lean4] · [Elpi][elpi] | Definitions of entailment and triple; what Lean 4 and Elpi are |
| [EvoOntology README][evoontology] · [arXiv:2609.15779][evoontology-paper] | Self-evolving ontology layer for data agents; MIT license and star count verified 2026-09-30 |
| [AWS context-ontology-accelerator README][coa] · [ontology-engine README][coa-engine] | Namespace-RBAC, AWS CDK-deployed semantic context platform; Apache-2.0 license and star count verified 2026-09-30 |
| [Utopia README][utopia] · [decisions/README.md][utopia-decisions] · [decision 0012][utopia-0012] | Bottom-up bitemporal ontology platform; Apache-2.0 license and star count verified 2026-09-30 (`gh api`) |
| [Semantica CHANGELOG][semantica-changelog] | v0.6.7 (2026-08-28) fixes verified against the changelog text: empty causal chain, SHACL false-conforms, dropped RDF provenance metadata |
| [EU AI Act Article 12 explainer][ai-act-12] | Record-keeping requirement text and the amended Annex III deadline (2027-12-02) |
| André Lindenberg — *The Change of Mind Is Information* (LinkedIn, 2026-09-05; `linkedin.com/pulse/change-mind-information-andré-lindenberg-uvcue`) | Design lens: bitemporal correction as the cheap starting point for an agent-facing ontology (LinkedIn — not link-checked) |
| [PostgreSQL ALTER TABLE][pg-altertable] | `ADD table_constraint [ NOT VALID ]` and `VALIDATE CONSTRAINT` syntax (read 2026-11-23) |
| André Lindenberg — *The Join Nobody Approved* (LinkedIn, 2026-11-01; `linkedin.com/pulse/join-nobody-approved-andré-lindenberg-9mylf`) | Design lens: measure join keys, declare, then gate; framing practitioner single-source (LinkedIn — not link-checked) |
| André Lindenberg — *Audit the Auditor* (LinkedIn, 2026-08-29; `linkedin.com/pulse/audit-auditor-andré-lindenberg-odvfe`) | Design lens: a tool's CHANGELOG, not its pitch, is the real evidence for an audit-trail claim (LinkedIn — not link-checked) |
| [NVIDIA Auto Ontology README][auto-ontology] | Two stages (generate and certify, then answer), Postgres + pgvector store, read-only MCP server, model defaults, KumoRFM route and feature flag, `AUTH_SECRET` on main; Apache-2.0 LICENSE, `pyproject.toml` 1.2.0; `gh api` 2026-11-09; README re-read 2026-12-25; README, release list and repo figures read 2026-12-29 |
| [Auto Ontology v1.3.0 release notes and PR #488][auto-ontology] | ReAct loop, tools, budgets, vendor benchmark figures, 7,255 additions and 22,601 deletions; `gh api` 2026-11-30 |
| Auto Ontology [1.4.0][auto-ontology-140] and [1.5.0][auto-ontology-150] release notes · [architecture doc][auto-ontology-arch] | New connectors, answer checks, conversation answers, join marking, Helm change; auth trust boundary; README contribution note (read 2026-12-25) |
| [Lindenberg, Semantic Layer or Ontology? (2026-11-28)][lindenberg-semantic-ontology] | Practitioner reading of 1.3.0 and three buyer questions; single source |
| [Talisman, The Ontology Pipeline][talisman-pipeline] | Cited via Lindenberg only; not fetched |
| [NVIDIA Kumo Engine README][kumo-engine] | Predictive-model library over relational tables, optional agent skill; Apache-2.0 LICENSE, stars and release read 2026-11-24 |
| [OntoBricks README][ontobricks] · [LICENSE.txt][ontobricks-license] | UC tables to knowledge graph, per-domain MCP publishing, Databricks App only; "Databricks License" read 2026-11-24 |
| [Agent substrate rubric][rubric] | Six-property scoring rubric applied to the five ontology tools above |
| [OpenBKN README][bkn-foundry] · [licensing overview][bkn-foundry-license] · [OpenBKN License][bkn-foundry-license-obkn] | Four-element business network, editions, vendor benchmark; per-file Apache-2.0 / OpenBKN License split and hosted-service limits, read 2027-01-01 |
| The 15 papers in [§ Research papers](#research-papers-ontologies-knowledge-graphs-and-graph-retrieval-read-2027-01-01) | arXiv abstracts, HTML and one PDF; code repositories' LICENSE files via `gh api`, read 2027-01-01 |

[pg-altertable]: https://www.postgresql.org/docs/current/sql-altertable.html
[netflix-obs-talk]: https://www.infoq.com/presentations/netflix-observability-aiops-ontology-scale/
[netflix-obs-infoq]: https://www.infoq.com/news/2026/11/netflix-ai-driven-observability/
[netflix-obs-qcon]: https://qconlondon.com/presentation/mar2026/ontology-driven-observability-building-e2e-knowledge-graph-netflix-scale
[netflix-obs-rebuild]: https://github.com/FareedKhan-dev/ontology-driven-observability
[auto-ontology-140]: https://github.com/NVIDIA/auto-ontology/releases/tag/v1.4.0
[auto-ontology-150]: https://github.com/NVIDIA/auto-ontology/releases/tag/v1.5.0
[auto-ontology-arch]: https://github.com/NVIDIA/auto-ontology/blob/main/docs/architecture.md
[cube]: https://docs.cube.dev/docs/integrations/mcp-server
[metricflow]: https://github.com/dbt-labs/metricflow
[malloy]: https://github.com/malloydata/malloy
[openmetadata]: https://github.com/open-metadata/OpenMetadata
[datahub]: https://github.com/datahub-project/datahub
[datahub-mcp]: https://github.com/acryldata/mcp-server-datahub
[unity-catalog]: https://github.com/unitycatalog/unitycatalog
[atlas]: https://github.com/apache/atlas
[atscale]: https://www.atscale.com
[dataplex]: https://cloud.google.com/dataplex
[rdf]: https://www.w3.org/TR/rdf11-concepts/
[rdfs]: https://www.w3.org/TR/rdf-schema/
[owl]: https://www.w3.org/TR/owl2-overview/
[owl-primer]: https://www.w3.org/TR/owl2-primer/
[skos]: https://www.w3.org/TR/skos-reference/
[kg-survey]: https://arxiv.org/abs/2003.02320
[html-rel]: https://html.spec.whatwg.org/multipage/links.html#linkTypes
[neo4j-pg]: https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/
[sparql]: https://www.w3.org/TR/sparql11-overview/
[shacl]: https://www.w3.org/TR/shacl/
[json-ld]: https://www.w3.org/TR/json-ld11/
[yaml-ld]: https://www.w3.org/TR/yaml-ld/
[schema-org-gs]: https://schema.org/docs/gs.html
[google-sd]: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
[vault-ld]: https://github.com/The-Knowledge-Graph-Guys/vault-ld
[atscale-mqo]: https://github.com/joeyen-atscale/mqo-mcp
[oak-paper]: https://arxiv.org/abs/2608.22974
[scitoolagent-paper]: https://arxiv.org/abs/2607.28692
[evodkd-paper]: https://arxiv.org/abs/2507.21438
[symbolic-separation]: https://arxiv.org/abs/2609.17107
[ontology-atlas]: https://github.com/wlsdks/ontology-atlas
[open-ontologies]: https://github.com/fabio-rovai/open-ontologies
[open-ontologies-220]: https://github.com/fabio-rovai/open-ontologies/releases/tag/v2.2.0
[open-ontologies-300]: https://github.com/fabio-rovai/open-ontologies/releases/tag/v3.0.0
[leanrdf]: https://github.com/Volland/rdf-lean
[leanrdf-site]: https://volland.github.io/rdf-lean/
[leanrdf-check]: https://github.com/Volland/rdf-lean/blob/main/LeanRDF/Cert/Check.lean
[leanrdf-trust]: https://github.com/Volland/rdf-lean/blob/main/site/content/book/trust.md
[leanrdf-elpi]: https://github.com/Volland/rdf-lean/blob/main/site/content/book/elpi.md
[leanrdf-rel]: https://github.com/Volland/rdf-lean/releases/tag/v0.5.0
[rdf-semantics]: https://www.w3.org/TR/rdf11-semantics/
[rdf-triples]: https://www.w3.org/TR/rdf11-concepts/#section-triples
[lean4]: https://github.com/leanprover/lean4
[elpi]: https://github.com/LPCIC/elpi
[evoontology]: https://github.com/ruc-datalab/EvoOntology
[evoontology-paper]: https://arxiv.org/abs/2609.15779
[coa]: https://github.com/aws/context-ontology-accelerator
[helix-foundry]: https://github.com/HelixDB/helix-foundry
[dbt-sm]: https://github.com/dbt-labs/docs.getdbt.com/blob/current/website/docs/docs/build/semantic-models.md
[ontolith]: https://github.com/ontolith/ontolith
[slayer]: https://github.com/MotleyAI/slayer
[coa-engine]: https://github.com/aws/context-ontology-accelerator/tree/main/packages/ontology-engine
[utopia]: https://github.com/deeplethe/utopia
[utopia-decisions]: https://github.com/deeplethe/utopia/blob/dev/docs/decisions/README.md
[utopia-0012]: https://github.com/deeplethe/utopia/blob/dev/docs/decisions/0012-the-ontology-is-a-contract-not-a-suggestion.md
[semantica-frameworks]: ../frameworks/agent-frameworks-infrastructure-landscape.md#agent-native-graph--hybrid-rag-platforms
[semantica-changelog]: https://github.com/semantica-agi/semantica/blob/main/CHANGELOG.md
[ai-act-12]: https://artificialintelligenceact.eu/article/12/
[rubric]: ../../sdlc-lcm/agent-substrate-rubric.md
[auto-ontology]: https://github.com/NVIDIA/auto-ontology
[auto-ontology-eval]: https://github.com/NVIDIA/auto-ontology-eval
[lindenberg-semantic-ontology]: https://www.linkedin.com/pulse/semantic-layer-ontology-what-survived-nvidias-cut-andr%C3%A9-lindenberg-1ihle
[talisman-pipeline]: https://jessicatalisman.substack.com/p/the-ontology-pipeline-refreshed
[kumo-engine]: https://github.com/NVIDIA/kumo-engine
[ontobricks]: https://github.com/databrickslabs/ontobricks
[ontobricks-license]: https://github.com/databrickslabs/ontobricks/blob/master/LICENSE.txt
[auto-ontology-mcp]: https://github.com/gogoymh/auto-ontology-mcp
[ontogenia-paper]: https://arxiv.org/abs/2503.05388
[wikidata-kgc]: https://arxiv.org/abs/2412.20942
[text2kgbench]: https://arxiv.org/abs/2308.02357
[fw-kg-construction]: ../frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-vs-vector-rag-and-kg-construction-evidence
[bkn-foundry]: https://github.com/openbkn-ai/bkn-foundry
[bkn-foundry-license]: https://github.com/openbkn-ai/bkn-foundry/blob/main/LICENSE
[bkn-foundry-license-obkn]: https://github.com/openbkn-ai/bkn-foundry/blob/main/LICENSE-OPENBKN.txt
[fw-graphrag-2026]: ../frameworks/agent-frameworks-infrastructure-landscape.md#2026-full-text-results
[p-hypergraph]: https://arxiv.org/abs/2601.04878
[p-hypergraph-code]: https://github.com/lamm-mit/HyperGraphReasoning
[p-saltkg]: https://arxiv.org/abs/2601.07638
[p-saltkg-code]: https://github.com/SAP-samples/salt-kg
[p-tempr1]: https://arxiv.org/abs/2601.18296
[p-tempr1-code]: https://github.com/zjukg/Temp-R1
[p-wildgraph]: https://arxiv.org/abs/2602.02053
[p-wildgraph-code]: https://github.com/BstWPY/WildGraphBench
[p-kgval]: https://arxiv.org/abs/2602.10748
[p-kgval-code]: https://github.com/FactCheck-AI/FactCheck
[p-core]: https://arxiv.org/abs/2603.05207
[p-core-data]: https://doi.org/10.5281/zenodo.20500254
[p-oakmend]: https://arxiv.org/abs/2605.29168
[p-oakmend-code]: https://github.com/corneliocristina/OAK_MEND
[p-fitter]: https://arxiv.org/abs/2608.10668
[p-apolo]: https://arxiv.org/abs/2609.34540
[p-samecontext]: https://arxiv.org/abs/2610.20959
[p-prospector]: https://arxiv.org/abs/2610.37121
[p-ogda]: https://arxiv.org/abs/2611.12114
[p-sparqlhop]: https://arxiv.org/abs/2611.31771
[p-ontobench]: https://arxiv.org/abs/2612.10226
[p-ontobench-code]: https://github.com/HKUST-KnowComp/OntologyBench
[p-gokgc]: https://arxiv.org/abs/2612.31092
[p-gokgc-code]: https://github.com/FinaPolat/GO-KGC
