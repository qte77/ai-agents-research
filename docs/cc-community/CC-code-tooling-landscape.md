---
title: CC Code-Analysis Tooling Landscape
purpose: Code-understanding tools that integrate with Claude Code (knowledge graphs, semantic LSP, structural search, repo packers) and cross-harness evidence on grep vs. semantic search.
status: research
created: 2026-06-14
updated: 2027-01-01
---

Code-analysis and code-context tools for Claude Code: knowledge-graph builders, live-LSP semantic toolkits, structural search/rewrite, and one-shot repository packers. Split out of [CC-community-tooling-landscape.md](CC-community-tooling-landscape.md) (which keeps the cross-tool comparison table). They split along **precompute-a-graph** (Graphify, AxiomCode Graph, Graphicle, Code-Review-Graph, codebase-memory-mcp) vs. **live-LSP** (Serena) vs. **on-demand structural search** (ast-grep MCP) vs. **trigram-indexed text search** (tgrep) vs. **local hybrid lexical+semantic search** (zg, XERJ) vs. **embedded semantic search** (cocoindex-code) vs. **one-shot export** (Repomix, code2prompt).

## Graphify (safishamsi)

**Repo**: [Graphify-Labs/graphify][graphify] (formerly `safishamsi/graphify`; the old URL still resolves) | **Stars**: 160,900 | **License**: Apache-2.0 (`LICENSE` file) | **Version**: v0.9.130 (2026-12-13); stars and version checked 2026-12-14

Transforms codebases, documentation, papers, and images into queryable knowledge graphs. Two-pass architecture: AST extraction via tree-sitter (local, deterministic) then LLM-powered semantic extraction (parallel subagents). Results merge into a [NetworkX][graph-libs] graph, clustered via Leiden community detection, exported as interactive HTML, JSON, and markdown reports.

### CC Integration

| Surface | Mechanism |
|---------|-----------|
| **Slash commands** | `/graphify .`, `/graphify query "..."`, `/graphify path`, `/graphify explain` |
| **PreToolUse hook** | Fires before Glob/Grep to surface graph structure instead of keyword search |
| **CLAUDE.md** | `graphify claude install` injects section directing Claude to read `GRAPH_REPORT.md` |
| **MCP server** | `python -m graphify.serve graph.json` exposes `query_graph`, `get_node`, `get_neighbors`, `shortest_path` |
| **Direct CLI lookups** | `graphify def`, `callers` (cross-checked against `rg`), `callees`, `chain`, `importers`, `tests` and `outline` query the built graph without a model call (README § Using the graph directly, read 2026-12-14) |

### Key Features

- **71.5x token reduction** on mixed corpora versus raw file reading (unverified: not found in the current README, checked 2026-11-26)
- **~40 languages** parsed locally with tree-sitter per the current README (checked 2026-11-26); an earlier version of this doc listed 18 names under "20+"
- **Multimodal**: code, PDFs, markdown, screenshots, diagrams
- **Confidence tagging**: EXTRACTED (1.0), INFERRED (0.0–1.0), AMBIGUOUS
- **SHA256 caching**: only changed files reprocess; `--watch` mode for auto-sync
- **Wiki generation**: `--wiki` flag for agent-navigable knowledge bases
- **Privacy**: code processed locally via tree-sitter; only docs/images sent to LLM APIs

### Installation

```bash
pip install graphifyy && graphify install
```

Multi-platform: `--platform codex`, `opencode`, `claw`, `droid`, `trae`.

### Adoption Considerations

**Strengths**: Deepest CC integration in this category (hooks + slash commands + MCP + CLAUDE.md). No embeddings — Leiden clustering uses graph topology directly. Hyperedge support for n-way relationships. Rationale extraction from `# NOTE:`, `# HACK:`, `# WHY:` comments.

**Risks**: LLM-dependent for semantic pass (cost scales with repo size). PyPI package name is `graphifyy` (doubled y). Early stage relative to star count.

Cross-ref: [repo-to-docs-tools-landscape.md](../non-cc/knowledge-management/repo-to-docs-tools-landscape.md) — complementary repo-to-docs generators

---

## AxiomCode Graph (AxiomCodeAI)

**Repo**: [AxiomCodeAI/axiomcodegraph][axiomcode] | **Stars**: 811 (checked 2026-11-26; latest release v0.2.3, 2026-11-05) | **License**: FSL-1.1-Apache-2.0 (Functional Source License — free for internal use, non-commercial research/education and professional services; converts to Apache-2.0 two years after each version's release; **not** an OSI-approved open-source license while under FSL) | **Version**: npm `@axiomcode/code-graph`, `gh api` 2026-11-12

Builds a codebase knowledge graph from **formal methods** rather than tree-sitter syntax matching: each call edge is resolved from the receiver's declared/inferred type "the way the compiler does" — scored against Java bytecode and the TypeScript type checker — instead of guessed from a name match. Supports Java, TypeScript and Python (stable); JavaScript and C# (beta).

### Benchmarks (self-reported against named competitors, README, `gh api` 2026-11-12)

On 748 held-out Defects4J bugs, the tests AxiomCode selects from source include every bug-revealing test for 94.9% of bugs (best tree-sitter-based competitor in the same table, "GitNexus": 61.5%; Graphify: 48.7%; Code-Review-Graph: 21.9%). Call-to-declaration linking accuracy scored against ground truth (five open-source projects per language): 96.5% (Java, vs. bytecode) and 88.8% (TypeScript, vs. the type checker), against the next-best tool in each row of the same table: GitNexus at 78.9% for Java, Code-Review-Graph at 71.6% for TypeScript (GitNexus trails on TypeScript, at 65.1%). The README also claims "up to 50% fewer tool calls to explore a new codebase."

### CC Integration

Repo topics list `claude-code`, `codex`, `cursor`, `antigravity`, `gemini`, `mcp` — an installable CLI/Model Context Protocol (MCP) server exposing the graph for impact/blast-radius queries, call paths and cross-file coverage.

### Adoption Considerations

**Strengths**: the only precomputed-graph tool in this doc that resolves calls from a compiler-equivalent type signal rather than syntax matching (Serena, below, also avoids syntax matching, but via a live LSP server rather than a precomputed graph), with accuracy gains that hold up against five named competitors on an independent benchmark (Defects4J); actively maintained (pushed 2026-11-09, created 2026-08-22).

**Risks**: **FSL, not a standard permissive license** — production use that competes with AxiomCode's own offering is restricted until each release's two-year Apache-2.0 conversion date; JavaScript/C# support is beta; young project relative to its star count; only Java and TypeScript have independent ground truth for the headline benchmark.

Cross-ref: Graphify and Code-Review-Graph below — AxiomCode Graph's own benchmark names both as comparators; Graphicle below — a different Graphify-lineage competitor

---

## Graphicle (Graphicle-AI)

**Repo**: [Graphicle-AI/graphicle][graphicle] | **Stars**: 623 | **License**: Apache-2.0 | **Version**: v0.1.19 (2026-11-21), `gh api` checked 2026-11-26

A Rust port of Graphify's code-graph engine, explicitly credited as such — "Graphify, ported to Rust. Plus memory... Graphicle is not affiliated with Graphify Labs" (README) — with an added agent-memory layer in the same binary. Maps a repository into a code graph and "remembers your project's docs, decisions and past agent sessions," giving cited excerpts (file + line) from both.

### Benchmarks (self-reported, `docs/benchmarks.md`, against named Graphify version)

Graphicle 0.1.11 vs. Graphify 0.9.100 (an older run; the README now labels its benchmark 0.1.17 vs. 0.9.108), one machine: first build of Kubernetes v1.37.1 (code-only graph) in 1 min 14s vs. 29 min 18s (23.9×); across 13 codebases, 3.4–23.9× less build time in 34 of 39 measurements (Graphify was faster only on no-change incremental updates, where it "now stops early"). On agent memory (LoCoMo-10, pre-release build, one open model — Qwen3.8-27B — as every system's reader/judge): 87.7 accuracy, level with Hindsight 0.10.2 (87.3) and above Mem0 OSS 2.2.1 (81.9), at ~12 model calls per conversation against 160 (Hindsight) and 332 (Mem0).

### CC Integration

`graphicle setup` indexes the repo, builds the graph, and auto-connects Claude Code, Cursor, Codex, VS Code and Claude Desktop — one MCP server per agent; Claude Code additionally gets five tools and session capture, plus an `AGENTS.md` section and git hooks that keep the graph current after every commit.

### Adoption Considerations

**Strengths**: direct, benchmarked lineage from Graphify with a stated large speed advantage on both first build and incremental updates; folds agent memory into the same binary instead of requiring a second tool; `graphicle disconnect` reverses every file `setup` touched, with backups.

**Risks**: pre-1.0 (v0.1.19 as of 2026-11-26), very young (created 2026-10-14); all benchmark numbers are the vendor's own, against named-version competitors it chose, and the memory comparison uses a single open model as reader/judge for every system including competitors (disclosed, not independently confirmed); overlaps directly with Graphify, and for the memory half with every cross-agent memory tool in [CC-memory-tooling-landscape.md](CC-memory-tooling-landscape.md) — pick one per role.

Cross-ref: [Graphify](#graphify-safishamsi) above — the engine Graphicle ports; [CC-memory-tooling-landscape.md](CC-memory-tooling-landscape.md) — cross-agent memory tools, for the memory half of Graphicle's scope

---

## Code-Review-Graph (tirth8205)

**Repo**: [tirth8205/code-review-graph][code-review-graph] | **Stars**: 32,956 (checked 2026-11-26) | **License**: MIT | **Version**: v2.4.0 (2026-11-11)

Persistent structural knowledge graph of codebases via tree-sitter AST parsing. Computes "blast radius" of changes — which functions, classes, and files are affected — to provide AI assistants with precisely scoped review context.

### Key Claims

- **~63x median per-question token reduction** across the same 6 repositories (358x maximum, one repository; self-reported README benchmark, checked 2026-11-26); the earlier 8.2x and 49x figures are no longer in the README
- **0.69 average impact F1** against graph-derived ground truth; the README calls its recall of 1.0 a circular upper bound, so the earlier "100% recall" claim no longer holds
- **Sub-2s incremental updates** (re-parses only modified files)

### CC Integration

`code-review-graph install` auto-configures Claude Code (plus Cursor, Windsurf, Zed, Continue, OpenCode, Antigravity). Exposes 30 MCP tools by default per the current README (checked 2026-11-26; earlier text said 22):

- Impact radius computation
- Token-optimized review context generation
- Graph querying (callers, callees, test coverage)
- Semantic search across codebase entities

### Language Support

Python, TypeScript, JavaScript, Go, Rust, Java, C, C++, Ruby, C#, Kotlin, PHP, Swift, Scala, Lua, Elixir, Dart, R, Jupyter notebooks (unverified: the earlier "19 languages" count is not in the current README; it also documents custom grammar mapping via `languages.toml`).

### Architecture

- **Storage**: SQLite in `.code-review-graph/` — no external dependencies
- **Parsing**: tree-sitter grammars for structural extraction
- **Monorepo optimized**: reduces review context from 27,700+ files to ~15 files

### Adoption Considerations

**Strengths**: Complementary to graphify (structural blast-radius vs. semantic knowledge graph). Zero external dependencies (SQLite-only). One-command multi-editor install. Research-grade recall claims.

**Risks**: Token reduction claims are self-reported (no independent benchmark). Overlaps with graphify's AST extraction layer. Early stage.

Cross-ref: [repo-to-docs-tools-landscape.md](../non-cc/knowledge-management/repo-to-docs-tools-landscape.md) — related code understanding tools

---

## Qodo (qodo-ai)

**Cross-repo review**: [docs.qodo.ai governance][qodo-crr]

A code-review platform, formerly CodiumAI (the Qodo name was announced on 2024-09-30 in a [rename post][qodo-rename] whose footer still names CodiumAI Inc.,
read 2026-12-25), whose cross-repo review feature is relevant here. Its two open repos (`open-aware`, `agents`) are under [Not included](#not-included).

| Feature | What it is |
|---|---|
| **cross-repo code review** | Governance feature: traces a PR's impact bidirectionally across *related* repos (Code / Service / Data / Pipeline relationships) to surface breaking changes — a signature change, API-contract shift, or schema evolution — that single-repo review misses. Findings appear inline, tagged "Cross-repo". |

### Key Differentiator

Code-Review-Graph (above) computes structural blast radius **within one repo**; Qodo's cross-repo review extends impact tracing **across repository boundaries** (shared libraries, API contracts, schemas).

### Adoption Considerations

**Strengths**: cross-repo review fills a gap no AST-blast-radius tool here covers.

**Risks**: cross-repo review is a paid/enterprise feature. Adoption figures not independently verified here.

Cross-ref: [CC-official-plugins-landscape.md](../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md) — the first-party `/code-review` plugin

---

## codebase-memory-mcp (DeusData)

**Repo**: [DeusData/codebase-memory-mcp][codebase-memory-mcp] | **Docs**: [deusdata.github.io][codebase-memory-mcp-docs] | **Stars**: 49,981 (read 2026-12-13) | **License**: MIT | **Version**: v0.13.0 (2026-12-09; read 2026-12-13)

Single static binary that builds a persistent code knowledge graph for agents — no runtime dependencies, no external API. Combines 165 vendored tree-sitter grammars (syntactic parse), a clean-room hybrid-LSP type-resolution layer (Python, TypeScript/JavaScript, PHP, C#, Go, C, C++, Java, Kotlin, Rust, Ruby, Perl per the README, read 2026-12-08), and bundled `nomic-embed-code` embeddings (semantic search) into a SQLite-backed graph of typed nodes (Function, Class, Route) and edges (CALLS, IMPORTS, HTTP_CALLS).

### CC Integration

| Surface | Mechanism |
|---------|-----------|
| **MCP server** | 17 tools — `index_repository`, `search_graph`, `trace_path`, `query_graph` (Cypher-like read-only), `get_architecture`, `detect_changes`, `manage_adr`, `ingest_traces` |
| **PreToolUse hook** | Non-blocking; observes Grep/Glob/Bash and adds matching graph symbols (README, read 2026-12-08) |
| **Auto-config** | `install` wires up Claude Code, Codex, Gemini CLI, Zed, OpenCode, Aider + others (46 automatic or conditional client surfaces per the README, checked 2026-11-26; PreToolUse hook for CC; SessionStart reminders for the rest) |

### Key Features

- **Token claim**: the README now cites the project's own 31-repository preprint ([arXiv 2603.27277][cbm-preprint]): "10× lower token use" and "2.1× fewer tool calls" than file-by-file exploration, measured March 2026. The earlier 99.2% figure no longer appears in the README (read 2026-12-08)
- **Change-aware test selection (experimental)**: `test-impact select` picks tests from static reachability, changed tests and per-test coverage, and gives reasons; `test-impact publish` builds the baseline; `detect_changes` with `scope: "tests"` exposes it over MCP. Narrowing supports only C/C++ code with the repo's test conventions, and missing or stale evidence widens the selection or returns `run_all`
- **CBM Lens**: an optional browser companion in open beta (v0.0.1): source reader, architecture and call-path maps, coverage gaps, ADRs, and chat with a local model that it downloads only after you enable it. The README calls the MCP server "the core of the project"
- **165 languages** per the README badge; Linux kernel (~28M LOC) indexed in ~3 min, sub-ms queries
- **Install**: one-line `curl … | bash`, plus AUR / Homebrew / PyPI / npm; macOS / Linux / Windows

### Adoption Considerations

**Strengths**: Zero-dependency single binary (vs graphify's PyPI + LLM calls). Bundled local embeddings — semantic search with no API cost or data egress. Broadest language coverage in this category.

**Risks**: The token figures come from the authors' own preprint, with no independent benchmark. Hybrid-LSP type resolution is a clean-room reimplementation (12 language families listed). Test selection is experimental and limited to C/C++. Overlaps graphify and Code-Review-Graph on the AST/graph layer. Early stage (v0.x).

Cross-ref: Graphify and Code-Review-Graph above — same code→graph category; Serena below — live-LSP alternative

---

## CodeGraph (colbymchenry) and SpannerCG

**Repo**: [colbymchenry/codegraph][codegraph] | **Stars**: 81,225 (read 2026-12-26) | **License**: MIT (`LICENSE` file) | **Version**: v1.6.7 (2026-11-30; read 2026-12-26)

A local code knowledge graph for coding agents. `codegraph init` builds a `.codegraph/` index for the project (a SQLite database, per the README), and a file watcher, on by default, updates it on every change. Agents query it over the Model Context Protocol (MCP); the README's benchmark has them use its `codegraph_explore` tool. `codegraph install` configures Claude Code, Cursor, Codex CLI, opencode, Gemini CLI, GitHub Copilot and other agents, and `codegraph uninstall` reverses that (README, read 2026-12-22). The [nanolize][nanolize] README credits codegraph with building its repository structure index (§ Acknowledgement, read 2026-12-26).

### Benchmarks (self-reported, README, read 2026-12-26)

Claude Code, headless, on Claude Opus 4.8, answered one architecture question on each of seven open-source repositories, with and without the graph, at the median of four runs per arm (re-measured 2026-08-05). With the graph it averaged 88% fewer tool calls, 62% fewer tokens and 44% lower cost, and read no files. The README's headline line also claims 53% faster (wall-clock time). The spread is wide: 71% and 78% cheaper on VS Code and Excalidraw, 13% on Django, about even on Gin. The README also states the cost on the other side, from a separate campaign (three turns per session, Claude Sonnet 5, four runs per arm): CodeGraph left on average about 80% more retrieved text in the context window at the end, ranging, per its [linked measurement file][codegraph-residual], from 7% to 276% more by repository (VS Code, the largest gap: 67k against 18k tokens), because each answer arrives as one large block that stays there.

The README says the `codegraph` CLI is blocked in both arms, by a sanitized `PATH` plus a `PreToolUse` hook, and that "without that block the control arm is not a control". On an unblocked harness, the authors report, the without-graph agent found the CLI and reached CodeGraph through Bash in 26 of 28 runs, distorting the comparison in both directions; earlier published figures were produced without the block. In the reported run all 28 without-graph runs tried the CLI and all 28 were blocked (read 2026-12-26).

The README also claims that re-indexing on change is 2–7× faster than "the fastest competing indexer" on medium and larger repositories, across a benchmark of 31 repositories and 30 languages; that sentence does not name the competitor (read 2026-12-26).

### SpannerCG: one shared graph for a team

[cloudspannerecosystem/spannercg][spannercg] is derived from CodeGraph, per its README; its MIT `LICENSE` carries both Google LLC's and Colby Mchenry's copyright. 4,260 stars, tag v0.1.19 with no GitHub releases, created 2026-11-30, 4 contributors (GitHub API, read 2026-12-29).

- **Model**: a platform team indexes each repository once and publishes its graph to a shared Cloud Spanner instance (Enterprise edition, autoscaling between 1 and 3 nodes; a Terraform setup is included). Engineers' agents read that graph with no local indexing; each engineer needs the `roles/spanner.databaseReader` role. A repository commits only a small `spannercg.json` (repository ID and exclude patterns).
- **Precision**: SCIP Code Intelligence Protocol (SCIP) index files built in CI give compiler-verified references for TypeScript/JavaScript, Python, Java, Kotlin, C#, Go, Rust, Ruby and C/C++; other languages fall back to best-effort name matching.
- **Install**: a Claude Code plugin marketplace (`spannercg@spannercg`), plus Antigravity and Codex plugins; or the npm CLI `@google-cloud/spannercg`, whose installer configures MCP for Claude Code, Cursor, Codex CLI, opencode, Hermes Agent, Gemini CLI, Antigravity and Kiro. Agents call the `spannercg_explore` tool.
- **Local option**: Spanner Omni in Docker, without a Google Cloud project.
- **Status**: the GitHub organization calls itself "a community contributed and supported ecosystem around Cloud Spanner". The npm scope and the copyright are Google's, but the README, the organization description and the repository's homepage link (the Spanner Graph docs overview) do not say it is an official Google Cloud product.

### Adoption Considerations

**Strengths**: CodeGraph is widely adopted and states the limits of its own benchmark, including the context cost. SpannerCG serves one central graph to a whole team, with no local index, and controls access through Google Cloud Identity and Access Management (IAM).

**Risks**: All benchmark numbers are the author's own; the headline figures use one question per repository on one model. The README's feature table says "100% Local" and "No data leaves your machine", yet the tool sends anonymous usage statistics that the installer asks about; per the README they exclude code, paths and queries, and `codegraph telemetry off`, `CODEGRAPH_TELEMETRY=0` or `DO_NOT_TRACK=1` turn them off. On freshness, the README says "The index is never stale", yet it also describes a debounce window (default 2000 ms, set by `CODEGRAPH_WATCH_DEBOUNCE_MS`) during which tool responses flag still-pending files with a staleness banner. The README gives both 300 ms (after a lone save) and a 2000 ms default; the source shows the window is adaptive, 300 ms when at most two files are pending and the full debounce otherwise ([`src/sync/watcher.ts`][codegraph-watcher], v1.6.7, read 2026-12-26). It also says that on large TypeScript or Vue repositories some synthesized callback and event edges can lag further, with the rebuild interval set by `CODEGRAPH_SYNTH_MIN_INTERVAL_MS` (range 1 s to 24 h), and that "tool output doesn't say so" (read 2026-12-26). The first-listed install pipes a script into the shell (`curl … | sh`). SpannerCG was created on 2026-11-30 and has four contributors, its README names no users, and it needs a Spanner Enterprise edition instance or a local Spanner Omni container.

Cross-ref: Graphify and codebase-memory-mcp above — same local code-to-graph category

---

## cocoindex-code (cocoindex-io)

**Repo**: [cocoindex-io/cocoindex-code][cocoindex-code] | **Stars**: 2,996 (checked 2026-11-26) | **License**: Apache-2.0 | **Version**: v0.2.44 (2026-11-25)

A lightweight embedded **semantic code-search** CLI (`ccc`) built on the Rust [CocoIndex](../non-cc/context-memory/cocoindex-analysis.md) engine — natural-language queries over a codebase with a self-reported ~70% token saving vs file reading. tree-sitter AST chunking across 28+ languages, embeddings via local SentenceTransformers or 100+ providers (LiteLLM), incremental re-indexing of changed files only, and LMDB embedded storage (no external service).

### CC Integration

| Surface | Mechanism |
|---------|-----------|
| **Skill (recommended)** | `ccc` skill via `npx skills add cocoindex-io/cocoindex-code`; the repo is also a Claude Code plugin marketplace (`.claude-plugin/marketplace.json`) |
| **MCP server** | `ccc mcp` — exposes code search to Claude Code, Codex, OpenCode |

### Adoption Considerations

**Strengths**: embeddings-based *semantic* search (vs the typed-graph approach of codebase-memory-mcp / Code-Review-Graph); embedded + incremental; a thin agent-integration layer over CocoIndex's Rust core. **Risks**: ~70% token-saving is self-reported (no independent benchmark); early stage (v0.x); embedding quality/cost depends on the chosen provider.

Cross-ref: [cocoindex-analysis.md](../non-cc/context-memory/cocoindex-analysis.md) — the parent CocoIndex ETL/indexing engine; codebase-memory-mcp above — embedded typed-graph alternative

---

## Serena (oraios)

**Repo**: [oraios/serena][serena] | **Stars**: 31,731 (checked 2026-11-26) | **License**: split per component, not MIT overall: the Serena application is GPL-3.0-or-later, only the bundled SolidLSP is MIT (`LICENSE` "Serena Licensing Overview") | **Version**: v2.1.0 (2026-10-19)

LSP-based semantic coding toolkit — "an IDE for your agent." Unlike the AST/graph tools above (which precompute a graph), Serena drives live language servers via the Language Server Protocol, giving agents symbol-level operations: find symbol, find references, type hierarchy, rename/move refactor, safe delete, and diagnostics — atomic cross-file edits instead of text-replace guesswork.

### CC Integration

| Surface | Mechanism |
|---------|-----------|
| **MCP server** | 20+ symbol-level tools, configured as a launch command in CC. In a harness like CC the overlapping file/search/shell tools are often disabled, leaving Serena's semantic tools |
| **Memory** | Project memory files for long-lived workflows |
| **Install** | `uv tool install -p 3.13 serena-agent` then `serena init` |

### Key Features

- **40+ languages** via open-source language servers (Python, TS/JS, Go, Rust, C/C++, C#, Java, Kotlin, Scala, …); optional paid JetBrains backend
- Symbol-level retrieval/edit "especially in larger and more complex codebases"
- Free and OSS; reuses LLMs you already have

### Adoption Considerations

**Strengths**: Live LSP semantics (always current, no index to rebuild) vs the precomputed-graph approach of graphify / Code-Review-Graph / codebase-memory-mcp. Most-starred tool in this category. Symbol-aware refactors agents can't safely do via text edits.

**Risks**: Per-language LSP setup adds moving parts. Overlap with CC's built-in tools means the payoff is mainly in larger codebases. No headline token-reduction metric — efficiency comes from precise symbol queries, not corpus compression.

Cross-ref: [CC-official-plugins-landscape.md](../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md) — previously only named there (partner marketplace); analyzed here

---

## ast-grep MCP (ast-grep)

**Repo**: [ast-grep/ast-grep-mcp][ast-grep-mcp] | **Stars**: 500 (checked 2026-11-26) | **License**: MIT | **Version**: unreleased (main branch)

Experimental MCP wrapper around the [ast-grep][ast-grep] Rust structural search/rewrite CLI. Exposes tree-sitter AST pattern matching to agents so they search by *syntax structure* (functions, classes, imports, call shapes) instead of text — fewer false positives than Grep, and structure-preserving rewrites.

### CC Integration

| Surface | Mechanism |
|---------|-----------|
| **MCP server** | 4 tools — `dump_syntax_tree`, `test_match_code_rule`, `find_code`, `find_code_by_rule` (YAML rules) |
| **Runtime** | Python + FastMCP; `uvx --from git+https://github.com/ast-grep/ast-grep-mcp`; JSON client config (CC / Cursor / Claude Desktop) |

### Key Features

- Structural patterns across JS/TS, Python, Rust, Go, Java, C/C++, C# and more (custom languages supported)
- **~75% fewer tokens** with the text output format vs JSON metadata
- `dump_syntax_tree` lets the agent learn a language's node types before writing a pattern

### Adoption Considerations

**Strengths**: Lightweight and on-demand — no index to build (vs the persistent-graph tools above). Precise structural search/rewrite; pairs well with a graph tool for navigation plus a pattern tool for edits.

**Risks**: Experimental, no tagged releases, low star count (the parent ast-grep CLI is mature; the MCP wrapper is early). Requires writing ast-grep patterns / YAML rules to get full value.

Cross-ref: complements the persistent-graph tools above (search/rewrite vs navigation)

---

## tgrep (microsoft)

**Repo**: [microsoft/tgrep][tgrep] | **Stars**: 3,521 (checked 2026-11-26) | **License**: MIT | **Version**: v1.2.9 (2026-11-25)

Trigram-indexed grep with a client/server architecture, built to search large codebases locally faster than plain regex scanning. A trigram index narrows each query to candidate files before the regex engine verifies matches, so tgrep skips reading files that cannot match.

### How It Works

- **Server mode** (`tgrep serve .`) builds a hybrid mmap-plus-mutable-overlay index and watches the filesystem asynchronously; clients connect over JSON-RPC 2.0 on a TCP loopback port
- **Without a server**, `tgrep index .` builds an on-disk index that searches use directly; with neither, tgrep falls back to a full filesystem scan (like plain grep) and warns on stderr
- **`--no-index`** forces a fresh-disk read when a search must reflect files changed since the last index build
- **Built into GitHub Copilot CLI** to power its grep searches across large repos

### Performance (self-reported)

Per its own `BENCHMARKS.md` (August 24, 2026 sweep): tgrep beat ripgrep in 17 of 18 repo/platform combinations, with speedups from 0.93× to 51.9×, measured as client/server search latency with the index already built (not indexing time) — no independent benchmark exists.

### Adoption Considerations

**No first-party Claude Code integration.** `install-agent.sh`, the official agent installer, wires only **Codex** and **pi** (`--agent codex,pi`) — it does not target Claude Code (README and installer re-checked 2026-11-26). A Claude Code user can still run tgrep as a faster local `grep`/`rg` substitute via Bash, or hand-wire its stdio MCP server into `.mcp.json` the way any other MCP server is added, but neither path is documented or maintained by the project itself.

**Strengths**: a pre-built index makes repeat searches on large repos far faster than a cold ripgrep scan; Microsoft-maintained with active CI and a fast release cadence (v1.2.9 as of 2026-11-25).

**Risks**: the index can lag filesystem changes between refreshes (mitigated by `--no-index` at the cost of speed); the speedup benchmark is self-reported; no CC-native install path.

Cross-ref: ast-grep MCP above — structural AST search vs. tgrep's indexed regex/text search; both are on-demand, with no persistent knowledge graph

---

## zg / zvec-grep (zvec-ai)

**Repo**: [zvec-ai/zvec-grep][zvec-grep] | **Stars**: 4,384 (checked 2026-11-26) | **License**: Apache-2.0 | **Version**: v0.3.1 (2026-11-18)

Local-first search layer that unifies ripgrep (exact/regex), BM25 (lexical ranking), and vector search (semantic) behind one interface, "for humans and agents." Built on [zvec][zvec] (Alibaba's vector engine); the documented implementation is TypeScript/Node.js ≥22 (npm), with a separate Rust implementation developed in the repo's `rust/` subdirectory.

### CC Integration (first-party, direct)

`zg --install --target claude` configures Claude Code specifically — it manages `~/.claude.json`, `~/.claude/settings.json`, and `~/.claude/CLAUDE.md` (honoring a `CLAUDE_CONFIG_DIR` override), adds a managed `zvec_grep` MCP entry, local MCP tool approval, and search guidance. The same installer also targets Codex, Qwen Code, Qoder, OpenCode, Cursor, GitHub Copilot, and VS Code.

### Default Agent Toolset

| Tool | Use it when |
|---|---|
| `zvec_grep_search` | The answer is workspace-grounded and wording/location is unknown, or semantic/fuzzy/relationship/chronology/cross-file synthesis is required |

Agents are steered to use native grep/rg for exact lookups (a known word, quote, filename, key) and `zvec_grep_search` for everything else — the two are complementary, not a full grep replacement.

### Adoption Considerations

**Strengths**: unlike tgrep above (no CC target at all) and ast-grep MCP (manual JSON client config only), zg ships a documented `zg --install --target <name>` installer (the README example shows `--target opencode`; a `--target claude` option was not re-confirmed on 2026-11-26, unverified) that writes CC's own config files directly; combines exact, lexical, and semantic retrieval in one local index rather than requiring a separate vector DB; broad multi-agent install coverage (8 named harnesses/IDEs).

**Risks**: young (repo created 2026-07-10); the dual TS/Rust implementation is a maintenance surface to watch; no independent benchmark of its own retrieval-quality claims (the repo carries internal `zg-retrieval-metric-review.md` / `zg-retrieval-only-sweqa20-design.md` design docs, not third-party validation).

Cross-ref: cocoindex-code above — the other embeddings-based semantic search tool in this doc; zg adds exact ripgrep + BM25 lexical ranking in the same local index rather than embeddings alone

---

## XERJ (xerj-org)

**Repo**: [xerj-org/xerj][xerj] | **Stars**: 25,607 (`gh api` read 2026-12-07; 21,600 on 2026-11-26; GitHub's Trendshift badges label it "#1 Rust Repository of the Day/Week") | **License**: Apache-2.0 | **Version**: v1.0.0-rc.105 (2026-11-23, still the latest release on `gh api` read 2026-12-07)

Local-first, Elasticsearch-API-compatible search engine and MCP server: one Rust binary indexes code, docs, logs, JSONL/CSV and PDFs for BM25 full-text, vector and hybrid search. Its flagship coding-agent use case is **reference coding** — `xerj autoindex` clones and indexes the open-source repos closest to a task so a coding agent reuses how they solved the same problem instead of writing from memory.

### CC Integration

`xerj init` wires Claude Code and Cursor directly (MCP + an installed skill), one command. Also exposes an MCP recipe for agent memory (`/memory`) and a batch-search tool (`xerj_batch_search`).

### Benchmarks

The README's own "controlled study" reports a 2.7× cut in a coding agent's output tokens on a reference-coding task at the same 16/16 solve rate, plus "roughly 5x in everyday work" from field reports. The README does not state, and this doc did not independently verify, the more specific claim (from the social post that queued this entry) that the gain holds only on libraries the agent hasn't seen before and disappears on popular/well-known code. A separate, optional small model, **XERJ Query-1** (off by default), answers questions by running a short program over facts the user wrote into the store rather than retrieving-then-generating; on the project's own 160-question test it reports 1 wrong answer (124 right, 35 declined) vs. 9–15 for "RAG with Opus 5.5," (RAG = Retrieval-Augmented Generation) at a self-reported $42 vs. $13,400–$694,000 per million questions. Query-1's training/eval data are not public, so this number can't be independently replicated.

### Adoption Considerations

**Strengths**: Elasticsearch-compatible API lowers migration friction for teams already on that query shape; single binary, no JVM; default embedder is lexical/offline, with an opt-in ~90MB neural embedder; explicit `xerj init` path for Claude Code and Cursor.

**Risks**: very young (repo created 2026-06-30) for an 18.8k-star project — the Trendshift badges corroborate a real, fast-growing GitHub trend rather than confirming the count is organic, but adoption/maturity signals (issue backlog, release cadence) are worth checking independently; XERJ Query-1's accuracy claim can't be replicated without its training/eval data; the "no gain on popular code" nuance is unverified against the README.

Cross-ref: [zg / zvec-grep](#zg--zvec-grep-zvec-ai) above — the other hybrid lexical+vector search tool with a first-party Claude Code installer; [CC-memory-tooling-landscape.md](CC-memory-tooling-landscape.md) — for XERJ's agent-memory recipe specifically

---

## jevgrep (dzhng)

**Repo**: [dzhng/jevgrep][jevgrep] | **Stars**: 3,270 (1,848 on 2026-09-30; `gh api`, checked 2026-11-26) | **License**: MIT (confirmed against
`LICENSE`) | **Version**: latest tag v0.8.5, latest GitHub Release v0.8.0 (2026-10-01) (provider selection requires 0.3.0+), pushed 2026-11-12
(`gh api`, 2026-11-23; 2026-09-29 at the 2026-09-30 read)

A CLI (`jg`) that answers a natural-language question about a repository ("Where is
authentication checked before a request reaches a handler?") with a compact file list, selected
source excerpts with line references, and declaration/call locations — a starting point for a
coding agent, not a generated answer. It uses [Jev][typesafe-jev-code] to judge relevance across
folders, files, and declarations; a bundled agent skill (`jg skill`, via the
[Vercel `skills` CLI][skills-cli]) teaches Claude Code, Codex, and OpenCode to call it. Declaration
parsing covers Python, TypeScript/JavaScript, Go, and Rust; other text falls back to a generic
mode. Requires a key for Vercel AI Gateway, TypeSafe, OpenRouter, OpenCode Zen, or a custom
TypeSafe-compatible endpoint.

### What jevgrep measured

Its own ten-task SWE-bench comparison (frozen package, exact public skill): both with and without
jevgrep, **8 of 10 tasks solved**; total agent cost fell from $7.62 to $5.44, a measured 28.6%
reduction (rounded to "~30%" in its README banner), excluding Jev's own cost. A later rerun that
*includes* Jev's cost reports 25.8% lower total cost at the same 8/10 solve rate. These are the
project's own single-run measurements, not an independent replication, and the README says so:
"single-run observations do not establish statistical equivalence or a speed improvement."

### Scoring a searcher on your own history

Design lens — Lindenberg's *The Searcher and the Writer* (LinkedIn, 2026-10-03; `linkedin.com/pulse/searcher-writer-andré-lindenberg-ibbzc`; LinkedIn — not link-checked) argues that splitting search from writing lets you tell "search returned the wrong files" from "the writer misread the right ones". His test for any searcher, jevgrep or a Haiku subagent: take about twenty recent fixes, write the question each one answered from its ticket rather than its diff, run it against the commit before the fix, and score two things, whether the files the fix touched came back and how much else came with them. A searcher that builds no index can query an old commit as easily as today's. The 20-fix protocol is his own practitioner method (single source), not jevgrep's. His motivation is Cognition's own observation that its agents often spent more than 60% of a first turn retrieving context, and that it tuned its search model for precision because noise in the main agent's context hurt more than a missed file ([Cognition: SWE-grep][swe-grep], 2025-10-16, read 2026-11-23). His other jevgrep claims (a 2,761-file repository taking about a minute per query; a skill that went uncalled in one issue) were not checked against the repo's issues here and are omitted.

### Adoption Considerations

**Strengths**: ships an installable agent skill rather than requiring hand-written prompting
instructions; supports five provider backends, so it is not locked to a single paid API; default
filtering excludes hidden/dependency/binary/credential files from what it sends to Jev.

**Risks**: still young (repo created 2026-09-26); the only reported comparison is a 10-task SWE-bench
sample; depends on Jev (or an alternative provider) for every relevance judgment, so an outage or
missing key blocks the search rather than degrading gracefully.

Cross-ref: [system-1-decision-models-landscape.md § Tools built on Jev][decision-models-landscape-code]

---

## Repomix & code2prompt (repository packers)

A distinct sub-category: one-shot **context export** rather than a live MCP graph. Both flatten a repo into a single LLM-ready artifact with token counting, for pasting into a chat or seeding an agent's first turn.

### Repomix (yamadashy)

**Repo**: [yamadashy/repomix][repomix] | **Stars**: 29,447 (checked 2026-11-26) | **License**: MIT | **Version**: v1.19.0 (2026-11-08)

Packs a repository into one AI-friendly file (XML / Markdown / JSON / plain text), respecting `.gitignore` and scanning for secrets via Secretlint. `--compress` uses tree-sitter to keep classes/functions/interfaces and drop bodies — **~70% token reduction** while preserving structure. Reports per-file and repo-wide token counts (`o200k_base` / `cl100k_base`). **CC integration**: MCP server (`pack_codebase`, `pack_remote_repository`, `read_repomix_output`, `grep_repomix_output`, …) plus official CC plugins — `repomix-mcp`, `repomix-commands`, `repomix-explorer` via `/plugin marketplace add yamadashy/repomix`. Run with `npx repomix@latest`.

### code2prompt (mufeedvh)

**Repo**: [mufeedvh/code2prompt][code2prompt] | **Stars**: 7.4K | **License**: MIT | **Version**: v4.2.0 (2025-12-11)

Rust CLI that renders a codebase into a single prompt with a source tree, Handlebars templating, git integration, and token counting. Ships an MCP server and a Python SDK (`pip install code2prompt-rs`); also `cargo install` / Homebrew.

### Adoption Considerations

**Use when**: you want a deterministic, whole-repo snapshot for a one-off question, an agent's first turn, or a non-CC LLM — no server to run. **Prefer the graph/LSP tools above** (codebase-memory-mcp, graphify, Serena) for repeated, large-codebase work, where re-sending a packed corpus every turn would blow the context budget. Repomix's `--compress` and these packers are complementary to RTK (output-side), in the [main tooling landscape](CC-community-tooling-landscape.md).

## Floorplan (haydenschmitty)

**Repo**: [haydenschmitty/floorplan][floorplan] | **Stars**: 6,930★/636 forks (`gh api`, checked 2026-11-26) | **License**: MIT | **Version**: floorplan--v0.11.0 (GitHub Release, 2026-11-18)

A different category from the graph/LSP/search/packer tools above: Floorplan asks Claude Code or Codex to read a codebase and draw an **interactive, zoomable visual map** — parts, files and web requests, each given a plain-English name, with every connection shown, including requests that cross from a frontend repo to a backend repo. It runs locally, updates incrementally (re-reading only what changed), and exports a map as one self-contained HTML file. Two features go beyond mapping: a **Health check** that flags classic AI-assisted-app mistakes (secrets committed to code, open Supabase tables, permissive Firebase rules, fakeable Stripe webhooks, sign-in-less endpoints) with a ready-to-paste fix per finding, and a **Recent work** view that highlights exactly which map nodes the agent's last changes touched and why. It can also draw a **blueprint** — the same map shape, dashed to mark it as a plan — from a PRD or spec for work not yet built.

The project's own README distinguishes itself from two similar tools it names directly: [Archify](#archify-tt-a1i) (any of 10 diagram types, including non-code processes, for Claude Code/Codex/Cursor/OpenCode) and [Understand Anything][understand-anything] (a full code knowledge graph down to functions, for Claude Code/Codex/Cursor/Copilot/Gemini CLI) — Floorplan's own framing is "understand and check an app you own" versus "draw a diagram" (Archify) or "study a large codebase function by function" (Understand Anything); it positions itself as complementary to both rather than a replacement. **Caveat**: at two weeks old (created 2026-10-27) this is an early-stage project with no independent review found.

## Archify (tt-a1i)

**Repo**: [tt-a1i/archify][archify] | **Stars**: 115,337★/7,938 forks (`gh api`, read 2026-12-29) | **License**: Apache-2.0, with a historical MIT file (see below) | **Version**: v3.5.0 (2026-12-27); created 2026-04-15, last push 2026-12-29 (read 2026-12-29)

The repo describes itself as turning an idea, plan or codebase into an interactive diagram or a one-page answer, with 10 diagram types, an Architecture Diagnosis, a story video and PR walkthroughs, shipped as an Agent Skill for Claude Code, Codex, Cursor and others (the project's own description). It is the diagram sibling of [Floorplan](#floorplan-haydenschmitty).

- **New in v3.5.0** ([changelog][archify-changelog], read 2026-12-29): an MCP server with no dependencies, `archify mcp`, with eight tools over stdio; saving the standalone HTML directly from the viewer's editor; an in-browser Mermaid editor; Claude Code plugin and marketplace manifests, with npm packages, an MCP Registry entry and a Homebrew tap described as prepared; and faster layout, which the project puts at about 24% on medium architecture diagrams.
- **Licence files.** `LICENSE` is the Apache License 2.0. `LICENSE-MIT` is an MIT notice with two copyright lines, tt-a1i (2026) and Cocoon AI (2025). `NOTICE` says the project is Apache-2.0 apart from files that say otherwise, that a separately versioned DeepSeek Harness adapter stays MIT, and that code received under MIT up to an earlier commit stays available under its original terms. It also says Archify originated from Cocoon-AI/architecture-diagram-generator, so the MIT file is kept for that history (all three files read through `gh api`, 2026-12-16).
- **Caveat.** The star count is large for a project eight months old. The reasons for the growth were not examined, so read it as reach, not as measured quality. The project pages read here measure no benefit for agents.
- **Concept and trajectory.** Concept: let the agent draw its own architecture and review diagrams as a skill, instead of describing them in prose. Trajectory: it originated from an earlier MIT-licensed diagram generator, was relicensed from MIT to Apache-2.0 for new work, and still ships releases; the direction after that is unknown.

## sem (Ataraxy Labs)

**Repo**: [Ataraxy-Labs/sem][sem] | **Stars**: 3,690 (`gh api`, read 2026-12-14) | **License**: Apache-2.0 per the GitHub API; the README says "MIT OR Apache-2.0" and both licence files exist | **Version**: v0.30.1 (2026-11-10), last push 2026-11-28

A command-line tool on top of Git that parses code with tree-sitter and diffs at the level of entities (functions, classes, methods) instead of lines. It also answers "who calls this" (`sem find --callers`) and "what does this change touch" (`sem impact`), and can produce a review certificate for a commit range.

### CC Integration

On macOS and Linux, `sem config setup` registers a Claude Code `UserPromptSubmit` hook and a tool hook around Edit, Write and MultiEdit; per the README, after an edit it tells the agent which sibling implementations it left untouched, which callers still use a changed signature and which tests reach the change, and stays silent otherwise. Setup edits `~/.claude/settings.json` and backs it up first. A separate script checks user-defined "promises" after each edit. Cloud queries are opt-in per repo (README, read 2026-12-14).

### Adoption Considerations

- **Evidence level:** documented and shipped; no measured benefit for agents is reported by the project, and no independent user was checked here.
- **Overlap:** the callers and impact queries overlap with [Graphify](#graphify-safishamsi) and [Code-Review-Graph](#code-review-graph-tirth8205); the distinct part is the post-edit hook that pushes the answer to the agent unprompted. **Trajectory:** from line diffs to entity-level diffs surfaced automatically to the agent after each edit.
- **Estate follow-up:** trying it in a code-review skill is tracked in [qte77/claude-code-plugins#347](https://github.com/qte77/claude-code-plugins/issues/347).

## Grep vs. semantic search for coding agents

Canonical home in this corpus for the question "why do agent harnesses default to grep, and when does it
fail?" Other docs point here rather than restate it. Evidence level is marked per item; vendor
statements are vendor claims, not independent measurements.

### What the harnesses say (documented, first-party)

- **Anthropic** (engineering post, 2025-09-29, [effective context engineering][ctx-eng]): describes
  Claude Code as using "primitives like glob and grep" to navigate its environment, "effectively
  bypassing the issues of stale indexing and complex syntax trees". The same post concedes "runtime
  exploration is slower than retrieving pre-computed data" and suggests hybrid designs (some data
  retrieved up front, further exploration on demand). It gives no accuracy numbers. The Claude Code
  [how-it-works doc][cc-how] lists regex content search among its built-in tools; we found no
  stated rationale on that page (2026-11-18). Statements attributed to Claude Code's creator on social media about dropping an
  earlier vector-index design were not verified at a first-party page and are not relied on here.
- **Cline** (vendor position; blog, 2025-05-27, [why Cline doesn't index][cline-index]): argues that chunking breaks
  code logic, indexes go stale, and an embedding store is a second copy of the code to secure. The
  post contains no benchmark; it is a design argument.
- **Cursor** (blog, 2026-03-23, [fast regex search][cursor-regex]): says agents still need regular
  expression search because some queries can only be answered by matching text, and that "Most Agent harnesses,
  including ours, default to using ripgrep". Limit reported: ripgrep scans every file per query, and Cursor
  reports (vendor-reported) routinely seeing invocations over 15 seconds in large monorepos, so it built a
  sparse n-gram index for regex search (the same idea as tgrep above).

### Measured evidence for when grep falls short

| Evidence | Level | Finding (as of 2026-11-18) |
|---|---|---|
| Cursor, [Improving agent with semantic search][cursor-sem] (2025-11-06) | vendor claim, own benchmark | On its internal Cursor Context Bench, semantic search plus grep raised answer accuracy by 12.5% on average (range 6.5% to 23.5% by model) versus grep alone; in an online A/B test code retention rose 0.3% overall and 2.6% on codebases of 1,000+ files. The post's conclusion is that the two together do best. The benchmark and per-model numbers are not public. |
| Bellam, [arXiv 2610.33958][small-agents] (2026-10-25 v1, revised 2026-11-09) | paper, preprint | Nine open-weight models (Qwen3 0.6B to 32B, Gemma 4 E2B to 12B), 500 SWE-bench localization tasks: adding tools to grep raised function-level Acc@10 by +0.06 to +0.10 for the Qwen3 models up to 14B and the two small Gemma 4 models, not at all for Gemma 4 12B (which rarely submits), and +0.03 at Qwen3 32B (which the paper calls a near miss); the embedding index, not the code graph, carried most of the gain. Single author, one harness. |
| Qin and Xie, [Agent Retrieval Bench, arXiv 2607.24882][arb] (2026-07-27) | paper, preprint | 427 file-level samples over 25 repositories: "No single retrieval family dominates"; the paper reports no separate grep score, so it gives no direct grep-vs-embedding number. Logged agent trajectories missed every gold file on 27 to 35 percent of samples. |

### Measured evidence for when grep wins or matches

- Sen et al., [Is Grep All You Need? (arXiv 2605.15184)][grep-all] (2026-05-14): on a 116-question
  LongMemEval sample (conversation memory, not code), grep "generally yields higher accuracy than
  vector retrieval", but scores "depend strongly on which harness and tool-calling style is used"
  (custom harness plus the Claude Code, Codex, and Gemini CLI harnesses). Abstract-level reading;
  small sample, not peer reviewed.
- jevgrep (above) and Sepidband et al. (below) show the other direction of the same trade-off: a relevance
  model or code map on top of lexical search cut cost or raised localization, with single-run caveats.

**Reading across the evidence (our inference, not a source's claim).** The two index-favoring results that measure a grep-only baseline
(Cursor, Bellam) report gains over it; the grep-favoring result is in a non-code domain. None is a
controlled head-to-head across coding harnesses. Cursor reports larger gains on bigger codebases and
Bellam on smaller models, which is consistent with, but does not prove, harnesses defaulting to grep
for strong models on small-to-medium repositories. Treat "grep by default" as a design choice
(freshness, no index to secure, no setup) rather than a measured win; where it fails is documented
mainly by vendors with a retrieval product to sell, and independent coding-agent comparisons are
still thin.

Related: [programmatic-tool-calling-analysis.md § Tool use across model kinds][ptc-kinds] (tool-calling
benchmarks and tool-set size), [on-device-semantic-search-landscape.md][on-device] (the embedder and
vector-store layer).

## Research: do code maps help coding agents?

Sepidband et al. (York University, [arXiv 2611.07286][code-maps]) attached five code-map MCP servers of
their own (AST, call graph, dependencies, docs, and a hybrid; built on tree-sitter, jedi and SQLite
full-text search) to Claude Code via `--mcp-config`, with `claude-haiku-4-5` at low effort. Maps helped
*finding* code: the hybrid map raised fault-localization recall@10 on LinuxFLBench from 0.717 to 0.829
with fewer tokens. They did not reliably help *fixing* it: SWE-bench Pro resolution was 49.0% without a
map and 44.3–50.6% with one, though tokens fell. Each task ran once, on one model, and the treatment
bundles the map with a map-first workflow (including "a pre-tool-use hook that forces one map query
before native reads"). Aider's repo map and LSP tools were not tested. Code:
[`MelikaSepidband/How-Should-Agents-See-Code`][code-maps-repo] (no LICENSE file).

## Cross-References

- [CC-community-tooling-landscape.md](CC-community-tooling-landscape.md) — full cross-tool comparison + the rest of the CC tooling landscape
- [repo-to-docs-tools-landscape.md](../non-cc/knowledge-management/repo-to-docs-tools-landscape.md) — repo-to-docs generators
- [code-review-products-landscape.md](../non-cc/infrastructure/code-review-products-landscape.md) — standalone SaaS PR-review products (CodeRabbit, Greptile, Sourcery, …) moved out of this doc per #326

[graphify]: https://github.com/Graphify-Labs/graphify
[axiomcode]: https://github.com/AxiomCodeAI/axiomcodegraph
[graphicle]: https://github.com/Graphicle-AI/graphicle
[xerj]: https://github.com/xerj-org/xerj
[code-review-graph]: https://github.com/tirth8205/code-review-graph
[codebase-memory-mcp]: https://github.com/DeusData/codebase-memory-mcp
[codebase-memory-mcp-docs]: https://deusdata.github.io/codebase-memory-mcp/
[cbm-preprint]: https://arxiv.org/abs/2603.27277
[cocoindex-code]: https://github.com/cocoindex-io/cocoindex-code
[codegraph]: https://github.com/colbymchenry/codegraph
[codegraph-residual]: https://github.com/colbymchenry/codegraph/blob/main/docs/benchmarks/residual-context-occupancy.md
[codegraph-watcher]: https://github.com/colbymchenry/codegraph/blob/v1.6.7/src/sync/watcher.ts
[nanolize]: https://github.com/NVlabs/nanolize
[spannercg]: https://github.com/cloudspannerecosystem/spannercg
[serena]: https://github.com/oraios/serena
[ast-grep-mcp]: https://github.com/ast-grep/ast-grep-mcp
[ast-grep]: https://github.com/ast-grep/ast-grep
[repomix]: https://github.com/yamadashy/repomix
[code2prompt]: https://github.com/mufeedvh/code2prompt
[qodo-crr]: https://docs.qodo.ai/governance/cross-repo-code-review
[qodo-rename]: https://www.qodo.ai/blog/introducing-qodo-a-new-name-the-same-commitment-to-quality/
[tgrep]: https://github.com/microsoft/tgrep
[zvec-grep]: https://github.com/zvec-ai/zvec-grep
[zvec]: https://github.com/alibaba/zvec
[jevgrep]: https://github.com/dzhng/jevgrep
[swe-grep]: https://cognition.com/blog/swe-grep
[typesafe-jev-code]: https://docs.typesafe.ai/
[skills-cli]: https://github.com/vercel-labs/skills
[decision-models-landscape-code]: ../non-cc/reference/open-decision-models-landscape.md#tools-built-on-jev
[floorplan]: https://github.com/haydenschmitty/floorplan
[sem]: https://github.com/Ataraxy-Labs/sem
[archify]: https://github.com/tt-a1i/archify
[archify-changelog]: https://github.com/tt-a1i/archify/blob/main/CHANGELOG.md
[understand-anything]: https://github.com/Egonex-AI/Understand-Anything

## Not included

Entries removed under the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-21).

| Name | Reason | Date | Link |
|---|---|---|---|
| Qodo open-aware | 503 stars; last push 2025-10-29, outside the 12-month window (`gh api` 2026-11-21). Reassess: a commit or release in the last 12 months, plus 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/qodo-ai/open-aware> |
| Qodo agents (Commands Playbooks) | 122 stars; last commit on `main` 2025-10-06, outside the 12-month window (`gh api` 2026-11-21). Reassess: a commit or release in the last 12 months, plus 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/qodo-ai/agents> |
| papapitufo/atlas | Criterion 3: 813 stars, MIT, v0.6.0 on 2026-12-12, created 2026-12-07 (`gh api` 2026-12-14); no named independent users and no measured benefit. Concept kept: an `/atlas` command has Claude group code by purpose, a builder adds facts (imports, DB tables, git history), a commit timeline highlights what changed, and hooks log each Claude turn that edits code; it publishes a private Claude artifact by default (the copy contains code), `/atlas local` avoids that (README, read 2026-12-14). Same category as [Floorplan](#floorplan-haydenschmitty). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-14 | <https://github.com/papapitufo/atlas> |
| alex09x/prod-code | Criterion 3: 703 stars, v0.9.3 on 2027-01-01 (`gh api` 2027-01-01); its latencies and a retrieval-benchmark run (no baseline compared, ranking developed on the scored samples) are self-reported, and the README names no independent users. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2027-01-01 | <https://github.com/alex09x/prod-code> |

## Sources

Each tool cites its repository/docs inline via the reference-style link definitions above (Graphify, AxiomCode Graph, Graphicle, Code-Review-Graph, Qodo, codebase-memory-mcp, CodeGraph, SpannerCG, Serena, ast-grep MCP, tgrep, zg (zvec-grep), XERJ, jevgrep, Repomix, code2prompt, Floorplan). The grep-vs-semantic section cites Anthropic, Cline, and Cursor posts and four arXiv papers via the link definitions below.

[code-maps]: https://arxiv.org/abs/2611.07286
[ctx-eng]: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
[cc-how]: https://code.claude.com/docs/en/how-claude-code-works
[cline-index]: https://cline.bot/blog/why-cline-doesnt-index-your-codebase-and-why-thats-a-good-thing
[cursor-regex]: https://cursor.com/blog/fast-regex-search
[cursor-sem]: https://cursor.com/blog/semsearch
[small-agents]: https://arxiv.org/abs/2610.33958
[arb]: https://arxiv.org/abs/2607.24882
[grep-all]: https://arxiv.org/abs/2605.15184
[ptc-kinds]: ../non-cc/protocols/programmatic-tool-calling-analysis.md#tool-use-across-model-kinds
[on-device]: ../non-cc/context-memory/on-device-semantic-search-landscape.md
[code-maps-repo]: https://github.com/MelikaSepidband/How-Should-Agents-See-Code
[graph-libs]: ../non-cc/infrastructure/graph-databases-query-languages-landscape.md#in-memory-graph-analysis-libraries
