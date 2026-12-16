---
title: CC Plugin Packaging Research
source: https://code.claude.com/docs/en/agent-sdk/plugins
purpose: Evaluate packaging project skills, agents, and rules as a CC Plugin — including migration from repo-local configuration to a plugin-based integration.
created: 2026-03-07
updated: 2026-12-16
status: research
---

## Context

This research evaluates whether a project's CC configuration — skills, agents, hooks, and behavioral rules — would benefit from being packaged as a CC Plugin instead of remaining as repo-local files. The tradeoff is portability and versioned distribution vs simplicity of direct repo-local management.

## What CC Plugins Are

Plugins are portable directory bundles that extend Claude Code with commands, agents, skills, hooks, and Model Context Protocol (MCP) servers ([source][sdk-plugins]). They load in the Claude Agent SDK (local plugins only, per [the SDK page][sdk-plugins]) and in Cowork and claude.ai, where a different set of components loads (for example, plugins with a top-level `bin/` directory are not installed) ([source][plugin-manifest-ref]).

### Plugin Structure

```text
my-plugin/
├── .claude-plugin/
│   └── plugin.json          # Optional: manifest (auto-discovery if omitted)
├── commands/                 # Skills as flat .md files (use skills/ for new plugins)
│   └── custom-cmd.md
├── agents/                   # Custom subagents
│   └── specialist.md
├── skills/                   # Agent Skills (SKILL.md)
│   └── my-skill/
│       └── SKILL.md
├── hooks/                    # Event handlers
│   └── hooks.json
└── .mcp.json                # MCP server definitions
```

([source][sdk-plugins])

### Loading Plugins

```python
# Agent SDK (Python)
async for message in query(
    prompt="Hello",
    options=ClaudeAgentOptions(
        plugins=[
            {"type": "local", "path": "./my-plugin"},
        ]
    ),
):
    pass
```

```bash
# CLI — install from marketplace or local
/plugin install my-plugin@marketplace
# Or reference by path in settings

# Fetch a plugin .zip archive from a URL for the current session only (v2.1.129, unverified)
claude --plugin-url https://example.com/my-plugin.zip
```

**`--plugin-url <url>` (v2.1.129, unverified; see the [plugin commands reference][plugin-cli-ref])**: Fetches a plugin `.zip` archive from a URL and loads it for the current session without installing to `~/.claude/plugins/`. Useful for one-shot use of a remote plugin, CI testing of unpublished plugins, or ephemeral sessions where a persistent install is undesirable.

([source][sdk-plugins])

### Key Mechanics

- Commands namespaced: `plugin-name:command-name` ([source][sdk-plugins])
- `commands/` holds skills as flat Markdown files; the SDK page says to use `skills/` for new plugins and that Claude Code supports both locations ([source][sdk-plugins], checked 2026-11-26)
- Plugins discovered via `.claude-plugin/plugin.json` manifest ([source][sdk-plugins])
- CLI-installed plugins stored in `~/.claude/plugins/` ([source][sdk-plugins])
- Plugins loaded at session init; appear in system init message ([source][sdk-plugins])
- Skills within plugins follow standard SKILL.md format with progressive disclosure ([source][skill-dev])

## Typical Project Structure vs Plugin Structure

| Project Component | Typical Location | Plugin Equivalent | Notes |
| ----------------- | ---------------- | ----------------- | ----- |
| Skills | `.claude/skills/` | `plugin/skills/` | Direct mapping — SKILL.md format identical |
| Agents | `.claude/agents/` | `plugin/agents/` | Direct mapping — .md format identical |
| Rules | `.claude/rules/` | No plugin equivalent | Rules are repo-local only; not portable via plugins |
| CLAUDE.md / project instructions | `./CLAUDE.md` | No plugin equivalent | Project instructions are repo-local |
| Hooks | `.claude/settings.json` hooks | `plugin/hooks/hooks.json` | Can be ported to plugin hooks format |
| MCP servers | `.claude/settings.json` mcpServers | `plugin/.mcp.json` | Can be ported to plugin MCP config |
| Automation scripts | `scripts/` or similar | `plugin/commands/` | Could expose as slash commands |

## Direct Edit vs Plugin Packaging

When a project's CC configuration grows beyond a single repo, there are three options:

### Option A: Direct Edit (Repo-Local)

- **Effort**: Minimal — edit files in `.claude/` directly
- **Scope**: Project-local only
- **Maintenance**: Update `.claude/` files directly when adding new skills/agents
- **Portability**: None — tied to this repo

### Option B: Plugin Packaging

Package project skills, agents, and automation commands as a plugin:

```text
example-plugin/
├── .claude-plugin/
│   └── plugin.json
├── commands/                # skills as flat .md files — use skills/ for new plugins
│   ├── loop-init.md         # /example-plugin:loop-init
│   ├── loop-run.md          # /example-plugin:loop-run
│   └── loop-status.md       # /example-plugin:loop-status
├── agents/
│   ├── backend-architect.md
│   ├── python-developer.md
│   ├── code-reviewer.md
│   └── ...
├── skills/
│   ├── designing-backend/SKILL.md
│   ├── implementing-python/SKILL.md
│   ├── reviewing-code/SKILL.md
│   └── generating-prd/SKILL.md
└── hooks/
    └── hooks.json           # quality gates
```

- **Effort**: 2-4 hours to create plugin manifest + restructure
- **Scope**: Portable across projects and teams
- **Maintenance**: Plugin version management; separate from repo
- **Portability**: High — reusable across projects

### Option C: Hybrid (Recommended)

Keep project instructions and rules as repo-local (they're project-specific). Separately evaluate plugin packaging only for components that would benefit from cross-project reuse.

| Component | Keep Repo-Local | Package as Plugin | Rationale |
| --------- | --------------- | ----------------- | --------- |
| Project instructions / behavioral rules | Yes | No | Project-specific behavioral rules |
| `.claude/rules/` | Yes | No | Project-specific context rules |
| `.claude/skills/` | Yes | Future | Skills are project-tailored; plugin only if reusing across projects |
| `.claude/agents/` | Yes | Future | Agent definitions reference project-specific patterns |
| Automation loop commands | Yes | Future | Loop scripts are project infrastructure; plugin if standardizing across repos |
| MCP config | Yes | No | Project-specific server endpoints |

## Plugin Packaging: When It Makes Sense

Based on external research on plugin adoption patterns:

**Package as plugin when** ([source][skill-dev], [source][plugin-structure]):

- Skills/agents are **domain-generic** (e.g., "code-reviewer" applicable to any Python project)
- Multiple repos need the **same configuration** (e.g., org-wide security review agent)
- You want **versioned distribution** via marketplace or private GitHub repo
- The Agent SDK is used for **programmatic agent orchestration** beyond CLI

**Keep repo-local when** ([source][cc-mem]):

- Configuration references **project-specific paths, patterns, or conventions**
- CLAUDE.md / rules contain **behavioral rules tied to this codebase**
- Skills reference **project-specific files** (e.g., source modules unique to your project)
- No cross-project reuse demand exists

## Common Pitfalls

Observed failure modes when packaging plugins, derived from production experience
with the [qte77/claude-code-plugins](https://github.com/qte77/claude-code-plugins)
marketplace ([PR #16](https://github.com/qte77/claude-code-plugins/pull/16))
and cross-referencing official Anthropic plugins ([source][cc-plugins-official]).

### 1. Duplicate Hooks from Explicit Manifest Reference

**Symptom** (error string unverified): "Duplicate hooks file detected: ./hooks/hooks.json resolves to
already-loaded file"

**Cause**: `plugin.json` includes `"hooks": "./hooks/hooks.json"`, but CC
auto-loads `hooks/hooks.json` at the standard path by convention. The manifest
field is *additive* — it loads files *in addition to* the auto-discovered
standard path ([source][cc-plugins-ref]).

**Fix**: Remove the `hooks` field from `plugin.json` when hooks live at the
standard `hooks/hooks.json` path. Only use the field for non-standard paths.

```json
// WRONG — causes duplicate error
{
  "name": "my-plugin",
  "hooks": "./hooks/hooks.json"
}

// CORRECT — hooks/hooks.json auto-discovered
{
  "name": "my-plugin"
}

// CORRECT — additional hooks file at non-standard path
{
  "name": "my-plugin",
  "hooks": "./config/extra-hooks.json"
}
```

**Evidence**: All official Anthropic plugins (security-guidance, hookify,
ralph-loop, code-review) omit the `hooks` field entirely and rely on
auto-discovery ([source][cc-plugins-official]).

### 2. Manifest is Optional — Prefer Auto-Discovery

The `plugin.json` manifest is optional. If omitted, CC auto-discovers components
at standard paths; the plugin name comes from the marketplace entry, or from the
directory name only when loaded with `--plugin-dir` ([source][plugin-manifest-ref]).

**Rule**: Only add component path fields (`commands`, `agents`, `skills`,
`hooks`, `mcpServers`) when files are at *non-standard* locations. Standard
locations are auto-discovered unless a `commands` or `agents` field replaces the default scan.

| Component | Standard Path (auto-discovered) | Manifest field needed? |
| --------- | ------------------------------- | ---------------------- |
| Hooks | `hooks/hooks.json` | No — only for additional hook files |
| MCP | `.mcp.json` | No — only for additional configs |
| LSP | `.lsp.json` | No — only for additional configs |
| Skills | `skills/` | No — only for additional directories |
| Agents | `agents/` | Setting it replaces the default scan; entries must be `.md` files, not directories ([source][plugin-manifest-ref]) |
| Commands | `commands/` | Setting it replaces the default scan ([source][plugin-manifest-ref]) |

### 3. Plugin Cache and Symlink Resolution

Marketplace plugins are copied to `~/.claude/plugins/cache/` at install time.
Symlink handling during this copy depends on where the link resolves
([source][host-marketplace]; for local-path installs and `command` sources in copy mode, only within-plugin symlinks are preserved and all others are skipped):

- **Resolves within the plugin's own directory** (e.g., shared rules
  referenced from multiple skills) — **preserved as a relative symlink** in
  the cache, not dereferenced.
- **Resolves elsewhere in the same marketplace** — dereferenced; the
  target's content is copied in its place.
- **Resolves outside the marketplace** — skipped entirely, for security.

This means DRY patterns using symlinked references (e.g., shared rules across
skills) work both during development and after marketplace installation.

Changing `plugin.json` in the marketplace source does **not** propagate to
already-installed users until the computed version changes (a manifest `version` pins it, so bump it on each release); a user can also update manually with `claude plugin update` ([source][host-marketplace]).

**Implication**: Always bump `version` in `plugin.json` (or `marketplace.json`)
when publishing fixes. Users with cached copies won't see changes otherwise.

### 4. Official Plugin Pattern — Minimal Manifests

Anthropic's official plugins use minimal manifests with only metadata fields
(`name`, `version`, `description`, `author`, `homepage`). No component path
fields. This is the recommended baseline ([source][cc-plugins-official]):

```json
{
  "name": "security-guidance",
  "version": "2.0.21",
  "description": "Security review for Claude-generated code. Pattern-based warnings on edits, LLM-powered diff review on Stop, and an agentic commit reviewer that catches injection, XSS, SSRF, hardcoded secrets, and 25+ other vulnerability classes.",
  "author": {
    "name": "David Dworken",
    "email": "dworken@anthropic.com"
  },
  "homepage": "https://github.com/anthropics/claude-plugins-official/tree/main/plugins/security-guidance"
}
```

### 5. Version Pinning for Reproducible Installs

Plan 0009's coverage gap list flagged "Plugins · Reproducible" as unscored: the
packaging docs cover manifests and versions but, as of that gap analysis, not
whether a rebuild is deterministic. Checked directly against the current
manifest and marketplace references ([source][plugin-manifest-ref],
[source][plugin-marketplace-ref]):

- **`plugin.json` `version`**: "Setting it pins the plugin to that version
  until you change it" — but this pin is inert for a plugin with a `command`
  source, one from a marketplace hosted on claude.ai, or one loaded in place
  from a local-directory marketplace ([source][plugin-manifest-ref]).
- **Marketplace entry `ref`/`sha`** (on `github`, `url`, and `git-subdir`
  plugin sources): `ref` is a branch or tag ("defaults to the repository's
  default branch" — mutable); `sha` is "a full 40-character lowercase commit
  SHA." Setting both makes Claude Code check out `sha`, and "installation
  succeeds even if the branch or tag named by `ref` has since been deleted
  upstream, as long as the commit is still reachable" ([source][plugin-marketplace-ref]).
- **`archive` plugin source `sha256`**: pins the source to a content digest —
  "Claude Code refuses a download that doesn't match" ([source][plugin-marketplace-ref]).

So the reproducibility primitive exists (commit-SHA and content-hash pinning),
but it is opt-in per marketplace entry: the default `ref`-only or bare-`version`
path is a mutable pointer, not a deterministic rebuild. A marketplace that
never sets `sha`/`sha256` gives no stronger guarantee than "same branch name,"
which can silently move.

**Rubric** (`scored 2026-09-30`, CC's plugin/marketplace packaging system as
shipped):

`subject: plugins`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [docs][cc-plugins] (project scope shares plugin *enablement* via committed `.claude/settings.json`, but "each collaborator still installs it on their own machine" — the plugin artifact itself isn't a shared store) | no [docs][cc-plugins] (plugins install per-machine into `~/.claude/plugins/`; "a cloud session... doesn't load the plugins in your local settings" — explicitly not cross-machine) | partial [docs][plugin-marketplace-ref] (`sha`/`sha256` pinning exists but is opt-in; default `ref`/`version` alone is a mutable pointer) | yes [docs][plugin-manifest-ref] (`dependencies`, `userConfig`, swappable MCP/LSP servers) | yes [docs][plugin-marketplace-ref] (git-backed marketplace sources; `renames` map tracks plugin history) | no data [docs][plugin-manifest-ref] (install/update events aren't logged with an audit trail in the docs reviewed) |

## Plugin lifecycle per the vendor docs (read 2026-12-11)

The vendor docs now carry dedicated pages for testing, measuring, recommending, vetting, administering and
publishing plugins. Everything below is documented behaviour from those pages (read 2026-12-11); none of it was run
here. Mods (plugins that run JavaScript inside Claude Code) have their own doc,
[CC-mods-function-hooks-analysis.md](CC-mods-function-hooks-analysis.md), and are left out.

### Evals: `claude plugin eval`

- **Requirements**: Claude Code v2.1.269 or later, plus git 2.31 or later if git is installed
  ([plugin evals][plugin-evals]). Every run and every model-judged grader is a real model call on the user's
  account, so it counts against plan usage or the API bill.
- **Suite layout**: an `evals/` directory inside the plugin. Each case is a subdirectory with a `prompt.md`
  (frontmatter holds run limits such as `max_turns` and `allowed_tools`; the body is the prompt a user would type)
  and one or more graders under `graders/`, with an optional `case.yaml` for workspace seeding. `claude plugin eval init`
  has Claude write the cases interactively; `init --bare <name>` writes a blank template and is the route in CI
  ([plugin evals][plugin-evals]).
- **Graders**: six types. `regex`, `tool_used`, `tool_order` and `file_exists` are computed from the transcript and
  files at no model cost; `llm` and `baseline` call a judge model. The page states there are no custom-code graders
  ([plugin evals][plugin-evals]).
- **Scoring**: each case runs three times with the plugin and three times without it by default, and reports `WITH`,
  `W/OUT` and their difference `Δ`. A case passes at `--threshold` (default `1.0`). Graders that cannot pass without
  the plugin, such as a `tool_used: Skill` check, are shown as indicators and left out of the score in two-arm runs
  ([plugin evals][plugin-evals]). The skills doc's separate `evals/evals.json` format for single-skill iteration is
  covered in [skills adoption](../agents-skills/CC-skills-adoption-analysis.md#1-agent-skills-open-standard-agentskillsio).
- **Isolation**: each run is a `claude -p` child process with a temporary home and working directory, only the
  plugin under test loaded, and personal and project configuration files absent. The page says this limits what the
  agent under test can reach and is not a boundary against the plugin's own code; hooks and real MCP servers run as
  the user, so scores for a plugin someone else wrote are advisory ([plugin evals][plugin-evals]).
- **Report and CI**: a local `report.html` and a versioned `aggregate-result.json` (`schemaVersion: 1`) under
  `evals/results/<timestamp>/`. For CI the page shows `--trust-plugin`, `--json <path>`, `--threshold`, pinned
  `--model` and `--judge-model`, `--no-publish` and `--max-cost-usd`. Exit code 0 means the suite passed, 1 a failed
  case or load or start error, 2 a partial run (cost ceiling hit or credential rejected), 130 interrupted and 143
  terminated. The baseline `Δ` is reported but never changes the exit code ([plugin evals][plugin-evals]).
- **Publishing step**: the pre-release checklist tells authors with an eval suite to run it before each release
  ([publish][plugin-publish]).

### Measure: token cost and usage

- **Cost**: `claude plugin details <plugin>` prints a component inventory and a projected always-on token figure
  (names plus `description` and `when_to_use` of skills, agents and commands, paid in every session where the plugin is
  enabled), plus per-component always-on and on-invoke estimates. Hooks and MCP servers get no estimate; the page
  points to `/context` for MCP tools. Counts are estimates. To lower the figure: shorten descriptions or split a large
  plugin; re-check triggering afterwards with an eval ([measure][plugin-measure]).
- **Shown before install**: plugins in the official marketplace show a context cost in the `/plugin` details pane,
  highlighted at 2,000 tokens or more of always-on cost; a plugin in a private marketplace has no such section
  ([measure][plugin-measure]).
- **Usage**: Claude Code does not report plugin usage back to an author. Users see their own signals in `/plugin`
  (a "Not used recently" group after at least 14 days and 10 sessions unused), `/skill-doctor`, `/doctor` and
  `/usage`. For a fleet, the page lists OpenTelemetry events (`claude_code.plugin_installed`,
  `plugin_loaded`, `skill_activated`, `hook_plugin_metrics`) and, on the Enterprise plan, an Analytics API endpoint
  with per-plugin, per-day install and invocation counts ([measure][plugin-measure]). Claude Code's telemetry
  setup is covered in [monitoring and telemetry](../configuration/CC-monitoring-telemetry-analysis.md).
- **Redaction**: official-marketplace plugin names are reported as they are; other plugin names are redacted or
  omitted unless `OTEL_LOG_TOOL_DETAILS=1` is set. The Analytics API reports official and community plugins by name and
  everything else as `third-party` ([measure][plugin-measure], [security][plugin-security]).

### Relevance and CLI hints: recommending a plugin

- **Relevance block**: a marketplace operator adds a `relevance` object (a `topic` and `signals`) to a plugin entry
  in `marketplace.json`. Signals are `cwd`, `cli`, `hosts`, `filesRead` and `manifestDeps`. Matching runs locally and
  the page says nothing is reported to Anthropic or the operator. A match yields a spinner tip, a session-start
  notice (`cwd` only) and a pin on the `/plugin` Discover tab; nothing installs automatically. Suggestions show in the
  terminal only after an administrator lists the marketplace in managed `pluginSuggestionMarketplaces`, and for any
  marketplace other than the official one also declares its source. Frequency is capped at one suggestion per three sessions. `claude plugin validate` checks the block
  ([relevance][plugin-relevance]).
- **CLI hint**: a CLI or SDK maintainer can print a one-line `<claude-code-hint v="1" type="plugin"
  value="name@marketplace" />` tag to stderr when `CLAUDECODE` is set; Claude Code strips it from tool output and
  shows a one-time install prompt. It applies only to a plugin in an official-named marketplace (the community
  marketplace does not count), only in interactive local sessions with analytics on, and is limited to one prompt per
  session and one per plugin ever ([CLI hints][plugin-cli-hints]).

### Security and trust

The vendor states that an installed plugin can run arbitrary code with the user's privileges. Hooks, monitors, MCP and
LSP servers and `bin/` executables are the code paths; skills, commands and agents enter context as instructions.
Hooks, monitors, MCP and LSP servers and processes a mod starts run outside the sandbox (calls to a plugin's MCP
tools are still tool calls under permission rules), and auto-update can change
reviewed files on disk ([security][plugin-security]). The page's review steps: check the marketplace source
(`claude plugin marketplace list`), read the `/plugin` details pane, read `hooks/hooks.json`, `.mcp.json` and `bin/`
at the source, and list contents with `claude --plugin-dir <dir> plugin details <name>`. It sorts marketplace names
into official, community (`claude-community`, `claude-plugins-community`, `healthcare`) and third-party tiers, refuses
official or community names whose source is outside `github.com/anthropics/`, and says the community catalog pins
nearly every entry to a commit SHA ([security][plugin-security]).

### Organization management, publishing and marketplaces

- **Project plugins need installing (v2.1.349)**: when a project sets up `extraKnownMarketplaces`, an interactive session no longer
  loads the plugins in its `enabledPlugins` that aren't installed. Install them, or run `/reload-plugins`
  ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), read 2026-12-16).
- **Admin controls**: the managed-settings keys `extraKnownMarketplaces`, `enabledPlugins` (`false` blocks),
  `strictKnownMarketplaces`, `blockedMarketplaces`, `disableSideloadFlags`, `pluginTrustMessage` and
  `pluginSuggestionMarketplaces`, with a control matrix saying what each cannot do. Seed directories
  (`CLAUDE_CODE_PLUGIN_SEED_DIR`, see [env vars](../configuration/CC-env-vars-reference.md)) serve containers and CI without cloning ([org][plugin-org]). The allow and block
  list behaviour in the claude.ai admin console is already covered in
  [skills adoption](../agents-skills/CC-skills-adoption-analysis.md#organization-plugin-marketplaces-distribution-modes-and-limits),
  and the device-level channels in
  [managed settings](../configuration/CC-managed-settings-fleet-analysis.md); neither is restated here.
- **Publishing**: three routes. Send the folder or a `.zip` (no updates); list the plugin in your own
  `.claude-plugin/marketplace.json` (published once the file is in the repository, auto-update off by default); or
  submit to Anthropic's directory, which needs a paid claude.ai plan, and reaches Claude Code through account sync.
  The page warns the portal applies rules the local `claude plugin validate --strict` does not check, says the
  official marketplace does not take submissions through the directory portal, and that renaming a plugin breaks
  existing installs unless a `renames` entry is set ([publish][plugin-publish],
  [create a marketplace][plugin-create-marketplace]).
- **Anthropic's marketplaces**: `claude-plugins-official` (plugins Anthropic maintains plus partner and other
  authors' plugins; added automatically in interactive terminal sessions unless policy blocks it) and
  `claude-community` (third-party plugins submitted to Anthropic; added by hand from
  `anthropics/claude-plugins-community`). The older `claude-code-plugins` marketplace is deprecated
  ([Anthropic's marketplaces][plugin-anthropic-marketplaces]). Anthropic does not review third-party marketplaces
  (same page).

### What this changes for this repo's packaging advice

The Traceable cell of the rubric above says install and update events are not logged in the docs reviewed. The
measure and security pages now document OpenTelemetry install and load events and an Enterprise-plan Analytics API
with per-plugin install and invocation counts, so the install half of that cell is out of date for an organization
that exports telemetry. The pages list no update event, so that half stands, and the whole cell stays accurate for a
solo repo with no exporter. The Tier 1 and Tier 3 recommendations below are unchanged.

## Actionable Recommendation

### Immediate (Tier 1)

**Start with repo-local configuration.** This is the minimal, KISS approach:

- Keep skills, agents, and rules in `.claude/` within the project repo
- Update project instructions directly when adding new skills or agents
- No plugin manifest or restructuring needed until cross-project reuse is required

### Future (Tier 3 — triggered by cross-project reuse)

**If your project spawns sibling repos** that need the same skills, extract domain-generic skills into a plugin:

```json
{
  "name": "shared-dev-skills",
  "version": "1.0.0",
  "description": "Shared development skills for reuse across projects",
  "skills": ["reviewing-code", "testing-python", "designing-backend"]
}
```

This is YAGNI until a second project needs these skills.

## References

- [Agent SDK Plugins docs][sdk-plugins] — plugin loading and structure
- [CC Plugins docs][cc-plugins] — full plugin development guide
- [CC Plugins reference][cc-plugins-ref] — technical specs and schemas
- [Plugin Structure skill][plugin-structure] — plugin scaffolding guide, `plugin-dev` plugin in Anthropic's official marketplace (moved from a claude-plugins.dev mirror that now returns 402, 2026-11-11)
- [Skill Development skill][skill-dev] — SKILL.md authoring best practices
- [CC Memory docs][cc-mem] — CLAUDE.md and rules (repo-local patterns)
- [Plugin manifest reference][plugin-manifest-ref] — `plugin.json` fields, `version` pinning semantics
- [Marketplace reference][plugin-marketplace-ref] — `marketplace.json` fields, `ref`/`sha`/`sha256` source pinning
- [Host and maintain a marketplace][host-marketplace] — how installed users receive updates
- [Plugin commands reference][plugin-cli-ref] — `claude plugin` subcommands
- [Test plugins with evals][plugin-evals] — `claude plugin eval` suites, graders, CI exit codes (read 2026-12-11)
- [Measure plugin cost and usage][plugin-measure] — `claude plugin details`, usage signals, telemetry events (read 2026-12-11)
- [Recommend plugins for your org][plugin-relevance] — `relevance` block and managed allowlisting (read 2026-12-11)
- [Recommend your plugin from your CLI][plugin-cli-hints] — `claude-code-hint` tag (read 2026-12-11)
- [Plugin security and trust][plugin-security] — what a plugin can run, marketplace tiers, review steps (read 2026-12-11)
- [Manage plugins for your organization][plugin-org] — managed-settings keys and control matrix (read 2026-12-11)
- [Publish and distribute a plugin][plugin-publish] — distribution routes and release checklist (read 2026-12-11)
- [Create a marketplace][plugin-create-marketplace] — `marketplace.json` walkthrough (read 2026-12-11)
- [Anthropic's marketplaces][plugin-anthropic-marketplaces] — official and community marketplaces (read 2026-12-11)

[sdk-plugins]: https://code.claude.com/docs/en/agent-sdk/plugins
[cc-plugins]: https://code.claude.com/docs/en/plugins
[cc-plugins-ref]: https://code.claude.com/docs/en/plugins-reference
[plugin-structure]: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/plugin-structure
[skill-dev]: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/skill-development
[host-marketplace]: https://code.claude.com/docs/en/plugins/host-marketplace
[plugin-cli-ref]: https://code.claude.com/docs/en/plugins/cli-reference
[plugin-evals]: https://code.claude.com/docs/en/plugin-evals
[plugin-measure]: https://code.claude.com/docs/en/plugins/measure
[plugin-relevance]: https://code.claude.com/docs/en/plugins/relevance
[plugin-cli-hints]: https://code.claude.com/docs/en/plugins/cli-hints
[plugin-security]: https://code.claude.com/docs/en/plugins/security
[plugin-org]: https://code.claude.com/docs/en/plugins/org
[plugin-publish]: https://code.claude.com/docs/en/plugins/publish
[plugin-create-marketplace]: https://code.claude.com/docs/en/plugins/create-marketplace
[plugin-anthropic-marketplaces]: https://code.claude.com/docs/en/plugins/anthropic-marketplaces
[cc-mem]: https://code.claude.com/docs/en/memory
[plugin-manifest-ref]: https://code.claude.com/docs/en/plugins/manifest-reference
[plugin-marketplace-ref]: https://code.claude.com/docs/en/plugins/marketplace-reference
[cc-plugins-official]: https://github.com/anthropics/claude-plugins-official
