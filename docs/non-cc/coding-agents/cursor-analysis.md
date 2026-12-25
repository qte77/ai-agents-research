---
title: Cursor AI Code Editor Analysis
source: https://cursor.com/
purpose: Analysis of Cursor as a GUI-first AI code editor with agentic composer and a secondary headless CLI.
created: 2026-06-16
updated: 2026-12-25
status: trial
---

**Details:** **Proprietary** (no open-source license stated) | **GA**: actively shipping | **Version**: not shown on the changelog as of 2026-11-26 (3.7 on 2026-06-05, unverified) | **Vendor**: Anysphere, Inc.

## Rename: Cursor is now Grok Build

**Announced (read 2026-12-07):** the cursor.com changelog carries a banner "Cursor is now Grok Build",
linking to [grok.com/product/build][grok-build-product]; the banner shows no date. The grok.com product
page repeats the line in its hero text and credits "SpaceX Super Intelligence LLC" in its footer. On the
changelog's first page, only the [2026-12-07 entry][cursor-multiplayer] (`@Build` mentions in Slack,
Teams, Linear, GitHub and Jira) uses the Grok Build name; the entries of 2026-11-06 and earlier still say Cursor. Everything below this section was read
before the rename and describes the product as "Cursor" (formerly Anysphere's editor).

**Carried over (documented, read 2026-12-07):**

- **Agent harness:** the Grok Build [changelog][grok-build-product] entry of 2026-11-30 (version 2.0.5)
  says Grok Build 2.0 unifies the Grok Build terminal interface with Cursor's upgraded agent harness.
- **Editor:** a product mockup on the product page shows Agents and Editor labels; the page does not
  describe the editor further.
- **CLI:** the [Grok Build overview][grok-build-overview] documents the terminal UI as the `grok` command and
  does not document `agent`. The `agent` commands in [CLI (`agent`)](#cli-agent) are pre-rename and
  unverified against the new docs.
- **Plans:** [grok.com/pricing][grok-pricing] lists Free ($0), Plus ($8), Premium ($30), Super ($100) and
  Ultra ($200) per month (read 2026-12-07), the same tiers and prices as the pre-rename table below. The
  [models and pricing page][grok-build-pricing] adds Teams and Enterprise, one weekly pool shared across
  Grok and Grok Build, and a Grok Build Token Rate of $0.25 per million tokens on eligible third-party
  requests for Teams and Enterprise.

**Redirects (observed, read 2026-12-07; HTTP 308 Permanent Redirect, Location header only, targets not
all followed):** `cursor.com/docs` to `docs.grok.com/build`, `cursor.com/docs/cli` to
`docs.grok.com/build/overview`, `cursor.com/docs/models-and-pricing` to
`docs.grok.com/build/agents-window/models-and-pricing`, and `cursor.com/pricing` to `grok.com/pricing`.
Other `cursor.com/docs/...` links in this doc and in the
[comparison landscape](coding-agents-comparison-landscape.md) were not tested and are kept as pre-rename sources.

**Cloud Agents API (documented, read 2026-12-13):** the docs page, now hosted at
[docs.grok.com][grok-cloud-api] (`cursor.com/docs/cloud-agent/api/overview` answers 308 Permanent
Redirect to it), says the Cloud Agents API v1 is "in public beta" and may change before general
availability. `POST /v1/agents` creates a Cloud Agent and enqueues its first run,
returning both the agent and the run. The API accepts Basic or Bearer authentication with a user API key
from the dashboard or a service-account key. Webhooks are on the legacy v0 API (and Project chats); v1 says they are "coming
soon". Only the first 100,000 of the page's roughly 218,000 characters were read, so other endpoints are
not covered here. We found no built-in ticket-status trigger on that page; a ticket-to-PR flow means
calling `POST /v1/agents` from your own automation (our inference).

**Not confirmed:** the date of the rename; the legal vendor of Grok Build (the docs pages name none, the
product page footer names SpaceX Super Intelligence LLC); whether Anysphere, Inc. still operates the
product; whether Composer, Tab, the SDK and `/goal` kept their behaviour (the models-and-pricing page still lists
Composer 2.5).

## What It Is

Cursor (now Grok Build, see [Rename](#rename-cursor-is-now-grok-build); the text below is pre-rename) is a **GUI-first AI code editor** built by Anysphere, Inc., forked from VS
Code and extended with deep agentic capabilities. The headline product is a
desktop IDE; a secondary [CLI][cursor-cli-docs] (`agent`) was added for terminal
and headless workflows. The homepage (checked 2026-11-26) describes Cursor as "an applied research team focused on building the future of software development"
and says it is "Trusted by over half of the Fortune 500"; a quoted NVIDIA CEO testimonial says about 40,000 of its engineers are assisted by AI
(sourced from [cursor.com homepage][cursor-home] — marketing copy, unaudited).

**Key distinction vs terminal-native peers** (Claude Code, [GitHub Copilot
CLI][copilot-cli-analysis]): Cursor's primary interaction surface is a rich
desktop GUI; the CLI is a secondary surface added later. This makes it the
strongest pick for developers who want IDE ergonomics with AI deeply integrated,
but a weaker fit for server-side or CI headless automation.

## How It Works

### Agent mode (Composer 2.5)

The core agentic capability is **Composer**, accessed in-IDE via `Cmd+I`. Agent
mode runs autonomously and has access to a broad tool set:

| Tool | Capability |
|---|---|
| Semantic search | Meaning-based codebase queries |
| File/folder search | Name and keyword pattern matching |
| Web search | Live web lookups |
| File reading | Content access including images |
| File editing | Suggested and auto-applied edits |
| Shell commands | Terminal execution with output monitoring |
| Browser control | Screenshots, navigation, visual verification |
| Image generation | Text-to-image (saved to `assets/`) |
| Clarifying questions | Interactive task refinement |

**Checkpoints** snapshot the workspace before significant changes, enabling
rollback without requiring Git. **Queued messages** let users stack follow-up
instructions (Enter to queue; Cmd+Enter for immediate dispatch).

As of the 2026-06-10 Bugbot update (unverified; not on the current changelog index), code review runs are powered by Composer 2.5
and complete in approximately 90 seconds (down from ~5 minutes), with a reported
10% improvement in bug detection (sourced from [cursor.com/changelog][cursor-changelog],
accessed 2026-06-16).

### Tab autocomplete

**Tab** is a separate, specialized autocomplete model that "predicts your next
action" — distinct from the agent. It runs continuously in the IDE background.

**Supermaven lineage.** Cursor announced on 2024-11-12 that Supermaven, Jacob Jackson's fast
autocomplete, was joining it, with the Supermaven plugin still maintained but Cursor the core focus
([Cursor blog][cur-supermaven]). Supermaven's sunset post of 2025-11-21 says its features were brought
to Cursor Tab, refunds remaining usage, keeps free autocomplete for existing Neovim and JetBrains customers (a
headline bullet adds "for the foreseeable future"), ends agent conversations and recommends VS Code users move to Cursor
([archived post][supermaven-sunset], read 2026-11-22, the capture date; the live page at
`https://supermaven.com/blog/sunsetting-supermaven` returned HTTP 402 on 2026-12-25).

### CLI (`agent`)

A secondary terminal surface installable via:

- **macOS/Linux/WSL**: `curl https://cursor.com/install -fsS | bash`
- **Windows PowerShell**: `irm 'https://cursor.com/install?win32=true' | iex`

Current docs (checked 2026-11-15) invoke the CLI as `agent` (headless: `agent -p`, with `CURSOR_API_KEY`); team admins can turn headless mode off. Billing and sign-in: [CC-web-auth-setup-analysis.md § Other Coding CLIs](../../cc-native/ci-remote/CC-web-auth-setup-analysis.md#other-coding-clis-headless-sign-in-and-billing).

Key CLI commands (sourced from [cursor.com/docs/cli][cursor-cli-docs], accessed
2026-06-16):

| Command | Behavior |
|---|---|
| `agent` | Launch interactive session |
| `agent "prompt"` | Start session with initial instruction |
| `agent -p "prompt"` | Non-interactive / headless run |
| `agent ls` | List previous sessions |
| `agent resume` | Continue latest session |
| `--model "model-id"` | Specify model |
| `--output-format text` | Plain-text output for automation |

Three modes are available via `--mode=` flag: **Agent** (full tool access,
default), **Plan** (structured planning with clarifying questions), and **Ask**
(read-only exploration). Cloud handoff is available by prepending `&` to a
message. The `-p` flag enables non-interactive use suitable for scripting, making
the CLI **Partial** headless — the GUI IDE itself has no headless mode.

### Model selection

Users select from multiple frontier models in Composer; the homepage (checked
2026-11-26) lists Auto, Grok 4.7, GPT-5.6 Sol, Fable 5.2 Max, Opus 5.5, Gemini 3.1 Pro and Composer 2.5
as available options. Model IDs are vendor-marketing names as of 2026-11-26 and
subject to change.

### Extensibility

- **MCP**: Model Context Protocol integration documented
- **Rules**: Repository-level and user-level instruction files
- **Skills/plugins**: Marketplace on Teams/Enterprise tier; example cross-harness pack in Cursor's plugin repo: [pstack](../../cc-community/CC-community-skills-landscape.md#cursorplugins-pstack-lauren-tan)
- **SDK**: Custom tools via `local.customTools`, nested subagents, JSONL and
  custom store options for agent metadata persistence (SDK updates 2026-06-04, unverified; the changelog announced the Agent SDK as generally available on 2026-10-20)

## Adoption Decision

| Dimension | Assessment |
|---|---|
| **Primary surface** | GUI desktop IDE (VS Code fork) |
| **Headless/CLI** | Partial — `agent -p` supports non-interactive runs |
| **Agent capability** | Composer 2.5: file edits, shell, browser, image gen, web search |
| **Model flexibility** | Multi-provider via model picker in IDE |
| **Extensibility** | MCP, rules, skills, SDK with custom tools and subagents |
| **License** | Proprietary — no open-source license stated |
| **Pricing** | Free ($0), Plus ($8/mo, Grok models only), Premium ($30/mo), Super ($100/mo), Ultra ($200/mo), Teams ($30+/user/mo), Enterprise (custom) (cursor.com/pricing, checked 2026-11-26, pre-rename; the page now redirects to grok.com/pricing, same Free to Ultra prices, read 2026-12-07) |
| **Maturity** | Version number not shown on the changelog (3.7 on 2026-06-05, unverified); newest changelog entry 2026-11-06 |

**Strengths**: Best-in-class GUI IDE experience with AI deeply integrated at
every layer (autocomplete, agent, code review, browser control). Checkpoints for
safe autonomous edits. SDK enables nested subagent workflows. Partial CLI covers
scripting and CI use cases. Strong enterprise feature set (SAML/OIDC, SCIM, audit
logs, AI code tracking API).

**Risks**: **Proprietary and GUI-first** — not suitable as a headless CI agent
without the CLI (`-p` flag). No OSS fallback or self-host option. Pricing scales
with seats (Teams: $30+/user/mo). Model names on the pricing/home page are
marketing copy and may not reflect exact upstream model versions. Adoption at
scale locks into Anysphere's cloud infrastructure.

## Action Items

- **Evaluate for GUI-primary developer workflows** — Cursor is the strongest
  option when developers want IDE ergonomics plus agentic automation in a single
  tool.
- **Assess CLI (`-p` flag) for lightweight CI use** — non-interactive mode works
  for scripted tasks; the CLI now documents a sandbox mode and permissions (see the
  [Cross-Harness Matrix, second table](../../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#cross-harness-matrix-checked-2026-11-15),
  read 2026-11-27), compare [GitHub Copilot CLI][copilot-cli-analysis].
- **Confirm model version gates** before relying on specific model behavior —
  model IDs advertised on the homepage are subject to change without a versioned
  API contract (access date: 2026-06-16).
- **Review SDK capabilities** for teams wanting nested subagent orchestration
  (`local.customTools`, JSONL persistence) as an alternative to bespoke
  orchestration layers.

## Goal Loop

Checked 2026-10-22 against the vendor's own docs; compared across agents in
[goal-loops-landscape.md](goal-loops-landscape.md).

Cursor added `/goal`: "Use /goal to give the agent a long-lived objective to work towards until it's
fully complete" ([changelog 2026-08-19][goal-cursor-changelog]). The page doesn't say who judges
completion or what bounds it. Separately, a `stop` hook can submit a `followup_message` as the next
user message, up to `loop_limit` (default 5) times ([hooks][goal-cursor-hooks]).

## Cross-References

- [github-copilot-cli-analysis.md](../agents/github-copilot-cli-analysis.md) — terminal-native coding agent peer; stronger headless/CI story; same agentic harness as GitHub Copilot coding agent

## Sources

| Source | Content |
|---|---|
| [Cloud Agents API][grok-cloud-api] | v1 public beta, `POST /v1/agents`, auth, webhooks status (read 2026-12-13) |
| [Cursor: Supermaven joins Cursor][cur-supermaven] | Announcement of 2024-11-12, plugin kept maintained (read 2026-12-25) |
| [Sunsetting Supermaven, Wayback capture of 2026-11-22][supermaven-sunset] | Sunset terms of 2025-11-21 (read 2026-11-22, capture date; live page HTTP 402 on 2026-12-25) |
| [Cursor homepage][cursor-home] | Product description, agent features, adoption stats (2026-06-16) |
| [Cursor pricing][cursor-pricing] | Plan tiers, prices, feature matrix (2026-06-16) |
| [Cursor agent docs][cursor-agent-docs] | Agent mode, tool set, checkpoints, queued messages (2026-06-16) |
| [Cursor CLI docs][cursor-cli-docs] | CLI install, commands, modes, headless usage (2026-06-16) |
| [Grok Build product page][grok-build-product] | Rename banner, 2.0 changelog, publisher footer (read 2026-12-07) |
| [Grok Build docs: overview][grok-build-overview] | `grok` terminal UI, install, headless (read 2026-12-07) |
| [Grok Build docs: models and pricing][grok-build-pricing] | Plans, pools, Token Rate (read 2026-12-07) |
| [Grok pricing][grok-pricing] | Free to Ultra prices (read 2026-12-07) |
| [Cursor changelog 2026-12-07][cursor-multiplayer] | Grok Build naming, `@Build` (read 2026-12-07) |
| [Cursor changelog][cursor-changelog] | Changelog entries (newest 2026-11-06; 3.7 / 2026-06-05 unverified), Bugbot, SDK updates, Canvas (2026-06-16) |

[cursor-home]: https://cursor.com/
[cur-supermaven]: https://cursor.com/blog/supermaven
[supermaven-sunset]: https://web.archive.org/web/20261122043548/https://supermaven.com/blog/sunsetting-supermaven
[cursor-pricing]: https://cursor.com/pricing
[cursor-agent-docs]: https://cursor.com/docs/agent
[cursor-cli-docs]: https://cursor.com/docs/cli
[cursor-changelog]: https://cursor.com/changelog
[cursor-multiplayer]: https://cursor.com/changelog/multiplayer-slack
[grok-build-product]: https://grok.com/product/build
[grok-build-overview]: https://docs.grok.com/build/overview
[grok-build-pricing]: https://docs.grok.com/build/agents-window/models-and-pricing
[grok-pricing]: https://grok.com/pricing
[copilot-cli-analysis]: ../agents/github-copilot-cli-analysis.md
[goal-cursor-changelog]: https://cursor.com/changelog/08-19-26
[goal-cursor-hooks]: https://cursor.com/docs/agent/hooks
[grok-cloud-api]: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
