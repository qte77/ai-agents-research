---
title: CC Community Skills Landscape
purpose: Survey of community-built Claude Code skill libraries, such as gstack, pm-skills, agent-skills, caveman and last30days, with what each one is for.
status: research
created: 2026-03-13
updated: 2027-01-02
---

## Summary

Nine community skill libraries demonstrate distinct models for packaging CC capabilities: gstack enforces cognitive mode-switching through role-locked skills, pm-skills delivers professional frameworks as installable plugins, claude-code-best-practice curates a knowledge index of CC patterns and open questions, claude-howto delivers example-driven learning with production-ready templates, superpowers enforces a complete TDD-driven development methodology with subagent orchestration, agent-skills encodes Google engineering practices across the full SDLC, caveman compresses agent output via telegraphic-speech intensity levels, and last30days fans out real-time social research across 14+ platforms with engagement-scored synthesis, and agent-native packages composable cross-agent meta-skills installed à la carte via the `@agent-native/skills` CLI. Two later additions (2026-09-30, scored against the [agent substrate rubric][rubric]): coleam00/excalidraw-diagram-skill (a single diagram-generation skill with no license file) and cloudflare/security-audit-skill (a six-phase audit skill with adversarial validation and a JSON-schema-verified findings trail — the strongest `Traceable` score in this set). A third addition (2026-10-06, not rubric-scored — every skills·* cell is already filled in the census, so a new row would not move one): cathrynlavery/diagram-design, an editorial diagram-generation skill (44 diagram types by live file count; the README tagline says 42) spanning five hosts (Claude Code, Codex, GitHub Copilot, Factory Droid, Pi). A fourth addition (2026-10-11, also not rubric-scored — a new diagram/illustration row does not move a filled skills census cell): wheresryan22/anatomy, a Claude Code Agent Skill that turns a technical idea into an audited, interactive isometric SVG/WebGL/3D figure of a real machine. A fifth (2026-11-14, not rubric-scored): GoogleChrome/modern-web-guidance, a browser-vendor skill that retrieves current web-platform guides on demand through a bundled CLI, packaged as plugins for Claude Code and other hosts. A sixth (2026-11-25, not rubric-scored): scottduncanai/pid-to-knowledge-graph, a single-domain skill that turns piping and instrumentation diagram (P&ID) PDFs into a process knowledge graph. A seventh (2026-11-29, not rubric-scored): erkamyaman/unslop-anything, a rule-based detector for AI-looking UI and UX in app code. An eighth (2026-12-04, not rubric-scored): a UI and design skills cluster (ui-ux-pro-max-skill, taste-skill, open-design, emilkowalski/skills, jakubkrehel/skills, hallmark, gsap-skills, reanimate and others) and two engineering-discipline skill sets, mattpocock/skills and unclebob/ub-mode. A ninth (2027-01-02, not rubric-scored): blader/humanizer for prose, Donchitos/Claude-Code-Game-Studios as a game-making template, a skill builder (Skill_Seekers), Google's Gemini API skills, wondelai/skills, and two catalogs listed as pointers (agency-agents, agentic-awesome-skills).

## gstack (Garry Tan)

**Repo**: [garrytan/gstack](https://github.com/garrytan/gstack) | **Stars**: 142.7K (checked 2026-11-26) | **License**: MIT

8 skills targeting founder/engineering workflows with browser automation:

| Skill | Role | What It Does |
|-------|------|-------------|
| `/plan-ceo-review` | Founder | 11-phase plan review in EXPANSION / HOLD SCOPE / REDUCTION mode. Mandatory ASCII diagrams, error registries, TODOS.md entries. 9 "Prime Directives" govern every review. |
| `/plan-eng-review` | Engineering manager | Step 0 Scope Challenge gates BIG vs SMALL change review. Per-issue `AskUserQuestion` with lettered options. Produces reuse analysis and "NOT in scope" section. |
| `/review` | Security auditor | Two-pass PR audit: CRITICAL (SQL injection, TOCTOU, unvalidated LLM output) then INFORMATIONAL. Terse `file:line` output. Reads versioned `checklist.md`. |
| `/ship` | Release engineer | Automated: fetch/merge main, parallel test suites, review checklist, 4-digit VERSION bump, CHANGELOG, coherent commits, PR creation. Stops only on merge conflicts, test failures, or critical review issues. |
| `/browse` | QA inspector | Persistent headless Chromium daemon (~100ms round trips after first 3s startup). 50+ commands across navigate/read/snapshot/interact/inspect. Ref-based element selection via accessibility tree (`@e`, `@c`). |
| `/qa` | QA lead | Full/Quick/Regression modes. Weighted health score across 8 categories. 7-category issue taxonomy. Framework-specific guidance (Next.js, Rails, WordPress, SPAs). JSON snapshots for trend tracking. |
| `/setup-browser-cookies` | Session manager | Imports cookies from installed Chromium browsers (Chrome, Arc, Brave, Edge, Comet) via dark-themed web UI. Domain names only — no values exposed. |
| `/retro` | Engineering manager | Git history analysis with configurable time windows. Work session detection (45-min gaps), hourly commit distribution, contributor leaderboard, hotspot files, test/production ratio. |

### Cognitive Mode-Switching

The central design principle: *"Planning is not review. Review is not shipping. Founder taste is not engineering rigor."*

- **Hard role assignment**: each skill installs a specific persona that cannot drift
- **Mode-lock**: once a user selects EXPANSION/HOLD SCOPE/REDUCTION in `/plan-ceo-review`, the agent commits fully
- **Per-issue interruption**: both plan skills enforce one `AskUserQuestion` per issue — no batching
- **Mechanical handoffs**: `/ship` invokes the `/review` checklist and stops at critical findings

### Browser Automation Architecture

- **Daemon model**: Bun-compiled binary (~58MB) + persistent Chromium process. State file at `/tmp/browse-server.json`
- **Cookie persistence**: cookies and storage survive context recreation events
- **Multi-workspace isolation**: port derived from `CONDUCTOR_PORT` env var for parallel sessions
- **Token efficiency**: accessibility tree snapshots instead of full DOM. "In a 20-command session, MCP tools burn 30,000-40,000 tokens on protocol framing alone. gstack burns zero."
- **Security**: bearer token auth (random UUID), state file chmod 600

### Conductor Integration

[conductor.build](https://conductor.build) runs multiple CC sessions in parallel. Integration is via `CONDUCTOR_PORT` environment variable — each session gets isolated workspace and browser instance. No SDK dependency; pure env var convention.

## pm-skills (Pawel Huryn)

**Repo**: [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | **Stars**: 28.3K (checked 2026-11-26) | **License**: MIT

65 skills and 36 chained workflow commands across 8 plugins:

| Plugin | Skills | Commands | Domain |
|--------|--------|----------|--------|
| `pm-execution` | 15 | 10 | PRDs, OKRs, roadmaps, sprints, retrospectives, stakeholder maps |
| `pm-product-discovery` | 13 | 5 | Ideation, OSTs, assumption testing, interviews |
| `pm-product-strategy` | 12 | 5 | Vision, canvases, pricing, competitive frameworks |
| `pm-market-research` | 7 | 3 | Personas, segmentation, journey maps, market sizing |
| `pm-go-to-market` | 6 | 3 | GTM strategy, ICPs, growth loops, battlecards |
| `pm-marketing-growth` | 5 | 2 | Positioning, North Star, naming |
| `pm-data-analytics` | 3 | 3 | SQL generation, cohort analysis, A/B testing |
| `pm-toolkit` | 4 | 5 | Resume review, NDA drafting, privacy policy, grammar |

### Key Insight: Plugins as Framework Delivery

pm-skills is the clearest public example of CC plugins as a **domain expertise distribution platform**:

- **Framework encoding**: each skill embeds a complete named methodology (Teresa Torres' OST, Strategyzer's BMC, SMART/OKR metrics) — not generic prompts
- **Dual installation surface**: same skills install via `claude plugin install` (CLI) and Claude Cowork (GUI), reaching both developers and non-technical PMs
- **Cross-AI portability**: README notes compatibility with Gemini CLI, OpenCode, Cursor, Codex CLI, Kiro via folder copying
- **Commands as orchestrators**: `/discover` chains 7 sequential steps across multiple skills — workflow orchestration on top of atomic capabilities
- **Intellectual attribution**: credits 12 named PM thought leaders; skills cite specific book titles
- **Brand integration**: `plugin.json` points to productcompass.pm — plugins as lead-generation vehicle

### Skill Authoring Patterns

- **Single-file simplicity**: each skill is one `SKILL.md` — no YAML, no imports, no external refs
- **Noun/verb naming discipline**: skills = nouns (`stakeholder-map`), commands = verbs (`write-prd`)
- **No cross-plugin dependencies**: CONTRIBUTING.md forbids cross-plugin references; inter-plugin discovery via natural language suggestions
- **Validation**: `validate_plugins.py` enforces naming and metadata compliance at contribution time
- **Marketplace manifest**: root `.claude-plugin/marketplace.json` registers all 8 plugins (`"$schema": "https://anthropic.com/claude-code/marketplace.schema.json"`)

## claude-code-best-practice (shanraisshan)

**Repo**: [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | **Stars**: 69.4K (checked 2026-11-26) | **Author**: Claude Community Ambassador

*"practice made claude perfect"* — a **living community knowledge base** and curated reference index, not a skill library or plugin.

### Organizational Framework: A/C/S Tags

All CC features categorized under three primary tags:

| Tag | Meaning | Role |
|-----|---------|------|
| **A** (Agents) | Autonomous actors in isolated contexts | Custom tools, persistent identity |
| **C** (Commands) | Knowledge-injected prompt templates | Workflow orchestration |
| **S** (Skills) | Configurable, discoverable capabilities | Context forking |

### Content Structure

| Section | Entries | Coverage |
|---------|---------|----------|
| Concepts Table | 12 | Subagents, Commands, Skills, Workflows, Hooks, MCP Servers, Plugins, Settings, Status Line, Memory, Checkpointing, CLI Startup Flags |
| Hot Features | 8+ | Power-ups, Ultraplan (since removed), CC Web, No Flicker, Computer Use, Auto Mode, Channels, Slack, Code Review, GHA, Chrome Extension, Scheduled Tasks, Voice, Simplify & Batch, Agent Teams, Remote Control, Worktrees, Ralph |
| Orchestration Workflow | 1 | Visual diagram: Command -> Agent -> Skill architecture |
| Development Workflows | 9+ | everything-claude-code (now `affaan-m/ECC`, 311K stars, checked 2026-11-26), Superpowers (338K stars, read 2026-12-14), Spec Kit (see [spec-driven-frameworks-landscape.md](../non-cc/frameworks/spec-driven-frameworks-landscape.md)), gstack, GSD, BMAD-METHOD, OpenSpec, oh-my-claudecode, Compound Engineering, HumanLayer — with uniqueness badges and component breakdowns |
| Tips and Tricks | 38+ | Across 7 categories (prompting, planning, workflows, debugging, utilities, daily) |
| Startup Comparison | 5 | CC features vs commercial tool equivalents |
| Open Research Questions | 13 | Across 4 domains |
| Technical Reports | 9 | Deep-dives on specific CC features |

### Open Research Questions (13)

Organized across 4 domains — memory/instructions (4), agents/skills/workflows (6), specs/documentation (3). Key questions include:

- Selection criteria: command vs. agent vs. skill vs. vanilla CC
- Optimal CLAUDE.md content scope and staleness detection
- Built-in plan mode vs. custom planning enforcement
- Conflict resolution between personal and community skills
- Why Claude ignores explicit MUST directives

### Relevance

Valuable as a **community health indicator** and discovery entry point. The open research questions surface gaps in CC documentation and community understanding. The workflow pattern catalog (with star counts) tracks ecosystem adoption velocity.

## claude-howto (luongnv89)

**Repo**: [luongnv89/claude-howto][claude-howto] | **Stars**: 47.6K (checked 2026-11-26) | **License**: MIT

Example-driven learning guide for Claude Code — 10 sequential modules covering slash commands, memory, skills, subagents, Model Context Protocol (MCP), hooks, plugins, checkpoints, advanced features, and CLI. Bridges the gap between official reference docs and production-ready implementation.

### Key Templates

- **Subagent definitions**: code-reviewer, test-engineer, security-auditor, documentation-writer
- **Hook scripts**: security scanning (PreToolUse), commit validation, formatting, team notifications
- **Skill bundles**: code-review, brand-voice, doc-generation
- **CLAUDE.md templates**: team, directory, and personal memory levels
- **MCP configs**: GitHub, database, filesystem, multi-server examples

### Relevance

Learning resource with production-ready templates, not a plugin. Where claude-code-best-practice indexes *what exists* and gstack delivers *opinionated workflows*, claude-howto demonstrates *how to combine* CC features into automated pipelines (11–13 hour structured curriculum, beginner → advanced).

## Superpowers (obra / Jesse Vincent)

**Repo**: [obra/superpowers][superpowers] | **Stars**: 338K (read 2026-12-14) | **License**: MIT | **Version**: v7.1.0 (2026-12-12; read 2026-12-14)

*"An agentic skills framework & software development methodology that works."* Composable skills and initial instructions that enable coding agents to execute structured development workflows autonomously.

### Core Philosophy

Test-driven development, systematic processes over ad-hoc approaches, complexity reduction, evidence-based validation. Goal: *"Claude to be able to work autonomously for a couple hours at a time without deviating from the plan."*

### Foundational Workflow Stages

1. **Brainstorming** — design refinement through Socratic questioning
2. **Git worktrees** — isolated development environments
3. **Implementation planning** — task decomposition (2–5 min granularity)
4. **Subagent-driven execution** — autonomous task completion with review
5. **TDD** — mandatory RED-GREEN-REFACTOR cycle enforcement
6. **Code review** — plan-compliance verification (two-stage: spec + quality)
7. **Branch completion** — merge decision and cleanup

### Skills Inventory

| Category | Skills |
|----------|--------|
| Testing | test-driven-development (RED-GREEN-REFACTOR with anti-patterns) |
| Debugging | systematic-debugging (4-phase root cause), verification-before-completion |
| Collaboration | brainstorming, writing-plans, executing-plans, dispatching-parallel-agents, requesting/receiving-code-review, using-git-worktrees, finishing-a-development-branch, subagent-driven-development |
| Meta | writing-skills (new skill creation), using-superpowers (framework intro) |

### Installation

Available via official CC marketplace (`/plugin install superpowers@claude-plugins-official`), plus Cursor, Codex, OpenCode, GitHub Copilot CLI, and Gemini CLI. Skills trigger automatically based on context — mandatory workflows, not suggestions.

### Key Differentiator

Where gstack locks cognitive *modes* and pm-skills delivers domain *frameworks*, superpowers enforces a complete **development methodology** — spec-before-code, subagent-per-task, mandatory TDD, chunked design presentation. Multi-runtime: 7 agent platforms supported. Large community: 338K stars and 37 contributors (`gh api`, read 2026-12-14); star counts are popularity, not adoption evidence.

## agent-skills (Addy Osmani)

**Repo**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | **Stars**: 127.7K (`gh api`, read 2026-12-31) | **License**: MIT | **Release**: 0.6.22, 2026-12-30 (read 2026-12-31)

26 SDLC skills (25 lifecycle skills plus the `using-agent-skills` meta-skill), 10 slash commands and 5 agent personas; the README's table lists seven reference checklists, and `references/` holds eight files (repo tree and README, read 2026-12-31; this entry previously listed 19 skills, 7 commands and 3 personas). Platform-agnostic: the README has setup notes for Claude Code, Cursor, Gemini CLI, Antigravity CLI, Windsurf and OpenCode, among others, and offers the open skills CLI as the quickest install path for any agent. Heavily influenced by [Google's engineering practices](https://google.github.io/eng-practices/) and [Software Engineering at Google](https://abseil.io/resources/swe-book).

### SDLC Phase Mapping

```text
DEFINE       -> PLAN  -> BUILD  -> VERIFY -> REVIEW         -> SHIP
/spec           /plan    /build    /test     /review           /ship
/constraints                                 /code-simplify
                                             /webperf, /a11y
```

### All 26 Skills

| Phase | Skill | What It Does |
|-------|-------|-------------|
| Meta | `using-agent-skills` | Routes a task to the matching skill and holds the rules every skill shares |
| Define | `interview-me` | Asks one question at a time until the real requirement is clear, for underspecified asks |
| Define | `idea-refine` | Structured divergent/convergent thinking to turn vague ideas into concrete proposals |
| Define | `spec-driven-development` | Write a PRD covering objectives, commands, structure, code style, testing, boundaries before any code |
| Define | `constraint-driven-development` | Sets a quality bar with default thresholds in a `CONSTRAINTS.md`, and flags agents that silence checks or skip tests |
| Plan | `planning-and-task-breakdown` | Decompose specs into small verifiable tasks with acceptance criteria and dependency ordering |
| Build | `incremental-implementation` | Thin vertical slices: implement, test, verify, commit. Feature flags, safe defaults, rollback-friendly |
| Build | `test-driven-development` | Red-Green-Refactor, test pyramid (80/15/5), DAMP over DRY, Beyonce Rule |
| Build | `context-engineering` | Feed agents the right information at the right time: rules files, context packing, MCP integrations |
| Build | `source-driven-development` | Bases framework choices on official docs, with citations and unverified points marked |
| Build | `doubt-driven-development` | Has a reviewer with a fresh context test each non-trivial decision before it is accepted |
| Build | `frontend-ui-engineering` | Component architecture, design systems, state management, WCAG 2.1 AA accessibility |
| Build | `api-and-interface-design` | Contract-first design, Hyrum's Law, One-Version Rule, error semantics, boundary validation |
| Verify | `browser-testing-with-devtools` | Chrome DevTools MCP for live runtime data: DOM, console, network, performance |
| Verify | `debugging-and-error-recovery` | Five-step triage: reproduce, localize, reduce, fix, guard |
| Review | `code-review-and-quality` | Five-axis review, ~100 line changes, severity labels, splitting strategies |
| Review | `code-simplification` | Chesterton's Fence, Rule of 500, reduce complexity preserving behavior |
| Review | `security-and-hardening` | OWASP Top 10 prevention, auth patterns, secrets management, dependency auditing |
| Review | `performance-optimization` | Measure-first: Core Web Vitals targets, profiling workflows, bundle analysis |
| Review | `accessibility-engineering` | Audits an existing interface against WCAG 2.2 AA with axe-core, pa11y and manual keyboard and screen-reader passes |
| Ship | `git-workflow-and-versioning` | Trunk-based development, atomic commits, commit-as-save-point pattern |
| Ship | `ci-cd-and-automation` | Shift Left, Faster is Safer, feature flags, quality gate pipelines |
| Ship | `deprecation-and-migration` | Code-as-liability mindset, compulsory vs advisory deprecation, zombie code removal |
| Ship | `documentation-and-adrs` | Architecture Decision Records, API docs, document the "why" |
| Ship | `observability-and-instrumentation` | Builds in structured logs, RED metrics, OpenTelemetry traces and symptom-based alerts |
| Ship | `shipping-and-launch` | Pre-launch checklists, feature flag lifecycle, staged rollouts, monitoring setup |

### Agent Personas (5) and Reference Checklists

| Agent | Role | Perspective |
|-------|------|-------------|
| `code-reviewer` | Senior Staff Engineer | Five-axis code review: "would a staff engineer approve this?" |
| `test-engineer` | QA Specialist | Test strategy, coverage analysis, Prove-It pattern |
| `security-auditor` | Security Engineer | Vulnerability detection, threat modeling, OWASP assessment |
| `web-performance-auditor` | Web Performance Engineer | Core Web Vitals audit, run through `/webperf` |
| `accessibility-auditor` | Accessibility Engineer | WCAG 2.2 AA audit ranked by user impact, run through `/a11y` |

Checklists in the README's table: `definition-of-done.md`, `testing-patterns.md`, `security-checklist.md`, `performance-checklist.md`, `accessibility-checklist.md`, `observability-checklist.md`, `orchestration-patterns.md`.

### Google Engineering Practices Embedded

Hyrum's Law, Beyonce Rule, Test Pyramid (80/15/5), One-Version Rule, Change sizing (~100 LOC), Chesterton's Fence, Trunk-based development, Shift Left — sourced from [SWE Book](https://abseil.io/resources/swe-book) and [Eng Practices Guide](https://google.github.io/eng-practices/).

### Skill Design Pattern

Every skill follows: Frontmatter -> Overview -> When to Use -> Process -> **Rationalizations** (anti-rationalization table) -> Red Flags -> Verification. Key principle: *"Seems right" is never sufficient — every skill requires concrete evidence.*

### Key Differentiator

Where gstack locks cognitive *modes*, pm-skills delivers domain *frameworks*, and superpowers enforces *TDD methodology*, agent-skills embeds **Google senior-engineer culture** (Hyrum's Law, Beyonce Rule, Chesterton's Fence) into anti-rationalization-guarded workflows across the full SDLC. The anti-rationalization tables (per skill) are a unique contribution — they enumerate excuses agents use to skip steps and provide counter-arguments.

A separate repo by the same author, [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) (MIT, 3,386 stars, last push 2026-08-24, `gh api` read 2026-12-31), holds six web-quality skills built on Lighthouse and Core Web Vitals: accessibility, best practices, Core Web Vitals, performance, SEO and a combined audit.

Cross-ref: [Addy Osmani: Claude Code Agent Teams](https://addyosmani.com/blog/claude-code-agent-teams/) (referenced in [CC-agent-teams-orchestration.md](../cc-native/agents-skills/CC-agent-teams-orchestration.md))

## Caveman (JuliusBrussee)

**Repo**: [JuliusBrussee/caveman][caveman] | **Stars**: ~123K | **License**: Apache-2.0 | **Version**: v4.2.0 (2026-11-22) | all as of 2026-11-22 ([GitHub API][caveman-api], [LICENSE][caveman-license], [releases][caveman-releases])

**Site**: [caveman.so][caveman-site], the project's own site (it links the repo; `getcaveman.dev` serves the same page and declares `caveman.so` canonical) · **Docs**: [docs.caveman.so][caveman-docs] (the repo's homepage field) · read 2026-11-22

Started in April 2026 as a skill pack that compresses agent **output** by switching the assistant into telegraphic-speech registers; tagline *"why use many token when few do trick"*. Since 4.0 it is a skill plus a local proxy and CLI for coding agents: the README lists 30+ supported agents, and describes the shorter-answers skill as one of six parts, each with its own on/off switch ([README][caveman]). Passes the pruning rule in [CONTRIBUTING § Pruning entries](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter): usable artifact, not archived, last push 2026-11-22, well above 1,000 stars.

**Licence history** ([LICENSING.md][caveman-licensing]): releases before 3.0.0 kept the terms they shipped with (MIT for the skill and adoption surfaces, a source-available Business Source License for the runtime); from 3.0.0 the whole repository is Apache-2.0. The earlier "MIT" entry in this doc was correct for v1.6.0, whose LICENSE file is MIT ([v1.6.0 LICENSE][caveman-v160-license]). The hosted Caveman Cloud service is separate commercial software outside the repository licence.

### The six parts (v4.2.0 README, 2026-11-22)

| Part | What it does | Evidence level |
|------|--------------|----------------|
| Say less | The skill: terse output, code and error text untouched; modes `/caveman`, `/ultracave`, `/megacave` | Author-run, 10 questions on one model: 4,119 vs 4,334 output tokens for the plain instruction "Answer concisely." (about 3% less); `/ultracave` 2,693 (about 35% less). The README says it measured the 3.1.0 rules and has not re-run |
| Read less | Shrinks logs, JSON, CSV and test output before the model reads them; originals kept on disk | Author-run: 33.2% fewer input tokens over six synthetic large-output tasks (Aug 2026 engine); HTML not compressed yet |
| Auto | Routes each request to a model and effort level; needs a free account | Author-run interim: 0.46x the cost of Opus 5.5 at xhigh on 85 tasks; the README states the score gap is unresolved |
| Blocks | Code mode: reusable scripts kept in the repo | Pre-release (v0.1.0-rc.5), own repo [caveman-ai/blocks](https://github.com/caveman-ai/blocks) |
| Waste fixes | `caveman learn` ranks where tokens go; keeps the prompt cache warm while you pause | "Not measured yet" per the README |
| Browse | Compressed web pages for the agent | Author-run, one 200-row table |

All numbers above are self-reported by the author, as is the README's Terminal-Bench comparison. Two outside sources, checked 2026-11-22:

- **JetBrains A/B** ([JetBrains AI blog, July 2026][caveman-jetbrains]): a paired A/B on Claude Code over 86 of the 87 SkillsBench tasks, with the skill forced on. Measured output-token saving was 8.5% against the advertised 65%, which the post calls "the ceiling, not the usual-case result"; average task score was 0.326 without the skill and 0.311 with it, a difference that a sign test puts at p = 0.82 (not significant).
- **CAVEWOMAN paper** ([arXiv 2606.24083][caveman-cavewoman], submitted 2026-06-23; the README attributes it to Adobe Research, the abstract page lists no affiliation): in a study of eight models on five datasets, caveman-style output compression cut realised cost by 1.4-2.4x per model on most API models, while compressing the user's prompt raised net cost (about 1.15x on the five-benchmark mean) as accuracy fell. It studies the style, not this repository's code.

The earlier figures in this entry (about 75% headline, 65% average over 10 tasks with a 22-87% range) no longer appear in the README, so they are dropped.

### Caveman Code (the coding-agent app)

The same team also sells **Caveman Code**, a coding-agent app for macOS 13.5+ (Apple silicon and Intel) and the browser; Windows is "coming soon" ([download page][caveman-dl]). It is a separate product from the skill above, all read 2026-11-22 on the [Caveman Code page][caveman-code]:

- **What it is:** one app that runs Claude, Codex and Cursor in tabs and splits on the subscriptions you already pay for, plus Caveman's own agent, which "runs on open models" (the models are not named). It needs a Caveman account and "is not open source"; the skill, CLI and SDKs stay free and open source.
- **How it saves tokens (stated, not documented in detail):** "a small first request, results from other apps kept out of the chat, and the prompt cache kept warm, while the model's reasoning is never trimmed". Tool set, sandbox and permission model, and memory are not described on the pages read.
- **Pricing:** free on your own subscriptions and keys; Pro at $20 or $60 a month and Max at $100 or $200 (the higher tier of each carries 3× or 2× the credits), with credits at the model's list price; one week, or any 5 hours, can spend at most 35% of a month's credits.
- **Benchmarks (self-reported, Caveman's own runs in November 2026 "on the harness's benchmark build, not necessarily the shipped app"; the app ships the same harness with three benchmark-only settings turned off, and only Caveman's own agent runs on it, while a Claude plan "runs as Claude Agent, on Anthropic's harness", so the figures cover only the Caveman agent):** on Terminal-Bench 4 with the same model on both sides, $5.19 per solved task against Claude Code's $6.04 with 22% fewer tokens, "level within noise" (97 of 180 runs solved against 83 of 177); against Codex, $1.21 against $1.52 per solved task (90 of 192 runs solved each), but 10% more per session on a three-session working-days task, which the page itself calls "A loss"; on DeepSWE's 53 held-out tasks Codex solved 33 to Caveman's 30, inside the run's 90% interval. No independent evaluation of the app was found.
- **Helper models** ([models page][caveman-models]): `trim-1` keeps only the lines an agent's question needs ("88.9% fewer tokens on long documents, 8k to 32k tokens (n=90)", self-reported; open source, [caveman-ai/trim-1][caveman-trim1], Apache-2.0), plus `compact-1` and `router-1`.

D8: a usable, current product; its adoption evidence is the skill's, and the app's own evidence is only first-party benchmarks, so it is listed here, inside the skill's entry, rather than as a standalone coding-agent profile.

### Skills

| Skill | Purpose |
|-------|---------|
| `/caveman` · `/ultracave` · `/megacave` | The output voice at three compression levels (`megacave` uses Classical Chinese; v1.6.0 offered this as `/caveman wenyan` modes) |
| `caveman-commit` | One-line conventional commit |
| `caveman-review` | One finding per line |
| `caveman-compress` | Shrinks memory files such as `CLAUDE.md`, keeps a backup; README bench on five files: 4,138 vs 6,198 tokens (22.8-49.1% each, author-run; replaces the earlier "~46% average") |
| `caveman-stats` · `caveman-help` | Token usage for the session; quick reference |
| `cavecrew` | Subagents that report back tersely |
| `investigate-first`, `lean-build`, `surgical-patch`, `safe-refactor`, `migration`, `verify-and-stop` | Work-pattern skills that aim to write less code |

### Installation

```bash
# Everything (skill + CLI/proxy); needs Node.js 22.13+
npx @caveman-ai/cli@latest

# Skill only
npx skills add JuliusBrussee/caveman -g

# Claude Code plugin
claude plugin marketplace add JuliusBrussee/caveman && claude plugin install caveman@caveman

# Gemini CLI
gemini extensions install https://github.com/JuliusBrussee/caveman
```

### Activation

Type `/caveman` (`$caveman` in Codex) if it does not start on its own; `stop caveman` returns to normal ([README][caveman]). The old trigger phrases listed here before are not in the current README.

### Privacy and cost caveats

Per the README: the skill sends nothing, except `/caveman-compress`, which sends the file to your model provider. The CLI sends usage statistics by default (opt out with `caveman telemetry off` or `DO_NOT_TRACK=1`). Auto sends request content to Caveman Cloud once you sign in. The skill rules cost about 1,160 input tokens, and the README notes shorter answers save nothing where billing is per request (GitHub Copilot). The README header also promotes a separate desktop coding app, Caveman Code, with its own vendor benchmark; not assessed here.

### Key Differentiator

Where RTK compresses **tool output** going *into* context (see [CC-community-tooling-landscape.md](CC-community-tooling-landscape.md)), caveman began as compression of the **assistant's own output** and now also covers the input side (Read less) and routing. By the author's own numbers the output-voice gain over a plain "Answer concisely." instruction is small (about 3%), and the one independent A/B measured 8.5% on agentic tasks; the larger author-run figures are for the input side and routing.

Cross-ref: [CC-community-tooling-landscape.md](CC-community-tooling-landscape.md) — RTK (output ingestion compression), CodeBurn (token-usage observability)

## last30days (mvanhorn)

**Repo**: [mvanhorn/last30days-skill][last30days] | **Stars**: 75.6K (checked 2026-11-26) | **License**: MIT | **Version**: v3.x

Real-time social-research skill. Fans out parallel searches across 14+ platforms simultaneously and synthesizes results with an AI judge:

**Platforms searched**: Reddit (with top comments), X/Twitter, YouTube (full transcripts), TikTok, Instagram Reels, Hacker News, Polymarket (prediction markets with real-money odds), GitHub, Bluesky, Threads, Pinterest, Digg (AI-curated X leaderboard), Perplexity Sonar (grounded web), editorial web coverage.

**Design pattern**: Parallel fan-out — all sources queried concurrently, results scored by engagement metrics (upvotes, views, prediction odds), duplicate stories merged into clusters, AI-judge synthesis with citations. Pre-research entity resolution identifies relevant handles, subreddits, and hashtags before searching.

**Installation**:

```bash
# Claude Code (recommended)
/plugin marketplace add mvanhorn/last30days-skill

# Other agents (50+ hosts)
npx skills add mvanhorn/last30days-skill -g
```

**Key differentiator**: Only real-time social-consensus skill in the landscape — ranks by actual engagement rather than SEO/editorial algorithms, includes prediction-market odds alongside discourse, and outputs shareable self-contained HTML briefs. No tracking; research stays local.

## agent-native skills (Builder.io)

**Repo**: [BuilderIO/skills][builderio-skills] | **Stars**: 4.7K (checked 2026-11-26) | **License**: MIT | **Version**: v0.4.13 (npm `@agent-native/skills`, checked 2026-11-26; no GitHub release)

Ten à-la-carte, cross-agent **meta-skills** — orchestration, review, and guardrail capabilities rather than a full methodology. Installed via the `@agent-native/skills` CLI through the shared `.agents` path (Codex, Pi, Cursor, OpenCode, GitHub Copilot / VS Code) plus Claude Code's native skills path. Visual outputs render as MDX.

| Skill | Purpose |
|-------|---------|
| `/visual-plan` | Turn text plans into interactive visual plans (diagrams, file maps, annotated code) |
| `/visual-recap` | Turn a branch/commit/PR diff into a visual recap with annotated diffs |
| `/agent-watchdog` | Audit another agent's work from a Codex/Claude Code transcript, PR, branch, or run summary |
| `/plan-arbiter` | Compare competing agent plans and choose one executable direction |
| `/plow-ahead` | Work through ordinary ambiguity and finish with a clear decision recap |
| `/efficient-fable` | Use Claude Fable as orchestrator, architect, synthesizer, and final judge |
| `/efficient-frontier` | Apply the same orchestration to any high-cost frontier model |
| `/stay-within-limits` | Check current 5-hour and weekly usage before substantial work |
| `/quick-recap` | Append a concise final status block to every completed response |
| `/read-the-damn-docs` | Web-search authoritative docs before guessing from stale model memory |

### Installation

```bash
npx @agent-native/skills@latest add                  # choose skills interactively
npx @agent-native/skills@latest add --skill quick-recap
```

### Key Differentiator

Where gstack locks cognitive *modes*, pm-skills delivers domain *frameworks*, superpowers enforces a *TDD methodology*, and agent-skills embeds *Google SDLC culture*, agent-native ships **composable cross-agent meta-skills** adopted individually — orchestration (`/plan-arbiter`, `/efficient-fable`), self-audit (`/agent-watchdog`), and budget/quality guardrails (`/stay-within-limits`, `/read-the-damn-docs`). The Fable-orchestration skills and the usage-budget skill are distinctive in this set.

Cross-ref: [CC-skills-adoption-analysis.md](../cc-native/agents-skills/CC-skills-adoption-analysis.md) — native skills format these install into.

## coleam00 (Cole Medin): excalidraw-diagram-skill

**Repo**: [coleam00/excalidraw-diagram-skill][excalidraw-skill] | **Stars**: 5,352 (checked 2026-11-26) | **License**: none
found — the repo ships no `LICENSE` file and GitHub's own license detector returns `null`; only
`.gitignore`, `README.md`, `SKILL.md`, and `references/` are present (checked via the GitHub contents
API, 2026-09-30). A single skill that generates `.excalidraw` JSON diagrams designed to "argue, not
display" — a depth-assessment step, a research mandate for technical diagrams (look up real event/API
names before drawing), a visual-pattern library (fan-out, convergence, tree, timeline, assembly line),
and a mandatory render-view-fix loop (`uv run python render_excalidraw.py`) that reads the rendered PNG
back before declaring the diagram done.

`subject: skills`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no data [SKILL.md][excalidraw-skill] (rule 6: a git-hosted static artifact with no documented contribution flow; full repo tree checked 2026-10-02, no CONTRIBUTING file or PR template) | no data [SKILL.md][excalidraw-skill] (rule 6: a git-hosted static artifact with no documented contribution flow; full repo tree checked 2026-10-02, no CONTRIBUTING file or PR template) | n/a [SKILL.md][excalidraw-skill] (a static procedure, not a generated/extracted artifact — "reproducible rebuild" doesn't apply) | yes [SKILL.md][excalidraw-skill] ("All colors and brand-specific styles live in one file: `references/color-palette.md`... To make this skill produce diagrams in your own brand style, edit `color-palette.md`" — a documented config/extension point, not a rewrite) | yes [SKILL.md][excalidraw-skill] (plain-file, git-hosted; no license, but the source itself is version-controlled) | no data [SKILL.md][excalidraw-skill] (no logging of what it renders; the render-view-fix loop is a quality check, not an audit trail) |

`scored 2026-09-30`

## cathrynlavery/diagram-design

**Repo**: [cathrynlavery/diagram-design][diagram-design] | **Stars**: 73.7K (checked 2026-11-26) | **Forks**: 2,820 |
**License**: MIT | pushed 2026-11-25 (`gh api`, checked 2026-11-26)

A Claude Code skill and multi-host Agent-Skills plugin, distinct from the single-renderer
excalidraw-diagram-skill above: it targets five hosts out of the box. The repo's own description field:
*"Editorial diagram design for Claude Code, Codex, GitHub Copilot, Factory Droid, and Pi. 42 diagram
types. Self-contained HTML + SVG. No shadows. No Mermaid slop."* Each diagram renders to a
dependency-free HTML+SVG file (no JS, no shadows). The description field says "42 diagram types"; a
live count of `skills/diagram-design/references/type-*.md` files (`gh api`, 2026-10-06) returns
**44** — architecture, flowchart, sequence, ER, swimlane, Gantt, scatter, treemap and Wardley among
them, plus (per the README's own 2.5.10 changelog note, verbatim) *"ten more layout grammars —
Sankey, fishbone, Wardley map, kanban, user journey, deployment, dependency graph, UML class, story
map, and database schema."* The 42-vs-44 gap is most likely post-description additions
(`type-architecture-delta.md`, `type-axonometric-plan.md`); cite the live count, not the tagline.

### Installation (per host)

| Host | Command |
|---|---|
| Claude Code | `/plugin marketplace add cathrynlavery/diagram-design` |
| Codex | `codex plugin marketplace add cathrynlavery/diagram-design` |
| GitHub Copilot | `copilot plugin marketplace add cathrynlavery/diagram-design` |
| Factory Droid | `droid plugin marketplace add https://github.com/cathrynlavery/diagram-design` |
| Pi | `pi install https://github.com/cathrynlavery/diagram-design` |
| Kiro | Import the Agent Skill from the repo's `skills/diagram-design` subdirectory URL |
| OpenCode | Symlink or copy `skills/diagram-design/` into `.opencode/skills/` |

### Design Philosophy

States "No Figma. No generic rounded boxes. No 30-minute color-picking sessions." (README). Fixed
styling constraints: one accent color with 1–2 focal elements per diagram, three typefaces (Instrument
Serif / Geist / Geist Mono), 1px hairlines, no shadows, max 10px border-radius, and coordinates/widths
kept divisible by 4 to avoid an AI-generated look. A brand-onboarding step extracts colors/fonts from a
target website; a separate import path redraws existing draw.io/Mermaid/Excalidraw diagrams at a chosen
fidelity (faithful/balanced/simplified); exports to PNG, SVG, HTML, or diagram-block JSON.

### Adoption Considerations

**Strengths**: five first-class host integrations plus a documented import/symlink path for two more;
MIT; 44 diagram types (live count) in one skill is a broader surface than any single-purpose diagram
tool in this doc (excalidraw-diagram-skill above covers one renderer); dependency-free HTML+SVG output
opens offline in a browser with no server or JS runtime.

**Risks**: fast-moving (repo created 2026-04-16, still pushing commits as of 2026-10-06) — installs are
explicitly unpinned-by-design on two hosts ("Droid tracks Git plugins by commit rather than the
manifest's display version"; "the unpinned Git install is intentional" for Pi, per the README), so a
team pinning exact output needs to track upstream commits itself; "Official builds come only from this
repository" (README) names LittleMight as the sole official publisher, implying unofficial-copy risk
for any other listing; the fixed house style (fonts/colors/grid) trades flexibility for consistency,
which may not suit every brand; overlaps with excalidraw-diagram-skill and any Mermaid-based workflow
for teams already standardized on one of those.

Cross-ref: [CC-skills-adoption-analysis.md](../cc-native/agents-skills/CC-skills-adoption-analysis.md) —
native skills format this installs into. See [visualization.md](../_topics/visualization.md) for this
corpus's other diagram/visualization tools.

## wheresryan22/anatomy

**Repo**: [wheresryan22/anatomy][anatomy] | **Stars**: 29.3K (checked 2026-11-26) | **Forks**: 235 | **License**: MIT
(confirmed by reading the `LICENSE` file — "MIT License / Copyright (c) 2026 Ryan") | created
2026-10-08, pushed 2026-10-11 at the first read (3 days old then); last push 2026-10-18 (`gh api`, checked 2026-11-26).

A Claude Code [Agent Skill][cc-skills-doc] — a plain folder with a
`SKILL.md` at its root, not a plugin — that has Claude invent a real physical machine whose mechanism
*is* the technical idea being explained, then builds that machine as a crafted isometric figure. The
repo's own description field: "A Claude Code skill that turns a technical idea into a detailed,
interactive isometric figure of a real machine. It makes SVG with optional WebGL shaders and 3D, for
docs, articles and landing pages." Example prompt (README): `/anatomy explain how a token bucket rate
limiter works, interactive`.

### What It Outputs

Three kinds of figure sharing one drawing kit and isometric camera (README, "What it makes"):

| Kind | What it is |
|---|---|
| **SVG** | The core — solid isometric parts with four-tone shading, shipped as a standalone HTML page, a lone `.svg` file, or React/Next.js components |
| **SVG + WebGL** | A shader canvas sandwiched between back/front SVG layers, for fire, water, steam, or glow that flat lines can't draw — the SVG still reads without WebGL |
| **3D** (beta) | Parts that physically turn — re-projected and re-shaded every frame by the kit's own rules |

### Install

Four paths in, all installing the same `SKILL.md` folder — no plugin marketplace:

| Path | Command | Installs to |
|---|---|---|
| skills CLI, user-level | `npx skills add wheresryan22/anatomy -g -a claude-code` | `~/.claude/skills/anatomy` |
| skills CLI, project-level | `npx skills add wheresryan22/anatomy` | `.claude/skills/anatomy` |
| git clone | `git clone https://github.com/wheresryan22/anatomy.git .claude/skills/anatomy` | either path |
| ZIP download | unpack, rename to `anatomy`, move into the skills folder | `~/.claude/skills/anatomy` |

Zero npm dependencies — Node's built-in modules only (React 18+ is needed only for the optional React
output).

### Self-Verification Loop

`kit/audit.mjs` proves the geometry (nothing passes through anything, every pipe/cable end sits on a
mount, overlaps draw in depth order); `scripts/capture.mjs` and `scripts/drive.mjs` then screenshot the built
figure in headless Chrome, and the skill instructs Claude to read every PNG it produces before
declaring the figure done — the same render-view-fix discipline as `coleam00/excalidraw-diagram-skill`
above, with a geometric proof step added on top.

### Adoption Considerations

**Strengths**: zero dependencies; MIT; self-contained output (static HTML/SVG, no server or API key);
a concrete audit-plus-visual-verification loop rather than a one-shot render.

**Risks**: very new (3 days old at time of writing) with no independent usage signal beyond platform
stars; "slow on purpose" per its own README (a full build-plus-audit cycle can take minutes; a full 3D
orbit audit takes 15–20 minutes for 30 parts); the 3D mode is explicitly beta — "proved on its example
and one test figure, not yet on a production figure" (README).

Cross-ref: `coleam00/excalidraw-diagram-skill` and `cathrynlavery/diagram-design` above — same
diagram/illustration-generation category, but anatomy's isometric-machine metaphor and audited 3D
geometry are a different rendering approach from either. See
[visualization.md](../_topics/visualization.md) for this corpus's other diagram/visualization tools.

## cloudflare/security-audit-skill

**Repo**: [cloudflare/security-audit-skill][cf-sec-audit] | **Stars**: 86.9K (86,949; read 2026-12-13) | **License**: MIT |
pushed 2026-09-14

A coding-agent skill that runs a structured six-phase security audit — reconnaissance, coverage-led
hunting, candidate validation, structured output, independent record verification, target-neutral
reporting — and "seeded Cloudflare's vulnerability discovery harness" described in
[Cloudflare's own blog post][cf-blog]. Every finding lands in one of three verdicts (`confirmed`,
`needs_validation`, `rejected`) validated against a JSON schema by a zero-dependency validator that the
orchestrating agent runs at each audit phase — not in CI; **adversarial validation** is a named
design principle — "the agent that
checks a finding is never the agent that found it." A `coverage-ledger.json` tracks what was checked
(not just what was found), and multiple runs against the same repo are additive: "the skill uses prior
ledgers and findings to target gaps, revalidate changed source, and carry forward current-source
evidence."

`subject: skills`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no data [README][cf-sec-audit] (rule 6: a git-hosted static artifact with no documented contribution flow; full repo tree checked 2026-10-02, no CONTRIBUTING file or PR template) | no data [README][cf-sec-audit] (rule 6: a git-hosted static artifact with no documented contribution flow; full repo tree checked 2026-10-02, no CONTRIBUTING file or PR template) | partial [README][cf-sec-audit] (the `.cjs` validators are deterministic, zero-dependency; the hunting/validation phases themselves are LLM sub-agent calls with no pinned model) | yes [README][cf-sec-audit] (13 hunting-class reference files cover different target types — web, cloud, client-side, supply-chain, binary — swappable per audit scope) | yes [README][cf-sec-audit] (per-repo `coverage-ledger.json` and `findings.json` are additive across runs, so state accumulates rather than resets) | yes [README][cf-sec-audit] (`confirmed` verdicts carry "a complete source trace and bounded observed result"; independent-verifier re-checks before a finding is finalized) |

`scored 2026-09-30`

See also the offensive-security skill bundles [Claude-BugHunter][cbh], [pentest-ai-agents][psa] and [communitytools][ct] (authorized testing), compared in [agentic-ai-vulnerability-landscape.md](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#7-offensive-security-agents-authorized-testing).

## GoogleChrome/modern-web-guidance

**Repo**: [GoogleChrome/modern-web-guidance][mwg-repo] | **Stars**: 30.5K (30,520; read 2026-12-13) | **License**: Apache-2.0 |
created 2026-03-23, last push 2026-12-02 (`gh api`, read 2026-12-04) | **Docs**: [developer.chrome.com][mwg-docs]

A vendor-maintained skill, unlike the community libraries above: the README says it is "Stewarded by the
Google Chrome, Microsoft Edge, Mozilla Firefox, and MDN teams". It targets one failure: coding agents
"often default to older patterns because LLM training data contains vast amounts of legacy code".

**Skill, tool or package? All three, in layers.**

- **Skill (the core).** Two Agent Skills under `skills/`: `modern-web-guidance` and `chrome-extensions`
  (Manifest V3). The main `SKILL.md` describes itself as a "Search tool for modern web development best
  practices" and tells the agent to run it first for HTML/CSS and client-side JS work, and not for
  backend, infra or tooling tasks.
- **CLI tool inside the skill.** The skill doesn't inline its guides; it has the agent run
  `npx -y modern-web-guidance@latest search "<query>"` (then `retrieve <id>`), so only the matching guide
  enters the context. A third command, `legacy-scan`, scans a codebase for legacy patterns. Guides cover
  250 web features and 203 use cases (README counts), including WebMCP guides for exposing page
  functions as agent tools.
- **npm package.** `modern-web-guidance` on npm (v1.0.3 as of 2026-12-04, published by GitHub Actions via an OIDC trusted publisher; the "121 published versions" count dates from the earlier read and is unverified,
  Apache-2.0; the package's `bin` is the skill's own `modern-web.mjs`).
- **Plugin packaging for many hosts.** The same repo ships a Claude Code plugin and marketplace
  (`.claude-plugin/marketplace.json`, marketplace `googlechrome`: `/plugin marketplace add
  GoogleChrome/modern-web-guidance`, then `/plugin install modern-web-guidance@googlechrome`), a GitHub
  Copilot plugin, a Gemini CLI extension, a VS Code `chatSkills` contribution, and documented installs for
  Codex, Antigravity, Grok Build, Kimi Code, Pi, `npx skills` and `gh skill`. The README now leads with an
  interactive `npx modern-web-guidance@latest install` wizard (Node.js 22 or later), with per-host commands
  as alternatives (read 2026-12-04).

**Eval loop.** The README describes how guides are kept: expert-written guides, tasks on real web apps
with Playwright graders, graders calibrated to pass 100% of golden solutions and fail 100% of the
unmodified app, then coding agents run with and without the skill. Guides that agents no longer need are
pruned ("uplift" = guided minus unguided pass rate). The README's latest snapshot (vendor-run, 2026-11-20; read 2026-12-04)
reports Claude Code (Opus 5.5) at 54% → 94% on 229 tasks, with Codex CLI (49% → 85%) and Antigravity
(56% → 97%) in the same range; the [eval dashboard][mwg-evals] has per-guide breakdowns.

**Why it matters here.** It is the clearest example so far of a browser vendor shipping guidance *to
agents* as a skill with retrieval on demand rather than a long prompt, and of a skill maintained by
measured uplift. Cross-ref: WebMCP in
[browser-agents-landscape.md](../non-cc/agents/browser-agents-landscape.md#webmcp), and the agent-readiness material in
[ai-crawlers-discoverability-landscape.md](../non-cc/infrastructure/ai-crawlers-discoverability-landscape.md).

## cursor/plugins pstack (Lauren Tan)

**Repo**: [cursor/plugins `pstack/`][pstack-repo] | **License**: MIT (`pstack/LICENSE`, plugin.json 0.15.46) |
repo 19.7K stars (checked 2026-11-26), `pstack/` last touched 2026-11-19 (`gh api`, 2026-11-20)

A skill pack published in Cursor's own plugin repository (described as "Cursor plugin specification and
official plugins") but also installable in Claude Code (`/plugin marketplace add cursor/plugins`, then
`/plugin install pstack@cursor-plugins`). The author's stated aim (README, a claim not a measurement) is
less but higher-quality code so that several agents can run in parallel with trust. The entry point is
`/poteto-mode`, which per the README picks one of 22 playbooks (bug fix, perf, hillclimb, refactoring,
babysit a PR, shipping, autonomous run, session pickup, worktree cleanup, opening a PR, and others),
copies its steps into a todo list and calls the other skills as needed; `skills/` holds 58 entries
(directory count, 2026-11-20). `/setup-pstack` writes model choices; in Claude Code it saves them to
`~/.claude/rules/pstack-models.md`, and Cursor-only steps (Bugbot, automations) are skipped with a note.
Defaults route many roles to named frontier models and a three-model review panel; that is configuration
in the README, not a tested result.

**Why it matters here.** A vendor-hosted, cross-harness workflow pack on the gstack/Superpowers
model: methodology delivered as a playbook-router skill plus a Claude Code adapter generated from the
Cursor tree.

## ScottDuncanAI/PID-to-Knowledge-Graph

**Repo**: [ScottDuncanAI/PID-to-Knowledge-Graph][pidkg-repo] | **Stars**: 431 (checked 2026-11-26) | **License**: MIT (`LICENSE` file) |
created 2026-11-08, last push 2026-11-08, no releases, Python (`gh api`, 2026-11-25)

A domain skill (`skills/pid-to-kg`) that reads piping and instrumentation diagram (P&ID) and process flow
diagram PDFs, digital or scanned, and builds a process knowledge graph: flow between equipment and pipe
segments, which instrument measures what and where, and control loops (sensor, controller, final element,
including relays, cascades, interlocks and VFD drives) assembled from ISA-5.1 tag numbers and drawn signal lines.
The README presents it as one layer of a chemical-manufacturing "context layer" for LLM applications.

- **Split of work.** Claude does the visual reading (symbols, line tracing) sheet by sheet and writes one
  JSON extraction file per sheet; plain Python scripts do the rest (page classification, rendering, graph
  build, QA, query, export). A QA loop (`qa_report.md`) flags doubtful items and Claude rebuilds until clean.
- **Digital vs scanned.** A probe script classifies each page: searchable-text vector, outlined-text vector,
  scanned, or scanned with an OCR layer. Vector pages are rendered from the vector data; scans are upscaled
  up to 2.5x with a contrast boost, then cut into overlapping tiles. Optional RapidOCR adds a tag
  cross-check and automatic page orientation, but only on Python 3.10-3.12.
- **Outputs.** `graph.json` (with a JSON Schema), `graph.duckdb` (SQL, recursive upstream/downstream macros),
  `summary.md` (LLM context) and `qa_report.md`; Neo4j and GraphML export on request. Every item records its
  source sheet. Classes carry the closest DEXPI (a P&ID data-exchange standard) class; the README says this
  is informative, not a certified DEXPI export.
- **Install and use.** Copy `skills/pid-to-kg` into `~/.claude/skills/` and open the folder in Claude Code
  (desktop or terminal); the repo also has a `.claude-plugin/plugin.json`. The README documents Claude Code
  only. Needs Python 3.10+ and `pypdfium2`, `pillow`, `pydantic`, `duckdb`, [`networkx`][graph-libs].
- **Stated limits (the author's own).** Quality depends on scan legibility; logic that lives only in
  control narratives is not captured; flow direction is sometimes inferred and marked; the graph must be
  reviewed by a qualified engineer before design, operations or safety-study use. The changelog says it was
  tested on three real plants; no accuracy figures are published (an `eval_kg.py` scorer ships, with no
  results).

**Maturity.** All activity is on one day (2026-11-08) and there is no release, so treat it as early. Its
adoption (431 stars (2026-11-26), no named independent users found in the README) is below the 1,000-star bar in the
[pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter), and no
measured benefit is published. It is kept at the owner's request (2026-11-25) as a watch entry, a
domain example rather than a recommendation. Related graph coverage:
[Knowledge Graphs hub](../_topics/knowledge-graphs.md); LLM-built graphs and their provenance in
[agent-frameworks-infrastructure-landscape.md](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#graphrag-vs-vector-rag-and-kg-construction-evidence);
ontology-constrained extraction in
[semantic-layers-data-catalog-landscape.md](../non-cc/infrastructure/semantic-layers-data-catalog-landscape.md#ontology-generation-and-ontology-constrained-extraction).

## erkamyaman/unslop-anything

**Repo**: [erkamyaman/unslop-anything][unslop-repo] | **Stars**: 565 (checked 2026-11-29) | **License**: MIT
(`LICENSE` file) | **Release**: v3.3.0, 2026-11-29 (`gh api`, 2026-11-29)

Despite the name, it targets AI-looking **user interfaces**, not AI-written prose: the repo description
says it finds and fixes AI-looking UI and UX in mobile apps, web apps and websites. It is an Agent Skill
(`SKILL.md`, an on-demand `reference/` folder and a detector script) that first looks at user friction
and then runs a code detector.

- **Detector.** The README says 33 rules (read 2026-11-29; the detector source defines 33 rule ids) that
  read SwiftUI, UIKit, Compose, Android XML, React Native, Flutter, Ionic, React, Vue, Svelte, Astro, HTML,
  CSS and Tailwind classes, with no model, network or dependencies. Examples: purple gradients, nested cards,
  gradient text, emoji icons, unvirtualized lists, text that ignores the user's font size, missing alt text.
  It reads code, not running screens, which the README itself lists as a limit.
- **CI use.** `npx unslop-anything detect <paths> [--json]`. Exit code 2 means findings, 0 clean (source
  and README, read 2026-11-29); exit 1 covers usage errors, unreadable files or nothing scanned (source).
  `--fail-on critical|noticeable|minor` (default `minor`) sets the failing threshold; per the README no
  rule is currently rated critical, so `critical` never fails a scan.
- **Packaging.** Installed as a skill folder for Claude Code, Codex, Cursor, OpenCode, Gemini CLI and
  GitHub Copilot, with `npx skills add`, or as a Claude Code plugin (`.claude-plugin/` with
  `marketplace.json` and `plugin.json`; `/plugin marketplace add erkamyaman/unslop-anything`); a Codex
  plugin manifest ships too.

**Maturity.** Evidence is the project's own README: the "5,008,684 app reviews" it says the rules draw on
is an unverified vendor claim, and no measured benefit or named independent users were found. At 565 stars
it is below the 1,000-star bar in the
[pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter); it is kept
at the owner's request (2026-11-29) as a watch entry. Its deterministic-detector-plus-skill split is the
useful pattern: the CI gate does not depend on a model.

## DeadInternetStudios/100x-engineer-skill

**Repo**: [DeadInternetStudios/100x-engineer-skill][x100] | **Stars**: 5,572 (`gh api` read 2026-12-08) | **License**: MIT (LICENSE via `gh api` 2026-12-08) | **Version**: v0.1.7 (2026-12-07)

A long-running build skill for Claude Code, Codex, Cursor, OpenCode, Pi and Grok: it splits a task into small blocks, says it formally verifies each block, has a second model review code and screenshots in rounds, and writes a closing report from saved evidence (screenshots, test output, review findings). The README warns that "A normal run takes hours" and uses a good part of a subscription plan; its benchmark headline is still an empty placeholder (README read 2026-12-08). Adoption check: created 2026-11-23, 6 contributors, no measured benefit and no named users in the README; it passes the pruning rule on stars only.

## RinDig/icm-architect (Interpretable Context Methodology)

**Repo**: [RinDig/icm-architect][icmarch] | **Stars**: 14,735 (`gh api` read 2026-12-22) | **License**: MIT (LICENSE via `gh api` 2026-12-22) | **Version**: no releases or tags; no push since 2026-10-24 (checked 2026-12-22)

An Agent Skills `SKILL.md` that designs a process into a folder workspace, or restructures an existing folder into one. ICM, as its README defines it, is the Interpretable Context Methodology: numbered folders carry sequencing, folder hierarchy carries context scope and plain markdown files carry state, so one agent reading the right files does the work a multi-agent framework would. The README names the paper [arXiv 2603.16021][icmpaper] (Van Clief and McDermott, v2 of 2026-03-18; abstract page and HTML read 2026-12-14). Its title and HTML body call the method Interpretable Context Methodology, while the abstract still calls it Model Workspace Protocol (MWP); the abstract describes it as filesystem-structured orchestration for sequential, human-reviewed workflows. The skill has two modes (build, restructure), builds workspaces with `AGENTS.md` as the entry file, ends every step in a check (person, script or small model) and validates with a "walk test" in which an agent with no memory must orient from the files alone. The README lists install paths for Codex, Gemini CLI, Hermes Agent, Claude Code and Cursor; we did not run it. Evidence level: documented design, vendor-described benefit; the paper's abstract reports no measured comparison, and we did not assess the paper body's implementations or find any independent user. Passes the pruning rule on stars (above the 1,000-star bar), liveness and a usable artifact; the star count shows popularity, not adoption. Our reading: it is a skill-shaped version of the file-as-state pattern, relevant to this repo's own plan-and-notes conventions.

## UI and design skills

Community skills that steer a coding agent's UI output away from generic, "AI-looking" pages. All rows were
read from the repo README, LICENSE file and `gh api` on 2026-12-04 unless a row gives a later date; stars are `(read 2026-12-04)` unless marked otherwise. Agent
targets are what each README states, not tested here. The established
[Impeccable profile](CC-community-plugins-landscape.md#notable-plugin-profile-impeccable-pbakaus--design-cross-agent)
(Apache-2.0, 19 hosts) sits in the plugins landscape and is not repeated; the
[unslop-anything](#erkamyamanunslop-anything) detector is the code-checking
counterpart.

| Repo | Licence | Stars | What it does (README) | Agents it names |
|------|---------|-------|-----------------------|-----------------|
| [ui-ux-pro-max-skill][uupm] | MIT | 158,500 | Design-intelligence skill whose generator proposes a design system (page pattern, style, palette, type) from the project brief; README badges cite 194 reasoning rules and 80 searchable styles | Claude Code plugin, plus an `uipro` CLI that installs for Cursor, Windsurf, Copilot, Codex CLI, Gemini CLI, OpenCode and about 20 more |
| [taste-skill][taste] | MIT | 125,391 | One skill (v2.5.1 per README) that drives art direction, reference imagery and a browser check so builds avoid a generic landing page; needs Node 22+ and a Chromium-family browser | Claude Code plugin, Codex plugin, `npx skills add` |
| [open-design][od] | Apache-2.0 | 110,972 | Not a single skill: a local-first collaborative design workspace (prototypes, slides, images, motion video) that exposes skills, templates, design systems and plugins to an agent | Claude Code, Codex CLI, Cursor, Copilot, OpenCode, Cline and others via `od mcp install <agent>` |
| [emilkowalski/skills][emil] | MIT | 65,364 (read 2026-12-14) | Animation and interaction craft from a named practitioner: skills to build, review, audit, remove and choreograph UI motion, plus gestures, Expo and library-choice skills | Claude Code plugin (`/emil:*`), `npx skills add` |
| [jakubkrehel/skills][krehel] | MIT | 14,141 (read 2026-12-14) | 17 `SKILL.md` skills in the repo (the site says 19; both read 2026-12-14) for interface review: type, colour, accessibility, layout, UI copy, motion, plus component state and stress-test helpers and an "afk" skill that works on a local branch while you are away; the author also runs the paid Interfaces magazine, and the skills repo is separate and free | `npx skills add jakubkrehel/skills`; the README names no other agents |
| [hallmark][hallmark] | MIT | 66,560 | Anti-AI-slop page builder: deals three themes from a catalogue of fifty, builds around the page's job, then lints in a real browser against tiered gates; has `redesign` and `audit` modes | Claude Code, Codex, Cursor, OpenCode (README table) |
| [gsap-skills][gsap] | MIT | 19,522 | Official GSAP skills teaching correct timeline, ScrollTrigger and plugin usage; vendor-authored, so its "recommend GSAP" line is a vendor preference | Claude Code, Cursor, Codex, Copilot, Windsurf, Antigravity via `npx skills add` |
| [reanimate][reanimate] | MIT | 3,194 | Rebuilds an animation from a live URL, screen recording, mp4, GIF or Lottie file, then films the copy the same way and compares timing and pixels over repeated rounds (README: usually 2 to 5) | Claude Code (the only agent the README says it was tested with); other `SKILL.md` readers may work |
| [scroll-world][scroll] | MIT | 11,497 | Builds a scroll-scrubbed "fly through the world" landing page for a brand | Claude Code plugin, Codex, any `SKILL.md` agent |
| [dimensional-drawing][dimdraw] | MIT | 2,326 | Turns a UI component into a one-page measured spec drawing (paddings, gaps, radii, layers) | Claude Code (copy into `~/.claude/skills/`), claude.ai Skills upload, headless Playwright path |
| [heydamir/unslop][unslop] | CC-BY-4.0 (a content licence, not a software one) | 34,226 (read 2026-12-27) | Lists the generic marks first (purple gradients, glows, emoji labels, loud copy, uneven spacing), picks a direction from the product, then reworks the screen in passes; any front-end stack, and it can start from a live URL. Not the [unslop-anything](#erkamyamanunslop-anything) detector | Claude Code plugin (own marketplace), Codex, Google Antigravity |

Evidence level: every "what it does" cell is the repo's own description (documented or vendor claim); the
reanimate README's per-clone "frames identical" table and the star counts are unverified by us. Stars on
these repos run far higher than on most skills in this doc and none has independent measured-benefit
evidence, so treat adoption as popularity, not proof of effect. No repo here has a named independent
evaluation (searched the READMEs only; no wider search).

**Directories, domain libraries and paid libraries (read 2026-12-14).** Install counts on these sites are
site-reported and not checked by us; repo facts come from `gh api` and the LICENSE files.

- [skill-sets.md][skillsets] is a directory of `SKILL.md` skills with install counts, ratings and shareable "sets" built on an open skill-set spec. It showed 530k+ installs for emil-design-eng (site-reported) and listed emil-design-eng as "no license" although the repo's LICENSE file is MIT (our reading: the directory's licence field lags the repo, so read licences at the repo).
- [K-Dense-AI/scientific-agent-skills][kdense]: MIT, 60,553 stars, 177 skills, v2.72.0 released 2026-10-01 (`gh api` read 2026-12-14). It is a science skill library (Python packages, databases, domain workflows) and is also covered in [research-agents-landscape.md](../non-cc/knowledge-management/research-agents-landscape.md); only its structure is relevant here. The genomic-intelligence skill lists the vendor Genomic Intelligence as its skill author and is a thin client for that vendor's hosted API and MCP server (needs network access; the REST API takes a key, the MCP demo is keyless and rate-limited), so loading it sends sequences to a third party (skill file read 2026-12-14).
- [Interfaces][interfaces] (Jakub Krehel) pairs the free skills repo above with a paid magazine; the site lists a subscription and a one-time tier and said 1,675 readers (site-reported). Treat the subscription as separate from the MIT skills.

**Left out.** [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) and
[google-labs-code/design.md](https://github.com/google-labs-code/design.md) are `DESIGN.md` format and sample
collections, already covered in
[agent-design-formats-landscape.md](../non-cc/infrastructure/agent-design-formats-landscape.md).
[magicui](https://github.com/magicuidesign/magicui), [canvas-ui](https://github.com/DavidHDev/canvas-ui) and
[react-bits](https://github.com/DavidHDev/react-bits) are UI component libraries rather than skill collections
(react-bits also sells an agent kit, and canvas-ui calls itself MCP-ready), so they are left out here; react-bits' LICENSE is the MIT licence plus a Commons Clause
condition (the API reports NOASSERTION), so it is source-available rather than OSI open source. All three
pass the star, liveness and artifact tests, so the omission is scope, not the pruning rule.

## Writing skills

### blader/humanizer

**Repo**: [blader/humanizer][humanizer] | **Stars**: 86,678 (`gh api` read 2027-01-02) | **License**: MIT (licence API read 2027-01-02) | **Version**: v5.0.2 (2026-12-19)

One skill that rewrites English prose that reads as machine-written. It checks 26 patterns drawn from Wikipedia's "Signs of AI writing" and edits to real drafts, ordered strongest first, and fires the weaker ones only when other tells are nearby; it can instead only point them out, or match your voice from a writing sample. Installs with `npx skills add blader/humanizer`; the README names Claude Code, Codex, Cursor and Claude Desktop among others. The README says it "isn't built to bypass AI detectors" (README read 2027-01-02). It is the prose counterpart of [heydamir/unslop][unslop] (UI) and the [unslop-anything](#erkamyamanunslop-anything) detector (app code).

**Evidence level:** the README cites a community blind comparison in which AI judges preferred an earlier version's rewrite over the raw model draft in 16 of 16 pairs, and itself notes that every judge came from one model family and that AI detectors still flagged most rewrites. No independent evaluation found (README only). The README carries a sponsor banner.

## Media skills

### kajisho5/ffmpeg-skill

**Repo**: [kajisho5/ffmpeg-skill][ffmpegskill] | **Stars**: 18,891 (`gh api` read 2026-12-27) | **License**: MIT (LICENSE file read 2026-12-07) | **Version**: v5.5.1 (2026-12-26, `gh api` read 2026-12-27; the description below was read at v4.40.11 on 2026-12-07)

An Agent Skill plus a Model Context Protocol (MCP) server that gives a coding agent local FFmpeg video editing: the README states 41 typed tools (12 of them marked stable), a machine-readable `contract --json` from which the MCP tool list is derived, and a probe, edit, measure workflow so the agent checks its own output. It names Claude Code, Cursor and Codex as targets (`npx ffmpeg-skill setup` installs for each it finds) and says it needs no cloud and no API keys, only `ffmpeg` and Python (README, documented). Vendor claims: the "repository of the day" and star-rank badges are the repo's own embeds.

**Adoption check (read 2026-12-07).** The repo is three months old (created 2026-09-03) and its star count grew fast, so stars are popularity, not proof of effect. Signals that fit organic growth: 1,153 forks, 26 contributors, 30 or more releases, 14 open issues, an OpenSSF Scorecard badge and a CI workflow in the README. No named independent users or measured benefit were found in the README (searched there only). It passes the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) on stars and activity; treat the adoption as unproven beyond that.

### Vincentwei1021/video-shotcraft

**Repo**: [Vincentwei1021/video-shotcraft][shotcraft] | **Stars**: 25,861 (`gh api` read 2026-12-08) | **License**: Apache-2.0 (LICENSE file read 2026-12-08) | **Version**: no versioned releases (two media-asset tags); last push 2026-12-05

A skill that has the agent make a short product video: it captures the product's real pages, storyboards with a library of motion recipe cards (the README counts "124 cards / 150 shots"), animates in [Remotion](https://www.remotion.dev/), cuts to the beat, adds sound and renders an MP4. It installs as a Claude Code or Codex skill. The README says no API key is needed, but notes that Remotion carries its own licence under which "companies may need a paid license"; its sound-effect tools search and download from Freesound, whose clips carry their own credit terms (README read 2026-12-08). Adoption check: created 2026-07-19, 2,328 forks, 15 contributors; no named independent users or measured benefit in the README (searched there only).

### Leonxlnx/cinetic

**Repo**: [Leonxlnx/cinetic][cinetic] | **Stars**: 15,685 (`gh api` read 2026-12-29) | **License**: MIT (LICENSE file read 2026-12-29) | **Version**: v3.1.0 (2026-12-26)

Cinetic Studio is a motion design skill for coding agents: from a brief for a launch, feature demo, product update or explainer, it helps the agent write the script, animate, cut to music and check the export, and hand over the film with its editable source. It installs through `npx skills add` or as a Codex or Claude Code plugin; both plugins also bundle the project's earlier Remotion kit. Where [video-shotcraft](#vincentwei1021video-shotcraft) builds on Remotion and motion recipe cards, the Studio skill's guides work with your own renderer, and its local tools need Python 3.10+ and FFmpeg. The bundled sound catalog links to recordings under their own terms (README read 2026-12-29). Adoption check: created 2026-09-28, 1,007 forks, 3 contributors (read 2026-12-29); the README names no independent users and we found no measured benefit in it.

### JuneYaooo/rea-video

**Repo**: [JuneYaooo/rea-video][reavideo] | **Stars**: 22,189 (`gh api` read 2026-12-27) | **License**: Apache-2.0 (LICENSE file read 2026-12-08) | **Version**: v0.1.0 (2026-11-11)

The reverse direction: it analyses an existing video shot by shot, judges whether each shot was filmed, AI-generated or made in code, and writes a remake plan to a `VIDEO.md` file. It installs as a Claude Code or Codex plugin, or as a skill elsewhere, and runs a local Python CLI that needs FFmpeg; an optional video-capable model (Gemini or Doubao) is reached through that vendor's endpoint and key. The project's own evaluation, weighted by shot duration, gives 98.3% on its 15-video tuning set, 99.6% and 98.9% on two holdout sets of 9 and 7 videos, and 88.6% on 10 re-encoded WeChat videos with local tools only (99.6% on those with the vision model); shot boundaries reach "95% recall and 94% precision" on nine hand-labelled clips (README read 2026-12-08). These are small, self-built sets: a vendor-measured benefit, not an independent one. Adoption check: created 2026-10-29, 31 contributors.

### lemomo-ai/lemo-opuscar

**Repo**: [lemomo-ai/lemo-opuscar][lemoopuscar] | **Stars**: 33,756 (`gh api` read 2026-12-27) | **License**: mixed, per file (LICENSE file read 2026-12-08): code MIT; every Markdown file, which includes each style's `STYLE.md` and the skill's own instructions, CC BY-NC 4.0, plus a written permission to follow them for your own films, commercial ones included; demo films CC BY 4.0, with exceptions listed in the file (some narration tracks, a third-party character, third-party material) | **Version**: v2.0.0 (2026-11-12)

A Claude Code plugin with 99 film styles (repo description), each a `STYLE.md` the agent follows to build a short film entirely in code, with a demo film per style; the README says it is built for Claude and that other models may not reproduce the styles well. Licence note: since 2.0.0, putting the style docs into a paid product or service needs a written commercial licence; the README says the change followed the library being "repackaged and sold inside paid products" (README read 2026-12-08). Some demo narration uses online text-to-speech services. Adoption check: created 2026-09-26, 10 contributors; no named independent users in the README.

### nexu-io/opengame

**Repo**: [nexu-io/opengame][opengame] | **Stars**: 6,245 (`gh api` read 2026-12-08) | **License**: Apache-2.0 (LICENSE via `gh api` 2026-12-08) | **Version**: no GitHub releases; last push 2026-12-08

A game-making stack for coding agents (not the OpenGameEval benchmark in the October paper list): a skill plus a local studio app with 25 playable templates, MCP tools and a model gateway for generated art and audio, with publishing to game platforms. The README lists Claude Code, Codex, Cursor and Gemini CLI among "22 supported local agents" and works with your own model keys; the README says the local stack charges no subscription and links a hosted OpenDesign Go service as an option (README read 2026-12-08). Adoption check: created 2026-11-25, so under a month old; 951 forks, 16 contributors; no performance figures and no named users in the README. Stars here are popularity, not proof.

### wrong-nebula/sculta

**Repo**: [wrong-nebula/sculta][sculta] | **Stars**: 40,000 (`gh api` read 2026-12-27) | **License**: GPL-3.0 (LICENSE file read 2026-12-16) | **Version**: v0.5.1 (2026-12-25, `gh api` read 2026-12-27)

A 3D modelling engine made for agents: one Rust program with a command line, a WebAssembly build and an MCP server with four tools. Instead of scripting Blender, the agent writes a short chain of steps and picks edges by name (`top_rim`), not by number. By default an operation that could only be solved approximately is undone and reported, so the agent doesn't build on a wrong shape (README read 2026-12-16).

**Benchmark (the author's own):** on six modelling tasks with 12 models, 67 paired trials, 95.5% were solved within three attempts against 79.1% with headless Blender 5.3, using 3.49 times fewer completion tokens. Six small parts are a narrow test, and we know of no independent repeat.

**Idea to reuse:** give an agent a small language with named targets and a strict default, then measure attempts and tokens per task. Adoption check: created 2026-12-02, so two weeks old; 2,282 forks, 45 contributors. It passes the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) on stars and activity, not on proven benefit.

### TiElixir/blender-anything

**Repo**: [TiElixir/blender-anything][blender-anything] | **Stars**: 2,792 (`gh api` read 2026-12-29) | **License**: MIT (LICENSE file read 2026-12-29) | **Version**: v0.1.1-beta (2026-12-24, a GitHub pre-release; no stable release; `gh api` read 2026-12-29)

A Claude Code plugin and agent skill, plus plain Python scripts, that turns a phone video of a real place into a Blender 5 scene at real size. The agent marks corners and tile joints in extracted frames, a solver finds the camera path and surfaces together, a script builds the scene, and exposure and colour are fitted against the footage. Every object is listed as measured, estimated or guessed, with an error in centimetres where there is one (README read 2026-12-22).

**Scale and measurement:** sizes come from one known dimension that the user supplies (a floor tile, a brick or a door height); without it, sizes are only relative. Optional checks are a robot vacuum's floor-plan screenshot (its 5 cm grid gives a second scale) and a phone LiDAR scan or a photogrammetry model. The README reports clean synthetic test films with a script placing the marks (typical camera position error 0.8 to 1.6 cm) and, on its real 33-second clip, room sizes within about 5% of a hand-tuned solve of the same clip: the author's own figures; we did not look for an independent repeat. It says the process is not one-click (a detailed room can take an hour or more), that it works badly on trees, terrain, water, mirrors and glass, and that only Claude Code with Claude Opus 5.5 has been tried.

**Since the 2026-12-22 read** (release notes, commits and README, read 2026-12-29): v0.1.1-beta simulates loose and hanging clothes, solves cameras from floor tiles alone, fixes a precision loss on scans in survey coordinates and tunes the skill for Claude Opus 5.6, though the notes say a full rebuild with that model is untested. Two commits of 2026-12-26, after that release, change scan calibration and triangulated measurements.

**Idea to reuse:** make the agent separate what it measured from what it guessed, and give it a known size to anchor scale, instead of letting it invent dimensions. Adoption check: created 2026-12-16, so under two weeks old; 235 forks (read 2026-12-29); the README names no independent users, only a free desktop app that runs it, made by Halfdesk, which the README says is not affiliated. It passes the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) on stars and activity, not on proven benefit. For driving Blender's own scripting API through an MCP (Model Context Protocol) server instead, see [App bridges instead of screens: Blender and Bonsai](../non-cc/agents/computer-use-agents-landscape.md#app-bridges-instead-of-screens-blender-and-bonsai-checked-2026-11-24); for a modelling engine built for agents, see [wrong-nebula/sculta](#wrong-nebulasculta) above.

### NVlabs/nanolize: Nano Code2Video

**Repo**: [NVlabs/nanolize][nanolize] | **Stars**: 3,589 (`gh api` read 2026-12-26) | **License**: Apache-2.0 (`gh api` read 2026-12-26) | **Version**: no GitHub releases; the harness's own `VERSION` file reads 0.1.0 (read 2026-12-26)

The repository, in NVIDIA's NVlabs GitHub organization, has three parts (README read 2026-12-26):

- the **nanolize** engine that shrinks an existing repository, already covered in [agentic legacy migration § Ports and Rewrites][nanolize-migration];
- a general **nano-coding** skill for lean code from the first pass;
- **Nano Code2Video**, which turns a written brief into a film.

Code2Video ships two ways:

- a single-agent skill that writes code to build 3D scenes, animate cameras and sync sound;
- a multi-agent [harness][nanolize-harness]. It splits a brief into shot requirements (a "shot contract"), has builder agents work on separate assets as Python code and Blender files, which an integrator combines into one scene, renders previews for review and sends the chosen version of each shot to a Slurm render farm.

Before a decision, the harness ties each preview to the specific candidate version that produced it, with recorded checksums, and the scheduler pauses the decision when a required file is missing or has changed.

Install options:

- copy the nano-coding `SKILL.md` into an agent's `skills/` folder, or copy the whole Code2Video `skill/` folder, since its skill loads files from `references/` and `assets/` beside it;
- add the engine as a Claude Code plugin from the repository's own marketplace;
- use the Codex plugin.

The engine also runs as an MCP server, and the README names codegraph (see the [code-tooling landscape][codegraph-section]) as the builder of its repository structure index.

**Cost, as reported by the project.** The full example needs "one node with four CUDA GPUs" and paid model sessions, with sign-in to both Codex CLI and Claude Code. A CPU smoke test runs with stand-in agents and needs no model logins, but it still uses cluster CPU time and the Codex CLI directory set in the site configuration. The README lists seven productions. They run from two 15-second shorts (172 and 181 agents, $376.60 and $358.44 in model cost) to the 232-second Apollo 11 film, the largest by length, agents, tokens and cost (14,271 agents, about 23.4 billion tokens, $14,660.39, 500.43 GPU hours). The most GPU hours went to the 40-second Rally in the Rain (731.30). The README gives the model costs as estimates at historical rates that exclude GPU charges, counts GPU hours as allocated capacity, and says a production may span multiple runs and manual edits and can need external assets and human input.

**Limitations, stated by the harness itself** ([LIMITATIONS][nanolize-limits], read 2026-12-26):

- it is a research preview, and results can vary with identical settings;
- concurrency limits do not cap model spending;
- end-to-end verification with real sessions is still pending for the public preview.

**Idea to reuse:** tie every review decision to a checksummed candidate version, so the version reviewed is the version rendered. LIMITATIONS still asks the user to check the delivered resolution and notes that some motion data can lock before review. Adoption check: created 2026-12-04, so three weeks old; stars are popularity, not proof of effect. No named independent users were found in the README.

### HKUDS/Game-Anything

**Repo**: [HKUDS/Game-Anything][gameanything] | **Stars**: 9,633 (`gh api` read 2026-12-27) | **License**: MIT (LICENSE file read 2026-12-16) | **Version**: v0.1.4 (2026-12-21, `gh api` read 2026-12-27)

A harness (`ga`) and a set of skills with which a coding agent turns a topic into a browser game for learning it; 22 games are on its community hub. It installs into Claude Code, Codex, Cursor, Gemini CLI and others. Before any template is used, a separate reviewer scores the design concepts (automated in Claude Code, Codex and Gemini CLI, but not in Cursor, OpenCode or GitHub Copilot), and `ga verify` checks that the game runs, that newcomers understand it and that its rules are right.

**Idea to reuse:** the same games are also environments for training and testing agents (`ga env`, `ga arena`). Since 2026-12-11 the test tasks differ from the training ones, so an agent that only memorised an opening no longer passes (README read 2026-12-16). Adoption check: created 2026-12-06; 764 forks, 23 contributors, with outside contributors credited by pull request; no user study, and no named users in the README.

### gamedev-skills/awesome-gamedev-agent-skills

**Repo**: [gamedev-skills/awesome-gamedev-agent-skills][gamedevskills] | **Stars**: 18,515 (`gh api` read 2026-12-27) | **License**: Apache-2.0 (licence API read 2026-12-27) | **Version**: v3.1.0 (2026-12-20)

82 game-development skills over 12 engines (Godot, Unity, Unreal, Bevy, Phaser, three.js, Roblox and others) behind a router skill that picks what a project needs. The README names Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI and OpenCode as hosts, among others. Evidence level: the project's own selection check (410 requests to three model sessions that saw only skill names and descriptions) reports 96.85% of picked skills as expected and 99.21% of needed skills found, and the README says the tested 3.0.0 descriptions were tuned on most of those requests, so the figures are self-measured and in-sample. Adoption check (read 2026-12-27): created 2026-06-24, 2,006 forks, 90 watchers. Compare [opengame](#nexu-ioopengame) (studio app with templates) and [Game-Anything](#hkudsgame-anything) (games for learning).

### Donchitos/Claude-Code-Game-Studios

**Repo**: [Donchitos/Claude-Code-Game-Studios][ccgamestudios] | **Stars**: 45,547 (`gh api` read 2027-01-02) | **License**: MIT (licence API read 2027-01-02) | **Version**: v1.3.0 (2026-11-09)

A Claude Code project template: open Claude Code in a copy of the repo, say `/prototype` with a one-line idea, answer one round of genre questions, approve a one-page brief, and get a browser game that opens with a double-click. Before handover a headless browser presses a few keys to check it opens and responds, fixes text that is too small, overlapping or off screen and frozen screens in one round and marks each brief line built, missing, broken or not assessed; the handover card ends "Not yet played by a person". The game can then be tuned, shared, grown into a Vite and TypeScript project one feature at a time, or cut to a release list. The README counts 75 skills and 49 agents, with hooks, permission rules and per-category rubrics; web is the default engine, and Godot 4, Unity and Unreal are configurable (README read 2027-01-02).

**Evidence level:** the README's own tests: in a blind comparison on three ideas the question-made brief beat a hand-written one all three times, while all six games passed the one tester's "would build on" bar, so the games tied, and one game was grown through six stories ("one game, not yet a pattern"). It says the engine route has not had such a test. Claude Code is the only host it names. Last push 2026-11-09.

### jub0t/Concat

**Repo**: [jub0t/Concat][concat] | **Stars**: 29,925 (`gh api` read 2026-12-27) | **License**: AGPL-3.0-or-later, plus a free licence for closed-source use under US$100,000 a year in revenue and a paid commercial licence above it (README read 2026-12-27) | **Version**: v0.2.15 (2026-12-27)

A local video editor (Windows, macOS, Linux, Android) that cuts video by editing its transcript, makes shorts and word-timed captions and removes backgrounds. A built-in MCP server (`concat --mcp`) lets Claude and other agents drive the edits, and a JSON-RPC API does the same for scripts (README read 2026-12-27). Unlike [ffmpeg-skill](#kajisho5ffmpeg-skill) it is an editor app with an agent interface rather than a skill. The README carries paid-sponsor links. Adoption check: created 2026-08-25, 3,652 forks; stars are popularity, not measured effect.

## Domain skills: LLM-serving infrastructure

### BBuf/AI-Infra-Auto-Driven-SKILLS

**Repo**: [BBuf/AI-Infra-Auto-Driven-SKILLS][bbuf-skills] | **Stars**: 1,224 (`gh api` read 2026-12-08) | **License**: none (no LICENSE file; the license API returns 404, so no reuse rights are granted) | **Version**: v0.1.6 (2026-10-31)

Eleven Agent Skills for performance work on LLM serving engines (SGLang, vLLM, TensorRT-LLM, TokenSpeed):
cross-framework benchmarking under one workload, GPU set and SLA, capacity planning, torch-profiler and
pipeline analysis, compute simulation, Day-0 model support for SGLang, production incident triage and
architecture diagrams. Beside them sit 171 model-PR history dossiers regenerated from upstream git
history. It installs as a Claude Code plugin marketplace, and the README says any skill runtime (Claude
Code, Codex, Kimi) can link the skill folders (README read 2026-12-08).

**Tactic worth noting:** an "Evidence Rules" section the skills follow. A benchmark row records model,
framework commit, GPUs, workload, concurrency, SLA status, both commands and raw artifacts. A profiler
report never reuses an older trace for a new capture. A performance claim is scoped to the exact model,
hardware, precision, workload and revision. Historical evidence keeps its audit date, because "a source
refresh is not a GPU rerun". The pack is a domain example of the same idea the engineering-discipline
skills below apply generally: the skill states what counts as evidence, not only what to do.

## Domain skills: Salesforce platform

### forcedotcom/sf-skills

**Repo**: [forcedotcom/sf-skills][sf-skills] | **Stars**: 1,328 (`gh api` read 2026-12-10) | **License**: Apache-2.0 |
**Created**: 2025-11-07 | **Version**: 1.74.0 (2026-12-09)

A vendor-maintained library like [modern-web-guidance](#googlechromemodern-web-guidance): Salesforce's
own skills, which the README says come from Salesforce and the wider community and are tuned for its
Agentforce Vibes IDE. The `skills/` folder holds 269 Agent Skills (counted from the repo tree,
2026-12-10), each a directory of instructions, scripts and reference material, with names that
read as a platform area plus a verb (for example Apex, custom-object and Flow generation).

- **Two ways in.** Standalone skills install with `npx skills add forcedotcom/sf-skills` for
  OpenCode, Claude Code, Codex, Cursor and other Agent Skills clients. The Salesforce Development
  plugin under `plugins/builder/` bundles skills with commands, hooks and MCP configuration, listed in the repo's
  own `.claude-plugin/marketplace.json`; it is documented for Claude Code and for Codex (CLI 0.145.0 or later).
  Agentforce Vibes installs and updates the skills by itself.
- **Hosts differ.** The README says Claude Code agents and hooks are not available automatically in other
  clients, so the full plugin depends on the client.
- **Stability.** The README warns that skills and plugins may be renamed, restructured or removed
  between releases, without the stability guarantees of Salesforce's generally available APIs (read 2026-12-10).

**Why it matters here.** A second platform vendor, after the browser vendors, ships its developer
guidance as Agent Skills for any client and as a Claude Code plugin at the same time. The README
gives no measured uplift, unlike modern-web-guidance. The Agentforce side is in
[salesforce-agentforce-analysis.md](../non-cc/agents/salesforce-agentforce-analysis.md#agent-script-and-agentforce-dx).

## Domain skills: legal

Anthropic's own legal plugins ([claude-for-legal and the knowledge-work Legal plugin](../cc-native/plugins-ecosystem/CC-office-document-skills.md#claude-for-legal-anthropic))
are covered in the cc-native doc. The community pack below adapts claude-for-legal to German law.

### Klotzkette/claude-fuer-deutsches-recht (German law)

**Repo**: [Klotzkette/claude-fuer-deutsches-recht][kk-recht] | **Stars**: 2,074 (`gh api` read 2026-12-22) | **License**: the root LICENSE is Apache-2.0; the NOTICE file dual-licenses the repo's own contributions as `Apache-2.0 OR MIT`, while adopted material keeps its source's licence | **Version**: per-plugin release tags; last push 2026-12-22

A Claude Code plugin marketplace (`klotzkette-german-legal-skills`) for German legal practice, run from a
personal account since 2026-05-18. Its NOTICE says it is inspired by and adapted from Anthropic's
claude-for-legal. The README's own count is 316 plugins and 3,214 skills (we did not recount), covering
employment, corporate and mergers and acquisitions, insolvency, tenancy, tax, criminal, intellectual property,
data protection, the European Union AI Act, the NIS2 cybersecurity directive and the professional rules for lawyers and notaries, with a few US packs. Each plugin also ships as a ZIP for
Claude Cowork, and the README describes importing the repository as a ChatGPT workspace marketplace. The
README calls the collection a technical experiment that gives no legal advice: users must check law, facts,
deadlines and sources against the originals, and clearing real client material is their responsibility
(README read 2026-12-22). Of four contributors, one account made almost all commits (`gh api` 2026-12-22).

**Other jurisdictions (searched 2026-12-22):** two packs for Chinese law and one for Swiss law exist but fall
below the [pruning bar](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter);
they are listed under [Not included](#not-included) with their reassess triggers.

A GitHub search on 2026-12-22 found no UK, French, Austrian or EU-wide legal skill pack with more than a
few stars; some queries hit the search rate limit, so this is not proof of absence.

## Domain skills: tutoring

### janestreet/agent_skills

**Repo**: [janestreet/agent_skills][janestreetskills] | **Stars**: 21,791 (`gh api` read 2026-12-27) | **License**: MIT (licence API read 2026-12-27) | **Version**: no GitHub releases; last push 2026-11-30

One skill so far, `socratic-tutor`: the agent runs a diagnostic, builds a skill map with levels 0 to 5, asks one question at a time, schedules spaced review and ends with an assessment. It is a plain `SKILL.md`, so any agent that reads the format can load it, and the README also suggests pasting it into a chatbot. The README says the skills are exported from Jane Street's internal repository and that pull requests adding skills or changing their text are not wanted. Why it is here: a named firm publishing a skill it uses internally. The star count for a single skill is popularity, and no learning effect is measured.

## Engineering-discipline skills

Two skill sets that encode how an agent should work rather than what it should build. Read 2026-12-04.

### mattpocock/skills (Matt Pocock)

**Repo**: [mattpocock/skills][mpskills] | **Stars**: 364,495 (read 2027-01-01) | **License**: MIT (LICENSE file)

"Skills for Real Engineers", described by its author as his own `.agents` directory. The README splits
skills by who invokes them: user-invoked skills you type (for example `/grill-me`), and model-invoked
skills the agent loads itself. It lists 11 user-invoked and 9 model-invoked engineering skills, plus 5
user-invoked and 2 model-invoked productivity skills (README reference section, counted 2027-01-01).

- **`/retro`** (engineering, user-invoked): suggests improvements to the agent's environment after a
  session, such as navigation, automated checks, coding standards, steering files and tooling.
- **`/to-questionnaire`** (productivity, user-invoked): turns a decision you cannot make alone into a
  Markdown questionnaire for the one person who can answer it, filled in asynchronously or together.
- Others worth knowing as a set: `to-spec` and `to-tickets` (conversation to issue-tracker items),
  `implement` and `implement-spec` (build from tickets, driving `/tdd`), `tdd` (red-green-refactor in
  vertical slices), `diagnosing-bugs`, `code-review` and `handoff`.

**Hosts.** The README names Claude Code (`claude plugin install mattpocock-skills@claude-plugins-official`),
Codex (`codex plugin marketplace add mattpocock/skills`), GitHub Copilot and Gemini CLI, plus more agents
through `npx skills`, and says the skills target failure modes seen
with "Claude Code, Codex, and other coding agents". A first-run `/setup-matt-pocock-skills` configures the
issue tracker, triage labels and docs location. The repo also carries a changeset-based release flow, a
`SCOPE.md` and an `.out-of-scope` folder. Its skills keep a project's shared vocabulary in a `GLOSSARY.md`,
a convention the README says was earlier named `CONTEXT.md`. Not compared against
[superpowers](#superpowers-obra--jesse-vincent) or [agent-skills](#agent-skills-addy-osmani) here.

### ub-mode (Robert C. Martin)

**Repo**: [unclebob/ub-mode][ubmode] | **Stars**: 9,227 (read 2026-12-04) | **License**: MIT (LICENSE file) |
**Created**: 2026-10-25 (`gh api`)

A single `SKILL.md` (about 2 KB README plus the skill) invoked as `/ub-mode`. It says it is loosely based on
parts of poteto's rules (`poteto-mode` / `pstack`) and orders work in three steps: "First Make it Work",
"Then Make it Right" and "Practice". Test-first discipline sits in step one: write the failing test, see it fail for the
expected reason, make the smallest change that passes. Step two ties the skill to deterministic
quality-gate tools from the same author, all Python and 0BSD-licensed (`gh api`, 2026-12-04):

| Gate | Tool (stars) | Threshold stated in the README |
|------|--------------|--------------------------------|
| Complexity plus coverage per function | [crapper][crapper] (264) | CRAP score below 10 |
| Structural duplication | [dryer][dryer] (108) | duplication similarity below 0.8 |
| Mutation testing | [mutator][mutator] (141) | cover the uncovered, kill surviving mutants, delete dead code |

**Hosts.** Installation is copying `SKILL.md` into an agent's skills directory; the README's examples are
Grok, Claude Code and Cursor paths. **Caveat**: the skill text instructs the gates, but nothing in the repo
runs them; an agent only follows them if it is told and the companion tools are installed. The companion
repos' own adoption is small (108 to 264 stars), so the 1,000-star bar is met by the skill, not the tools.

## Skill builders, vendor skill packs and catalogs

Read 2027-01-02 from each repo's README, LICENSE file and `gh api`. Agent targets are what each README states, not tested here.

### yusufkaraaslan/Skill_Seekers

**Repo**: [yusufkaraaslan/Skill_Seekers][skillseekers] | **Stars**: 15,593 (`gh api` read 2027-01-02) | **License**: MIT (licence API read 2027-01-02) | **Version**: v3.11.0 (2026-11-27)

A Python CLI (`pip install skill-seekers`) that turns a source into a skill whose `SKILL.md` points to the relevant examples, API details and source material. Sources include documentation sites, GitHub repos, local code, PDF, Word, EPUB and PowerPoint files, notebooks, OpenAPI specs, video and Confluence, Notion, Slack or Discord exports. `package --target` builds for Claude, Gemini, OpenAI, LangChain, LlamaIndex and other targets, and `install-agent` copies a skill into Codex, Cursor, Copilot and other agents' skill folders. AI enhancement is optional (`--enhance-level 0` skips it). A local web workspace (`skill-seekers ui` after `pip install "skill-seekers[ui]"`, port 8770) is in beta; a `context` command that answers from local Markdown without a model is on the development branch, not in a release yet (README and CHANGELOG read 2027-01-02). Fetching a documentation site is scraping, so the site's terms apply; see the [web scraping landscape's legal note](../non-cc/infrastructure/web-scraping-extraction-landscape.md#legal-and-terms-note).

### google-gemini/gemini-skills

**Repo**: [google-gemini/gemini-skills][geminiskills] | **Stars**: 9,020 (`gh api` read 2027-01-02) | **License**: Apache-2.0 (licence API read 2027-01-02) | **Version**: no releases; last push 2026-12-18

Skills from Google's Gemini org for building on the Gemini API (the README says it is not an officially supported Google product): six skills, covering the API and SDK, a shell CLI, embeddings and retrieval-augmented generation (RAG), the Live API, a video model and a world model; their descriptions name the model IDs they cover. The README's install paths include `npx skills add`, the Context7 skills CLI, a Claude Code plugin marketplace (`/plugin marketplace add google-gemini/gemini-skills`), Cursor, Codex and Antigravity. Like [modern-web-guidance](#googlechromemodern-web-guidance), it is a vendor shipping current API knowledge as a skill because a model's training data goes stale.

**Evidence level:** the README says adding "this skill" (it doesn't say which of the six) raised correct, best-practice API code to 87% with Gemini 3 Flash and 96% with Gemini 3.1 Pro in Google's own evaluation; that is a vendor claim, not reproduced here, and it measures Gemini models, not Claude.

### wondelai/skills

**Repo**: [wondelai/skills][wondelai] | **Stars**: 5,170 (`gh api` read 2027-01-02) | **License**: MIT (licence API read 2027-01-02) | **Version**: v1.11.0 (2026-12-25)

67 skills: 52 turn frameworks from named books and industry style guides (for example Jobs to Be Done, Refactoring UI, Clean Code and Designing Data-Intensive Applications) into agent instructions, and 15 are metaskills that run them, 14 of them guided projects; installed as Claude Code plugin collections (`/plugin marketplace add wondelai/skills`) or through skills.sh (README read 2027-01-02). The frameworks come from the credited books; the README states no measured benefit. Low priority: a packaging of known methods, not a new one.

**Catalogs (pointers only).** Both pass the star bar, but neither states a measured benefit, so they are listed as places to find skills, not as recommendations.

| Repo | Licence | Stars (read 2027-01-02) | What it is (README) |
|------|---------|-------------------------|---------------------|
| [msitarzewski/agency-agents][agencyagents] | MIT | 179,626 | A roster of agent personas ("285 agents across every division" per README), installable into Claude Code, Cursor, Codex, Gemini CLI and others, also through a desktop app; agent personas (subagent files for Claude Code, converted to skills or rule files for some other hosts); no releases |
| [sickn33/agentic-awesome-skills][aaskills] | MIT for original code, CC BY 4.0 for original writing, third-party terms for imported skills (README) | 56,299 | A library of 4,098+ `SKILL.md` skills for Claude Code, Codex, Cursor and Gemini CLI, with a searchable catalog and a read-only MCP server (AAS Core); v23.10.0 (2027-01-02) |

## Cross-References

- [CC-skills-adoption-analysis.md](../cc-native/agents-skills/CC-skills-adoption-analysis.md) — native skills format and adoption
- [CC-plans-as-skill-rule-templates.md](../cc-native/agents-skills/CC-plans-as-skill-rule-templates.md) — plan-to-skill extraction (gstack's `/plan-*` skills are concrete examples)
- [CC-official-plugins-landscape.md](../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md) — official plugin ecosystem
- [CC-community-plugins-landscape.md](CC-community-plugins-landscape.md) — plugin catalogs
- [CC-community-tooling-landscape.md](CC-community-tooling-landscape.md) — claude-mem persistent memory
- [agents-cli-analysis.md](../non-cc/frameworks/agents-cli-analysis.md) — Google agents-cli installs as a CC skill-pack (`npx skills add`) but is cross-agent; deeper analysis lives in non-cc

## Not included

Entries removed under the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-21).

| Name | Reason | Date | Link |
|---|---|---|---|
| BHIL AI-First Development Toolkit | 134 stars (repo now at PolymathWizard); no measured benefit or named independent users found in its README, docs or tree (it ships eval and ADR templates only); last push 2026-03-28 (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/PolymathWizard/BHIL-AI-First-Development-Toolkit> |
| dispatch | 411 stars; no measured benefit or named independent users in its README or tree; no releases; last push 2026-04-06 (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/bassimeledath/dispatch> |
| claude-howto fork (Master Claude Code in a Weekend) | 11 stars; a repackaged copy of luongnv89/claude-howto with no original content; last push 2026-03-27 (`gh api` 2026-11-21). Reassess: original content beyond the upstream copy | 2026-11-21 | <https://github.com/akolaarthurali/claude-howto-Master-Claude-Code-in-a-Weekend> |
| coleam00/skills | 777 stars; its README states no measured benefit and names no independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/coleam00/skills> |
| stevesolun/ctx | 593 stars; its benchmark folder documents a protocol, not a published result, and says controlled fixtures do not measure recommendation relevance; no named independent users (`gh api` 2026-11-21). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-21 | <https://github.com/stevesolun/ctx> |
| Interface Craft (Josh Puckett; interfacecraft.dev) | (criterion 1) Paid design library with skill files among 40+ items; the site said (read 2026-12-14) it is closed for renovation and reopens January 2027, with a waitlist and 3 free lessons; no public repo of the library's files found on GitHub (the author's separate MIT `joshpuckett/skills` repo had 9 stars, `gh api` 2026-12-14). Reassess: the library reopens or ships a public skills repo with a licence | 2026-12-14 | <https://www.interfacecraft.dev/> |
| evolsb/claude-legal-skill (contract-review skill) | 538 stars, MIT, last push 2026-07-23; no measured benefit or named independent users found in its README (`gh api` 2026-12-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-22 | <https://github.com/evolsb/claude-legal-skill> |
| zubair-trabzada/ai-legal-claude (legal skills and agents) | 1,923 stars but no LICENSE file (the license API returns 404, so no reuse rights are granted and there is no usable artifact); last push 2026-03-27 (`gh api` 2026-12-22). Reassess: a licence | 2026-12-22 | <https://github.com/zubair-trabzada/ai-legal-claude> |
| CSlawyer1985/claude-for-legal-ZH (Chinese-law fork of claude-for-legal) | 974 stars, Apache-2.0; last push 2026-09-28 (`gh api` 2026-12-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-22 | <https://github.com/CSlawyer1985/claude-for-legal-ZH> |
| zhou210712/claude-for-legal-ZH (Chinese-law work layer) | 262 stars, Apache-2.0; created and last pushed 2026-05-15 (`gh api` 2026-12-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-22 | <https://github.com/zhou210712/claude-for-legal-ZH> |
| fedec65/bettercallclaude (Swiss legal work) | 54 stars, AGPL-3.0; last push 2026-12-21 (`gh api` 2026-12-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-22 | <https://github.com/fedec65/bettercallclaude> |
| Ratchet (itsthecsguy; Rust linter that turns `CLAUDE.md`, `AGENTS.md` and `SKILL.md` rules into checks) | Criterion 3: 480 stars, MIT, created 2026-11-28, latest release v0.2.0 on 2026-12-08 (`gh api` 2026-12-08); the README's ~1.8 ms enforcement time is self-reported and it names no independent users. Reassess: 1,000 stars, a named independent user, or an independent measured benefit | 2026-12-08 | <https://github.com/itsthecsguy/ratchet> |

## Sources

| Source | Content |
|---|---|
| [forcedotcom/sf-skills][sf-skills] | README, LICENSE, repo tree and latest release (`gh api` read 2026-12-10) |
| [heydamir/unslop][unslop], [awesome-gamedev-agent-skills][gamedevskills], [jub0t/Concat][concat], [janestreet/agent_skills][janestreetskills] | READMEs, licence API, repo metadata and latest releases (`gh api` read 2026-12-27) |
| [Skill_Seekers][skillseekers], [gemini-skills][geminiskills], [agency-agents][agencyagents], [humanizer][humanizer], [Claude-Code-Game-Studios][ccgamestudios], [agentic-awesome-skills][aaskills], [wondelai/skills][wondelai] | READMEs, licence API, repo metadata and latest releases (`gh api` read 2027-01-02) |
| [gstack][gstack] | Founder/engineering workflow skills |
| [pm-skills][pm-skills] | Product management skill framework |
| [claude-code-best-practice][ccbp] | Community knowledge base |
| [claude-howto][claude-howto] | Example-driven CC learning guide (10 modules, templates) |
| [superpowers][superpowers] | Agentic skills framework & dev methodology (338K stars, read 2026-12-14) |
| [agent-skills][agent-skills] | Google SDLC engineering skill pack (127.7K stars, read 2026-12-31) |
| [modern-web-guidance][mwg-repo] · [docs][mwg-docs] · [eval dashboard][mwg-evals] | Browser-vendor web-platform skill, CLI, plugin manifests, eval loop |
| [caveman][caveman] | Output-voice skill plus local token-saving proxy and CLI (~123K stars, Apache-2.0, v4.2.0, 2026-11-22) |
| [caveman LICENSE][caveman-license] · [LICENSING.md][caveman-licensing] · [v1.6.0 LICENSE][caveman-v160-license] · [releases][caveman-releases] · [repo API][caveman-api] | Caveman licence history, latest version and repo stats, checked 2026-11-22 |
| [JetBrains A/B][caveman-jetbrains] | Independent paired A/B of caveman on SkillsBench: 8.5% output-token saving, no significant score difference (p = 0.82), checked 2026-11-22 |
| [CAVEWOMAN, arXiv 2606.24083][caveman-cavewoman] | Study of caveman-style output and input compression across eight models, checked 2026-11-22 |
| [caveman.so][caveman-site] · [docs][caveman-docs] · [Caveman Code][caveman-code] · [download][caveman-dl] · [models][caveman-models] · [trim-1][caveman-trim1] | Project site and docs; Caveman Code app: platforms, not open source, plans and credit cap, stated token strategy, self-reported Terminal-Bench 4 and DeepSWE results; helper models, read 2026-11-22 |
| [last30days][last30days] | Real-time social research across 14+ platforms (75K+ stars, checked 2026-11-26) |
| [agent-native skills][builderio-skills] | Composable cross-agent meta-skills (visual plan/recap, watchdog, guardrails) |
| [coleam00/excalidraw-diagram-skill][excalidraw-skill] | Excalidraw diagram-generation skill (5,352 stars, no license file, checked 2026-11-26) |
| [cloudflare/security-audit-skill][cf-sec-audit] | Six-phase coding-agent security-audit skill (86.9K stars, read 2026-12-13, MIT) |
| [Claude-BugHunter][cbh] · [pentest-ai-agents][psa] · [communitytools][ct] | Offensive-security skill bundles for authorized testing (stars and details in the linked comparison, 2026-11-17; Claude-BugHunter re-read 2026-11-29) |
| [Cloudflare: Build your own vulnerability harness][cf-blog] | Cloudflare's own account of the harness this skill seeded |
| [cathrynlavery/diagram-design][diagram-design] | Editorial diagram-design skill for Claude Code, Codex, Copilot, Droid, Pi — 44 types by live count, README tagline says 42 (73.7K stars, MIT; `gh api` checked 2026-11-26) |
| [cursor/plugins pstack][pstack-repo] | Playbook-router skill pack (22 playbooks) for Cursor, installable in Claude Code (MIT; `gh api` 2026-11-20) |
| [wheresryan22/anatomy][anatomy] | Isometric interactive figure-generation Agent Skill, audited geometry + screenshot verification loop (29.3K stars, MIT; `gh api` checked 2026-11-26) |
| [kajisho5/ffmpeg-skill][ffmpegskill] | FFmpeg video-editing skill and MCP server (14,951 stars, MIT, v4.40.11; README, LICENSE and `gh api` read 2026-12-07) |
| [Vincentwei1021/video-shotcraft][shotcraft] · [JuneYaooo/rea-video][reavideo] · [lemomo-ai/lemo-opuscar][lemoopuscar] · [nexu-io/opengame][opengame] | Video, film-style and game-making skills (stars, licences, READMEs; `gh api` and LICENSE files read 2026-12-08) |
| [wrong-nebula/sculta][sculta] · [HKUDS/Game-Anything][gameanything] | 3D modelling engine and learning-game harness (READMEs, LICENSE files and `gh api` read 2026-12-16) |
| [TiElixir/blender-anything][blender-anything] | Video-to-Blender skill: README, LICENSE, releases, commits and `gh api` (read 2026-12-29) |
| [Leonxlnx/cinetic][cinetic] | Motion design skill: README, LICENSE, skill file, releases and `gh api` (read 2026-12-29) |
| [NVlabs/nanolize][nanolize] · [harness LIMITATIONS][nanolize-limits] | Code2Video skill and harness: README, harness README and limitations, `gh api` record (read 2026-12-26) |
| [DeadInternetStudios/100x-engineer-skill][x100] | Long-running build-and-review skill (5,572 stars, MIT; README read 2026-12-08) |
| [erkamyaman/unslop-anything][unslop-repo] | AI-looking-UI detector skill with a CI exit code (565 stars, MIT, v3.3.0; `gh api` checked 2026-11-29) |
| [UI and design skills cluster][uupm] | ui-ux-pro-max-skill, taste-skill, open-design, emilkowalski/skills, jakubkrehel/skills, hallmark, gsap-skills, reanimate, scroll-world, dimensional-drawing: licences from LICENSE files, stars and README host lists (`gh api` and README, read 2026-12-04) |
| [mattpocock/skills][mpskills] · [unclebob/ub-mode][ubmode] | Engineering-discipline skill sets (364,495 stars, read 2027-01-01, and 9,227 stars, read 2026-12-04; both MIT) |
| [scottduncanai/pid-to-knowledge-graph][pidkg-repo] | P&ID-to-knowledge-graph Claude skill (431 stars, MIT, created and last pushed 2026-11-08; `gh api` checked 2026-11-26) |
| [BBuf/AI-Infra-Auto-Driven-SKILLS][bbuf-skills] | LLM-serving performance skills and evidence rules (1,224 stars, no licence, read 2026-12-08) |
| [Klotzkette/claude-fuer-deutsches-recht][kk-recht] and the packs in Not included | Legal skill packs: README, NOTICE, LICENSE files and `gh api` stars, dates and contributors (read 2026-12-22) |

[agent-skills]: https://github.com/addyosmani/agent-skills
[gstack]: https://github.com/garrytan/gstack
[pm-skills]: https://github.com/phuryn/pm-skills
[ccbp]: https://github.com/shanraisshan/claude-code-best-practice
[claude-howto]: https://github.com/luongnv89/claude-howto
[superpowers]: https://github.com/obra/superpowers
[caveman]: https://github.com/JuliusBrussee/caveman
[caveman-api]: https://api.github.com/repos/JuliusBrussee/caveman
[caveman-license]: https://github.com/JuliusBrussee/caveman/blob/main/LICENSE
[caveman-licensing]: https://github.com/JuliusBrussee/caveman/blob/main/LICENSING.md
[caveman-v160-license]: https://github.com/JuliusBrussee/caveman/blob/v1.6.0/LICENSE
[caveman-jetbrains]: https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/
[caveman-cavewoman]: https://arxiv.org/abs/2606.24083
[caveman-releases]: https://github.com/JuliusBrussee/caveman/releases
[caveman-site]: https://caveman.so/
[caveman-docs]: https://docs.caveman.so/caveman
[caveman-code]: https://caveman.so/code
[caveman-dl]: https://caveman.so/download
[caveman-models]: https://caveman.so/models
[caveman-trim1]: https://github.com/caveman-ai/trim-1
[last30days]: https://github.com/mvanhorn/last30days-skill
[builderio-skills]: https://github.com/BuilderIO/skills
[excalidraw-skill]: https://github.com/coleam00/excalidraw-diagram-skill
[cf-sec-audit]: https://github.com/cloudflare/security-audit-skill
[cbh]: https://github.com/elementalsouls/Claude-BugHunter
[psa]: https://github.com/0xSteph/pentest-ai-agents
[ct]: https://github.com/transilienceai/communitytools
[cf-blog]: https://blog.cloudflare.com/build-your-own-vulnerability-harness
[diagram-design]: https://github.com/cathrynlavery/diagram-design
[anatomy]: https://github.com/wheresryan22/anatomy
[cc-skills-doc]: https://code.claude.com/docs/en/skills
[rubric]: ../sdlc-lcm/agent-substrate-rubric.md
[mwg-repo]: https://github.com/GoogleChrome/modern-web-guidance
[pstack-repo]: https://github.com/cursor/plugins/tree/main/pstack
[mwg-docs]: https://developer.chrome.com/docs/modern-web-guidance
[mwg-evals]: https://googlechrome.github.io/modern-web-guidance-src/
[pidkg-repo]: https://github.com/ScottDuncanAI/PID-to-Knowledge-Graph
[bbuf-skills]: https://github.com/BBuf/AI-Infra-Auto-Driven-SKILLS
[unslop-repo]: https://github.com/erkamyaman/unslop-anything
[uupm]: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
[unslop]: https://github.com/heydamir/unslop
[gamedevskills]: https://github.com/gamedev-skills/awesome-gamedev-agent-skills
[concat]: https://github.com/jub0t/Concat
[janestreetskills]: https://github.com/janestreet/agent_skills
[taste]: https://github.com/Leonxlnx/taste-skill
[od]: https://github.com/nexu-io/open-design
[ffmpegskill]: https://github.com/kajisho5/ffmpeg-skill
[shotcraft]: https://github.com/Vincentwei1021/video-shotcraft
[reavideo]: https://github.com/JuneYaooo/rea-video
[lemoopuscar]: https://github.com/lemomo-ai/lemo-opuscar
[opengame]: https://github.com/nexu-io/opengame
[sculta]: https://github.com/wrong-nebula/sculta
[blender-anything]: https://github.com/TiElixir/blender-anything
[cinetic]: https://github.com/Leonxlnx/cinetic
[nanolize]: https://github.com/NVlabs/nanolize
[nanolize-harness]: https://github.com/NVlabs/nanolize/tree/main/nano-code2video/harness
[nanolize-limits]: https://github.com/NVlabs/nanolize/blob/main/nano-code2video/harness/docs/LIMITATIONS.md
[nanolize-migration]: ../sdlc-lcm/agentic-legacy-migration-validation-analysis.md#ports-and-rewrites-checked-against-a-frozen-original-added-2026-12-14
[codegraph-section]: CC-code-tooling-landscape.md#codegraph-colbymchenry-and-spannercg
[gameanything]: https://github.com/HKUDS/Game-Anything
[x100]: https://github.com/DeadInternetStudios/100x-engineer-skill
[emil]: https://github.com/emilkowalski/skills
[krehel]: https://github.com/jakubkrehel/skills
[interfaces]: https://interfaces.dev/magazine/skills
[skillsets]: https://skill-sets.md/skills/emilkowalski/skills/emil-design-eng/
[kdense]: https://github.com/K-Dense-AI/scientific-agent-skills
[icmarch]: https://github.com/RinDig/icm-architect
[icmpaper]: https://arxiv.org/abs/2603.16021
[hallmark]: https://github.com/Nutlope/hallmark
[gsap]: https://github.com/greensock/gsap-skills
[reanimate]: https://github.com/NiazMorshed2007/reanimate
[scroll]: https://github.com/oso95/scroll-world
[dimdraw]: https://github.com/enesozturk/dimensional-drawing
[mpskills]: https://github.com/mattpocock/skills
[ubmode]: https://github.com/unclebob/ub-mode
[crapper]: https://github.com/unclebob/crapper
[dryer]: https://github.com/unclebob/dryer
[mutator]: https://github.com/unclebob/mutator
[sf-skills]: https://github.com/forcedotcom/sf-skills
[kk-recht]: https://github.com/Klotzkette/claude-fuer-deutsches-recht
[graph-libs]: ../non-cc/infrastructure/graph-databases-query-languages-landscape.md#in-memory-graph-analysis-libraries
[skillseekers]: https://github.com/yusufkaraaslan/Skill_Seekers
[geminiskills]: https://github.com/google-gemini/gemini-skills
[agencyagents]: https://github.com/msitarzewski/agency-agents
[humanizer]: https://github.com/blader/humanizer
[ccgamestudios]: https://github.com/Donchitos/Claude-Code-Game-Studios
[aaskills]: https://github.com/sickn33/agentic-awesome-skills
[wondelai]: https://github.com/wondelai/skills
