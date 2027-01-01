---
title: Software Factory Landscape
purpose: Disambiguates three unrelated meanings of "software factory" — historical, DevSecOps-vendor, and agentic-AI — and rubric-scores the agentic implementations with concrete artefacts.
created: 2026-09-30
updated: 2027-01-01
status: assess
---

## What It Is

"Software factory" is reused across three unrelated eras and communities. Conflating them loses the
point of each. This page keeps them apart, then focuses on the third — the one active in this corpus's
agentic-SDLC research ([agentic-sdlc-patterns.md](agentic-sdlc-patterns.md)).

## (a) Historical: two industrial lineages

**Japanese industrial movement.** Hitachi was the first company to adopt the term, in 1969 with its
Hitachi Software Works,
followed by System Development Corporation (1975), then NEC, Toshiba and Fujitsu (1976–1977). Cusumano's
framework traces six phases from the mid-1960s to the late 1980s — basic organization, technology
standardization, process mechanization, then refinement — applying manufacturing-style reuse and
standardization to control-systems, nuclear-reactor and turbine software ([Wikipedia][wp-sf]).

**Microsoft's "Software Factories" methodology (Greenfield & Short, 2004).** A later, distinct lineage:
"a software factory is a software product line that configures extensive tools, processes and content
using a template based on a schema" — factory schemas, reference implementations, DSLs and model-driven
assembly rather than industrial-era process mechanization ([Wikipedia, "Description" section][wp-sf]).
The Apress book chapter "Software Factory Schema: Architecture" (in *Practical Software Factories in
.NET*, Apress, 2006 — metadata via Crossref, `doi.org/10.1007/978-1-4302-0181-6_4`) belongs to this
lineage. The chapter itself is paywalled: `link.springer.com` redirects every request (including the PDF
route) to `idp.springer.com` for institutional login (observed 2026-09-30), so only the DOI metadata
above is citable, not the content.

Wikipedia presents the two as parallel traditions addressing the same problem from different
organizational philosophies, not a single genealogy ([Wikipedia][wp-sf]).

## (b) DevSecOps / defense-vendor framing

Two large vendors reuse the term for their own delivery organizations. Treat both as **self-reported**
marketing framing, not independent evidence.

**Lockheed Martin** describes its "Software Factory" as a DevSecOps-driven engineering operation for
aerospace and defense, embedding security at every stage, using Kubernetes containerization, GitOps
(version-controlled IaC with automated rollback) and microservices, demonstrated on F-35 software
upgrades, Cognitive Mission System Products and the SmartSat platform. Its own framing claims builds "systems in
minutes, not days" — unverified, self-reported ([Lockheed Martin][lockheed]).

**VMware/Broadcom**'s `vmware.com/topics/software-factory` page is a client-rendered single-page app — the
server response is an empty `<div id="root">` with no static body text, so only the page's own
server-rendered `<meta name="description">` is citable as first-party content: "A software factory is an
organized approach to software development that provides software design and development teams a
repeatable, well-defined path to create and update software" ([VMware][vmware]).

## (c) Agentic software factory — the focus

The AI-coding-agent sense: a pipeline where agents write, test, and (in every source below) ship code
under **human gates that stay at specification and merge**, not a fully autonomous "lights-off" system.

**CircleCI** (published 2026-09-18) defines it as "a system for turning engineering intent into
production software through repeatable, increasingly automated workflows," and argues agents move the
bottleneck from writing code to validating it. Concrete practices: inner/outer-loop validation (fast
targeted checks, then full independent verification before merge), test intelligence (selective,
change-scoped testing), short-lived OIDC auth and least-privilege secrets, and CI feedback agents can
read directly through an API (a CircleCI MCP server and CLI) ([CircleCI][circleci]; MCP = Model Context Protocol).

**Augment Code**'s guide defines an agentic software factory as "an agentic software-delivery operating
model in which AI agents write, test, and ship code inside a pipeline whose specifications and merge
approvals stay under human control," identifying verification as "the factory's binding constraint." Its five stages — Intake,
Specification (human-approved before coding: "reviewing a plan takes minutes. Reviewing a 2,000-line pull
request built on a misread requirement takes days"), Build (isolated parallel agent environments),
Verification (automated + human judgment), Shipping (human-owned governance and audit trail) — keep human
gates at spec and ship ([Augment Code][augment]).

**freeCodeCamp**'s Claude Code tutorial gives the same shape concrete tooling: a five-layer stack
(Context, Knowledge, Agent, Workflow, Delivery), a `CLAUDE.md` kept to "100 to 300 lines," reusable
`.claude/skills/<name>/SKILL.md` procedures, seven narrow-scoped subagents (codebase-researcher,
story-writer, spec-writer, backend-builder, frontend-builder, test-verifier,
implementation-validator), hook-enforced gates, and an orchestrator that routes
Explore→Story→Brief→Build→Test→Validate→PR with human approval after the story and technical-brief
stages ([freeCodeCamp][fcc]).

**The `ai-that-works` episodes are conversations, not shipped code.** Each of the four episode
directories (`github.com/ai-that-works/ai-that-works`) also contains an `email.json` (plus, in two of
the four, a stray `Untitled` file or a `whiteboard-1.png` image) alongside `README.md`, `email.md`,
`meta.md` and `transcript.txt` — no source/code files. The repo itself carries no LICENSE file
(`license: null` via the GitHub API, verified 2026-09-30), so nothing here is reusable beyond citation.
Read as design-lens sources, self-reported claims flagged:

- **2026-06-23, "Software Factory for Agent Tools"**: a nightly self-improving loop — an agent attempts a
  task, a second agent analyzes failures ("trophies"), dedupes them, files Linear tickets, and a third
  agent opens PRs validated by CI instead of local runs (self-reported: cuts test cycles from
  15–20 minutes to 2–4). Humans approve findings and direction, not code ([ep. #63][aiw-1]).
- **2026-08-25, "Software Factory Design Patterns"**: a four-layer architecture — Compute, Dev
  Environment, Harness (Claude Code / Codex / Pi), Orchestration — argued as "composition over
  inheritance" over monolithic vendor stacks; notes that no harness yet standardizes lifecycle hooks
  despite protocols like ACP and Agent-User Interaction Protocol (AG-UI) existing ([ep. #71][aiw-2]).
- **2026-09-01, "Code Mode for Extensible Software"** (not Claude Code's experimental Code Mode; see [CC-tools-inventory.md](../cc-native/configuration/CC-tools-inventory.md#code-mode-v21323)): agents write executable code against an API
  instead of many discrete tool calls (bash itself is cited as an existing "code mode"); HumanLayer's
  example edits a YJS CRDT via generated JavaScript sandboxed in QuickJS (not Node.js, filesystem/shell
  access denied) ([ep. #72][aiw-3]).
- **2026-09-08, "Hands-On with Real Builders"**: two named practitioners, both self-reported and without
  a linked repo — Tyler Brown (a HIPAA-compliant chat startup reporting ARR growth from roughly $270K to
  $400K over three months after restructuring around agents and a plan-do-verify loop) and Cole Murray
  (maintainer of "Open Inspect," described as an open-source background-agent system deployed at
  companies with up to 500 engineers; no repository link is given in the episode)
  ([ep. #73][aiw-4]). A public repo of that name exists, [`open-inspect/background-agents`][open-inspect], but the episode does not link it, so tying the two together is our inference.

**HumanLayer's dissent: "Why Software Factories Fail" (`wsff.md`, Dex Horthy).** First published
2026-07-22 in `github.com/humanlayer/advanced-context-engineering-for-coding-agents` (also unlicensed —
`contents/LICENSE` 404s, verified 2026-09-30; not the same document as this repo's separately-cited
[ACE-FCA blog post][hlyr-ace-xref], by the same author but a different piece). It defines a 2022 baseline
"software factory" as people deciding, tracking, implementing, reviewing by PR, shipping, monitoring and
feeding user input back in a loop, and a "lights-off factory" as that same loop with human code review
removed. Its central argument: current coding models optimize for passing tests (a seconds-scale signal)
while codebase maintainability erodes over weeks or months, because "there is no penalty for eroding
codebase maintainability" in how these models are trained or rewarded — so a fully autonomous factory
degrades a codebase even while every generated test passes. Its proposed alternative keeps a human-in-the
loop across four phases (Product Requirements → System Architecture → Program Design → Vertical Slices),
claiming (self-reported, unbenchmarked here) 2–3x faster delivery without the quality loss
([wsff.md][wsff]).

**Cloudflare's Astro issue triage — the concrete production case.** Published 2026-08-04: an automated
pipeline of isolated subagents running in GitHub Actions, driven as a label-based state machine through
four phases — reproduce (clone and confirm), diagnose (instrument and log), verify (cross-check tests,
comments, docs), fix (convert the reproduction into a failing test, then a patch). A found fix generates
a preview build via `pkg.pr.new`, posts findings to the issue, and opens a PR once a human confirms.
Reported result (first-party operator observation, not a benchmark): open issues fell from over 200 to
roughly 30, on track for the repository's first zero-open-issue month in 5+ years. Cloudflare generalized
the pipeline into two artefacts: **Flue**, described on its own site as "The Open Agent Framework" for
durable, resumable TypeScript agents — its own site links a public GitHub repo
([`github.com/withastro/flue`][flue-repo], Apache-2.0, ~8,400 stars as of 2026-09-30); unlike
triagebot-action it has not yet been rubric-scored here; and **triagebot-action**
(`github.com/withastro/triagebot-action`), a real, forkable GitHub Action other teams have adopted — no
LICENSE file (`license: null`, 220 stars, last pushed 2026-08-28), rubric-scored below
([Cloudflare][cf-astro]).

**Anthropic's own source-control migration — the vendor's own internal case.** Published 2026-10-13
(updated 2026-10-15): Anthropic's engineering blog reports that daily merged code changes to its monorepo
rose from "around 2,500 code changes merged per day" in May 2026 to "over 30,000 per day" by September
2026, and that it fully migrated the monorepo off git, in five months, to an in-house version control
system called **Scion**. The post frames this as the same bottleneck shift the sources above argue for,
stating "The bottleneck, now, is all of the developer infrastructure built for human scale: source
control, builds, and CI" — infrastructure that could not keep up once agents, not humans, were
generating most of the diffs; it also cites on the order of 25 million code checkouts per day for CI.
Alongside Scion,
Anthropic built a code-review surface (**Antique**) and a source-control IAM system in the same window.
Scion is explicitly scoped as a monorepo-specific replacement, not a general git substitute, and no
rubric row is added here: this is vendor-reported internal tooling with no independently verifiable
shipped artefact (unlike triagebot-action above) ([Anthropic][anthropic-scion]).

Design lens — Lindenberg's *What Agents Can't Promise* reads one sentence of that post as the open
question for any team running parallel agents. Anthropic says it could not replicate the usual global
lock on a merge queue at this volume, so it invested in post-merge and pre-deploy testing and in
automated bisect-and-revert pipelines (documented in the post; the post does not describe how they
work or what triggers a revert). Lindenberg's point, a practitioner claim: a clean merge and a green
main are separate checks, because two correct changes can combine into a failing build, so a green
main becomes a state to restore rather than a guarantee. His suggested minimum, which is his own
advice and not Anthropic's: CI moves a "last green" ref only after the combined tests pass, new agent
work starts from that ref instead of the branch tip, reverts are automatic, capped and gated by a
credential the agents do not hold. As one open-source illustration he cites the `git-ai` server and
its `graft-verify` verifier ([README and VERIFY.md][git-ai], read 2026-11-23): the verifier tests the
new tip and, on a pass, moves a green ref by compare-and-swap; on a failure it reruns once, then
bisects, and reverts only if the operator enabled it. The repo has 1,005 stars, pushed 2026-11-22, and
`gh api` reports its licence as unasserted (no licence identified), so treat it as an example of the
pattern, not a recommendation (`gh api`, 2026-11-23). Source: LinkedIn, 2026-10-25, single source for the
framing.

**The 2026 company wave: named in-house or open-sourced pipelines.** Several companies now describe a named agent pipeline for their own code, each first-party (fetched 2026-11-14; Stripe Part 2 read 2026-11-19):

- **Stripe Minions**: "Stripe’s homegrown coding agents. They’re fully unattended and built to one-shot tasks." Part 1 reported "over a thousand pull requests merged each week" that are "completely minion-produced"; Part 2 (published 2026-02-19) updates this to "Over 1,300 Stripe pull requests (up from 1,000 as of Part 1) merged each week", still human-reviewed with no human-written code. The agent loop runs on a fork of Block’s goose ([Part 1][minions]; [Part 2][minions2]). Vendor claim, self-reported; see the evidence subsection below for the pipeline's CI and review limits.
- **Ramp Inspect** (2026-10-27): in the past month "99% of our engineering, design, and product teams used Inspect, and Inspect now accounts for 74% of merged PRs" ([Ramp][inspect]). An unaffiliated open-source take, `open-inspect/background-agents` (MIT), describes itself as "inspired by Ramp’s Inspect" ([repo][open-inspect]).
- **WorkOS Horizon** (2026-05-06): "an internal code factory" that spawns long-running agent sessions in a cloud sandbox on external events; "no code gets merged without explicit human approval" ([WorkOS][horizon]).
- **OpenAI Symphony**: an open-source orchestrator that "turns a project-management board like Linear into a control plane for coding agents"; OpenAI writes that among some teams "we saw the number of landed PRs increase by 500% in the first three weeks" ([OpenAI][symphony]; [`openai/symphony`][symphony-repo], Apache-2.0).
- **Delinea (StrongDM) Software Factory**: agents "generate code, validate it against real-world behavior, and iterate until it converges, without hand-tuning or human review" — "validation replaces code review" ([Delinea][delinea]). Delinea announced its acquisition of StrongDM on 2026-03-05 ([press release][delinea-news]). Its agent spec is open: [`strongdm/attractor`][attractor] (Apache-2.0), "a non-interactive Coding Agent sufficient for use in a Software Factory".
  StrongDM's own [factory page][strongdm-factory] (Justin McCarthy, co-founder and CTO, 2026-02-06) explains what replaces the review. *Scenarios* are end-to-end user stories, often stored outside the code base so that the agent cannot rewrite or game them, like a holdout set in model training. *Satisfaction* is the share of observed runs through all scenarios that likely satisfy the user, judged by a model. A *Digital Twin Universe* of behavioural copies of Okta, Jira, Slack, Google Docs, Drive and Sheets lets thousands of scenarios run per hour without touching the live services. The page gives no defect or incident figures. Vendor claim, self-reported.
- **Templates**: Vercel Labs’ [`eve-software-factory-template`][eve] (MIT) describes itself only as "Meet Foreman, an eve Software Factory"; its README was not reviewed here.

Three further entries are not in-house pipelines (the first two read 2026-12-04, Roast 2026-12-18):

- **AWS AI-DLC** ([`awslabs/aidlc-workflows`][aidlc], MIT-0 per `gh api` and the README badge): a harness-neutral ruleset and installer (`aidlc` command) that steers a coding agent through a staged workflow from requirements to code, with approval gates before it moves on. The README lists Claude Code, Kiro, Codex CLI, Cursor, opencode and GitHub Copilot as supported harnesses. Version 2.11.5 released 2026-11-25, 6,413 stars (`gh api`, read 2026-12-04). Documented, not independently evaluated; no outcome data read.
- **Entire** ([blog by its CEO Thomas Dohmke][entire], 2026-10-26): a Git forge pitched for agent and human collaboration, with "Trails" (a pull-request replacement where review agents score each push on configurable evals and merge gates), Git hosting (native or GitHub mirror) and open-source memory plugins for agent sessions. The post says these are available now; it states no pricing, no licence for the core platform, and its performance figures are its own push-speed claims. Vendor claim, single first-party source, nothing hands-on verified here.
- **Roast** ([`Shopify/roast`][roast], MIT): a Ruby domain-specific language for workflows that mix fixed steps with model calls. Its building blocks ("cogs") include `chat` (a plain model call), `agent` (a coding agent in the working directory; the Pi CLI by default, Claude Code supported), `ruby`, `cmd`, `map` and `repeat`. Defaults come from the environment variables `ROAST_DEFAULT_AGENT_PROVIDER` and `ROAST_DEFAULT_CHAT_PROVIDER`; a workflow's own `config` block wins over them. Version 1.4.1 released 2026-11-10, 1,263 stars (`gh api`, read 2026-12-18). Documented, not tried here.

Vocabulary differs: only Delinea and Vercel’s template use "software factory"; WorkOS says "code factory", and Stripe, Ramp and OpenAI use neither. Only Delinea claims validation replaces human review; Stripe, Ramp and WorkOS keep a human reviewer. The productivity figures are each company’s own, unaudited.

### Economics, failure and verification evidence

Two evidence classes, kept apart. **Company claims** are self-reported, unaudited and unreplicated. **Measured studies** are arXiv papers (abstract pages read 2026-11-19); the abstract is the only part checked here, so sample details beyond it are not claimed. A merged PR is a proxy for output, not for delivered value.

**Company claims (vendor claim, self-reported).**

- **Throughput.** Stripe's weekly merged-PR figure is in the Stripe bullet above. Its pipeline allows one iteration against the full CI suite; after a second push and CI run, the branch goes back to its human operator (the post sets no failure condition at that point) ([Stripe Part 2][minions2]).
- **Cost.** Uber (post dated 2026-08-27): "cost per session is down 52% from its June peak" and cost per 1,000 model requests "down almost 34% from its peak" (the post names no month for that peak; read 2026-12-22), with the model held constant over February to July and cost data starting at end of May; total AI spend "relatively stabilized since April" while weekly active users across agentic offerings (engineers and non-engineers, deduplicated across tools) grew 7x and weekly agentic requests 9.4x over February to August 2026. More than 70% of PRs are "attributed to local or cloud agents" (attribution method not stated), and uReview "handles AI code review for all pull requests" ([Uber][uber-sf]). Cost per session is not cost per merged PR: neither Uber nor Stripe publishes a throughput-per-dollar figure, so that question is open in this corpus.
- **Uber's feedback loops, review rules and benchmark.** A later source, the conference deck ["The Infinite Improbability of Factory Engineering at Uber"][uber-portcon] (PortCon, November 2026; Adam Huda and Ty Smith; slides read 2026-12-11; the [recorded talk][uber-portcon-talk] was not watched, so nothing below comes from it), describes Uber's agent, also named Minion (a different system from Stripe's Minions above). All of it is the company's own account, with figures shown on slides and no method given. Its design principle is to run every check in the fastest loop that can answer it. It names five loops, "from fast to slow": inner (checks before the push, with auto-fix), PR (CI that repairs its own failures), review (AI review), approval (a person, or an automatic stamp for low-risk changes) and merge (main under peak load). Post-merge steps (deploy, end-to-end tests, beta, experiment) sit after them on the same diagram. Per-loop status is mixed: the green approval lane is marked rolling out (about 100 projects enrolled, about 40% of their changes landing through it, per the slide) and the self-repairing main is marked in progress. A fourth part covers three loops for the factory itself: automatic capture of tool "paper cuts", review rules, and a benchmark.
  - **Review rules.** The shipped part is a one-time bootstrap skill that mines a service's past review history into linter rules, checklist items and do-not-flag entries, then opens a draft PR. The part that updates rules on its own is marked beta as of the deck (read 2026-12-11). It mines incidents, bug fixes and past comments. A generator agent makes one small edit to a rule and a second agent attacks it without seeing the generator's reasoning. The rule must then catch the real incident on replay, and a person merges the resulting draft PR. One slide says the replay check catches the incident in 2 of 3 replays and, elsewhere, that this catches twice the past incidents on replay (no baseline or sample size given). A scheduled-loop screen showing a weekly run and a "$5 a run" cost cap appears as an illustration on a slide, not as a stated policy.
  - **UberBench.** An internal model benchmark built from the company's own merged work: start from 1,000+ reviewed, merged PRs; rewrite each as a goal (the description would leak the fix); hide the tests and require them to fail before the fix and pass after; pin the environment and block git history; and apply a gate before grading, so a failed gate scores zero before any judge. The deck says its model ranking mostly agrees with a public benchmark (FrontierCode), though top models are nearly tied on UberBench, and that the same model scores about a third lower on its Java or Python code than on Go. It lists as an open question that the benchmark cannot see a fix better than the one that shipped, and iOS and Android benchmarks as in progress. The cost-governance slide says UberBench is used to pick the best-value model for the managed factory.
- **Cost and model mix.** Bending Spoons' [Q3 2026 results release][bsp-q3] (an earnings release dated 2026-11-19, read 2026-12-08) says that since the start of 2026 it has "increased the number of pull requests per Spooner software engineer more than fourfold while reducing inference cost per pull request by roughly half, and by over 90% from mid-year peak levels". Its in-house harness, "built on open-source components", picks a model per task: self-hosted open-weight models handle "most tasks", and closed-weight models are kept for the most complex or highest-stakes tasks and to supervise the smaller ones. The release gives no engineer count, no absolute cost and no quality or merge measure; its footnote defines a pull request only as a proposal to change code. Uber's bullet above also measures cost from a mid-year peak.
- **Agent share of deployments.** Vercel's [agentic infrastructure post][vercel-agentic] (dated 2026-04-09): "over 30% of deployments were initiated by coding agents" at the time of writing, and "As of September 2026, that share has risen to more than 50%" (read 2026-12-03). The later sentence postdates the publication date, so the page was updated after release; platform-wide counts, no breakdown by agent.

**Measured studies.**

| Question | Study (date) | Finding | Caveat |
|---|---|---|---|
| Base data | [AIDev][aidev], 2026-02-09 | 932,791 agent-authored PRs across 116,211 repositories and 72,189 developers (five agents: Codex, Devin, Copilot, Cursor, Claude Code); curated subset of 33,596 PRs in 2,807 repositories with over 100 stars | Public GitHub only; a dataset, not an outcome measure |
| Throughput at one firm | [Microsoft CLI-agent rollout][ms-cli], 2026-07-01 | Adopters merged "roughly 24% more pull requests", lift persisting over the four-month window | Merged PRs are the authors' own proxy; "tens of thousands of engineers", no exact n in the abstract |
| Review-agent effectiveness | [Code review agents in PRs][cra-study], 2026-04-03 | Of AIDev's 19,450 PRs, 3,109 are in the commented review state; comparing review by agents only with review by humans only, merge rates are 45.20% vs 68.37% (23.17 points lower); 12 of 13 review agents average a signal ratio under 60% | Association, not cause; measures review-agent effectiveness, not throughput; the signal analysis covers only 98 closed agent-reviewed PRs |
| Post-merge maintenance | [Post-merge fate][postmerge], 2026-07-10 | Over 182 repositories overall maintenance rates are similar, but agentic code needs significantly more corrective maintenance and adds more security weaknesses and dependency vulnerabilities; each 10-point rise in a project's no-review rate goes with roughly 6% more agentic maintenance burden | Observational; association with the no-review rate is not proof that review prevents the burden |
| Policy compliance | [SWE-CC][swecc], 2026-10-05 | Across 12 repositories, 823 policies, 500 tasks, four LLMs and two scaffolds, functionally correct patches still violate 43.1% of applicable policies, with nearly half of violations in intermediate execution steps | Benchmark built from SWE-bench Verified tasks, not production traffic |
| Compounding failure | [FeatureArc][featurearc], 2026-10-27 | Ten agents on 73 tasks: pooled success 62.7% at the first stage but 28.5% when the whole feature is tested on final code; 72.9% of failed later stages involve inherited defects, and agents leave an earlier error unnoticed about 95% of the time | Benchmark with curated tasks; pooled figures hide per-agent spread |
| Verification gate | [FlowAgent][flowagent], 2026-10-05 | Google's pre-submit repair agent: 67.18% correct on 195 manually evaluated failures; fixes suggested on 295,508 changes, previewed on 65,069 and applied on 28,554, with pre- and post-execution abstention filters | Google-internal deployment; "applied" is not "correct"; no numbers are given for the filters' effect |

Reading across them, without claiming more than the caveats allow:

- **Review is where the evidence is thinnest.** Stripe keeps a human reviewer and Uber runs uReview on every PR (both vendor claims), while the post-merge study links a higher no-review rate to more agentic maintenance and the review-agent study sees lower merge rates for PRs reviewed only by agents. None of these measures review quality or what review catches.
- **Passing tests is not enough.** SWE-CC (correct patches still breaking repository policy) and FeatureArc (errors inherited across stages) both say a green test run at one stage is weak evidence for the whole feature. This supports the "gate at specification and at merge" convergence below, but is benchmark evidence, not a field study.
- **Abstention is a verification design.** FlowAgent's filters decline to suggest rather than guess; the abstract gives the funnel (suggested, previewed, applied) but not rollback outcomes.
- **Rollback and incident evidence is absent.** None of the sources above reports revert rates or incidents for agent merges; the post-merge study's corrective-maintenance rate is the nearest proxy. Treat factory failure-rate claims as unmeasured until such data appears.

Review products that sell the gate side are in [code-review-products-landscape.md](../non-cc/infrastructure/code-review-products-landscape.md); the lifecycle patterns it feeds are in [agentic-sdlc-patterns.md](agentic-sdlc-patterns.md).

### A practitioner taxonomy: five factory types

A single-source practitioner talk, ["5 Types of AI Software Factories Clearly Explained"][yt-5types] (YouTube, 2026-11-16; sponsored by LangChain, per its description), sorts factories by how much autonomy versus control they keep: **dark**, **fleet**, **PR**, **release** and **self-improving**. Only the video description and chapter titles were read (read 2026-12-03); no transcript, so the per-type definitions and pros and cons are not summarised here. The only type with a first-party artefact is the release factory: the talk's chapter "Inside My Release Factory" points to the presenter's open-source [ai-software-factory][asf-repo] repository, whose README describes a flow where a human writes the release PRD, agents split it into issues and build them, two reviewers that did not write the code decide each merge, and the human tests the release in staging (README read 2026-12-03). That README also says "This is not a dark factory".

| Type (talk's name) | Relation to this page |
|---|---|
| Dark | Our reading of the name: the opposite pole of the gates-at-spec-and-merge design in [the convergence](#the-convergence--and-why-it-matters); the README above distances itself from it. Tornhill's post ([below](#a-practitioner-caution-task-uncertainty-sets-autonomy)) defines a dark factory as one where no human comes near the code, which is how we read the name here |
| Release | Fits the convergence: human at the PRD and at staging, independent reviewers at merge (README) |
| Fleet, PR, self-improving | Names and chapter titles only ("How Much Human in the Loop?", "Changing the Human in the Loop"); not mapped without the definitions |

The taxonomy is a labelling convenience from one practitioner, not a standard; the repository's adoption is in [Not included](#not-included).

### A practitioner caution: task uncertainty sets autonomy

Adam Tornhill's ["Dark Software Factories: Before You Switch Off the Lights"][tornhill-dark] (Substack, 2026-12-03; first read 2026-12-06 from a copy of the page the owner supplied, because the site returns 403 to automated fetchers; re-checked 2026-12-10 and 2026-12-19 against Wayback captures made on those days, text unchanged; [newest capture][tornhill-dark-wb]) takes the dark factory literally: a software process in which "no human comes near the code". It is one practitioner's opinion, with no data beyond his own observations. His argument, in our words:

- **Compilation is the one repeatable production step.** Everything before it is design and discovery. Citing Brooks (1986), he argues that removing the accidental effort of writing code leaves the essential work of understanding the problem and finding the requirements untouched.
- **Factories suit low-uncertainty, repeatable work.** His examples are dependency upgrades driven by incoming vulnerabilities, routine bug fixes (with the agent made to show evidence for the fix and to analyse the root cause, which is fed back to tighten the factory) and framework or library migrations.
- **Uncertainty decides how much autonomy a task gets.** Low uncertainty: full automation, a dark factory is fine. Moderate, such as extending a well-understood feature: check the assumptions, improve the spec and validate the result. High, such as exploring a new product capability: a human stays tightly in the loop.
- **The risk is lost knowledge, not bad code alone.** Writing the code was also how a team came to understand what it built. In his view a dark factory works against that learning, so applied to novel work it is likely to ship "legacy code" faster than ever; he defines legacy code as low-quality code nobody on the team wrote, and frames the loss as a bus-factor risk, which he says agents can reduce only if workflows built for feedback accumulate that knowledge on purpose.
- **The payoff is in unplanned work.** He reports organisations spending 40 to 50% of the work week on bug fixes and vulnerability patching (his observation, not a measured figure) and says his own organisation automates that work.

Relation to this page: the convergence below is about *where* humans gate a task inside the pipeline; Tornhill's model adds a step before it, *which* tasks enter the factory at all, sorted by uncertainty. The two do not conflict, and neither is evidence for the other.

#### His earlier posts on the same theme

Four earlier posts on the same Substack fill in the model above. The live pages (linked in the first column) return 403 to automated fetchers, so each was read on 2026-12-10 from a Wayback Machine capture made that day and compared on 2026-12-19 with a new one; the text of all four was unchanged (CONTRIBUTING, archived copies). A claim below is as of its capture. All four are one practitioner's opinion; none reports data of his own.

| Post (published; capture read) | His claim, in our words | Evidence he gives |
|---|---|---|
| ["Welcome to Code for Humans and Machines!"][tornhill-welcome] (2026-04-19; [capture 2026-12-19][tornhill-welcome-wb]) | Code must now be legible and changeable by agents as well as readable by people; agentic coding is harder, not easier, so design and structure matter more. Agents need consistency, documented principles and constraints, reusable know-how such as skills, code that mirrors its domain, and no surprises | His team's paper [arXiv 2601.02200][tornhill-aifriendly] (Borg, Hagatulah, Tornhill, Söderberg, 2026-01-05): across 5,000 Python files, the CodeHealth metric is associated with whether LLM refactorings preserve behaviour |
| ["Coding Is Dead (...But It Still Smells Funny)"][tornhill-smells] (2026-04-26; [capture 2026-12-19][tornhill-smells-wb]) | Says "roughly 95%" of a product's cost comes after the first release, so maintainability still decides cost; agentic work is more mentally effortful, and he can sustain its pace for only a couple of hours before a break. Expects two developer roles: a generalist builder who covers product, architecture and technical-lead work, and an enabler who makes the codebase and its pipelines workable for agents, including refactoring legacy code; most real systems, in this view, are not ready for autonomous agents | None for the 95% figure; treat it as unsourced |
| ["Compressed Cognition: The Cost of Faster Coding"][tornhill-compressed] (2026-05-07; [capture 2026-12-19][tornhill-compressed-wb]) | Agentic coding packs more decisions into less time and removes the pacing that typing gave; verify rather than review details, keep each task small enough that its review fits in your head, run at most one background task beside one focus task, and take breaks early | METR's randomised trial ([arXiv 2507.09089][metr-rct]: 16 developers, 246 tasks, 19% slower while expecting a speed-up) and Danziger et al. on decision fatigue in judges (PNAS 2011, `doi.org/10.1073/pnas.1018033108`, plain text because the publisher returns 403 to link checkers; not re-read here) |
| ["Controlling the Uncertainty Machine"][tornhill-uncertainty] (2026-08-20; [capture 2026-12-19][tornhill-uncertainty-wb]) | "Human attention should follow uncertainty": a bug fix needs only evidence (reproduced, fixed, tests pass), a novel feature needs closer involvement while its structure is set up, though not a read of all the code; review effort goes into the end-to-end tests, which the agent writes before the code; a fix found in review is saved as a skill so that it guides later runs; and the remaining rules are enforced by deterministic checks such as linters and scanners | His own practice; names commercial tools among them, including the [CodeHealth MCP server][codescene-mcp] from [CodeScene](../non-cc/infrastructure/code-review-products-landscape.md#static-analysis-incumbents) |

The last post already states, three months earlier, the task-uncertainty model of the dark-factory post; the third is a cognitive-load argument for the review bottleneck in [agentic-engineering-disciplines-landscape.md](agentic-engineering-disciplines-landscape.md).

### Back pressure: how much autonomy the checks can carry (added 2027-01-01)

"Back pressure" in agent loops means automated signals that push back on bad output before a human
sees it. The earliest use found is Geoffrey Huntley's [Ralph post][huntley-ralph] (2025-07-14;
[capture 2025-07-19][huntley-ralph-wb]), whose "phase two" section treats builds, tests, type
checks and anything else that can reject generated code as back pressure on the loop. It is the
earliest agent-loop use found here, not a confirmed coinage; the word is older and also names slowing
producers when consumers lag in distributed systems (see
[distributed-systems-concepts-landscape.md](distributed-systems-concepts-landscape.md)). The term has
since been used in three senses:

| Sense | Source | Meaning |
|---|---|---|
| Checks reject bad output | [Huntley, Ralph][huntley-ralph] (2025-07-14) | Failing builds and tests steer the loop instead of a person |
| Save human feedback time | [Moss, "Don't waste your back pressure"][banay-bp] (banay.me, 2026-01-17) | Back pressure is the time a person spends giving the agent feedback; automated signals the agent can read save it |
| Autonomy limited by verification | [Osmani, "Software Factories, Light and Dark"][osmani-factories] (2026-07-20) | Give a loop only as much autonomy as its output can be checked cheaply and reliably |

Osmani's post draws on Dex Horthy's talk, so the third sense is not independent of the HumanLayer
view above. His reference repository [addyosmani/factory][osmani-factory-repo] (MIT, 500 stars,
created 2026-08-18, last push 2026-08-21; `gh api`, read 2027-01-01) applies the idea to people as
well: its stop conditions halt new work when the review queue passes a limit a human sets. It is
below the corpus adoption bar (about 1,000 stars, a named user or a measured benefit), so it is
mentioned here only.
Back pressure as a harness pattern (tests and types governing an unattended loop, one step per run)
is covered in
[CC-agentic-harness-patterns-analysis.md](../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md);
this section links it rather than repeating it.

### A practitioner design: versioned factories, signed receipts, one merge gate

Daniel Meppiel's essay ["Agent Contracts and Receipts"][meppiel-contracts] (his blog, published 2026-11-04, marked
"Draft for discussion", written up from his aiDevCon NYC talk; read 2026-12-09) treats the factory itself as software
that needs an identity: "A factory is a program". His proposal, in our words:

- **A contract per factory step.** One versioned file states the assignment, the role, the pinned skills and packages
  it may use, a budget (attempts and seconds), the checks fixed before the run and the deliverables. The format is
  published as a draft 0.1 format repository, in its own words "an invitation, not a standard" (its adoption is in
  [Not included](#not-included)).
- **A receipt per run, built from existing supply-chain standards.** One in-toto bundle about the delivered files: SLSA
  provenance (which factory version, contract steps, agent and model produced it), a CycloneDX inventory of the skills
  and packages the agent was given, the contract's checks rerun with no agent, and a Sigstore signature made in CI by a
  signer the agent cannot reach.
- **One gate at merge.** A policy file owned by the security team lists approved factory versions by fingerprint, the
  trusted signer, allowed skill sources and revoked skills; the gate reads the receipt against it. The roles split as
  "Generation proposes. Verification evaluates. Policy authorizes."

The install side is [Microsoft APM][ms-apm] (Agent Package Manager, Apache-2.0, 4,546 stars, release v0.40.0 on
2026-12-08, `gh api` 2026-12-09), which the essay's author says he created. One `apm.yml` declares the skills, plugins,
instructions, hooks and MCP servers a project's agents load; `apm install` writes each in every targeted harness's own
format (Claude Code, GitHub Copilot, Codex, Cursor and others) and a lockfile records the exact commit and a SHA-256 of
every file written (README, read 2026-12-09). The essay's experimental runner that writes the receipts is in [Not
included](#not-included).

In a LinkedIn post (`linkedin.com/posts/danielmeppiel_when-agents-take-over-the-sdlc-humans-focus-share-7536461076423622656-PdNm`,
plain text because LinkedIn blocks link checkers; read 2026-12-09) the same author reports more than 150 merged PRs a
day of his own and an orchestrator of more than 50 agents run from a laptop with GitHub Copilot. Those figures are
self-reported, with no data behind them in the post.

Relation to this page (our reading): the design puts the [convergence](#the-convergence--and-why-it-matters)'s merge gate into a
machine-checkable form, and it answers the evidence section's warning that a green test run is weak evidence by making
the checks part of a signed record rather than something the agent itself reports. It is one practitioner's draft with
no adoption shown yet; APM, the packaging half, is the part with measurable uptake (the stars above).

### Estate factory: the factory across a repo set

**Estate factory** is this corpus's own term, not an industry one, for one factory serving many repos; the engineering
layer around it is [estate engineering](agentic-engineering-disciplines-landscape.md#above-the-loop-estate-engineering-our-extension).
Two web searches on 2026-12-23 found no such definition (search only, not proof); one public repo with no stars calls
itself [Agent Estate Factory][jwgale-aef] for a one-box agent suite, a different thing. The worked example is the
qte77 repo set, our own and public (read 2026-12-23). The mapping onto this page's parts is our reading.

| Factory part (this page) | Across many repos | qte77 mechanism | Evidence |
|---|---|---|---|
| Context layer (freeCodeCamp), pinned skills (Meppiel) | Distributed as versioned plugins, not copied by hand | A [plugin marketplace][ccp-market] with a version per local plugin; a [check][ccp-vercheck] fails a PR that changes a plugin without a version change | Check's latest runs passed (2026-12-18) |
| Verification stage (Augment) | Shared CI definitions that repos can call | [Reusable workflows][qte-gh] that callers pin to a commit, such as [the plugin repo's lint caller][ccp-lint] | Caller's latest runs passed (2026-12-18) |
| One gate at merge (Meppiel) | Rulesets and a written standard | qte77 is a personal account, so the rulesets read are set per repo ([this repo's][aar-rules], [the plugin repo's][ccp-rules]); [estate standards][qte-standards] describe the target, not the state | Rulesets active; standard documented |
| Intake stage (Augment) | One prompt or goal fanned out to several repos | The orchestrators and goal file under [estate engineering](agentic-engineering-disciplines-landscape.md#above-the-loop-estate-engineering-our-extension) | Scripts at HEAD, run not observed; six goals set in `goals.json` (read 2027-01-01) |
| Status across repos (our addition) | A status view across repos | [`estate-status.sh`][qte-status-sh] (described under estate engineering) | Script read, not run |
| Learnings flow (our addition) | Learnings leave the repo they came from | A weekly [aggregator][aar-learn] mirrors `AGENT_LEARNINGS.md` files into this repo by pull request; a [digest](../learnings/cross-repo-digest.md) is distilled by hand | Latest runs passed (2026-12-21) |

**Drift between repos is what a one-repo factory does not have** (our reading). Seen on 2026-12-23:

- **Workflow pins differ.** The plugin repo's lint caller pins the v0.1.4 commit; [polyfetch-scrape's][pf-lint] pins
  the next commit (2026-12-14, a README change only), while its inline comment still reads 2026-04-27, left from an
  older pin; this repo's [lint workflow][aar-lint] runs its own jobs. Pins and their labels drift even when the
  workflow code does not.
- **Gates differ.** This repo's ruleset requires CodeFactor and CodeQL on an up-to-date branch; the plugin repo's
  requires CodeFactor only, although the estate standard asks for CodeQL on every repo with code.
- **Copies go stale.** The `workspace-setup` plugin's [hook][ccp-setup] copies rule files only where none exists, so a
  plugin update leaves an existing copy unchanged. For templates derived from a shared original, a weekly
  [drift check][ccp-canon] opens an issue on mismatch.

So across a repo set the "factory version" is a set of pins, and it can differ per repo (our reading).

**Outside comparators.** Spotify calls Fleet Management a framework for applying code transformations across all of
its repositories (cited under
[estate engineering](agentic-engineering-disciplines-landscape.md#above-the-loop-estate-engineering-our-extension)). A
single-author preprint ([Zhang, arXiv 2611.38501v1][zhang-sf], abstract page read 2026-12-23) reports a factory carrying
written rules across 6 repositories: 104 rules, 123 ported copies, no recorded recurrence of a ported rule in its new
repository against 5 of 104 where written; the author calls this weak, self-reported support for transfer.

### A practitioner account: two humans, a Claude agent team, a harness the agents cannot edit

In a LinkedIn post (`linkedin.com/posts/bastianbuch_agentic-factory-ugcPost-7536029459649458176-oY4O`, plain text
because LinkedIn blocks link checkers; published 2026-12-08, read 2026-12-10), Bastian Buch describes how a
SaaS product for regulated institutions is built by two humans and a team of Claude agents. All of it is
self-reported and single-source; the product's repository is not public, so nothing below is verified here. In our
words:

- **Output:** 238 merged PRs since late September 2026, with zero reverts.
- **Control plane:** Linear. Each change starts as an issue that meets a Definition of Ready and ends as a PR that
  references it; changes to business logic need the founder's sign-off in Linear before merge, and a plain-language
  summary is posted to the issue on merge.
- **One feature, one worktree, one session:** spec, plan (approved by a human), implementation in its own git worktree,
  verify, review, merge. Local and remote agents run in parallel in
  [herdr](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#herdr-herdrdev); no agent approves its own
  work.
- **Invariants in hooks:** AGENTS.md is a short map with 12 invariants (for example synthetic data only, and every
  state change in an append-only log). 13 hooks block secrets, dangerous commands, real data and unfinished tests, and
  the Stop hook keeps an agent from finishing while tests are red. Each agent mistake goes into a retro log and comes
  back as a hook, rule or test.
- **A harness the agents cannot edit:** agents may not change hooks, settings, skills or agent definitions; they write
  a patch, and a human applies it. The harness has its own test suite of more than 60 test files.
- **Reviewers without context:** 10 subagents, among them a skeptical reviewer, a security reviewer that sees only the
  plan and the diff, a domain checker and a UX checker. A model from another vendor reviews the architecture
  read-only, on a snapshot outside the repository.
- **Design to code:** screens are designed in
  [pen.dev](../non-cc/infrastructure/agent-design-formats-landscape.md#related-an-agent-native-design-file-pendev); an
  agent turns a frame into a React component that may use only design tokens, and a guard test checks that.
- **Compliance as a by-product:** every release ships an SBOM, VEX, signatures and provenance; a privacy agent updates
  the data-protection documents after each merge; 40 ADRs record decisions, and open questions wait for a human
  instead of an agent-picked default.

Relation to this page (our reading): the account has a human approve the plan, requires the founder's sign-off before
business-logic changes merge, and keeps screenshot diffs behind a human label. Merge itself is not reliably a human
gate: the post says "I or an agent merges". It adds a rule this page had not stated: the agents cannot edit the harness
that constrains them. Its release evidence names the same kinds of supply-chain artefact as Meppiel's receipts above
(SBOM, VEX, signatures, provenance), attached per release rather than per agent run, but the post gives no formats,
levels or tooling. What those artefact types are is in the next subsection.

### Factory as code: Open Factory Spec (Warp)

[warpdotdev/open-factory-spec][ofs] is a vendor-led specification for describing a software factory as version-controlled files, independent of what runs it (MIT, 1,301 stars, created 2026-12-09, no GitHub releases; `gh api`, read 2026-12-14). The README and `SPEC.md` are at v0.2.0 (commit "Define portable hooks", 2026-12-14); v0.1 is kept only as a historical snapshot, so a "version 0.1" description is already out of date. The jump took five days, which says the schema is not stable.

- **Layout (documented):** a required `factory.yaml` (repositories, defaults, governance, optional blueprint), `stages/*.md`, `workers/<name>/worker.md` (one worker is the "foreman" orchestrator), `runners/*.yaml` (sandboxes), `automations/`, `webhooks/`, shared `skills/`, `scorers/` (LLM-as-judge evaluators) and `benchmarks/<suite>/{suite.yaml,tasks/*.yaml}`. v0.2.0 adds portable hooks and requires a `schemaVersion` of `"0.2.0"`.
- **Human gates (documented):** a blueprint is stages plus transitions plus gates; a gate is a checkpoint where work waits for a human's input or approval. Transitions are natural-language rules the foreman interprets, so routing is model-judged, not a state machine.
- **Benchmarks (documented):** each benchmark task pins its starting repositories to exact Git commit SHAs, so past factory runs can be replayed against a changed factory configuration.
- **Who runs it:** the README points to Warp Factories as the place to use it and says the project is "initially maintained by Warp", with an intention to open development later; it also invites custom runtimes. The example factories target Warp's runtime and are not validation fixtures, and the README says Warp Factories files use a separate runtime schema version. A GitHub search on 2026-12-14 found several third-party repos describing themselves as Open Factory Spec runtimes or validators (for example Sparta-AI-Dev/open-factory-runtime and fabianmagrini/faber), all created 2026-12-11 to 2026-12-14 with no stars; whether any of them works was not checked.

**Evidence level:** documented spec from the vendor; no notable independent adopter (only new, unstarred third-party runtimes) and no measured benefit were found, so the factory-as-code framing (an infrastructure-as-code analogy) is the vendor's claim, not a shown result. **Trajectory:** vendors are turning the factory from prose and prompts into a versioned, benchmarkable artefact; watch for a third-party runtime that gains users, or a non-Warp maintainer, as the sign that it becomes a standard. Cross-reference: [versioned factories, signed receipts, one merge gate](#a-practitioner-design-versioned-factories-signed-receipts-one-merge-gate).

### Release evidence stack

The practitioner account and Meppiel's receipts both lean on four artefact types. This table says what each is and
which standard defines it, each read at its own site on 2026-12-10. It states what the standards are; it does not
show that any factory above uses a given one.

| Artefact | Standard and version (read 2026-12-10) | What it holds | Status caveat |
|---|---|---|---|
| SBOM (software bill of materials) | [SPDX][spdx] 3.0.1, with Software, Security, Build, Dataset and AI among its model sections; [CycloneDX][cdx] 1.7 (released 2025-10-21), also published as ECMA-424 (2025-12-10) | The components in a build; SPDX's AI and Dataset sections and CycloneDX's component types for "machine learning models" extend this to models and data | Two formats compete; the CycloneDX page names SBOM, VEX and other BOM uses in one format |
| VEX (vulnerability exploitability exchange) | [OpenVEX][openvex] (draft; example uses namespace v0.2.0, latest release v0.2.0 on 2023-08-22); [CSAF][csaf] 2.0, an OASIS Standard of 2022-11-18 with a "Profile 5: VEX"; CycloneDX VEX use case; [CISA minimum requirements][cisa-vex] (2023-04-21) | Whether a known vulnerability affects this release | OpenVEX calls itself "currently a draft"; the CISA text sets minimum elements and says they may not fully conform to existing formats |
| Provenance | [SLSA][slsa] v1.2 Build track: L1 provenance exists; L2 adds authentic provenance and a hosted build; L3 adds unforgeable provenance and an isolated build; [in-toto][intoto] attestation framework (v1.2.0, 2026-03-18); [Sigstore cosign][cosign] for signing | Who built what, from which source, on which platform | GitHub [artifact attestations][gh-att] "by itself" give SLSA v1.0 Build L2; the page names reusable workflows as a way to reach L3 by isolating the build; SBOM attestations are supported |
| Regulation | [CISA 2026 Minimum Elements for an SBOM][cisa-sbom] (2026-07-29) updates and replaces the 2021 NTIA minimum elements, and notes AI and SaaS may need additional elements; [EU Cyber Resilience Act][cra]: in force 2024-12-10, reporting obligations from 2026-09-11, main obligations from 2027-12-11 | What a producer must be able to show | The Commission page read does not mention SBOMs. The CRA's SBOM text and CISA's new field list were not read at first-party level and are left out |

SLSA's own tooling has changed (read 2026-12-16): the [`slsa-github-generator`][slsa-old-gen] and
[`slsa-verifier`][slsa-old-ver] repos are archived, and [their successors][slsa-next] are the [attester][slsa-attester],
the [verifier][slsa-verifier-new] (both v0.1.3) and reusable [actions][slsa-actions]. Existing provenance stays valid.

For industrial products, whether following IEC 62443 will count as CRA conformity is still open; see
[industrial and OT security standards][ot-std].

Our reading for agent-produced code: the evidence is only as good as the party that makes it. Provenance that the
build platform signs says which pipeline ran, not that the agent's work was right, so it should be signed by CI with a
key the agent cannot reach (Meppiel's design, above) and checked against a policy the delivery cannot edit. A VEX
statement is a human or tool judgement about exploitability and should be attributed to whoever made it. Where an agent
writes the code, an AI-BOM entry for the model and the skills it was given is the part current SBOM practice covers
least; SPDX's AI section and CycloneDX's model components are the places it would go.

### The convergence — and why it matters

Four sources overlap on where humans sit, with differences (all re-read 2026-12-10). Augment Code states the design
outright: human gates at specification and merge ([Augment Code][augment]). freeCodeCamp gates the story, the brief and
the PR, and says final PR approval "should always stay human" ([freeCodeCamp][fcc]; the whole article was read).
CircleCI keeps merge, approval and deployment policies in control after CI passes but names no specification gate
([CircleCI][circleci]). HumanLayer's `wsff.md` is the dissent from lights-off automation and keeps a human in between:
its author reviews code after each batch of one to three slices ("For now, the judge is you"), so it does not fit
"not in between" ([wsff.md][wsff]). The shared point is that humans stay at the ends; only Augment and freeCodeCamp
state both a specification-side and a merge-side gate.
`wsff.md`'s argument for *why* — "If the tests pass, we win, but there is no penalty for eroding codebase
maintainability" — is the mechanism behind keeping humans at the ends.

Two teams in the [2026-10-20 ai-that-works episode][aiw-5] place the human by risk instead of by phase (practitioner
accounts of their own practice, no outcome data). Zach, the founder and CEO of Warp, expects low-risk changes to go unreviewed, medium-risk
ones to need one approver, and changes to the database, user data or security roles always to be reviewed. Boundary runs
checks per changed file from an owners file (code, regular expressions or model prompts) and holds a flagged file until a
named person approves it. The same episode's notes suggest keeping the model, the environment and the starting commit of real tasks, so
each one can be replayed against a new model or skill version; the replay needs a clean environment in which the agent
cannot see the finished commit or pull request.

This independently reproduces the phase shape this repo's own unattended-execution discipline already
encodes: front-load everything agent-runnable into one phase, batch every owner-gated decision into a
single sitting, then let the agent resume once gates clear. Neither side cites the other, so the overlap
is a convergence of practice, not a derivation — suggestive that the gate placement is not merely a house
style, though four sources that differ in detail are not proof.

André Lindenberg's *From Loops to Graphs* (LinkedIn, 2026-07-25; `linkedin.com/pulse/from-loops-graphs-andré-lindenberg-m8jae`) names this same convergence from the opposite direction — "graph engineering", a weeks-old and
contested coinage (not an established industry term; see the ladder-rung entry's own hedge) for wiring
already-loop-shaped agents into exactly the graph these four sources each ship — with the full
ladder-rung treatment in [agentic-engineering-disciplines-landscape.md §1][disciplines-graph].

**Design lens.** An owner-surfaced opinion sharpens the stakes: rUv (Reuven Cohen), in a 2026-09-29
LinkedIn post (`linkedin.com/posts/reuvencohen_there-is-no-moat-anything-you-can-build-ugcPost-7510686171975458816-6I5W`,
short link `lnkd.in/p/eB5D2kMw`; written as plain text, not a link — LinkedIn blocks lychee), argues that
software stops shipping discrete versions and instead evolves continuously, and that the advantage shifts
to whoever understands and adapts to a change fastest. That is opinion, not evidence, but it composes with
the finding above: the faster software factories iterate, the more the four sources' human gates — and
this corpus's own Traceable/Versionable emphasis (commit-per-change, audited history, replayable runs) —
matter, precisely because understanding "what changed" is only possible if every change is recorded.
Human-in-the-loop review is not in tension with a fluid, fast-moving factory; it is what makes fast change
legible.

## Rubric

Scored 2026-09-30, first-party sources only, tool as shipped (rubric method:
[agent-substrate-rubric.md](agent-substrate-rubric.md)). Only artefacts with independently verifiable
code are scored — the `ai-that-works` episodes are cited above as sources, not scored here, for lack of
a verifiable shipped artefact; Flue has one (see above) but has not yet been rubric-scored here.

`subject: long-running`

| Tool | Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|---|
| triagebot-action (Cloudflare's Astro triage GitHub Action) | no data — no multi-agent/multi-user concurrency documented [[cf-astro]][cf-astro] | yes — runs on GitHub Actions runners, forked and run by other teams' own infra [[cf-astro]][cf-astro] | partial — deterministic label-driven state machine, but no pinned model/version stated [[cf-astro]][cf-astro] | yes — label-driven config, already adopted and forked outside Cloudflare [[cf-astro]][cf-astro] | partial — git-backed Action; release/tag versioning not independently confirmed [[triagebot-repo]][triagebot-repo] | yes — findings posted to the source issue before any PR opens, forming an audit trail [[cf-astro]][cf-astro] |

## Not included

Entries removed under the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-12-03).

| Name | Reason | Date | Link |
|---|---|---|---|
| coleam00/ai-software-factory | Criterion 3: 573 stars, MIT, last push 2026-11-13 (`gh api` 2026-12-03; 582 stars on 2026-12-08); no named independent users found and no measured benefit. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-03 | <https://github.com/coleam00/ai-software-factory> |
| coleam00/factory-mission-control | Criterion 3: 48 stars (50 on 2026-12-08), no licence file in the repo root, last push 2026-11-15 (`gh api` 2026-12-03); no named independent users found. Reassess: 1,000 stars, a named independent user, or a licence file plus a measured benefit | 2026-12-03 | <https://github.com/coleam00/factory-mission-control> |
| dynamous-community/archon-software-factory | Criterion 3: 20 stars (30 on 2026-12-08), MIT, last push 2026-12-08 (`gh api` 2026-12-08); no named independent users found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-03 | <https://github.com/dynamous-community/archon-software-factory> |
| danielmeppiel/agent-contracts | Criterion 3: 5 stars, Apache-2.0, created and last pushed 2026-11-04; a format draft 0.1, "an invitation, not a standard" (`gh api` 2026-12-09). Cited above through its author's essay. Reassess: a named adopter outside its author, or a standards body taking it up | 2026-12-09 | <https://github.com/danielmeppiel/agent-contracts> |
| danielmeppiel/apmx | Criterion 3: 18 stars, Apache-2.0, last push 2026-11-02 (`gh api` 2026-12-09); the essay calls it independent and experimental. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-09 | <https://github.com/danielmeppiel/apmx> |
| coleam00/dark-factory-experiment | Criterion 3: 179 stars, no licence file, last push 2026-08-14 (`gh api` 2026-12-18); a chat app whose issues are triaged, implemented, reviewed and merged by agents, with authentication, rate limiting, deploy configuration and the factory's own rules kept human-only. No measured benefit found. Reassess: 1,000 stars, a named independent user, or a licence file plus a measured benefit | 2026-12-18 | <https://github.com/coleam00/dark-factory-experiment> |

## Sources

| Source | Content |
|---|---|
| [warpdotdev/open-factory-spec][ofs] | README, `SPEC.md` header, MIT `LICENSE`, commit history, `gh api` stars (read 2026-12-14) |
| [AI-DLC workflows repo][aidlc] | README, licence, stars, release (read 2026-12-04) |
| [Entire: the git forge for agent-human collaboration][entire] | Vendor blog, 2026-10-26: components and what it says is live (read 2026-12-04) |
| [Shopify/roast][roast] | README, `LICENSE`, latest release, `gh api` stars (read 2026-12-18) |
| [Wikipedia: Software factory][wp-sf] | Historical lineages (a): Japanese industrial movement + Microsoft's 2004 methodology |
| DOI `10.1007/978-1-4302-0181-6_4` (Crossref metadata) | "Software Factory Schema: Architecture", *Practical Software Factories in .NET* (Apress, 2006) — chapter itself paywalled |
| [Lockheed Martin Software Factory][lockheed] | DevSecOps vendor framing (b), self-reported |
| [VMware: What's a software factory?][vmware] | DevSecOps vendor framing (b); JS-rendered SPA, meta description only |
| [CircleCI: Software factory][circleci] | Agentic definition + concrete CI practices, published 2026-09-18 |
| [Augment Code: What is a software factory][augment] | Five-stage agentic pipeline with human gates |
| [freeCodeCamp: Claude Code software factory][fcc] | Concrete CC tooling: CLAUDE.md, skills, subagents, hooks |
| [ai-that-works ep. #63, "Software Factory for Agent Tools"][aiw-1] | Self-improving nightly issue/PR loop |
| [ai-that-works ep. #71, "Software Factory Design Patterns"][aiw-2] | Four-layer architecture (compute/dev-env/harness/orchestration) |
| [ai-that-works ep. #72, "Code Mode for Extensible Software"][aiw-3] | Agents writing code against APIs instead of tool calls |
| [ai-that-works ep. #73, "Hands-On with Real Builders"][aiw-4] | Practitioner interviews, self-reported metrics |
| [ai-that-works ep. #78, "Software Factory Debate"][aiw-5] | Review by risk level; replaying recorded tasks as a benchmark (README and transcript read 2026-12-18) |
| `gh api repos/ai-that-works/ai-that-works`, 2026-09-30 | Confirms `license: null` for the ai-that-works repo |
| [wsff.md, HumanLayer][wsff] | "Why Software Factories Fail" — dissent on lights-off automation |
| [Stripe: Minions][minions] · [Part 2][minions2] | Unattended one-shot coding agents; weekly merged PRs (Part 1 "over a thousand", Part 2 "over 1,300"), human-reviewed; vendor claim |
| [Uber: efficient software factory][uber-sf] | Vendor claims, 2026-08-27: cost per session -52% from June peak, spend stable since April, uReview on all PRs |
| [Uber: efficient software factory, Wayback capture][uber-sf-capture] | Captured and read 2026-12-25; kept beside the live link because uber.com answers our link checker with HTTP 406 intermittently (three CI attempts on 2026-12-24 failed this way; other runs passed), while the page itself loads. The cost and usage figures cited from this post (52%, almost 34%, "relatively stabilized since April", 7x, 9.4x, more than 70%) were checked against it |
| [Uber PortCon deck][uber-portcon] · [talk][uber-portcon-talk] | Conference slides, November 2026: five named feedback loops, review rules (beta), UberBench method; company claims, slides only (read 2026-12-11); talk video not watched |
| [Bending Spoons Q3 2026 results][bsp-q3] | Earnings release, 2026-11-19: PRs per engineer more than fourfold, inference cost per PR roughly halved and down over 90% from the mid-year peak, open-weight models for most tasks (read 2026-12-08) |
| [Vercel: agentic infrastructure][vercel-agentic] | Vendor claim: share of Vercel deployments initiated by coding agents, over 30% at writing (2026-04-09), more than 50% as of September 2026 (read 2026-12-03) |
| [AIDev, arXiv 2602.09185][aidev] · [code review agents, 2604.03196][cra-study] | Agent-PR dataset (932,791 PRs); review-agent merge rates (45.20% vs 68.37%) |
| [Post-merge fate, 2607.09902][postmerge] · [Microsoft CLI rollout, 2607.01418][ms-cli] | Corrective-maintenance gap; ~24% more merged PRs (proxy) |
| [FlowAgent, 2610.07289][flowagent] · [SWE-CC, 2610.06193][swecc] · [FeatureArc, 2610.37434][featurearc] | Abstention-gated repair funnel; 43.1% policy violations by correct patches; 62.7% to 28.5% staged success |
| [SPDX 3.0.1 specification][spdx] · [CycloneDX specification overview][cdx] | SBOM formats, versions and sections (read 2026-12-10) |
| [OpenVEX spec][openvex] · [CSAF 2.0][csaf] · [CISA VEX minimum requirements][cisa-vex] | VEX formats and minimums (read 2026-12-10) |
| [SLSA v1.2 build requirements][slsa] · [in-toto attestation][intoto] · [cosign][cosign] · [GitHub artifact attestations][gh-att] | Provenance levels, attestation and signing (read 2026-12-10) |
| [CISA 2026 SBOM minimum elements][cisa-sbom] · [EU CRA][cra] | Regulation (read 2026-12-10) |
| [Ramp: Introducing Inspect][inspect] | Collaborative coding agent; 74% of merged PRs (self-reported, 2026-10-27) |
| [WorkOS: Project Horizon][horizon] | "Internal code factory"; human approval before merge (2026-05-06) |
| [OpenAI: Symphony][symphony] · [`openai/symphony`][symphony-repo] | Board-driven agent orchestrator; +500% landed PRs on some teams (self-reported) |
| [Delinea: Software Factory][delinea] · [acquisition][delinea-news] · [`strongdm/attractor`][attractor] | Validation instead of code review; StrongDM acquired by Delinea (announced 2026-03-05) |
| [StrongDM: Software Factory][strongdm-factory] | Scenarios, satisfaction and the Digital Twin Universe, 2026-02-06 (self-reported, read 2026-12-18) |
| [`vercel-labs/eve-software-factory-template`][eve] · [`open-inspect/background-agents`][open-inspect] | Factory template; open-source background-agent system |
| `gh api repos/humanlayer/advanced-context-engineering-for-coding-agents/commits?path=wsff.md`, 2026-09-30 | First commit 2026-07-22 (publish date); `contents/LICENSE` 404 (no license) |
| [Cloudflare: Astro issue triage][cf-astro] | Concrete production case; Flue and triagebot-action, published 2026-08-04 |
| [Anthropic: Redesigning source control][anthropic-scion] | Vendor-reported internal case: Scion/Antique, 2,500→30,000 merges/day, published 2026-10-13 |
| [git-ai repo][git-ai] (`gh api`, 2026-11-23) | Green-ref / graft-verify contract; 1,005 stars, licence not asserted, pushed 2026-11-22 |
| André Lindenberg — *What Agents Can't Promise* (LinkedIn, 2026-10-25; `linkedin.com/pulse/what-agents-cant-promise-green-main-honest-log-kept-andré-lindenberg-wxeef`) | Design lens: green main vs clean merge; last-green ref advice is practitioner framing (LinkedIn — not link-checked) |
| `gh api repos/withastro/triagebot-action`, 2026-09-30 | `license: null`, 220 stars, pushed 2026-08-28 |
| [flueframework.com][flue] | Vendor claim; site links a public GitHub repo |
| [github.com/withastro/flue][flue-repo] | Apache-2.0, ~8,400 stars (`gh api`, 2026-09-30); not yet rubric-scored here |
| [agent-substrate-rubric.md](agent-substrate-rubric.md) | Rubric method used above |
| [YouTube: "5 Types of AI Software Factories Clearly Explained"][yt-5types] | Practitioner taxonomy (dark, fleet, PR, release, self-improving); description and chapters only; read 2026-12-03 |
| [Adam Tornhill: "Dark Software Factories: Before You Switch Off the Lights"][tornhill-dark] | Practitioner opinion, 2026-12-03: task uncertainty sets agent autonomy; read 2026-12-06 from an owner-supplied copy (site returns 403 to fetchers), re-checked 2026-12-10 and 2026-12-19 against same-day Wayback captures (unchanged) |
| [Tornhill: four earlier Substack posts][tornhill-welcome] ([2][tornhill-smells], [3][tornhill-compressed], [4][tornhill-uncertainty]) | Practitioner opinion, 2026-04-19 to 2026-08-20; read 2026-12-10 and compared 2026-12-19 (unchanged) with Wayback captures made on those days, because the live pages return 403 |
| [Borg, Hagatulah, Tornhill, Söderberg: Code for Machines, Not Just Humans (arXiv 2601.02200)][tornhill-aifriendly] | CodeHealth and LLM refactoring on 5,000 Python files; abstract read 2026-12-10 |
| [CodeScene: CodeHealth MCP server][codescene-mcp] | Commercial product page, named by Tornhill (read 2026-12-10) |
| [Meppiel: Agent Contracts and Receipts][meppiel-contracts] | Practitioner essay, 2026-11-04: contract, receipt and merge-gate design (read 2026-12-09) |
| [microsoft/apm][ms-apm] | README, licence, stars and latest release via `gh api` (2026-12-09) |
| [jwgale/agent-estate-factory][jwgale-aef] | Outside use of the words "estate factory": repo description, README and `gh api` stars (read 2026-12-23) |
| qte77 public repos: [marketplace][ccp-market], [version check][ccp-vercheck], [lint caller][ccp-lint], [setup hook][ccp-setup], [drift check][ccp-canon], [reusable workflows][qte-gh], [polyfetch-scrape caller][pf-lint], [lint workflow][aar-lint], rulesets ([this repo][aar-rules], [plugins][ccp-rules]), [estate standards][qte-standards], [status sweep][qte-status-sh], [aggregator][aar-learn] | Worked example of the estate factory: files at HEAD, run results and rules via `gh api` (read 2026-12-23) |
| [Zhang, arXiv 2611.38501v1][zhang-sf] | Single-author preprint: rules carried across 6 repositories; abstract page only (read 2026-12-23) |
| [Huntley, Ralph][huntley-ralph] · [capture][huntley-ralph-wb] · [Moss][banay-bp] · [Osmani][osmani-factories] | Back pressure: earliest use found and the three senses (read 2027-01-01) |
| [addyosmani/factory][osmani-factory-repo] | README stop conditions, MIT licence file, `gh api` stars and dates (read 2027-01-01) |

Cross-refs: [agentic-sdlc-patterns.md](agentic-sdlc-patterns.md) (the "no review agent" gap this
convergence bears on), [mas-design-principles.md](mas-design-principles.md) (12-Factor Agents /
HumanLayer's separate approval-gate SDK),
[CC-memory-system-analysis.md § Context Engineering Workflow (ACE-FCA)](../cc-native/context-memory/CC-memory-system-analysis.md#context-engineering-workflow-ace-fca)
(HumanLayer/Dex's other, unrelated ACE-FCA post),
[CC-agentic-harness-patterns-analysis.md](../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md)
(HumanLayer's earlier approval-gate SDK, its coding-agent workspace and the founder's shutdown statement),
[CC-community-tooling-landscape.md § human-review](../cc-community/CC-community-tooling-landscape.md#human-review-petergyang)
(a concrete tool for the spec-review gate: comments on the artifact go straight back to the agent).

[wp-sf]: https://en.wikipedia.org/wiki/Software_factory
[lockheed]: https://www.lockheedmartin.com/en-us/capabilities/digital-transformation/software-factory.html
[vmware]: https://www.vmware.com/topics/software-factory
[circleci]: https://circleci.com/blog/software-factory/
[augment]: https://www.augmentcode.com/guides/what-is-a-software-factory
[fcc]: https://www.freecodecamp.org/news/how-to-build-software-factory-with-claude-code
[aiw-1]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-06-23-software-factory-for-agent-tools
[aiw-2]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-08-25-software-factory-design-patterns
[aiw-3]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-09-01-code-mode-extensible-software
[aiw-4]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-09-08-hands-on-software-factories
[aiw-5]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-10-20-software-factory-debate
[spdx]: https://spdx.github.io/spdx-spec/v3.0.1/
[cdx]: https://cyclonedx.org/specification/overview/
[openvex]: https://github.com/openvex/spec
[csaf]: https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html
[cisa-vex]: https://www.cisa.gov/resources-tools/resources/minimum-requirements-vulnerability-exploitability-exchange-vex
[slsa]: https://slsa.dev/spec/v1.2/build-requirements
[slsa-next]: https://openssf.org/blog/2026/12/09/the-next-chapter-what-comes-after-slsa-github-generator-and-slsa-verifier/
[slsa-old-gen]: https://github.com/slsa-framework/slsa-github-generator
[slsa-old-ver]: https://github.com/slsa-framework/slsa-verifier
[slsa-attester]: https://github.com/slsa-framework/attester
[slsa-verifier-new]: https://github.com/slsa-framework/verifier
[slsa-actions]: https://github.com/slsa-framework/actions
[intoto]: https://github.com/in-toto/attestation
[cosign]: https://github.com/sigstore/cosign
[gh-att]: https://docs.github.com/en/actions/concepts/security/artifact-attestations
[cisa-sbom]: https://www.cisa.gov/resources-tools/resources/2026-minimum-elements-software-bill-materials-sbom
[cra]: https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act
[wsff]: https://github.com/humanlayer/advanced-context-engineering-for-coding-agents/blob/main/wsff.md
[cf-astro]: https://blog.cloudflare.com/astro-issue-triage/
[triagebot-repo]: https://github.com/withastro/triagebot-action
[flue]: https://flueframework.com/
[flue-repo]: https://github.com/withastro/flue
[anthropic-scion]: https://www.anthropic.com/engineering/redesigning-source-control
[git-ai]: https://github.com/feder-cr/git-ai/blob/main/doc/graft/VERIFY.md
[hlyr-ace-xref]: ../cc-native/context-memory/CC-memory-system-analysis.md#context-engineering-workflow-ace-fca
[disciplines-graph]: agentic-engineering-disciplines-landscape.md
[ot-std]: industrial-ot-security-standards-landscape.md#cyber-resilience-act-and-iec-62443
[minions]: https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents
[inspect]: https://ramp.com/blog/introducing-inspect
[open-inspect]: https://github.com/open-inspect/background-agents
[horizon]: https://workos.com/blog/project-horizon
[symphony]: https://openai.com/index/open-source-codex-orchestration-symphony/
[symphony-repo]: https://github.com/openai/symphony
[delinea]: https://delinea.com/blog/the-delinea-software-factory-building-software-with-ai
[delinea-news]: https://delinea.com/news/delinea-acquires-strongdm-to-secure-ai-with-continuous-authorization
[attractor]: https://github.com/strongdm/attractor
[strongdm-factory]: https://factory.strongdm.ai/
[eve]: https://github.com/vercel-labs/eve-software-factory-template
[minions2]: https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2
[uber-sf]: https://www.uber.com/us/en/blog/efficient-software-factory/
[uber-sf-capture]: https://web.archive.org/web/20261225175007/https://www.uber.com/us/en/blog/efficient-software-factory/
[uber-portcon]: https://eng.uber.com/slides/portcon/deck.html
[uber-portcon-talk]: https://youtu.be/EBh4TtQi7Qs
[bsp-q3]: https://bendingspoons.com/documents/financials/2026/bsp_ex99-1-20261119-210314.pdf
[vercel-agentic]: https://vercel.com/blog/agentic-infrastructure
[aidev]: https://arxiv.org/abs/2602.09185
[cra-study]: https://arxiv.org/abs/2604.03196
[postmerge]: https://arxiv.org/abs/2607.09902
[ms-cli]: https://arxiv.org/abs/2607.01418
[flowagent]: https://arxiv.org/abs/2610.07289
[swecc]: https://arxiv.org/abs/2610.06193
[featurearc]: https://arxiv.org/abs/2610.37434
[yt-5types]: https://www.youtube.com/watch?v=r5iPi8RL7A8
[tornhill-dark]: https://adamtornhill.substack.com/p/dark-software-factories-before-you
[tornhill-dark-wb]: https://web.archive.org/web/20261219160806/https://adamtornhill.substack.com/p/dark-software-factories-before-you
[tornhill-welcome]: https://adamtornhill.substack.com/p/welcome-to-code-for-humans-and-machines
[tornhill-welcome-wb]: https://web.archive.org/web/20261219160810/https://adamtornhill.substack.com/p/welcome-to-code-for-humans-and-machines
[tornhill-smells]: https://adamtornhill.substack.com/p/coding-is-dead-but-it-still-smells
[tornhill-smells-wb]: https://web.archive.org/web/20261219161304/https://adamtornhill.substack.com/p/coding-is-dead-but-it-still-smells
[tornhill-compressed]: https://adamtornhill.substack.com/p/compressed-cognition-the-hidden-cost
[tornhill-compressed-wb]: https://web.archive.org/web/20261219160842/https://adamtornhill.substack.com/p/compressed-cognition-the-hidden-cost
[tornhill-uncertainty]: https://adamtornhill.substack.com/p/controlling-the-uncertainty-machine
[tornhill-uncertainty-wb]: https://web.archive.org/web/20261219161334/https://adamtornhill.substack.com/p/controlling-the-uncertainty-machine
[tornhill-aifriendly]: https://arxiv.org/abs/2601.02200
[metr-rct]: https://arxiv.org/abs/2507.09089
[codescene-mcp]: https://codescene.com/product/code-health-mcp
[meppiel-contracts]: https://theainativemind.com/blog/agent-contracts-and-receipts/
[ms-apm]: https://github.com/microsoft/apm
[asf-repo]: https://github.com/coleam00/ai-software-factory
[aidlc]: https://github.com/awslabs/aidlc-workflows
[entire]: https://entire.com/blog/the-git-forge-for-agent-human-collaboration
[roast]: https://github.com/Shopify/roast
[ofs]: https://github.com/warpdotdev/open-factory-spec
[jwgale-aef]: https://github.com/jwgale/agent-estate-factory
[ccp-market]: https://github.com/qte77/claude-code-plugins/blob/main/.claude-plugin/marketplace.json
[ccp-vercheck]: https://github.com/qte77/claude-code-plugins/blob/main/.github/workflows/check-plugin-versions.yaml
[ccp-lint]: https://github.com/qte77/claude-code-plugins/blob/main/.github/workflows/lint-md-links.yml
[ccp-setup]: https://github.com/qte77/claude-code-plugins/blob/main/plugins/workspace-setup/hooks/scripts/setup-workspace.sh
[ccp-canon]: https://github.com/qte77/claude-code-plugins/blob/main/.github/workflows/canon-drift.yaml
[ccp-rules]: https://github.com/qte77/claude-code-plugins/rules/13102523
[qte-gh]: https://github.com/qte77/.github/blob/main/README.md
[qte-standards]: https://github.com/qte77/qte77/blob/main/docs/estate-standards.md
[qte-status-sh]: https://github.com/qte77/polyforge-orchestrator/blob/main/scripts/estate-status.sh
[pf-lint]: https://github.com/qte77/polyfetch-scrape/blob/main/.github/workflows/lint-md-links.yml
[aar-lint]: https://github.com/qte77/ai-agents-research/blob/main/.github/workflows/lint.yaml
[aar-rules]: https://github.com/qte77/ai-agents-research/rules/13630270
[aar-learn]: https://github.com/qte77/ai-agents-research/blob/main/.github/workflows/learnings-aggregator.yaml
[zhang-sf]: https://arxiv.org/abs/2611.38501v1
[huntley-ralph]: https://ghuntley.com/ralph/
[huntley-ralph-wb]: https://web.archive.org/web/20250719124242/https://ghuntley.com/ralph/
[banay-bp]: https://banay.me/dont-waste-your-backpressure/
[osmani-factories]: https://addyosmani.com/blog/software-factories/
[osmani-factory-repo]: https://github.com/addyosmani/factory
