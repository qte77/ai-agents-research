# ai-agents-research

> Field research and feature analysis for AI agents and the platforms around them — coding agents, vendor agent stacks, protocols, memory and context, security and governance, with Claude Code covered in depth.

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Changelog](https://img.shields.io/badge/changelog-Keep_a_Changelog-blue.svg)](CHANGELOG.md)
[![Lint](https://github.com/qte77/ai-agents-research/actions/workflows/lint.yaml/badge.svg)](https://github.com/qte77/ai-agents-research/actions/workflows/lint.yaml)
[![CodeFactor](https://www.codefactor.io/repository/github/qte77/ai-agents-research/badge)](https://www.codefactor.io/repository/github/qte77/ai-agents-research)

**Live:** [doc graph](https://qte77.github.io/ai-agents-research/doc-graph.html) (the site root redirects to it)

## What

A continuously-updated research catalog for making **adopt / defer / skip** decisions about AI
agents, the platforms they run on and their ecosystems before building production systems on them. Every analysis
follows one structure: **What it is → How it works → Adoption decision → Action items**.

- **Agents and agent platforms** — coding agents (JetBrains Air, DeerFlow, Goose, Codex, Devin), vendor agent stacks (Microsoft, AWS, Google Cloud, IBM, Oracle, Alibaba Cloud, Salesforce), orchestrators and frameworks
- **Protocols, infrastructure, memory and knowledge** — agent protocols and interfaces, sandboxes and cloud agent platforms, context and memory, knowledge management
- **Security, governance and lifecycle** — agent identity, vulnerabilities, evaluation, agentic SDLC patterns, OSS ALM landscape
- **Claude Code in depth** — Anthropic-native features (agents/skills, CI/sandboxing, context/memory, configuration, plugins, MCP connectors) and the community ecosystem (skills, plugins, tooling, domain-specific CLAUDE.md patterns)
- **Current focus: a shared, versioned, traceable agent substrate** — memory, ontology, graphs/RAG, context, skills, plugins, harness and long-running tasks, scored on one [rubric](docs/sdlc-lcm/agent-substrate-rubric.md) and synthesized into a [reference architecture](docs/sdlc-lcm/agent-substrate-reference-architecture.md)
- **Cross-repo learnings** and an auto-generated cumulative index of agentic-AI papers
- **Self-currency** — four cron monitors open triage PRs when upstream sources change

Full directory map and the monitor pipeline live in [`docs/architecture.md`](docs/architecture.md); the research goals and user stories are in [`docs/UserStory.md`](docs/UserStory.md); browse the analyses under [`docs/`](docs/), or by subject (memory, knowledge graphs, RAG, code tooling, visualization, context, skills, plugins, harness, long-running tasks) via the [topic hubs](docs/_topics/README.md).

## How

Doc tooling installs user-locally (zero sudo, into `~/.local/bin`) and runs through the `Makefile`:

```bash
make setup_all   # lychee + Node.js + markdownlint-cli2 + actionlint + shellcheck
make lint        # links (lychee) + markdown (markdownlint-cli2) + actions (actionlint)
make test        # stdlib unit tests for scripts/ + .github/scripts/lib/ modules
make reconcile   # newest plan's open rows vs live PR/issue state (needs an authenticated gh)
make help        # all recipes, grouped by section
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for document standards and [`CHANGELOG.md`](CHANGELOG.md) for history.

## Why

Make informed decisions about AI agents and agent platforms before committing production systems
to them. The catalog tracks coding agents such as Claude Code, JetBrains Air, DeerFlow, Goose, Codex
and Devin, the vendor agent stacks enterprises build on, and the surrounding protocols, plugins,
observability, security and SDLC patterns — plus cross-repo learnings distilled from live
development across the qte77 ecosystem.

## Refs

- [An Open Agentic Coding Harness](https://qte77.github.io/open-agentic-coding-harness/) — the write-up this catalog feeds
- [cc-recursive-team-mode](https://github.com/qte77/cc-recursive-team-mode) — recursive CC subprocess spawning, session-artifact research
- [coding-harness-eval](https://github.com/qte77/coding-harness-eval) — hands-off coding-agent comparison harness
- [multi-tasking-quality-benchmark](https://github.com/qte77/multi-tasking-quality-benchmark) — WakaTime activity vs code-quality correlation
- [Agents-eval](https://github.com/qte77/Agents-eval) — origin: these analyses began here, to inform a multi-agent evaluation framework

## License

[Apache-2.0](LICENSE)
