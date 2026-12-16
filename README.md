# ai-agents-research

> Field research and feature analysis for AI agents and the platforms around them — coding agents, vendor agent stacks, protocols, memory and context, security, governance and evaluation, with Claude Code covered in depth.

[![Doc graph](https://img.shields.io/badge/doc_graph-live-blue.svg)](https://qte77.github.io/ai-agents-research/doc-graph.html)
[![Lint](https://github.com/qte77/ai-agents-research/actions/workflows/lint.yaml/badge.svg)](https://github.com/qte77/ai-agents-research/actions/workflows/lint.yaml)
[![CodeFactor](https://www.codefactor.io/repository/github/qte77/ai-agents-research/badge)](https://www.codefactor.io/repository/github/qte77/ai-agents-research)

## What

A continuously updated research catalog for making **adopt / defer / skip** decisions about AI
agents, the platforms they run on and their ecosystems before committing production systems to them.
Analyses run from what it is and how it works to an adoption decision and action items.

- **Agents and agent platforms** — coding agents (JetBrains Air, DeerFlow, Goose, Codex, Devin), vendor agent stacks (Microsoft, AWS, Google Cloud, IBM, Oracle, Alibaba Cloud, Salesforce), orchestrators and frameworks
- **Protocols, infrastructure, memory and knowledge** — agent protocols and interfaces, sandboxes and cloud agent platforms, context and memory, knowledge management, and an agent-substrate [rubric](docs/sdlc-lcm/agent-substrate-rubric.md) with its [reference architecture](docs/sdlc-lcm/agent-substrate-reference-architecture.md)
- **Security, governance and lifecycle** — agent identity, vulnerabilities, evaluation, agentic SDLC patterns
- **Claude Code in depth** — Anthropic-native features (agents/skills, CI/sandboxing, context/memory, configuration, plugins, MCP connectors) and the community ecosystem
- **Kept current** — scheduled monitors open triage PRs when upstream sources change; also a cumulative [index of agentic-AI papers](docs/research/rxiv-agentic-papers/) and [learnings](docs/learnings/README.md) from other qte77 repos

Browse [by subject](docs/_topics/README.md) or by folder under [`docs/`](docs/). The directory map and the monitors are in [`docs/architecture.md`](docs/architecture.md), the research goals in [`docs/UserStory.md`](docs/UserStory.md).

## How

Doc tooling installs user-locally (zero sudo, into `~/.local/bin`) and runs through the `Makefile`:

```bash
make setup_all   # lychee + Node.js + markdownlint-cli2 + actionlint + shellcheck
make lint        # markdown, doc status, coverage, frontmatter and workflow checks, then links
make test        # stdlib unit tests
make reconcile   # newest plan's open rows vs live PR/issue state (needs an authenticated gh)
make help        # all recipes, grouped by section
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for document standards and [`CHANGELOG.md`](CHANGELOG.md) for history.

## Refs

- [An Open Agentic Coding Harness](https://qte77.github.io/open-agentic-coding-harness/) — the write-up this catalog feeds
- [cc-recursive-team-mode](https://github.com/qte77/cc-recursive-team-mode) — recursive CC subprocess spawning, session-artifact research
- [coding-harness-eval](https://github.com/qte77/coding-harness-eval) — hands-off coding-agent comparison harness
- [multi-tasking-quality-benchmark](https://github.com/qte77/multi-tasking-quality-benchmark) — WakaTime activity vs code-quality correlation
- [Agents-eval](https://github.com/qte77/Agents-eval) — origin: these analyses began here, to inform a multi-agent evaluation framework

## License

[Apache-2.0](LICENSE)
