---
title: CC Community Plugins Landscape
purpose: Survey of community plugin catalogs — awesome-claude-code (curated resource list) and awesome-claude-code-plugins (installable plugin registry with marketplace format).
status: research
created: 2026-03-13
updated: 2027-01-02
---

## Summary

Two community-maintained catalogs serve complementary roles: awesome-claude-code is a broad curated resource list (~100-200+ entries across 9 categories), while awesome-claude-code-plugins is a structured plugin registry (~192 plugin links under about 20 category headings, counted 2026-11-26, with marketplace format). Together they represent the community ecosystem around Claude Code extensions.

## awesome-claude-code (hesreallyhim)

**Repo**: [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | **License**: CC BY-NC-ND 4.0

A curated "awesome list" of Claude Code resources — links, tools, configurations, and methodologies. Not a plugin registry; catalogs anything useful for CC users.

### Categories (9)

| Category | Description | Notable Entries |
|----------|-------------|-----------------|
| Agent Skills | Model-controlled specialized task configs | 16+ entries; Claude Scientific Skills, DevOps/security skills |
| Workflows & Knowledge Guides | Development methodologies and project guidance | 22+ entries; Ralph Wiggum Pattern (5+ implementations), Auto-Claude (multi-agent SDLC with kanban) |
| Tooling | Applications built on CC | IDE integrations, usage monitors (ccflare), orchestrators, config managers |
| Status Lines | Terminal customizations | CC usage metrics display |
| Hooks | Lifecycle hook configurations | Pre/post tool call, session, stop events |
| Slash Commands | Custom prompt/action definitions | ~40+ entries (largest section) |
| CLAUDE.md Files | Language/domain-specific instruction files | Project templates and examples |
| Alternative Clients | Non-default UIs and front-ends | Community-built interfaces |
| Official Documentation | Anthropic reference materials | Canonical docs links |

### Contribution Model

- Submissions via automated GitHub issue template ("Recommend a new resource here")
- **Unique constraint**: *"The only person who is allowed to submit PRs to this repo is Claude"* — humans open issues, Claude Code handles PRs
- Multiple display formats: Awesome, Extra, Classic, Flat views + CSV table

### Key Patterns

- **Ralph Wiggum Pattern** has a dedicated subcategory with 5+ implementations cataloged
- Strong representation of DevOps, infrastructure automation, and security tooling
- Multiple session management and context continuity solutions
- Serves as community health indicator — entry velocity tracks ecosystem adoption

## awesome-claude-code-plugins (ccplugins)

**Repo**: [ccplugins/awesome-claude-code-plugins](https://github.com/ccplugins/awesome-claude-code-plugins) | **License**: Apache-2.0

A structured plugin registry organized around Claude Code's installable plugin format (`/plugin` command, `.claude-plugin/marketplace.json`).

**Dormant:** no push since 2026-08-12, not archived on GitHub (read 2027-01-01). The weekly community
monitor listed the same 330 entries, none new after 2026-09-21, and now marks this source archived:
it stays in the source list and is reported as skipped, with its seen entries kept.

### Categories (counted 2026-11-26)

Per-heading counts of distinct `./plugins/` links in the README (last pushed 2026-08-12). The README has further headings (for example MCP Servers, AI & Speech, Audio & Media) that list other entry types and carry no such links.

| Category | Plugins | Notable Focus |
|----------|---------|---------------|
| Official Claude Code Plugins | 5 | Anthropic-maintained |
| Workflow Orchestration | 26 | Multi-step automation, pipelines |
| Development Engineering | 25 | Language-specific tooling, frameworks |
| Code Quality Testing | 21 | Linting, testing, review automation |
| Data Analytics | 16 | Dashboards, data processing, visualization |
| Marketing Growth | 16 | SEO, content, analytics |
| Git Workflow | 14 | Review, branching, commit messaging |
| Project & Product Management | 13 | Agile, roadmapping, stakeholder tools |
| Documentation | 12 | Doc generation, API docs, changelogs |
| Business Sales | 11 | CRM, outreach, pipeline management |
| Security, Compliance & Legal | 11 | Vulnerability scanning, policy generation |
| Automation DevOps | 10 | CI/CD, infrastructure, deployment |
| Design UX | 10 | UI patterns, accessibility, prototyping |
| Lifestyle & Entertainment, Knowledge Management | 1 each | Other |
| **Total** | **~192** | |

### Plugin System

- **Install**: `claude plugin install [plugin-name]` or `/plugin marketplace add user-or-org/repo-name`
- **Package format**: `.claude-plugin/marketplace.json` in a Git repo
- **Composability**: each plugin bundles slash commands + subagents + Model Context Protocol (MCP) servers + hooks as a single unit
- **Role-specific subagents**: plugins target named roles (data-scientist, frontend-developer, legal-advisor)
- **Mixed-language** repository: by bytes JavaScript is largest (155,233), then Python (118,760) and Shell (70,208) (GitHub languages API, checked 2026-11-26); the earlier "100% Python" label was wrong

### Contribution Model

- Open contributions: anyone can create and share a marketplace by publishing `.claude-plugin/marketplace.json`
- Decentralized: submit a link to your marketplace repo for inclusion

## Comparison

| Dimension | awesome-claude-code | awesome-claude-code-plugins |
|-----------|--------------------|-----------------------------|
| **Type** | Curated resource list (links, repos) | Installable plugin registry |
| **Scope** | Anything useful for CC users | Installable plugins only |
| **Entry format** | Free-form links to external repos | Plugin packages with manifest |
| **Installability** | Manual setup per resource | One-command via `/plugin` |
| **Business coverage** | Technical/developer focus | Includes Sales, Marketing, Legal |
| **Contribution** | Issue-only; Claude submits PRs | Open PRs; decentralized marketplaces |
| **License** | CC BY-NC-ND 4.0 (restrictive) | Apache-2.0 (permissive) |
| **Size** | ~100-200+ resources | ~192 plugins (checked 2026-11-26) |
| **Unique content** | Workflow methodologies, CLAUDE.md examples, alternative clients | Business-function plugins, formal marketplace format |

## TTS / Voice Output Plugins (Emerging Category)

Community projects add text-to-speech output to Claude Code; the ones that pass the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) are listed below, and the rest are under [Not included](#not-included). They converge on the same pattern: Stop hook → sentence chunking → TTS → non-blocking playback. CC has native `/voice` for STT input but **no native TTS output**.

| Project | Engine | Key Feature | Local/OSS |
|---------|--------|-------------|-----------|
| [mbailey/voicemode][tts-voice] | Kokoro/cloud | Full 2-way voice (Whisper STT + TTS), MCP server | Yes |

**Common pattern**: The pruned projects all used the Stop hook (fires after full response). None achieved true mid-generation streaming — CC exposes no streaming hook in interactive mode. `--output-format stream-json` enables token-level streaming but only in headless mode (`claude -p`).

The [RealtimeTTS][realtimetts] library provides sentence-boundary detection with 12+ engine backends.

## STT / Voice Input (Community Alternatives)

CC has native voice dictation via `/voice`, hold-to-talk by default or tap to start and tap again to finish — cloud-only, requires Claude.ai account, 20 languages, coding-tuned transcription. See [official voice dictation docs][voice-docs] for details. The community projects below address gaps: local/offline STT, continuous listening, and wake-word activation.

### Local STT Engines

| Engine | Params | Latency (10s audio) | Designed For | Notes |
|--------|--------|---------------------|-------------|-------|
| [Moonshine][moonshine] | 34M (tiny) – 245M (medium) (unverified: not in the README) | 34ms (tiny, MacBook) – 802ms (medium, RPi5) (unverified: not in the README) | Edge/mobile/IoT | Variable-length input, no zero-padding; 10 speech-to-text languages and 16 text-to-speech languages per the README, checked 2026-11-26 ([source][moonshine]) |
| [whisper.cpp][whispercpp] | 39M (tiny) – 1.5B (large) (unverified: README gives disk/memory sizes, not parameters) | ~200-500ms (medium, CPU) (unverified) | Desktop/server | C++ port of OpenAI Whisper; GPU acceleration (CUDA, Metal, Vulkan, ROCm among others, per README); 99 languages (unverified) |
| [Vosk][vosk] | 50MB (small model) | Real-time streaming | Lightweight/embedded | Continuous listening built-in; offline; 20+ languages |

**Key gap**: CC's native `/voice` is cloud-only, and you hold or tap a key to record. No native continuous listening, no local STT, no wake-word activation. The one community project that clears the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter), [mbailey/voicemode][tts-voice] (local Whisper STT + Kokoro TTS over MCP, see the table above), fills part of these gaps but requires separate installation.

## Notable Plugin Profile: claude-seo (Marketing Growth)

**Repo**: [AgriciDaniel/claude-seo][claude-seo] | **Homepage**: [claude-seo.md][claude-seo-site] | **License**: MIT | **CC version**: 1.0.33+ (plugin install) | **Category**: Marketing Growth

Representative example of the Marketing Growth category. Per the [repo README][claude-seo-readme], the plugin now ships **29 sub-skills and 20 specialist agents** (up to 17 run in parallel), with an extensions group adding live SEO data sources, exposed through a single `/seo` command. **Refreshed 2026-11-26** (`gh api`): 32,575★/3,963 forks, last pushed 2026-11-26 — up sharply from the 2026-04-15 snapshot this section originally recorded (23 skill directories, 17 subagents, 3 extensions). The GitHub short description still says 26 sub-skills, 19 sub-agents and 9 extensions, so it again undercounts the README. Selected subcommands:

| Command | Purpose |
|---------|---------|
| `/seo audit <url>` | Full site audit with parallel subagent delegation |
| `/seo page <url>` | Deep single-page analysis |
| `/seo technical <url>` | Technical SEO audit (9 categories) |
| `/seo content <url>` | E-E-A-T and content-quality analysis (Sept 2025 Quality Rater Guidelines) |
| `/seo schema <url>` | Detect, validate, and generate Schema.org markup |
| `/seo geo <url>` | Generative Engine Optimization — AI Overviews, ChatGPT, Perplexity, Copilot |
| `/seo sitemap <url>` / `/seo sitemap generate` | Analyze or generate XML sitemaps with industry templates |
| `/seo hreflang <url>` | Hreflang/i18n audit; validates self-references, return tags, x-default, ISO-639-1 + ISO-3166-1 codes |
| `/seo local <url>` / `/seo maps [cmd]` | Local SEO (GBP, citations, reviews, map pack) and maps intelligence (geo-grid) |
| `/seo google [cmd] [url]` / `/seo google report [type]` | Google Search Console, PageSpeed, CrUX, Indexing, GA4 APIs + PDF/HTML report generation |
| `/seo cluster <seed>` | SERP-based semantic clustering and content architecture |
| `/seo sxo <url>` | Search Experience Optimization — page-type, user stories, personas |
| `/seo drift baseline\|compare\|history <url>` | SEO baseline capture and drift monitoring over time |
| `/seo ecommerce <url>` | Product schema, marketplace intelligence |
| `/seo backlinks <url>` | Backlink profile analysis via free sources (Moz, Bing, Common Crawl) |
| `/seo competitor-pages <url>` | "X vs Y" / "alternatives to X" page generation with Product schema |
| `/seo programmatic <url>` | Programmatic-SEO analysis with quality gates (warn at 100+, hard stop at 500+ pages) |
| `/seo firecrawl`, `/seo dataforseo`, `/seo image-gen` | Optional paid extensions |

**Install** (requires Claude Code 1.0.33+):

```bash
/plugin marketplace add AgriciDaniel/claude-seo
/plugin install claude-seo@AgriciDaniel-claude-seo
```

Manual install via `git clone` + `install.sh` (Unix) or `install.ps1` (Windows) is also documented. The repo explicitly rejects the `irm … | iex` Windows pattern on supply-chain-risk grounds and recommends review-before-run.

**Notable patterns**:

- `/seo audit` fans out to **up to 15 specialists (8 always + 7 conditional)** per the [`seo-audit` SKILL.md][seo-audit-skill] — one of the more aggressive parallel-subagent fan-outs observed in a public plugin. Conditional subagents spawn on signal detection (e.g., `seo-local` when a brick-and-mortar business is detected, `seo-google` when Google API credentials are present). Relevant to the patterns catalogued in [CC-agent-teams-orchestration](../cc-native/agents-skills/CC-agent-teams-orchestration.md).
- `/seo geo` is an early plugin explicitly targeting **GEO/AEO** (AI-answer citability across AI Overviews, ChatGPT, Perplexity, Copilot) rather than classical search ranking.
- `/seo drift` implements change-monitoring via stored baselines — a pattern worth watching for other domain plugins (security, compliance, docs drift).
- Programmatic SEO quality gates (hard stop at 500+ pages without audit) are a rare example of a plugin enforcing scale-safety guardrails in prompt-driven workflows.

## Notable Plugin Profile: ponytail (Code Quality — Cross-Agent)

**Repo**: [DietrichGebert/ponytail][ponytail] | **License**: MIT | **Stars**: 211,817 (`gh api`, read 2026-12-13; 206,470 on 2026-12-07; 199,224 on 2026-11-26) | **Language**: JavaScript is largest at about 49% by bytes (JavaScript 309,843, Python 157,958, TypeScript 157,343; checked 2026-11-26)

A cross-agent ruleset/plugin that enforces YAGNI-first minimalism across all major AI coding platforms. Tagline: *"Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote."*

### Decision Hierarchy

The plugin installs a structured decision ladder agents must traverse before writing any new code:

1. Does this code need to exist at all?
2. Standard library?
3. Native platform features?
4. Existing dependencies?
5. Custom implementation (last resort)

### Platform Support

Ponytail is notable for being one of the few plugins explicitly targeting all major AI coding agents from a single repo:

| Platform | Integration method |
|----------|--------------------|
| Claude Code | `/plugin marketplace add DietrichGebert/ponytail` |
| GitHub Copilot CLI | `.github/copilot-instructions.md` ruleset copy |
| Cursor | `.cursor/rules/` ruleset copy |
| Windsurf | `.windsurf/rules/` ruleset copy |
| Codex | Plugin install command |
| Cline / Kiro / Aider | Platform-specific rule files |

The repo ships Node.js lifecycle hooks (`hooks/`), platform-specific markdown rule files, and an optional `~/.config/ponytail/config.json` for default-mode configuration.

**Install (Claude Code)**:

```bash
/plugin marketplace add DietrichGebert/ponytail
```

**Notable pattern**: Unusually high star count (~199k as of 2026-11-26) for a code-quality plugin reflects broad cross-ecosystem appeal — the minimalism philosophy is platform-agnostic and the multi-platform distribution lowers the barrier for polyglot teams.

## Notable Plugin Profile: Impeccable (pbakaus — Design, Cross-Agent)

**Repo**: [pbakaus/impeccable][impeccable] | **License**: Apache-2.0 | **Stars**: 117,355★/7,024 forks (`gh api`, checked 2026-11-26) | **Category**: Design review

Impeccable is a "design vocabulary for your coding agent" — 24 slash commands grouped into Steer (`bolder`, `quieter`, `distill`, `colorize`, `typeset`, `layout`, `animate`, `delight`, `overdrive`), Review (`critique`, `audit`), Finish (`polish`, `harden`, `clarify`, `adapt`, `optimize`, `onboard`), and Iterate-live (`live`, `generate`), plus `shape`/`init`/`document`/`extract` for setup. Its own framing: each command "loads a playbook written for that one move and points it at one target," addressing the recurring "AI slop" look (Inter font, purple-to-blue gradients, cards nested in cards) that shows up "across models and projects" when an agent is given no design direction. A **62-rule, no-LLM detector** (`npx impeccable detect`) catches pattern tells plus accessibility/contrast issues on a rendered page, runs in CI with `--github` annotations, and backs a design hook that scans every UI file an agent edits before it calls the work done.

Explicitly cross-agent, not CC-exclusive: works with Claude Code, Cursor, Codex CLI, GitHub Copilot, Devin, Replit Agent, Gemini CLI, Grok Build, OpenCode, Google Antigravity, Kiro, Trae, Rovo Dev, Qoder, Mistral Vibe, Pi, Hermes Agent, DeepSeek Harness and Veto, each with its own skills-folder path documented in the README; a Chrome extension overlays the same findings on any live page. **Claude Code install**: `/plugin marketplace add pbakaus/impeccable`, then open `/plugin` and install Impeccable (or `npx impeccable install`, which detects installed tools and offers the hook).

**Caveat**: "Live mode" apply can fall back to running the `codex` or `claude` CLI with `--dangerously-bypass-approvals-and-sandbox` / `--permission-mode bypassPermissions` and the user's inherited environment when no live session is polling. The README's own caution — "review it before using live mode in an unfamiliar repo" — is stated two sentences earlier, about a separate risk (the optional `impeccable:manual-edit-validate` script that Apply also runs with the user's permissions), not specifically about this bypass-approvals fallback, though the same logic applies to both.

See also the Cursor-hosted cross-harness pack [pstack](CC-community-skills-landscape.md#cursorplugins-pstack-lauren-tan) (playbook-router skill, installable in Claude Code).

## Notable Plugin Profile: Elephant-Goldfish Model (Google — Design/Spec Review, Cross-Agent)

**Repo**: [google/elephant-goldfish-model][egm] | **License**: Apache-2.0 | **Stars**: 25,761★/1,912 forks (`gh api`, read 2026-12-07; 23,170★/1,710 on 2026-11-26) | **Category**: Spec review

EGM pairs two agent roles for spec-driven work: "Elephant," a context-holding drafter that keeps the project's context and drafts a specification, and "Goldfish," a fresh-context reviewer that examines the draft and its referenced source material without the drafting conversation — "Design with an elephant. Review with a goldfish," per the README. A human still makes the architectural trade-offs and approves the specification before implementation. Skills cover brainstorm, draft, resolve, bootstrap, review, review-loop and drift-report; if the host agent cannot spin up a genuinely fresh subagent context for the Goldfish step, EGM stops the review rather than fake it.

Not CC-exclusive — Claude Code is one of four installable surfaces: `claude plugin marketplace add google/elephant-goldfish-model` then `claude plugin install egm@egm`, alongside Codex CLI, Antigravity CLI, and a separate ChatGPT/Codex-desktop plugin listing. The README states plainly that EGM is "not an officially supported Google product." Conceptually the same shape as the fresh-context-reviewer pattern this corpus has already noted elsewhere (independent verification by an agent with no memory of the authoring conversation), here applied to specs rather than diffs.

## Notable Plugin Profile: codex-plugin-cc (OpenAI Codex → CC delegation)

[openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc) — an **official OpenAI** plugin (Apache-2.0, ~35.5k★ as of 2026-11-26, v1.0.6) that runs Codex from inside a CC session for review or task delegation. Notable for building entirely on CC's own extension surface: slash commands (`/codex:review`, `/codex:adversarial-review`, `/codex:rescue`, `/codex:transfer`, …), a `codex-rescue` subagent, and a **`Stop`-hook review gate** that can block Claude's response when Codex flags issues; plus background delegation and full session transfer. A rival lab productizing cross-agent delegation on CC primitives. Full analysis: [CC-codex-plugin-cc-analysis.md](CC-codex-plugin-cc-analysis.md).

## Community Mod Catalogs

Mods — plugins whose JavaScript/TypeScript handlers run inside Claude Code and can draw UI (first-party
coverage: [CC-mods-function-hooks-analysis.md](../cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md))
— drew community catalogs and guides within weeks of becoming default-on in v2.1.287 (checked 2026-10-22;
none is Anthropic's). The catalogs failed the pruning rule and are under [Not included](#not-included).

| Catalog | What it is | Licence / size | Notes |
|---|---|---|---|
| [ruvnet field guide (gist)][ruvnet-mods] | "Claude Code Mods: a field guide" — how-to, no mod code | No licence stated | Partly outdated: tells readers to `export CLAUDE_CODE_ENABLE_FUNCTION_HOOKS=1`, which "Claude Code v2.1.287 and later ignores" per the [first-party docs][mods-overview-cc]. Its own advice: "Grep them before you trust any guide, this one included." |

**Install-path caution.** The [explainx post][explainx-mods] and the ruvnet gist both suggest adding
`CLAUDE_CODE_PLUGIN_DIRS` to the `env` block of `~/.claude/settings.json`, which loads those mod
directories into *every* session (the explainx post itself says it "could not verify end to end in the
app"). Since "Mods aren't sandboxed" ([first-party docs][mods-overview-cc]), our advice is to prefer the per-session
`--plugin-dir` or a marketplace install, and run `claude plugin validate` on a mod before trusting it.

## Notable Plugin Profile: lot-map (Live Session Map Mod)

**Repo**: [alexeyw/lot-map][lot-map] | **License**: MIT (LICENSE file, "Copyright (c) 2026 Aleksei
Volodin") | **Stars**: 1,179★/123 forks (`gh api`, checked 2026-11-26) | **Category**: Agent observability /
visualization

lot-map is a concrete example of a [mod](../cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md)
(`hooks/hooks.json` → `{"modules": ["./register.tsx"]}`, the mod file layout documented above) rather
than an external app: it draws a live node-map in a pane beside the chat, with tool calls, model
steps, hooks, skills and subagents each sending a pulse from a centre node (default label "CLAUDE")
out to one of ten "stations" — You, Model, Memory, Files, Shell, Network, Browser, Agents, Skills,
Hooks — as they happen; a spoke thickens the more its station is used, and a fading route line traces
the last few hops. Its own README: "Built and tested on Claude Code 2.1.321 on macOS; users report it
working on Windows as well" (wording as read 2026-11-12; not found in the README on 2026-11-26, unverified) (mods require CC v2.1.287+, per the native-feature doc above). The README's
own demo GIF is explicitly "a made-up session replayed through the mod's own drawing code," not a
captured real run.

**Basics** (first-party, `gh api`): repo created 2026-11-09, last pushed 2026-11-22 (checked 2026-11-26) — it
had 407★/45 forks at 3 days old and now has 1,179★/123 forks; `plugin.json` reports version 0.14.1,
with 14 tags and a GitHub Release v0.14.1 (it had none on 2026-11-12). The repo description now says
"in 8 languages", and `userConfig.language` lists eight (`en`, `ru`, `es`, `fr`, `de`, `it`, `pt`, `vi`), so the earlier stale-count note no longer applies.

**Install**: `/plugin install lot-map --marketplace alexeyw/lot-map`. The pane opens by itself when a
session starts; in a terminal it needs at least 144 columns and draws text only, otherwise `/lot-map`
opens it.

**How it integrates with CC**: it hooks the session's start, prompts, turns, model steps, tool calls,
skills and compaction, plus three settings-hook events — `PreToolUse` (reads whether a settings hook
refused, asked permission, or took a moment on a call), and `UserPromptSubmit`/`SessionStart` (reads
context a settings hook added). Per its README, verbatim: "Each of its hooks passes the event on as it
came and returns what came back as it was: it changes no input, no result, no context and no
permission decision, and makes none of its own." This is a read-only observation layer built on the
native Mods mechanism above — a contrast with [Agent Flow](CC-agent-flow-visualizer-analysis.md),
which captures the same kind of session activity from *outside* the process, via an HTTP hook server
and Codex rollout-file tailing. It also asks Claude Code for context-window usage after each model
step (`$.session.usage()`) and persists one thing between sessions — the name of the model last used
per project folder (`$.store`), so it can flag a model change — confirmed by a read of
`hooks/register.tsx` on 2026-11-12.

**Privacy claim**: its README states, verbatim, that the mod "makes no network requests, reads no
files, runs no processes, calls no model and adds nothing to the conversation"; `PRIVACY.md` makes
the same claims across separate bullets, in different wording. This is self-reported; a read of
`hooks/register.tsx` and `hooks/map.ts` (2026-11-12) found no calls
to network, filesystem, process-spawn or model namespaces — consistent with the claim, but a source
read is not an independent audit. The same README also states the counterweight any mod carries by
design: it "is handed every call's whole input, including command lines and the text written to
files," and takes only short labels from that (a file's last two path segments, a URL's host, a shell
command's name, never a full command line or file contents) — per the native Mods docs above, "a mod
can read and write your files, start processes, and make network requests" with the installing user's
own access, so this scoping is enforced by the mod's own code, not by a sandbox.

**Caution**: very young (created 2026-11-09) with a fast-moving CHANGELOG — 0.3.6 through 0.5.1 all
land on 2026-11-11 (the 0.5.1 baseline of 2026-11-12; now 0.14.1), including one feature (a Hooks-station row) removed in 0.4.0 for an unnamed plugin
catalogue's verification rule, then restored in 0.5.0 — so no settled track record yet. The README
itself flags the update-trust model: a marketplace added from this repo follows its `main` branch, "so
an update brings whatever is there: read the diff before updating if that matters to you."

## Notable Plugin Profile: Roboflow (Computer Vision, Cross-Agent)

**Repo**: [roboflow/computer-vision-skills][rf-skills] | **License**: Apache-2.0 | **Stars**: 63★ (`gh api`, read 2027-01-01) | **Category**: Computer vision

Roboflow, a computer vision platform vendor, ships one official plugin that bundles 14 skills
(data management, training and evaluation, inference, batch processing, Universe datasets, plans
and pricing, and more) with a hosted MCP server at `mcp.roboflow.com`. The README splits the two
jobs: the MCP server gives live, authenticated tools for projects, images, annotations, versions,
models and Workflows; the skills hold the guidance and playbooks. Sign-in is OAuth into a Roboflow
Workspace. An API key sent in an `x-api-key` header is the documented fallback for headless
clients. In Claude Code: `claude plugin marketplace add roboflow/computer-vision-skills`, then
`claude plugin install roboflow` and `claude mcp login plugin:roboflow:roboflow`. The plugin is also
listed for Claude, Cursor and Microsoft Copilot, and the skills alone install with the `npx skills` CLI
into `.claude/skills/` ([README][rf-skills]). The ChatGPT and Codex package differs: it connects to an
`/openai/mcp` endpoint that hides some tools, leaves out one skill that needs them and swaps in
ChatGPT versions of a few files ([AUTHORING.md][rf-skills-authoring]).

The plugin is the agent face of Roboflow's open-source vision stack. Each repo has its own licence
(`gh api`, read 2027-01-01; trackers 2027-01-02):

| Repo | What it is | Licence | Stars, release |
|---|---|---|---|
| [supervision][rf-supervision] | Python toolkit around any detector: one `sv.Detections` type for RF-DETR, Ultralytics, Transformers, SAM and others, plus annotators, zones and dataset tools | MIT | 52,395★, 0.34.4 |
| [rf-detr][rf-detr] | Real-time detection and segmentation model ([arXiv:2511.09554][rf-detr-paper], ICLR 2026) | Apache-2.0 for the `rfdetr` package and the Nano to Large detection, all segmentation models and the keypoint model (preview); Atto, Femto, Pico, XL and 2XL detection are [PML 1.0][rf-pml] (`rfdetr[plus]`): any use needs a Roboflow platform plan or agreement in good standing, and commercial self-hosting needs the Enterprise add-on | 10,478★, 1.14.3 |
| [inference][rf-inference] | Server to run vision models and Workflows on a machine or edge device | Apache-2.0 core; models under their own licences; the enterprise folders (`inference/enterprise`, `inference_cli/lib/enterprise`) are source-available and need an Enterprise contract for production use (GitHub shows NOASSERTION) | 2,529★, v1.13.0 |
| [trackers][rf-trackers] | Multi-object tracking library: re-implementations of SORT, ByteTrack, OC-SORT, BoT-SORT, C-BIoU and McByte from their papers behind one `update()` call, for any detector that outputs boxes (McByte needs torch, SAM and Cutie, which are not installed by default); takes and returns `sv.Detections`, and a `trackers track` CLI runs detection and tracking on a video or stream (detection needs the `detection` extra). The README reports its own scores on MOT17, SportsMOT, SoccerNet and DanceTrack and contrasts its licence with AGPL-3.0 trackers such as BoxMOT | Apache-2.0 | 4,045★, 2.7.3 (read 2027-01-02) |

RF-DETR's README reports 48.4 COCO AP50:95 at 2.3 ms for Nano and 56.5 at 6.8 ms for Large, without
naming the hardware in that table. These are vendor-reported figures; this corpus has not reproduced them. The README also notes that the
YOLO models it compares against are AGPL-3.0, which is the licence point for anyone picking a
detector for a closed product.

## Ecosystem Observations

1. **Business-function plugins** (Sales, Marketing, Legal) exist only in the ccplugins registry — the awesome-claude-code list is developer-focused
2. **Ralph Wiggum Pattern** appears in both catalogs, confirming community convergence on autonomous loop workflows
3. **5 official plugins** are tracked by ccplugins, establishing a baseline for the official-to-community plugin ratio (~1:37, 5 of ~192 as of 2026-11-26)
4. **Git workflow** is disproportionately represented (14 plugins in ccplugins, unchanged at the 2026-11-26 recount, + numerous entries in awesome-cc), suggesting this is the primary CC extension use case

## Cross-References

- [CC-official-plugins-landscape.md](../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md) — official Anthropic plugins (the 5 tracked by ccplugins)
- [CC-plugin-packaging-research.md](../cc-native/plugins-ecosystem/CC-plugin-packaging-research.md) — plugin packaging format and distribution
- [CC-community-skills-landscape.md](CC-community-skills-landscape.md) — skill libraries (gstack, pm-skills)
- [CC-cowork-plugins-enterprise-analysis.md](../cc-native/plugins-ecosystem/CC-cowork-plugins-enterprise-analysis.md) — Cowork/enterprise plugin distribution

## Not included

Entries removed under the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-21).

| Name | Reason | Date | Link |
|---|---|---|---|
| ybouhjira/claude-code-tts | 21 stars; last push 2026-01-25; no measured benefit or named independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/ybouhjira/claude-code-tts> |
| ~cg/claude-code-tts | Hosted on sr.ht, not GitHub; recently active, but no measured benefit or named independent users found (checked 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://git.sr.ht/~cg/claude-code-tts> |
| ktaletsk/claude-code-tts | 20 stars; last push 2026-02-02; no measured benefit or named independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/ktaletsk/claude-code-tts> |
| LAURA-agent/Claude-to-Speech | 20 stars (repo now at TwinPeaksTownie/Claude-to-Speech); last push 2026-03-31; no measured benefit or named independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/TwinPeaksTownie/Claude-to-Speech> |
| johnmatthewtennant/mcp-voice-hooks | 130 stars; no licence; no measured benefit or named independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/johnmatthewtennant/mcp-voice-hooks> |
| husniadil/cc-hooks | 19 stars; no measured benefit or named independent users in its README (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/husniadil/cc-hooks> |
| shanraisshan/claude-code-hooks | 572 stars; last push 2026-06-04; no measured benefit or named independent users in its README (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/shanraisshan/claude-code-hooks> |
| jarrodwatts/claude-stt | Archived (last push 2026-03-13), 364 stars, below the one-dated-line adoption bar; superseded by native `/voice` (`gh api` 2026-11-21). Reassess: un-archived with a new release, if native `/voice` leaves a gap | 2026-11-21 | <https://github.com/jarrodwatts/claude-stt> |
| Traves-Theberge/Wake-Word | 7 stars; no measured benefit or named independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/Traves-Theberge/Wake-Word> |
| SergeyKirk/hey-claude | 1 star; no measured benefit or named independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/SergeyKirk/hey-claude> |
| bacharyehya/talk-to-claude | No usable artifact: repo removed (404 on 2026-11-02 and on 2026-11-22, `gh api`). Reassess: the repo or a successor published | 2026-11-21 | `github.com/bacharyehya/talk-to-claude` (removed) |
| iusztinpaul/squid | 218 stars; no measured benefit or named independent users in its README (`gh api` 2026-11-21); the only adoption evidence was the author's own writeup. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/iusztinpaul/squid> |
| OneWave-AI/claude-code-mods | 32 stars; no measured benefit or named independent users; self-described partner status unverified (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/OneWave-AI/claude-code-mods> |
| whyashthakker/awesome-claude-code-mods | 124 stars; created 2026-10-03; the README reports test counts ("70 strict plugin validations and 390 native tests"), not a measured benefit, and names no independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/whyashthakker/awesome-claude-code-mods> |
| claude-mods.com | Unofficial mod directory ("lists 293 mods"); no operator, users or usage numbers named on the site (checked 2026-11-21). Reassess: a named operator plus users or usage numbers | 2026-11-21 | <https://claude-mods.com/> |

## Sources

| Source | Content |
|---|---|
| [awesome-claude-code][acc] | Curated resource list |
| [awesome-claude-code-plugins][accp] | Installable plugin registry with marketplace format |
| [pbakaus/impeccable][impeccable] (README + `gh api`, 2026-11-12) | Design-vocabulary plugin: commands, 62-rule detector, cross-agent install table |
| [google/elephant-goldfish-model][egm] (README + `gh api`, 2026-11-12) | Elephant/Goldfish drafter-reviewer spec-review plugin |
| [explainx.ai post][explainx-mods] · [ruvnet gist][ruvnet-mods] | Community mod catalogs and guides (checked 2026-10-22) |
| [roboflow/computer-vision-skills][rf-skills] · [supervision][rf-supervision] · [rf-detr][rf-detr] · [inference][rf-inference] (READMEs + `gh api`, read 2027-01-01) · [trackers][rf-trackers] (README + `gh api`, read 2027-01-02) | Roboflow plugin: 14 skills + hosted OAuth MCP; per-repo licences; vendor-reported RF-DETR figures |
| [Mods overview][mods-overview-cc] | First-party: "Mods aren't sandboxed"; `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` ignored from v2.1.287 |
| [alexeyw/lot-map][lot-map] (README, LICENSE, PRIVACY.md, CHANGELOG.md, `plugin.json`, `hooks/register.tsx`, `hooks/map.ts` + `gh api`, 2026-11-12) | Live session-map mod: repo stats, license, install, hooked events, privacy claims, source read for network/fs/process calls |

[ponytail]: https://github.com/DietrichGebert/ponytail
[explainx-mods]: https://www.explainx.ai/blog/awesome-claude-code-mods-50-open-source-mods-install-guide-2026
[ruvnet-mods]: https://gist.github.com/ruvnet/a485e930b148185197fc53fd38b429ea
[mods-overview-cc]: https://code.claude.com/docs/en/plugins/mods/overview
[rf-skills]: https://github.com/roboflow/computer-vision-skills
[rf-supervision]: https://github.com/roboflow/supervision
[rf-detr]: https://github.com/roboflow/rf-detr
[rf-detr-paper]: https://arxiv.org/abs/2511.09554
[rf-pml]: https://github.com/roboflow/rf-detr_plus/blob/main/LICENSE
[rf-skills-authoring]: https://github.com/roboflow/computer-vision-skills/blob/main/AUTHORING.md
[rf-inference]: https://github.com/roboflow/inference
[rf-trackers]: https://github.com/roboflow/trackers
[impeccable]: https://github.com/pbakaus/impeccable
[egm]: https://github.com/google/elephant-goldfish-model
[acc]: https://github.com/hesreallyhim/awesome-claude-code
[accp]: https://github.com/ccplugins/awesome-claude-code-plugins
[claude-seo]: https://github.com/AgriciDaniel/claude-seo
[claude-seo-site]: https://claude-seo.md
[claude-seo-readme]: https://github.com/AgriciDaniel/claude-seo/blob/main/README.md
[seo-audit-skill]: https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo-audit/SKILL.md
[tts-voice]: https://github.com/mbailey/voicemode
[realtimetts]: https://github.com/KoljaB/RealtimeTTS
[voice-docs]: https://code.claude.com/docs/en/voice-dictation
[moonshine]: https://github.com/moonshine-ai/moonshine
[whispercpp]: https://github.com/ggml-org/whisper.cpp
[vosk]: https://alphacephei.com/vosk/
[lot-map]: https://github.com/alexeyw/lot-map
