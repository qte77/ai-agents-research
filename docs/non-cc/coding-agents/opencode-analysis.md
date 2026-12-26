---
title: opencode Analysis
source: https://github.com/anomalyco/opencode
purpose: Analysis of opencode as a provider-agnostic, open-source terminal coding agent with TUI, desktop, and headless modes.
created: 2026-06-16
updated: 2026-12-25
status: trial
---

**Details:** **License**: MIT | **Latest release**: v2.6.7 (2026-12-22) | **Stars**: ~236 k (anomalyco/opencode, checked 2026-12-24). Also runs on or integrates with: `terminal`, `desktop`, `ide`, `web`, `headless`.

## What It Is

opencode is an **open-source, provider-agnostic AI coding agent** built for the
terminal. It combines a rich TUI (Terminal User Interface) with a headless
`opencode run` mode, a desktop application (macOS/Windows/Linux; built on Rune instead of Electron since v2.6.0, which also retired the `beta` desktop channel), and IDE
extensions — all driven by the same engine and `opencode.json` configuration.

The project originated inside [SST][sst] (the Serverless Stack infra framework
team) and is now maintained by Anomaly under the
[`anomalyco/opencode`][gh-repo] GitHub organisation (the `sst/opencode`
canonical URL still resolves). It reached ~229 k GitHub stars by 2026-11-26,
making it one of the fastest-growing open-source coding-agent projects.

**Key distinction vs proprietary peers** (GitHub Copilot CLI, Cursor): opencode
is fully MIT-licensed, self-hostable, and brings your own API key — there is no
required subscription and no vendor lock-in on the inference layer. Compare
with [GitHub Copilot CLI][gh-copilot-cli], which requires an active Copilot
subscription and routes all inference through GitHub.

## How It Works

### Dual-agent system

| Agent | Purpose | Default permissions |
|---|---|---|
| **build** | Full development loop — edit files, run bash | Full write + execute |
| **plan** | Read-only analysis of unfamiliar codebases | Edits denied except under `~/.opencode/plan`; shell commands follow your permission rules |

**Correction 2026-12-16:** this table used to say that `plan` asks before shell commands. The
[permissions page at 2.5.1][oc-permissions] says the base policy allows everything except reading `.env` files (`.env.example` is allowed), which
asks, so add your own shell rule if you want a prompt. See also [unanswered prompts](coding-agents-comparison-landscape.md#unanswered-prompts-and-automatic-approval).

Switch between agents with Tab. A **general subagent** (`@general`) handles
complex multi-step searches and delegates sub-tasks while keeping the primary
context clean.

### Provider support

opencode integrates 200+ LLM providers (per opencode.ai, checked 2026-11-26) via the AI SDK and [Models.dev][models-dev],
including Anthropic, OpenAI, Google Vertex AI, Azure OpenAI, AWS Bedrock, GitHub
Copilot, GitLab Duo, DeepSeek, Groq, xAI, Ollama, LM Studio, OpenRouter, and
OpenAI-compatible custom endpoints. Credentials are stored in
`~/.local/share/opencode/auth.json` and can also be supplied via environment
variables. Model selection uses `/connect` then `/models` or the `--model` flag
(format: `provider/model-id`).

Two managed tiers sit on top of bring-your-own-key:

- **OpenCode Zen** — curated, team-vetted model list for newcomers.
- **OpenCode Go** — low-cost subscription for popular open coding models.
  (Not required; BYOK works without either tier, per [opencode.ai/docs/providers][providers-doc].)

### MCP (Model Context Protocol) support

opencode supports both local (subprocess) and remote (HTTP/OAuth) MCP servers,
configured under the `mcp` key in `opencode.json`. Remote configurations can
also be distributed via a repo's `.well-known/opencode` endpoint so teams share
a consistent MCP baseline. Token budget guidance is explicit in the docs:
high-token MCP servers (e.g. the GitHub MCP server) can exhaust context limits
and should be enabled selectively ([MCP servers doc][mcp-doc]).

### Headless / non-interactive mode

`opencode run "<prompt>"` executes a prompt without launching the TUI, making
it scriptable in CI or automation pipelines. Supporting commands:

| Command | Purpose |
|---|---|
| `opencode run` | Non-interactive single-prompt execution |
| `opencode serve` | Start a headless server for API access |
| `opencode web` | Headless server with web-browser UI |
| `opencode attach` | Attach TUI to an already-running backend |

Output format is selectable via `--format json` for structured consumption.

### Configuration and extensibility

Configuration merges from multiple layers (project `opencode.json`, global
`~/.config/opencode/opencode.json`, env var `OPENCODE_CONFIG`, remote
`.well-known/opencode`). Key knobs: `model`, `small_model`, `tools`
(enable/disable write/bash per agent), `permission` (approval granularity),
`snapshot` (file-change tracking, on by default), `mcp`, `keybinds`, and
`autoupdate`. These are the V1 names; the V2 docs rename several keys, for example
`permission` became `permissions` and MCP servers moved under `mcp.servers`
([migration guide][oc-migrate], read 2026-12-11).

Project context is seeded via an `AGENTS.md` file (created on
`opencode init`) that describes repo structure and coding conventions —
aligned with the emerging cross-editor AGENTS.md standard.

### Notable UX features

- **Plan mode** (Tab toggle): disables edits, proposes a step-by-step
  implementation plan before any files are touched.
- **`/undo`**: reverts the last change and restores the prior prompt.
- **Image input**: drag-and-drop images into the terminal to include visual
  references (design mockups, screenshots) in the prompt.
- **`/share`**: publishes a session as a shareable link for async team review.
- **Desktop on Rune (shipped in v2.6.0):** Anomaly, the company behind opencode, builds [Rune][rune], an MIT-licensed native GPU-rendered Rust UI framework. Every Rune app can run headless so an agent can render it to PNG, dump the element tree and drive it with scripted input. [v2.6.0][release-260] (2026-12-17) moved OpenCode Desktop and the embedded Web UI from Electron and SolidJS to Rune, retired the `beta` desktop channel and moved GUI plugins to Psychoscript, an experimental zero-build plain-JavaScript plugin runtime, so existing GUI plugins need an update. The release notes claim up to 100× faster, "as low as 40 MB CPU / 90 MB GPU in Windows Task Manager" and up to 40% smaller installers; the memory figures are UI RAM with CPU or GPU rendering and exclude the separate `opencode` server process. These are vendor figures, not measured here. Rune's own [memory table][rune-mem] (default GPU window: 22.2 MB on Intel Iris Xe, 69.6 MB on an RTX 3080 Ti; CPU-only: 9.5 MB and 9.7 MB) measures a minimal one-window example, not OpenCode. Rune itself has published no releases (14,394 stars, read 2026-12-24).
- **Blood (related project):** Anomaly also publishes Blood, an MIT-licensed systems language in early pre-alpha (release v0.0.23 on 2026-12-25, read 2026-12-25); see the [engineering disciplines landscape](../../sdlc-lcm/agentic-engineering-disciplines-landscape.md) beside Rattle.

### Install

```bash
curl -fsSL https://opencode.ai/install | bash  # one-liner
brew install opencode                           # Homebrew
npm install -g opencode                         # npm
# also: Scoop, Pacman, Nix, desktop app at opencode.ai/download
```

See the [Cross-Harness Matrix](../../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#cross-harness-matrix-checked-2026-11-15) for sandbox, permissions, hooks, skills, subagents and MCP side by side with the other harnesses.

## Adoption Decision

**Trial** — opencode is real, active, and already at significant scale (~236 k
stars, v2.6.7 in December 2026). The MIT license, 200+ provider support, and full
headless mode make it immediately deployable without a vendor subscription.
Two concerns prevent **Adopt** today:

1. The desktop application was labelled **beta** on opencode.ai in June 2026; the label is gone as of 2026-11-26 ([opencode.ai][home]) and v2.6.0 retired the `beta` channel while moving the app to Rune, but stability for the GUI surface is unvalidated.
2. Managed tiers (Zen, Go) are new commercial offerings with limited public
   track record — BYOK path remains solid but SLA details are not
   disclosed on first-party pages. Go is priced "from $10/month" (opencode.ai, checked 2026-11-26); Zen is not mentioned there (unverified).

For terminal/headless use in CI or local development with BYOK, opencode is
ready to trial. Gate full adoption on desktop GA and production mileage reports.

## Action Items

- [ ] Run `opencode run` in a sample repo to validate headless CI integration.
- [ ] Benchmark context consumption with the GitHub MCP server enabled (MCP
      docs warn this can exhaust limits).
- [ ] Track whether a desktop GA is announced — the beta label is gone (2026-11-26) and v2.6.0 retired the beta channel, but no GA statement was seen.
- [ ] Evaluate OpenCode Zen/Go managed tiers (Go pricing is public; Zen is unverified).
- [ ] Verify AGENTS.md compatibility with CC and Copilot CLI harnesses
      (cross-tool portability).

## Sources

| Source | Content |
|---|---|
| [anomalyco/opencode GitHub repo][gh-repo] | License (MIT), star count (~236 k), v2.6.7 release date, install methods; accessed 2026-06-16, star count and release rechecked 2026-12-24 |
| [opencode.ai home][home] | Product overview, desktop status, 200+ providers claim; checked 2026-11-26 |
| [opencode.ai/docs][docs] | TUI features, plan mode, /undo, /share, AGENTS.md, image input; accessed 2026-06-16 |
| [opencode.ai/docs/providers][providers-doc] | Full provider list, Zen/Go tiers, /connect + /models workflow; accessed 2026-06-16 |
| [opencode.ai/docs/config][config-doc] | Configuration layers, MCP key, tool/permission/snapshot options; accessed 2026-06-16 |
| [opencode.ai/docs/mcp-servers][mcp-doc] | Local/remote MCP, OAuth, token budget warning; accessed 2026-06-16 |
| [opencode.ai/docs/cli][cli-doc] | `opencode run`, `serve`, `web`, `attach`, `--format json`; accessed 2026-06-16 |
| [GitHub release v2.6.7][release] | Latest release, 2026-12-22 |
| [GitHub release v2.6.0][release-260] | Desktop and Web UI on Rune, `beta` channel retired, vendor speed and memory figures; 2026-12-17, read 2026-12-24 |
| [V1 to V2 migration guide][oc-migrate] | V2 config key renames |
| [GitHub Copilot CLI analysis][gh-copilot-cli] | Proprietary peer comparison |
| [anomalyco/rune][rune] | README, PLAN.md, LICENSE (MIT), no releases, stars; `gh api` 2026-11-09, rechecked 2026-12-24 |
| [Rune ELECTRON.md][rune-mem] | Memory and startup table for the one-window `hello-floor` example on Windows 11; read 2026-12-24 |

[gh-repo]: https://github.com/anomalyco/opencode
[home]: https://opencode.ai/
[docs]: https://opencode.ai/docs
[providers-doc]: https://opencode.ai/docs/providers
[config-doc]: https://opencode.ai/docs/config
[mcp-doc]: https://opencode.ai/docs/mcp-servers
[cli-doc]: https://opencode.ai/docs/cli
[release]: https://github.com/anomalyco/opencode/releases/tag/v2.6.7
[release-260]: https://github.com/anomalyco/opencode/releases/tag/v2.6.0
[oc-migrate]: https://opencode.ai/docs/migrate-v1/
[models-dev]: https://models.dev
[sst]: https://sst.dev
[gh-copilot-cli]: ../agents/github-copilot-cli-analysis.md
[rune]: https://github.com/anomalyco/rune
[rune-mem]: https://github.com/anomalyco/rune/blob/dev/ELECTRON.md#memory-and-startup-footprint
[oc-permissions]: https://github.com/anomalyco/opencode/blob/v2.5.1/services/site/src/docs/content/permissions.mdx
