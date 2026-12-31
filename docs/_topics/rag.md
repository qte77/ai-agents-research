# Topic Hub: RAG and Retrieval

Retrieval, embeddings, vector stores and indexing pipelines across the corpus. Pointers only;
see [the hub index](README.md).

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agent-frameworks-infrastructure-landscape.md § 7](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#7-rag--retrieval-infrastructure) | RAG and retrieval infrastructure catalog: embedding models, vector databases, RAG evaluation, document parsing (LiteParse, LlamaParse) | non-cc |
| [agent-frameworks-infrastructure-landscape.md § RAG patterns at a glance](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#rag-patterns-at-a-glance) | Plain RAG, hybrid search, reranking, GraphRAG, HybridRAG and agentic retrieval compared: what each is, when it pays off | non-cc |
| [agent-frameworks-infrastructure-landscape.md § Chunking before indexing](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#chunking-before-indexing) | Four chunking families, what two studies measured, and what to judge a splitter by | non-cc |
| [agent-frameworks-infrastructure-landscape.md § 4](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#4-agent-memory-infrastructure) | Raw-RAG (arXiv 2610.30755): dense retrieval plus cross-encoder reranking over raw conversation history as a baseline against agentic memory systems | non-cc |
| [agent-frameworks-infrastructure-landscape.md § Hybrid search & query transforms](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#hybrid-search--query-transforms) | Lexical + vector fusion (RRF and score fusion) as documented per engine | non-cc |
| [agent-frameworks-infrastructure-landscape.md § Agent-native graph & hybrid RAG platforms](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#agent-native-graph--hybrid-rag-platforms) | Graph DBs and hybrid RAG/agent/wiki platforms built for agent/MCP access, rubric-scored (SSTorytime, Omnigraph, Semantica, WeKnora, BrainAPI, RAGFlow, Carrel and others) | non-cc |
| [agent-frameworks-infrastructure-landscape.md § GraphRAG family](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-family) | Microsoft GraphRAG and LightRAG rubric-scored (Reproducible/Versionable) for the row-G graph-system decision; Cognee's row-G rubric is in § Agent Memory Infrastructure; also RAG-Anything, a multimodal extension of the LightRAG line | non-cc |
| [agent-frameworks-infrastructure-landscape.md § Vector databases](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#vector-databases) | Vector databases and search engines with versions and licences | non-cc |
| [cocoindex-analysis.md](../non-cc/context-memory/cocoindex-analysis.md) | Incremental indexing engine for RAG pipelines | non-cc |
| [on-device-semantic-search-landscape.md](../non-cc/context-memory/on-device-semantic-search-landscape.md) | Local-first embedders and embedded vector stores | non-cc |
| [latticedb-analysis.md](../non-cc/context-memory/latticedb-analysis.md) | Embedded graph + vector + full-text database | non-cc |
| [helixdb-analysis.md](../non-cc/context-memory/helixdb-analysis.md) | Graph-vector database | non-cc |
| [minigraf-analysis.md](../non-cc/context-memory/minigraf-analysis.md) | Embedded bi-temporal Datalog graph database; pairs with vector stores for the GraphRAG pattern | non-cc |
| [openviking-analysis.md § vs Vector DB / RAG](../non-cc/context-memory/openviking-analysis.md#comparison-with-traditional-vector-db--rag) | Filesystem context database compared with classic RAG | non-cc |
| [karpathy-llm-kb-analysis.md](../non-cc/knowledge-management/karpathy-llm-kb-analysis.md) | Markdown-first knowledge base as an alternative to RAG; also CorpusMap (arXiv:2609.37226, entity pages as a navigation layer for agentic search) | non-cc |
| [onyx-analysis.md](../non-cc/knowledge-management/onyx-analysis.md) | Self-hostable company knowledge layer: permission-aware hybrid index over 50+ apps, served to chat, agents and MCP clients | non-cc |
| [web-scraping-extraction-landscape.md](../non-cc/infrastructure/web-scraping-extraction-landscape.md) | Scraping and extraction tools that feed RAG pipelines | non-cc |
| [CC-code-tooling-landscape.md § cocoindex-code](../cc-community/CC-code-tooling-landscape.md#cocoindex-code-cocoindex-io) | Embeddings-based semantic code search for CC | cc-community |
| [CC-code-tooling-landscape.md § XERJ](../cc-community/CC-code-tooling-landscape.md#xerj-xerj-org) | XERJ: Elasticsearch-compatible search engine/MCP server for code, docs and RAG, first-party Claude Code installer | cc-community |
| [agent-frameworks-infrastructure-landscape.md § GraphRAG vs vector RAG and KG construction evidence](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-vs-vector-rag-and-kg-construction-evidence) | When GraphRAG beats or loses to vector RAG (older benchmarks at abstract level; 2026 studies in full text, opposing results side by side, GraphRAG Zero), KG construction quality and provenance of LLM-written edges | non-cc |

Related hubs: [memory.md](memory.md), [knowledge-graphs.md](knowledge-graphs.md), [code-tooling.md](code-tooling.md).
