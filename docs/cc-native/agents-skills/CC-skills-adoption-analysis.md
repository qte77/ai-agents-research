---
title: Claude Code Skills Adoption - Implementation Summary
purpose: Implementation summary of adopting Claude Code Skills for modular agent capabilities, including format analysis and ecosystem context.
status: adopt
created: 2026-01-11
updated: 2026-12-24
---

**Version:** 2.0.0

**Date**: 2026-01-11

## Summary

Claude Code Skills provide a modular capability pattern for projects using CC.
Skills follow the [Agent Skills open standard][agentskills-spec] (originated by
Anthropic, now adopted by 30+ agent products) and are extended by Claude Code
with additional frontmatter fields.

Autonomous development loop adoption is documented separately (see the Ralph loop references in [CC-ralph-enhancement-research.md](CC-ralph-enhancement-research.md)).

## Example Skills (Initial Adoption Pattern)

The table below shows a representative set of skills covering the main capability areas. Naming follows the lowercase-hyphenated convention required by the Agent Skills spec. Your project skills will differ.

| Skill (example name) | Location | Purpose |
| ----- | -------- | ------- |
| `backend-design` | `.claude/skills/backend-design/SKILL.md` | Backend architecture planning |
| `code-implementation` | `.claude/skills/code-implementation/SKILL.md` | Language-specific code implementation |
| `code-review` | `.claude/skills/code-review/SKILL.md` | Code quality review |
| `requirements-generation` | `.claude/skills/requirements-generation/SKILL.md` | Requirements document conversion |

A project can grow to many more skills over time. Run
`ls .claude/skills/` for the current list in your project.

**Key Features**:

- Progressive disclosure architecture (name+description → full body → resources)
- Third-person descriptions with explicit triggers for auto-discovery
- References to project instructions and contributing guide for compliance
- Under 500 lines per SKILL.md

## Skill Context Budgets

Skills are both a capability pattern and a context-management mechanism.
The four budget mechanics below apply to any project that ships multiple
skills and shape how many can remain effective in a single session.
Mechanics described here reflect current Claude Code; see
[Skills Evolution](#skills-evolution-v210v2169) below for version-tagged
values in historical releases.

### Three-level progressive disclosure

SKILL.md uses a three-level loading model, confirmed across the
[Agent Skills overview][skills-overview] and Anthropic's
[Complete Guide to Building Skills for Claude][skills-pdf] (p. 5):

| Level | When loaded | Approximate cost | Content |
| ----- | ----------- | ---------------- | ------- |
| 1 — YAML frontmatter (`name`, `description`) | Always, at session start | ~100 tokens per skill | Discovery metadata used to decide when to invoke the skill |
| 2 — SKILL.md body | When the skill is invoked | Under 5,000 tokens (target) | Full instructions; recommended cap of 500 lines per [`code.claude.com/docs/en/skills`][cc-skills] and [authoring best practices][skills-best-practices] |
| 3 — Bundled files (`references/`, `scripts/`, examples) | On demand via Read or Bash | Effectively unlimited until read | Reference docs, utility scripts, templates — zero context cost until accessed |

**Compression research on progressive loading.** [SkillZip Pro][skillzip-pro-paper]
(Bai et al., 2026) proposes execution-aware compression for progressively-loaded
skill bundles: compressing only root files misses most of the cost, while
flattening a bundle destroys the progressive-loading structure. Their method
instead removes content that is redundant across files while preserving
cross-file routing, in either a one-shot rebuild or a continual-update mode.
Reported production results: "38% of skill bundle tokens" and "10.4% of
end-to-end per-run tokens" removed, while maintaining quality — unsafe
compression baselines they compare against degraded accuracy noticeably more.
*(A repository lead at `youtou520131/SkillZip-Pro` returned HTTP 404 on
2026-09-24; this entry cites the paper only, no code/license claim is made.)*

### Shared auto-compaction budget

When Claude Code summarizes the conversation to free context, recently
invoked skills are re-attached after the summary rather than lost. Per
the Skill content lifecycle section of [`code.claude.com/docs/en/skills`][cc-skills]:
"Claude Code re-attaches the most recent invocation of each skill after
the summary, keeping the first 5,000 tokens of each. Re-attached skills
share a combined budget of 25,000 tokens. Claude Code fills this budget
starting from the most recently invoked skill, so older skills can be
dropped entirely after compaction."

Two numbers matter for sizing: **5,000 tokens per skill** (the preserved
window of each re-attached invocation) and **25,000 tokens shared**
(combined ceiling across all re-attached skills). Tight SKILL.md bodies
mean more recently-used skills fit inside this ceiling after compaction.

### Description budget (always loaded)

Skill descriptions are always in context so Claude knows which skills
exist. They share a budget that, per the Troubleshooting section of
[`code.claude.com/docs/en/skills`][cc-skills], "The budget scales at 1% of
the model's context window" (the earlier "fallback of 8,000 characters" wording is gone); it is raised via the `skillListingBudgetFraction` setting (0.02 = 2%) or `SLASH_COMMAND_TOOL_CHAR_BUDGET` (a fixed character count), and when the listing overflows, descriptions are dropped starting with the least-invoked skills. Additional
mechanics from the same source:

- **Per-skill cap: 1,536 characters** on the combined `description` and `when_to_use` text (earlier doc versions cited 250). Longer entries are
  truncated in the skill listing regardless of the shared budget; configurable via `skillListingMaxDescChars`.
- **Override via the `skillListingBudgetFraction` setting or the `SLASH_COMMAND_TOOL_CHAR_BUDGET`** environment variable
  to raise the shared ceiling; `skillOverrides` with `"name-only"` lists low-priority skills without a description.
- **Front-load trigger keywords** in the description so truncation does
  not hide the match terms Claude needs for auto-discovery.
- **`disable-model-invocation: true` exempts a skill from the budget** (our inference; the page never uses the word "budget" for this).
  Per the invocation-control table in the same page, such a skill's
  description is "not in context" — the skill loads only on explicit
  user invocation via `/name`.

### Skills as the replacement for procedural CLAUDE.md content

The framing statement from [`code.claude.com/docs/en/skills`][cc-skills]:
"Create a skill when you keep pasting the same instructions, checklist, or
multi-step procedure into chat, or when a section of CLAUDE.md has grown
into a procedure rather than a fact. Unlike CLAUDE.md content, a skill's
body loads only when it's used, so long reference material costs almost
nothing until you need it."

This is why skills exist as a context-management mechanism and not merely
as reusable workflows: every CLAUDE.md token is always loaded, while a
skill body is only loaded when invoked. Procedural content that rarely
fires but is expensive to inline is the canonical migration candidate.
Memory-side constraints on CLAUDE.md itself (sizing, discovery,
`claudeMdExcludes`) are covered in
[CC-memory-system-analysis.md](../context-memory/CC-memory-system-analysis.md).

## Skills Evolution (v2.1.0–v2.1.69)

The skills system has evolved significantly since initial adoption:

### Hot-Reload and Lifecycle (v2.1.0+)

- **Automatic hot-reload** from `~/.claude/skills` and `.claude/skills` (v2.1.0)
- **`/reload-plugins`** command for manual hot-reload of skills (v2.1.69)
- **Merged slash commands and skills** — unified system (v2.1.3)
- **`/skills/` directory visible by default** (v2.1.0)
- **Skill suggestion prioritization** in autocomplete (v2.1.0)
- **Skill progress display** during execution (v2.1.0)
- **Skills context visualization** — see what context skills inject (v2.1.0)
- **Skill character budget scales with context** — 2% of context window (v2.1.32; superseded, the skills page now states a 1% default)

### New Frontmatter Fields (v2.1.0+)

| Field | Version | Description |
| ----- | ------- | ----------- |
| `context: fork` | v2.1.0 | Run skill in isolated subagent context |
| `agent` | v2.1.0 | Subagent type when `context: fork` (e.g. `Explore`) |
| `hooks` | v2.1.0 | Agent frontmatter hooks (PreToolUse, PostToolUse, Stop) |
| `skills` | v2.0.43 | Auto-load skills for subagents |

#### `context: fork` — Mechanics and Economics

`context: fork` (v2.1.0) runs a skill in an isolated subagent context: the SKILL.md
body becomes the seed context; the parent conversation history is not carried in.
The `agent` field selects the subagent type for that fork (e.g. `agent: Explore` for
read-only research sweeps that must not pollute the parent conversation).

**Context as a stack.** An agent conversation is a downward-growing stack of message
frames. The only valid operations are push (send a user message) and pop (rewind to an
earlier turn). Random-access edits to the middle of the stack are not possible without
forcing a cache miss across every subsequent frame. Forks happen at user-turn boundaries
— not mid-tool-call — to avoid corrupting in-flight agent state. This is sometimes
called "turn-boundary rewinding," and is referred to across tools as "rewind,"
"branching," or "time traveling" depending on the product.

**Context salvage.** Fork after a context-expensive operation — a large file read,
verbose test output, or a wide grep sweep — to discard the bloat in a fresh child
context and resume cleanly. This is an alternative to compacting the parent context
when the expensive content is no longer needed downstream.

**Four CC forking mechanisms (relative cross-references):**

| Mechanism | Where documented |
| --------- | ---------------- |
| `context: fork` in skills (this section) | CC-skills-adoption-analysis.md |
| `parallel()` in dynamic workflows | [CC-dynamic-workflows-analysis.md](CC-dynamic-workflows-analysis.md) |
| Agent teams with shared task lists | [CC-agent-teams-orchestration.md](CC-agent-teams-orchestration.md) |
| External `claude -p` subprocess harnesses | [CC-recursive-spawning-patterns.md](CC-recursive-spawning-patterns.md) |

For prompt-caching behavior that affects forked subagents, see
[CC-prompt-caching-behavior.md](../context-memory/CC-prompt-caching-behavior.md).

Source: [Context Forking to Save Time, Tokens and Trouble][context-forking-post]
(Kyle, hlyr.dev, 2026-05-15).

### Variable Substitutions

| Variable | Version | Description |
| -------- | ------- | ----------- |
| `$ARGUMENTS`, `$0`, `$1` | v2.1.3 | Shorthand command arguments |
| `${CLAUDE_SKILL_DIR}` | v2.1.69 | Path to the skill's directory |
| `${CLAUDE_SESSION_ID}` | v2.1.13 | Current session identifier |
| `` !`shell command` `` | v2.1.0 | Dynamic context injection |

### Discovery and Loading Improvements

- **Nested `.claude/skills` discovery** (v2.1.6)
- **Skills in `--add-dir` auto-load** (v2.1.32)
- **Duplicate skill detection** via filesystem inode checks (v2.1.3)
- **Skill `allowed-tools` application fixes** (v2.0.76)
- **`auto:N` MCP tool search threshold** via context % (v2.1.13)

## Skills Auto-Discovery

Skills are auto-discovered by Claude Code based on task context. Example triggers (using the example skill names from above):

- Requesting backend design → `backend-design` activates
- Asking to implement code → `code-implementation` activates
- Requesting code review → `code-review` activates
- Converting a requirements document → `requirements-generation` activates

## Design Decision: Skills vs Agents

Both systems can coexist in a project:

- `.claude/agents/` — Subagent definitions for specific roles
- `.claude/skills/` — Claude Code Skills for modular capabilities
- **Rationale**: Skills complement Agents with progressive disclosure and
  auto-discovery. Agents define subagent roles for Task tool invocations; Skills
  define modular capabilities triggered by task context.

## SKILL.md Format: Open Standard vs Claude Code Extensions

The SKILL.md format has two layers:

### 1. Agent Skills Open Standard (agentskills.io)

Cross-platform specification adopted by Claude Code, GitHub Copilot, Cursor,
Gemini CLI, OpenAI Codex, Roo Code, and others.

| Field | Required | Description |
| ----- | -------- | ----------- |
| `name` | Yes | Lowercase + hyphens, max 64 chars, must match directory |
| `description` | Yes | Max 1024 chars; what it does and when to use |
| `license` | No | SPDX identifier |
| `compatibility` | No | Environment requirements, max 500 chars |
| `metadata` | No | Arbitrary key-value map |
| `allowed-tools` | No | Space-delimited pre-approved tools (experimental) |

Re-confirmed against the live specification on 2026-10-21 — the only tool-related frontmatter
field remains `allowed-tools`, still marked Experimental; no field named `tools` exists.

The specification's optional package directories are exactly `scripts/`, `references/`, and
`assets/` — there is **no spec-defined `evals/` directory**. (The skill-creator plugin documented
for Claude Code "stores prompts, input files, and expected behavior in `evals/evals.json` inside the
skill directory", in "its own `evals/evals.json` format" per [code.claude.com/docs/en/skills][cc-skills] (the page also documents `claude plugin eval`, a separate format: "the two formats aren't interchangeable")
— a plugin convention, not part of the open specification.)

### 2. Claude Code Extensions (top-level frontmatter)

CC extends the standard with additional fields documented at
[code.claude.com/docs/en/skills][cc-skills]:

| Field | Description |
| ----- | ----------- |
| `argument-hint` | Shown during autocomplete, e.g. `[issue-number]` |
| `disable-model-invocation` | `true` = only user can invoke via `/` |
| `user-invocable` | `false` = hidden from `/` menu |
| `model` | Model override when skill is active |
| `context` | `fork` = run in isolated subagent context |
| `agent` | Subagent type when `context: fork` (e.g. `Explore`) |
| `hooks` | Skill lifecycle hooks |
| `when_to_use`, `arguments`, `disallowed-tools`, `effort`, `background`, `paths`, `shell` | Further CC fields listed on the [skills page][cc-skills]; `allowed-tools`, `disallowed-tools` and others are CC additions outside the Agent Skills spec |

CC-specific features not in the open standard (see [Skills Evolution](#skills-evolution-v210v2169) for version details):

- `$ARGUMENTS`, `$0`, `$1` string substitutions (v2.1.3)
- `` !`shell command` `` dynamic context injection (v2.1.0)
- `${CLAUDE_SKILL_DIR}` (v2.1.69), `${CLAUDE_SESSION_ID}` (v2.1.13) variables
- `context: fork`, `agent`, `hooks`, `skills` frontmatter fields (v2.0.43–v2.1.0)

### VSCode Validation Warning (Known Bug)

The Claude Code VSCode extension validates SKILL.md frontmatter against a
**stale snapshot** of the agentskills.io schema. It only recognizes:
`argument-hint`, `compatibility`, `description`, `disable-model-invocation`,
`license`, `metadata`, `name`, `user-invocable`.

Fields like `allowed-tools`, `model`, `context`, `agent` trigger false-positive
warnings. This is a [known upstream bug][cc-schema-bug] (issues #23329, #25380,
\#25795 — all closed as duplicates of a tracked fix).

**Workaround**: Nest CC-specific fields under `metadata:` to avoid the warning.
This is valid per the agentskills.io spec (metadata is a free-form map) but means
CC may not interpret them as first-class directives. Monitor the upstream fix;
when shipped, move these fields to top-level.

### Does Skill Injection Help? (WebDev-Skills-Bench)

[Yang & Ding (2026)][webdev-skills-bench-paper] benchmark Agent Skills injection
for web-development coding tasks — the same SKILL.md format described above,
evaluated for effect rather than compliance — and find it is frequently
net-negative: target-skill injection lowered mean Pass@2 by 1.3–4.2%, reduced
task-completion depth, and raised token cost by 72–394%, with only 17–36% of
skill-project pairs showing any improvement. They attribute the losses to two
failure modes — "length-distracted" (disrupted by prompt length alone) and
"content-misled" (misled by the skill's content) — and report that skill
rankings transfer weakly across models. Their conclusion: treat a skill as
hypothesis-specific to one model/project pairing, not as a universally reusable
asset, and audit per deployment.

### What Belongs in a Skill: Information, Not Instructions

A practitioner rule of thumb ([ai-that-works ep. #68, 2026-08-04][aiw-skills]; practitioner talk, single-source, hosts build BAML and HumanLayer): a skill earns its place by carrying **information the model cannot know** (a repo's type-system quirks, which monorepo folder matters, that the main branch is named something unusual), not **instructions for things it already does** (run the tests, use the GitHub CLI). The stated reason is that instructional skills rot as models improve and can pull a capable model away from its good defaults. The hosts' corollary: when a new model ships, delete skills and agent-instruction files by default and make the team justify each keeper. A follow-up episode ([ep. #77, 2026-10-06][aiw-memory-skills]) added that content already in the weights is not worth a skill, and that the best fix for agents missing repo context can be one pointer line in the root file.

This is the same filter Anthropic's own [skill authoring guide][skills-best-practices] applies ("only add context Claude doesn't already have"), and it fits the measured downsides of skill injection above ([WebDev-Skills-Bench][webdev-skills-bench-paper]). Two papers covered in [CC-memory-system-analysis.md](../context-memory/CC-memory-system-analysis.md#claudemd-growth-and-catastrophic-remembering-arxiv-260811095) point the same way without measuring this rule: [arXiv 2608.11095][claude-md-growth] traces unbounded instruction-file growth to imperfect recall, and [arXiv 2607.27250][khatri-context-ablation] found that context files did not measurably change task correctness. What the talk adds is the test to apply: for each line, ask whether the model could not know it, or only needs to be told. The "delete on every model release" cadence is the hosts' opinion, not a measured result.

## Ecosystem Context

The Agent Skills standard has achieved broad cross-industry adoption:

| Source | Type | Relationship |
| ------ | ---- | ------------ |
| [agentskills.io][agentskills-spec] | Open specification | Base standard; originated by Anthropic |
| [code.claude.com/docs/en/skills][cc-skills] | CC documentation | Extends standard with CC-specific fields |
| [skills.sh][skills-sh] | Marketplace/registry | Distribution layer; `npx skills add owner/repo` |
| [microsoft/apm][ms-apm] | Package manager with lockfile | One `apm.yml` for skills, plugins, hooks and MCP servers, written per harness (Claude Code, Copilot, Codex and others); the lockfile pins commit and per-file SHA-256 (Apache-2.0, 4,546★, v0.40.0 2026-12-08, `gh api` 2026-12-09); see [software-factory-landscape.md](../../sdlc-lcm/software-factory-landscape.md#a-practitioner-design-versioned-factories-signed-receipts-one-merge-gate) |
| [Microsoft Agent Framework][ms-skills] | SDK integration | Implements spec via `AgentSkillsProvider` (C#) / `SkillsProvider` (Python) (Learn, ms.date 2026-11-13, read 2026-12-03); adds code-defined skills |
| [HashiCorp Agent Skills][hashi-skills] | Domain skill library | Terraform/Packer skills in SKILL.md format |
| [anthropics/skills][gh-skills] | Reference skills | Official Anthropic skills: 19 skill folders, also a Claude Code plugin marketplace (190.3k★/22.4k forks, 2026-11-09) |
| [SylphAI-Inc/atskills][atskills] (`@skills`) | Alternative protocol | Path-based, no-install skill addressing; a hub at `atskills.one` is planned |
| [HKUDS/OpenSpace][openspace] | Skill management layer | Evaluates skill quality from task outcomes; Model Context Protocol (MCP)/CLI/Python/dashboard access |
| [GitSkills dataset][gitskills-paper] | Research dataset | 3,797,117 SKILL.md files across 282,200 GitHub repos (July 2026 snapshot) |
| [AREX-Skill Library][repo-to-skill-repo] ([paper][repo-to-skill-paper]) | Research system + dataset | DisCo distills 5,000+ verified skills from 1,000 widely-used ML repos |

**Key distinction** (from HashiCorp): "MCP is the 'pipe' connecting data to AI;
Agent Skills are the 'textbooks' of knowledge." These are complementary, not
competing patterns.

AGENTS.md support differs by agent even where SKILL.md support is shared (Claude Code needs an
adapter; Codex CLI reads it natively): see the compatibility matrix in
[agents-md-cookbook-analysis.md][agents-md-cookbook].

**`anthropics/skills` — recent addition.** The repo's `claude-api` reference skill
now ships a `prompt-audit` procedure (`skills/claude-api/shared/prompt-audit.md`,
invoked via `/claude-api prompt-audit`) for finding and removing prompt/skill
instructions tuned to older, less-instruction-following models — framed as
"every token earns its place"; "make it short" is not the goal. Anthropic's
[Unhobbling agent harnesses][unhobbling] post (claude.dev, 2026-12-08, read 2026-12-24)
pairs it with `/claude-api harness-audit`, which checks the harness code itself for
anti-patterns. Both run in a Claude Code session; `/doctor prompt-audit` audits Claude
Code's own instructions (CLAUDE.md, skills) rather than a custom harness.

**`anthropics/skills` — layout and licensing (checked 2026-11-09).** The repo has
19 skill folders under `skills/`. Its `.claude-plugin/marketplace.json`
(`anthropic-agent-skills`) groups them into five plugins: `document-skills` (docx,
pdf, pptx, xlsx), `example-skills` (12 skills), `claude-api`, `academy-guide` and
`discernment-nudge`. `spec/agent-skills-spec.md` now only points to the
[agentskills.io specification][agentskills-spec]. There is still no root `LICENSE`
file; licensing is per skill. On 2026-11-06 the four Office skills moved from a
proprietary license to Apache 2.0 ([commit 2c5958e][gh-skills-apache]), and the
README now calls them "also open source (Apache 2.0)". `doc-coauthoring` ships
only a `SKILL.md`, with no license file.

**`@skills` — path-based addressing (no install).** [SylphAI-Inc/atskills][atskills]
(MIT license; a TypeScript protocol core plus a Node.js reference CLI) proposes an
alternative to the install-then-load model this doc otherwise describes: a skill
is read directly by path — local, `gh:owner/repo/path`, or, once it ships, a hub at
`atskills.one` — and, per the protocol's paper, "reading a skill
is sufficient to use it, so nothing is installed or made resident"
([Yin et al., 2026][skills-attention-paper]). The paper frames this as a direct
response to the same prompt-budget pressure covered in
[Description budget](#description-budget-always-loaded) above: an install-based
model forces skills to compete for limited prompt space, leaving most of a large
library unused. The protocol is integrated into the [AdaL][adal] agent harness,
whose site advertises "60,000+ agent skills on atskills.one" reachable via the
`@skills` syntax (AdaL's own count, not independently verified here). The protocol's README says
the hub "ships later" (read 2026-12-02), and `atskills.one` returned HTTP 503 when checked that day.

**OpenSpace.** [HKUDS/OpenSpace][openspace] (MIT license, 7,725★ as of 2026-09-24)
is a "skill management layer" that scores skills by real task outcomes rather than
description alone, supports controlled skill evolution (FIX/DERIVED/CAPTURED
updates with independent review and version history), and exposes skills through
an MCP server, CLI, Python API, or local dashboard — a complementary,
execution-feedback-driven counterpart to the static progressive-disclosure model
described earlier in this doc.

**GitSkills dataset.** [Destefanis, Graziotin, Vaccargiu & Ortu (2026)][gitskills-paper]
scraped **3,797,117** SKILL.md files across **282,200** public GitHub repositories
(July 2026 snapshot; 1,877,981 distinct file contents) into a SQLite dataset —
repository metadata, content hashes, parsed frontmatter, and commit history — for
empirical research on how SKILL.md is adopted, reused, and maintained across the
ecosystem this table surveys.

**Repo-To-Skill (DisCo).** [Chen et al. (2026)][repo-to-skill-paper] distill
"operational knowledge" out of GitHub repositories — implementation expertise a
theoretical ML-knowledge-only agent lacks — via a system called DisCo, building the
**AREX-Skill Library**: 5,000+ verified skills distilled from 1,000 widely-used ML
repositories, organized across multiple capability families ([code][repo-to-skill-repo],
Apache-2.0; 308★, `gh api` 2026-09-24). The output format is agent/benchmark-specific,
not the Anthropic SKILL.md spec this doc otherwise describes, but it is the same
distill-a-repo-into-a-reusable-skill pattern as the GitSkills dataset above, applied
generatively rather than observationally: paired with GPT-5.5, the skill-equipped
agent scored 134.3% higher on MLE-bench and 34.4% higher on PaperBench than an
unequipped baseline (paper claims; methodology not independently verified).

**Enterprise skill marketplace at scale: Uber (2026-11-23).** Uber's engineering
[post][uber-skills] describes an internal skill marketplace that, by Uber's own
account, grew from 1 skill in October 2025 to more than 5,000 (its chart shows 5,300+ by
November 2026), with agents invoking skills more than 1 million times in one month and
about 100 skills enabled for everyone (read 2026-12-04). Always-loaded skill metadata is
about 100 tokens per skill, against 50,000 to 70,000 tokens of tool definitions once more
than 100 tools are connected. The post's code-mode chart compares 1.4M tokens for an
installed tool server with 900 for a 50-row query; the post labels those token counts as
its own estimates. On evaluation, Uber reports comparisons in which its
warehouse-query skill won 87% of comparisons and a change to a tracing skill cut its cost
per invocation by 46%. All figures are Uber-reported, from one company's workload, and
not independently reproduced; they show what a large internal marketplace looked like, not
what to expect elsewhere. See also
[Organization-Level Skill Provisioning](#organization-level-skill-provisioning-claude-team-and-enterprise)
for the Claude-side admin controls.

## Organization-Level Skill Provisioning (Claude Team and Enterprise)

Anthropic's Help Center article ["Provision and manage skills for your organization"][org-skills] (accessed 2026-10-02; the page carries no absolute date) describes how "organization owners can provision skills for everyone in their organization, and how to scope skills to specific groups using plugins". It is available on Team and Enterprise plans:

- an uploaded skill "becomes available to everyone in your organization", and "Provisioned skills also load in Claude Code for users who sign in with their Claude account" (opt out with `syncClaudeAiSkills` set to `false` in Claude Code managed settings);
- Enterprise plans can give skills to "only some users by bundling them into a plugin and assigning that plugin to a group";
- when publishing requires review, "an owner approves each submission before it's published, and every later version goes through the same review"; reviewers see, "For an update, what changed since the currently published version"; and "Until then, users stay on the currently approved version";
- "Skill sharing events are captured in the audit log and Compliance API", but "The audit log doesn't capture the contents of shared skills or plugins—only the share event itself."

Scored 2026-10-02 (plan 0010, R1) on the [agent substrate rubric](../../sdlc-lcm/agent-substrate-rubric.md):

`subject: skills`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| yes [article][org-skills] (members share skills peer-to-peer, to groups or organization-wide, and owners review submissions: a defined multi-writer flow) | yes [article][org-skills] (a hosted organization library whose skills also load in Claude Code on members' machines) | partial [article][org-skills] (users stay on the currently approved version until a new one is approved; no user-side pinning or rebuild is documented) | yes [article][org-skills] (group scoping through plugins, a publishing policy, per-user toggles and `syncClaudeAiSkills` change behavior without a rewrite) | partial [article][org-skills] (each update is reviewed with "what changed since the currently published version", but no rollback is documented) | partial [article][org-skills] (the audit log and Compliance API record share events, not skill contents) |

This is the first scored row in the corpus to reach `yes` on skills·Shared and skills·Distributed, and it is first-party evidence, not a rule-6 calibration.

### Skills and Plugins Synced from claude.ai in Claude Code

Checked 2026-11-23 against the [skills page][cc-skills] (synced-skills section), the [settings page][cc-settings] and the [Claude Code changelog][cc-changelog]. This extends the provisioning flow above, which covers only the organization side; sync itself is not limited to Team and Enterprise.

- **Sync (changelog v2.1.275).** Terminal sessions signed in with a claude.ai account download the skills and plugins enabled on that account. Opt out with `syncClaudeAiSkills: false` and `syncClaudeAiPlugins: false`. The settings page honours a `false` from managed, `--settings`, user or local settings even where a managed source says `true`; a `false` in the shared project file is ignored. The skills page documents that sync does not run with API-key or token auth, on Amazon Bedrock, in bare mode or with `--safe-mode`.
- **One-way, and where files go.** The skills page documents that Claude Code only downloads: edits to a synced skill are not saved to the account and can be overwritten; turn a skill off on claude.ai to disable it. Setting `syncClaudeAiSkills` to `false` moves already-synced skills to a `.trash/` folder at the next start.
- **Cadence.** The skills page documents background downloads at session start that never delay startup, a check about every 10 minutes while a session is in use and about every 40 minutes while idle. The idle interval is changelog v2.1.293 (previously 10 minutes). Changes made on claude.ai apply to a running session without a restart. The page cites v2.1.273 for terminal sessions; the changelog lists the sync feature under v2.1.275, so the version is not settled between the two sources.
- **Non-interactive runs.** `CLAUDE_CODE_SYNC_SKILLS=1` makes a non-interactive run download the list and wait for it before answering (skills page). Changelog v2.1.311: with that variable set and feature-flag fetching off, a session reuses a skills list up to 10 minutes old that another session on the machine fetched.
- **Namespaces.** Synced skills carry the name `anthropic-skills:<name>`, and the short name works when nothing else uses it (changelog v2.1.281 shows the short name in the `/` menu, `/skills`, `/context` and the `/plugin` Installed list). The skills page documents `anthropic-skills` as reserved: a local skill or command with a name in it does not load (changelog v2.1.282 adds workflow commands). Changelog v2.1.282 reserved both `anthropic-skills` and `claude-ai`; v2.1.283 **reverted the `claude-ai` reservation**, so only `anthropic-skills` stays reserved as of the changelog copy read 2026-11-23 (CLI v2.1.330).
- **What the list shows per skill.** The skills page documents a **claude.ai sync** group in `/skills`, and `/skill-doctor` for what each skill costs in context and how often it is used (changelog: added to show unused skills and their context cost). Changelog v2.1.280 added each skill's source, token estimate and on/off state to the VS Code slash-commands dialog. Owner observation, CLI v2.1.330, one screen, possibly partial: the terminal list showed a source tag (for example `claude.ai`, `claude.ai sync`), an on/off marker, an approximate token cost and a usage line. Examples only: `google-workspace` as claude.ai sync, about 247 tokens, never used; `pdf` about 115 tokens, used once 33 days ago; `docx`, `computer-use` and `chrome-browser` shown as off. The skills page does not document these columns, so treat the exact layout as observed, not specified.

### Organization Plugin Marketplaces: Distribution Modes and Limits

The Help Center article [Manage plugins for your organization][hc-org-plugins] (read 2026-11-29) covers the
admin side of the sync above: Team and Enterprise owners, and Enterprise members with a custom role that manages the
organization's libraries, run marketplaces under Organization settings > Plugins & skills. Documented
points not stated elsewhere in this doc:

- **Four installation preferences per plugin**: Installed by default (members can turn it off),
  Available to install (listed on a Discover tab), Required (cannot be turned off, and stays on in
  Claude Code sessions that sync the account's plugins) and Not available (hidden). Groups inherit the
  organization setting, and when a member's groups disagree the **most permissive** setting wins
  (Required > Installed by default > Available > Not available). This is the reverse of role
  precedence, where the most restrictive level wins ([managed settings](../configuration/CC-managed-settings-fleet-analysis.md)). The article says groups are meant to enable
  access, not to act as a security boundary, so a hard block means setting Not available organization-wide.
  Because plugin hooks, subagents and MCP servers run on the member's machine in Claude Code, the
  article advises reviewing a plugin's hooks before marking it Required.
- **Allow and block lists**: `strictKnownMarketplaces` and `blockedMarketplaces` in the managed
  settings entered in the admin console restrict which Git marketplaces members and admins can add; a
  source on both lists is blocked. Existing marketplaces and uploaded ZIP files aren't re-checked, and
  a device-level `managed-settings.json` governs only Claude Code on that device (device channels:
  [CC-managed-settings-fleet-analysis.md](../configuration/CC-managed-settings-fleet-analysis.md)).
- **Sources and limits**: manual ZIP upload (200 MB maximum) or sync from a private or internal
  GitHub or GitLab repository (GitLab support is labelled beta); 1,000 plugins per marketplace, 64-character
  lowercase names, a 30-minute sync timeout; a failed sync leaves members on the last synced version.
  Automatic sync is described inconsistently within the article (a merge to the followed branch in one
  place, a merged plugin version bump to the default branch with no sync on direct pushes in another),
  so treat that trigger as unverified.
- **Prerequisite**: Cowork and Skills must both be enabled; turning Skills off also removes synced
  skills and plugins from Claude Code, which `syncClaudeAiSkills` and `syncClaudeAiPlugins` can stop without that.

## Bundled reference skill: `/claude-api` (2026-11-25)

**What it is.** A skill built into Claude Code for building on the Claude API and the
Anthropic SDKs. The changelog first lists it at v2.1.69 ([changelog][cc-changelog]; checked
2026-11-25). The [skills page][cc-skills-bundled] names it among the bundled skills, and the
[commands page][cc-commands] lists its subcommands (the skills page's "Work on Claude API projects"
table gives what each does and its minimum version) and says it also activates when code imports
`anthropic` or `@anthropic-ai/sdk`. The same skill is published as the `claude-api` folder in
[`anthropics/skills`][gh-skills], whose own `LICENSE.txt` is the Apache License 2.0 (read via
`gh api`, 2026-11-25). The upstream copy can differ from the one bundled in a given Claude Code
version; the layout below is the bundled one.

**Layout (Claude Code 2.1.331, read 2026-11-25).** The unpacked folder holds one folder per
language (`python`, `typescript`, `go`, `java`, `ruby`, `php`, `csharp`, `curl`), each with a
`claude-api/` reference set (README, streaming, tool use and so on); six of the eight also have a
`managed-agents/` folder (`curl` has a `managed-agents.md` file, `csharp` neither), plus `shared/`. `shared/` has 64 files: 38 top-level (models, prompt
caching, cost and latency optimisation, migration guides, the Managed Agents set, `live-sources.md`)
and four subfolders, `evals/` (7), `latency-optimization/` (4), `managed-agents-quickstarts/` (12)
and `preserved-thinking-migration/` (3). The whole folder has 111 files. `SKILL.md` was **not** in
the unpacked folder (a `find` under the bundled-skills folder found none); its body is read from the upstream
copy here.

**Subcommands** (invoked as `/claude-api <subcommand>`; from the
[upstream `SKILL.md`][gh-claude-api-skill] tables, which the commands page lists):

- `migrate`: moves existing code to a newer model, scope question first, then the per-target breaking changes.
- `prompt-audit`: finds dated prompt patterns in prompts and agent config; see [§ Ecosystem Context](#ecosystem-context) above.
- `upgrade`: upgrades the SDK across a major version (Python 0.x to 1.x at the time of reading).
- `api-version`: handles API-version migrations (bundled `shared/api-version-migration.md`).
- `cost-optimize`: ranks cost levers from the app's measured token profile.
- `latency-optimize`: finds where the code makes people wait and tries faster settings against an eval ([changelog][cc-changelog] entry that added it).
- `build-eval`, `hillclimb`: build an eval set, then improve the app against it; see
  [EDD operationalised][edd-claude-api].
- `preserved-thinking-migration`: makes an integration compatible with the preserved-thinking check.
- `managed-agents-onboard` (no argument, `<quickstart-name>` or `<url>`): interview, Console-style
  quickstart template, or set-up from a page. `managed-agents-secure [agent id]`: compares one
agent's settings with Anthropic's published security guide and changes nothing (from the bundled
`shared/managed-agents-secure.md`).

The upstream `SKILL.md` read on 2026-11-25 has no table row for `api-version`, `latency-optimize`
or `managed-agents-secure`, although the commands page lists all three, so the upstream copy lags the
bundled one; those three lines rest on the commands page, the changelog and the bundled files.

**Where it lands on disk (observed, one machine, 2026-11-25).** Not found on the skills and
commands pages, the only two pages searched. Observed on one Linux machine: when a bundled skill with reference files is invoked, its
files are unpacked under `/tmp/claude-<uid>/bundled-skills/<CC version>/<hash>/<skill>/`. Only
skills invoked there appeared. The lead observed that the previous version's folder was gone after
the 2.1.330 to 2.1.331 update (not re-checked here). Being under `/tmp`, the copy is temporary and
is unpacked again on next use.

**Why it matters for this KB.** It is a source of API facts shipped with Claude Code: a model
table, caching economics, migration steps. `shared/models.md` calls its tables "cached" and tells
the reader to query the Models API or the URLs in `shared/live-sources.md` for current data, so
treat its numbers as a dated snapshot and re-check them against the live docs before citing them.

## Settings Configuration

Update `.claude/settings.json` to adopt Skills:

- Add Skills tool permission
- Enable skill script execution paths

## References

[agentskills-spec]: https://agentskills.io/specification
[uber-skills]: https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/
[cc-skills]: https://code.claude.com/docs/en/skills
[cc-settings]: https://code.claude.com/docs/en/settings
[cc-changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[agents-md-cookbook]: ../../non-cc/protocols/agents-md-cookbook-analysis.md
[skills-overview]: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
[skills-best-practices]: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
[skills-pdf]: https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf
[gh-skills]: https://github.com/anthropics/skills/tree/main/skills
[gh-claude-api-skill]: https://github.com/anthropics/skills/blob/main/skills/claude-api/SKILL.md
[cc-skills-bundled]: https://code.claude.com/docs/en/skills#bundled-skills
[cc-commands]: https://code.claude.com/docs/en/commands
[edd-claude-api]: ../../sdlc-lcm/evaluation-data-resources-landscape.md#operationalizing-edd-claude-api-build-eval-and-claude-api-hillclimb
[gh-skills-apache]: https://github.com/anthropics/skills/commit/2c5958e
[skills-sh]: https://skills.sh/
[ms-apm]: https://github.com/microsoft/apm
[org-skills]: https://support.claude.com/en/articles/13119606
[hc-org-plugins]: https://support.claude.com/en/articles/13837433-manage-plugins-for-your-organization
[ms-skills]: https://learn.microsoft.com/en-us/agent-framework/agents/skills
[hashi-skills]: https://www.hashicorp.com/en/blog/introducing-hashicorp-agent-skills
[cc-schema-bug]: https://github.com/anthropics/claude-code/issues/25795
[context-forking-post]: https://www.hlyr.dev/blog/context-forking-to-save-time-trouble-and-tokens
[atskills]: https://github.com/SylphAI-Inc/atskills
[adal]: https://adalagent.ai
[skills-attention-paper]: https://arxiv.org/abs/2608.12610v1
[gitskills-paper]: https://arxiv.org/abs/2608.10906
[openspace]: https://github.com/HKUDS/OpenSpace
[skillzip-pro-paper]: https://arxiv.org/abs/2608.30785
[webdev-skills-bench-paper]: https://arxiv.org/abs/2608.23067
[repo-to-skill-paper]: https://arxiv.org/abs/2609.02749
[repo-to-skill-repo]: https://github.com/VectorSpaceLab/AREX-Skill
[aiw-skills]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-08-04-slop-code-bench
[aiw-memory-skills]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-10-06-building-a-memory-pipeline
[claude-md-growth]: https://arxiv.org/abs/2608.11095
[khatri-context-ablation]: https://arxiv.org/abs/2607.27250
[unhobbling]: https://claude.dev/blog/unhobbling-agent-harnesses/
