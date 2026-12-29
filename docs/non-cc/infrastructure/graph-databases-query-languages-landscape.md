---
title: Graph Databases & Query Languages — Agent Landscape
source: https://opencypher.org/
purpose: Dated tables of graph query languages, agent-relevant graph databases, text-to-query evidence, graph MCP servers, graph libraries and geospatial graph tools, linking the per-tool analyses.
created: 2026-11-19
updated: 2026-12-29
status: assess
---

**Abbreviations:** RDF = Resource Description Framework; SKOS = Simple Knowledge Organization System; OWL = Web Ontology Language; SHACL = Shapes Constraint Language (all W3C); JSON-LD = the W3C JSON format for Linked Data; SPARQL = the W3C query language for RDF; GQL = the ISO graph query language (ISO/IEC 39075); IRI = a global web identifier, like a URL.

## Why This Doc

An agent that reads or writes a graph needs two things: a database it can reach and a query language it
(or a generator in front of it) can write correctly. This page is the index for both. It is deliberately
thin: per-tool depth lives in the analyses linked below, and knowledge-graph construction, GraphRAG
evidence and ontologies are out of scope here (see the
[GraphRAG and KG construction evidence](../frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-vs-vector-rag-and-kg-construction-evidence)
and [ontology generation](semantic-layers-data-catalog-landscape.md#ontology-generation-and-ontology-constrained-extraction) subsections). Companion pages: [Agentic Database Access][adb] (the SQL
side: Model Context Protocol (MCP) servers, text-to-SQL, write safety) and [Semantic Layers & Data Catalogs][sem] (RDF, OWL and
SPARQL as a standards stack; [Choosing a Structure][sem-choose] says when a KB needs a taxonomy, ontology or graph at all).

Evidence labels: **documented** (first-party docs or README), **shipped** (a release or repo state
observed), **vendor claim** / **authors' claim** (a number from the project's own abstract or README,
not independently reproduced).

## Property Graph vs RDF

Two data models sit under the query languages below; the choice decides which language and tooling apply.

| | Property graph | RDF graph |
|---|---|---|
| Unit | Nodes and directed relationships; each relationship has one type; nodes and relationships carry key-value properties; nodes carry zero to many labels ([Neo4j concepts][neo4j-pg], read 2026-11-21) | Triples of subject, predicate and object; the predicate is an IRI (a global web identifier, like a URL; the predicate "denotes a property", a binary relation); "an RDF graph is a set of RDF triples" ([RDF 1.1 Concepts][rdf11], Recommendation, 2014-02-25) |
| Data on an edge | Native properties | Only indirectly in RDF 1.1 (reification or named graphs; inference); RDF 1.2 ([Candidate Recommendation Draft, 2026-11-16][rdf12]) adds triple terms, a triple usable as the object of another |
| Identity of terms (inference) | Local names and labels | Global IRIs, so vocabularies (SKOS, OWL, schema.org) are shareable across datasets |
| Query languages | Cypher/openCypher, GQL, Gremlin | SPARQL |
| Governance (inference) | GQL: ISO/IEC; Gremlin: Apache TinkerPop (a project, not a standard) | W3C (1.1 Recommendations; 1.2 drafts) |

Evidence level: the Unit and Data-on-an-edge rows are documented in the linked sources (the RDF 1.1 workaround is inference); Identity, Query languages and Governance rows are inference or restate the Query Languages table. Which model fits an agent KB is a judgement (inference): RDF when shared vocabularies, SHACL validation or OWL inference matter; property graph when the job is application data and traversal. What SKOS, OWL and knowledge graphs are, and when a corpus needs them, is defined once in [Choosing a Structure][sem-choose]; typed edges are the common idea in both models.

## Query Languages

| Language | Owner / standard | Status on 2026-11-21 | Evidence |
|---|---|---|---|
| Cypher / [openCypher][opencypher] | Cypher was developed by Neo4j, which holds the trademarks; openCypher is the open specification effort | Re-read 2026-11-21, unchanged: the openCypher site says the language is evolving toward ISO GQL and adds GQL features incrementally, aiming at conformance over time | documented |
| [GQL][gqlsite] (ISO/IEC 39075) | ISO/IEC JTC 1 SC 32 WG 3 | Published in April 2024 as ISO/IEC 39075:2024; the standards site (re-read 2026-11-21) lists no later edition or amendment, its newest entry being the April 2024 publication. A news entry dated 2024-04-17 on the GQL standards site announces it as officially published and sold through the ISO web store; the openCypher site gives 2024-04-11. BigQuery's data agents can run GQL (see [Data Platforms][dp]). The exact day and any later corrigendum are **unverified** (iso.org returned HTTP 403) | documented (published); day unverified |
| [SPARQL][sparql11] | W3C | SPARQL 1.1 Query is a W3C Recommendation dated 2013-03-21. A [SPARQL 1.2 Query][sparql12] document is a W3C Working Draft dated 2026-11-19 (re-read 2026-11-21) on the Recommendation track | documented |
| Gremlin ([Apache TinkerPop][tinkerpop]) | Apache Software Foundation | The project site (re-read 2026-11-21) shows TinkerPop 3.8.2, released 2026-09-01 and does not mention 4.0; the repo's tag list also shows core tags `4.0.0-beta.1` to `4.0.0-beta.3` (and Go-driver `gremlin-go/v4.0.0-beta.*` tags), so 4.0 is in beta | documented (site); shipped (tags) |
| Datalog | A family of recursive logic query languages, not one standard (no governing body checked here) | Used by embedded stores such as Minigraf; see [Minigraf][minigraf] | documented (per that analysis) |

What this means for agents: Cypher/openCypher is supported by most databases listed below (Neo4j,
Memgraph, FalkorDB, Kuzu, Neptune), GQL is the ISO direction it is
converging on, SPARQL belongs to the RDF world, and Gremlin is a traversal language embedded in host
languages.

## Higher-order and layered relationships

An n-ary fact is one relation among three or more things (a purchase: buyer, seller, item). The hyperedge wording and the hypergraph retrieval and memory evidence live in the [frameworks doc][fw-hyper]; this section covers how stores can hold such facts. Evidence labels: **documented** (first-party page read) and **inference** (our reading).

| Model | How an n-ary fact is stored | How it is queried | Source |
|---|---|---|---|
| Hypergraph | One hyperedge joins any number of nodes | Library or store specific; see Libraries below | [frameworks doc][fw-hyper] |
| Property graph | Intermediate "event" node linked to each participant, or properties on a binary edge (inference: the event node is the only way to join 3+ things; properties cover extra data on a pair) | Ordinary traversals through the event node in Cypher, GQL or Gremlin (inference; the query languages are not documented for this on the cited page) | [Neo4j concepts][neo4j-pg] (relationships are binary, carry properties) |
| RDF 1.1 | The W3C note's patterns introduce a new class for the relation, whose instance links to each participant; the note says its patterns do not use RDF reification | SPARQL, as plain triples | [N-ary relations note][nary] (Working Group Note, 2006-04-12) |
| RDF 1.2 triple terms | A triple used as the object of another triple (documented); our reading is that this lets data be attached to a statement about a pair, not that it is a native 3+-way relation (inference) | SPARQL 1.2 is the matching query draft; its triple-term syntax was not read here | [RDF 1.2 Concepts][rdf12], [§ Property Graph vs RDF](#property-graph-vs-rdf) |
| Named graphs | A group of triples gets a name (an IRI or blank node), so a fact bundle can be described as a unit | SPARQL dataset queries | [RDF 1.1 Concepts][rdf11] |
| TypeDB | A relation type declares one or more named roles; entities or relations play them, so a 3-role relation is native | TypeQL | [TypeDB docs][typedb-docs] (MPL-2.0 `LICENSE`; its docs navigation labels it a "hypergraph database", a vendor label) |

**Multilayer and multiplex graphs.** One node set with several kinds of relationship, or layers that can also change in time, is the subject of the survey by Kivelä et al. ([Multilayer networks][kivela], J. Complex Networks 2014): its abstract describes systems with "multiple subsystems and layers of connectivity" and proposes a general framework and terminology. How common stores hold layers is our inference, not a documented feature of each: a relationship type per layer in a property graph (a relationship has one type, per the Neo4j page), one named graph per layer in RDF, or separate graphs per layer. None of the stores in the table above was checked for built-in multilayer queries or analytics.

**Time as a layer.** Valid-time and transaction-time edges are covered in [Minigraf](../context-memory/minigraf-analysis.md) (bi-temporal Datalog) and in the frameworks doc's [temporal knowledge-graph memory](../frameworks/agent-frameworks-infrastructure-landscape.md#temporal-knowledge-graph-memory-evidence-and-caveats) section; not restated here.

**Libraries for analysis** (stars, versions and push dates via `gh api`, licence text read from each repo's LICENSE file, all read 2026-11-27):

| Library | Scope | License | Stars · last push · latest release |
|---|---|---|---|
| [HyperNetX][hnx] | Hypergraph analysis and visualisation, Python; maintained by Pacific Northwest National Laboratory (PNNL) scientists per its README | BSD 3-clause text (`LICENSE.rst`; GitHub shows no SPDX id) | 723 · 2026-07-08 · v2.4.3 (2026-04-14) |
| [XGI][xgi] | Hypergraphs, directed hypergraphs and simplicial complexes, Python; has a JOSS paper | BSD 3-clause (`LICENSE.md`) | 267 · 2026-11-13 · v1.1 (2026-11-13) |
| [pymnet][pymnet] | Multilayer networks in the Kivelä formalism, Python; JOSS paper | GPL-3.0 (`LICENSE.txt`) | 169 · last push 2024-07-24 (no push for about 28 months, no GitHub release) |
| [HyperGraphDB][hgdb] | Embeddable Java hypergraph store; the site title reads "A Graph Database" and its README gives no data-model detail, so hyperedge semantics are **not verified here** | Apache-2.0 (`LICENSE.txt`) | 252 · 2026-10-25 (commits resumed 2026-10) · tag v1.3, no GitHub release |

Left out: further hypergraph or multilayer Python packages that were not checked (adoption unknown); pymnet and HyperGraphDB are kept with their caveats because they are the named multilayer and hypergraph-store references, not because they are recommended. General-purpose graph libraries are in [In-memory graph analysis libraries](#in-memory-graph-analysis-libraries).

**[rete][rete]** (Apache-2.0, 74 stars, created 2026-06-05, v0.7.8 on 2026-11-22; read 2026-11-27) stores an RDF graph in one immutable file queried with SPARQL over HTTP range requests, with no server. Its README calls it "highly experimental" and says it is not a database (immutable files, no writes or transactions). Evidence level: small, young project; relevant here only as a way to publish a read-only RDF graph (and its named graphs) for an agent to query.

**Agent relevance (our synthesis).** A memory or knowledge-graph design needs an n-ary or layered edge when one episode, trajectory or decision involves several participants that must stay one retrievable unit, or when the same entities relate in several distinct ways (who-reported-to-whom vs who-worked-with-whom, or per time slice). Absent that, binary edges with an event node cover most cases; the head-to-head benefit of native hyperedges is unproven (see the frameworks doc).

## Graph Databases Relevant to Agents

Stars, push date and latest release come from `gh api` on 2026-11-19. The License column is the text of
the repository's LICENSE file for Neo4j, Memgraph, FalkorDB and QLever; for the other rows it is GitHub's
licence metadata (Minigraf: `Cargo.toml` plus its licence files, per its analysis). Not marketing copy.

| Database | Model / query language | License (repo LICENSE) | Stars · last push · latest release | Notes (evidence) |
|---|---|---|---|---|
| [Neo4j][neo4j] | Property graph; Cypher | GPL-3.0 text in `LICENSE.txt`; commercial editions are separate and not examined here | 17,459 · 2026-11-06 · the repo's latest GitHub *release* is a 2017 alpha, so use tags (newest `2026.10.2`) | Cypher was developed by Neo4j (per openCypher). Agent-memory project in the corpus: [Neo4j Agent Memory][fw] |
| [Memgraph][memgraph] | In-memory property graph; Cypher-compatible | `LICENSE` says files are variously Business Source License 1.1 or Memgraph Enterprise License | 4,665 · 2026-11-19 · v3.14.0 (2026-10-21) | BUSL-1.1 is not OSI-approved per [SPDX][spdx-busl] (`isOsiApproved: false`). Self-described for GraphRAG and agent memory (vendor claim) |
| [FalkorDB][falkordb] | Property graph on GraphBLAS sparse matrices; openCypher | Server Side Public License v1 (`LICENSE`) | 10,506 · 2026-11-19 · v6.2.1 (2026-11-24, checked 2026-11-26) | SSPL-1.0 is not OSI-approved per [SPDX][spdx-sspl] (`isOsiApproved: false`). Positions itself as a knowledge-graph store for GraphRAG (vendor claim) |
| [Kuzu][kuzu] | Embedded property graph; Cypher | MIT | 4,022 · **archived** · v0.11.3 (2025-10-10) | Stale but adopted: repo archived by its owner (GitHub flag; last push 2025-10-10, `gh api` 2026-11-19). The corpus's [LatticeDB][latticedb] analysis uses it as the comparison point. Treat as unmaintained unless a maintained fork is verified |
| [Apache AGE][age] | PostgreSQL extension (query language not re-checked in this pass) | Apache-2.0 | 4,954 · 2026-11-04 · `PG18/v1.8.0-rc0` (2026-07-09) | The releases page lists per-Postgres-version release candidates; adds graph queries to an existing Postgres |
| [NebulaGraph][nebula] | Distributed property graph | Apache-2.0 | 12,473 · 2026-09-08 · latest release 2024-05-17 | High star count, but the releases page shows no release since 2024-05; pushes continue |
| Amazon Neptune | Managed service; openCypher and Gremlin (Neptune Database), openCypher (Neptune Analytics), per the AWS MCP server README | Managed service, no repo | n/a | See the MCP table. SPARQL support is **not verified here** |
| [HelixDB][helixdb] | Graph + vector; DSL query builders; source builds also document an openCypher profile (reads and CRUD, `POST /v2/cypher`) per its README | Apache-2.0 | 6,303 · 2026-11-19 · v3.7.0 (2026-11-11) | Corpus analysis: [HelixDB][helixdb-doc] (see it for the query model) |
| [LatticeDB][latticedb-gh] | Embedded graph + vector, single writer | MIT | 757 · 2026-11-18 | Corpus analysis: [LatticeDB][latticedb] |
| [Minigraf][minigraf-gh] | Embedded bi-temporal graph; Datalog | `MIT OR Apache-2.0` (`Cargo.toml`; see [Minigraf][minigraf]) | 229 · 2026-11-19 | Corpus analysis: [Minigraf][minigraf] |
| [QLever][qlever] (University of Freiburg) | RDF; SPARQL 1.1 including updates and federated queries (README) | Apache-2.0 (`LICENSE`) | 1,308 · 2026-12-29 · v0.7.0 (2026-12-04), read 2026-12-29 | Built to load and query hundreds of billions of triples on one commodity machine; its largest public demo dataset is over one trillion triples (authors' claims, README). Its OpenStreetMap work is under [Geospatial graphs](#geospatial-graphs) |

TigerGraph was not verified first-party in this pass (no public source repository found by search) and is
left out rather than described from memory.

### Ontology change control

[Open Ontologies][open-ontologies] (MIT per its `LICENSE`; 3,618 stars, pushed 2026-12-29, `gh api`, read 2026-12-29; latest GitHub release v3.0.0, 2026-12-27) is a Rust single-binary ontology engine on Oxigraph (RDF and SPARQL); its `Cargo.toml` adds SQLite and an MCP server over stdio and streamable HTTP through `rmcp`. Its README lists a plan, apply, monitor and roll-back workflow for production changes (blast radius, risk score, locked IRIs, drift), and an `onto_conservative_check` tool that asks whether added axioms change any consequence over the names the ontology already used. Reasoning can emit a derivation certificate that a Lean 4 checker verifies; the README draws the engine (Rust, or the pure-Python one) as untrusted and the Lean checker as the verified leg, with Isabelle/HOL drawn as an independent second kernel. Stated limits (README): storage is in-memory unless persistent mode is set; unsatisfiability answers carry no guarantee; a certificate digest binds bytes, not the state of the world. The README as read 2026-12-04 also showed a one-triple change with zero blast radius that still implied 901 new consequences, and said the Rust and Python engines share an algorithm; the current README carries neither. Project-reported, mostly one maintainer's commits (`gh api` contributors); not run by us.

## Text-to-Query for Agents

Evidence is thin and mostly the authors' own claims.

| Item | What it is | Result (as dated) | Evidence |
|---|---|---|---|
| [Text2Cypher (arXiv 2412.10064)][t2c] | Neo4j-authored paper that merges and cleans public Text2Cypher datasets into 44,387 instances and fine-tunes models on them | Submitted 2024-12-13. Fine-tuning improved Google-BLEU and exact-match over baselines; the abstract says general LLMs often return incomplete or incorrect Cypher | authors' claim (abstract only) |
| [SPARQL-LLM (arXiv 2512.14277)][sparqlllm] | Open-source system that turns natural-language questions into SPARQL over bioinformatics knowledge graphs | v1 2025-12-16, revised 2026-09-23. Abstract claims up to 59% higher F1 and up to 27x faster than the second-best challenge system, at most $0.01 per question | authors' claim |
| [SPARQL-LLM at TEXT2SPARQL 2026 (arXiv 2610.13648)][sparqlllm26] | Challenge paper by the same five authors | Submitted 2026-10-09. Abstract: ranks first overall among eight competing approaches; up to 59% higher accuracy than the second-best | authors' claim |

The organisers' own TEXT2SPARQL results pages were unreachable during this pass, so no challenge ranking
is asserted beyond the authors' abstracts, and these numbers are not comparable across languages.

## Graph MCP Servers

| Server | Maintainer | License | Tools and read-only control (documented) | Status |
|---|---|---|---|---|
| [neo4j/mcp][neo4j-mcp] | Neo4j (the Labs README points to it as the official product server) | `LICENSE.txt` plus a `NOTICE.txt` describing mixed terms: GPLv3 for the bundled software, Neo4j's commercial agreements when used with Aura or the commercial products | `get-schema`, `read-cypher`, `write-cypher`, `list-gds-procedures`; `NEO4J_MCP_READ_ONLY=true` disables writes. The README warns a procedure misclassified as read-only could bypass the check | 309 stars, pushed 2026-11-16 |
| [neo4j-contrib/mcp-neo4j][neo4j-labs] | Neo4j Labs (field team, no SLAs per its README) | MIT | `mcp-neo4j-cypher` (schema plus generated Cypher; needs APOC) and `mcp-neo4j-memory` (knowledge-graph memory); `NEO4J_READ_ONLY=true` or `--read-only` | 991 stars, pushed 2026-09-09 |
| [FalkorDB-MCPServer][falkordb-mcp] | FalkorDB | MIT | `query_graph`, `query_graph_readonly`, schema tools; `FALKORDB_DEFAULT_READONLY=true` makes read-only the default, but the caller can override it per query with the `readOnly` parameter, so it is a default, not enforcement | 42 stars, pushed 2026-11-17 |
| [mcp-memgraph in memgraph/ai-toolkit][memgraph-ai] | Memgraph | Apache-2.0 for the repo (GitHub metadata; the MCP package's own licence not checked) | Seven tools on the default server: `run_cypher_query`, `search_schema`, `get_node_schema`, `get_relationship_schema`, `get_enum_schema`, `list_databases`, `use_database`. `MCP_READ_ONLY` defaults to `true` and blocks CREATE, MERGE, DELETE, SET, DROP, REMOVE (README); the README says the smaller `memgraph-experimental` server exposes a different set (not read) | repo 119 stars, pushed 2026-11-17 |
| [Amazon Neptune MCP][neptune-mcp] (`awslabs/mcp`) | AWS Labs | Apache-2.0 (monorepo) | Tools `run_opencypher_query`, `run_gremlin_query`, `get_status`, `get_schema` (server.py). The README says "This server will run any query sent to it" and points to IAM permissions; server.py reads only endpoint and HTTPS settings from the environment, so there is no read-only switch | monorepo 9,932 stars |

Pattern: every server exposes schema plus a query tool. Read-only handling differs: Neo4j and Neo4j Labs
document an opt-in switch, FalkorDB a per-query default the caller can override, Memgraph a default-on
switch (not on the experimental server), and Neptune none (use IAM). The Neo4j README itself says
read-only classification can be bypassed, so a switch is a convenience, not a boundary. For role,
branch and injection controls see [Write safety][adb-ws] in Agentic Database Access.

## In-memory graph analysis libraries

NetworkX and rustworkx run graph algorithms on a graph held in the process's memory. They are libraries, not databases: they sit beside the [graph databases](#graph-databases-relevant-to-agents) above, not in place of them.

| Library | License | Stars · latest release | Language | Role |
|---|---|---|---|---|
| [NetworkX][networkx] | 3-clause BSD (`LICENSE.txt`; the GitHub API reports `NOASSERTION`) | 17,489 · 3.7, 2026-09-21 (read 2026-12-26) | Python | "a Python package for the creation, manipulation, and study of the structure, dynamics, and functions of complex networks" (README) |
| [rustworkx][rustworkx] (Qiskit) | Apache-2.0 (`LICENSE`) | 1,947 · 0.18.1, 2026-07-29 (read 2026-12-29) | Rust, with a Python API | "A high-performance, general-purpose graph library for Python, written in Rust" (README) |

**Trade-off (authors' claim).** rustworkx's guide for NetworkX users says "the goal of the project is to provide a similar level of functionality and utility to what networkx offers but with much faster performance" ([guide][rx-nx]); its documentation also says it "is not a drop-in replacement for NetworkX" ([docs home][rx-docs]). The project's [benchmark page][rx-bench] names igraph, graph-tool and NetworKit as the libraries compared, on graph creation, single-source and all-pairs shortest paths and subgraph isomorphism (read 2026-12-29).

**In agent tooling.** NetworkX appears in this corpus in code and knowledge graphs ([Graphify](../../cc-community/CC-code-tooling-landscape.md#graphify-safishamsi), [Docling Graph](web-scraping-extraction-landscape.md), a [piping and instrumentation diagram (P&ID) knowledge-graph skill](../../cc-community/CC-community-skills-landscape.md#scottduncanaipid-to-knowledge-graph)) in [agent coordination analysis](../../sdlc-lcm/agent-evaluation-metrics-landscape.md), and as a benchmark workload for [fast-anything](../../cc-community/CC-community-tooling-landscape.md). We found no link to AI agents in the rustworkx pages read for this section (README, docs home, NetworkX guide). [City2Graph](#geospatial-graphs) converts graphs to and from it. For multiway relations see the [hypergraph and multilayer libraries](#higher-order-and-layered-relationships).

## Geospatial graphs

Tools that build graphs from map data (streets, buildings and transit feeds, or OpenStreetMap (OSM) as RDF), or that run network analysis over it.

| Tool | License | Stars · latest release (read 2026-12-29) | Role |
|---|---|---|---|
| [City2Graph][city2graph] | BSD-3-Clause (`LICENSE`) | 2,118 · v1.2.1, 2026-12-24 | Python library that builds graphs from geospatial data |
| [RustGIS][rustgis] | Apache-2.0 (`LICENSE`) | 3,790 · v0.13.0, 2026-12-27 | Geographic information system (GIS) application with an MCP server; not a graph tool itself |

**City2Graph** (documented, not run) turns buildings, streets, public transport feeds, origin-destination matrices, zones and points of interest into graphs, and converts between GeoPandas, NetworkX and PyTorch Geometric for graph neural networks ([README][city2graph]); its [docs site][c2g-docs] also shows conversion to and from rustworkx. It loads Overture Maps data with `load_overture_data()`, and release 1.2.0 (2026-11-29) added directed road processing and speed-limit extraction to `process_overture_segments()` ([changelog][c2g-changelog]). The project also publishes an agent skill (`npx skills add c2g-dev/city2graph`, per its [docs site][c2g-docs]).

**RustGIS** (documented, not run) is a GIS written in Rust, for the desktop and the browser; its analysis tools include shortest path, service area and origin-destination cost matrix over a line network ([README][rustgis]). `rustgis-cli mcp`, or the `rustgis-mcp` Python package, serves it to agents over MCP. The standalone server starts at access level `ask` (the others are `project` and `full`); because it cannot prompt for approval, a call that the level does not allow returns an error ([MCP docs][rustgis-mcp]). The repository was created on 2026-10-10 (GitHub API).

**OpenStreetMap as a knowledge graph.** [osm2rdf][osm2rdf], from the QLever group, converts OSM data to RDF with weekly downloads for the planet and single countries, and its README links a QLever SPARQL endpoint for the whole planet (`qlever.dev/osm-planet`; not queried here). The planet is about 200 billion triples per the repository description (read 2026-12-29). The converter precomputes spatial relations such as `sfIntersects` and `sfContains` between OSM objects; as a tool in its own right it is under [Not included](#not-included).

## Not Verified

- Native n-ary support was read first-party for TypeDB (roles) and HyperGraphDB only at title level; Neo4j, Memgraph, FalkorDB, Kuzu, AGE, NebulaGraph, Neptune, HelixDB, LatticeDB and Minigraf were not checked for hyperedges or multilayer queries (the property-graph row above rests on the Neo4j concepts page). Retrieval and memory evidence is in the [frameworks doc][fw-hyper].
- Exact ISO publication day for GQL (iso.org and the ANSI store blocked).
- NebulaGraph's openCypher compatibility, Neptune's SPARQL support, and TigerGraph (no first-party page read).
- TEXT2SPARQL organiser result tables (site unreachable); Neo4j Enterprise licence terms.
- A live triple count for the OSM planet endpoint (statistics request blocked, 2026-12-29).

## Not included

Entries below fail the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven).

| Name | Reason | Date | Link |
|---|---|---|---|
| Relate (relatedb; embedded in-memory Rust property-graph engine queried in Cypher, with an optional Bolt, HTTP and MCP server) | Criterion 3: 776 stars, Apache-2.0, created 2026-11-04, v1.6.0 released 2026-12-08 (`gh api` 2026-12-08); the README names no independent users and no benchmark was read. Reassess: 1,000 stars, a named independent user, or a first-party benchmark | 2026-12-08 | <https://github.com/relatedb/relate> |
| osm2rdf (ad-freiburg; converts OpenStreetMap data to RDF Turtle with precomputed spatial relations; GPL-3.0 per `LICENSE`) | Criterion 3: 46 stars, latest release v0.3 (2025-10-24), last commit 2026-12-21 (`gh api` 2026-12-29); its README links the same group's QLever OSM endpoint. Reassess: 1,000 stars, a named independent user, or a first-party benchmark | 2026-12-29 | <https://github.com/ad-freiburg/osm2rdf> |

## Sources

| Source | Content |
|---|---|
| [openCypher][opencypher] · [GQL standards site][gqlsite] | Cypher/GQL relationship, GQL publication status |
| [SPARQL 1.1 Query][sparql11] · [SPARQL 1.2 Query][sparql12] · [RDF 1.1][rdf11] · [RDF 1.2][rdf12] Concepts | W3C status and dates |
| [Neo4j graph concepts][neo4j-pg] | Property-graph model definition |
| [Apache TinkerPop][tinkerpop] | Gremlin, 3.8.2 release date |
| SPDX [BUSL-1.1][spdx-busl] · [SSPL-1.0][spdx-sspl] | OSI-approval flag (license-list-data JSON, `isOsiApproved`) |
| [neo4j][neo4j] · [memgraph][memgraph] · [FalkorDB][falkordb] · [kuzu][kuzu] · [age][age] · [nebula][nebula] · [helix-db][helixdb] | Repo metadata, LICENSE files, releases via `gh api`, 2026-11-19 |
| [latticedb][latticedb-gh] · [minigraf][minigraf-gh] | Repo metadata via `gh api`, 2026-11-19 |
| [N-ary relations note][nary] · [Multilayer networks][kivela] · [TypeDB docs][typedb-docs] · [hypergraphdb.org][hgdb-site] | W3C note (2006), arXiv abstract page, TypeDB entities-relations-attributes page, site title |
| [typedb][typedb] · [HyperNetX][hnx] · [xgi][xgi] · [pymnet][pymnet] · [hypergraphdb][hgdb] · [rete][rete] | Repo metadata, LICENSE and README via `gh api`, 2026-11-27 |
| [open-ontologies][open-ontologies] | Repo metadata, LICENSE, README, `Cargo.toml`, contributors and releases, read 2026-12-29 (first read 2026-12-04) |
| [NetworkX][networkx] · [rustworkx][rustworkx] · rustworkx [docs home][rx-docs] and [NetworkX guide][rx-nx] | Repo metadata, LICENSE files, README and latest release via `gh api`; docs pages, read 2026-12-26 |
| rustworkx [benchmark page][rx-bench] · stars and latest release | Compared libraries and tasks, read 2026-12-29 |
| [QLever][qlever] · [osm2rdf][osm2rdf] | Repo metadata, LICENSE, README and latest release via `gh api`, read 2026-12-29 |
| [City2Graph][city2graph] · [docs site][c2g-docs] · [changelog][c2g-changelog] | Repo metadata, LICENSE, README, releases; docs home page, read 2026-12-29 |
| [RustGIS][rustgis] · [MCP docs][rustgis-mcp] | Repo metadata, LICENSE, README, latest release; MCP setup and access levels, read 2026-12-29 |
| [Text2Cypher][t2c] · [SPARQL-LLM][sparqlllm] · [SPARQL-LLM 2026][sparqlllm26] | arXiv abstract pages |
| [neo4j/mcp][neo4j-mcp] · [mcp-neo4j][neo4j-labs] · [FalkorDB-MCPServer][falkordb-mcp] · [ai-toolkit][memgraph-ai] · [Neptune MCP][neptune-mcp] | MCP tools, read-only controls, licences |

[adb]: agentic-database-access-landscape.md
[adb-ws]: agentic-database-access-landscape.md#write-safety
[dp]: data-platforms-lakehouse-landscape.md
[spdx-busl]: https://spdx.org/licenses/BUSL-1.1.html
[spdx-sspl]: https://spdx.org/licenses/SSPL-1.0.html
[sem]: semantic-layers-data-catalog-landscape.md#formal-ontologies--semantic-web
[sem-choose]: semantic-layers-data-catalog-landscape.md#choosing-a-structure
[rdf11]: https://www.w3.org/TR/rdf11-concepts/
[rdf12]: https://www.w3.org/TR/rdf12-concepts/
[neo4j-pg]: https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/
[fw]: ../frameworks/agent-frameworks-infrastructure-landscape.md
[helixdb-doc]: ../context-memory/helixdb-analysis.md
[latticedb]: ../context-memory/latticedb-analysis.md
[minigraf]: ../context-memory/minigraf-analysis.md
[opencypher]: https://opencypher.org/
[gqlsite]: https://www.gqlstandards.org/
[sparql11]: https://www.w3.org/TR/sparql11-query/
[sparql12]: https://www.w3.org/TR/sparql12-query/
[tinkerpop]: https://tinkerpop.apache.org/
[neo4j]: https://github.com/neo4j/neo4j
[memgraph]: https://github.com/memgraph/memgraph
[falkordb]: https://github.com/FalkorDB/FalkorDB
[kuzu]: https://github.com/kuzudb/kuzu
[age]: https://github.com/apache/age
[nebula]: https://github.com/vesoft-inc/nebula
[helixdb]: https://github.com/HelixDB/helix-db
[latticedb-gh]: https://github.com/jeffhajewski/latticedb
[minigraf-gh]: https://github.com/project-minigraf/minigraf
[t2c]: https://arxiv.org/abs/2412.10064
[sparqlllm]: https://arxiv.org/abs/2512.14277
[sparqlllm26]: https://arxiv.org/abs/2610.13648
[neo4j-mcp]: https://github.com/neo4j/mcp
[neo4j-labs]: https://github.com/neo4j-contrib/mcp-neo4j
[falkordb-mcp]: https://github.com/FalkorDB/FalkorDB-MCPServer
[memgraph-ai]: https://github.com/memgraph/ai-toolkit
[neptune-mcp]: https://github.com/awslabs/mcp/tree/main/src/amazon-neptune-mcp-server
[fw-hyper]: ../frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-vs-vector-rag-and-kg-construction-evidence
[nary]: https://www.w3.org/TR/swbp-n-aryRelations/
[kivela]: https://arxiv.org/abs/1309.7233
[typedb-docs]: https://typedb.com/docs/core-concepts/typeql/entities-relations-attributes/
[typedb]: https://github.com/typedb/typedb
[hnx]: https://github.com/pnnl/HyperNetX
[xgi]: https://github.com/xgi-org/xgi
[pymnet]: https://github.com/mnets/pymnet
[hgdb]: https://github.com/hypergraphdb/hypergraphdb
[hgdb-site]: https://hypergraphdb.org/
[rete]: https://github.com/caviri/rete
[open-ontologies]: https://github.com/fabio-rovai/open-ontologies
[networkx]: https://github.com/networkx/networkx
[rustworkx]: https://github.com/Qiskit/rustworkx
[rx-docs]: https://www.rustworkx.org/
[rx-nx]: https://www.rustworkx.org/networkx.html
[rx-bench]: https://www.rustworkx.org/benchmarks.html
[qlever]: https://github.com/ad-freiburg/qlever
[osm2rdf]: https://github.com/ad-freiburg/osm2rdf
[city2graph]: https://github.com/c2g-dev/city2graph
[c2g-docs]: https://city2graph.net/latest/
[c2g-changelog]: https://github.com/c2g-dev/city2graph/blob/main/CHANGELOG.md
[rustgis]: https://github.com/opengeos/RustGIS
[rustgis-mcp]: https://github.com/opengeos/RustGIS/blob/main/docs/mcp.md
