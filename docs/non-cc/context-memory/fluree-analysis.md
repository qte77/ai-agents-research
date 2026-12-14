---
title: Fluree Analysis
source: https://github.com/fluree/db
purpose: Analysis of Fluree DB, a Rust graph database (RDF, SPARQL, openCypher over Bolt) with time travel, edge annotations and built-in agent memory and MCP crates, licensed source-available under BUSL-1.1.
created: 2026-12-14
updated: 2026-12-14
status: assess
---

## What It Is

[Fluree DB][repo] is a Rust graph database that stores RDF 1.1 data (RDF 1.2 support is rated partial) and queries it with SPARQL,
JSON-LD queries or openCypher, serves the Cypher surface over the Bolt protocol so official Neo4j
drivers connect (conventional port 7687, enabled by `--bolt-listen-addr`), and adds SHACL validation,
BM25 and HNSW vector search inside the query engine, Apache Iceberg and R2RML graph sources, and
time travel to any past transaction, timestamp or commit. Created 2020-10-19, 572 stars, v5.0.2
released 2026-12-07 (`gh api`, read 2026-12-14). It is the long-lived project here, unlike the
small embedded stores [Minigraf][minigraf], [HelixDB][helixdb] and [LatticeDB][latticedb].

Standard abbreviations used here (such as MCP, RDF, SPARQL, SHACL and JSON-LD) are expanded in the
[glossary](../../glossary.md).

## Licence: Source-Available, Not Open Source

The `LICENSE` file is the **Business Source License 1.1** (licensor Fluree, PBC; GitHub's API
licence field shows `NOASSERTION`). Read from the file (read 2026-12-14):

- **Additional Use Grant:** any use except a "Database Service", defined as a commercial offering
  that gives third parties the database, or a substantial part of its functionality, as a hosted or
  managed database for their own purposes (creating their own databases or ledgers, or defining
  their own schemas on it). The file carves out two uses that are not a Database Service: an internal
  component of your own application (even where third parties transact against your application's
  data, as long as you, not they, define the schema), and access to data whose contents you
  determine (read-only queries through predefined queries, APIs, AI-agent tools or a read-only
  query endpoint).
- **Change Date:** the fourth anniversary of the first public distribution of each specific version.
- **Change License:** Apache License 2.0.

So each release becomes Apache-2.0 four years after it ships, and until then it is not an OSI
open-source licence. Anyone building a hosted graph or ledger service on it needs a separate
agreement.

## What Is Distinctive

- **Edge annotations.** Properties on a relationship (a `role` and `since` on a `worksFor` edge, a
  `source` and `confidence` on a claim), stored as RDF 1.2 defines them (`rdf:reifies` plus ordinary
  triples), writable through JSON-LD `@annotation`, SPARQL 1.2 update and Turtle/TriG (docs
  `concepts/edge-annotations.md`, read 2026-12-14). The compatibility page rates RDF 1.2 support
  "partial": annotations and reification only, no annotation of an annotation. This is the bridge
  between the RDF and property-graph worlds, and a native home for per-fact provenance.
- **One store, several query surfaces.** SPARQL, JSON-LD and openCypher (including over Bolt) and
  GraphQL (derived from your data) run on the same engine, with time travel and policies
  available to all of them (README).
- **Agent-facing crates.** `fluree-db-mcp` and `fluree-db-memory`: per the README, `fluree mcp serve`
  exposes version-pinned docs search and persistent project memory over stdio, and "Fluree Memory"
  keeps facts, decisions and preferences across Claude Code, Cursor and other tools in a ledger
  scoped per repo or user. `fluree doc ingest` turns PDFs, Office files and scans into a citable
  knowledge graph with chunks and embeddings; v5.0.2 notes more accurate PDF table reading. We did
  not run any of these.

## Benchmarks: Vendor Claims

The README headline is that Fluree beats every database the vendor tried. The source is
`benchmark-db`, the vendor's own repository (`benchmarks/bsbm/cross-model`, read 2026-12-14). On
the Berlin SPARQL Benchmark (BSBM) Explore at 100M, a read-heavy e-commerce query mix, on a
32-vCPU server Fluree v5.0.1 peaked at 2,077,040 query mixes per hour with 64 clients, 1.58x Neo4j
5.26.33 **Community** (1,311,815), 1.92x Memgraph, 2.17x MongoDB and 5.89x MySQL; on a 16-vCPU
server 1.63x Neo4j. Caveats stated in the same report: the engines were measured on different
dates (Neo4j and others 14-20 November, Fluree on 3 December, Virtuoso and Oxigraph on 8 December
2026), several cells are flagged as missing the run-to-run acceptance check (including Neo4j at low
client counts), and Neo4j was the Community edition in Docker driven over Bolt with the vendor's
chosen heap and cache settings. No independent reproduction was found, and a different workload
(writes, long traversals) could rank the engines differently. The README also reports other
vendor-run comparisons (SPARQLoscope and WGPB at Wikidata scale, a Pokec property-graph run) that
we did not check.

## Concept and Trajectory

RDF and labelled property graphs are converging through RDF 1.2, where a statement about a
statement becomes a first-class, standard construct; Fluree's annotations and its Cypher-over-Bolt
surface are an early implementation of that bridge. Separately, Fluree ships an MCP server and an
agent-memory crate; whether graph databases broadly follow is not shown here (Minigraf has no MCP
server, and HelixDB's MCP server serves its documentation). For an agent knowledge base the interesting part is provenance:
`source` and `confidence` on an edge is the stored counterpart of the quote-plus-location check in
[Ontology Anything][oa], and `fluree doc` is a competing ingestion path.

## Adoption Decision

**Assess.** A mature, fast-moving engine with real standards coverage and an unusual
annotation-plus-Cypher bridge, worth a trial where RDF provenance and time travel matter and the
use stays inside the licence grant. Against: BUSL-1.1 rules out offering it as a hosted database
and is not open source; the performance story is the vendor's own; the agent-memory and MCP crates
were not run here. Re-assess if an independent benchmark appears or the licence changes.

## Sources

| Source | Content |
|---|---|
| [fluree/db][repo] `LICENSE`, README, release v5.0.2, `gh api` (read 2026-12-14) | BUSL-1.1 terms, features, agent crates, stars, dates |
| [Edge annotations][edge], [Bolt guide][bolt], [compatibility][compat] docs (read 2026-12-14) | RDF 1.2 storage model and partial support; Cypher over Bolt |
| [benchmark-db BSBM cross-model report][bench] (read 2026-12-14) | Vendor-run throughput table, setup, measurement dates and caveats |

[repo]: https://github.com/fluree/db
[edge]: https://github.com/fluree/db/blob/main/docs/concepts/edge-annotations.md
[bolt]: https://github.com/fluree/db/blob/main/docs/guides/bolt.md
[compat]: https://github.com/fluree/db/blob/main/docs/reference/compatibility.md
[bench]: https://github.com/fluree/benchmark-db/blob/main/benchmarks/bsbm/cross-model/README.md
[minigraf]: minigraf-analysis.md
[helixdb]: helixdb-analysis.md
[latticedb]: latticedb-analysis.md
[oa]: ontology-anything-analysis.md
