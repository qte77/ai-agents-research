---
title: Ontology Anything Analysis
source: https://github.com/gogoymh/ontology-anything
purpose: Analysis of Ontology Anything, a stateless Rust service that turns documents and media into a schema-grounded ontology whose text facts are kept only when their quote is found in the source.
created: 2026-12-14
updated: 2026-12-22
status: assess
---

## What It Is

[Ontology Anything][repo] is a stateless Rust command-line tool and HTTP/gRPC engine that reads text,
PDF, Office files, Hancom HWP/HWPX, e-mail, archives, code, images, audio and video and writes a
schema-grounded ontology (entities and relations) in which every fact carries its source location.
The README lists page, slide, sheet, cell range, line, timestamp and bounding box as provenance
fields, and output formats `property_graph` JSON, JSON-LD, Turtle, Neo4j CSV, GraphML and Mermaid.
It ships an [Agent Skills][agentskills] `SKILL.md` and an optional Claude Code plugin. Apache-2.0
(the `LICENSE` file is the unmodified Apache 2.0 text), 616 stars, created 2026-12-06, one release
v0.1.0 (2026-12-13), two contributors (`gh api`, read 2026-12-14). It is about a week old and
unproven outside its own benchmarks.

Standard abbreviations used here (such as MCP and JSON-LD) are expanded in the [glossary](../../glossary.md).

## The Idea: Verify Then Keep

The design claim worth recording is the evidence check. A model proposes entities, relations and the
quote that supports each; ordinary code then tests whether the quote is in the source. With the
default `--verifier exact`, a fact is kept only when its quote is found; anything that fails
evidence, agreement, confidence or schema checks goes to a `held` list with a structured reason
(`evidence_not_found`, `type_conflict`, `low_agreement`, `inferred_only`, `escalation_cap`,
`schema_violation`), so nothing is dropped silently (README, read 2026-12-14). `fuzzy` forgives
case, spacing and Unicode forms, `off` marks facts unchecked, and a script of your own can replace
the check.

Limits stated in the README itself: facts read from images, audio and video are not text quotes, so
the verifier passes them through unchanged; media is instead confirmed by a second model hearing or
a consensus step. So "every fact is quote-verified" holds for text facts only. The check also proves
the quote exists, not that the model read it correctly.

A second design point is the cheapest-path-first ladder: tables and plain declarative sentences are
parsed by deterministic code with zero model calls (`--offline`), prose goes to a model, and only
what the cheaper paths cannot settle escalates.

## Dependencies and Cost

The default strategy keeps a fixed backbone of `google/gemini-3-flash-preview` for text, vision and
audio plus TypeSafe's `typesafe/jev-1.14` decision model ([JEV analysis](../infrastructure/jev-analysis.md)) (called through the OpenRouter Decisions
API) for calibrated classification and relation verification; both are configurable through a
`ModelProvider` trait. The structured-input path and its tests run offline with mock providers, but
extraction from prose needs a model key. The README reports a mean cost of `$0.007389` per document
on its public benchmark (vendor claim).

## Benchmarks (Self-Reported)

All numbers are the project's own (README, read 2026-12-14):

- 200 human-annotated documents from Re-DocRED, KLUE-NER, CrossRE and RED-FM across seven
  languages: mean F1 0.7131 and 0 unsupported facts out of 2,757 on the benchmark schema. The
  tuned regimes were calibrated on that one schema (`Person`, `Organization`, `Location` and nine
  relations).
- On 200 held-out documents no version was tuned on: mean F1 0.644.
- With a schema of your own, relation F1 falls to 0.25-0.30 and 0.5-1.6% of facts are unsupported.
  Read the first figure as the best case and this one as the case you will meet.

No independent reproduction was found.

## Concept and Trajectory

Extraction is moving from "the model says so" to "the model says so and code checks the
evidence span", the same discipline this repository applies to its own claims (a first-party quote
for every number). Neighbours: Graphify marks edges as extracted or inferred
([Graphify][graphify]), Docling Graph builds typed graphs from documents
([Document OCR pipelines][ocr-section]), and [Fluree][fluree] stores `source` and `confidence` on an
edge. Ontology Anything is chapter I of a self-described "Ontology Trilogy" by the same author:
extract (this repo), check mappings between ontologies with Lean as the judge
([Meta Ontology Lean][mol]), and serve the result to assistants over MCP (`auto_ontology_mcp`
records, contract version 1.3). We read the README of Meta Ontology Lean (MIT, 90 stars, created
2026-12-12, latest release v0.2.1 on 2026-12-19; `gh api` and README read 2026-12-22): it reads
fourteen schema formats in pure Lean 4, checks proposed mappings between ontologies against both
sides' rules and data, and writes kernel-checked proofs for the items it proves. Its README
reports its own benchmark results (we did not look for an independent repeat) and a command that checks this
repo's `loss_report` output. We did not read the third repository.

## Related: Neo4j Knowledge Layer and Ontology Spec

Two Neo4j posts place an ontology at the centre of an agent stack. They are vendor pages, so the descriptions are what Neo4j says, not tested behaviour.

- **Enterprise knowledge layer** ([Neo4j blog][neo4j-kl], by Neo4j's AI Field CTO, read 2026-12-16). The post describes a shared layer between data and agents with three parts: an ontology (technical, domain, business-process, policy and organization), the enterprise data, and a memory of decision traces from earlier agent runs. Its argument is that meaning should live once in that layer instead of being copied into each agent. The post names no availability status.
- **Ontology graph specification** ([Neo4j blog][neo4j-spec], dated 2026-11-05, read 2026-12-16). An ontology is one JSON or YAML document checked against a published JSON Schema; it carries node and relationship definitions, aliases, constraints and a reference field to external standard terms, with documented mappings to selected RDFS and SHACL constructs but no RDF serialization yet. Licence: Apache-2.0 per the post and the repo's licence field. Status: the [repo][neo4j-spec-repo] has release v2.0.0 (2026-12-10) and 83 stars (`gh api`, read 2026-12-16), while the post's getting-started section cites schema 1.1.0.
- **Context Engine.** Neo4j's [product page][neo4j-ce] says it is available in private preview (read 2026-12-16). It is not described in either post above, and its capabilities are vendor claims.

For what "ontology" means in this corpus, see [Semantic model, ontology and knowledge graph as a context layer](../infrastructure/semantic-layers-data-catalog-landscape.md#semantic-model-ontology-and-knowledge-graph-as-a-context-layer).

**One author's framing.** Fanghua (Joshua) Yu, as summarised in George Anadiotis's [Year of the Graph newsletter, Vol. 32][yotg] (autumn 2026), argues that teams use the word "ontology" for different problems, and orders them as a progression: meaning (formal semantics), traversal (knowledge graphs), reasoning (decisions) and action (agents, which need to know what is permitted). It is one author's view, not a standard. Anadiotis adds a practical point: an ontology is now cheap to generate and still costly to validate, so trust is the bottleneck. That matches the verify-then-keep idea above.

Concept: a machine-readable ontology as a shared guardrail for agents, versioned like code. Trajectory: the spec repo was created in May 2026 and reached release 2.0 in December; beyond that, unknown.

## Adoption Decision

**Assess.** The verify-then-keep pattern and the `held` quarantine are well worth borrowing for any
document-to-graph pipeline, and Apache-2.0 plus a Rust core make it cheap to trial on a pile of
PDFs or Office files. Against adoption: one week old, one release, two contributors, benchmark
numbers that are the author's own and tuned on one schema, a hard dependency on two specific hosted
models for prose, and a pass-through for non-text facts. Re-assess on a second release with an
independent reproduction or a documented adopter. A trial as an optional structured-output
stage is tracked in [qte77/doc-pipeline-engine#317](https://github.com/qte77/doc-pipeline-engine/issues/317).

## Sources

| Source | Content |
|---|---|
| [gogoymh/ontology-anything][repo] README, `LICENSE`, release v0.1.0, `gh api` (read 2026-12-14) | Features, verifier behaviour, `held` reasons, pipeline, benchmarks, trilogy, licence, stars, dates |
| [Neo4j: enterprise knowledge layer][neo4j-kl], [ontology graph spec][neo4j-spec], [spec repo][neo4j-spec-repo] (`gh api`), [Context Engine page][neo4j-ce] (read 2026-12-16) | Knowledge-layer parts, spec design, licence, releases, preview status |
| [Year of the Graph, Vol. 32][yotg] (read 2026-12-16) | Yu's meaning, traversal, reasoning and action roles, and Anadiotis on trust |

[repo]: https://github.com/gogoymh/ontology-anything
[agentskills]: https://agentskills.io
[mol]: https://github.com/gogoymh/meta-ontology-lean
[fluree]: fluree-analysis.md
[graphify]: ../../cc-community/CC-code-tooling-landscape.md#graphify-safishamsi
[ocr-section]: ../infrastructure/web-scraping-extraction-landscape.md#document-ocr-pipelines
[neo4j-kl]: https://neo4j.com/blog/agentic-ai/enterprise-knowledge-layer/
[neo4j-spec]: https://neo4j.com/blog/developer/the-neo4j-ontology-graph-specification-a-pragmatic-open-ai-first-approach/
[neo4j-spec-repo]: https://github.com/neo4j/ontology-graph-spec
[neo4j-ce]: https://neo4j.com/product/context-engine/
[yotg]: https://yearofthegraph.xyz/newsletter/2026/09/meaning-traversal-reasoning-action-the-graph-stack-for-agentic-ai-the-year-of-the-graph-newsletter-vol-32-autumn-2026/
