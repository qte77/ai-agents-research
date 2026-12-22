# Topic Hub: Code Tooling

Code search, repository context, code analysis and repo-to-docs tools across the corpus. Pointers
only; see [the hub index](README.md).

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-code-tooling-landscape.md](../cc-community/CC-code-tooling-landscape.md) | Code-analysis tools that plug into CC: code graphs (incl. AxiomCode Graph, Graphicle, CodeGraph and the team-shared SpannerCG), LSP toolkits, structural search, hybrid search (incl. XERJ), repo packers, question-driven code search (jevgrep) | cc-community |
| [CC-code-tooling-landscape.md § Grep vs. semantic search](../cc-community/CC-code-tooling-landscape.md#grep-vs-semantic-search-for-coding-agents) | Why harnesses default to grep (vendor statements) and measured evidence on when it falls short; the corpus's one home for this question | cc-community |
| [fastcontext-analysis.md](../non-cc/context-memory/fastcontext-analysis.md) | Dedicated repo-exploration subagent | non-cc |
| [ripwire-analysis.md](../non-cc/context-memory/ripwire-analysis.md) | Deterministic repo-context CLI for coding agents | non-cc |
| [opensrc-analysis.md](../non-cc/context-memory/opensrc-analysis.md) | Fetches dependency source code into agent context | non-cc |
| [aider-analysis.md § repo map](../non-cc/coding-agents/aider-analysis.md#codebase-mapping-repo-map) | Aider's repo map | non-cc |
| [repo-to-docs-tools-landscape.md](../non-cc/knowledge-management/repo-to-docs-tools-landscape.md) | Tools that generate docs from a repository | non-cc |
| [deepwiki-analysis.md](../non-cc/knowledge-management/deepwiki-analysis.md) | DeepWiki: repo wikis with chat Q&A | non-cc |
| [code-review-products-landscape.md](../non-cc/infrastructure/code-review-products-landscape.md) | Standalone AI PR-review products; open-code-review (hybrid deterministic + LLM, rubric-scored) | non-cc |
| [code-review-products-landscape.md § Static-analysis incumbents](../non-cc/infrastructure/code-review-products-landscape.md#static-analysis-incumbents) | CodeFactor, Codacy, SonarQube, DeepSource, Qlty and CodeScene: rule-based platforms and their AI features | non-cc |
| [jev-analysis.md](../non-cc/infrastructure/jev-analysis.md) | Jev (TypeSafe) system-one classifier as a pre-CI code-review gate, rubric-scored; measured qte77/feelings pilot; a paper using Jev to gate a larger model | non-cc |
| [agent-code-analysis-landscape.md](../sdlc-lcm/agent-code-analysis-landscape.md) | Static and dynamic code analysis for and by coding agents | sdlc-lcm |
| [agent-code-analysis-landscape.md § Structural code navigation](../sdlc-lcm/agent-code-analysis-landscape.md#structural-code-navigation-and-reverse-engineering-servers) | Sonar Vortex (vendor cost claim with per-run table), the Joern code property graph platform, Hex-Rays IDA MCP for reverse engineering and the LikeC4 MCP server for querying an architecture model | sdlc-lcm |
| [agent-code-analysis-landscape.md § e2e](../sdlc-lcm/agent-code-analysis-landscape.md#e2e-agentic-end-to-end-testing) | e2e: agentic end-to-end testing with an MCP server and a CI gate | sdlc-lcm |
| [CC-code-tooling-landscape.md § Research: do code maps help coding agents?](../cc-community/CC-code-tooling-landscape.md#research-do-code-maps-help-coding-agents) | Code-map MCP servers with Claude Code: better localization, not better fixes (arXiv 2611.07286) | cc-community |
| [CC-github-actions-analysis.md § Code Review: availability, check-run states and GitHub Enterprise Server](../cc-native/ci-remote/CC-github-actions-analysis.md#code-review-availability-check-run-states-and-github-enterprise-server) | Managed Code Review: its four stages, check-run states, budget skips and retriggers | cc-native |
| [CC-code-tooling-landscape.md § sem](../cc-community/CC-code-tooling-landscape.md#sem-ataraxy-labs) | sem: entity-level diffs, callers and change impact on top of Git (tree-sitter) | cc-community |
| [CC-code-tooling-landscape.md § Archify](../cc-community/CC-code-tooling-landscape.md#archify-tt-a1i) | Archify: skill that turns a plan or codebase into interactive diagrams | cc-community |

Related hubs: [rag.md](rag.md), [knowledge-graphs.md](knowledge-graphs.md).
