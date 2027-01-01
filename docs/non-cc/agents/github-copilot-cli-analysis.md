---
title: GitHub Copilot CLI Analysis
source: https://github.com/github/copilot-cli
purpose: Analysis of GitHub Copilot CLI as a terminal coding agent sharing the agentic harness of the Copilot coding agent, distinct from its cloud surface, plus the Copilot SDK that embeds the same engine.
created: 2026-06-11
updated: 2027-01-01
status: assess
---

**Details:** Proprietary ([custom license][copilot-cli-license], no derivatives) | **GA**: 2026-02-25 | **Version**: v1.0.125 (2026-12-11, checked 2026-12-11) | requires active Copilot subscription. Also runs on or integrates with: `cli`, `cloud`.

## What It Is

GitHub Copilot CLI is a **terminal-native coding agent** — "the power of GitHub
Copilot, in your terminal." Run `copilot` in a repo and it plans, edits files,
runs commands, reviews changes, and remembers across sessions. It is "powered by
the **same agentic harness** as GitHub's Copilot coding agent," so the two share
behavior but are **different surfaces**: this is the interactive local terminal
agent; the [Copilot coding agent][copilot-agent] is the autonomous cloud product
that opens PRs from assigned issues (covered in
[github-copilot-cloud-agent-analysis.md](github-copilot-cloud-agent-analysis.md) and under
[CI automation](../../cc-native/ci-remote/CC-github-actions-analysis.md#issue-lifecycle-automation-landscape)).

**Key distinction vs OSS peers** (Aider, Kilo Code, OpenCode): Copilot CLI is
**proprietary** and gated on a Copilot subscription, but reuses an org's existing
GitHub identity, billing, and the GitHub MCP server out of the box — the adoption
cost is access control, not a new vendor.

## How It Works

### Agentic harness and models

Default model is **`claude-sonnet-5.5`**; `/model`, `--model` or `COPILOT_MODEL` switches across providers
(Anthropic, OpenAI, Google), for example to `gpt-5.4` or `gpt-6.2-sol` ([command reference][copilot-cli-ref], read 2026-12-11). The harness plans,
executes multi-step workflows, and can **delegate to subagent processes**.

**Harness comparison (vendor-reported).** GitHub's [harness evaluation][harness-eval] of 2026-06-25 (read
2027-01-01) ran Copilot CLI against Claude Code on Claude Sonnet 4.6 and Opus 4.7, and against Codex CLI on GPT-5.4
and GPT-5.5, with the same model and task in each pair, on SWE-bench Verified, SWE-bench Pro, SkillsBench,
TerminalBench 2.0 and the internal Windows benchmark Win-Hill. GitHub's headline: task resolution on par, with
differences it puts within run-to-run variance, and lower token use "across most configurations".

- **Tokens:** per the chart's description, Copilot CLI used fewer tokens with Sonnet 4.6 and Opus 4.7 on every
  benchmark, and with GPT-5.4 and GPT-5.5 on all but SWE-bench Verified, where the chart description puts it 7% and 4% worse. The post
  gives per-benchmark figures only in chart images.
- **Conditions:** medium reasoning effort and matched context window and prompt token limits throughout; no tool
  search or MCP servers except on TerminalBench 2.0, which ran under default settings (tool search on for Claude
  Code, GitHub's MCP server for Copilot CLI) and is the post's example of run-to-run variance. Benchmarks under 100
  tasks report the best of five runs.

The post compares harnesses, not Copilot against raw model API calls, and its models are older than the default
above.

### Built-in agents

Six specialized agents cover distinct workflows: **Explore** (codebase analysis
without growing primary context), **Task** (run tests/builds), **General
purpose** (full toolset), **Code review** (low-false-positive change assessment),
**Research** (deep cross-source investigation), **Rubber duck** (feedback).
Select via `/agent` or `--agent=<name>`.

### Extensibility (MCP, custom agents, instructions)

| Surface | Location |
|---|---|
| Model Context Protocol (MCP) servers | GitHub MCP server preconfigured; add via `/mcp add` → `mcp-config.json` |
| Custom agents | Markdown profiles at `~/.copilot/agents`, `.github/agents`, `.github-private/agents` |
| Instructions | `.github/copilot-instructions.md`, `.github/instructions/**/*.instructions.md`, `AGENTS.md`, `CLAUDE.md` (also `.claude/CLAUDE.md`), `GEMINI.md`, plus `$HOME/.copilot/` and `COPILOT_CUSTOM_INSTRUCTIONS_DIRS` ([custom instructions][copilot-cli-instructions]) |
| Settings | `settings.json` in `~/.copilot` (override path via `COPILOT_HOME`) |
| LSP | `~/.copilot/lsp-config.json` (user) or `.github/lsp.json` (repo) |
| Agent Client Protocol (ACP) server | `copilot --acp`, over stdio by default or TCP with `--port`; public preview, "subject to change" ([ACP server][copilot-acp], read 2026-12-23) |

**Updated 2026-10-24:** the CLI now reads `AGENTS.md`, `CLAUDE.md` and `GEMINI.md` alongside
`copilot-instructions.md` ([custom instructions][copilot-cli-instructions]), so the earlier
portability gap against the AGENTS.md convergence
([multi-agent-onboarding-outlook.md](../../sdlc-lcm/multi-agent-onboarding-outlook.md)) is closed.

### Permissions, sandboxing, autonomy

Default model is **preview-every-action**: approve once, approve session-wide, or
reject with alternate instructions. Escalating autonomy via plan mode and
autopilot mode (cycle with Shift+Tab), `--allow-all` / `--yolo` to bypass
prompts, and `/sandbox enable` for local or cloud sandboxing. `--cloud` delegates
the run to the cloud coding-agent backend.

### Sessions, memory, auth

`/resume` (or `--resume` / `--continue`) restores sessions with automatic context
compression and **cross-session repository memory**; `/usage`, `/context`,
`/compact` manage the window. Auth via `/login` or a fine-grained PAT with the
**Copilot Requests** permission set through `GH_TOKEN` / `GITHUB_TOKEN`. Usage is
billed in GitHub AI Credits — `/usage` shows "The amount of GitHub AI Credits used in the current
session" ([using the CLI][copilot-cli-use]); "premium requests" no longer appear on the CLI or
billing pages checked 2026-10-24; a [legacy request-based billing page][copilot-legacy-requests] still lists one premium request per CLI prompt (checked 2026-11-15).

### Install and invoke

`curl -fsSL https://gh.io/copilot-install | bash` · `brew install copilot-cli` ·
`winget install GitHub.Copilot` · `npm install -g @github/copilot`. Then run
`copilot` (Linux/macOS/Windows).

Copilot Fusion (model routing across surfaces, GA per the changelog, read 2026-12-12) is covered in
[github-copilot-cloud-agent-analysis.md § Copilot Fusion](github-copilot-cloud-agent-analysis.md#copilot-fusion).

## Copilot SDK (embed the CLI's agent engine)

The [Copilot SDK repository][copilot-sdk] (MIT, "Multi-platform SDK for integrating GitHub Copilot
Agent into apps and services"; created 2026-01-14, formerly under the `github` organisation, now
`microsoft/copilot-sdk`) exposes "the same engine behind Copilot CLI" as a library. It sits in this
doc because it is the programmable form of the harness described above (re-read 2026-11-20 at the
README and `gh api`).

- **Rename in progress.** The README banner says the GitHub Copilot SDK "is becoming Microsoft
  Copilot SDK", the interface to the Microsoft Copilot harness, with package names that may still
  say GitHub during the transition; the harness naming is tracked in
  [microsoft-365-copilot-agents-analysis.md](microsoft-365-copilot-agents-analysis.md#three-things-called-harness).
- **Languages:** Python, TypeScript, Go, .NET, Java and Rust. The runtime is a native component
  driven over JSON-RPC, loaded in-process by default, with spawned-process and standalone-server
  modes for isolation; the README says in-process hosting gives no crash isolation or sandbox.
- **Auth and licence:** a GitHub Copilot subscription is required, including the free tier, unless
  you bring your own key (BYOK) from a supported model provider, where no GitHub authentication is
  needed. BYOK is key-based only; the README says Entra ID, managed identities and third-party
  identity providers are not supported there. Usage counts against the same allowance as the CLI.
  Non-BYOK auth paths: a signed-in CLI user, an OAuth GitHub App token, or
  `COPILOT_GITHUB_TOKEN` / `GH_TOKEN` / `GITHUB_TOKEN`.
- **Tools by default:** the CLI's first-party tools are exposed, similar to `--allow-all`; the
  application's permission handler decides each call, so an embedding app owns the approval policy.
- **Status (2026-12-04):** latest stable release v2.0.7 (2026-12-03); v2.0.8 preview
  pre-releases followed; repository pushed 2026-12-04 (`gh api`, read 2026-12-04). The README states "The Microsoft Copilot SDK is
  generally available and follows semantic versioning" ([README][copilot-sdk]).
- **2.0 (v2.0.0, 2026-11-17; read 2026-12-04).** Announced at Ignite in Microsoft's
  [Copilot SDK 2.0 post][copilot-sdk-2]. Per that post: the runtime core was rewritten in Rust and runs
  in-process by default (not a sandbox, no crash isolation; a child process is opt-in); one runtime can
  host many sessions, each with its own state, credentials, tools, files and history; each session runs
  as the requesting user, so model and tool calls are attributed to that user; `mode: "empty"` starts a
  session with no shell, file system or default tools, and the host adds back only chosen tools; a
  session journal plus `sessionFs` make sessions durable and resumable from any instance. Breaking
  changes: renamed packages, grouped options and a now-required explicit client mode.
  **Vendor benchmark (not independently reproduced; the post does not say who ran it or on what
  hardware):** one client, session and turn from 5.25 s on the TypeScript CLI to 55.3 ms with the
  in-process Rust core; 10 clients in 126 MB instead of 1,383 MB; 7.55 to 120 sessions per second.
- **Licence scope:** the repository is MIT, but the README does not say whether the MIT licence
  also covers the native runtime the SDK loads (it describes a separate runtime component), so
  whether the CLI engine itself is open for reuse is unclear. Check the runtime package's own
  licence before relying on it.
- Skill Recorder's GitHub description cites a "Copilot SDK"; see
  [skill-recorder-analysis.md](skill-recorder-analysis.md).

### Changelog additions, December 2026

All read 2026-12-14 from GitHub's changelog.

- **Decision models (2026-12-12, public preview).** Fast structured yes-no, multiple-choice and scoring
  calls that return a probability per answer in one pass, for routing and classification without a full
  chat turn. In the SDK, `decisions.ask` takes up to 32 questions over shared context; headlessly,
  `copilot -p --decision` reads context from standard input and prints text or JSONL. They are
  available on all Copilot plans for programmatic use and do not appear in interactive model pickers
  ([changelog][cl-decision]). The models it names, `gpt-6-luna-decisions` and `microsoft-decision-1-1`,
  are covered with the pattern itself in
  [system-1-decision-models-landscape.md](../reference/system-1-decision-models-landscape.md).
- **Programmatic tool calling (2026-12-10, public preview, off by default).** The model writes a short
  JavaScript program that Copilot runs through a `run_program` tool to chain dependent calls, loop and
  filter large outputs, so fewer model round trips happen. Programs run in a restricted local
  environment, and each tool call still goes through the normal permission prompts, hooks and sandbox
  settings. Listed minimum versions: CLI 1.0.123, app 1.7.0, VS Code 1.150.0, SDK 2.0.11. GitHub states
  the benefits (speed, less context noise, lower token spend) as expectations, not measurements
  ([changelog][cl-ptc]). Benchmarks of the technique are in
  [programmatic-tool-calling-analysis.md](../protocols/programmatic-tool-calling-analysis.md).
- **Server-to-server authentication, GA (2026-12-03).** Services and agents built on the SDK can use
  short-lived GitHub App installation tokens on behalf of an organization instead of a signed-in
  user's credentials; usage is attributed and billed to the organization where the app is installed,
  and existing model policies and budgets apply ([changelog][cl-s2s]).

## Adoption Decision

| Dimension | Assessment |
|---|---|
| **Use case** | Terminal coding agent; peer to Codex CLI / Gemini CLI / Claude Code (Gemini CLI: [status 2026-11-18](../coding-agents/gemini-cli-analysis.md), no longer served for free, AI Pro, AI Ultra users) |
| **Model flexibility** | Multi-provider via `/model` (default `claude-sonnet-5.5`) |
| **Extensibility** | MCP (GitHub server default), custom agents, plugins, LSP |
| **Permission model** | Preview-every-action → plan/autopilot → `--yolo`; local/cloud sandbox |
| **Maturity** | GA 2026-02-25, actively released (v1.0.125, checked 2026-12-11) |
| **License** | **Proprietary** (CLI) — no modification, no standalone redistribution; the SDK repository is MIT, runtime licence unclear ([SDK section](#copilot-sdk-embed-the-clis-agent-engine)) |
| **Cost** | Copilot Pro / Pro+ / Business / Enterprise; usage billed in GitHub AI Credits. The SDK also works on the Copilot free tier (limited usage) per its README, or with your own model key |

**Strengths**: Same agentic harness as the Copilot coding agent — consistent
behavior across CLI and cloud. Reuses existing GitHub auth, billing, and MCP
server (lowest onboarding friction for orgs already on Copilot). Strong
permission/sandbox model. Multi-provider model choice.

**Risks**: **Proprietary CLI license** — cannot fork or self-host the CLI (unlike
Aider/Kilo/OpenCode); embedding goes through the MIT-licensed SDK, whose runtime licence is unclear. Subscription + AI-credit allowance.
Business/Enterprise use requires admin enablement. PAT auth keys
off `GH_TOKEN`/`GITHUB_TOKEN` — watch for env-var shadowing in CI.

## Action Items

- **Evaluate** as the terminal agent for teams already holding Copilot
  Business/Enterprise — no new vendor, reuses GitHub identity and billing.
- **Disambiguate** in any agent comparison: CLI (local, interactive) vs coding
  agent (cloud, issue→PR) — same harness, different surface.
- **Reuse an existing `AGENTS.md`** in multi-agent repos — the CLI reads it, so a separate
  `copilot-instructions.md` is optional ([multi-agent-onboarding-outlook.md](../../sdlc-lcm/multi-agent-onboarding-outlook.md)).
- **Flag the license** when comparing against OSS peers — adoption is reversible
  only at the subscription level, not the code level.

## Goal Loop

Checked 2026-10-22 against the vendor's own docs; compared across agents in
[goal-loops-landscape.md](../coding-agents/goal-loops-landscape.md).

The CLI lists `/goal [OBJECTIVE]` in the same row as `/autopilot [OBJECTIVE]`; "Without an objective,
autopilot infers intent from context", and `--max-ai-credits N` caps spend
([command reference][goal-copilot-cmds]). The page doesn't say who judges completion. An `agentStop`
hook "can block and force continuation"; "After 8 consecutive block continuations, the CLI overrides
the hook and ends the turn anyway" ([hooks][goal-copilot-hooks]).

## Cross-References

- [github-copilot-cloud-agent-analysis.md](github-copilot-cloud-agent-analysis.md) — the cloud agent, automations, MCP config, instructions and code review
- [CC-github-actions-analysis.md](../../cc-native/ci-remote/CC-github-actions-analysis.md#issue-lifecycle-automation-landscape) — the Copilot **coding agent** (cloud) it shares a harness with
- [multi-agent-onboarding-outlook.md](../../sdlc-lcm/multi-agent-onboarding-outlook.md) — the AGENTS.md/GEMINI.md convergence + per-agent config-file comparison
- [CC-community-tooling-landscape.md](../../cc-community/CC-community-tooling-landscape.md) — multi-agent tooling (CC Switch, CodeBurn) that targets Copilot; `~/.copilot` session data
- [CC-agentic-harness-patterns-analysis.md § Cross-Harness Matrix](../../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#cross-harness-matrix-checked-2026-11-15) — sandbox, permissions, hooks, skills, subagents and MCP side by side with the other harnesses

## Sources

| Source | Content |
|---|---|
| [github/copilot-cli repo][copilot-cli-repo] | Install, models, MCP, permission model, license |
| [Copilot CLI docs][copilot-cli-docs] | Agents, slash commands, config files, sandboxing, auth |
| [Copilot CLI overview][copilot-cli-overview] | Capabilities, autopilot, LSP, quota |
| [GA changelog 2026-02-25][copilot-cli-ga] | GA date, eligible plans, headline features |
| [Copilot CLI custom instructions][copilot-cli-instructions] | Instruction files incl. AGENTS.md / CLAUDE.md / GEMINI.md (checked 2026-10-24) |
| [Using Copilot CLI][copilot-cli-use] | AI Credits in `/usage` (checked 2026-10-24) |
| [ACP server reference][copilot-acp] | `--acp`, stdio and TCP transports, preview status (read 2026-12-23) |
| [Harness evaluation post][harness-eval] | Vendor comparison with Claude Code and Codex CLI (2026-06-25, read 2027-01-01) |
| [microsoft/copilot-sdk][copilot-sdk] | README, MIT licence, languages, auth and BYOK, rename notice, releases (2026-11-20; releases re-read 2026-12-04) |
| [Changelog: decision models][cl-decision], [programmatic tool calling][cl-ptc], [server-to-server auth GA][cl-s2s] | December 2026 additions (read 2026-12-14) |
| [Copilot SDK 2.0 post][copilot-sdk-2] | v2.0 architecture changes, breaking changes, vendor benchmark (2026-11-17, read 2026-12-04) |

[copilot-cli-repo]: https://github.com/github/copilot-cli
[copilot-cli-ref]: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference
[copilot-sdk]: https://github.com/microsoft/copilot-sdk
[harness-eval]: https://blog.github.com/ai-and-ml/github-copilot/evaluating-performance-and-efficiency-of-the-github-copilot-agentic-harness-across-models-and-tasks/
[cl-decision]: https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/
[cl-ptc]: https://github.blog/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/
[cl-s2s]: https://github.blog/changelog/2026-12-03-github-copilot-server-to-server-authentication-is-now-generally-available/
[copilot-sdk-2]: https://commandline.microsoft.com/microsoft-copilot-sdk-2-0-github/
[copilot-cli-license]: https://github.com/github/copilot-cli/blob/main/LICENSE.md
[copilot-cli-docs]: https://docs.github.com/en/copilot/how-tos/copilot-cli
[copilot-cli-overview]: https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/overview
[copilot-cli-ga]: https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/
[copilot-agent]: https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent
[copilot-cli-instructions]: https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions
[copilot-cli-use]: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli
[copilot-acp]: https://docs.github.com/en/copilot/reference/copilot-cli-reference/acp-server
[goal-copilot-cmds]: https://docs.github.com/en/copilot/reference/cli-command-reference
[goal-copilot-hooks]: https://docs.github.com/en/copilot/reference/hooks-configuration
[copilot-legacy-requests]: https://docs.github.com/en/copilot/reference/copilot-billing/request-based-billing-legacy/copilot-requests
