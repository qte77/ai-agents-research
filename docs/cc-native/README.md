# CC-Native Features

Deep-dive analyses of Anthropic-native Claude Code features and internals.

## Subdirectories

| Directory | Coverage | Docs |
|-----------|----------|------|
| [agents-skills/](agents-skills/) | Agent teams, recursive spawning, skills adoption, Ralph, dynamic workflows, output verification, cross-session messaging, Managed Agents | 11 |
| [sessions/](sessions/) | Session lifecycle, cost analysis, keepalive, headless mode, error messages, `/goal` | 8 |
| [sandboxing/](sandboxing/) | Filesystem/network sandbox, Codespaces friction, platform comparison, permission bypass | 5 |
| [ci-remote/](ci-remote/) | GitHub Actions, cloud sessions, remote access/control, web auth, version pinning, monitoring | 8 |
| [configuration/](configuration/) | Hooks, model/provider config, fast/bash mode, loop/cron, env vars, tools, binary + IDE/stream-json internals, models reference, changelog, visuals, OTel telemetry, data usage and training controls, advisor tool | 17 |
| [context-memory/](context-memory/) | Extended context, memory system, llms.txt, prompt caching, repo-guidance tuning | 5 |
| [plugins-ecosystem/](plugins-ecosystem/) | Official plugins, connectors, Cowork, packaging, web scraping, hardware standard, mods/function hooks, Claude Science | 13 |
| [model-internals/](model-internals/) | Emotion vectors, interpretability, safety classifiers, alignment steering, first-party research index, hidden-state code-correctness probing | 3 |

## Reference

| Document | Coverage |
|----------|----------|
| [CC-first-party-docs-index.md](CC-first-party-docs-index.md) | Canonical Anthropic URLs for CC, Agent SDK, API, hooks, best practices, the Claude Help Center and release notes |
