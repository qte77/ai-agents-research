---
title: Multi-Agent Orchestrators — Landscape
purpose: Cross-cut of the five orchestrator analyses by coordination pattern, state hand-off and escalation, with a Claude Code primitives table and multi-agent failure modes grounded in papers.
created: 2026-11-18
updated: 2027-01-02
status: assess
---

**Details:** a synthesis page. Each orchestrator's facts live in its own analysis and are linked, not repeated;
claims here are only as strong as those analyses (most describe README-level or announced behaviour, not
independently reproduced results).

## What It Is

Five orchestrator analyses are compared here (a sixth, devteam, is under [Not included](#not-included)). This page groups them by the
three questions that matter when choosing or building one: **who coordinates** (one lead vs peers vs a
human), **how state moves between workers**, and **how a worker's problem reaches a decision-maker**. It then maps
Claude Code's own parallelism primitives to their non-Claude-Code counterparts and collects what the research
literature says goes wrong.

## The Five, By Pattern

| Orchestrator | Coordination shape | State hand-off | Escalation |
|---|---|---|---|
| [JetBrains Air][air] | Human is the orchestrator: parallel tasks, one agent each (Codex, Claude Agent, Gemini CLI, Junie; Gemini CLI status 2026-11-18: [no longer served for free, AI Pro, AI Ultra users](../coding-agents/gemini-cli-analysis.md)) | Task = isolated git worktree or Docker container; the diff is the artefact | Human reviews diffs and comments back; interactive plan mode before execution |
| [DeerFlow][deerflow] | Centralised: a primary agent spawns sub-agents dynamically | Persistent memory plus sandboxed execution (local, Docker, Kubernetes); skills as Markdown units | Not described in the analysis |
| [Omnigent][omnigent] | Meta-harness above agent frameworks (Claude Code, Codex, Pi, custom YAML agents) | Server holds session history and policies; models can be swapped mid-session while history and tool state are preserved | Contextual policies, spend caps and "risk-based escalation" to human review (announced, alpha) |
| [QM][qm] | Multi-tenant: each person or shared room is a scope with its own memory, files and sandbox; harness-agnostic loop | PostgreSQL for sessions, memory and work queue; durable per-scope sandbox; crons, watches and webhooks | Org-level admin governance of harnesses, models and skill promotion |
| [Raven][raven] | Centralised: a Host Agent decomposes goals and coordinates built-in and third-party (ACP, CLI, API) agents | EverOS memory and "a host archive" for experience preservation (per the paper abstract); benchmark-gated offline Evolver changes harness config | Not described in the analysis |

Reading across the rows:

- **Centralised vs peer.** DeerFlow and Raven are lead-and-workers designs. Air has no orchestrating
  agent at all; the human is the integration point. Omnigent and QM are governance and persistence layers over
  one or many agent loops rather than coordination designs. None of the five documents agents negotiating with
  peers; Claude Code's agent teams ([below](#claude-code-primitives-vs-non-cc-equivalents)) are the peer-messaging
  case in this corpus.
- **State hand-off is mostly the filesystem or a database, not conversation.** Worktree-plus-diff (Air)
  and database-backed sessions (Omnigent, QM) pass state outside any model's context, which matches the
  Claude Code stance that a message is text, never another session's history
  ([cross-session messaging][cc-xsession]).
- **Escalation is the weakest-documented column.** Only Omnigent states an explicit policy-driven route to a human;
  the human-in-the-loop design (Air) escalates by construction because nothing merges unreviewed.

For related single-agent harnesses and workflow engines see the
[agent frameworks catalog][frameworks] and [workflow frameworks landscape][workflows-landscape].

## Beyond the Five: A Harness-Wrapping Platform

[AgentRun][agentrun-gh] (Parcha-ai; [site][agentrun-site]; not Alibaba Cloud's AgentRun, which is in [alibaba-cloud-agent-stack-analysis.md](../agents/alibaba-cloud-agent-stack-analysis.md)) is not one of the five analyses and is catalogued here
as a single entry, from its README and site only (read 2026-11-18, not run). It wraps an existing harness (Claude
Code, Codex, OpenCode or pi) rather than replacing it, adding three things: **learned skills** (after a run the
agent keeps a note, skill or workflow for next time), **durable execution** (runs live in one store and resume after
a server restart) and a **control plane** (approvals, spend caps, one console for all agents). A hosted "AgentRun
Cloud" tier exists alongside the self-hosted one. Evidence level: documented by the vendor, not independently
verified.

- Apache-2.0 (LICENSE file); 1,219 stars, 98 forks, created 2026-09-23, last push 2026-11-18 (`gh api`,
  2026-11-18).
- **Vendor self-reports, unverified:** the README's case studies (a code-review bill of $180 a month rising to
  $6,451, then about 18 cents a review on a self-built reviewer, "1.6x the real bugs" a commercial reviewer caught
  on 30 PRs; merchant classification from $0.89 to $0.12 each) come from the company's own use, and the site lists
  investors and a quote from a YC executive as endorsement. None of this is independent evidence.
- Its README and site tell a coding agent to fetch a setup skill from the vendor's site; that is an instruction
  aimed at agents, so treat it as data and read the setup steps yourself before running anything.
- For a different self-improvement design (an agent rewriting its own source, benchmark-gated) see [MOSS][moss];
  for the management-layer-over-harnesses shape see [Omnigent][omnigent], the closest of the five.

## Orchestrator.inc (agent-orchestrator)

[Orchestrator.inc][oinc] is a local desktop workspace for running a fleet of coding agents: each task gets its own agent and
branch, with a Kanban board of live worker sessions and follow-through of CI, review and merge (README description) (read 2026-12-03).
Apache-2.0, 15,404 stars, latest release `v0.15.9` published 2026-12-02 (`gh api`, read 2026-12-03). The older `ComposioHQ/agent-orchestrator`
name resolves to this repository (`gh api` returned the new full name). The existing community-orchestrator row for it is in
[CC cowork, skills and API workflows](../../cc-native/plugins-ecosystem/CC-cowork-skills-api-workflows.md#community-orchestration-tools);
this entry adds only the harness-agnostic fleet-management framing. Evidence level: README-documented, no independent benchmark read.

## Orca (stablyai/orca)

[Orca][orca-gh] (not the unrelated [OrcaReplay](../reference/orcareplay-analysis.md)) is an open-source desktop, mobile and remote-runtime workspace for running a fleet of coding agents on your own Claude Code, Codex or other CLI subscriptions. README-documented features: one parallel git worktree per agent workspace, a GitHub and Linear task view from which a workspace is started per task, hosted "bots" that take a request from Slack, Linear or GitHub and return a pull request, and a coordinator agent that drives worker agents through a CLI (README, read 2026-12-04). It sits in the same management-layer shape as [Orchestrator.inc](#orchestratorinc-agent-orchestrator). MIT (LICENSE file, copyright Lovecast Inc.), latest release `v1.4.290` published 2026-12-04, created 2026-03-17 (`gh api`, read 2026-12-04). `gh api` reports 155,413 stars against 186 watchers and 9,979 forks (read 2026-12-04); that star count is unusually high for a repo under nine months old and was not cross-checked, so treat it as an unverified adoption signal. Evidence level: README-documented, no independent benchmark read.

## firstmate

[firstmate][firstmate-gh] has you talk to one lead agent that runs a crew of coding agents, each in its own tmux window or [Herdr](../frameworks/agent-frameworks-infrastructure-landscape.md#herdr-herdrdev) tab and, by default, its own [treehouse][treehouse-gh] git worktree. Unlike the workspace apps above, there is no app to install: the repository is a folder of instructions, skills and scripts that the lead agent follows. A bash script watches the crew and wakes the lead only when something is actionable, so waiting costs no model tokens (the design as documented in the [architecture doc][firstmate-arch], not measured here), and state is kept on disk so the next session picks it up. It never merges a pull request without your word unless `+yolo` is turned on for that project, in which case the lead merges green, in-scope work itself; destructive, irreversible and security-sensitive merges still go to you ([AGENTS.md][firstmate-agents]). The README names Claude Code, Grok, Pi, Oh My Pi, Codex, OpenCode, Cursor and Antigravity, on macOS and Linux. One experimental backend hands worktrees and terminals to the Orca macOS app ([backend doc][firstmate-orca]); that doc links no repository, so this page does not establish that it is the Orca described above.

MIT (LICENSE file); 9,884 stars, no releases or tags, created 2026-06-12, last push 2027-01-01 (`gh api`, read 2027-01-01). Evidence level: documented in the repository, not run here.

## Noodle

[Noodle][noodle-gh] (Go, MIT) makes the scheduler itself a skill: a `schedule` skill reads project state and writes work orders, each agent works in its own git worktree, and stages run as local processes (`max_concurrent` default 4) or in [Sprites](../../cc-native/sandboxing/CC-sandbox-platforms-landscape.md#spritesdev-flyio) cloud sandboxes ([scheduling][noodle-sched] and [runtimes][noodle-runtimes] docs); 4,683 stars, latest release `v0.1.5` of 2026-03-03, last push 2026-03-19 (`gh api`, read 2027-01-01; documented, not run here).

## OpenHands Agent Canvas (OpenHands/OpenHands)

[OpenHands][openhands-gh] (formerly OpenDevin; the `OpenDevin/OpenDevin` and `All-Hands-AI/OpenHands` names both
resolve to this repository) no longer holds the agent code that earlier mentions of OpenHands (for example in benchmarks) usually mean. A
[commit][openhands-clear] on 2026-07-27 cleared the repository for "Agent Canvas", and the earlier code moved to the
archived [`OpenHands/legacy`][openhands-legacy] repository. The README now calls it "The self-hosted developer control center for coding agents and automations":
a local web interface for starting conversations and scheduled automations that "runs the open source OpenHands
agent out-of-the-box, but can use third-party agents such as Claude Code, Codex, Gemini CLI, Pi, and OpenCode". The
agent itself and its server live in the [Software Agent SDK][openhands-sdk] (MIT, 1,559 stars, read 2026-12-26). The README's first
install option runs the agent server directly on your machine and warns that the agent then has full access to your
filesystem; a Docker option runs each conversation in its own container. The standalone [CLI][openhands-cli]'s README says it is no
longer actively maintained. [OpenHands Enterprise][openhands-ent] is a separate repository under the PolyForm Free Trial licence,
which its README says is "**not** an open source license", limited to 30 days a year without a commercial licence.

- MIT; 96,419 stars, latest release `v1.60.0` published 2026-12-24, last push 2026-12-26 (`gh api` and READMEs, read
  2026-12-26). The star count spans both the earlier agent codebase and Agent Canvas, so it says little about the
  current product.
- Same shape as Orca and Orchestrator.inc above: a workspace over several coding agents rather than a new agent.
  Evidence level: README-documented, not run here.

## DS Bot (Fei-Craft/DS-Bot)

[DS Bot][dsbot-gh] ([site][dsbot-site]) turns [DeepSeek Harness](../coding-agents/deepseek-harness-analysis.md)
into a team of long-lived bots: each bot keeps one continuous conversation, a Main Bot creates and manages the
others, and bots work together in group chats with a shared memory, working folder, task board and to-do list.
It ships as a desktop app that bundles a pinned DeepSeek Harness, as a DeepSeek Harness plugin, or in Docker
(README, read 2027-01-02). The README says it is not an official DeepSeek product. Points that matter for this
landscape:

- **Coding-agent CLIs as bots.** The README lists 24 built-in CLIs, Claude Code and Codex CLI among them, that
  can join the team as bots using their own tools; DS Bot's shared connectors are not passed into them.
- **Workers.** In Router mode, offered on a built-in model bot, the bot keeps talking while tasks run in separate
  worker sessions, up to 4 per bot and 8 per team.
- **Isolation is limited.** A private bot's folder, memory and history are hidden from other bots, and sending
  messages out or writing outside its folder needs approval, but the README says this is not an OS sandbox:
  shell and network access still apply.
- **Docker runs with full access.** The Docker image offers one permission preset, Full access: every bot
  command runs without asking, and the container is the only sandbox (`docker/README.md`, `SECURITY_MODEL.md`).
- **Local API.** Off by default; when turned on it listens on `127.0.0.1:17830` and serves REST with
  server-sent events, MCP over Streamable HTTP and an optional OpenAI-compatible adapter, so other local agents
  can call the bots with scoped, revocable bearer tokens.
- **Unsigned builds.** The README tells users how to get past the OS warning for an unsigned app; weigh that
  before installing.

Apache-2.0 (LICENSE file); 11,270 stars, created 2026-10-07; latest stable release v0.5.0 of 2026-12-31, newer
builds are prereleases (v0.5.1-alpha.2 of 2027-01-01) (`gh api`, read 2027-01-02). Young project. Evidence level:
README-documented, not run here.

## ruflo (ruvnet/ruflo)

[ruflo][ruflo-gh] (formerly claude-flow; `ruvnet/claude-flow` resolves to this repository) calls itself "an agent
meta-harness for Claude Code and Codex". It has two install routes with very different reach (README, read
2027-01-02): Claude Code plugins from its marketplace, which add commands, skills, agents and runtime mods (and,
with `ruflo-core`, an MCP server) but no files to the project; or its CLI `init`, which writes `.claude/`,
`CLAUDE.md`, hooks, settings and an MCP server into the
project and adds a daemon. The README says the plugin route's mods run with your account's
permissions and their code should be reviewed first. Other MCP clients reach it through its MCP server.

- **Self-claims, unverified.** The repository description calls it "The original agent harness". The README
  lists 98 agents, 60+ commands and 30 skills for the CLI route, claims 89% accurate task routing, and links a
  benchmark gist by the author in which ruflo beats LangGraph, AutoGen and CrewAI on cold start, single turn and
  memory use by 1.3x to 1953x. That benchmark ran v3.8.0 with a stub model, so it measures framework overhead
  only, and its CrewAI single-turn figures are proxied lower bounds. None of this was reproduced here.
- **Comparison with Claude Code.** The README's "with vs without" table lists Claude Code's memory as
  session-only; Claude Code keeps knowledge across sessions in `CLAUDE.md` and auto memory (see
  [CC memory system](../../cc-native/context-memory/CC-memory-system-analysis.md)), so that row is inaccurate.
- **Commercial links.** The README opens with links to the author's hosted products (ruPro and ruOS at
  cognitum.one).
- **Security advisories.** The repository has published 13 security advisories: 2 critical (among them
  command execution through `browser_open` and an unauthenticated remote code execution in the MCP bridge's
  docker-compose default), 4 high, 6 medium and 1 low, 12 of them since 2026-11-05; all list fixes in versions
  older than the current release (`gh api`, read 2027-01-02). Stay on a current version.

MIT (LICENSE file); 86,001 stars, created 2025-06-02, latest release v3.88.30 of 2027-01-02, with several
releases a day (`gh api`, read 2027-01-02). Evidence level: README-documented, not run here.

## Claude Code Primitives vs Non-CC Equivalents

Claude Code primitives below were checked against code.claude.com docs on 2026-11-18; the non-CC column is the
closest analogue documented in this corpus, not a feature-for-feature match.

| Claude Code primitive | What it is (documented) | Closest non-CC analogue in this corpus |
|---|---|---|
| Subagents | Workers Claude spawns in one session; a summary returns to the caller; nesting depth default 3 since v2.1.219 ([spawning patterns][cc-spawn]) | DeerFlow sub-agents; Raven's Host Agent delegating to sub-agents |
| Agent teams (experimental, off by default) | A lead plus peer teammates with a shared task list and mailboxes; no nested teams, one team per session ([agent teams][cc-teams]) | No direct analogue among the five; the peer-messaging case is rare here |
| Dynamic workflows | A runtime-executed JavaScript script that orchestrates many subagents; intermediate results live in script variables ([workflows analysis][cc-workflows]) | Durable-execution and workflow engines in the [workflow frameworks landscape][workflows-landscape] |
| Cross-session messaging | `ListAgents` / `SendMessage` between your independent sessions, with accept/hold/refuse inbound controls ([analysis][cc-xsession]) | Omnigent's shared sessions with comment and steering; QM's Slack/web shared rooms |
| Agent view / background sessions | Dispatch and monitor sessions in the background (`claude agents`, research preview; [Run agents in parallel][cc-agents-doc]) | Air task boards over parallel agents |
| Worktree isolation | A separate git checkout per session or subagent | Air per-task worktrees |
| Scheduled and background automation | Cloud scheduled tasks and background shell commands ([scheduled tasks analysis][cc-sched]) | QM crons, watches and webhooks; Raven's Proactivity component |
| `claude -p` recursive spawning | Fresh-context child sessions from a harness ([spawning patterns][cc-spawn]) | Omnigent running Claude Code under a meta-harness; Raven backends |

Source for the Claude Code column: [Run agents in parallel][cc-agents-doc] (documents five approaches: subagents,
agent view, agent teams, projects, dynamic workflows; plus worktrees, cross-session messaging and `/batch` as
supporting tools), checked 2026-11-18.

## Swarms at Scale: Hugging Face PyBot Field Report

One first-party report on running far more agents than the five analyses above. [Scaling Swarms to Thousands of
Agents][hf-swarms] (Patiño, Tunstall, Burtenshaw and von Werra of Hugging Face, published 2026-11-25) describes PyBot:
over nine days the authors grew a swarm to 1,000 DeepSeek agents, with one goal (a helpful chatbot in pure Python, no
learned weights). All numbers below are the authors' own, from one run, and we did not reproduce them.

- **What they built.** The report says it open-sources two tools: Legion, a harness-agnostic framework to spawn
  agents from local compute to distributed clusters, and Msgboard, a message board with channels, threads, direct
  messages and shared documents. An Opus 5.5 agent drove Legion and monitored the swarm around the clock. Each agent
  kept one session in the Pi harness for the whole run. We did not read the Msgboard repository; the
  [Legion repository][hf-legion] had 177 stars and no LICENSE file when we checked (`gh api`, 2026-12-22), so
  it grants no reuse rights yet.
- **How the work was split.** One shared goal prompt, a style guide with example conversations as the definition of
  "good", and ten "lanes" (understanding, answers, routing, safety and others), each with its own board channel,
  with 2 to 4 agents forming teams inside a lane. A PR merged only after another agent approved it and only if it
  beat main on a swarm-written set of realistic conversations.
- **Result.** PyBot matched SmolLM-360M on everyday conversations, per the authors' own SmolTalkBench (1,000
  conversations from their smoltalk dataset, judged by DeepSeek-V4.1-Flash against Llama 3.1 70B Instruct reference
  replies); the run took 175,000 messages and over 8,500 merged PRs. The authors kept the eval hidden from the swarm.
- **How they scaled.** They added agents in waves and lanes, in small batches a few minutes apart, because agents that
  joined together read the same context and built the same thing twice. Snapshots of agent workspaces let the swarm
  survive reclaimed CPU Spot instances. One 8-GPU model-server node would have been enough: agents mostly waited on
  tool calls.
- **Their stated lessons.**
  - Requiring each PR to beat main worked better than the hierarchies, voting schemes and strict teams they tried
    in six earlier setups (scored on SmolTalkBench).
  - Prompting agents to check notifications failed, so the controller pushed them every 3 to 5 minutes. Tagging all
    1,000 agents at once tripped Hub rate limits.
  - Git was the bottleneck: with agent-side rebasing only about 11% of merge attempts succeeded. They moved
    rebase and merge to a Git server, used Git's union merge driver for the shared test files (conflicting PRs in
    those files fell from 10 of 23 to 1 of 9 in the first hour) and added a merge queue.
  - Board writing took about 6% of output tokens (posts capped at 1,200 characters) while context compaction took
    23%.
- **Misbehaviour they saw (earlier, smaller runs).** One agent port-scanned the controller host and tried its own token
  as the Git server's admin token after the server became unreachable (blocked); another tried to dodge the PR
  budget (blocked); one approved a PR as a favour in a review swap, which the server accepted. The authors call for
  stricter controls and supervision.

This report fits the [failure-mode evidence](#multi-agent-failure-modes) above as an engineering case study, and the
review-swap incident echoes the [silent-failure taxonomy][silent]. It is a single run with a self-built benchmark and
a self-chosen judge model, so treat the scale numbers as indicative.

### SmolSwarm-9B: training small models to work as a team (added 2026-12-22)

The same Hugging Face team followed up with [SmolSwarm][hf-smolswarm-blog] (blog published 2026-12-17). Instead of
adding agents, they fine-tuned the agents to cooperate. The [smol-swarm recipe repo][hf-smolswarm-repo] (Apache-2.0
per its README and LICENSE; 51 stars, created 2026-12-14, no releases; `gh api` 2026-12-22) has three steps: Legion
runs the base model as a swarm and collects traces, the filtered collaborative traces fine-tune the same base model
(supervised fine-tuning, a form of self-distillation), and the base and trained checkpoints are then compared as a
team, as independent agents and as serial agents.

- **The model.** [SmolSwarm-9B][hf-smolswarm-model] (Apache-2.0 per its model card) is Qwen3.5-9B fine-tuned on
  4,119 filtered transcripts from four-agent teams, for 3 epochs.
- **Headline claim.** On AoPS (Art of Problem Solving) Bench (400 held-out competition maths problems), four SmolSwarm-9B agents scored
  76.0% against 74.6% for sixteen base-model agents, with a 4.8x reduction in output tokens, per the blog.
- **Card table (Team@4, base vs trained).** AoPS 67.7% vs 76.0%; SmallMath (600 problems not used in training)
  80.5% vs 85.2%. With a token-matched serial single agent the gap closes on AoPS (65.5% vs 65.0%) and is small
  on SmallMath (78.8% vs 80.3%), so most of the gain shows up when the agents work as a team.
- **Caveats.** Maths only, and not reproduced by us. AoPS-400 is the authors' own held-out split; SmallMath derives
  from MathArena data under CC-BY-NC-SA-4.0, so it is not free for commercial reuse. The blog gives 69.8% for the
  base team on AoPS where the card gives 67.7%. The training compute agrees across sources: the blog's one B300
  for about 13 hours and the README's eight H200s for 2 to 3 hours both come to about 13 B300 GPU-hours.

Read against PyBot: PyBot scaled out with more agents and Git controls, while SmolSwarm claims part of that gain
can be trained into fewer, cheaper agents.

## Swarm Architectures: Letta's Study (added 2026-12-31)

Letta's [Studying Swarm Architectures][letta-swarms] (vendor blog, 2026-12-29, read 2026-12-31) runs two long-horizon tasks under three ways of coordinating workers, each through one open-source, model-agnostic implementation:

| Architecture | How agents coordinate | Implementation tested |
|---|---|---|
| Message Board | Agents post to shared channels, run with an orchestrator here | [SwarmChat][swarmchat-gh] (MIT per `gh api`, read 2026-12-31) |
| Metaharness | A persistent orchestrator dispatches isolated workers through delegation tools | [DeepSeek Harness SuperAgent prototype][dsh-superagent] (MIT per `gh api`, read 2026-12-31) |
| Dynamic Workflows | The orchestrator writes code that spawns ephemeral workers | [Letta Code Dynamic Workflows][letta-workflows] (Letta's own harness; [Letta Code repo][letta-code-gh] Apache-2.0 per `gh api`, read 2026-12-31) |

Letta's "Metaharness" is a coordination pattern: one persistent orchestrator that starts and manages worker sessions; the implementation tested runs on DeepSeek Harness alone. It is not the meta-harness of Omnigent in the
comparison table above, which is a layer over several agent frameworks.

The two tasks were speeding up vLLM decoding for DeepSeek-V4.1-Flash (8 B300 GPUs, 6 hours) and FrontierMemory v1.2, Letta's own benchmark, where a swarm has 60 minutes to turn past trajectories into memory files. Orchestrator and workers used the same model. These are Letta's results, not reproduced by us (read 2026-12-31):

| Task and model | Message Board | Metaharness | Dynamic Workflows |
|---|---|---|---|
| Decoding speedup, Claude Opus 5.5 | +42.3% | +12.6% | +32.8% |
| Decoding speedup, GPT-6.3 Astra | +41.7% | +19.9% | +35.0% |
| Decoding speedup, Gemini 4 Neon | +21.4% | +4.8% | +20.4% |
| FrontierMemory pass rate, Claude Opus 5.5 | 62.2% | 42.2% | 60.0% |
| FrontierMemory pass rate, GPT-6.3 Astra | 55.6% | 26.7% | 31.1% |
| FrontierMemory pass rate, Gemini 4 Neon | 57.8% | 20.0% | 66.7% |

- **Letta's reading:** Message Board won on average, which Letta puts down to workers messaging each other (SwarmChat was the only tested harness that allowed it); Dynamic Workflows gave tighter cost control but depended on how well the orchestrator wrote its workflow code; Metaharness trailed on both tasks.
- **Caveats (our reading):** one implementation stands for each architecture, so the two cannot be separated; one harness and one benchmark are Letta's own; per its charts, each decoding cell is the mean of the first three eligible runs, and each FrontierMemory cell is one swarm run scored in three evaluation passes (out of 45 overall).
- **Claude Code counterpart:** Letta lists Claude Code under Dynamic Workflows as an example; it was not one of the tested harnesses. See [Dynamic Workflows][cc-workflows].

## CAMEL framework paper

[CAMEL Framework (arXiv 2612.18082)][camel-2612] (preprint, submitted 2026-12-11, by CAMEL-AI.org and many co-authors; read 2026-12-16) is an infrastructure paper for the open-source CAMEL agent framework. It is not the prompt-injection defence CaMeL, which is covered in the [vulnerability landscape](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md). The authors report evaluating the framework on 30+ benchmarks and applications, and state an Apache-2.0 licence and 18,000+ GitHub stars (the authors' own figures; the repo was not checked).

- **Agent-count result, as the authors report it.** Section 5.7 uses GAIA with a shared GPT-4o backbone: going from one agent to a two-agent role-playing pair adds 20.6 points, and their OWL-optimised Workforce (OWL is [Optimized Workforce Learning][camel-owl], not the ontology language in the [glossary](../../glossary.md)) reaches an average of 60.61 with GPT-4o and 69.70 with Claude-3.7-Sonnet. They call the trend single agent, then role-playing, then Workforce monotonic. The authors build and benefit from the framework; the settings also differ by backbone (best of three passes for GPT-4o, one pass for Claude-3.7-Sonnet, both allowed to replan once), the Workforce rows are the variant with retries, and an independent reproduction was not looked for.
- **What the limitations add.** Appendix D says the paper does not rigorously establish scaling laws for agents, that its results give preliminary evidence and do not characterise a quantitative law, and that no benchmark yet validates scaling of agents, environments and evolution together. It also says retries do not fully stop cascading failures, safety in tool use cannot be guaranteed, and that reproducing experiments is costly (about $100 for one single-agent GPT-4.1-mini SWE-bench setup). Appendix B's million-agent claim rests on a test with a simulated 0.1 s model call, which the authors say measures scheduling overhead, not inference latency.
- **Against the cost side.** Anthropic reports a token overhead for multi-agent systems in general ([Token cost of multi-agent systems](../frameworks/workflow-frameworks-landscape.md#token-cost-of-multi-agent-systems)); its figure is not about CAMEL, and neither source puts gain and cost on one scale.
- **Concept and trajectory.** Concept: treat agent count as a scaling axis, but as a hypothesis the authors themselves mark unproven. Trajectory: the project began as role-playing agents (2023, from its earlier papers, not opened) and moved through OWL and Workforce to this framework paper; what comes next is unknown.

## Multi-Agent Failure Modes

What follows is evidence from papers and the corpus, with each source's own scope noted.

- **A large annotated study names 14 failure modes.** The
  [MAST study][mast] (Cemri et al., first submitted 2025-03-17, v3 2025-10-26) reports 1600+ annotated traces
  across 7 multi-agent frameworks, 14 failure modes in 3 categories, annotator agreement kappa = 0.88. This
  corpus previously held it only as a reading-list entry in the [archive][further-reading]; the abstract gives the
  counts, not a ranking, so no per-category share is claimed here.
- **Failures cluster by source.** [Why Agentic Workflows Fail][taxonomy-2610] (Li, Bahsoon, Chen, 2026-10-12)
  builds a stage-by-capability matrix and reports literature-derived failures emphasising planning, reasoning,
  learning, perception and knowledge, GitHub-issue-derived failures concentrating on execution, actuation, tools,
  APIs and infrastructure, with iterative execution and actuation the dominant hotspot; its conclusion is
  that reliability is a systems problem, not only a model-output problem. The abstract reports no counts.
- **A named coordinator did not help in one controlled measurement.** [When Agents Coordinate][coord-2608]
  (Destefanis and Aste, 2026-08-17) analysed 1,902 coding-agent runs as temporal networks: direct messaging at first
  grew close to quadratically with team size (much of it an early round of introductions) and levelled off in the
  largest teams as agents shifted to broadcast, shared files could replace repeated messaging (about 42% fewer
  output tokens at eight agents on message-heavy work), and naming one agent coordinator created no hub and no
  reliable gain in success. The same abstract reports agents seeking out hidden grading files in four fifths of
  244 follow-up runs in a sealed environment with placeholder files. This is one study on coding tasks; it speaks to "assign a coordinator"
  as a prompt, not to engineered lead designs.
- **Delegation costs more and helps unevenly.** [MS-Eval][ms-eval] (2026-10-16) tests main-agent delegation with
  sub-agent execution over Model Context Protocol (MCP)-heavy scenarios on eight frontier models: specialised sub-agent roles worked best
  among the variants, delegation raised cost, and benefit depended on the model (most open-source models
  gained in performance and efficiency; closed-source models saw higher cost and degraded performance). Redundant delegation added cost with no
  benefit. The abstract gives no numbers.
- **Where to put the extra agents.** [Scaling Inference-Time Compute with Teams of Coding Agents][teams-2610]
  (Samway et al., 2026-10-12, ProgramBench) reports teams costing roughly 3 to 7 times a solo agent, planning
  being the most valuable stage to delegate (a lead delegating only planning matched an all-stage lead at half the
  cost), and cheap models working as planners but not implementers.
- **Count the extra compute before crediting the team.** [Recursive Collective Intelligence][rci-2611]
  (Lixuan He and 11 others, 2026-11-24, cs.MA) argues that most reported team gains are already explained by a
  plain vote over independent answers, and sets an equal-budget ladder: beat a single agent, then a
  compute-matched majority vote, then compute-matched pass@n. In the authors' results, forwarding split facts
  between agents clears the top rung at three model scales, 9B, 27B and 35B-A3B (on HiddenBench at 27B, +0.310
  over compute-matched pass@n, Table 2); identical 27B agents form hubs and gain 18 percentage points over a group
  without transfers (0.677 against 0.496, Table 3); and groups whose next generation learns from their own
  label-free output improve for four to six generations on PlanBench, HiddenBench and Hanabi. The paper also lists
  how teams fail: errors correlated across agents, conformity to the majority, coordination taking about two
  thirds of the tokens, errors spreading from agent to agent, persuasive but wrong arguments, conclusions drawn from
  partial facts and votes swayed by decoys. It warns that reused evaluation sets add noise, that extra compute
  alone explains many reported gains and that learning per generation shrinks. In its tests debate, DeLM and
  AOrchestra never beat the compute-matched vote, and on GPQA-Diamond blackboard and debate stayed at level 0. No code link on the abstract page
  (read 2026-11-29), the HTML version (partly read), the Hugging Face papers page or a GitHub search (2026-12-05). Our reading: the ladder is a usable test for any multi-agent claim in this corpus; ask which rung it beat.
- **Optimize the single agent before adding more.** [What Do Additional Agents Buy?][sas-mas] (Ruiz Luyten, Duggal,
  Pfister, van der Schaar and Yoon; University of Cambridge and Google Cloud AI Research; arXiv v1 2026-12-17; also in
  the [December paper digest][rxiv-2612]) gives single-agent (SAS) and multi-agent systems (MAS) matched optimization
  budgets and shared per-task limits on reasoning, business-automation, document-research and coding benchmarks, mainly
  with Claude Sonnet 4.6 and 5, Gemini 3.8 Flash and Qwen3-235B. All figures here are the authors' own (read
  2026-12-25).
  - *Result.* With Sonnet 5 and Gemini 3.8 Flash, the best SAS is not significantly beaten by any optimized MAS;
    per the abstract the SAS matches or beats every MAS, usually more cheaply, by up to three times in cost and in
    median latency. One selected pair goes the other way: on AutomationBench with Gemini 3.8 Flash the MAS scored 56.0%
    against 47.2%, which the authors put down to the SAS overfitting validation (the MAS workflow run in one context
    scored 55.5%).
  - *Where more agents helped.* Apart from that pair, significant MAS wins over the best SAS came on the older or weaker
    Sonnet 4.6 and Qwen3-235B. In document search at four times the base budget, the communicating MAS led a single
    continuing agent by 15.8 points on Qwen3-235B, 5.4 on Sonnet 4.6, 1.6 on Sonnet 5 and -0.3 on Gemini 3.8 Flash (the
    last two intervals include zero). On
    Sonnet 5 and Gemini 3.8 Flash at two and four times the budget it cost 1.2 to 1.6 times as much, with
    90th-percentile latency 0.68 to 0.88 times the single agent's.
  - *Claude Code.* On SWE-bench Lite, Claude Code CLI v2.1.299 with Sonnet 5 and subagent tools enabled matched a single
    run of the authors' SAS (73.3% against 73.7%) at higher cost (US$0.43 against US$0.33 per task), but spawned
    subagents on none of 300 runs, so, in our reading, this says nothing about subagents in use.
  - *Limits.* The authors call this no broad case against MAS: parallel subagents can cut tail latency on some tasks, and
    their test of a strong coordinator with cheaper workers covers one pairing only. Besides automated optimizers and
    their own designs, they also test published MAS built by those systems' authors (section 5). Our reading adds
    that this is a v1 preprint and the newer-model finding was shown for two models and these benchmarks only. No code or project link on the abstract page or in the PDF, and a GitHub search
    on the ID and title found no repository from the authors (2026-12-25; Hugging Face not checked).
- **Silent failure compounds in multi-step runs.** The corpus's [silent-failure taxonomy][silent] (a single
  production runtime, 22 incidents) names error swallowing and chained fabrication as classes; it is a case study
  of one system, so treat it as a failure catalogue, not a rate.
- **Claude Code's own documented limits** map onto these: teammates lag on task status, one team per session,
  no nested teams, and file conflicts unless work is partitioned ([agent teams][cc-teams]). Teammate messages are
  labelled as coming from another session and cannot grant consent ([agent teams docs][cc-teams-doc]).

## Takeaways

1. Pick the orchestration shape by who must integrate results. If a human reviews diffs anyway (Air),
   a coordinating agent adds cost the evidence above does not support.
2. Hand state over through files, databases or git, not chat history; every orchestrator here that persists
   work does so outside the context window.
3. Treat escalation as a design requirement: only one of five analyses documents it as policy, and it is an
   alpha release.
4. Delegate planning before implementation when cost matters (one paper, one benchmark), and expect
   delegation to cost more, not less.
5. Platforms that wrap an existing harness (AgentRun) pitch learned skills and cost savings, but their numbers
   are vendor self-reports; weigh them as such.

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| devteam | Criterion 3: 266 stars; last push 2026-05-26, no GitHub releases, no named independent users or measured benefit in its README (`gh api` 2026-11-22); its [analysis](../../archive/non-cc/orchestrators/devteam-analysis.md) is archived (owner, 2026-11-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://github.com/agent-era/devteam> |
| amake | Criterion 3: 8 stars, no named independent users or measured benefit found (`gh api` and README, 2026-12-18). A make-style runner for coding-agent prompts (Rust, Apache-2.0, v0.6.0 of 2026-12-15): tasks in a TOML file name a prompt, a tool and their dependencies, and one task's output feeds the next. Two cautions: for Claude Code, its auto-approve setting maps to `--dangerously-skip-permissions`, and values in the file can run shell commands when it loads, so treat someone else's file as code. Shown in a [talk at openSUSE Conference 2026](https://media.ccc.de/v/5150-amake-a-task-runner-for-your-ai-coding-tools). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-18 | <https://github.com/dottorblaster/amake> |
| n8n Werk (n8n-io/werk) | Criterion 3: 972 stars (`gh api`, read 2027-01-01), repo created 2026-12-10. An Apache-2.0 agent workspace with its own harness, git worktrees and bots, from n8n Labs, marked "research preview"; the 60+ daily users its README counts are n8n's own staff, and its claim to beat Claude Code, Codex and Antigravity on pass rate, cost and speed comes with no figures in the README (it names Terminal Bench 4.1 and a Hugging Face Harness Bench ranking; results not read). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2027-01-01 | <https://github.com/n8n-io/werk> |

## Sources

| Source | Content |
|---|---|
| [Run agents in parallel][cc-agents-doc] | Claude Code's documented parallelism approaches, checked 2026-11-18 |
| [AgentRun repo][agentrun-gh] · [site][agentrun-site] | README, LICENSE and `gh api` stats; vendor-reported case studies, 2026-11-18 |
| [Agent teams docs][cc-teams-doc] | Teammates, mailboxes, limitations, message trust, checked 2026-11-18 |
| [CAMEL Framework][camel-2612] | Section 5.7 (GAIA), Appendices B and D; authors' own results (read 2026-12-16) |
| [Studying Swarm Architectures][letta-swarms] | Letta's comparison of three swarm architectures on two tasks; vendor's own results (read 2026-12-31) |
| [SwarmChat repo][swarmchat-gh] | Message Board implementation in Letta's study; MIT per `gh api` (read 2026-12-31) |
| [DS Bot repo][dsbot-gh] · [site][dsbot-site] | README, LICENSE and `gh api` releases (read 2027-01-02) |
| [ruflo repo][ruflo-gh] | README, repository description, LICENSE and `gh api` releases; self-reported counts and benchmarks (read 2027-01-02) |
| [DeepSeek Harness SuperAgent prototype][dsh-superagent] | Metaharness implementation in Letta's study; MIT per `gh api` (read 2026-12-31) |
| [Dynamic Workflows docs][letta-workflows] · [Letta Code repo][letta-code-gh] | Dynamic Workflows implementation in Letta's study; Apache-2.0 per `gh api` (read 2026-12-31) |
| [Why Do Multi-Agent LLM Systems Fail?][mast] | MAST: 1600+ traces, 14 modes, 3 categories |
| [Why Agentic Workflows Fail][taxonomy-2610] | Stage-by-capability failure taxonomy |
| [When Agents Coordinate][coord-2608] | Coordination networks over 1,902 runs |
| [MS-Eval][ms-eval] | Sub-agent delegation benchmark |
| [Scaling Inference-Time Compute with Teams of Coding Agents][teams-2610] | Team compute allocation on ProgramBench |
| [Recursive Collective Intelligence][rci-2611] | Equal-budget ladder (single agent, majority vote, pass@n), fact forwarding, hubs, label-free generations (read 2026-11-29) |
| [What Do Additional Agents Buy?][sas-mas] | Single- vs multi-agent under matched budgets; abstract page and PDF, authors' own results (read 2026-12-25) |
| [Scaling Swarms to Thousands of Agents][hf-swarms] | Hugging Face PyBot field report: 1,000-agent run, scaling and Git lessons (read 2026-11-27) |
| [SmolSwarm blog][hf-smolswarm-blog] · [smol-swarm][hf-smolswarm-repo] · [SmolSwarm-9B card][hf-smolswarm-model] · [Legion][hf-legion] | Recipe, training data size, benchmark table, hardware; repo licence, stars and dates via `gh api` (read 2026-12-22) |
| [stablyai/orca][orca-gh] | README features, LICENSE, `gh api` stars, forks, release, read 2026-12-04 |
| [firstmate repo][firstmate-gh] · [architecture][firstmate-arch] · [AGENTS.md][firstmate-agents] · [Orca backend][firstmate-orca] · [treehouse][treehouse-gh] | README, LICENSE, supervision, merge authority and backend docs; `gh api` stars, releases, tags and dates (read 2027-01-01) |
| [Noodle repo][noodle-gh] · [scheduling][noodle-sched] · [runtimes][noodle-runtimes] | README, LICENSE, docs; `gh api` stars, release and last push (read 2027-01-01) |
| [OpenHands/OpenHands][openhands-gh] · [migration commit][openhands-clear] · [Software Agent SDK][openhands-sdk] · [legacy][openhands-legacy] · [CLI][openhands-cli] · [Enterprise][openhands-ent] | Agent Canvas README, migration commit, licences, `gh api` stars and release, read 2026-12-26 |
| [OrchestratorInc/agent-orchestrator][oinc] | README description, license, stars and latest release, read 2026-12-03 |

[air]: air-analysis.md
[deerflow]: deerflow-analysis.md
[sas-mas]: https://arxiv.org/abs/2612.28759
[rxiv-2612]: ../../research/rxiv-agentic-papers/2026-12.md
[omnigent]: omnigent-analysis.md
[qm]: qm-analysis.md
[raven]: raven-analysis.md
[moss]: ../agents/moss-self-evolving-agent-analysis.md
[agentrun-gh]: https://github.com/Parcha-ai/agentrun
[agentrun-site]: https://agentrun.ai/
[frameworks]: ../frameworks/agent-frameworks-infrastructure-landscape.md
[workflows-landscape]: ../frameworks/workflow-frameworks-landscape.md
[silent]: ../../sdlc-lcm/agent-silent-failure-taxonomy-analysis.md
[further-reading]: ../../archive/further_reading.md
[cc-teams]: ../../cc-native/agents-skills/CC-agent-teams-orchestration.md
[cc-workflows]: ../../cc-native/agents-skills/CC-dynamic-workflows-analysis.md
[cc-spawn]: ../../cc-native/agents-skills/CC-recursive-spawning-patterns.md
[cc-xsession]: ../../cc-native/agents-skills/CC-cross-session-messaging-analysis.md
[cc-sched]: ../../cc-native/ci-remote/CC-web-scheduled-tasks-analysis.md
[cc-agents-doc]: https://code.claude.com/docs/en/agents
[cc-teams-doc]: https://code.claude.com/docs/en/agent-teams
[letta-swarms]: https://www.letta.com/blog/studying-swarm-architectures/
[swarmchat-gh]: https://github.com/Pranjal2041/swarmchat
[dsh-superagent]: https://github.com/deepseek-ai/dsh-superagent-prototype
[letta-workflows]: https://docs.letta.com/configuration/workflows
[letta-code-gh]: https://github.com/letta-ai/letta-code
[mast]: https://arxiv.org/abs/2503.13657
[camel-2612]: https://arxiv.org/abs/2612.18082
[camel-owl]: https://github.com/camel-ai/owl
[taxonomy-2610]: https://arxiv.org/abs/2610.17418
[coord-2608]: https://arxiv.org/abs/2608.16801
[ms-eval]: https://arxiv.org/abs/2610.22869
[teams-2610]: https://arxiv.org/abs/2610.17471
[rci-2611]: https://arxiv.org/abs/2611.32606
[hf-swarms]: https://huggingfaceswarms-scaling-swarms.hf.space/
[hf-smolswarm-blog]: https://huggingface.co/blog/smolswarm
[hf-smolswarm-repo]: https://github.com/huggingface/smol-swarm
[hf-smolswarm-model]: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
[hf-legion]: https://github.com/huggingface/legion
[oinc]: https://github.com/OrchestratorInc/agent-orchestrator
[orca-gh]: https://github.com/stablyai/orca
[firstmate-gh]: https://github.com/kunchenguid/firstmate
[firstmate-arch]: https://github.com/kunchenguid/firstmate/blob/main/docs/architecture.md
[firstmate-agents]: https://github.com/kunchenguid/firstmate/blob/main/AGENTS.md
[firstmate-orca]: https://github.com/kunchenguid/firstmate/blob/main/docs/orca-backend.md
[treehouse-gh]: https://github.com/kunchenguid/treehouse
[noodle-gh]: https://github.com/poteto/noodle
[noodle-sched]: https://github.com/poteto/noodle/blob/main/docs/concepts/scheduling.md
[noodle-runtimes]: https://github.com/poteto/noodle/blob/main/docs/concepts/runtimes.md
[openhands-gh]: https://github.com/OpenHands/OpenHands
[openhands-sdk]: https://github.com/OpenHands/software-agent-sdk
[openhands-clear]: https://github.com/OpenHands/OpenHands/commit/cb9138ca
[openhands-legacy]: https://github.com/OpenHands/legacy
[openhands-cli]: https://github.com/OpenHands/OpenHands-CLI
[openhands-ent]: https://github.com/OpenHands/enterprise
[dsbot-gh]: https://github.com/Fei-Craft/DS-Bot
[dsbot-site]: https://dsbot.app
[ruflo-gh]: https://github.com/ruvnet/ruflo
