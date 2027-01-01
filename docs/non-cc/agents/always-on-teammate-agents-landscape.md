---
title: Always-on Teammate Agents Landscape
source: https://docs.openclaw.ai/start/why-openclaw
purpose: "Landscape of always-on teammate agents with their own computer, reached through chat: hosted and open projects, OpenClaw security, use cases, principles, trends."
created: 2026-12-22
updated: 2027-01-01
status: reference
---

**Details:** informational landscape; vendor pages, READMEs, LICENSE files and `gh api` read 2026-12-22, no hands-on testing

Evidence levels: **documented** (vendor docs or README state it), **announced** (vendor says it is coming),
**vendor claim** (stated by the vendor, not checked by us), **our reading** (inference).
Star counts are popularity signals only, not quality or usage.

## TL;DR

- **The category:** an agent with its own computer or virtual machine (VM), which people reach through the chat apps they
  already use, and which mostly also has memory, routines and approval gates. Not every product states all of these.
- **Hosted products** (xAI Grok Bot, Meta Muse, Anthropic Claude Duet and Claude Tag, OpenAI dots, Manus Cue,
  Cognition Devin Bots): Grok Bot, Claude Duet and dots are bundled into existing paid plans; Muse has a free tier;
  Cue and Claude Tag state no price, and we did not read Devin Bots' plan details.
- **Open projects** centre on [OpenClaw](#openclaw) (MIT, 396,620 stars, read 2026-12-22, run by a
  501(c)(3) foundation). Eleven more projects in the table pass 12,000 stars, led by Hermes (275,448).
- **Safety defaults differ.** OpenClaw ships with sandboxing off. The openbot-hub OpenBot runs its agents with full
  access and no per-action approval. CowAgent's new installs start in the stricter workspace-write mode: the
  [Docker compose file][cowagent-compose], the [config template][cowagent-template] and the install script set it.
  The [code default][cowagent-config] stays full access, so an upgraded install whose config lacks the setting, or a
  run with no config file, keeps full access (tag 2.3.2, read 2027-01-01). Tucano, NanoClaw and the hosted products we read (all but Devin Bots) gate actions or isolate each agent.

## Scope and Inclusion Bar

In scope: an always-on agent, with its own computer or VM (local or cloud), that people reach through chat.
New rows need 5,000+ GitHub stars or a major vendor, plus a first-party source. Rows already in the KB before
this doc (Tucano) stay. Out of scope: in-app copilots and coworker features that don't give the agent its own
computer (for example Microsoft Copilot Cowork, see [Microsoft 365 Copilot agents](microsoft-365-copilot-agents-analysis.md)),
and coding agents without a persistent chat presence. Related coworker-style agents elsewhere in the corpus:
[Rowboat](rowboat-analysis.md), [Odysseus](odysseus-analysis.md), [Databricks Genie](databricks-genie-analysis.md).

## Hosted Products

| Product | Vendor | Availability and price (read 2026-12-22) | What the vendor documents |
|---|---|---|---|
| [Grok Bot][grokbot] | xAI (the [launch post][grokbot-news] names SpaceXSI) | Product page: "Included with Premium, Super, and Ultra plans, and available for teams and enterprises". Launched 2026-08-11 as a beta with an enterprise waitlist, naming SuperGrok and Cursor plans (launch post); neither page states a later status | Own cloud computer per person; approvals before "sending, spending, deleting, and publishing"; taught workflows ("Show your Bot a workflow once"); bots "learn how your team works"; works in Slack and Teams and joins Google Meet, Zoom and Teams calls (product page) |
| [Muse][muse] | Meta | Announced 2026-09-08, post updated 2026-12-18; US rollout on iOS, Android, the web and WhatsApp; free for most everyday needs, subscriptions for heavier use | Secure VM with a separate approving "Sentinel" agent; the user can tell it to "forget" things; a Confidential VM is announced for later in 2026 |
| [Claude Duet][duet] | Anthropic | Out of research preview since 2026-12-10, no waitlist ([announcement][duet-news] update note); included in Pro, Max, Ultra and Team plans, "more than 150 countries", on iOS, Android, Mac desktop and web (product page); Enterprise by private-beta request through sales (product page, read 2026-12-14). The announcement body still excludes the European Economic Area (EEA), the UK and Switzerland, while its update note names no exclusions, so the current status there is unclear. Since 2026-12-21 a model and effort level can be picked in Duet's settings for chat and tasks, on Pro, Max and Ultra and on Team where the org allows it ([changelog][duet-model-log], read 2026-12-29) | Own cloud VM with a browser; reuses the user's Claude memory, skills and connected apps; morning brief; approval before sending or paying, with some actions off-limits even with approval; runs "on Claude Opus by default" (product page, read 2026-12-24) |
| [Claude Tag][tag] | Anthropic | "Available for Claude Enterprise and Team customers in Slack."; "Coming soon to Microsoft Teams". The product page states no status label or price (read 2026-12-24) | `@Claude` as a shared teammate in Slack channels; standing instructions, so it "works without a mention"; "Memory across threads and days within a channel"; added per channel; "Claude has its own account in your systems, not a borrowed login. Every credential’s use is logged" |
| [dots][dots] | OpenAI | Post 2026-09-29; its 2026-12-14 update: available on ChatGPT Plus, Pro and all Business plans, including the EEA, UK and Switzerland; on by default in Enterprise workspaces | Own cloud computer and browser; learns preferences; Custom Rules (allow, require approval, block); "specialist dots" with their own identity (preview for enterprise pilots); reached in ChatGPT, Slack and Teams; no routines stated; Microsoft Agent 365 integration announced |
| [Cue][cue] | Manus | Apps for web, macOS, Windows, iOS and Android; no price on the page | Each agent gets its own email, phone number, wallet and computer; routines; Apple Messages and WhatsApp; group chats of several agents; the user chooses which actions need approval |
| [Devin Bots][devin-bots] | Cognition | Launched before 2026-12-03 (Cognition's company post of that date); plan details not read first-party | "A Devin Bot can stay on top of an entire area of your software the way an engineering team would"; the post names it the company's "fastest-growing product yet" (vendor claim) |

## Open and Source-available Projects

All values from `gh api` and the README or LICENSE file, read 2026-12-22 unless a row gives its own date. "API: NOASSERTION" means GitHub
could not classify the licence; the LICENSE file is named instead.

| Project | Licence | Stars | Latest release | What the README documents |
|---|---|---|---|---|
| [OpenClaw][openclaw] | MIT | 396,620 | v2026.12.18 (2026-12-22) | Assistant on your own computer, reached through Discord, iMessage, Slack, Teams, Telegram, WhatsApp and 20+ more; swappable models and harnesses; see [OpenClaw](#openclaw) |
| [Hermes Agent][hermes] | MIT (LICENSE file; API: NOASSERTION) | 275,448 | v1.0.8 (2026-12-20) | Self-improving agent with skill creation and many channels; see the [Hermes analysis](hermes-agent-analysis.md) |
| [nanobot][nanobot] | MIT | 50,932 | v0.5.1 (2026-12-14) | "A fast, self-hosted workspace" reached from the browser, the terminal or 15+ chat apps; one Python gateway and a WebUI |
| [CowAgent][cowagent] | MIT | 48,668 (read 2027-01-01) | 2.3.2 (2026-12-30) | Agent on your own computer, phone or server, formerly `chatgpt-on-wechat` (`gh api` for the old name returns this repo); the [2.0.0 release notes][cowagent-200] (2026-02-03) describe the move from chat bot to agent assistant. Web console plus international (Telegram, Slack, Discord) and Chinese (WeChat, WeCom, Feishu, DingTalk, QQ) chat apps; background and scheduled tasks with approval points; three-tier memory with a nightly Deep Dream distillation; external agents such as Claude Code and Codex can join its agent teams |
| [QwenPaw][qwenpaw-repo] | Apache-2.0 | 38,664 | v2.3.1 (2026-12-15) | Personal assistant on AgentScope; see the [QwenPaw analysis](qwenpaw-analysis.md) |
| [ZeroClaw][zeroclaw] | Apache-2.0 | 33,884 | v0.9.1 (2026-12-13) | Agent runtime as "a single Rust binary"; about 20 LLM providers and 30+ channels; publishes its own comparisons with Hermes and OpenClaw |
| [OpenMausBot][openmaus] | Apache-2.0 (`enterprise/` source-available) | 33,098 | v0.1.213 (2026-12-20) | Local-first desktop chat over installed `claude`, `codex` and `grok` CLIs; a permission broker turns each risky action into a user decision; optional long-term memory, one bank per bot, through the Hindsight service |
| [NanoClaw][nanoclaw] | MIT | 31,337 | v2026.11.0 (2026-11-20) | Each agent in its own Linux container under one host process; with a free NanoClaw account, each agent gets its own Slack app and bot identity. Pitched as a smaller codebase than OpenClaw (the README's own argument) |
| [OpenBot (openbot-hub)][openbot-hub] | PolyForm Noncommercial 1.0.0 (LICENSE file; API: NOASSERTION): source-available, no commercial use | 18,788 | v0.94.0 (2026-12-21) | Desktop workspace of persistent agents over Codex, Claude Code, Mistral Vibe, Hermes and others via ACP (Agent Client Protocol); embedded browser; the README warns agents run with `danger-full-access` and `approvalPolicy: never`. Formerly `nightly-labs/openbot` (`gh api` for the old name returns this repo); created 2026-08-12, with 10,130 open issues and pull requests (read 2026-12-22). **Not the CopilotKit OpenBot** |
| [OpenBot (CopilotKit)][openbot-ck] | MIT (memory service separately licensed) | 16,691 | v1.3.2 (2026-12-21) | Governed coworker template; see [AG-UI landscape](../protocols/ag-ui-protocol-landscape.md#openbot-copilotkit-governed-ai-coworker-template). The earlier [OpenFuse][openfuse] repo (6,728 stars, no releases) says in its README that it is no longer maintained and is now a skin in OpenBot, but it is not archived and was pushed 2026-12-21 |
| [IronClaw][ironclaw] | Apache-2.0 | 12,728 | ironclaw-v1.4.1 (2026-09-29) | "Agent OS focused on privacy, security and extensibility" (repo description); last push 2026-11-09, slower than its peers |
| [Rakazo][rakazo] | Apache-2.0 | 12,402 | v0.40.0 (2026-12-22) | Self-hosted "alternative to Grok Bot"; routines; sandboxes on local Docker by default, optional remote providers (E2B, Daytona and others) |
| [Tucano][tucano] | Apache-2.0 | 593 | v0.8.4 (2026-12-22) | Desktop team of agents over installed harnesses (Claude Code, Codex, Hermes and others), no Tucano server; user-approvable memory; Model Context Protocol (MCP) gateway with per-tool approvals. Below the bar, kept as an existing row |

Two other projects build on OpenClaw: [GoClaw](../infrastructure/goclaw-analysis.md) is a Go rebuild
(CC BY-NC 4.0 LICENSE file), and [MOSS](moss-self-evolving-agent-analysis.md) extends the TypeScript
original with self-rewriting.

**Memory with undo.** CowAgent documents a [version history][cowagent-history], on by default when its `dulwich` dependency is installed, for its memory,
knowledge base, skills and agent settings: you can view diffs, undo a change or restore a file. A
[Deep Dream][cowagent-dream] run, which overwrites `MEMORY.md`, is recorded as its own version, so it can be undone as a
whole; an undo fails if the same files changed again later (documented, not tested by us). *Our reading:* this bears on
one of the four questions Lindenberg asks of a memory tool, as quoted under
[CortexDB](../../cc-community/CC-memory-tooling-landscape.md#cortexdb-liliang-cn): whether a wrong retirement can be
found and undone. CortexDB marks superseded facts and keeps them, and the [staleness
lens](../../cc-community/CC-memory-tooling-landscape.md#memory-taxonomy) there describes a tool that never rewrites stored
text, whereas Deep Dream rewrites the file and relies on the history to get it back.

## OpenClaw

- **Stewardship:** "stewarded by the OpenClaw Foundation, an independent 501(c)(3)", which "sells nothing:
  no paid tier, no hosted service, no token" ([Why OpenClaw][oc-why]). The same page lists donors and
  partners, among them large vendors (page text, not checked by us).
- **Names:** the project's own [VISION.md][oc-vision] gives its history as "Warelay -> Clawdbot -> Moltbot -> OpenClaw".
  The files we read give no reason for the renames.
- **Security model (documented):** "Default OpenClaw is a trusted single-operator assistant", "Sandboxing
  and exec approvals are off by default", and "One gateway is one trust domain" ([Why OpenClaw][oc-why];
  also [sandboxing][oc-sandbox] and [Gateway security][oc-security]). OpenClaw "does not isolate hostile users
  who share a Gateway". In [multiplayer][oc-multi] mode, "Approvals go only to the session creator or an administrator".
- **Published advisories:** 723 GitHub security advisories on the repo (`security-advisories` API, read
  2026-12-22): 3 in 2026-01, 220 in 2026-02, 204 in 2026-03, 108 in 2026-04, 67 in 2026-05, 45 in 2026-06,
  75 in 2026-09 and 1 in 2026-11. These count published advisories, not exploited incidents.
- **Update check:** the README says "The daily update check is on by default"; `update.checkOnStart: false`
  stops it and automatic updates.
- **Enterprise discovery:** Microsoft's Agent 365 general availability (GA) blog named OpenClaw as the first local agent that
  Defender and Intune discover ([Microsoft 365 Copilot analysis](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills);
  current status in [Agent 365 end to end](microsoft-agent-stack-analysis.md#how-the-products-depend-on-each-other-2026-12-03)).
  For Microsoft's own agent sandbox, see [MXC](../infrastructure/microsoft-mxc-analysis.md).

## Documented Use Cases

| Use case | Product (source) |
|---|---|
| Sales outreach research and drafts, customer relationship management (CRM) upkeep, a Monday scoreboard; bug reproduction, processing invoices received in Gmail | Grok Bot ([launch post][grokbot-news], [product page][grokbot]) |
| Customer feedback turned into tested fixes and pull requests; revised launch materials; consumer errands such as a price-match refund | dots ([post][dots]) |
| Morning brief, meeting prep and scheduling; dashboards and prototypes | Claude Duet ([product page][duet], [announcement][duet-news]) |
| Email, travel booking, forms, checkout with a one-time card | Muse ([post][muse]) |
| Bookings, shopping, watching sites for openings, emailing hotels | Cue ([page][cue]) |
| A shared team session: start a task in a managed worktree, teammates steer, publish a pull request after review and tests | OpenClaw multiplayer ([docs][oc-multi]) |
| Keeping Android at parity with iOS, bug reports to shipped fixes, holding a latency target | Devin Bots ([Cognition post][devin-bots]) |

## Shared Design Principles

Each principle appears in at least two products (documented unless marked).

| Principle | Where |
|---|---|
| Own computer or VM per agent or person | Grok Bot, Muse, Claude Duet, dots, Cue; locally, NanoClaw (container per agent) |
| Memory that persists | Claude Duet (account memory), Muse ("forget"), Grok Bot, Tucano (user-approved), OpenMausBot (optional) |
| Routines or taught workflows | Grok Bot, Cue, Rakazo |
| Chat apps where people already are | Grok Bot, dots, Muse, Cue, OpenClaw (20+ channels), ZeroClaw (30+), nanobot (15+) |
| Approval gates on consequential actions | Grok Bot, Claude Duet, Muse, dots (Custom Rules), Cue, Tucano |
| A separate approver or permission broker | Muse (Sentinel agent), OpenMausBot (permission broker) |
| Bring your own agent or model | OpenClaw, Tucano, OpenMausBot and openbot-hub OpenBot (wrap installed CLIs), CopilotKit OpenBot (any agent that speaks AG-UI, the Agent-User Interaction Protocol) |
| Own identity for the agent | Cue (email, phone, wallet), dots (specialist dots), NanoClaw (Slack app per agent) |

## Trends (2026-H2)

1. **Hosted products moved from preview toward general availability.** Documented: Claude Duet out of research
   preview on 2026-12-10; dots on Plus, Pro and all Business plans. Grok Bot
   launched as a beta on 2026-08-11, and no later status was found on the pages read.
2. **Bundled, not sold separately.** Grok Bot, Claude Duet and dots are included in existing paid plans; Muse has a free tier. *Our reading.*
3. **The agent gets its own identity.** Documented: Cue (email, phone, wallet), NanoClaw (own Slack app) and
   dots (specialist dots with their own identity).
4. **Enterprise governance reaches local agents.** Documented: Agent 365 discovery of OpenClaw through Defender
   and Intune (see [OpenClaw](#openclaw)). Announced: dots integration with Agent 365.
5. **Open projects cluster around one large runtime and many lighter ones.** Observed: OpenClaw (396,620 stars)
   has a foundation; nanobot, ZeroClaw, NanoClaw and IronClaw pitch smaller or safer alternatives. Shared names
   (two OpenBots, OpenFuse folded into OpenBot) confuse readers. *Our reading.*
6. **Security load is visible.** Observed: OpenClaw's 723 published advisories peaked in 2026-02 and 2026-03.
   Vendors answer with isolation (Muse's announced Confidential VM, per-agent containers in NanoClaw).
7. **A coding-agent vendor adds a persistent bot layer.** Cognition added Devin Bots (vendor post); one vendor so
   far, so this is *our reading* of an early signal.

## Sources

| Source | Content |
|---|---|
| [Grok Bot product page][grokbot] · [launch post][grokbot-news] | Plans, approvals, taught workflows, channels; beta launch 2026-08-11 (read 2026-12-22) |
| [Meta Muse post][muse] | Rollout, pricing model, Sentinel, Confidential VM announcement (post updated 2026-12-18, read 2026-12-22) |
| [Claude Duet product page][duet] · [announcement][duet-news] | Plans, countries, approvals, out of research preview (read 2026-12-22); Opus by default (read 2026-12-24) |
| [Claude Tag product page][tag] | Slack availability, Teams coming soon, standing instructions, per-channel memory, own account (read 2026-12-24) |
| [OpenAI dots post][dots] | Plans and regions, Custom Rules, specialist dots, Agent 365 (updates 2026-11-03 and 2026-12-14, read 2026-12-22) |
| [Cue][cue] | Agent identity, routines, channels, approvals (read 2026-12-22) |
| [Cognition company post][devin-bots] | Devin Bots description (dated 2026-12-03, read 2026-12-22) |
| [OpenClaw repo][openclaw] · [VISION.md][oc-vision] | Channels, update check, name history (read 2026-12-22) |
| [Why OpenClaw][oc-why] · [sandboxing][oc-sandbox] · [Gateway security][oc-security] · [multiplayer][oc-multi] | Foundation, security model, approvals (read 2026-12-22) |
| [OpenClaw security advisories][oc-advisories] | 723 published advisories by month (`gh api`, read 2026-12-22) |
| Project repos in the table above | Licence, stars, latest release, README claims (`gh api`, README and LICENSE files, read 2026-12-22; CowAgent below) |
| [CowAgent repo][cowagent] · [2.0.0 release notes][cowagent-200] | Licence, stars, latest release, channels, memory, external agents, approval points (`gh api`, README and LICENSE files, read 2027-01-01) |
| [CowAgent version history][cowagent-history] · [Deep Dream][cowagent-dream] | What is versioned, diffs, undo and its limit, nightly distillation (repo docs, read 2027-01-01) |
| [CowAgent config.py][cowagent-config] · [docker-compose.yml][cowagent-compose] · [config-template.json][cowagent-template] | Permission mode: code default full access; compose file, template and install script set workspace-write for new installs (tag 2.3.2, read 2027-01-01) |

[grokbot]: https://grok.com/product/bot
[grokbot-news]: https://grok.com/news/introducing-grok-bot
[muse]: https://about.fb.com/news/2026/09/introducing-muse
[duet]: https://claude.com/product/claude-duet
[duet-news]: https://claude.com/resources/articles/claude-duet
[tag]: https://claude.com/product/tag
[dots]: https://openai.com/index/introducing-dots/
[cue]: https://cue.im/
[devin-bots]: https://cognition.com/blog/cognition-at-78b
[openclaw]: https://github.com/openclaw/openclaw
[oc-vision]: https://github.com/openclaw/openclaw/blob/main/VISION.md
[oc-why]: https://docs.openclaw.ai/start/why-openclaw
[oc-sandbox]: https://docs.openclaw.ai/gateway/sandboxing
[oc-security]: https://docs.openclaw.ai/gateway/security
[oc-multi]: https://docs.openclaw.ai/start/multiplayer
[oc-advisories]: https://github.com/openclaw/openclaw/security/advisories
[hermes]: https://github.com/nousresearch/hermes-agent
[nanobot]: https://github.com/HKUDS/nanobot
[qwenpaw-repo]: https://github.com/agentscope-ai/QwenPaw
[cowagent]: https://github.com/zhayujie/CowAgent
[cowagent-200]: https://github.com/zhayujie/CowAgent/releases/tag/2.0.0
[cowagent-history]: https://github.com/zhayujie/CowAgent/blob/master/docs/memory/history.mdx
[cowagent-dream]: https://github.com/zhayujie/CowAgent/blob/master/docs/memory/deep-dream.mdx
[cowagent-config]: https://github.com/zhayujie/CowAgent/blob/2.3.2/config.py
[cowagent-compose]: https://github.com/zhayujie/CowAgent/blob/2.3.2/docker/docker-compose.yml
[cowagent-template]: https://github.com/zhayujie/CowAgent/blob/2.3.2/config-template.json
[zeroclaw]: https://github.com/zeroclaw-labs/zeroclaw
[openmaus]: https://github.com/milind-soni/OpenMausBot
[nanoclaw]: https://github.com/nanocoai/nanoclaw
[openbot-hub]: https://github.com/openbot-hub/openbot
[openbot-ck]: https://github.com/CopilotKit/OpenBot
[openfuse]: https://github.com/CopilotKit/openfuse
[ironclaw]: https://github.com/nearai/ironclaw
[rakazo]: https://github.com/elie222/rakazo
[tucano]: https://github.com/eduwxyz/tucano
[duet-model-log]: https://claude.com/changelog/choose-claude-duet-model-on-more-plans
