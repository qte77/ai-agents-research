---
title: CC Memory System Analysis
source: https://code.claude.com/docs/en/memory
purpose: Analysis of Claude Code's dual memory system (CLAUDE.md + auto memory) for optimizing agent instructions, cross-session learning, and headless CC workflow context management.
created: 2026-03-07
updated: 2026-12-24
status: adopt
---

**Details:** Generally available (CLAUDE.md); Auto memory enabled by default

## What the Memory System Is

Two complementary mechanisms that carry knowledge across Claude Code sessions ([source][cc-mem]):

1. **CLAUDE.md files**: Human-written persistent instructions (project standards, workflows, architecture)
2. **Auto memory**: Claude-written notes accumulated from corrections and discoveries

Both load at session start. Neither is enforced configuration — they're context. Specificity and conciseness improve adherence ([source][cc-mem]).

### CLAUDE.md vs Auto Memory

| Aspect | CLAUDE.md | Auto Memory |
| ------ | --------- | ----------- |
| Author | Human | Claude |
| Content | Instructions and rules | Learnings and patterns |
| Scope | Project, user, or org | Per working tree (git repo) |
| Loaded | Every session (full file) | Every session (first 200 lines of MEMORY.md) |
| Use for | Coding standards, workflows, architecture | Build commands, debugging insights, preferences |

### CLAUDE.md Scope Hierarchy

| Scope | Location | Shared with |
| ----- | -------- | ----------- |
| Managed policy | `/etc/claude-code/CLAUDE.md` (Linux) | All users in org (cannot be excluded) |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Team via source control |
| User | `~/.claude/CLAUDE.md` | Just you (all projects) |
| Local | `./CLAUDE.local.md` | Just you (current project, gitignored) |

More specific locations take precedence. Files in parent directories load at launch; files in subdirectories load on demand when Claude reads files there ([source][cc-mem]).

### `.claude/rules/` System

Topic-specific instruction files with optional path scoping:

```text
.claude/
├── CLAUDE.md
└── rules/
    ├── code-style.md      # Always loaded (no paths frontmatter)
    ├── testing.md          # Always loaded
    └── api-design.md       # Path-scoped (see below)
```

Rules without `paths` frontmatter load unconditionally at launch with the same priority as `.claude/CLAUDE.md`. Path-scoped rules load when Claude reads matching files ([source][cc-mem]).

### Path-Scoped Rules Deep Dive

Path-specific rules use YAML frontmatter with the `paths` field:

```markdown
---
paths:
  - "src/api/**/*.ts"
---
# API Development Rules
- All endpoints must include input validation
- Use the standard error response format
```

#### Glob Syntax

| Pattern | Matches |
|---|---|
| `**/*.ts` | All TypeScript files in any directory |
| `src/**/*` | All files under `src/` directory |
| `*.md` | Markdown files in the project root only |
| `src/components/*.tsx` | React components in a specific directory |
| `src/**/*.{ts,tsx}` | Brace expansion for multiple extensions |
| `tests/**/*.test.ts` | Test files in a specific naming convention |

Multiple patterns and brace expansion are supported in a single rule ([source][cc-mem]):

```markdown
---
paths:
  - "src/**/*.{ts,tsx}"
  - "lib/**/*.ts"
  - "tests/**/*.test.ts"
---
```

#### Behavioral Rules

- **Trigger**: Path-scoped rules trigger when Claude **reads** files matching the pattern, not on every tool use ([source][cc-mem])
- **Multiple patterns**: A single rule file can specify multiple glob patterns
- **No paths field**: Rules without `paths` load unconditionally at launch
- **Subdirectory CLAUDE.md**: Files in subdirectories load on-demand when Claude reads files there — not at launch ([source][cc-mem])
- **User-level rules**: Personal rules in `~/.claude/rules/` apply to every project; loaded before project rules (lower priority) ([source][cc-mem])
- **Rules in parent directories (observed, not documented)**: the docs name only the project's `.claude/rules/` (searched recursively) and `~/.claude/rules/`; unlike `CLAUDE.md`, which "loads ... from your current working directory and every directory above it", no parent-directory loading is documented for rules ([source][cc-mem]). Observed anyway: `.claude/rules/` in parent folders of a repo (e.g. `/workspaces`, `/workspaces/qte77`) loaded into sessions started in the repo (CC 2.1.303, Codespaces, 2026-10-19). Don't rely on it; it may change.
- **Project settings come from the working directory, not parent folders**: "Claude Code reads the shared `.claude/settings.json` from the session's primary working directory, so to use a file committed at the repository root, start Claude Code there." The local `.claude/settings.local.json` is read at the git repository root when you start in a subdirectory ([settings][cc-settings-files]). Precedence between the files: see [CC-tools-inventory.md § Overlap Between Layers](../configuration/CC-tools-inventory.md#overlap-between-layers) and [CC-env-vars-reference.md § Configuration Methods](../configuration/CC-env-vars-reference.md#configuration-methods).

#### Symlinks for Cross-Project Sharing

`.claude/rules/` supports symlinks for sharing rules across projects ([source][cc-mem]):

```bash
# Link a shared rules directory
ln -s ~/shared-claude-rules .claude/rules/shared

# Link an individual file
ln -s ~/company-standards/security.md .claude/rules/security.md
```

Circular symlinks are detected and handled gracefully ([source][cc-mem]).

"Claude Code treats a symlink whose target is outside your working directory like an external import": such rules "don't load until you approve external imports for the project" ([source][cc-mem]). The docs now cover the user-level case: to load shared rules without that approval, keep them in `~/.claude/rules/`, and user-scope files such as `~/.claude/CLAUDE.md` and `~/.claude/rules/` load their imports without the dialog, except in Cowork desktop sessions, where symlinks and imports resolving outside the working directory are skipped (checked 2026-11-26). This matches our earlier observation (per-file symlinks in `~/.claude/rules/` into a separate clone loaded with no prompt in a headless run, CC 2.1.303, Codespaces, 2026-10-19).

### Monorepo Management

#### `claudeMdExcludes`

Skip irrelevant CLAUDE.md files in monorepos via `.claude/settings.local.json` ([source][cc-mem]):

```json
{
  "claudeMdExcludes": [
    "**/monorepo/CLAUDE.md",
    "/home/user/monorepo/other-team/.claude/rules/**"
  ]
}
```

- Patterns matched against **absolute file paths** using glob syntax
- Configurable at any settings layer (user, project, local, managed policy)
- Arrays merge across layers
- **Managed policy CLAUDE.md cannot be excluded** — ensures org-wide instructions always apply ([source][cc-mem])

#### Large Codebases: Anthropic's Advice (2026-05-14)

Anthropic's article on [Claude Code in large codebases][cc-large] collects patterns from its customers' deployments (vendor
advice, no measurements):

- **No index, so good starting points matter.** Claude Code searches the live files instead of an embedding index, which can
  go stale while a team keeps committing. The price is that it needs enough context to know where to look.
- **Build in this order:** CLAUDE.md, hooks, skills, plugins, then Model Context Protocol (MCP) servers. Language servers (symbol search instead of text
  search) and subagents (explore in one session, edit in another) complete the setup.
- **Make the code base navigable.** Keep the root CLAUDE.md to pointers and critical gotchas, start sessions in the
  subdirectory that matters, name the test and lint commands per subdirectory, commit `permissions.deny` rules for generated
  files, and add a short map of the top-level folders if their names do not explain themselves.
- **Let hooks maintain the setup.** A stop hook can propose CLAUDE.md updates while the session is fresh; a start hook can load the
  context of the team that owns the module.
- **Prune with each model.** Review the configuration every three to six months, and when results level off after a model release.
  Rules written for an older model can hold a newer one back. Anthropic's [best-practices post][cc-rethink] (2026-12-16) says what to cut:
  descriptions of folders and code Claude can read for itself, "think hard" lines, emphasis in capitals, step lists, fixes for mistakes older
  models made, and anything a linter or hook checks. Keep what the code can't show, with the reason. A rule that must never be broken
  belongs in a deny rule, a hook or a CI check, because "never" in CLAUDE.md is still up to the model.
  `/doctor prompt-audit` does this review ([CLI reference](../configuration/CC-cli-reference.md)).
- **Name one owner** for settings, permissions, plugins and CLAUDE.md conventions, and begin with approved skills, required code
  review and limited access.

#### Organization-Wide Managed CLAUDE.md

Centrally managed file that applies to all users on a machine ([source][cc-mem]):

| OS | Path |
|---|---|
| macOS | `/Library/Application Support/ClaudeCode/CLAUDE.md` |
| Linux / WSL | `/etc/claude-code/CLAUDE.md` |
| Windows | `C:\Program Files\ClaudeCode\CLAUDE.md` |

Deploy via MDM, Group Policy, Ansible, or similar. Cannot be excluded by individual `claudeMdExcludes` settings.

The `claudeMd` key in `managed-settings.json` can carry CLAUDE.md content inline instead of deploying a separate file (honored in managed/policy settings only) ([source][cc-mem]).

#### Additional Directories

Load CLAUDE.md from directories outside the main working directory ([source][cc-mem]):

```bash
CLAUDE_CODE_ADDITIONAL_DIRECTORIES_CLAUDE_MD=1 claude --add-dir ../shared-config
```

### Anti-Patterns

| Anti-Pattern | Problem | Fix |
|---|---|---|
| Overly broad globs (e.g., `**/*`) | Fires on every file read, defeating scoping purpose | Scope to specific directories or extensions |
| CLAUDE.md > 200 lines | Reduced adherence; more tokens consumed | Split into `.claude/rules/` files or use `@` imports |
| Conflicting instructions across files | Claude picks one arbitrarily | Periodic review; use `/memory` to audit loaded files |
| Deep `@` import chains | Increases token cost | Audit total imported size; keep chain under 400 total lines |
| Duplicate auto memory vs manual learnings | Stale or contradicting patterns | Periodic deduplication review |

### CLAUDE.md Growth and Catastrophic Remembering (arXiv 2608.11095)

["Why Does CLAUDE.md Keep Growing? Catastrophic Remembering in Agentic Coding"][claude-md-growth] (Chakrabarti, submitted 2026-08-11, CC BY 4.0) gives the "CLAUDE.md > 200 lines" anti-pattern above an empirical mechanism and a cheap fix. The paper traces unbounded instruction-file growth to **imperfect recall**: appending an instruction is always cheap, but once the rationale for an existing one is forgotten, deleting it without risking a correctness regression costs O(2^|D|) — nobody can tell which of the accumulated instructions interact to guard against a past failure, so instructions only accumulate. Mining 247,694 instruction lifetimes across 1,867 repositories, the paper reports that agentic-coding instruction files **triple over their lifetime (+226%)**, gain **+4.9 net instructions per commit**, and show deletion resistance that grows with age (log-hazard -0.032/commit). The proposed fix is minimal: attaching a short rationale comment to each instruction removed **99.3% of excess growth** in controlled runs (+211.3% -> +1.4%) and improved real-world instruction-following by up to **23.1%**. This converges with a first-party CC mechanism: [maintainer HTML comments][cc-mem] (`<!-- ... -->`) in CLAUDE.md are preserved for a human reading the file directly but stripped before injection into context — the same "keep the rationale, don't pay its token cost every session" trade the paper's fix makes. No code or dataset repository is linked from the abstract page.

**Rubric** (scored 2026-09-30): a research paper, not a shipped tool — most properties are n/a.

`subject: context`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| n/a (a finding about instruction files, not a shared store) [paper][claude-md-growth] | n/a (no deployed system described) [paper][claude-md-growth] | no data (no code or dataset link on the abstract page) [paper][claude-md-growth] | n/a (an empirical finding, not a configurable tool) [paper][claude-md-growth] | n/a (arXiv preprint; no runtime state to version) [paper][claude-md-growth] | n/a (single-paper finding; not a system with an audit trail) [paper][claude-md-growth] |

### Instruction Adherence Patterns

CC injects CLAUDE.md content wrapped in a `<system-reminder>` tag — [observed via API interception][cc-reverse-eng] and documented in the Agiflow prompt-augmentation analysis. The `<system-reminder>` framing signals to the model that the content is optionally relevant rather than unconditionally binding. As the file grows, instruction adherence degrades: instructions buried deeper in a large file are less reliably followed than those at the top.

This answers the open question "Why Claude ignores explicit MUST directives" flagged in [CC-community-skills-landscape.md][cc-skills-landscape] (claude-code-best-practice entry).

#### Conditional XML Blocks

The recommended fix is to scope domain-specific rules with [conditional XML blocks][hlyr-claude-md] rather than shrinking the file:

```markdown
<important if="you are writing or modifying tests">
- Every test must have an Arrange-Act-Assert comment block
- Mocks are forbidden for the system under test
</important>
```

The condition narrows when the block fires. This improves adherence without reducing total instruction coverage.

**Foundational vs conditional split**:

| Rule type | Treatment | Examples |
|---|---|---|
| Foundational | Unconditional (always in scope) | Project identity, tech stack, directory structure |
| Conditional | Wrapped in `<important if="…">` | Testing procedures, deployment steps, domain rules |

**Condition specificity principle**: conditions must be narrow enough to fire only when relevant. Anti-pattern: `"you are writing code"` (fires on nearly every task, defeating the purpose). Good: `"you are writing or modifying tests"` or `"you are modifying a CI workflow file"`.

HumanLayer ships an `improve-claude-md` skill that automates this restructuring ([source][hlyr-claude-md]):

```bash
npx skills add humanlayer/skills --skill improve-claude-md
```

Cross-ref: [CC-reverse-engineering-landscape.md][cc-reverse-eng] — Agiflow section documents the five injection mechanisms including the `<system-reminder>` wrapping of CLAUDE.md; [CC-community-skills-landscape.md][cc-skills-landscape] — claude-code-best-practice open research questions.

#### Practitioner Template: context-engineering-intro

[coleam00/context-engineering-intro][cei] (MIT — verified from the repo's LICENSE file, Copyright 2025 Cole Medin; 13,893 stars, last pushed 2026-03-16, both verified 2026-09-30) takes a construction-first angle on the same problem the fixes above treat reactively: instead of restructuring an existing CLAUDE.md, it is a starter template built around a **PRP (Product Requirements Prompt)** workflow — write a feature request in `INITIAL.md`, run a `/generate-prp` command (in `.claude/commands/`) to produce a research-backed implementation blueprint under `PRPs/`, then `/execute-prp` to implement it against built-in validation gates, drawing on an `examples/` folder of code patterns and a project-wide `CLAUDE.md` of global rules. Its own framing — "Context Engineering is 10x better than prompt engineering and 100x better than vibe coding" — is a marketing claim the repo ships no benchmark for. The `INITIAL.md` -> PRP -> execute-with-validation sequence independently converges on the same "write the plan down as a durable artifact before executing it" shape as this doc's own [ACE-FCA three-phase workflow](#context-engineering-workflow-ace-fca) below (Research -> Planning -> Implementation).

**Rubric** (scored 2026-09-30):

`subject: context`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no data [repo][cei] (rule 6: a git-hosted static artifact with no documented contribution flow; full repo tree checked 2026-10-02, no CONTRIBUTING file or PR template) | no data [repo][cei] (rule 6: a git-hosted static artifact with no documented contribution flow; full repo tree checked 2026-10-02, no CONTRIBUTING file or PR template) | no data (`/generate-prp` names no pinned model or deterministic settings for its research step) [repo][cei] | yes (CLAUDE.md, INITIAL.md, and the PRP commands are all plain files a user edits or replaces) [repo][cei] | yes (CLAUDE.md, INITIAL.md, and every generated PRP are markdown files meant to be committed to the project's own git history) [repo][cei] | partial (a PRP is meant to carry "research-backed" context and validation gates alongside the change, but nothing enforces that its citations stay accurate over time) [repo][cei] |

#### Do Context Files Actually Help? (arXiv 2607.27250)

A controlled ablation complicates the adherence-optimization advice above. [Khatri (submitted 2026-07-28)][khatri-context-ablation] ran two frontier coding agents (Claude Code, Codex) across 17 real tasks in 3 repositories — 288 evaluated runs — toggling context-file presence. Result: context strategy did not measurably move task correctness on either agent, bounded to ≤10–15 percentage points via equivalence testing; a verification probe found the actual context files "never converts a near-miss to a pass" on either agent. The study attributes failures to implementation skill (feature design, pattern selection, exact wiring) rather than missing repository knowledge, and found large per-agent difficulty variance (Spearman ρ=0.75) that could explain contradictory results in prior single-agent studies.

**Scope note**: this measures end-to-end task *correctness*, not the instruction-*adherence* effects documented above (conditional XML blocks, the foundational/conditional split) — a context file can change which conventions an agent follows without changing whether it solves the task. The two findings answer different questions, not opposing ones.

### Auto Memory Architecture

```text
~/.claude/projects/<project>/memory/
├── MEMORY.md          # Concise index (first 200 lines loaded at session start)
├── debugging.md       # Topic file (loaded on demand)
├── api-conventions.md # Topic file (loaded on demand)
└── ...
```

- `<project>` derived from git repo — all worktrees and subdirectories within the same repo share one auto memory directory. Outside a git repo, the project root is used instead ([source][cc-mem])
- **MEMORY.md**: First 200 lines (or 25 KB, whichever comes first) loaded at session start. Content beyond that threshold is not loaded. Claude keeps it concise by moving detailed notes into topic files ([source][cc-mem])
- **Not a rulebook (v2.1.348)**: `MEMORY.md` is no longer presented to Claude as instructions it must follow exactly; a rule that must hold belongs in `CLAUDE.md` ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), read 2026-12-16)
- **Topic files** (e.g., `debugging.md`, `patterns.md`): Not loaded at startup. Claude reads them on demand using file tools when needed ([source][cc-mem])
- Machine-local; not shared across machines or cloud environments
- Claude reads/writes during session; "Writing memory" / "Recalled memory" indicators shown
- **Subagent support**: Subagents can maintain their own auto memory ([source][cc-sub])
- **Agent memory frontmatter**: Agent definitions in `.claude/agents/` support persistent memory via frontmatter configuration (v2.1.33) — scoped to that agent's execution, distinct from subagent auto-memory

#### Configuration

```json
{
  "autoMemoryEnabled": false
}
```

Or: `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` env var. Toggle via `/memory` command in session ([source][cc-mem]).

**Requires Claude Code v2.1.59+** for auto memory (gate no longer stated on the memory page, unverified). **Custom location**: set `autoMemoryDirectory` in `settings.json` (absolute or `~/`-prefixed path; read from any settings scope: user, project, local, policy or `--settings`; for a project's `.claude/settings.json` or `.claude/settings.local.json` it is honored under the same workspace-trust rule as hooks in settings files) to relocate the memory directory from the default `~/.claude/projects/<project>/memory/` ([source][cc-mem]).

#### Auditing

Auto memory files are plain markdown — edit or delete at any time. Run `/memory` to browse loaded files, toggle auto memory, and open the memory folder ([source][cc-mem]).

#### A Non-CC Comparison: Topic-Label Gating (TrackPoint)

The MEMORY.md-index / topic-file split above is a variant of a broader pattern — keep labels resident, gate the content behind a fetch — that appears outside CC too. [TrackPoint's "Semantic Reasoning"][trackpoint-sr] (Jay Shah, updated 2026-09-29) applies the same shape to a voice-AI agent: it "is told which topics it holds knowledge about... but not the details," and fetches a topic's content only once the conversation reaches it, so that "information nobody asked for never enters the conversation." The vendor frames this as the inverse of Retrieval-Augmented Generation (RAG) — RAG fetches *more* to answer a question; this holds content *back* by default until asked — rather than a variant of it. Their own comparison is a small internal test: 18 role-play conversations (9 standard vs. 9 with the pattern applied, three restricted facts per persona) in which 0-of-9 conversations leaked a restricted detail with the pattern applied vs. 3-of-9 without, and near-identical direct-question accuracy (25/27 vs 24/27). This is self-reported, unreplicated, and unaccompanied by a published architecture, paper, or repository — nothing independently verifies that the mechanism, rather than some other difference between the two conditions, produced the reported gap. Their [live demo][trackpoint-demo] offers voice role-plays but discloses no internals, so it corroborates nothing about the claims either.

**Rubric** (scored 2026-09-30): a vendor blog post describing a product feature, not a released tool.

`subject: context`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| n/a (a single-agent voice-product feature, not a shared multi-agent store) [blog][trackpoint-sr] | no data (no deployment architecture disclosed) [blog][trackpoint-sr] | no data (no repository, pinned model, or retrieval mechanism published) [blog][trackpoint-sr] | no data (architecture undisclosed beyond the "topic label vs. content" framing) [blog][trackpoint-sr] | no data (undisclosed) [blog][trackpoint-sr] | no data (a self-reported 18-conversation internal test with no independent verification and no published audit trail linking a given response to which topic was retrieved) [blog][trackpoint-sr] |

### Key Behaviors

- **Import syntax**: `@path/to/file` expands imports in CLAUDE.md. Both relative and absolute paths supported; relative paths resolve relative to the containing file. Max 4 hops recursion ([source][cc-mem])
- **Size target**: Under 200 lines per CLAUDE.md for best adherence ([source][cc-mem])
- **`/init`**: Auto-generates starting CLAUDE.md from codebase analysis. If CLAUDE.md exists, suggests improvements rather than overwriting; `CLAUDE_CODE_NEW_INIT=1` enables an interactive multi-phase flow that also sets up skills/hooks and proposes changes before writing ([source][cc-mem])
- **`/memory`**: Lists all loaded instruction files; toggles auto memory; opens memory folder ([source][cc-mem])
- **Compaction survival**: CLAUDE.md fully survives `/compact` (re-read from disk). Instructions given only in conversation are lost after compaction ([source][cc-mem])
- **Sensitive instruction preservation**: As of v2.1.139, the compaction prompt explicitly asks the model to preserve sensitive user instructions carried in the conversation. This reduces the risk of security-relevant directives (e.g., credential handling rules, output filtering instructions) being dropped during mid-session compaction.
- **`InstructionsLoaded` hook**: Log exactly which instruction files load, when, and why — useful for debugging path-specific rules ([source][cc-mem])
- **First-time trust**: CC shows approval dialog for external `@` imports on first encounter in a project ([source][cc-mem])
- **AGENTS.md**: as of CC v2.1.277+, Claude reads a repository's `AGENTS.md` directly. The default (**Project instructions** = `claude-md-or-agents-md`) reads `AGENTS.md` only where the working directory and its ancestors hold no `CLAUDE.md`/`CLAUDE.local.md` of their own; `claude-md-and-agents-md` loads both, `claude-md` ignores `AGENTS.md`, and `managed-only` loads only the managed `CLAUDE.md` and auto memory at launch, leaving out project, local and user `CLAUDE.md` files, `.claude/rules/` and every `AGENTS.md`. This ships as a built-in mod (`cc-plugin-agents-md`), not engine code — see [AGENTS.md Support as a Mod](../plugins-ecosystem/CC-mods-function-hooks-analysis.md#agentsmd-support-as-a-mod) ([source][cc-mem]). **Which sessions:** up to v2.1.280, some sessions read `CLAUDE.md` files only; v2.1.281 extended support to Amazon Bedrock, Google Vertex AI, Microsoft Foundry, LLM gateways and sessions with telemetry disabled ([source][changelog]). On current versions it is still unavailable when the built-in plugin is disabled in `/plugin` and, in some cases, in the first session after upgrading from v2.1.276 or earlier ([source][cc-mem], read 2026-12-16). Before v2.1.280, `/memory` and `/context` didn't list an `AGENTS.md` that Claude read directly ([source][cc-mem]). Before v2.1.277, or wherever the mod can't load, the older workaround still applies: import (`@AGENTS.md`) or symlink it so both agents share one instruction source; `/init` folds an existing `AGENTS.md` (and `.cursorrules`/`.windsurfrules`) into the generated CLAUDE.md. The `v2.1.277` CHANGELOG entry itself reads, verbatim: "Added AGENTS.md support: in a project with no CLAUDE.md, Claude Code reads AGENTS.md instead; change it under 'Project instructions' in `/config`" ([source][changelog]) — confirming both the fallback condition and the `/config` toggle location independently of the memory docs page.

## Auto-Dream — Background Memory Consolidation (Feature-Flagged)

Auto-Dream is a background memory consolidation engine that runs as a forked subagent between sessions. Where auto memory writes notes on-demand during active sessions, Auto-Dream performs a scheduled reflective pass — consolidating, deduplicating, and pruning accumulated memories. Analogous to REM sleep consolidating short-term memories into long-term storage.

**Provenance**: Sourced from `@anthropic-ai/claude-code@2.1.88` npm sourcemap exposure (2026-03-31). System prompt extracted by [Piebald-AI][piebald-dream]. Not officially documented by Anthropic. Feature-flagged via `isAutoDreamEnabled()`.

### Three Memory Layers

| Layer | Author | Trigger | Mechanism |
|-------|--------|---------|-----------|
| CLAUDE.md | Human | Manual edit | Loaded at session start |
| Auto memory | Claude (active) | On-demand during session | Writes to `MEMORY.md` + topic files |
| **Auto-Dream** | Claude (background) | Scheduled between sessions | Forked subagent consolidates existing memory |

### Four Phases

1. **Orient** — `ls` memory directory, read `MEMORY.md`, skim existing topic files to understand current state and avoid duplication
2. **Gather Signal** — search recent session transcripts (JSONL) and daily logs via narrow grep for user corrections, key decisions, contradicted facts
3. **Consolidate** — merge new signal into existing topic files, convert relative dates to absolute, delete contradicted facts, deduplicate
4. **Prune & Index** — trim `MEMORY.md` to ~25 KB / ~200 lines, enforce one-line entries (<150 chars), remove stale pointers, resolve cross-file contradictions

### Triggering Gates (ordered by cost)

All gates must pass before a dream runs:

| Gate | Threshold | Purpose |
|------|-----------|---------|
| Time | 24 h since last dream | Prevent over-dreaming |
| Sessions | >=5 recent transcripts | Ensure enough new signal |
| Lock | No concurrent consolidation | Prevent race conditions |
| Cooldown | 10-min scan throttle | Batch rapid session bursts |

### Constraints

- **Read-only bash** — dream subagent can inspect files but not modify the project
- **Disabled when**: Kairos mode active, remote mode, or auto memory turned off
- **Telemetry**: `tengu_auto_dream_fired`, `tengu_auto_dream_completed`, `tengu_auto_dream_failed`
- **User control**: abortable via background-tasks dialog; lock rolls back on failure
- **Surfaced**: around v2.1.83 under the `/memory` interface

Cross-ref: [CC-community-reimplementations-landscape.md](../../cc-community/CC-community-reimplementations-landscape.md) — CLAURST documents Auto-Dream's three-gate trigger and four-phase architecture

### Practitioner Variant: A Memory Pipeline Split by Learning Source

Auto-Dream's Gather Signal phase treats session transcripts as one pool. A practitioner talk on building a memory pipeline over coding-agent sessions ([ai-that-works ep. #77, 2026-10-06][aiw-memory]; practitioner talk, single-source) describes four refinements. The hosts, who build BAML and HumanLayer, also use their own small decision model (Jev) in the pipeline, so cost and quality figures are self-reported.

- **Split by where the learning comes from.** Discoveries the agent made, corrections a human gave the agent, and the record of which files subagents opened to answer a question each get their own extraction track. Only a fact seen in several sessions is promoted to memory, so one session's accident never hardens into a rule.
- **Filter cheaply before the large model.** A small classifier scores each message (discovery, correction, or neither) and only survivors reach the large grouping and judging model. The hosts reported that the filter kept about 60% of the text but all of their golden-set messages, at about two cents per session. This is the general LLM cascade idea, which [FrugalGPT][frugalgpt] describes as a cost-reduction strategy (learning which model combinations to use per query); the 60% / 100% / two-cent figures are the hosts' own and not independently verified.
- **Keep the expensive first version as the golden dataset.** The first run, pointing a coding agent at raw session data, cost far more than the final pipeline (reported about $100 against about 50 cents); its output became the reference every later prompt change was compared against. Keying a cache on each call's inputs means changing one step re-runs only that step.
- **The fix is sometimes a pointer, not a new memory.** With repository access, the pipeline found agents repeatedly asking about layout because nothing told them to read an existing architecture file; the fix reported was one line in the root instruction file rather than many one-fact skills. This fits the instruction-file growth mechanism above ([arXiv 2608.11095][claude-md-growth]) and the finding that context files did not measurably change correctness ([arXiv 2607.27250][khatri-context-ablation]), and the rule in [CC-skills-adoption-analysis.md](../agents-skills/CC-skills-adoption-analysis.md#what-belongs-in-a-skill-information-not-instructions).

## Enterprise Agent Memory Beyond CC

Four references situate CC's memory system against other enterprise agent-memory approaches — useful context, not a like-for-like comparison, since each targets a different product surface.

| System | Scope | Curation | Audit trail |
| --- | --- | --- | --- |
| CC (CLAUDE.md + auto memory, above) | Local dev session, per working tree | Manual (human) + Claude-written notes | None (plain markdown files) |
| [Claude Managed Agents memory stores][cc-managed-mem] | API-hosted agent sessions, per workspace | Manual via API/Console, or a "dreaming" consolidation session | Immutable memory versions, redactable, 30-day retention |
| [Microsoft Copilot Studio memory][ms-copilot-mem] | Per end-user, per agent | Automatic capture during conversation | User-visible memory portal; auto-deletes after 28 days idle |
| [Grounding Agent Memory][grounding-agent-mem] (research) | Enterprise agent memory, general | Curator agent re-validates memories against the live environment with read-only tools | N/A — research method, not a shipped system |

**Claude Managed Agents memory stores** (beta header `agent-memory-2026-07-22`) are a distinct Anthropic product from CC's CLAUDE.md/auto memory: a workspace-scoped store of text "memories," mounted as a directory (`/mnt/memory/<slug>/`) inside a Managed Agents session sandbox and read/written with the same file tools the agent uses elsewhere. Up to 8 stores per session, `read_only` or `read_write` access, and every write creates an immutable **memory version** (`memver_...`) — an audit/redaction capability CC's local memory files don't have. Per-store caps of 10,000 memories and 100KB (~25k tokens) per memory keep stores bounded ([source][cc-managed-mem]).

**Microsoft Copilot Studio "Memory"** (rolling out to general availability, still preview in some regions; titled "Memory (Microsoft Copilot)") captures user preferences and context automatically during conversation into a per-user, Microsoft-managed folder, applies it on later turns, and exposes a self-service portal where a user can view or delete what's remembered; unused memories expire after 28 days idle ([source][ms-copilot-mem]).

**Grounding Agent Memory** ([Suresh, Mak, Bhatnagar, Methani, Gutierrez Munoz — Microsoft Corporation, submitted 2026-09-10][grounding-agent-mem]) proposes environment-probing curation: a curator agent validates and refreshes stored memories using read-only tools against the live environment, requiring no model retraining. On the CLBench ([Continual Learning Bench][cl-bench-paper]) database-exploration task it reports pass rate improving from 39% to 73% and pass-discounted reward from 8.60 to 22.60, average queries per question dropping from 8.8 to 4.7, and per-task agent cost falling from $3.38 to $1.68; on a second benchmark (APEX, management consulting) all 18 memory comparisons showed positive results, with tool calls down 16–75%. Results held across Claude Sonnet 4.6 and Opus 4.7. The core idea — validate a memory against ground truth before trusting it — has no direct analog in CC's memory system today, where both CLAUDE.md and auto memory are trusted without runtime verification.

**claude.ai memory import (the Claude apps, not Claude Code).** The [import page][claude-import-memory] offers to "Bring your preferences and context from other AI providers to Claude" in two steps: paste a supplied prompt into another assistant, then paste its answer into Claude's memory settings. Per the [help article][claude-memory-import-help] (read 2026-12-24), imports work on Free, Pro, Max, Ultra, Team and Enterprise plans on the web and in Claude Desktop, but not for Enterprise organizations on the legacy memory experience, go through Settings > Your Claude (or Settings > Memory) > Import, are "experimental and still in active development", and Claude "may not retain imported personal details unrelated to work". The import fills the apps' memory; the [Claude Code memory docs][cc-mem] do not mention it; "import" there means `@path` file imports in CLAUDE.md and the `/import` command, which brings another coding agent's configuration into Claude Code.

### Anthropic's Components of Agent Memory (2026-11-06)

Anthropic's engineering post [The components of agent memory][anthropic-components] (Lance Martin, Engineering, 2026-11-06; read in full 2026-11-20) is Anthropic's own framing of agent memory layers; its experiments run on Managed Agents, not on CC. It separates four layers bottom to top: **transcripts**, **memory notes**, **memory representations** (for example linked wikis) and **injected context** (loaded every session), with "dreaming" as an offline pass that consolidates and corrects them. It excludes weight changes, in-context learning and compaction from "agent memory". CC's `MEMORY.md` is cited as an example of the small injected layer.

Evidence (the post's own experiments, run on Claude Managed Agents; not independently reproduced, model names as in the post):

- **Continual Learning Bench (CL-Bench) 1.0 database task** (both sources point to the same benchmark as the "CLBench" cited for Grounding Agent Memory above, though neither shows that the database task run is identical: the post links CL-Bench 1.0 to the benchmark's own site, continual-learning-bench.com, and the Microsoft paper's references list the [Continual Learning Bench paper][cl-bench-paper], both read 2026-12-14): memory raised mean reward for every model listed, e.g. Opus 5.5 0.655 to 0.838 and Sonnet 4.6 0.330 to 0.364 (to 0.641 with a prompt telling it to read and test memory).
- **About the benchmark** ([Continual Learning Bench][cl-bench-paper], arXiv 2606.05661, submitted 2026-06-04; abstract read 2026-12-14): six expert-validated domains (software engineering, signal processing, disease outbreak forecasting, database querying, strategic game-playing, demand forecasting), designed so a stateful system can learn a latent structure that a stateless one cannot. The authors report that no architecture fixes continual learning: agents overfit to immediate observations or fail to reuse knowledge across instances, and naive in-context learning (ICL) outperformed dedicated memory-management systems. That abstract-level finding sits beside the Anthropic result above (a memory directory helps) and Microsoft's (probing helps); the three test different systems, so they do not contradict each other. Code and a leaderboard are in the [benchmark repo][cl-bench-repo] (Apache-2.0 per its `LICENSE`, 266 stars, read 2026-12-14). A third party also uses it: Hindsight's reply to a raw-log essay reports its own CL-Bench runs, see [the agent-frameworks landscape](../../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md) (vendor-run).
- **Light steering**: a fixed rule such as "record only failures" reduced the memory gain for stronger models; the post recommends saying what memory is for, not how to use it.
- **Dreaming corrects drift**: in Pokemon Red a wrong note sent Claude off a ledge until a dreaming pass fixed it.
- **Wikis help multi-document work only**: wiki plus search 61% vs 53% for search alone on a roughly 350,000-file corpus, and 87% vs 73% on the multi-document, judgment or math items (a subset, "more than half" of the questions) of a 24-question merger test (a separate set from the Stainless corpus), with no clear gain on a single-document task and one wiki growing to 1.77x the corpus size.
- **Shared tables lose facts**: one shared table retained 41 of 57 contract facts, one page per contract 57 of 57.

Relation to this doc: the post's advice to keep the injected layer small matches the 200-line `MEMORY.md` cap and the CLAUDE.md size guidance above, and its dreaming pass is the "dreaming" consolidation row of the [Managed Agents memory table above](#enterprise-agent-memory-beyond-cc); that it resembles the source-derived [Auto-Dream](#auto-dream--background-memory-consolidation-feature-flagged) is my inference. For a non-Anthropic design with hard resident-size caps see [Hermes memory](../../non-cc/agents/hermes-agent-analysis.md#memory-design-compared-with-claude-code).

## Usage Considerations

| Aspect | Notes | Optimization Opportunity |
| ------ | ----- | ------------------------ |
| Autonomous loop context | Each iteration starts fresh; reads CLAUDE.md + auto memory | Working as designed — see [Context Quality Degradation][cc-extended-ctx-degradation] for headless invocation patterns |
| Cloud sessions | Auto memory is machine-local | Cloud sessions rely on committed CLAUDE.md only (see CC-cloud-sessions-analysis.md) |
| `includeGitInstructions` | `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=1` removes built-in git workflow instructions from context (v2.1.69) | Saves context tokens in headless/autonomous loops that don't need commit/PR guidance |

For CLAUDE.md size, import chains, path-scoped rules, auto memory deduplication, `claudeMdExcludes`, and managed policy details, see the expanded sections above.

### Decision Rule

**CLAUDE.md and rules files are a project's primary instruction mechanism. Focus optimization on: (1) path-scoping rules to reduce context noise, (2) keeping the CLAUDE.md import chain under 400 total lines, (3) deduplicating auto memory vs manually maintained learnings files.**

### Potential Optimizations

1. **Path-scope role or subsystem boundaries** (see [glob syntax table](#glob-syntax) above):

   ```markdown
   ---
   paths:
     - "src/agents/**/*.py"
   ---
   # Agent Implementation Rules
   - Follow established agent patterns for this codebase
   ```

2. **Deduplicate auto memory vs learnings files**: Run periodic review to ensure auto memory doesn't accumulate stale patterns that contradict updated entries in a manually maintained learnings document.

3. **Use `InstructionsLoaded` hook** to audit which rules actually fire during typical workflows — prune rules that never trigger.

**Recommendation**: No structural changes needed for a project already using CLAUDE.md + rules + auto memory. Minor wins from path-scoping and deduplication reviews.

## Context Engineering Workflow (ACE-FCA)

The ACE-FCA (Advanced Context Engineering — Frequent Compaction Architecture) methodology was introduced by [Dex at hlyr.dev][hlyr-ace] (2025-08-29) as a structured approach to preventing context degradation in long agentic sessions. This estate's shared [context-management rule](https://github.com/qte77/claude-code-plugins/blob/main/.claude/rules/context-management.md) encodes this framework — the 40–60% utilization target and the context-quality ranking originate from the hlyr.dev source. It converges with **Anthropic's** canonical first-party guidance ([Effective Context Engineering for AI Agents][anthropic-ce], 2025-09-29), whose three **long-horizon techniques** map directly onto this repo's practice: *compaction* (this repo's phase-boundary distillation), *sub-agent architectures* returning "condensed, distilled" summaries (this repo's discovery isolation, below), and *structured note-taking* — "notes persisted to memory outside of the context window" — which this repo implements as AGENT_LEARNINGS.md plus the harness auto-memory store. (The oft-cited *write / select / compress / isolate* four-verb taxonomy is **LangChain's**, not Anthropic's — the Anthropic post never uses it; see the correct dual attribution in [agentic-engineering-disciplines-landscape.md](../../sdlc-lcm/agentic-engineering-disciplines-landscape.md).)

### Three-Phase Workflow with Human-Review Gates

```text
Research → [human review] → Planning → [human review] → Implementation
```

Each phase produces a **durable markdown artifact** before the next phase begins:

| Phase | Artifact | Content |
|---|---|---|
| Research | `research.md` | Sources, findings, open questions |
| Planning | `plan.md` | Approach rationale, step sequence, tradeoffs |
| Implementation | `implement.md` | Completed steps, current state, blockers |

Human review gates are ordered by downstream leverage: reviewing research first catches misframing before it propagates into planning and code. A wrong plan costs more to fix than a wrong research note. A concrete tool for the gate itself: [human-review (petergyang)](../../cc-community/CC-community-tooling-landscape.md#human-review-petergyang) turns Google-Doc-style comments on the artifact into feedback the agent picks up directly, batched, rather than retyped as chat.

### Frequent Intentional Compaction

Rather than letting context fill to exhaustion, ACE-FCA calls for distilling progress into a structured artifact at each phase boundary — or earlier when a compaction trigger is hit. The artifact schema:

- **End goal**: what the session is trying to accomplish
- **Approach rationale**: why this path was chosen
- **Completed steps**: what has been done and verified
- **Current failures**: what isn't working and what was tried
- **File and dependency map**: which files are involved and how they relate

### Generic Subagents for Discovery Isolation

Noisy discovery operations (file searches, grep sweeps, large JSON tool results) run inside generic subagents that return structured summaries only. This prevents search artifacts from polluting the parent window. Cross-ref: [Progressive Context Compaction in CC-agentic-harness-patterns-analysis.md][cc-harness-patterns]; [skills compaction budget in CC-skills-adoption-analysis.md][cc-skills-adoption]; [fresh-context-per-iteration in CC-ralph-enhancement-research.md][cc-ralph]; [1M-window compaction-avoidance in CC-extended-context-analysis.md][cc-extended-ctx].

### Context-Quality Ranking

When information is imperfect, the quality hierarchy determines what to drop ([source][hlyr-ace]):

| Rank | Information type | Effect |
|---|---|---|
| Worst | Incorrect information | Cascading errors (garbage in, garbage out) |
| Middle | Missing information | Model guesses, sometimes wrong |
| Least bad | Excessive noise | Dilutes signal; truth still present |

Better to have less correct information than more information with errors.

### Are the ACE-FCA Phase Artifacts Git-Tracked? (Confirmed Open)

Checked 2026-10-02, re-fetching both of ACE-FCA's first-party sources directly rather than relying on this doc's own earlier paraphrase: neither states that the phase artifacts (`research.md`/`plan.md`/`implement.md`) are committed to git, diffable, or otherwise version-controlled.

- **hlyr.dev** ([Advanced Context Engineering for Coding Agents][hlyr-ace], the methodology's own source) mentions "commit messages for intentional compaction" and names worktrees for one step of the workflow, but explicitly defers the storage question itself: "How we manage/share the markdown files - I will skip this part for brevity but feel free to launch a claude session in humanlayer/humanlayer and ask how the 'thoughts tool' works." That is a stated non-answer, not a yes.
- **Anthropic's own canonical post** ([Effective Context Engineering for AI Agents][anthropic-ce]) describes structured note-taking as files persisted "outside the context window," giving a `NOTES.md` file and Claude Code's own to-do list as examples — but it says nothing about git-tracking, diffing, or version control for any phase artifact.

**Confirmed open**: no first-party source makes the git-tracked/diffable claim; this doc's [rubric row below](#scored-on-the-agent-substrate-rubric) already flags the same gap for the named `research.md`/`plan.md`/`implement.md` files specifically (as distinct from the CLAUDE.md/auto-memory substrate it does score).

## Scored on the Agent Substrate Rubric

CC's instruction and memory system, scored against the [agent substrate rubric][rubric] from [code.claude.com/docs/en/memory][cc-mem]. The 2026-09-30 scoring used one row for CLAUDE.md and auto memory together. Plan 0010 row R1 (2026-10-02) splits it in two, because the [rubric][rubric]'s rule 6 scores a git-hosted instruction file differently from a machine-local store, and one row let auto memory's "machine-local" decide CLAUDE.md's Distributed score.

**CLAUDE.md** (managed, user, project and local scopes), re-scored 2026-10-02:

`subject: context`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [cc-mem][cc-mem] (the scopes table documents project-scope CLAUDE.md as "Shared with: Team members via source control", which rule 6 accepts as the cited flow for a vendor instruction-file mechanism; sharing uses git's merge semantics, not a CC-native concurrent store) | partial [cc-mem][cc-mem] (project-scope files sync across machines through the team's git remote; a managed-policy CLAUDE.md is push-deployed to machines rather than synced live) | no data [cc-mem][cc-mem] (human-authored content; nothing pins a model or pipeline) | yes [cc-mem][cc-mem] (`.claude/rules/` path-scoping, the managed/user/project/local scope hierarchy, `claudeMdExcludes`, and the Project instructions modes change behavior without a rewrite) | partial [cc-mem][cc-mem] (project-scope files live in git, which the rubric counts; user, local and managed scopes do not, and CC adds no snapshot or rollback of its own) | partial [cc-mem][cc-mem] (the `InstructionsLoaded` hook logs which CLAUDE.md and rules files loaded and why, and `/doctor prompt-audit` (CC v2.1.283+) reports stale or conflicting instructions, but nothing links an instruction to a given output) |

**Auto memory** (`~/.claude/projects/<project>/memory/`), scored 2026-10-02:

`subject: memory`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [cc-mem][cc-mem] ("All worktrees and subdirectories within the same git repository share one auto memory directory", so sessions on one machine share it; no concurrent-write semantics are documented) | no [cc-mem][cc-mem] ("Auto memory is machine-local. … Files are not shared across machines or cloud environments") | no data [cc-mem][cc-mem] (nothing pins a model or deterministic setting for what auto memory writes) | yes [cc-mem][cc-mem] (`autoMemoryEnabled` per user or project, and `autoMemoryDirectory` (CC v2.1.234+) to relocate the store, change behavior without a rewrite) | partial [cc-mem][cc-mem] (plain markdown files "you can edit or delete at any time", outside git by default; no snapshot or rollback) | partial [cc-mem][cc-mem] (Claude Code records each write in a `modified` ISO 8601 frontmatter field (CC v2.1.214+), but nothing links a memory to the session or output that produced it) |

Together these **partly** fill the plan-0009 context gaps: context·Shared and context·Distributed now reach `partial` through CLAUDE.md under rule 6, alongside the new-evidence row for [Redis Iris's Context Retriever](../../non-cc/context-memory/redis-iris-analysis.md). Context·Reproducible stays open: every context row is `no data`. The narrower question of whether the [ACE-FCA phase artifacts](#context-engineering-workflow-ace-fca) are git-tracked stays open (re-checked above, 2026-10-02). The [context-engineering-intro][cei] and [arXiv 2608.11095][claude-md-growth] entries above are secondary evidence for Versionable and for growth dynamics. Native AGENTS.md reading (v2.1.277+, a built-in mod; see [Key Behaviors](#key-behaviors) and [CC-mods-function-hooks-analysis.md](../plugins-ecosystem/CC-mods-function-hooks-analysis.md)) is part of the Adaptable evidence above.

### AGENTS.md as a Cross-Agent Instruction File (New Row)

Scored separately from CLAUDE.md, because AGENTS.md is a convention several coding agents read, not a CC-specific store. Scored 2026-10-02 from the current [code.claude.com/docs/en/memory][cc-mem] page and re-scored the same day under rule 6 (plan 0010, R1).

`subject: context`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [cc-mem][cc-mem] (Claude Code loads it "as project instructions", and project instructions are documented as "Shared with: Team members via source control": rule 6's cited flow for a vendor instruction-file mechanism) | partial [cc-mem][cc-mem] (a project file syncs across machines through the team's git remote, and other coding agents read the same file) | no data (human-authored markdown; nothing pins a model or deterministic process for its content) | yes [cc-mem][cc-mem] (four selectable **Project instructions** modes, `claude-md-or-agents-md` (default), `claude-md-and-agents-md`, `claude-md` and `managed-only`, change which files load with no rewrite) | yes [cc-mem][cc-mem] (a project file whose state lives in git, which is the rubric's Versionable criterion) | partial [cc-mem][cc-mem] (`/doctor prompt-audit` "covers your CLAUDE.md, CLAUDE.local.md, and AGENTS.md files", but the `InstructionsLoaded` hook, CLAUDE.md's main Traceable evidence, "Don’t fire" for an `AGENTS.md` read through the **Project instructions** setting) |

The mod mechanism itself (function hooks) is scored separately in [CC-mods-function-hooks-analysis.md](../plugins-ecosystem/CC-mods-function-hooks-analysis.md#scored-on-the-agent-substrate-rubric).

## References

- [CC Memory docs][cc-mem]
- [CC Skills docs][cc-skills]
- [CC Settings docs][cc-settings]
- [CC Subagent memory][cc-sub]
- [Switch to Claude without starting over][claude-import-memory] and [Import and export your memory from Claude][claude-memory-import-help] — claude.ai app memory import, read 2026-12-24
- [How Claude Code works in large codebases][cc-large] — Anthropic, 2026-05-14; vendor advice, read 2026-12-18
- [Getting Claude to Actually Read Your CLAUDE.md][hlyr-claude-md] — hlyr.dev, Dex, 2026-03-17
- [Advanced Context Engineering for Coding Agents][hlyr-ace] — hlyr.dev, Dex, 2025-08-29
- ["Do Context Files Help Coding Agents?" (arXiv 2607.27250)][khatri-context-ablation] — Khatri, 2026-07-28; two-agent ablation study
- [Claude Managed Agents memory][cc-managed-mem] — memory-store feature docs
- [The components of agent memory][anthropic-components] — Anthropic Engineering, 2026-11-06
- [Microsoft Copilot Studio memory, manage and privacy][ms-copilot-mem]
- ["Grounding Agent Memory" (arXiv 2609.11060)][grounding-agent-mem] — Suresh et al., Microsoft, 2026-09-10
- ["Why Does CLAUDE.md Keep Growing? Catastrophic Remembering in Agentic Coding" (arXiv 2608.11095)][claude-md-growth] — Chakrabarti, submitted 2026-08-11
- [coleam00/context-engineering-intro][cei] — MIT-licensed CLAUDE.md/PRP starter template, 13.9k★ (verified 2026-09-30)
- [TrackPoint "Semantic Reasoning"][trackpoint-sr] — Jay Shah, updated 2026-09-29; vendor blog on topic-label context gating
- [ai-that-works ep. #77, "Building a Memory Pipeline"][aiw-memory] — practitioner talk, 2026-10-06; a conversation with a demo, not shipped code; hosts are the makers of BAML and HumanLayer
- ["FrugalGPT" (arXiv 2305.05176)][frugalgpt] — Chen, Zaharia, Zou, submitted 2023-05-09; LLM cascade as a cost-reduction strategy
- [Agent substrate rubric][rubric] — six-property scoring rubric applied to CC's memory system above
- [Claude Code CHANGELOG.md][changelog] — `v2.1.277`'s own AGENTS.md-fallback bullet, read in full via `gh api repos/anthropics/claude-code/git/blobs/<sha>`, 2026-11-12 (contents API refuses this file over 1 MB); `v2.1.281`'s bullet on the sessions it added, read the same way 2026-12-16

[cc-mem]: https://code.claude.com/docs/en/memory
[cc-large]: https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start
[cc-rethink]: https://claude.dev/blog/rethinking-claude-code-best-practices/
[changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[cc-skills]: https://code.claude.com/docs/en/skills
[cc-settings]: https://code.claude.com/docs/en/settings
[cc-settings-files]: https://code.claude.com/docs/en/settings#settings-files-and-who-they-affect
[cc-sub]: https://code.claude.com/docs/en/sub-agents#enable-persistent-memory
[piebald-dream]: https://github.com/Piebald-AI/claude-code-system-prompts/blob/main/system-prompts/agent-prompt-dream-memory-consolidation.md
[hlyr-claude-md]: https://www.hlyr.dev/blog/stop-claude-from-ignoring-your-claude-md
[hlyr-ace]: https://www.hlyr.dev/blog/advanced-context-engineering
[anthropic-ce]: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
[cc-reverse-eng]: ../../cc-community/CC-reverse-engineering-landscape.md
[cc-skills-landscape]: ../../cc-community/CC-community-skills-landscape.md
[cc-harness-patterns]: ../agents-skills/CC-agentic-harness-patterns-analysis.md
[cc-skills-adoption]: ../agents-skills/CC-skills-adoption-analysis.md
[cc-ralph]: ../agents-skills/CC-ralph-enhancement-research.md
[cc-extended-ctx]: CC-extended-context-analysis.md
[cc-extended-ctx-degradation]: CC-extended-context-analysis.md#context-quality-degradation
[khatri-context-ablation]: https://arxiv.org/abs/2607.27250
[cc-managed-mem]: https://platform.claude.com/docs/en/managed-agents/memory
[anthropic-components]: https://www.anthropic.com/research/components-of-agent-memory
[claude-import-memory]: https://claude.com/import-memory
[claude-memory-import-help]: https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude
[ms-copilot-mem]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/memory-manage-privacy
[grounding-agent-mem]: https://arxiv.org/abs/2609.11060
[cl-bench-paper]: https://arxiv.org/abs/2606.05661
[cl-bench-repo]: https://github.com/pgasawa/continual-learning-bench
[claude-md-growth]: https://arxiv.org/abs/2608.11095
[cei]: https://github.com/coleam00/context-engineering-intro
[trackpoint-sr]: https://www.trackpoint.ai/blogs/semantic-reasoning
[trackpoint-demo]: https://www.trackpoint.ai/demo
[rubric]: ../../sdlc-lcm/agent-substrate-rubric.md
[aiw-memory]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-10-06-building-a-memory-pipeline
[frugalgpt]: https://arxiv.org/abs/2305.05176
