---
title: Cline — Autonomous Coding Agent (VS Code, CLI, SDK)
source: https://github.com/cline/cline
purpose: Evaluate Cline as an open-source autonomous coding agent for IDE, CLI, and CI/CD use cases.
created: 2026-06-16
updated: 2026-12-27
status: adopt
platform_scope: [cursor, windsurf]
---

**Details:**. Also runs on or integrates with: `vscode`, `jetbrains`, `cli`, `sdk`.

## What It Is

[Cline][cline-gh] is an open-source autonomous coding agent by Cline Bot Inc., available as a VS Code extension, JetBrains plugin (the "early access" label is unverified; the README and pricing page no longer state it), CLI tool, and embeddable SDK. It operates with a plan-and-act loop: the agent proposes a strategy for human review, then executes edits and shell commands with approval checkpoints at each step. The project has 71.9k GitHub stars and 6.05M VS Code installs (GitHub and VS Marketplace, checked 2026-11-26) and is released under the [Apache 2.0 license][license].

**Owner change.** Replit announced on 2026-12-16 that it had acquired Cline and that the whole Cline
team joins Replit; the release says Cline will remain open source under the Apache 2.0 license, and the
repo's license is still Apache-2.0 ([Replit news][rep-cline], `gh api`, both read 2026-12-25).

## How It Works

**Core loop.** Cline runs in two phases: *Plan* (explore the codebase, clarify intent) and *Act* (make changes). Each destructive action — file edit, shell command — presents a diff or preview for human approval before executing. An auto-approval toggle enables fully autonomous operation for CI/CD pipelines.

**File and shell operations.** The agent reads directory trees, creates and edits files with coordinated multi-file changes, monitors linter and compiler output, and runs bash commands with live stdout reaction. Checkpoint/undo rolls back groups of edits.

**Browser automation.** Earlier releases had a built-in browser tool for clicking, typing and screenshots. At v4.1.30 the [built-in tool reference][cline-tools-ref] lists no browser tool, only `fetch_web_content` for web pages. The VS Code extension's SDK adapter stubs the browser session and says browser automation was removed in the migration and is not part of the adapter ([task proxy][cline-task-proxy]); the `browser_action` name in its tool enum and the old browser session file are leftovers ([tool names][cline-tools-enum], read 2026-12-27).

**Model providers.** Cline is provider-agnostic with BYOK (bring your own key): Anthropic (Claude Opus/Sonnet/Haiku), OpenAI, Google Gemini, AWS Bedrock, Azure, GCP Vertex, OpenRouter (200+ models), Groq, Cerebras, Vercel AI Gateway, DeepSeek, Ollama, LM Studio, and any OpenAI-compatible endpoint (github.com/cline/cline, 2026-06-16).

**MCP extensibility.** Cline connects to Model Context Protocol (MCP) servers to query databases, call external APIs, and manage cloud infrastructure. Custom tools are registerable via the SDK.

**Project rules.** `.clinerules` files encode coding standards and architecture guidance, scoped per project, giving teams a lightweight way to enforce conventions without baking them into prompts.

**Multi-agent and scheduling.** A kanban-style task board (separate repo; unverified) orchestrates specialist agents in dependency chains. Cron-based scheduling enables recurring autonomous runs. Messaging integrations (Telegram, Slack, Discord, Google Chat, WhatsApp, Linear; `cline connect`) route task notifications and approvals.

**Headless / CLI.** `npm i -g cline` installs the CLI. The GitHub README explicitly documents "Run Cline with zero interaction for scripting and automation," making it a first-class headless agent (2026-06-16). Latest CLI release: cli-v3.0.76 (2026-11-26, checked 2026-11-26).

**VS Code extension.** Listed as `saoudrizwan.claude-dev` on the VS Marketplace; version 4.1.28 (checked 2026-11-26), rated 4/5 from 329 reviews.

**Pricing.** The extension and CLI are free (Apache 2.0). Users pay only for AI inference at cost or via their own API keys — no seat fees or subscriptions. Enterprise plan (custom pricing, contact sales) adds SSO/OIDC, SLA, centralized billing, RBAC, and authentication logging ([cline.bot/pricing][pricing], 2026-06-16).

See the [Cross-Harness Matrix](../../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#cross-harness-matrix-checked-2026-11-15) for sandbox, permissions, hooks, skills, subagents and MCP side by side with the other harnesses.

## Adoption Decision

Cline warrants **Adopt** based on:

- **Production maturity**: 71.9k stars, 6.05M VS Code installs, and active release cadence (v4.1.28 as of 2026-11-26) indicate broad real-world use.
- **Open-source governance**: Apache 2.0 with no vendor lock-in; all model providers are BYOK.
- **First-class headless support**: CLI and CI/CD integration are documented and shipped, not afterthoughts — relevant alongside [GitHub Copilot CLI][copilot-cli-doc].
- **MCP ecosystem**: Native MCP support aligns with the direction of agentic tool extensibility in this research corpus.
- **Low switching cost**: Provider-agnostic design means the agent can run against any model, including self-hosted options via Ollama.

Considerations: JetBrains plugin source is not published (the [README][cline-gh] says it is not being open-sourced) and the pricing page lists a JetBrains extension under Enterprise (checked 2026-11-26). Enterprise features (fine-grained permissions, advanced config management) are listed as "coming soon" (2026-06-16). Inference cost is the user's responsibility under BYOK.

## Action Items

- Benchmark plan-and-act latency against comparable agents on a representative codebase task.
- Evaluate `.clinerules` as a mechanism for encoding project conventions — compare with CLAUDE.md patterns tracked in `cc-community/`.
- Monitor JetBrains plugin status (the early-access label is unverified).
- Assess multi-agent kanban board for orchestration use cases once the separate repo stabilizes.

## Sources

| Source | Content |
|---|---|
| [Replit acquires Cline][rep-cline] | Acquisition announcement of 2026-12-16, license statement (read 2026-12-25) |
| [cline/cline GitHub][cline-gh] | Repo description, license, star count, feature list, provider matrix, headless docs; accessed 2026-06-16 |
| [cline.bot][cline-website] | Product overview, deployment options, 8M+ installs claim; accessed 2026-06-16 |
| [cline.bot/pricing][pricing] | Free/Enterprise plan details, BYOK model, inference-cost-only pricing; accessed 2026-06-16 |
| [Cline built-in tool reference at v4.1.30][cline-tools-ref] | Built-in tools, no browser tool (read 2026-12-27) |
| [VS Code extension tool names at v4.1.30][cline-tools-enum] | `browser_action` still in the enum (read 2026-12-27) |
| [VS Code extension SDK adapter at v4.1.30][cline-task-proxy] | Browser automation removed (read 2026-12-27) |
| [VS Marketplace — saoudrizwan.claude-dev][vscode-marketplace] | Version 4.1.28, 6.05M installs, 4/5 rating, 329 reviews; checked 2026-11-26 |
| [CLI release v3.0.76][cli-release] | Latest CLI tag, release date 2026-11-26, changelog summary; checked 2026-11-26 |

[cline-gh]: https://github.com/cline/cline
[rep-cline]: https://replit.com/news/replit-acquires-cline
[cline-website]: https://cline.bot/
[pricing]: https://cline.bot/pricing
[vscode-marketplace]: https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev
[cline-tools-ref]: https://github.com/cline/cline/blob/v4.1.30/docs/tools-reference/all-cline-tools.mdx
[cline-tools-enum]: https://github.com/cline/cline/blob/v4.1.30/apps/vscode/src/shared/tools.ts
[cline-task-proxy]: https://github.com/cline/cline/blob/v4.1.30/apps/vscode/src/sdk/task-proxy.ts
[cli-release]: https://github.com/cline/cline/releases/tag/cli-v3.0.76
[license]: https://github.com/cline/cline/blob/main/LICENSE
[copilot-cli-doc]: ../agents/github-copilot-cli-analysis.md
