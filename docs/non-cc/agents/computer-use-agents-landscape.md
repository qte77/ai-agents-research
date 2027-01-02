---
title: Computer-Use Agents Landscape
source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
purpose: "Landscape of agents that operate a GUI from screen observations: Claude computer use, other vendors' tools, open models, the OSWorld benchmark family, pixel vs accessibility-tree, and safety."
created: 2026-11-19
updated: 2027-01-02
status: reference
---

**Details:** informational landscape; vendor docs read 2026-11-19, no hands-on testing

Evidence levels: **documented** (vendor docs state it), **paper** (arXiv abstract or paper text),
**vendor claim** (self-reported score or ranking we did not reproduce), **our reading** (inference).
Browser agents are a separate topic and are not covered here beyond pointers; the cross-cloud table lists
hosted browser sandboxes only to compare them with agent desktops.

## TL;DR

- A computer-use agent loops: take a screenshot, let a model propose GUI actions (click, type,
  scroll), run them in an environment you control, return the next screenshot. Anthropic, OpenAI
  and Google all document this client-executed loop (documented).
- Claude's computer use is a client-side tool whose current version needs no beta header; earlier
  versions still need one. Claude Desktop also exposes it to end users (documented; public beta on
  Team and Enterprise plans).
- The OSWorld family splits in two: OSWorld-Verified (original tasks, fixed; its published
  workbook lists rows above 85%) and OSWorld 2.0 (long-horizon; the site's results file, updated
  2026-11-14, lists a best official full-set binary score of 44.33%). Scores from the two are not
  one trend.
- Screenshot-only versus accessibility-tree input is a real design axis, not a settled one: 2024
  evidence favoured structured input, the vendor computer-use tools documented here take screenshots as their main input (our reading), and a 2026 paper
  uses the accessibility tree for security rather than perception.
- A third route skips the screen: an MCP server drives the app through its scripting API, as MCP for
  Blender does and community bridges do for Bonsai (IFC/BIM); exact control, but the main tool runs
  code in the live session (see [App bridges](#app-bridges-instead-of-screens-blender-and-bonsai-checked-2026-11-24)).
- Since December 2026 a faster kind of desktop agent watches live screen video instead of single
  screenshots: OpenAI's Skydive, and open-source projects that copied the idea within days. Most act on
  your real desktop, so pausing, stopping and confirming replace isolation (see
  [Skydive and similar desktop agents](#skydive-and-similar-desktop-agents)).
- Hosted machines for agents: Microsoft's Windows 365 for Agents and AWS's WorkSpaces for AI agents give agents a
  full cloud desktop (AWS says its agents inherit the identity and network controls of human users); Google Cloud and AWS also offer
  browser-only sandboxes; Hetzner sells servers but no agent desktop on the pages read (see
  [Agent desktops across clouds](#agent-desktops-and-browser-sandboxes-across-clouds-read-2026-12-24)).
- For the API tools, every vendor says the same about safety: isolate the environment, treat screen
  content as untrusted, confirm consequential actions.

## First-party Claude computer use

**Claude API tool (documented, page read 2026-11-19).** Per the [computer use tool docs][claude-cu]:

| Item | Documented state |
| ---- | ---------------- |
| Current version | `computer_toolset_20260801`; the request "needs no beta header" |
| Models on the current toolset | Claude Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 are named in the details; the page's `supportedModels` list also names Fable 5.1 and 5, Mythos 5.1, 5 and Preview, Opus 5, Sonnet 5 and Opus 4.8 (several of these are also listed for `computer_20251124`) |
| Earlier versions | `computer_20251124` (header `computer-use-2025-11-24`) and `computer_20250124` (header `computer-use-2025-01-24`), both beta; the page lists which models take which |
| Execution | Client side: Claude never connects to your environment; your application runs each action and returns results |
| Reference implementation | A Docker-based quickstart (virtual display, desktop, Firefox, LibreOffice) |
| Screenshot limits | Up to 2,576 px on the long edge for Opus 4.7 and later; 1,568 px for earlier models; oversized images are rejected, not downscaled |
| Overhead | About 4,500 input tokens for the toolset definition |
| Data retention | ZDR eligible (client-side tool), excluding Covered Models |
| Managed Agents | Not available there |

Changes from the earlier versions that matter for migrations (documented): the toolset accepts
several tool-use blocks per turn and expects them run in order, `zoom` is on by default, and the
toolset rejects the old `display_width_px` / `display_height_px` parameters. The docs list
latency, coordinate hallucination, weak scrolling, spreadsheet interaction and niche apps among
known limitations, and say not to use it for tasks needing perfect precision without human
oversight.

**Claude Desktop (documented, read 2026-12-18).** The [Claude Code desktop docs][claude-desktop] say
computer use in the Code tab is available on macOS and Windows for Pro, Max and Ultra plans, and in
public beta for Team and Enterprise, where it needs Claude Desktop v18.33141.0 or later and an Owner
has to turn it on. (On 2026-11-29 the same page still excluded Team and Enterprise.) On a Mac it needs
macOS 14 or later plus Accessibility and Screen Recording permissions; the "research preview" label of the
2026-03-23 release note ([release notes][claude-release-notes]) is gone. Access is per app, with fixed
control tiers by app category (view only for browsers and trading platforms, click only for terminals
and IDEs, full control for most others). The docs state that, unlike the sandboxed Bash
tool, it runs on your actual desktop, and that Claude checks each action and flags potential prompt
injection from on-screen content. The support article [Let Claude use your computer in
Cowork][claude-cowork-cu] says Claude uses screen control when it has no connector or tool for the job,
that there is no sandbox between Claude and your apps, and that background operation is the default on
macOS 15 or later: Claude then leaves your pointer and keyboard alone. For Team and Enterprise it
describes the same beta, rolling out gradually, in the new unified Claude experience and in Claude Code
(not in tasks started with the "Cowork" option). Claude Code in the terminal has computer use on a Mac
too, turned on separately ([CLI docs][claude-cli-cu]). For the Cowork product and enterprise controls
see the [Cowork enterprise analysis][cowork-ent].

**Pointer only:** Claude in Chrome (browser extension) is a browser agent and is covered under the
[browser-agents topic](browser-agents-landscape.md), not here.

### DeepLearning.AI course: Building toward Computer Use with Anthropic

DeepLearning.AI's short course *Building toward Computer Use with Anthropic* (a third-party course,
taught by Anthropic staff) is listed as beginner
level, 1h47m, with 9 video lessons, 5 code examples and a graded quiz (as listed on 2026-12-12; the
page shows "Updated Jul 17, 2026"). It is taught by Colt Steele, Anthropic's Head of Curriculum. We
read the course page through a Wayback Machine capture we made on 2026-12-12
([capture][dlai-cu-capture]); the lessons were not read. The page:

- describes computer use as the model reading a screenshot of the interface and then driving it with
  clicks and typing, built on image reasoning and tool use; the course calls it an innovative
  Anthropic capability, and the documented tool is covered [above](#first-party-claude-computer-use);
- builds up to it through the API: requests and parameters such as the system prompt, temperature
  and max tokens; prompts that mix text and image blocks; streaming; prompt-writing technique
  (templates, XML tags, worked examples); prompt caching to cut cost and latency; and a chatbot that
  calls several tools;
- also covers Anthropic's approach to research, safety, alignment and interpretability, and how its
  models differ;
- ends with a demo that puts these pieces together into an assistant that uses a computer, a
  ten-minute video lesson with no code example listed.

Our reading: an on-ramp to the API features computer use rests on, with computer use itself as a
short closing demo; the page says nothing about the computer use tool's versions, limits or safety
controls, which the section above covers.

## Other vendors

| Vendor | What the docs say (read 2026-11-19) | Level |
| ------ | ----------------------------------- | ----- |
| OpenAI | [Computer use guide][openai-cu]: a `computer` tool in the Responses API; model returns a `computer_call` with an ordered action list, your code executes and returns a screenshot via `computer_call_output`. For its newest model the page recommends code execution instead and keeps the computer tool "as an alternative". No benchmark numbers on the page | documented |
| Google | [Gemini computer use][gemini-cu]: browser, mobile and desktop action sets; coordinates normalised so you do not send display size; each step can carry a `safety_decision` (allowed, require confirmation, blocked); prompt-injection screening is opt-in | documented |
| Microsoft | Researcher's Computer Use, Copilot Studio computer use and the Foundry computer-use tool are already compared in [Microsoft 365 Copilot analysis, Computer-using agents][ms-cua]; not repeated here. Copilot Studio computer use is GA since May 2026 and can run on Windows 365 for Agents Cloud PC pools (preview), covered there too | documented (see that doc) |
| Apple | No product documented, but an Apple job listing says a team is building such agents. "Senior Engineering Manager, Agentic AI - Proactive", posted 2026-11-17 ([capture of 2026-11-20][apple-job-capture]), is for "general-purpose computer-use agents" that work "across apps, browsers, command lines, code, and APIs" and can coordinate sub-agents. It asks for efficient models on devices, simulated apps and websites for training and testing, and permission models and sandboxing. The role was already withdrawn in a [capture six hours later][apple-job-gone]. [9to5Mac][apple-9to5] (2026-11-19) relayed it from a Bloomberg report we could not read (paywall). The timing ("as soon as next year") is Mark Gurman's forecast; Apple has confirmed no timeline. [TechTimes][apple-techtimes] credits "a new analyst report" but names no analyst, and a Yahoo Finance item adds a late-2027 launch with no named source (not used). What Apple has shipped is narrower: [Xcode 26.3][apple-xcode] (announced 2026-02-03 as a release candidate) runs third-party coding agents, Anthropic's Claude Agent and OpenAI's Codex, and makes Xcode's capabilities available through MCP to "any compatible agent or tool"; its [release notes][apple-xcode-notes] list this agentic coding as a new feature (both read 2026-11-30) | listing: first-party (archived); timing: reported (unconfirmed) |
| OpenAI (Skydive) | [Announced 2026-12-14][skydive] for the ChatGPT Mac app: works from live screen video and voice or typed requests instead of one screenshot per step. Details, limits and similar products: [Skydive and similar desktop agents](#skydive-and-similar-desktop-agents) | vendor claim (speed); documented (limits, controls); read 2026-12-18 |
| Open models | See [Open models and frameworks](#open-models-and-frameworks) | mixed |

The OpenAI page does not state a deprecation date for the older `computer-use-preview` model and
does not mention the former Operator or ChatGPT agent products; we did not verify their current
status, so this table makes no claim about them.

### Agent desktops and browser sandboxes across clouds (read 2026-12-24)

Where a hosted agent gets a screen to work on, by cloud. Microsoft's products are covered in depth in
[Microsoft agent stack, Computer-using agents][ms-cua] and only summarised here; those rows were not re-read and
carry that doc's read dates (mostly 2026-12-21 and 2026-12-22). AWS's AgentCore services, Browser included, are
listed in [AWS agent stack](aws-agent-stack-analysis.md#what-each-name-is). The other rows are from the
vendor's own pages; "not on the page" means the page read doesn't say.

| Vendor | Product | What the agent gets | Status | Billing | Isolation and identity |
| ------ | ------- | ------------------- | ------ | ------- | ---------------------- |
| Microsoft | Windows 365 for Agents | Windows or Linux Cloud PCs checked out of a pool per task; an MCP server for desktop and browser control | MCP server GA since June 2026, per Copilot Studio's What's new; the product pages give no status for the service | Hourly pay-as-you-go, plus a monthly charge per always-available Cloud PC | "Agent 365 governs the agent", per the product page |
| Microsoft | Copilot Studio Cloud PC pools | Windows 11 Cloud PCs for Copilot Studio computer use, up to five pools per environment, 10 Cloud PCs each | Preview | Azure meters; up to two pools per tenant work without a Windows 365 for Agents billing plan | Entra-joined, Intune-enrolled Cloud PCs; runs as the Entra user who owns the computer use connection |
| Microsoft | Project Opal | A Microsoft Edge browser inside a Windows 365 for Agents Cloud PC | Frontier early access | Needs a Microsoft Copilot subscription | An Entra-joined, Intune-enrolled Windows 365 for Agents Cloud PC |
| AWS | [WorkSpaces for AI agents][aws-ws-ga] | A full cloud desktop: Windows Server, and since [2026-11-03][aws-ws-linux] Windows 11 and Linux (root access on Linux); agents connect through MCP from any framework | "now generally available" (2026-06-30) | [MCP session fee per second of active session, plus the instance by the hour][aws-ws-faq]; 10 free session hours per region each month | "Agents inherit the same identity controls, network isolation, and compliance boundaries as human users" ([FAQ][aws-ws-faq]) |
| AWS | [Bedrock AgentCore Browser][aws-agentcore-browser] | A managed browser | Not on the page read | Not on the page read | "It runs in a containerized environment"; sessions time out after 15 minutes by default, 8 hours at most; Live View for a person to watch; session recording for custom browsers |
| AWS | [Nova Act][aws-nova-act] | Agents that "automate browser-based UI workflows" ([product page][aws-nova-act-page]) | GA 2025-12-02, in US East (N. Virginia) at launch | [USD 4.75 per agent hour][aws-nova-pricing], each parallel agent billed | Not on the pages read |
| Google Cloud | [Computer Use sandbox][gcp-cu-sandbox] (Gemini Enterprise Agent Platform) | A "secure, isolated browser environment" in a containerized environment; live VNC view | No label on the page | Not on the page read | The page links VPC Service Controls and customer-managed keys but states no defaults |
| Google Cloud | [Agent Compute Engine][gcp-ace] | A "hardware-isolated runtime sandbox" for agents | Announced 2026-10-22, "available in preview in the coming months" (we have not checked whether the preview has opened) | Not stated | Hardware isolation, per the announcement |
| Google Cloud | [Cloud Workstations][gcp-workstations] | Managed developer workstations | Its overview doesn't mention agents (the only AI it names is Gemini Code Assist) | Not checked | Not checked |
| Hetzner | None found | Servers only: the [home page][hetzner-home], [Cloud page][hetzner-cloud], [Inference API page][hetzner-inference-api] and [docs index][hetzner-docs] list no agent desktop or browser sandbox; the nearest is RustDesk, which the Cloud page lists as a one-click app (remote-desktop software on a regular cloud server) | n/a | n/a | None found |

Two shapes emerge (our reading). Windows 365 for Agents and WorkSpaces for AI agents both give the
agent a real desktop managed like a staff machine, reached through MCP; Copilot Studio Cloud PC pools give a
full desktop to Copilot Studio agents. AgentCore Browser, Nova Act,
Google's Computer Use sandbox and Project Opal give a browser only. Google announced a hardware-isolated
agent sandbox on 2026-10-22, preview "in the coming months"; no Hetzner agent sandbox turned up on the
pages read.

## Skydive and similar desktop agents

### Skydive (read 2026-12-18)

[Skydive][skydive] is a mode of the ChatGPT Mac app. The model gets a continuous video of the whole
desktop and your voice as audio, and it can start on early steps while you are still speaking. It can
click and type for you, or only point, draw and leave notes on the screen to show you where things are.

- **Speed (vendor claim):** OpenAI reports a response time 17x faster on the Default tier and 26x on the
  Fastest tier than the same model (GPT-6.1 Terra, Fast tier) under existing ChatGPT computer use. On
  OSWorld 2.1 it reports about 2 minutes per task instead of 11, at similar accuracy. OpenAI's
  "OSWorld 2.1" link leads to the OSWorld 2.0 site, whose official rows (release v2.1) are in
  [The OSWorld family](#the-osworld-family).
- **Who can use it:** macOS 26 or later; ChatGPT Pro outside the EEA, the UK and Switzerland, and
  Business Premium in all supported regions. The Fastest tier needs Pro 500. Not in Plus or a Business Standard seat. OpenAI says Windows and Pro in
  the excluded regions come "soon".
- **Cost:** it draws on the same allowance as ChatGPT Work and Codex. If all of it goes to Skydive, OpenAI's
  weekly maximums are 5 h (Pro 100), 10 h (Pro 200), 25 h (Pro 500, Default), 2.7 h (Pro 500, Fastest)
  and 5 h (Business Premium). Background listening counts even in silence. The [help
  article][skydive-faq] adds that reaching 100% does not stop a running task: it goes on with credits if
  there are any, at 50 credits a minute on Default and ten times that on Fastest. It asks once at 50% of
  an allowance. A Business owner can cap automatic credit purchases per month; left blank, there is no cap.
- **Stopping it:** Stop, or Esc twice within a second. You can also take over by moving the mouse or typing in
  another app; it may resume once you pause ([feature page][skydive-help]). The help article adds that this
  *can* pause it and that "some actions may continue", so use Stop when it matters (our reading).
- **Review pause:** it waits "a few seconds" for your review before actions such as sending a message or
  permanently deleting files (announcement).
- **Data:** OpenAI says it never stores images, video or audio from the Skydive app and does not train
  on its data. If a safety check flags a concern, it may keep a transcript, a text summary of the
  screen and a record of the actions. Chats that Skydive opens in ChatGPT or Codex follow your normal
  training setting.

The [system card appendix][skydive-card] compares the same model in Skydive and in Codex (OpenAI's own
tests). Skydive did as well or better in every category of severe harm except one, a "small regression on
unauthorized external communication". Fast checks run on every response and action and pass suspicious ones to a slower
reasoning check. In human red teaming, 18 testers spent about 400 hours and reported 31
findings, broadly the same ones as with this model in Codex, so OpenAI attributes them mostly to the model. After
fixes, 24 were retried: 6 still worked fully, 2 partly and 16 not. The testers also tried
malicious instructions hidden in harmless content, but the appendix gives no separate rate for that.
OpenAI says its automated jailbreak tests "do not establish robustness against all attacks or harm
categories".

Concept: live video plus streaming speech, a speed tier that trades hours for latency, and a short
review pause before steps that are hard to undo. Trajectory: from screenshot loops to live video;
Windows and the excluded regions are next according to OpenAI, beyond that unknown.

### Closed products compared (read 2026-12-18)

| Product | Where it acts | Controls the source describes | Availability |
| ------- | ------------- | ----------------------------- | ------------ |
| Skydive | Your real Mac desktop, with its own cursor | Stop, Esc twice, review pause | See above |
| Claude Desktop, Code tab | Your real desktop; in approved background apps on macOS 15 or later | Approval per app and session, fixed tiers per app type, a list of denied apps, a check of each action for injected instructions, Stop; Esc when it has the full screen | See [above](#first-party-claude-computer-use) |
| [Codex app, background computer use][codex-bg] (announced 2026-04-16) | Your Mac apps, with its own cursor; several agents can work in parallel while you use other apps | Not covered in the post | macOS first |
| [Perplexity Personal Computer][pplx-pc] | Your files on Mac and Windows; installed apps on a Mac only | Authorization on the device for sensitive steps; tasks on a Mac mini can be paused from another device. It says actions run in an "isolated sandbox environment", but not whether that covers control of your own apps | macOS 15 or later, Windows 10 or 11; can use a local model on supported hardware |
| [Windows agent workspace][win-agent] | A separate, contained space in Windows with its own agent account | Permissions per agent, consent for six personal folders | Off by default; preview for Windows Insiders (Copilot Actions; page last updated December 2025) |

Our reading: only the Windows agent workspace clearly describes a boundary between the agent and your desktop.
The others act on your own apps and rely on approval and interruption; a separate cursor or a background mode keeps
them out of your way but does not contain them. [Auto browse in Chrome](browser-agents-landscape.md#agentic-browsers-and-in-browser-agents)
is limited to the browser and is covered there.

### Open-source projects with the same idea (read 2026-12-18)

At least ten repositories with the same idea appeared within days of the announcement. Three passed 1,000 stars within days, and
divemakeup did so by 2026-12-27. All four were created between 2026-12-14 and 17, so their star counts say little about how well they work, and we did
not check what drove them. The statements below come from each project's README and security policy; we ran none of them.

| Project | State (GitHub API) | What it says about itself |
| ------- | ------------------ | ------------------------- |
| [Freefall][freefall] | MIT; 45,020 stars (read 2026-12-27); v0.3.2 (2026-12-26) | Swift app for Apple silicon Macs, with Windows and Linux previews. Works with many model vendors or a local model. Sends the whole screen by default after one consent screen; a private mode sends one app. The default background mode works through the accessibility interface and leaves your pointer alone; the mode that takes the real mouse must be allowed first. Password fields are blacked out on a Mac. Runs as an MCP server for other agents |
| [Opensky][opensky] | MIT; 9,066 stars (read 2026-12-27); v0.9.18 (2026-12-26) | Electron app for Mac, Windows and Linux. Uses your ChatGPT sign-in, an API key or local models. Moving the mouse does not stop it on Mac and Windows; typing, Stop and Esc do. You can have it ask before every click |
| [DeskDive][deskdive] | MIT or Apache-2.0; 6,616 stars (read 2026-12-27); v0.5.2 (2026-12-26) | A Rust program tested mainly on Linux with X11, with Mac and Windows builds. Can run fully offline. Moving the mouse or typing pauses it. Risky actions wait for a click on Confirm that a remote model or an MCP client cannot give. Runs as an MCP server |
| [Dive Makeup][divemakeup] | Apache-2.0; 1,525 stars, created 2026-12-17 (read 2026-12-27); v0.10.0 (2026-12-26) | Go app for macOS 14 or later, Windows 10 and 11, and Linux (preview builds). Works with cloud models, some with live voice, or local models such as Ollama. Four modes: Full Auto, which never asks and is meant for virtual machines; AI Auto; Approval; and Read-Only. The README names AI Auto as the default in direct downloads, while the repository description says read-only by default. Approvals appear in a window run by a separate process. Esc, typing or a click hands control back. Runs as an MCP server. The README reports its own results on a Skydive-Arena benchmark on Windows 11, which we did not re-run |

Freefall, Opensky and DeskDive promise to ask before actions such as sending, paying or deleting; in Freefall and Opensky you can turn
that off. Those three have an emergency stop on Esc (pressed twice in Freefall and DeskDive, once in Opensky,
where global shortcuts work). How a project decides that an action is risky matters more than the promise. In
DeskDive, [one file][deskdive-gate] holds a word list (delete, send, pay and similar). It is matched against the
label of the button and the model's own description of the action; typed text is checked for risky shell commands,
and some key combinations such as those with Delete always ask. A click given only as a screen position passes.
So the check depends on the model describing its action honestly (our reading of that file; we did not check
whether other code covers the case). Of the three, only Opensky's
security policy says plainly that a model may follow malicious instructions on a page. divemakeup's
security policy counts indirect prompt injection from screen content, window titles or MCP input that leads to
unauthorized writes or code execution as an in-scope vulnerability (read 2026-12-27).

## Open models and frameworks

| Project | State read 2026-11-19 | Level |
| ------- | --------------------- | ----- |
| [OpenCUA][opencucode] ([paper][opencua-paper]) | MIT-licensed models (7B, 32B, 72B), the AgentNet dataset and tools; the abstract of the current version (v3, 2025-10-04) reports 45.0% for the 72B model on OSWorld-Verified (v1, 2025-08-12, predates the 72B result) | authors' claim |
| [Agent S][agent-s] (Simular) | Apache-2.0 framework; README lists Agent S4 (2026-10-20) and claims 21.3% on OSWorld V2 with an open model, quoting 20.6% for Claude Opus 4.8 and 13.0% for GPT-5.5; the README also claims 72.60% on OSWorld for Agent S3 (2025-12-15) as the first above human performance, and a 2026-08-28 entry saying Simular's production agent Sai tops OSWorld 2.0 with an unexplained "(73%)". The leaderboard file lists Sai with Opus 5 at 41.67% binary and 79.38% partial (no official flag), so the 73% matches neither; we could not reconcile it | vendor claim |
| UI-TARS-desktop (ByteDance) | Apache-2.0 desktop app on UI-TARS models; archived (read-only), about 39,600 stars, last push 2026-10-09 (GitHub API, 2026-11-22). The repo `bytedance/UI-TARS-desktop` is no longer public (GitHub API 404, 2026-12-31) | documented |
| [Qwen-UI-Agent report][qwenui] | Abstract reports 79.5% on OSWorld-Verified and 40.0% partial-progress on OSWorld-v2 (submitted 2026-07-30) | authors' claim |
| [DeepSeek V4.1-Flash-1214][ds-news] | Released 2026-12-14; DeepSeek says it cuts end-to-end task time with parallel tool calls at comparable output lengths, so the gain is fewer round trips and less waiting, not fewer tokens, and that it improves long-horizon computer use. The [model card][ds-card] lists MIT licence for the weights and 763B parameters; the [API model table][ds-pricing] lists `deepseek-flash` with 1M context and 384K maximum output (one shared cell, so unclear whether it is per model). The [computer-use guide][ds-guide] needs this model or later, and describes DeepSeek's own harness (DSH) and an MCP server through which other clients can connect. Benchmarks are vendor numbers, in images we did not read | vendor claim; documented (licence, table) |
| [Nod][nod] (n8n) | Scope note: a personal agent that also drives websites in a browser container, listed here because it acts on apps and sites for the user; whether it works from screenshots was not verified. Apache-2.0 personal agent that runs on your machine with a model you choose; it works Gmail, Calendar, Slack, Notion and websites through a server-side sandbox container and a Chromium browser container, and asks before it acts. README status badge: research preview; created 2026-09-25, about 4,200 stars, latest release `nod-v0.10.0` (GitHub API, read 2026-11-27). The README builds on the Pi agent runtime, agent-browser, Composio and MCP, and runs a trust check on each app action and each website step that can change something. It reports 98% of 226 errands finished (3 runs each) and 0 unsafe actions in those 678 runs, in simulated accounts and sites with one model in October 2026. Whether its browser agent works from screenshots or page structure we did not verify | documented (project); vendor claim (benchmarks) |
| [NOCA][noca] ([docs][noca-docs]; NVIDIA) | Apache-2.0; v0.0.2 (2026-12-23), after v0.0.1 (2026-12-16); 14,408 stars, last push 2026-12-29 (GitHub API, read 2026-12-29). The README calls it an experimental toolkit for researchers: a Go CLI plus a Python agent (planner, executors, assessor) that runs in an NVIDIA OpenShell sandbox and acts on a separate target machine (a Multipass VM or your own machine over SSH) through computer, browser and terminal services; the docs list Windows, Linux (X11 for screen capture) and macOS controllers. No model weights are bundled; planning and execution use OpenAI-compatible endpoints. Tool approvals and recorded actions can be inspected. The [agent architecture doc][noca-arch] at v0.0.2 says an assessor checks finished work against the stated requirements, the orchestrator checks that the assessment covers each one and that the evidence it cites exists, and a task is marked succeeded only if every check passes (documented; read 2026-12-29, not tested). The README reports results from NVIDIA's own runs: with Claude Opus 5.5, 88.1% full success (90.8% with partial credit) on OSWorld 1.0, 44.4% (83.0%) on OSWorld 2.1 and 76.4% on 678 of WebArena-Verified's 812 tasks, plus MyPCBench and WeaveBench scores with other models (Claude Opus 4.8 and 4.7, GPT-5.6-sol) (read 2026-12-22). It also links NVIDIA's own [arXiv paper][noca-paper] (2026-12-17) on the harness; we ran nothing and read none of the code. It sits here, not with the desktop apps above, because it is a research harness around a separate target machine rather than an app on your own desktop | documented (assessor); vendor claim (benchmarks) |
| [phone-harness][phone-harness] | MIT; 0.3.4 (2026-12-23), 8,020 stars (GitHub API, read 2027-01-02). Lets Claude Code, Codex or another agent scroll, tap, type and read a real phone with nothing installed on it: an Android over adb (screenshots and input, text from the accessibility tree), an iPhone through Apple's iPhone Mirroring on a Mac read with Apple's Vision OCR (Windows and Linux are experimental), or hosted phones in Phone Harness Cloud (the README puts cloud Android emulators on a $20 plan and asks a $20 refundable deposit per reserved cloud iPhone, read 2027-01-02); its MCP server covers only the cloud phones. The README says OCR sees text, not icons. The cloud is advertised as "Hosted iPhones and Androids with stealth, real numbers, 2FA, and unlimited devices"; compare [Doublespeed](#doublespeed-social-accounts-run-by-agents-on-real-phones-read-2026-12-27) | documented |
| [terminal-mac][terminal-mac] | MIT; v0.2.0-6 (2026-11-03), 3,199 stars, last push 2026-12-05 (GitHub API, read 2027-01-02). The README calls it an early release candidate: self-signed, not notarised, with live guest acceptance on a clean Mac still pending. Runs a separate macOS guest under Apple Virtualization on an Apple silicon Mac; a helper inside the guest captures its screen and posts input, and the agent works through MCP tools (`screenshot`, `click`, `drag`, `scroll`, `type`, `key`, `status`) and a skill, also packaged as a Claude Code plugin. The README says the tools never touch the host desktop, but also that default NAT networking can reach services on the host or local network and that the guest is not a network-isolated or hardened environment for hostile code (`--offline` removes the network) | documented |

We read none of the weights or code; scores are as reported (the Nod figures are n8n's own, from its README). "First above human" and "SOTA" are
the vendors' words and are not independently verified.

## CUA-S1: small decision models from Cua

[Cua][cua] (`trycua/cua`, 33,797 stars, `gh api` read 2026-12-03) is a computer-use infrastructure repository (driver, local VMs,
shared "Spaces"); its README's Licensing section puts the SDK, CLI and daemon under MIT, but Cua Spaces and Cua Driver Bench
are source-available under FSL-1.1-MIT. Its README also presents **CUA-S1**, a family of small, specialised "System 1" models for fast, bounded GUI
decisions such as which value belongs in a form field. Its benchmark, `libs/cua-bench-s1`, is narrow: a model scores a closed,
pre-enumerated set of (element, action) options for one screen state, not open-ended task completion, so it is not comparable to
the OSWorld numbers below. The README's results table (author-run, read 2026-12-03) shows `cua-s1-4b-0.2` leading on the hard
cross-dataset text split but dropping sharply on the multimodal same-distribution split that the 0.1 models score 1.000 on; no
single headline score is cited here, and third-party figures for CUA-S1 were not verified.

## The OSWorld family

This doc is the home for dated OSWorld scores; the benchmark table in [evaluation-data-resources
§ 2][eval-bench] keeps the description and one top figure and links here.

| Benchmark | What it is | Scores (as of) | Level |
| --------- | --------- | -------------- | ----- |
| [OSWorld][osworld-paper] | 369 real-computer tasks; paper v1 2024-04-11 | Humans above 72.36%, best model then 12.24% (2024-04-11) | paper |
| OSWorld-Verified | The original tasks with community-reported fixes, announced 2025-07-28 on the [OSWorld site][osworld-site]; the site notice dated 2026-06-26 points to 2.0 as the latest version | The site's published [results workbook][osworld-verified-xlsx] (1,076 rows, newest row dated 2026-08-01, read 2026-11-19) lists, by success rate at a 100-step budget: Intelligence-Indeed Agent 90.19% (2026-07-25, uses coding actions), claude-fable-5 85.96% and claude-opus-5 83.39% (both 2026-08-01, no extra coding or a11y tree), Pointer Agent with Opus 4.7 83.64%. The workbook has no official or verified column, so the review status of each row is unknown to us. Earlier claims: OpenCUA-72B 45.0% (authors' claim, 2025-10-04); Qwen-UI-Agent 79.5% (authors' claim, 2026-07-30) | leaderboard file (rows as listed) |
| [OSWorld 2.0][osworld2] | 108 long-horizon workflows, humans take a median of about 1.6 hours; paper v2 2026-07-13 reports Claude Opus 4.8 at 20.6% binary and 54.8% partial, GPT-5.5 near 13% | The site's [results file][osworld2-json] (reported `updatedAt` 2026-11-14, read 2026-11-19), 500-step default. Official end-to-end rows: Claude Opus 5 at max reasoning 44.33% binary / 77.67% partial on the full set (release v2.1), and 48.65% / 79.2% on the "offline" subset; MuseSpark 1.3 39.25% full. Rows without the official flag: Darwinx with Opus 4.8 44.44% / 75.97% (Salesforce AI Research, paper-linked), Sai with Opus 5 41.67% / 79.38% (Simular). Agent S4's 21.3% claim (README, 2026-10-20) predates these rows | paper; leaderboard file (official flag as given) |

Our reading: the Verified and 2.0 scores measure different task sets and are not one trend. The
2.0 best moved from about 20% in the paper to above 44% in the file within months, so quote a 2.0
figure only with its release version, model, reasoning setting and official flag. We did not rerun
anything. Related benchmarks from the 2026-09/10 paper wave, all single-paper results:

- [OSWorld-Science][osworld-science] (2026-09-30): 146 tasks in scientific software; the authors
  report that strong VLMs with a strong harness still struggle (paper).
- [cua-speedrun][cua-speedrun] (2026-09-30): standardises speed and cost measurement across four
  CUA benchmarks; reports that no model family leads every metric and open-weight models do not yet
  reach the frontier (paper).
- [VeriCUA][vericua] (2026-10-29, marked work in progress): treats task-completion verification as
  agentic exploration; relevant because verifier quality bounds every score above (paper).

## Pixels versus accessibility tree

| Observation | Strength | Weakness | Evidence |
| ----------- | -------- | -------- | -------- |
| Screenshot only | Works on any app, no OS integration; the OSWorld authors call it the long-run goal | In 2024 the weakest setting (GPT-4V 5.26%); coordinate errors | [OSWorld paper][osworld-html] Table 5, section 4.2 |
| Accessibility tree only | Exact element handles; in 2024 it led (GPT-4 12.24%) | Trees can reach tens of thousands of tokens; not always exposed by apps | same |
| Screenshot plus tree | Combines both; no clear winner across models in 2024 | Larger context | same |
| Set-of-Mark overlays | Numbered boxes ease grounding | Dense OS elements added noise for one model | same |

The 2024 numbers are old models and old data; they show the trade-off shape, not a current
ranking. In the docs read here, Claude and Gemini describe screenshot-driven loops with model-predicted
coordinates, and OpenAI's loop returns screenshots too (our reading: screenshot-centred). The counter-design is accessibility-only tooling such as
[agent-desktop][agent-desktop], described in the [scraping catalog][scrape-agent-desktop]. A 2026
paper, [Towards Safe Autonomy for Computer Use][sacua], uses the tree differently: it derives
deterministic rules from it to separate trusted screen regions from untrusted ones, and reports an
attack success rate of zero on its own evaluation (paper abstract, not reproduced). Our reading:
pixels buy generality, trees buy precision and a trust signal; hybrid is the likely direction but
we found no current head-to-head across vendors.

### App bridges instead of screens: Blender and Bonsai (checked 2026-11-24)

A third option skips the screen and the tree: an MCP (Model Context Protocol) server talks to the application's own
scripting API. [MCP for Blender][blender-mcp] (`ahujasid/mcp-for-blender`, formerly
`blender-mcp`; MIT, 35,524 stars, last push 2026-11-18, GitHub API 2026-11-24) is the widely used
example. A Blender add-on opens a local socket and the MCP server sends commands to it; the README
lists nine tools, led by `execute_blender_code` ("Run Python in your live Blender"), plus scene
inspection, viewport images and asset import. Its own warnings: the tool runs arbitrary Python, and
the socket "has no authentication or encryption", so it should stay on `localhost`. It also records
a minimal anonymous usage event by default; content collection is opt-in (README).

[Bonsai][bonsai-docs] is the add-on for IFC (Industry Foundation Classes, the open building information modelling, or BIM, exchange standard) in Blender, part of
[IfcOpenShell][ifcopenshell] (repo 2,988 stars; Bonsai's folder is GPL-3.0, the libraries LGPL-3.0;
latest stable release `bonsai-0.9.0`, 2026-09-29). Its docs landing page mentions no AI or MCP feature (read
2026-11-24). Two small community MCP bridges add IFC tools on top of the Blender
pattern; both are early, with about 70 stars each:

- [Bonsai_mcp][bonsai-mcp] (MIT, last push 2026-09-06): a fork of the Blender MCP server that keeps
  its code-execution tool and adds IFC inspection tools (project info, entities, properties, spatial
  structure, relationships, quantities).
- [ifc-bonsai-mcp][ifc-bonsai-mcp] (MIT, last push 2026-07-10): claims over 50 tools for IFC
  analysis and parametric creation, and a local RAG (retrieval-augmented generation) index over the IFC and IfcOpenShell docs
  (vendor claim, not tested here).

The same app-API route appears in [CLI-Anything][cli-anything] (a generated CLI per app, Blender via
`bpy`). For evaluation, [IFC-MCQ][ifc-mcq] (arXiv, submitted 2026-10-21) generates multiple-choice
benchmarks from IFC files and tests two agent set-ups using tool- and code-based retrieval. On the same
890 items, the fixed-tool agent beat the code-writing agent for four of five models (gemma-3-27b-it
84.2% against 65.1%, qwen3.6-27b 98.7% against 95.7%); deepseek-v4-flash was the exception (95.8% tool,
97.5% code). With no IFC file at all, four models (one not in the comparison above) still answered
37.0% to 49.7% of those items from the question and options alone. The authors note that
generation and verification share IfcOpenShell and that the 17 tools were designed around the question
taxonomy; the code is unreleased, due on PyPI under Apache 2.0 "upon acceptance" (paper, read
2026-12-27). Our
reading: an app bridge gives exact, scriptable control without coordinate errors, but its main tool is
code execution in the user's live session, so the [Safety](#safety) guidance applies at least as
strongly as for screen agents. Vendor BIM servers (Archicad, Allplan, Vectorworks) are in [Business API integrations][cc-biz-eng]; the BIM tools and benchmarks in depth are in the [BIM landscape][cax-bim].

## Safety

- **Anthropic (documented):** use a dedicated VM or container with minimal privileges, keep
  sensitive data and logins away from the model, limit internet access to an allowlist, and have a
  human confirm consequential decisions. The docs warn Claude may follow commands found in
  webpages or images, and say classifiers scan screenshots for prompt injection and steer the
  model to check with the user; users can opt out by contacting support.
- **OpenAI (documented):** isolated browser or VM, allow lists, untrusted screen content, no
  credentials on screen, confirmation for consequential actions, step/time/cost limits, and
  verification of actual outcomes. Pending API safety checks can halt a run.
- **Google (documented):** per-step `safety_decision` with seven policy categories; injection
  screening is opt-in.
- **Gap (our reading):** all three keep the final defence at the application level (sandbox plus
  confirmation). Desktop products like Claude Desktop, Skydive and its open-source lookalikes give up that
  isolation for convenience; pausing, stopping and confirming are what is left. A faster agent also leaves less
  time to notice a mistake, so use a separate account or machine for anything sensitive.
- **Evidence of the risk:** screen-borne injection is catalogued with benchmarks in the
  [agentic AI vulnerability landscape][vuln-landscape] (VPI-Bench, WASP); not repeated here.

### Doublespeed: social accounts run by agents on real phones (read 2026-12-27)

[Doublespeed][doublespeed-home] sells TikTok and Instagram automation on real US phones; its homepage also names Facebook. Its [docs][doublespeed-docs] say it "runs social accounts on real phones in the US and posts the content you give it": each account has a slot on a physical phone ("not a simulator or an emulator"), warms for 7 days, then posts, and "The phone does the scrolling, liking, following and posting." An account costs $150 a month per the docs (read 2026-12-27); the homepage says pricing depends on how many accounts you run. The homepage says "Accounts scroll, swipe, comment, warm up, and engage like real users." and "AI does the heavy lifting, humans add the final 5% that makes platforms trust it's real."

- **Agent interface:** a Model Context Protocol (MCP) server at `https://doublespeed.ai/api/mcp` with account sign-in and no API key; tool groups include trend research, media generation and posting, limited to 20 paid and 30 write calls per user per minute ([setup][doublespeed-mcp], [tools][doublespeed-mcp-tools]).
- **Terms** ([last updated December 18, 2026][doublespeed-tos]): section 1(e) bars using the services for material that "constitutes spam, coordinated inauthentic behavior, artificial engagement, engagement farming, vote manipulation, or the purchase or sale of accounts, followers, likes, or engagement". Section 1(f) makes the customer "solely responsible for determining and satisfying all applicable disclosure, labeling, and transparency obligations", naming the US Federal Trade Commission (FTC) rules, platform labels and Article 50 of the EU AI Act among others.
- **TikTok's rule** ([Integrity and Authenticity][tiktok-integrity], effective September 24, 2026): "We strictly prohibit automation tools, scripts, or other tricks designed to bypass our systems."
- **Press reports** (their claims, not checked by us):
  - 404 Media, [2025-10-24][doublespeed-404-launch]: described the pitch as an astroturfing bot service.
  - 404 Media, [2025-12-17][doublespeed-404-hack]: a hacker gained control of a 1,100-phone farm; accounts promoted products "often without the required disclosure that these are advertisements".
  - Observer, [2026-01-04][doublespeed-observer]: Andreessen Horowitz (a16z) invested $1m in October, per the piece; users pay up to $7,500 a month.
  - 404 Media, [2026-04-13][doublespeed-404-hack2]: a hacker compromised a backend system, "at least the second time".
  - Inc., [2026-07-02][doublespeed-inc]: the phones run from a house in Los Angeles.

## Paper leads

| arXiv | Outcome |
| ----- | ------- |
| [2609.39903][osworld-science] | Cited (benchmark) |
| [2609.40284][cua-speedrun] | Cited (speed and cost) |
| [2610.18508][sacua] | Cited (trust separation via accessibility tree) |
| [2610.40578][vericua] | Cited (verification) |

## Open items

- The OSWorld-Verified workbook has no official or verified column and was read from one
  download; re-read the live leaderboard before quoting a rank. The Sai "(73%)" README figure is
  unreconciled.
- OpenAI Operator/ChatGPT agent status and the Gemini model GA state were not verified.

## Not included

Projects like these that miss the adoption bar (stars and dates from the GitHub API, 2026-12-18, unless a row gives a later date).

| Name | Reason | Date | Link |
| ---- | ------ | ---- | ---- |
| icode-dive | 560 stars, created 2026-12-15. Reassess: 1,000 stars or a named independent user | 2026-12-18 | [repo][nd-icode] |
| localdive | 414 stars, created 2026-12-15. Reassess: 1,000 stars or a named independent user | 2026-12-18 | [repo][nd-local] |
| open-skydive (Valen-Team) | 353 stars, created 2026-12-15. Reassess: 1,000 stars or a named independent user | 2026-12-18 | [repo][nd-valen] |
| dexter (Steelman-Labs) | 300 stars, created 2026-12-10; a computer-use model with its tooling. Reassess: 1,000 stars, a named independent user or a benchmark others can repeat | 2026-12-18 | [repo][nd-dexter] |
| opendive, OpenSkydive (nafisfaysal), openSkydive (ThinkFlowLab), open-skydive (Rikinshah787) | 169, 159, 112 and 34 stars, created 2026-12-14 or 15. Reassess: 1,000 stars or a named independent user | 2026-12-18 | [1][nd-opendive] · [2][nd-nafis] · [3][nd-think] · [4][nd-rikin] |

## Sources

| Source | Content |
| ------ | ------- |
| [Claude computer use tool docs][claude-cu] | Versions, models, headers, limits, security (read 2026-11-19) |
| [Claude Code desktop docs][claude-desktop] · [CLI computer use][claude-cli-cu] | Desktop computer use: Code tab plans (Team and Enterprise in public beta), macOS 14, permission tiers, not sandboxed; the CLI on a Mac (read 2026-12-18) |
| [agent-desktop][agent-desktop] | Accessibility-tree desktop CLI; latest release v1.4.1 published 2026-12-09 (GitHub API, 2027-01-02) |
| [Claude Help Center release notes][claude-release-notes] | 2026-03-23 launch entry and 2026-11-20 Team and Enterprise beta entry (read 2026-11-29) |
| [Cowork enterprise analysis][cowork-ent] | Existing corpus coverage of Cowork |
| [Let Claude use your computer in Cowork][claude-cowork-cu] | Desktop computer use, permissions, background mode, no-sandbox statement, Team and Enterprise beta (read 2026-12-18) |
| [DeepLearning.AI course page, Wayback capture][dlai-cu-capture] | Level, length, counts, instructor, update date and topic list of the *Building toward Computer Use with Anthropic* short course; captured and read 2026-12-12; summarised, not quoted (the site's terms allow personal, non-commercial use only) |
| [MCP for Blender][blender-mcp] | Socket add-on, nine tools, code-execution and socket warnings, telemetry defaults (README; GitHub API 2026-11-24) |
| [Bonsai docs][bonsai-docs] · [IfcOpenShell][ifcopenshell] | Bonsai Studio as the IFC authoring add-on; licences from the `COPYING` files; release `bonsai-0.9.0` (GitHub API 2026-11-24) |
| [Bonsai_mcp][bonsai-mcp] · [ifc-bonsai-mcp][ifc-bonsai-mcp] | Community IFC MCP bridges (READMEs; GitHub API 2026-11-24) |
| [IFC-MCQ][ifc-mcq] | Multiple-choice benchmarks generated from IFC files for LLM agents (abstract, read 2026-11-24); tool-vs-code and no-file results, stated limits, code status (PDF, read 2026-12-27) |
| [BIM landscape][cax-bim] | BIM tools and benchmarks, copied from the estate's CAx verification project agentic-cax-gauge (read 2026-12-27) |
| [OpenAI computer use guide][openai-cu] | Loop, safety guidance |
| [Gemini computer use][gemini-cu] | Actions, safety decisions |
| [NOCA repository][noca] · [docs][noca-docs] | Licence from the LICENSE file, version, stars and last push (GitHub API, read 2026-12-29); [agent architecture doc][noca-arch] at v0.0.2 (read 2026-12-29); architecture, controllers, supported targets and the benchmark figures from the README and docs overview (read 2026-12-22); [arXiv 2612.29645][noca-paper] abstract page (read 2026-12-22) |
| [OpenAI Skydive announcement][skydive] · [feature page][skydive-help] · [help article][skydive-faq] · [system card appendix][skydive-card] | Speed claims, limits, credits, controls, data handling, safety tests (read 2026-12-18) |
| [Codex background computer use][codex-bg] · [Perplexity Personal Computer][pplx-pc] · [Windows experimental agentic features][win-agent] | Where each product acts, controls, availability (read 2026-12-18) |
| [Freefall][freefall] · [Opensky][opensky] · [DeskDive][deskdive] | README, security policy, licence files, GitHub API; for DeskDive also `src/control/gate.rs` at commit 75aff0b (read 2026-12-18) |
| [Dive Makeup][divemakeup] | README, security policy, licence file, GitHub API (read 2026-12-27) |
| [DeepSeek V4.1-Flash-1214 news][ds-news] · [model card][ds-card] · [model table][ds-pricing] · [computer-use guide][ds-guide] | Parallel tool calls, licence, size, context and output figures, requirements (read 2026-12-16) |
| [9to5Mac on Apple's agent listing][apple-9to5] · [TechTimes][apple-techtimes] | Secondary reports of an Apple agentic-AI job listing and Gurman's timing (read 2026-11-30) |
| [Apple job listing 200695488-0836, archived 2026-11-20 00:26 UTC][apple-job-capture] · [same address, 06:36 UTC][apple-job-gone] | Listing text, which sits in the capture's page data and may not display; then the withdrawal notice. The live page, `jobs.apple.com/en-us/details/200695488-0836`, returns 404 (read 2026-12-16) |
| [Xcode 26.3 newsroom post][apple-xcode] · [Xcode 26.3 release notes][apple-xcode-notes] | Xcode agent hosting and MCP (first-party, read 2026-11-30) |
| [OSWorld paper][osworld-paper], [HTML][osworld-html] | Original benchmark, observation-type results |
| [OSWorld site][osworld-site], [Verified workbook][osworld-verified-xlsx], [OSWorld 2.0][osworld2], [2.0 results file][osworld2-json] | Verified announcement and results, 2.0 results |
| [OpenCUA][opencucode], [paper][opencua-paper] | Open models, 45.0% claim |
| [Agent S][agent-s] | README claims, dated |
| UI-TARS-desktop repo, no longer public (GitHub API 404, 2026-12-31) | Archived repo |
| [Qwen-UI-Agent][qwenui] | OSWorld-Verified claim |
| [n8n Nod][nod] | README, LICENSE and release (GitHub API, read 2026-11-27) |
| [OSWorld-Science][osworld-science], [cua-speedrun][cua-speedrun], [Safe Autonomy][sacua], [VeriCUA][vericua] | 2026 paper leads |
| [trycua/cua][cua] and `libs/cua-bench-s1` README | Repo facts, CUA-S1 description, closed-set benchmark design, author-run results table, read 2026-12-03 |
| Agent desktops across clouds: AWS [WorkSpaces for AI agents GA][aws-ws-ga], [Linux and Windows 11][aws-ws-linux], [FAQ][aws-ws-faq], [AgentCore Browser][aws-agentcore-browser], [Nova Act GA][aws-nova-act] and [product page][aws-nova-act-page], [Nova pricing][aws-nova-pricing]; Google Cloud [Computer Use sandbox][gcp-cu-sandbox], [Agent Compute Engine][gcp-ace], [Cloud Workstations][gcp-workstations]; Hetzner [home][hetzner-home], [Cloud][hetzner-cloud], [Inference API][hetzner-inference-api], [docs][hetzner-docs] | Products, status, billing and isolation wording (read 2026-12-24) |
| [Doublespeed home][doublespeed-home] · [docs][doublespeed-docs] · [MCP setup][doublespeed-mcp] · [MCP tools][doublespeed-mcp-tools] · [terms][doublespeed-tos] | Product, $150 a month per account, MCP endpoint and rate limits, terms 1(e) and 1(f) (read 2026-12-27) |
| [TikTok Integrity and Authenticity][tiktok-integrity] | Rule against automation tools, effective September 24, 2026 (read 2026-12-27) |
| 404 Media ([2025-10-24][doublespeed-404-launch], [2025-12-17][doublespeed-404-hack], [2026-04-13][doublespeed-404-hack2]) · [Observer][doublespeed-observer] · [Inc.][doublespeed-inc] | Press reports on Doublespeed; secondary, their claims (read 2026-12-27) |
| [phone-harness][phone-harness] · [terminal-mac][terminal-mac] | READMEs, `LICENSE`, releases and stars via `gh api` (read 2027-01-02) |

[claude-cu]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
[claude-release-notes]: https://support.claude.com/en/articles/12138966-release-notes
[claude-cowork-cu]: https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork
[openai-cu]: https://developers.openai.com/api/docs/guides/tools-computer-use
[gemini-cu]: https://aistudio.google.com/docs/computer-use
[skydive]: https://openai.com/index/meet-skydive/
[skydive-help]: https://learn.chatgpt.com/docs/features/skydive
[skydive-faq]: https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac
[skydive-card]: https://deploymentsafety.openai.com/gpt-6-1-terra/skydive
[codex-bg]: https://openai.com/index/codex-for-almost-everything/
[pplx-pc]: https://www.perplexity.ai/help-center/en/articles/14659663-what-is-personal-computer
[win-agent]: https://support.microsoft.com/en-us/windows/ai/ai-features/experimental-agentic-features
[freefall]: https://github.com/walidboulanouar/freefall
[opensky]: https://github.com/saadkamal/opensky
[deskdive]: https://github.com/lymvista/DeskDive
[deskdive-gate]: https://github.com/lymvista/DeskDive/blob/75aff0b9a1c6b59b391aae12839881ed974a10f8/src/control/gate.rs
[nd-icode]: https://github.com/icodehq/icode-dive
[divemakeup]: https://github.com/web-casa/divemakeup
[nd-local]: https://github.com/EschatiaLabs/localdive
[nd-valen]: https://github.com/Valen-Team/open-skydive
[nd-dexter]: https://github.com/Steelman-Labs/dexter
[nd-opendive]: https://github.com/zicojiao/opendive
[nd-nafis]: https://github.com/nafisfaysal/OpenSkydive
[nd-think]: https://github.com/ThinkFlowLab/openSkydive
[nd-rikin]: https://github.com/Rikinshah787/open-skydive
[ds-news]: https://api-docs.deepseek.com/news/news261214/
[ds-card]: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
[ds-pricing]: https://api-docs.deepseek.com/quick_start/pricing
[ds-guide]: https://api-docs.deepseek.com/guides/computer_use
[ms-cua]: microsoft-agent-stack-analysis.md#computer-using-agents
[osworld-paper]: https://arxiv.org/abs/2404.07972
[osworld-html]: https://arxiv.org/html/2404.07972v2
[osworld-site]: http://osworld-v1.xlang.ai/
[osworld2]: https://arxiv.org/abs/2606.29537
[opencucode]: https://github.com/xlang-ai/OpenCUA
[opencua-paper]: https://arxiv.org/abs/2508.09123
[agent-s]: https://github.com/simular-ai/Agent-S
[qwenui]: https://arxiv.org/abs/2607.28227
[noca]: https://github.com/NVIDIA/NOCA
[noca-docs]: https://docs.nvidia.com/noca/docs/overview
[noca-paper]: https://arxiv.org/abs/2612.29645
[noca-arch]: https://github.com/NVIDIA/NOCA/blob/v0.0.2/agent/docs/architecture.md
[nod]: https://github.com/n8n-io/nod
[osworld-science]: https://arxiv.org/abs/2609.39903
[cua-speedrun]: https://arxiv.org/abs/2609.40284
[sacua]: https://arxiv.org/abs/2610.18508
[vericua]: https://arxiv.org/abs/2610.40578
[agent-desktop]: https://github.com/vercel-labs/agent-desktop
[scrape-agent-desktop]: ../infrastructure/web-scraping-extraction-landscape.md
[eval-bench]: ../../sdlc-lcm/evaluation-data-resources-landscape.md#2-benchmarks
[osworld-verified-xlsx]: https://osworld-v1.xlang.ai/static/data/osworld_verified_results.xlsx
[osworld2-json]: https://osworld-v2.xlang.ai/static/data/leaderboard/official-results.json
[claude-desktop]: https://code.claude.com/docs/en/desktop.md
[claude-cli-cu]: https://code.claude.com/docs/en/computer-use.md
[cowork-ent]: ../../cc-native/plugins-ecosystem/CC-cowork-plugins-enterprise-analysis.md
[vuln-landscape]: ../../sdlc-lcm/agentic-ai-vulnerability-landscape.md
[blender-mcp]: https://github.com/ahujasid/mcp-for-blender
[bonsai-docs]: https://docs.bonsaibim.org/
[ifcopenshell]: https://github.com/IfcOpenShell/IfcOpenShell
[bonsai-mcp]: https://github.com/JotaDeRodriguez/Bonsai_mcp
[ifc-bonsai-mcp]: https://github.com/Show2Instruct/ifc-bonsai-mcp
[ifc-mcq]: https://arxiv.org/abs/2610.30533
[cc-biz-eng]: ../../cc-native/plugins-ecosystem/CC-business-api-integrations.md#manufacturing-and-industrial-plm-mes-cmms-plc
[cax-bim]: ../cax/bim-landscape.md
[cli-anything]: ../../cc-native/agents-skills/CC-cli-anything-analysis.md
[apple-9to5]: https://9to5mac.com/2026/11/19/report-apple-job-listings-detail-plans-for-autonomous-ai-agents/
[apple-techtimes]: https://www.techtimes.com/articles/331158/20261120/apples-autonomous-ai-agents-coming-mac-2027-based-job-listings-says-analyst.htm
[apple-job-capture]: https://web.archive.org/web/20261120002619/https://jobs.apple.com/en-us/details/200695488-0836/senior-engineering-manager-agentic-ai-proactive
[apple-job-gone]: https://web.archive.org/web/20261120063645/https://jobs.apple.com/en-us/details/200695488-0836/senior-engineering-manager-agentic-ai-proactive
[apple-xcode]: https://www.apple.com/newsroom/2026/02/xcode-26-point-3-unlocks-the-power-of-agentic-coding/
[apple-xcode-notes]: https://developer.apple.com/documentation/xcode-release-notes/xcode-26_3-release-notes
[cua]: https://github.com/trycua/cua
[dlai-cu-capture]: https://web.archive.org/web/20261212163131/https://www.deeplearning.ai/courses/building-toward-computer-use-with-anthropic
[aws-ws-ga]: https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-workspaces-ai/
[aws-ws-linux]: https://aws.amazon.com/about-aws/whats-new/2026/11/workspaces-ai-agents-linux-windows-11/
[aws-ws-faq]: https://aws.amazon.com/workspaces/ai-agents/faqs/
[aws-agentcore-browser]: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/browser-tool.html
[aws-nova-act]: https://aws.amazon.com/about-aws/whats-new/2025/12/build-automate-production-ui-workflows-nova-act/
[aws-nova-pricing]: https://aws.amazon.com/nova/pricing/
[aws-nova-act-page]: https://aws.amazon.com/nova/act/
[gcp-cu-sandbox]: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/computer-use
[gcp-ace]: https://cloud.google.com/blog/topics/ai-infrastructure/introducing-agent-compute-engine-and-expanded-agent-governance
[gcp-workstations]: https://docs.cloud.google.com/workstations/docs/overview
[hetzner-home]: https://www.hetzner.com/
[hetzner-cloud]: https://www.hetzner.com/cloud/
[hetzner-inference-api]: https://www.hetzner.com/ai/inference-api/
[hetzner-docs]: https://docs.hetzner.com/
[doublespeed-home]: https://doublespeed.ai/
[doublespeed-docs]: https://doublespeed.ai/docs
[doublespeed-mcp]: https://docs.doublespeed.ai/mcp
[doublespeed-mcp-tools]: https://docs.doublespeed.ai/mcp/tools
[doublespeed-tos]: https://doublespeed.ai/tos
[tiktok-integrity]: https://www.tiktok.com/safety/en/policies-and-engagement/integrity-authenticity
[doublespeed-404-launch]: https://www.404media.co/a16z-backed-startup-sells-thousands-of-synthetic-influencers-to-manipulate-social-media-as-a-service/
[doublespeed-404-hack]: https://www.404media.co/hack-reveals-the-a16z-backed-phone-farm-flooding-tiktok-with-ai-influencers/
[doublespeed-observer]: https://observer.co.uk/news/business/article/1m-boost-for-bot-farm-shows-how-ai-startups-are-outpacing-regulators
[doublespeed-404-hack2]: https://www.404media.co/hacker-compromises-a16z-backed-phone-farm-tries-to-post-memes-calling-a16z-the-antichrist
[doublespeed-inc]: https://www.inc.com/jelinda-montes/never-pay-a-human-again-the-ai-bot-farm-that-wants-to-replace-creators-and-influencers/91368234
[phone-harness]: https://github.com/phone-harness/phone-harness
[terminal-mac]: https://github.com/govijr/terminal-mac
