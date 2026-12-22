---
title: Google Antigravity Analysis
source: https://antigravity.google/
purpose: Analysis of Google Antigravity as an agent-first IDE and agentic development platform announced at Google I/O 2026.
created: 2026-06-16
updated: 2026-12-22
status: assess
---

## What It Is

Google Antigravity is an agentic development platform comprising a desktop IDE, CLI (`agy`), and SDK, with no published licence for the CLI (observed 2026-11-18). Announced at [Google I/O 2026][io-2026-blog], it positions itself as an "agent-first" environment built for multi-agent orchestration rather than single-turn AI code completion. It launched in public preview on 2025-11-18 (version 1.11.2, unverified). Per [Wikipedia][wiki] (third-party, checked 2026-11-26) the stable releases are Antigravity 2.0 at 2.31.0 (2026-11-09) and the IDE at 2.6.0 (2026-10-26); the install docs reference desktop v2.30.0+.

Antigravity is described as a heavily modified fork of Visual Studio Code, though some sources debate whether it derives from Windsurf. It replaces Google's open-source [Gemini CLI][gemini-cli-fossforce], which was sunset for non-enterprise users on 2026-06-18.

## How It Works

The platform centres on two views inside the desktop app:

- **Editor View** — standard IDE layout with an integrated agent sidebar
- **Manager View** — orchestrates multiple agents in parallel across workspaces; up to 5 parallel agents on the free tier (access date: 2026-06-16, per [Stackpick pricing][stackpick])

Key capabilities (sourced from [Google Codelabs][codelabs-getting-started] and [I/O blog][io-2026-blog], 2026-06-16):

- **Multi-agent orchestration** — dynamic subagents for parallelised workflows, scheduled background tasks
- **Artifact system** — agents emit verifiable deliverables (implementation plans, task lists, browser recordings) before executing; human review gate before action
- **Browser Subagent** — spins up a real Chrome instance, clicks UI elements, takes screenshots, and self-debugs visual failures
- **MCP integration** — local and remote Model Context Protocol (MCP) servers ground agents in external data systems
- **Skills system** — contextual knowledge packages loaded on demand via markdown + optional Python/Bash scripts
- **Model support** — primarily Gemini 3.1 Pro and Gemini 3.5 Flash; also supports Claude Sonnet 4.6, Claude Opus 4.6, and GPT-OSS-120B (per [Wikipedia][wiki], 2026-06-16; unverified). Wikipedia (2026-11-26) now lists Claude Opus and Sonnet 4.6 and 5.5, with 5.5 for paid Pro and Ultra subscribers and Wikipedia stated Claude 4.6 would be removed on 2026-11-02 (current status unverified); the Gemini model names are unverified

The CLI (`agy`) provides a lightweight terminal interface for instant agent creation. The SDK exposes the same agent harness programmatically. An enterprise tier ("Antigravity in Gemini Enterprise Agent Platform") integrates with Google Cloud.

Platform support: 64-bit Windows 10+, macOS Monterey 12+, 64-bit Linux with glibc 2.28+.

## Antigravity CLI (`agy`): first-party docs, checked 2026-11-18

Facts below are from Antigravity's own docs unless marked. Gemini CLI's status and tier
reconciliation: [gemini-cli-analysis.md](gemini-cli-analysis.md).

| Aspect | Documented | Source |
|---|---|---|
| Replaces Gemini CLI | Announced 2026-05-19; written in Go; shares architecture with the 2.0 desktop app; keeps skills, hooks, subagents, extensions (now plugins) | [maintainer post][gcli-discussion] |
| Licence | Not stated in the docs read. The public repo [google-antigravity/antigravity-cli][agy-repo] holds README, CHANGELOG and examples; API reports no licence and no source (2026-11-18). Our inference: treat as proprietary until Google states a licence | [install docs][agy-install] (no licence text on the page), repo |
| Install | Quickstart: `curl` install script (macOS/Linux) or PowerShell script (Windows); binary `agy`, verify with `agy --version` | [getting started][agy-start] |
| Auth | Personal Google account via browser OAuth (keyring-cached; paste-code flow over SSH); Gemini API key (needs `"modelProvider": "gemini"` in the CLI `settings.json`; `GEMINI_API_KEY` alone has no effect); Application Default Credentials; Google Cloud project for Enterprise. Workspace accounts are not covered by Antigravity plans | [install docs][agy-install] |
| Resume | `/resume` picker, `agy -c` (latest conversation in the workspace), `agy --conversation <id>`; per-workspace cache under `~/.gemini/antigravity-cli/` | [resume][agy-resume] |
| Sandbox | OS-level terminal sandbox (Linux namespaces, macOS Seatbelt, Windows AppContainer); CLI default `enableTerminalSandbox` is off, `--sandbox` or `--mode=auto` turns it on; default permission mode is request-review | [sandbox][agy-sandbox] |
| Headless | `agy -p`; `--output-format text/json/stream-json`, `--json-schema`, `-c`/`--conversation`; unauthenticated headless runs exit with an error, so sign in once interactively or use an API key | [headless][agy-headless] |
| Migration | Context files `GEMINI.md`/`AGENTS.md` keep working; workspace skills move to `.agents/skills/`; MCP config moves to `mcp_config.json`; `agy plugin import gemini` converts extensions | [migration][agy-migration] |

Not verified: free-tier quota amounts (the install docs list Free, Pro and Ultra plans without
numbers) and any end date for Code Assist Standard/Enterprise Gemini CLI access.

## Remote agents, Automations, `/swarm`, `/learn` and Gemini 4 Neon (first-party docs, read 2026-12-13; remote agents, `/swarm` and changelog re-read 2026-12-22)

Documented at antigravity.google; the pages carry no dates except the blog post. Browser subagent: see [How It Works](#how-it-works).

| Feature | Documented | Source |
|---|---|---|
| Remote agents | Sessions and tools run in a Google-managed cloud environment, so tasks keep running after the browser is closed or the laptop sleeps. The page's availability table, re-read 2026-12-22, now lists personal accounts on Free, Google AI Plus, Google AI Pro and Google AI Ultra, and work accounts on Gemini Team plans or Google Workspace pay-as-you-go where an admin enables hosted remote agents; standalone Gemini Team free trials and Gemini Enterprise are not supported (the 2026-12-13 read of this page said Pro and Ultra personal accounts only, so the docs changed). The [changelog][ag-changelog] says the app finished rolling out remote agents on 2026-11-09. A built-in cloud browser agent opens pages, interacts with running apps and checks visual changes | [remote agents][ag-remote] |
| `/swarm` | In a remote conversation, splits a task across parallel agents that work on a shared message board in the cloud environment. Plans: the [`/swarm` page][ag-swarm] (read 2026-12-22) says it "is available on all plans" in the Antigravity app and CLI, with a note for business and enterprise accounts; the plan requirement under the remote-agents page's "Automations and Swarm" heading is worded for Automations (next row). The [changelog][ag-changelog] says app v2.33.0 (2026-11-17) opened `/swarm` to business and enterprise accounts. Earlier claims of Ultra only, or Pro and Ultra, no longer match the docs. The Neon post shows `/swarm` scaffolding a browser-run two-player game | [remote agents][ag-remote], [`/swarm`][ag-swarm], [Neon post][ag-neon] |
| Automations | Recurring prompts on a schedule, run remotely while the local machine is off; plans per the docs (read 2026-12-22): Google AI Pro, Google AI Ultra, eligible Gemini Team or Workspace pay-as-you-go, and not Free, Google AI Plus or standalone Gemini Team free trials; managed in the Automations area, or run `/automation` and the agent proposes the schedule and prompt | [remote agents][ag-remote] (listed under the same "Automations and Swarm" heading) |
| `/learn` | Captures a lesson from a session (a correction, a repeated constraint, a working setup) as a rule or skill. Writes a `learning_proposal.md` artifact first and edits files only after explicit approval. Workspace scope: `.agents/skills/<name>/` for skills; global scope: `~/.gemini/config/skills/<name>/` | [learn][ag-learn] |
| Gemini 4 Neon | Posted 2026-11-18: sits between Gemini 4 Carbon (deep, long-horizon work) and Gemini 4 Hydrogen (fast everyday execution), with four thinking levels from Low to Extra High. For paid Google AI Pro and Ultra subscribers (enterprises via Gemini for business), in the desktop app, the CLI and IDE extensions | [Neon post][ag-neon] |
| Orchestrator (Neon) | A mode within one session: Neon plans and handles architecture and hard reasoning, Hydrogen executes routine edits, package updates and test runs, and hands the task back to Neon if it gets stuck. A two-model planner/executor pair, not a general model router | [Neon post][ag-neon] |

The Gemini model names in [How It Works](#how-it-works) predate Neon and were not rechecked. The I/O blog already lists scheduled background tasks; Automations are the documented remote form. `/goal` is covered in [Goal Loop](#goal-loop).

**Gemini Spark (consumer, announced 2026-05-19).** Google's I/O post describes Gemini Spark as a 24/7 cloud-hosted personal agent in the Gemini app that runs on Gemini 3.5 and the Antigravity harness ([Gemini app post][gemini-spark-blog]; read 2026-12-16). It is a consumer product; whether it is also offered to developers or on Google Cloud, and its later rollout, were not checked. Concept: one agent harness shared by a coding tool and a personal assistant. Trajectory: the harness behind the coding tool now also runs a consumer assistant; beyond that, unknown.

## Adoption Decision

**Assess** — Antigravity was in public preview at the last first-party check, and pricing finalisation is unverified. The multi-agent orchestration, artifact-first workflow, and Browser Subagent are meaningfully differentiated from single-agent IDEs. However, several factors warrant caution:

- **Preview status** — preview label and paid-tier finalisation unverified against a first-party page; third-party sources list stable 2.x releases (checked 2026-11-26)
- **No published source or licence** (observed 2026-11-18) — replaces the open-source Gemini CLI; extensions continue as plugins (`agy plugin import gemini`)
- **Vendor lock-in** — deepest value requires Google AI Studio, Firebase, and Gemini ecosystem; cross-provider model support (Claude, GPT-OSS) partially mitigates this
- **Pricing trajectory** — what FOSS Force calls a bait-and-switch, from open-source Gemini CLI to proprietary Antigravity, combined with opaque credit structures, signals pricing risk (per [FOSS Force][fossforce])

For teams already invested in the Google Cloud/Firebase stack and comfortable with Gemini models, this warrants hands-on evaluation. For teams prioritising open tooling or multi-cloud neutrality, wait for stable pricing (status unverified).

## Action Items

- [ ] Re-evaluate once GA status is confirmed (track [antigravity.google][antigravity])
- [ ] Benchmark Browser Subagent against Playwright-based agents for UI verification workflows
- [ ] Assess Antigravity SDK against the existing agent harness if MCP integration is a priority
- [ ] Monitor pricing finalisation — free tier rate limits refresh every ~5 hours; paid tiers under active change (access date: 2026-06-16)
- [ ] Compare with [GitHub Copilot CLI](../agents/github-copilot-cli-analysis.md) for terminal-centric agentic workflows

## Goal Loop

Checked 2026-10-22 against the vendor's own docs; compared across agents in
[goal-loops-landscape.md](goal-loops-landscape.md).

Antigravity has `/goal`: "The goal ends only when the agent declares it complete or when you ask the agent to stop", and "there's no
iteration cap"; "Only one goal is active at a time in a conversation" ([goal command][goal-ag-goal]).
With no cap, set your own bound. A `Stop` hook can return `decision: "continue"` to re-enter the
execution loop ([hooks][goal-ag-hooks]).

## Community add-on: agy-fast (read 2026-12-08)

[INK-Q/agy-fast][agyfast] is a local MCP plugin for Antigravity that batches searches, edits and checks into fewer tool calls and, through a `SessionStart` hook, injects a small workspace snapshot (git state, directory tree) at the start of a session; other MCP hosts such as Codex and Claude Code can mount the same server. Its README reports 33.7% fewer LLM turns per 10 actions and 31.5% less estimated billable quota, measured on the project's own sanitized transcripts over 10 days: 14 baseline main sessions (5,771 turns) against 7 agy-fast sessions (901 turns). That is a self-measured benefit on a small sample. Install runs a script piped from the repo into the shell, and a detached updater checks for releases every 4 hours (notify-only by default; an opt-in auto mode verifies checksums before replacing files) (README read 2026-12-08). Repo facts (`gh api` 2026-12-08): 4,874 stars, MIT (LICENSE), v0.3.5 (2026-12-08), created 2026-11-19, 29 contributors; no named users in the README.

## Sources

| Source | Content |
|---|---|
| [Gemini app post (Spark)][gemini-spark-blog] | Spark announcement, runs on the Antigravity harness (read 2026-12-16) |
| [Google I/O 2026 developer highlights][io-2026-blog] | Official announcement, feature list, SDK and CLI details |
| [Google Codelabs — Getting Started with Antigravity][codelabs-getting-started] | Platform architecture, MCP, skills, permissions model |
| [Wikipedia — Google Antigravity][wiki] | Version history, license, platform support, model support |
| [Stackpick — Antigravity Pricing][stackpick] | Free tier details, parallel agent limits, paid tier ranges |
| [INK-Q/agy-fast][agyfast] | Community MCP plugin: README benchmark, install and updater (read 2026-12-08) |
| [FOSS Force — Gemini CLI sunset][fossforce] | Open-source context, Gemini CLI deprecation, proprietary concerns |
| [GitHub Discussion #27274][gcli-discussion] | Maintainer announcement of the Gemini CLI replacement (2026-05-19) |
| [Antigravity CLI docs][agy-start] | Install, auth, resume, sandbox, headless, migration (2026-11-18) |
| [Remote agents][ag-remote], [`/learn`][ag-learn], [Gemini 4 Neon post][ag-neon] | `/swarm`, Automations, remote and cloud browser agents, `/learn`, Neon and Orchestrator (read 2026-12-13; remote agents re-read 2026-12-22) |
| [`/swarm` page][ag-swarm] | `/swarm` plan availability (read 2026-12-22) |
| [Antigravity changelog][ag-changelog] | Remote-agent rollout dates and `/swarm` business and enterprise opening (read 2026-12-22) |
| [antigravity.google][antigravity] | Official product page (minimal content; JavaScript-rendered, 2026-06-16) |

[gemini-spark-blog]: https://blog.google/innovation-and-ai/products/gemini-app/next-evolution-gemini-app/
[io-2026-blog]: https://blog.google/innovation-and-ai/technology/developers-tools/google-io-2026-developer-highlights/
[codelabs-getting-started]: https://codelabs.developers.google.com/getting-started-google-antigravity
[wiki]: https://en.wikipedia.org/wiki/Google_Antigravity
[stackpick]: https://stackpick.net/pricing/google-antigravity/
[fossforce]: https://fossforce.com/2026/05/gemini-clis-short-life-and-googles-antigravity-bait-and-switch/
[antigravity]: https://antigravity.google/
[gemini-cli-fossforce]: https://fossforce.com/2026/05/gemini-clis-short-life-and-googles-antigravity-bait-and-switch/
[gcli-discussion]: https://github.com/google-gemini/gemini-cli/discussions/27274
[agy-repo]: https://github.com/google-antigravity/antigravity-cli
[agy-start]: https://antigravity.google/docs/getting-started
[agy-install]: https://antigravity.google/docs/install?tab=cli
[agy-resume]: https://antigravity.google/docs/cli/commands/resume/
[agy-sandbox]: https://antigravity.google/docs/sandbox/
[agy-headless]: https://antigravity.google/docs/cli/headless/
[agy-migration]: https://antigravity.google/docs/cli/gcli-migration/
[goal-ag-goal]: https://antigravity.google/docs/commands/goal/
[goal-ag-hooks]: https://antigravity.google/docs/hooks
[agyfast]: https://github.com/INK-Q/agy-fast
[ag-remote]: https://antigravity.google/docs/remote-agents/
[ag-changelog]: https://antigravity.google/changelog
[ag-learn]: https://antigravity.google/docs/commands/learn/
[ag-swarm]: https://antigravity.google/docs/swarm/
[ag-neon]: https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/
