---
title: Agentic Engineering Disciplines & Methodologies Landscape
purpose: Credo-framed synthesis of the "-engineering" disciplines and "-driven development" methodologies that keep an agentic coding fleet compounding, with a five-layer stack and a reference implementation.
created: 2026-06-23
updated: 2027-01-02
status: assess
---

## What It Is

A map of the **disciplines** and **methodologies** of agentic coding, organized by the qte77 credo: a polyrepo agent fleet where *goals, specs, builds, and learnings compound instead of drift; agents drive, humans approve and steer.* Each discipline below is an instrument for that goal.

Two sibling vocabularies have crystallized in 2024–2026 — the **"-engineering"** disciplines (the *skills*: how to think about the environment around the model) and the **"-driven development"** methodologies (the *processes*: how to work) — and they compose into one five-layer stack. This doc is a **synthesis**; deeper per-tool coverage is cross-linked, not duplicated. It builds on the harness *patterns* in [CC-agentic-harness-patterns-analysis.md][harness-patterns] and the execution mechanics in [CC-dynamic-workflows-analysis.md][workflows]. The same shift surfaces in industry framing — Warp's Zach Lloyd reframes it as moving from *product engineers* to *factory engineers* (you build the system that builds the product), the practitioner mirror of *Agent = Model + Harness*.

## The five-layer stack

The same two control points recur at every layer: **"agents drive"** = the automatic/deterministic machinery; **"humans approve and steer"** = the review gates that catch drift.

| Layer | What it answers | Disciplines | Covered in |
|---|---|---|---|
| **1. Disciplines** (think) | how to think | prompt → context → harness → loop → graph → flow → spec **engineering** | §1 below |
| **2. Methodology** (work) | how to work | TDD → BDD → EDD → SDD (+ DDD / ATDD / RDD) | §2 below |
| **3. Execution** (run) | how it runs | workflows, harness, the agentic loop | [CC-dynamic-workflows][workflows], [agent-frameworks §1/§3][frameworks] |
| **4. Feedback** (stay honest) | observe + verify | OTel tracing; hooks / EDD verify gates | [CC-dynamic-workflows §Observability][workflows], [agent-observability-methods][observability], eval landscapes |
| **5. Compound** (persist) | memory + learnings | CLAUDE.md, auto-memory, CRLA | [CC-memory-system][memory], `docs/learnings/` |

**Through-line:** Discipline → Methodology → Execution → Feedback → Compound. **EDD is the keystone** — simultaneously a Layer-2 methodology (evals-as-spec), a Layer-4 feedback mechanism (verify non-deterministic output), and the engine of Layer-5 compounding. The repo's own [agentic-sdlc-patterns.md][sdlc-patterns] ADLC (Build → Evaluate → Observe → Correct) is this loop.

**Org-adoption lens:** Pydantic's [Applied GenAI Maturity Model][pydantic-maturity] (Jun 2026) grades an organization across five dimensions — visibility, evaluation, cost governance, access/identity, and audit/incident-response — mapping onto Layers 4–5 above; it is a diagnostic for *which* layer's gaps currently bite, not a scoreboard to race.

## §1. The "-engineering" ladder

Each rung scaffolds the next; together they describe the environment built *around* the model ("the model doesn't change — the harness does").

| Discipline | One-line | Coiner / first-party anchor | Status |
|---|---|---|---|
| **Prompt engineering** | crafting the literal input text | GPT-3 era (Brown et al. 2020); Learn Prompting (Schulhoff) | Established, now "table stakes" |
| **Context engineering** | filling the context window with the right tokens each step | **Tobi Lütke** (X, Jun 2025), amplified by Karpathy; **Anthropic** ([Effective Context Engineering][anthropic-ce], Sep 2025: context elements plus compaction, structured note-taking and sub-agent techniques); LangChain *write/select/compress/isolate* | Emerging→established |
| **Harness engineering** | the full runtime environment (Instructions/State/Verification/Scope/Session-Lifecycle) | WalkingLabs ([learn-harness-engineering][walkinglabs], MIT); **OpenAI** independently ([Harness Engineering][openai-harness], Feb 2026, from the Codex effort); **Pydantic** ([The Harness Thesis][pydantic-thesis] + [What Makes a Good Harness][pydantic-good-harness], Jun 2026 — axioms: *disclosure* = just-in-time context/tools, *steering* = catch agent drift early) | Established in practice |
| **Loop engineering** | the outer autonomous cycle (schedule/spawn/persist across many ticks) | term popularised in June 2026: earliest dated use found is [Addy Osmani's post][osmani-loop] (2026-06-07), which credits the framing to Peter Steinberger and Boris Cherny (Anthropic) rather than claiming the term — see [§ Loop engineering in practice](#loop-engineering-in-practice); [ReAct][react] = inner loop; Ralph loop (Geoffrey Huntley, 2025) and [loop-engineering][loop-eng] (Cobus Greyling, 2026 — 7 production patterns, `loop-audit`/`loop-init`/`loop-cost` CLIs, Claude Code/Grok/Codex starter kits) = concrete outer-loop references | Emerging / buzzword |
| **Graph engineering** | wiring already-loop-shaped specialized agents (planner/implementer/reviewer/tester) into a topology — each node is still a loop; edges carry state, routing, and the gate the handoff must pass | **Hamel Husain** (X, `x.com/HamelHusain/status/2078346425621237935` — not fetchable, HTTP 402; verified via [Turing Post][turingpost-graph], "Loop Engineering Is Dead. Enter Graph Engineering.", published within hours of Peter Steinberger's question on 2026-07-18, `x.com/steipete/status/2078277297791189132`) | Emerging / contested naming (9 agent-sense arXiv papers, July to November 2026; evidence under the graph-engineering design lens below) — [Turing Post][turingpost-graph] found no confirmed Microsoft/Stanford/Anthropic adoption of a "graph engineering" discipline |
| **Flow engineering** | a structured multi-stage pipeline (reflect → generate → test → fix → validate) | **Itamar Friedman** / CodiumAI, [AlphaCodium][alphacodium] (arXiv 2401.08500, Jan 2024; +2.3× pass@5) | Established in code-gen |
| **Spec engineering / SDD** | machine-readable specs as the agent's source of truth | GitHub Spec-Kit (Sep 2025), Kiro (2025); [Fowler on SDD tools][fowler-sdd] | Emerging→mainstream |

**Nesting:** Spec → **Harness** {Instructions, State, Verification, Scope, Session-Lifecycle} → {Context → Prompt} + {Loop → Graph} + {Loop → Flow}. Context engineering runs *inside* the harness each turn; loop engineering *schedules above* the model turn but *below* the harness definition; graph engineering wires multiple already-built loop-nodes into a topology, sitting beside flow engineering rather than beneath it; flow engineering is a per-task workflow inside a loop tick; spec engineering is the *pre-harness* authoring step. Running many such loops across repos as one system is a layer above this line; we call it estate engineering ([§ Above the loop](#above-the-loop-estate-engineering-our-extension), our own extension).

> This repo's **ACE-FCA** context rules (40–60% utilization, compaction triggers, subagent isolation) are an independent convergent implementation of Anthropic's context-engineering framework (`compress` = compaction, `isolate` = subagents) — now citable against a [first-party source][anthropic-ce].

NEW vs current repo coverage: the Anthropic context-engineering and OpenAI harness-engineering first-party anchors, **Flow Engineering** (no current coverage), and the **spec-engineering** landscape (see §3).

**Context engineering, late 2026 (vendor view):** [Harrison Chase on the LangChain blog][lc-ce-late26] (2026-11-02, read 2026-12-06;
vendor opinion, LangChain sells LangSmith) calls a set of practices "standard-ish": summarising long
threads, offloading large tool results, skills for progressive disclosure, tool search, subagents for context
isolation, and bash as a primary tool. He names six problems without general solutions: being proactive
without being annoying, memory (figuring out what to remember), async work (notifying the main agent when
background work is done, whether the main agent is still running or has finished), goal tracking, alignment and browser use.
Corpus coverage of the open ones: [memory hub](../_topics/memory.md),
[goal-loops-landscape.md](../non-cc/coding-agents/goal-loops-landscape.md) and the
[long-running hub](../_topics/long-running.md) for async work.

**DeepLearning.AI course: Context Engineering.** DeepLearning.AI lists *Context Engineering* as a full
course, not a short course: intermediate level, 19h56m, with 37 video lessons, 8 code examples and 6
graded assignments (as listed on 2026-12-12; the page shows "Updated Nov 21, 2026"). Jeff Huber,
co-founder and CEO of Chroma, teaches it; Drew Breunig, co-founder and CEO of CMPND, appears as a
guest speaker, and the overview text also calls him editor of O'Reilly's Context Engineering
Handbook. Chroma is shown beside the instructors, but the page does not describe a partnership. We
read the course page through a Wayback Machine capture we made on 2026-12-12
([capture][dlai-ce-capture]); the lessons were not read. The page:

- has four modules: an introduction (what an agent's context consists of, how it fails, and context
  rot, the course's term for models doing worse as context grows, which it credits Chroma with
  naming), agentic search, context management and agentic memory;
- claims that enlarging the window or rewriting the prompt does not help, and that fixing the
  context does (the course's claim, not checked here);
- on search, covers several retrieval styles, tool descriptions, and registries that load tools only
  when needed, then chunking, code parsing and metadata, scored by precision and recall;
- on context management, covers pruning by hooks, compaction of long histories into summaries, and
  moving bulky documents and task state outside the window, comparing runs with and without each step;
- on memory, covers records kept between sessions, a decision for each new memory (store, change or
  drop it), and evals that include whether users stop having to repeat themselves;
- has learners write their own agent harnesses in plain Python, with no framework, and read the
  traces to check each change.

Our reading: the four modules are a course-sized version of practices the vendor-view paragraph
above lists (summarising threads, tool search) and of its open memory problem; the page does not make
that link.

**Quantified evidence for the thesis:** [The Harness Effect][harness-effect] (Sayed Ali et al., 31 authors, Jul 2026) shows the orchestration layer — not model choice — dominates agentic cost/quality: holding six foundation models constant (Claude Sonnet 4.6, Gemini 3.1, Gemini Flash 3.5, Qwen 3.6, GLM 5.1, Palmyra X6), a purpose-built "Writer Agent Harness" cut blended cost per task 41% ($0.21→$0.12), with the efficiency gain model-invariant (every model 33–61% cheaper) while quality gains correlated almost perfectly with each model's baseline strength (r=0.99) — direct quantitative support for *Agent = Model + Harness*.

**2026 harness-evolution research cluster:** three Aug–Sep 2026 arXiv papers extend the harness-as-evolvable-artifact line from [HarnessX][harnessx] (composable scaffolding evolved from execution traces) into concrete benchmarking and optimization. **HarnessDev** ([arXiv:2609.01437][harnessdev], Wu et al., Sep 2026) benchmarks whether LLMs can build and iteratively evolve their own execution harness (2,207 instances, 6 LLMs, 4 domains) — generated harnesses beat human-engineered references for writing and ML-experimentation tasks but lag for coding/research, and evolution gains transfer poorly across models. **AutoDesign** ([arXiv:2608.13560][autodesign-paper], [repo][autodesign-repo], Luo et al., Aug 2026, 262★ (checked 2026-11-26), MIT + third-party-notices addendum per its README; GitHub's detector reports NOASSERTION) frames design as a long-horizon agentic process and runs "Meta-Harness Optimization" — a meta-harness optimizer that recursively improves a task-specific *DesignHarness* from failure feedback — for +12.4% on academic paper-to-poster generation (78.32 on PosterBench). **RobustSGPO** ([arXiv:2609.09646][robustsgpo], Zhao et al., Sep 2026) controls the search space of semantic-gradient prompt optimization for harness evolution, lifting an AgentX brainstorming workflow's completion rate 60%→80% across 120 tasks. Full harness-as-primitive analysis: [harnessx-analysis.md][harnessx].

**Harness search, November 2026:** [HarnessFlow][harnessflow] and its baseline [Meta-Harness][meta-harness]
search over whole harnesses; results and caveats live in
[weco-aide-recursive-self-improvement-analysis.md § Harness search results](../non-cc/reference/weco-aide-recursive-self-improvement-analysis.md#harness-search-results).

**Rubrics as the evolution signal, December 2026:** [RHE, Rubric-guided Harness Evolution][rhe] (Fang et al., Zhejiang
University, Westlake University, Meituan and the University of the Chinese Academy of Sciences; arXiv preprint, submitted 2026-12-20) puts written behavioural
rubrics between the evidence from failed runs and the harness edits (prompts, memory, tools, middleware), so a change
is justified by a rule about behaviour rather than by one failed trace; a memory layer records where each rubric came
from. Per the paper's own tables, RHE beat the initial harness on all six model and benchmark pairs, for example
SWE-bench Verified with GPT-5 61.4% to 68.7% and AppWorld with GLM-5 75.0% to 92.2% (backbones GPT-5, GLM-5 and
MiniMax-M2.5; baselines: AHE, an iterative harness-evolution method, and two experience-based methods, ReasoningBank and ACE). Rubrics learned on SWE-bench Verified carried over to
AppWorld, but only a selected few helped: six rubrics the authors picked by hand against criteria fixed in advance raised MiniMax-M2.5 from 63.6% to 64.4% (eight picked by an LLM judge gave 64.1%), while
importing all 40 lowered it to 61.8%. Each figure is a mean of three runs, which the authors say does not
establish statistical significance. No code link or release statement appears on the abstract page, the full
HTML version or the Hugging Face papers page, and a GitHub search found none (checked 2026-12-22); the numbers are
the authors' own and unreproduced.

### Harness building blocks

Two terms that harness explainers use but this corpus had not defined; the other common ones
(context management, checkpointing, permissions, sandboxing, guardrails) have owners listed in the
[glossary](../glossary.md#harness).

- **Agent loop.** The model reads the task and its context, either answers or asks for one or more
  tool calls, receives the results, and goes round again. One pass is a *turn*; the loop stops when
  the model replies without asking for a tool. Anthropic's [agent loop page][cc-agent-loop] describes
  the Agent SDK this way (read 2026-12-03). Loop engineering, in the table above, is the cycle one
  level up: it schedules and resumes many such runs.
- **Tool calling** (also *tool use* or *function calling*). Instead of prose, the model returns a
  structured call to a tool it was given a definition for. With a client tool, the application runs
  the call and sends the result back; with a server tool, the provider runs it
  ([Claude tool use overview][claude-tool-use], read 2026-12-03). Benchmarks are in
  [programmatic-tool-calling-analysis.md § Tool use across model kinds](../non-cc/protocols/programmatic-tool-calling-analysis.md#tool-use-across-model-kinds).

- **Removing structure as models improve.** Anthropic's [Unhobbling agent harnesses][unhobbling] (Lance Martin, 2026-12-08, read 2026-12-14; hosted on claude.dev, which claude.com's navigation links as its "Developer blog" and whose page metadata names Anthropic as publisher) argues that harness structure added to patch older-model gaps can become cost without benefit. Figures are from its toy support-desk benchmark and are vendor-reported: a reviewer that checks every tool call raised cost per ticket by about 89% with no accuracy gain; forcing delegation of fact-finding to a specialist raised it by about 55% against offering the specialist; a verification ritual raised it by about 23% (Claude Opus 5.5). An undersized budget shown as a countdown, though nothing enforced it, made Claude stop and write hand-off notes that nothing picked up: with 6,000 tokens for a 12-ticket shift it resolved 41% of the last five tickets per shift (37 of 90), against 100% with the same countdown from 40,000 tokens (read 2026-12-24). The post ships two audit commands in the `claude-api` skill, `/claude-api harness-audit` for harness code and `/claude-api prompt-audit` for the prompts, tool descriptions and skills of custom Claude Platform harnesses, while `/doctor prompt-audit` checks Claude Code's own instructions such as CLAUDE.md and skills; on the same benchmark, with eight anti-patterns Anthropic planted itself and a result it calls illustrative, the audits cut cost per ticket by about 23% on average. Separately it states that Claude Code removed over 80% of its system prompt for newer models with no measurable loss on coding evaluations. These are the vendor's own numbers on a small benchmark, not an independent replication.
- **Source-code evidence.** The arXiv study [2609.00006][arxiv-harness-study] (Barbaste et al., submitted 2026-07-15, read 2026-12-14) audits the source code of eleven production coding harnesses (among them Claude Code, Codex CLI, Gemini CLI, OpenHands and Aider) and reports that none imports a general-purpose agentic framework and none retrieves code with vector embeddings; skills lead MCP in adoption there (9 of 11 against 8 of 11). These are the authors' counts over their own sample.
- **The ratchet (read 2027-01-01).** Each time the agent makes a mistake, change the harness so
  that, in Mitchell Hashimoto's words, "the agent never
  makes that mistake again" ([step 5 of his AI adoption post][mitchellh-adoption], 2026-02-05). He
  calls this harness engineering and adds that he does not know of a broadly accepted term for it.
  [Osmani][osmani-harness] (2026-04-19) heads a section "The ratchet: every mistake becomes a rule" and
  credits the term harness engineering to Vivek Trivedy. Hashimoto's post predates both OpenAI's
  (2026-02-11, in the table above) and [Trivedy's][lc-anatomy] (LangChain, 2026-03-10), so who used
  the term first is unsettled. Osmani also credits
  Trivedy with *Agent = Model + Harness*, which Trivedy's post states in its summary.
  HumanLayer's [*Skill Issue* post][hl-skill-issue] (Kyle, 2026-03-12, read 2027-01-01), which Osmani
  cites, also credits the term to Trivedy ("coined by Viv", the name linking his X profile; a figure
  below it is credited to his LangChain post), quotes Hashimoto, writes the split as "coding agent = AI model(s) + harness", and files harness
  engineering under context engineering, a term it credits to its cofounder Dex's *12-factor agents*.
  It is a secondary source for the term, not its origin.

### Framework, harness, runtime and builder

Four kinds of agent product that are often lumped together. These are our working definitions.
Harrison Chase's [LangChain post][lc-fhr] (2025-10-25, read 2026-12-13) separates the first three;
the fourth is ours. Here the words name products. Elsewhere in this doc, "harness" also names the
discipline in [§1](#1-the--engineering-ladder) and "runtime" the environment around the model.
In this section "runtime" means hosted or durable execution.

| Kind | What it is | Examples covered here |
|---|---|---|
| Framework | A library you write agent code with | [OpenAI Agents SDK, Google ADK, CrewAI][fw-list] |
| Harness | The running agent loop with tools, context management and permissions that you work inside | [Codex CLI][codex-cli], [Hermes Agent][hermes], [deepagents][deepagents] |
| Runtime | Hosted or durable execution with state, retries and scaling | [Temporal, Restate][durable], [AgentCore Runtime][agentcore], [Claude Managed Agents][cma] |
| Builder | A no-code or low-code product for assembling agents | [Copilot Studio and Agent Builder][copilot-studio] |

Where we differ: the post's runtime is about durable execution, streaming, human-in-the-loop and
persistence; it describes its harness as "more than a framework", treats Claude Agent SDK as a step
toward a general-purpose harness and allows that coding CLIs could count as harnesses; it has no
builder category. It admits the lines are blurry and calls
LangGraph "probably best described as both a runtime and a framework". Products also span kinds:
Anthropic's [Managed Agents overview][cma] calls it a "Pre-built, configurable agent harness that
runs in managed infrastructure" (a harness run as a runtime), and deepagents is a harness shipped as
a library on LangGraph.

### Four rings: a simplified view

A teaching picture, not a new definition; the definitions stay in the table above. A diagram by Shittu
Olumide ([image][rings-img], hosted by KDnuggets) draws four concentric rings with the caption "Each layer
contains the one before it." It accompanies *An Introduction to Loop Engineering* (2026-07-23, on
machinelearningmastery.com, as linked from the [KDnuggets roundup][kdn-roundup]); the article page
(`machinelearningmastery.com/an-introduction-to-loop-engineering/`) refuses automated clients (HTTP 403),
so only the image and the roundup were read (2026-11-25). KDnuggets now refuses automated clients too, so
both links point to archived copies (image 2026-08-23, roundup 2026-07-28; read 2026-12-19); the live
addresses are `kdnuggets.com/kdnuggets-weekly-roundup-2026-07-20` and
`kdnuggets.com/wp-content/uploads/KDN-Shittu-A-nested-rings-diagram-of-four-concentric-circles.png`.

| Ring, inner to outer | Date on the diagram | What it adds (our words) |
|---|---|---|
| Prompt engineering | 2022–2024 | the wording of one call |
| Context engineering | 2025 | what the model sees at each step |
| Harness engineering | early 2026 | the runtime around the model: tools, state, checks |
| Loop engineering | 2026 | when the work repeats and when it stops |

- **Dates mark when a term spread, not when the practice began.** The table above dates prompt
  engineering to the GPT-3 era (2020), context engineering to June 2025, harness engineering to OpenAI's
  February 2026 post and loop engineering to Osmani's June 2026 post.
- **Which ring is outermost is contested.** [Avi Chawla][chawla-rings] (2026-07-03) uses the same order
  ("Each one wraps the last, and the model sits in the middle"), and [codecentric][cc-loop] puts the loop
  on top ([§ Loop engineering in practice](#loop-engineering-in-practice)). [Simpliaxis][simpliaxis-rings]
  (2026-10-13) makes harness engineering the outermost layer and notes that writers disagree, and this
  landscape's nesting line above also places the loop inside the harness definition. The readings use
  "harness" differently: the runtime around one agent (the loop sits outside it) or the whole environment,
  schedules and triggers included (the harness sits outside).
- **Academic framing is a progression, not nesting.** [Lulla et al.][loop-study] (arXiv 2608.21884) say
  developer guidance "has moved up several levels of abstraction", "from phrasing prompts to engineering
  context to configuring the harness around the underlying model"; the survey by [Guo et al.][harness-survey]
  (arXiv 2606.20683, 17 authors) traces agent systems "from prompt engineering to workflows and context
  engineering, harness engineering, and agent-native training". Neither abstract claims that one layer
  contains another (full texts not read).
- **Use:** the rings are a fair first picture of what each term adds, and their inner-to-outer order
  matches the fix-order heuristic below (context, then harness, then loop). For design, use the table and
  the nesting line.

### Loop engineering in practice

One cluster, not seven corroborations: the sources below date from 2026-06-07 to 2026-07-22, restate Osmani's post or each other, and most sell something (noted per source). Only the Claude Code article documents shipped features; the rest are vendor guidance or practitioner claims.

**Systematic evidence.** The one systematic study found in this pass (arXiv and web search, 2026-11-25), [Lulla et al.][loop-study] (arXiv 2608.21884, 5 authors, v1 2026-08-22, v3 2026-10-22; abstract read 2026-11-25), reviews this grey literature, which recommends scheduled or event triggers, machine-checkable stop conditions, state files and token budgets, and mines 217 open-source repositories with agent loops (out of 36,710 searched): nearly all commit the configuration that starts the loop, almost none commit the recommended state files, and of the claimed benefits the abstract says "These sources provide no systematic evidence".

**Provenance.** [Osmani][osmani-loop] (2026-06-07, practitioner) defines a loop as a recursive goal and the job as designing the system that prompts the agent; he credits Peter Steinberger and Cherny for the framing and does not name a coiner. One secondary source has him posting the day after a Steinberger statement; an earlier, undated Steinberger statement is reported secondhand and was not reached. swyx's "Loopcraft: the art of stacking loops" (Latent Space AINews, 2026-06-12) is a parallel framing: stack loops. The live URL, `latent.space/p/ainews-loopcraft-the-art-of-stacking` (linked from the LangChain article), returned 404 on 2026-12-14, so we read a [Wayback capture of 2026-06-25][swyx-loopcraft]. The issue gathers "design loops, don't prompt" remarks (one linked to Steinberger's X account, one credited only to "Boris" through a third-party post) and a talk by "Andrej" on autoresearch about taking yourself out of the loop, then argues the long game is stacking loops, knowing when to step down a loop for reliability and up a loop for leverage. [LangChain][lc-loop] (2026-06-16), [Kilo][kilo-loop] (2026-06-10), [Data Science Dojo][dsd-loop] (2026-06-24), [codecentric][cc-loop] (2026-07-06, which names Osmani as coiner), [IBM][ibm-loop] (2026-07-17) and [Augment][augment-loop] (2026-07-22) restate it; IBM and Data Science Dojo name no coiner. Huntley's Ralph loop (2025) predates all of these; Greyling's repo (created 2026-06-09, after Osmani's post) is a later concrete reference (row above).

**Anatomy.** Vendor-guidance consensus: trigger, execution, verification, outcome, improvement ([Augment][augment-loop]); goal, action, observation, adjustment ([IBM][ibm-loop]). [LangChain][lc-loop] (Sydney Runkle, read 2026-12-14) names four stacked loops: agent, verification (grader sends failures back), event-driven (schedule/webhook), hill-climbing (trace analysis updates prompts, tools and graders). [Osmani][osmani-loop] lists automations, worktrees, skills, connectors, sub-agents and persistent state (a markdown file or board). The author's own canvas ([Lindenberg's loop-engineering-canvas][lindenberg-canvas], 36 stars as of 2026-11-23, NOASSERTION licence, one-author template, not adoption-backed) adds explicit Limits (budget, max iterations, no-progress detection) and Observability fields; use as a checklist, not a standard.

**Loop vs harness vs context.** [codecentric][cc-loop] (practitioner/consultancy claim): context supplies the right tokens, the harness adds guardrails (feedforward guides, feedback sensors), the loop automates repetition on top; each layer inherits the weaknesses below it, so fix context, then harness, then loop. Definitions stay in the table above; this is a sequencing heuristic, consistent with the nesting line above.

**What Anthropic documents (first-party).** [Getting started with loops][claude-loops] (Delba de Oliveira and Michael Segner, 2026-06-30) names four loop types: "Turn-based", "Goal-based (/goal)", "Time-based (/loop and /schedule)" and "Proactive loops" (event or schedule, no real-time human). For `/goal` an evaluator model checks the stop condition, with a maximum turn count; deterministic criteria work best. Feature detail lives in [CC-goal-analysis.md][cc-goal], [CC-loop-cron-analysis.md][cc-loop-cron] and [CC-web-scheduled-tasks-analysis.md][cc-sched]; not restated here.

**Best practices (vendor guidance unless noted).**

- **Separate maker and checker:** a second agent with fresh context reviews ("Loops that write code need loops that check it", Anthropic); Osmani and IBM say the same. Treat "done" as a claim to verify.
- **Stop conditions and budgets:** write a goal checkable by a machine, with a turn or iteration cap; Anthropic adds scripts for deterministic steps, match the primitive and model to the task, pilot before large fan-out, and set schedule intervals to how often the watched data changes. [Data Science Dojo][dsd-loop] lists circuit breaker, heartbeat and bounded execution among ten patterns (vendor listing).
- **State outside the loop:** progress in a file or task board so each run starts informed ([Osmani][osmani-loop], [IBM][ibm-loop], [codecentric][cc-loop]).
- **Human checkpoints by risk, not as a fallback;** approval for sensitive actions, and human review of harness changes ([Augment][augment-loop], [LangChain][lc-loop]).
- **Feed traces back:** improve prompts, tests and graders from run traces ([LangChain][lc-loop], [Augment][augment-loop]); Anthropic: encode each missed standard into the system.
- **Start narrow:** pick one task where you are the bottleneck, run it, watch where it stalls ([Anthropic][claude-loops], [Kilo][kilo-loop]).
- **Risks:** thrashing, overfitting to tests, context drift ([Kilo][kilo-loop]); comprehension debt and uncritical acceptance of output ([Osmani][osmani-loop]); a critic notes a loop around an LLM call is "just a while loop" ([Augment][augment-loop], reporting it). Augment's cost claim for its own review loop is a vendor claim, unmeasured here.

**Later practice note.** [Osmani][osmani-loop-practice] (2026-08-14, outside the cluster above) adds a
stop rule: the same command a third time with no change from the second means it is probably time
to stop. He describes the `/goal` evaluator as checking the transcript against the hard rules you gave
it, not judging whether the work is good (our reading: a goal still needs tests or a reviewer behind it).

**Vendor stakes:** IBM (Bob is named among the agents), LangChain (LangSmith), Augment (Cosmos), Kilo (Kilo Code), codecentric (consulting) and Data Science Dojo (bootcamps) each promote a product; Anthropic's article describes its own product. No Linear-specific loop material was found in these sources beyond Osmani's passing mention of a Linear board as persistent state, so none is added.

**Design lens — graph engineering names the wiring, not new model behavior:** André Lindenberg's *From Loops to Graphs* (LinkedIn, 2026-07-25; `linkedin.com/pulse/from-loops-graphs-andré-lindenberg-m8jae`) reads the term above against the software factories already shipping — StrongDM, OpenAI's Symphony, Stripe's Minions, Ramp's Inspect, WorkOS's Project Horizon — as graphs that were "always there": intake, builder, review, test and incident-feedback nodes wired by edges, each edge only as trustworthy as the gate sitting on it. "A graph's throughput is set by its narrowest verified edge, not by its widest generating node." A second dated use of the term, from a training-course vendor, is [Analytics Vidhya][av-graph] (2026-08-04, read 2026-12-14): a loop is a graph with one node that cycles back on itself, each graph node runs its own discover-plan-execute-verify loop, and the graph question is what is permitted to continue onward, not what the agent does. It restates the node-is-a-loop reading above and adds no adoption evidence. A third, same-day use is Sarthak Rastogi's newsletter post [Harness, Graph, and Loop Engineering][sarthak-graph] (Substack, 2026-08-04; the live page `sarthakai.substack.com/p/harness-graph-and-loop-engineering` refused our fetchers with HTTP 403 on 2026-12-14, so we read a Wayback capture of 2026-11-15). It stacks prompt, context, harness, loop and graph so that each layer contains the one below, says most tasks still need only a good harness, and dates the term to Steinberger's 2026-07-18 question on X, as the row above does; its adoption examples are secondhand, and its account of a fabricated "Stanford grant" for graph engineering is unverified here. Deeper coverage of the same human-gate convergence (spec and merge as the two gates that hold, Dex Horthy's `wsff.md` dissent on why lights-off factories degrade) already lives in [software-factory-landscape.md §(c)][software-factory] — this entry is the ladder-rung framing, not a restatement.

**Is "graph engineering" an emerging theme? (read 2026-12-10).** LangChain, which builds on the idea, answered the coining post four days later ([*3 Years of Graph Engineering with LangGraph*][lc-graph], Sydney Runkle and Harrison Chase, 2026-07-22). The post says the term "surfaced this weekend" from a tweet and joins prompt, context, harness and loop engineering as a buzzword, yet calls representing agentic systems as graphs "a very reasonable way to harness the power of LLMs", because the builder can hold the agent to set paths. Its figure of "65M+" LangGraph downloads a month is LangChain's own claim; [langchain-ai/langgraph][langgraph-repo] has 46,051 stars and an MIT licence (`gh api`, 2026-12-10). In research, the survey [*Graph Engineering in the Era of LLM Agents*][graph-eng-survey] (arXiv 2608.21156, Feng et al., abstract read) introduces graph engineering as "an emerging paradigm" for agent systems, and [Lulla et al.][loop-study] (arXiv 2608.21884) date loop engineering to June 2026 and say its adoption "has not yet been measured". An arXiv API phrase search over titles and abstracts gives a rough minimum count, since papers that use the idea without the phrase are missed. Only the agent sense is kept (knowledge-graph engineering and human-in-the-loop engineering are dropped), and papers are bucketed by the month in their arXiv ID:

| Phrase | Papers in 2026 | By month |
|---|---|---|
| graph engineering | 9 | Jul 1, Aug 2, Sep 3, Oct 1, Nov 2 (three share the authors Sakhinana and Runkana) |
| loop engineering | 16 | Jun 2, Jul 4, Aug 6, Sep 2, Oct 1, Nov 1 |
| harness engineering | 60 | Feb 1, Mar 3, then 5 to 9 a month from April to November |

Our reading: "graph engineering beats loop engineering" is a naming contest, not a measured trend. Both terms are months old and small next to harness engineering, and the practice graph engineering names (agents as nodes, gated edges) is what LangGraph was built for, so the row above stays "Emerging / contested naming".

**Outlook, checked against the KB (read 2026-12-10).** The survey's future-direction section (§ 5) proposes ontology engineering as the stage after graph engineering, and § 6.1 to 6.5 list open challenges. We read those sections in the v2 HTML ([arXiv 2608.21156][graph-eng-survey]) and paraphrase them below. The table maps each to what this KB already holds.

| Survey item (§) | What the KB already covers | Gap |
|---|---|---|
| Ontology engineering as next stage (5.2) | Products: [Genie Ontology](../non-cc/agents/databricks-genie-analysis.md#genie-ontology), [Helix Foundry](../non-cc/context-memory/helixdb-analysis.md#helix-foundry) | "Ontology as the next engineering discipline" is the authors' proposal; no study of it in the KB |
| End-task success is not enough to show system intelligence (5.1, 5.2.3) | Adjacent only: [workflow-frameworks-landscape.md](../non-cc/frameworks/workflow-frameworks-landscape.md) on which "multi-agent" systems are agents | No row on a measure of system-level behavior |
| LLM-built ontologies need validation (6.1) | Human-reviewed drafting in [Helix Foundry](../non-cc/context-memory/helixdb-analysis.md#helix-foundry); plan, apply, monitor and roll-back in [Ontology change control](../non-cc/infrastructure/graph-databases-query-languages-landscape.md#ontology-change-control) | Covered, as shipped practice |
| Graph-native capability substrate for models, tools, skills and memory (6.2) | Graph memory and GraphRAG in [agent-frameworks-infrastructure-landscape.md §4 and §7](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#agent-native-graph--hybrid-rag-platforms) (Mem0, Cognee) | The pieces exist separately; no row holds a single typed graph over all capability families |
| Self-evolving graph systems; runtime adaptation differs from persistent change (6.3) | Memory-level only: [self-evolving memory failure modes](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#self-evolving-memory-failure-modes-of-the-evolution-loop) | Evolution of the workflow topology itself is not covered |
| Graph-native agent OS (6.4) | Durable execution as the separate state and recovery layer: [workflow-frameworks-landscape.md](../non-cc/frameworks/workflow-frameworks-landscape.md#durable-execution-the-layer-the-catalog-omits) | No row on an agent OS built on a graph; a search for AIOS found no body-text hit in the non-cc docs |
| Privacy and ethics of shared graph state (6.5) | Generic law touchpoints in [privacy-law-touchpoints-landscape.md](privacy-law-touchpoints-landscape.md) | No graph-specific material |

The outlook is the authors' forecast, not evidence: none of these directions is measured in the survey, and the KB's coverage shows only that parts of it already ship as separate products.

**Autonomy on two axes (read 2027-01-01).** [Osmani][osmani-autonomy] (2026-07-02) argues that
current agent capabilities do not fit a single ladder (he contrasts Steve Yegge's) and sets out two
axes, agency and orchestration. He then maps them onto one six-level climb, from level 0 (Assist)
to level 5 (Managed-by-exception orchestration), on the grounds that orchestration only comes in
near the top. Treat it as a practitioner framing, not a measured
scale; Shapiro's single-ladder levels follow in the next paragraph.

**Harness engineering's Verification axiom — three 2026 data points on its cost (design lens, Lindenberg's *Artificial Engineering*):** Dan Shapiro's zero-indexed six-level framework ([*The Five Levels*][shapiro-five-levels], 2026-01-23) names Level 3 as the rung most teams get stuck on — "Your life is diffs," his own words for the agent generating while a human reviews every line — and Level 4 ("Then you leave for 12 hours, and check to see if the tests pass") as the one the Verification axiom actually describes — machine verification standing in for unread diffs. The jump is not free: METR's randomized controlled trial (16 experienced open-source developers, 246 real tasks, [metr.org][metr-rct], 2025-07-10) found that developers had forecast a 24% speedup, still believed afterwards that AI had made them 20% faster, while the clock measured them 19% *slower* (METR's page lists no confidence interval, reports the clustered-error figures as forthcoming and now marks the results out of date; read 2026-12-10). METR's [February 2026 follow-up][metr-uplift] (57 developers, 143 repos, 800+ tasks) estimates -18% for returning developers (CI -38% to +9%) and -4% for new ones (CI -15% to +9%). METR labels them "a speedup of -18%" and "the estimated speedup is -4%", on the same scale as the 2025 study's tasks taking "19% longer", and writes "Our raw results show some evidence for speedup", so a negative number means faster (read 2027-01-01); both intervals include zero. METR calls this "an unreliable signal of the current productivity effect", mainly because developers who would not work without AI dropped out; the pay cut from $150 to $50 an hour "also likely contributed" (read 2026-12-10; quote read 2027-01-01). [Faros AI][faros-whiplash]'s own published telemetry (AI Engineering Report 2026: 22,000 developers, two years, 4,000 teams, analysis as of March 2026; read 2026-12-10) shows the cost side at the fleet level: +242.7% incidents per PR and +54% bugs per developer accompany high AI adoption. This is vendor-published and correlational: per team, Faros compares the two quarters of lowest with the two of highest adoption (weekly active users above 50%) and keeps metrics with a significant Spearman correlation, so it is not a trial, and it measures adoption intensity, not Shapiro's levels. A [later Faros report][faros-speed-trap] (2026-09-18, the most recent 12 months at deeper adoption) gives +14.5% incidents per PR, PRs merged without review up 76.3% (a 31.3% rise in the earlier report; the later post: "That figure has increased to 76.3%") and PR size +71.8%, so quote the 242.7% figure with its date. The later post also gives monthly incidents +125.4% and time in QA +300.6%, and calls agentic review "the first promising countermeasure": teams that use it heavily see faster first reviews and lower change failure rates, a finding Faros itself calls correlational, adding that "unreviewed merges continue to rise even where adoption is high" (read 2027-01-01). Lindenberg reads that fleet-level telemetry as the shadow of teams staying parked on Level-3 review load instead of building a Level-4 verifier (Lindenberg, *The Most Expensive Rung on the Ladder*, LinkedIn, 2026-08-08, `linkedin.com/pulse/most-expensive-rung-ladder-andré-lindenberg-l2oqe`; *The Half We Don't Budget For*, LinkedIn, 2026-08-01, `linkedin.com/pulse/half-we-dont-budget-andré-lindenberg-pinxe`).

  **Specula** (renamed Specular, repo `specular-org/Specular`, checked 2026-11-22; [arXiv:2607.25333][specula-arxiv], Cheng et al., 9 authors, Jul–Aug 2026 v2 — already cited for its security-bug-finding angle in [agent-code-analysis-landscape.md][acal], not restated here) is a concrete Level-4 verifier for concurrent/distributed system code: coding agents write TLA+ specs, instrument the real code to collect execution traces, and pair trace-conformance checking with invariant checking so neither an overfit model nor an under-specified one passes alone. Verified directly from the paper: 48 OSS projects (36 distributed, 12 concurrent; 7 languages; 2K–95K LoC), 249 bugs found (207 new, 42 previously known), 89 reported to maintainers of which 68 are confirmed and 24 fixed; cost per system check $19–$168 (median $57; 1.43–9.86 hours); on a five-system subset (Autobahn, CometBFT, libspdm, MongoDB, sofa-jraft) scored against its own SysMoBench-derived quality metric, specification quality holds at 93% overall with Claude Sonnet-4.6 but falls to 47% with Haiku-4.5 — the verifier's own reliability is model-dependent. The companion benchmark [SysMoBench][sysmobench-arxiv] (Cheng et al., arXiv:2509.23130, Sep 2025 – Jan 2026 v3) independently scores AI-generated TLA+ models against syntax/runtime/conformance/invariant metrics across eleven real system artifacts; its own write-up ([SIGOPS blog][sysmobench-writeup], fetched 2026-09-30) confirms the newsletter's aggregate — "even the latest leading LLMs average around 46% on conformance and 41% on invariant" — with three named failure modes: a ZooKeeper vote-storage model that unions old and new votes where the real system's map overwrites the previous one, a ZooKeeper leader-election model that fuses two sequential steps into one guarded atomic action, and a model that reproduces the Raft paper's own appendix rather than Etcd's actual implementation.

  **Bend 2** ([bendlang/bend][bend-repo], Apache-2.0, 23,165★/713 forks — `gh api`, 2026-09-30) is a harder Level-4 bet: its own README poses "how can you trust AI code, without reading it?" and answers that its compiler "guarantees" a declared `LAWS.bend` rule always holds "by demanding mathematical proof whenever your code is edited" (README fetched via `gh api repos/bendlang/bend/readme`, 2026-09-30) — Lindenberg's framing reads that as rejecting sampling-based verification (tests, review) in favor of a categorical gate. Its Hacker News launch thread ([item 49746163][bend-hn], 616 points/327 comments as re-verified 2026-09-30) carries the sharpest objection in public — "the issue is I'll have to vibecode all the laws and the laws could be wrong" (user garrisonj) — because the laws are still written by someone, so Bend hardens what was specified without closing the completeness gap. Martin Kleppmann's cost anchor for this style of verification ([kleppmann.com][kleppmann-sel4], 2025-12-08) is the seL4 microkernel: as of 2009, 8,700 lines of C required 20 person-years and 200,000 lines of Isabelle proof — 23 lines of proof for every line of implementation (Lindenberg, *Laws Instead of Diffs*, LinkedIn, 2026-09-19, `linkedin.com/pulse/laws-instead-diffs-andré-lindenberg-wxlmf`).

  **Truss** ([finiteloop/truss][truss-repo], Apache-2.0, 867 stars, created 2026-11-30, last push 2026-12-04; `gh api` read 2026-12-07) is a prototype language for agent-written software whose README sets "optimize for human verification" against "optimize for human editing": a package states a contract, each provider ships a proof that it satisfies it, and dependents check the proof instead of re-verifying. It is another Level-4 bet in the Bend 2 mould, with the same open question of who writes the contract. Its own CRC-32 library README says a proof that the checksum matches the polynomial definition "remains open" (read 2026-12-07): the checked claims are chunk-split consistency and fixture vectors, so "verified" there covers less than the name suggests. Three papers sharpen the spec-side risk (arXiv abstract pages read 2026-12-07): [VeriContest][vericontest] (1,006 Rust/Verus problems; the strongest of ten models reaches 97.51% on natural-language-to-code but 57.16% on specification generation, 13.82% on proof generation and 6.76% end-to-end); the follow-up [Rust-Prover paper][rust-prover] (counting 1,007 problems) restates the specs as theorems in Lean 4 and reports all 1,325 proved, 1,259 of them in one run of under 32 hours on Claude Opus 5.5 at a median of 3.2 minutes and $1.17 per proof; and [Verified but Vacuous][vacuous], where 99.1% verifier acceptance on HumanEval under Claude Opus 4.7 came with only 1.9% of outputs carrying a certificate bound to a spec-defined predicate. Practitioner reading (Lindenberg, *The Spec Is the New Diff*, LinkedIn, 2026-12-05, `linkedin.com/pulse/spec-new-diff-andré-lindenberg-vxu6e`; LinkedIn — not link-checked; opinion, not re-verified beyond the sources above): before trusting an agent-supplied proof, read what the postconditions promise, look for vacuous clauses (`else { true }`, `sorry`, new axioms), and ask who wrote the spec.

  **Rattle** ([anthropics/rattle][rattle-repo], Apache-2.0 per its LICENSE file, 32,752 stars (`gh api`, read 2026-12-24; 31,233 on 2026-12-22), created 2026-12-17; README read 2026-12-22) is a Rust-like, dependently typed language whose stated goal is end-to-end verification "all the way down to their executable's bytes" for x86-64 Linux. Functions carry `requires` and `ensures` contracts written in AnTT, the repo's own dependent type theory and proof assistant; the compiler lifts them into proof obligations over its MIR (the compiler's intermediate representation) and each verified backend proves it preserves the program's semantics. The proofs end at a formal x86 and Linux model, written in Lean and in AnTT, whose match with real hardware the README says is tested, not proved. The trusted base is stated openly: the frontend from Rattle source to MIR is trusted (the surface language has no defined semantics yet), the AnTT kernel is new and unverified, and the shipped `rattle` executable is not itself verified ([threat model][rattle-threat], read 2026-12-22). Status is the opposite of a product: the README opens "Research preview. Not maintained and not accepting contributions", warns it is not security audited, and says both AnTT and Rattle have known holes. The README's demos (a verified compiler for a small expression language, a zlib it reports as about 1.5x as fast as libdeflate in a "preliminary" benchmark, a ray tracer) are vendor claims we did not rerun. In our reading it is another Level-4 bet in the Truss mould, but with the specification risk named in the threat model: you still review the contracts, because a contract "can say less than it appears to". The repo has no releases or tags and one visible commit (rechecked 2026-12-24), and we found no announcement: no Rattle post appeared among the recent entries on anthropic.com/news or anthropic.com/research (listing pages checked 2026-12-22; the engineering blog and older entries not checked), so the repo itself is the only first-party source found.

  **A secondary guide, and the tools that verify Rust today.** [rattle.fast][rattle-fast] describes itself as an independent field guide to Rattle and names Dr. Alexy Khrabrov as its author; it is not an Anthropic source (read 2026-12-24). It gathers free books and a source-build walkthrough, describes a package registry, the [den][rattle-den] (Rattle packages it calls scutes, plus Rust crates it says were proved with Rattle or checked with a tool it calls Rox), and runs an [audits page][rattle-fast-audits] with its own reviews of a security audit and a machine-learning audit of Rattle. We read neither the reviews nor the audits. Its [prover comparison][rattle-fast-provers] sets Rattle beside Verus and Google's Anneal and argues that both rely on the Rust compiler to preserve what they proved, where Rattle proves its backend. Rattle's own trusted base, stated above, agrees on Rattle's side (a trusted frontend, verified backends); the claims about Verus and Anneal are the guide's. The tools below verify ordinary Rust; each row is read from the repo's README, its license files or README license section, and `gh api` (read 2026-12-24):

  | Tool | Approach, per its README | License | Stars |
  |---|---|---|---|
  | [Verus][verus-repo] | Developers write specifications and Verus statically checks the Rust code against them, using solvers; supports "a subset of Rust" | MIT | 4,486 |
  | [Anneal][anneal-repo] (Google) | Captures MIR; specifications and proofs in Lean 4; outputs a "receipt" of what is proven, assumed and not correct; "alpha quality software in rapid development" | BSD-2-Clause OR Apache-2.0 OR MIT | 4,853 |
  | [Kani][kani-repo] | Kani is "a bit-precise model checker for Rust": it checks undefined behaviour, panics, overflows and function contracts | MIT and Apache-2.0 | 3,985 |
  | [Creusot][creusot-repo] | A "deductive verifier for Rust code"; translates Rust to Coma, a language of the Why3 platform | LGPL-2.1 | 2,035 |
  | [Aeneas][aeneas-repo] | MIR, via Charon, to a pure lambda calculus; backends for F\*, Coq, HOL4 and Lean | Apache-2.0 | 1,578 |

  **exotic-s4** ([kim-em/exotic-s4][exotic-s4], Apache-2.0, 8 stars, created 2026-12-05; `gh api` and `PLAN.md` read 2026-12-08) applies the same Level-4 gate to mathematics. It is a race to formalise in Lean a recently claimed disproof of the smooth four-dimensional Poincaré conjecture; the mathematical claim is not assessed here. `PLAN.md` splits the target theorem into a 110-node blueprint DAG. `sorry` appears only in `Prop` positions, never in a definition, so an open theorem node "can be handed out now" as it stands. An owners table assigns directories to named agents (a certificate agent, a topology agent and others). In our reading the proof checker is the judge no contributor can edit, which is what lets the nodes run in parallel. Of the latest 100 commits, 45 carry a Claude co-author trailer. That shows AI co-authorship, not how autonomous the work is. The repository is three days old, so read it as a pattern rather than a result.

  **Blood: a fast check loop instead of proofs.** [Blood][blood-repo] (MIT per its LICENSE file, copyright
  Anomaly, the company behind OpenCode; 11,205 stars, created 2026-12-12, release v0.0.23 on 2026-12-25;
  `gh api` and README read 2026-12-25) is a new systems language that compiles to native code and
  WebAssembly. Where Rattle proves, Blood tests: functions declare the services they use (file system,
  clock) so tests can swap them, it supports property-based testing and model checking of finite models
  (the latter through its `verify` library), and `blood check` and `blood test` reuse earlier results. The README reports a one-line compiler
  change checked in about 0.2 seconds across Blood's own 3.6 million lines; that is a vendor figure we did
  not rerun. It ships a skill for coding agents in the repo and, besides an install script, also suggests installing it by prompting one.
  The README opens with "early pre-alpha", no backward compatibility before 1.0, known gaps in the
  ownership checker and unaudited cryptography, and the project takes no outside pull requests. In our
  reading it is a bet on fast feedback for agents rather than on proofs; its star count after two
  weeks says it drew attention, not that anyone uses it.

  **Lean FRO's AI projects, and a human-paced counterpoint.** [Lean][lean] (Apache-2.0 per [leanprover/lean4][lean4-repo]; latest release v4.36.0, 2026-11-16, `gh api` read 2026-12-08) is maintained by the non-profit Lean FRO. Its six-month [roadmap][lean-roadmap] (September 2026 to February 2027, read 2026-12-08) runs three AI projects: Tau Ceti, where "mathematicians choose the targets, AI agents author the proofs, and AI reviewers judge every pull request against open rubrics before it can merge"; Hex, where the FRO writes the specifications and "AI agents implement both the executable code and the formal proofs"; and Palomar, a registry of Lean-verified results, which the roadmap motivates by the growing volume of AI-generated mathematics. Under tooling, the same page calls lean-beam "how AI agents interact with Lean" and reports that "AI-generated proofs are becoming a major source of grind and bv_decide usage". In our reading Hex is the Level-4 split applied to software: people own the specification, agents own code and proof, the kernel judges, and the open question is the one Truss leaves above, who checks the specification. [teorth/analysis][teorth-analysis] (Apache-2.0, 2,019 stars, created 2025-05-31, pushed 2026-11-29; `gh api` and README read 2026-12-08) is Terence Tao's Lean companion to his textbook *Analysis I*. Exercises stay as `sorry`s for readers to attempt in their own forks, and the README says he does not intend to put solutions in the repository. It lists LeanCopilot among Lean extensions but does not say whether AI wrote any of the formalisation. Each open exercise is a target the kernel can judge, the "uneditable original" of the pointable-work lens below.

**Design lens — "pointable" work (single-source, practitioner claim; Lindenberg, *Point It at Something*, LinkedIn, 2026-11-21, `linkedin.com/pulse/point-something-which-work-agent-can-finish-alone-andré-lindenberg-sfm6e`):** a job is safe to leave an agent on alone when an original it cannot edit judges the result; checks are ranked by who could have fooled them: the agent's own word weakest, then tests the agent wrote or can edit, then a recorded original it cannot edit, and on the top rung a small formal statement checked by tools its author cannot touch (the article's example is a Lean-checked proof). The one measured example is [rust-anything][rust-anything], whose README (MIT, created 2026-11-16, 8,615★ in about a week via `gh api`, 2026-11-23; adoption beyond stars not shown) reports 15,861 of 17,224 recorded Prettier runs fully in Rust, all 17,224 matching, 7.9% handed back to Prettier. Those are the project's own figures; the ladder framing itself is not independently corroborated. The article was re-read in full on 2026-12-14 (via polyfetch); the rust-anything figures above match it, and its five conditions for pointable work (an authority exists, behaviour shows at a recordable boundary, the agent cannot edit the check, the job can ship half done behind a fallback, something looks outside the check) are the article's own.

**Design lens — three kinds of debt (Lindenberg, *Comprehension Debt: What a Codebase Map Can Pay Back*, LinkedIn, 2026-11-07, `linkedin.com/pulse/comprehension-debt-what-codebase-map-can-pay-back-andré-lindenberg-x10rf`):** split the debt into code (technical), people's shared understanding (cognitive) and unwritten goals (intent), and buy a different fix for each. The split is corroborated outside the newsletter: [Storey, arXiv:2603.22106][storey-debt] (2026-03, v4 2026-04) proposes a "Triple Debt Model" of technical, cognitive and intent debt; the Thoughtworks Radar lists [Codebase cognitive debt][tw-cognitive] (Techniques, ring Caution, published 15 April 2026, no longer on the current edition; the page states no volume number, and its PDF link name suggests Vol. 35; read 2026-12-10); [Osmani's Comprehension Debt essay][osmani-comp] (2026-03-14, his own site; read 2026-12-10) defines the term as the gap between how much code exists and how much any human understands, and is the practitioner origin cited here; whether another person coined it first was not checked. It connects to the loop risk above: unattended loops grow comprehension debt.

**DeepLearning.AI course: Loop Engineering with LangChain Deep Agents.** DeepLearning.AI lists this as a
short course: intermediate level, 1h16m, with 8 video lessons, 4 code examples and 2 graded assignments
(as listed on 2026-12-12; the page shows "Updated Dec 10, 2026"). Its overview names Sydney Runkle,
a LangChain product manager who maintains Deep Agents, and Esmaeil Gargari of DeepLearning.AI as
its teachers, and LangChain is shown beside them. We read the course page through a Wayback Machine
capture we made on 2026-12-12 ([capture][dlai-loop-capture]); the lessons were not read. The page:

- teaches, as build-along lessons, the four loops the [Anatomy](#loop-engineering-in-practice)
  paragraph above attributes to LangChain (agent, verification, event-driven, hill-climbing); in its
  verification loop an evaluator scores the result against a rubric and returns notes for a retry,
  and the fourth loop lesson is titled Learning loop (we take it to cover hill-climbing);
- builds every loop on one running example, a requirements-review agent that reads software specs
  and flags what is stated, unclear, assumed or needs asking;
- includes a primer on Deep Agents, LangChain's agent harness (see
  [deepagents-analysis.md](../non-cc/frameworks/deepagents-analysis.md)).

Our reading: the course is the hands-on form of LangChain's four-loop split; the page does not cite
the blog post, and its agent loop is the inner loop listed under
[Harness building blocks](#harness-building-blocks).

**Review capacity and the Jevons paradox (hypothesis lens, read 2026-12-10).** Jevons wrote in [*The Coal Question*][jevons-ch7] (1865, ch. VII) that it is "wholly a confusion of ideas to suppose that the economical use of fuel is equivalent to a diminished consumption", and that new modes of economy lead, as a rule, to more consumption. The economics literature on this "rebound effect" is more guarded: [Sorrell et al. (2009)][sorrell-direct] put the direct rebound for household energy services in the OECD generally below 30%; [Sorrell (2009)][sorrell-revisited] judged the evidence for backfire "far from conclusive" but suggestive of larger economy-wide rebounds than assumed; Gillingham et al. (2016, Review of Environmental Economics and Policy, `academic.oup.com/reep/article/10/1/68/2605677`, plain text because the publisher returns 403 to link checkers) found little support for backfire and said the macroeconomic effect is still poorly understood (abstracts read via RePEc and the publisher page). Applied to AI, the premise is that cheaper code generation raises change volume until review and comprehension, which do not get cheaper, become the constraint. The first half has support: [Epoch AI][epoch-price] (2025-03-12) finds the price for a fixed capability falling 9x to 900x a year across milestones (about 40x a year for GPT-4-level GPQA Diamond), though it says the fastest declines were recent and may not persist. No source read here measures an elasticity of code volume to generation cost.

| Claim | Study | Design | n | Result | Evidence level |
|---|---|---|---|---|---|
| Developers misjudge AI's effect | [METR 2025][metr-rct] | Randomized trial | 16 developers, 246 tasks | Forecast +24%, believed +20%, measured 19% slower; marked out of date | Observed, small sample |
| Same, later | [METR 2026][metr-uplift] | Follow-up with selection problems | 57 developers, 800+ tasks | -18% and -4% change in task time (negative = faster), both CIs include zero; METR calls it unreliable | Observed, METR's own caveat |
| High adoption comes with more output and worse quality | [Faros 2026][faros-whiplash] ([PDF][faros-whiplash-pdf]), [later report][faros-speed-trap] | Vendor telemetry, within-company correlation | 22,000 developers, 4,000 teams | Incidents per PR +242.7% (PDF p. 20), later +14.5%; PRs merged without review +31.3% (p. 15), later "increased to 76.3%" (no baseline given); first report also: code churn (lines deleted to lines added) +861% (p. 10), median time in PR review +441.5% (p. 17); later report also: monthly incidents +125.4%, time in QA +300.6%, heavy agentic-review users see faster first reviews and lower change failure rates (correlational; unreviewed merges still rise) | Observed, correlational, vendor |
| Larger batches are harder to review | [DORA 2025][dora-2025] | Survey, June 13 to July 21, 2025 | nearly 5,000 | AI raises throughput and instability; authors hypothesize review of larger batches is part of why | Hypothesis in a survey report |
| Delegating to AI lowers comprehension | [Anthropic, 2026-01-29][anthropic-skills]; paper [arXiv 2601.20245][shen-tamkin] (Shen, Tamkin) | Randomized trial, mostly junior engineers, learning a new asynchronous library | 52 | Quiz 50% (AI) vs 67% (hand-coding), d = 0.738, p = 0.01 per the post; the paper's v3 (numbers corrected 2026-11-23) gives a 4.15-point gap on a 27-point quiz, 15.4% (§5.2.2); speed difference not significant | Observed, preliminary, authors' caveats |
| AI frees time for valuable work (counter-evidence) | [DORA 2025][dora-2025] | Survey | nearly 5,000 | Adoption "starts to predict, in a reversal of last year's finding, a higher share of time in valuable work" (p. 42); no impact found on how meaningful developers find their work, where the authors say "we might be too early in this transformation to detect these changes" (p. 45; read 2027-01-01) | Survey association |

**Pros of the lens:** it names the mechanism (production gets cheaper, downstream cost grows) and ties it to testable terms (price elasticity, cost share, saturation). **Cons:** code is accumulated and maintained, not consumed, so a bottleneck reading (the scarce input moves from writing to reviewing) fits as well; no elasticity is measured; and "Jevons" is also used for any demand growth, including in executives' posts that give no data, which we treat as rhetoric and do not cite. **Verdict:** a hypothesis lens, not a finding. The measurable claim is narrower: review and comprehension capacity limit what a team can safely merge, and the sources above (correlational, vendor-published or preliminary) point that way without proving a rebound.

**Human-cost terms (read 2027-01-01).** Three recent terms name where the review and comprehension
capacity goes; all three come from essays or a preprint, not from trials of agentic teams.

- **Cognitive surrender** (accepting an AI's answer without checking it) is the title term of a
  [PsyArXiv preprint][shaw-nave] by Steven Shaw and Gideon Nave (posted 2026-01-12; N = 1,372 and
  9,593 trials per the OSF record; Osmani places them at Wharton). In
  [Osmani's summary][osmani-surrender] (2026-05-05), participants accepted the AI's wrong answer on 73%
  of the trials where it was wrong. The preprint's PDF was not read here, so that figure and its
  denominator are his, not checked in the paper.
- **Orchestration tax.** [Osmani][osmani-orch-tax] (2026-05-24) uses it for the cost of running more
  agents than one person's attention can review and merge, since that attention is a serial resource;
  he says Richard Seroter gave the problem a name on a Google I/O panel. He gives no measurement.
- **Review by blast radius.** [Osmani][osmani-review] (2026-06-15): "How much review a change needs
  depends almost entirely on its blast radius"; he also weighs how long the code will live and how many
  people must understand it, and tiers review by risk, not by who or what wrote the change. It is the
  review-side form of [human checkpoints by risk](#loop-engineering-in-practice), and a heuristic, not
  a measured result.

The comprehension trial in the table above measures how people learn a new library with AI help
(skill formation), not the decay of skill they already have; no source here measures skill decay in
agentic teams. For the debt that unreviewed output leaves behind, see the
[three kinds of debt](#loop-engineering-in-practice) lens above, which predates these terms.

### Above the loop: estate engineering (our extension)

**This is our proposal, not an established term.** The four rings above end at one loop. Running many
loops across many repos adds a further layer: designing how those loops work as one governed system,
with shared goals, state that crosses repos, eval gates on what the loops ship, learnings that travel
between repos, and the few points where a human approves. We call it **estate engineering**, after the
"agentic estate" that the qte77 [operating model][qte77-opmodel] steers. Four web searches on 2026-11-29
("interloop", fleet or orchestration engineering, systems engineering for agents, meta-loop; result
snippets only) found no established name for this layer as an engineering discipline. The word and the
governance idea are older, though (prior-art check 2026-11-30): AvePoint (vendor, [2026-08-14][avepoint-estate])
calls the discipline of governing "an organization's entire AI agent estate" AI agent management; Microsoft
calls Agent 365 "the control plane for AI agents" ([2025-11-18][ms-agent365]: registry, access control,
visualization, interoperability, security); and Spotify's Fleet Management applies code changes "across all of
Spotify's repositories", where its background coding agent had more than 1,500 merged pull requests
([2025-11-06][spotify-honk]). These cover inventory, identity and fleet-wide changes; the shared goals, eval
gates and learnings that travel between repos are the part we add. We did not take the word from them: qte77
has called its repo set an estate since at least 2026-06-18 ([qte77/qte77#109][qte77-109], the earliest use we found), before the earliest outside
use of "agent estate" we could date (AvePoint, 2026-08-14; [Rezolve][rezolve-estate], 2026-08-17). Web search
cannot filter by date, so earlier outside uses may exist. The engineering framing is ours.

![Five concentric rings around the model: prompt, context, harness and loop engineering, with a dashed outer ring for estate engineering](images/engineering-rings-estate.svg)

*Our drawing: the inner four rings and their dates follow Olumide's diagram above; the dashed estate ring is our extension.
Its dates are ours too: the practice starts with the first qte77 orchestrator repos (polyforge-orchestrator created
2026-03-17, office-forge-orchestrator 2026-03-27, with polyfetch-scrape following on 2026-04-23), and the layer was named
estate engineering here on 2026-11-29. The word "estate" for the qte77 repo set is older, in use since at least 2026-06-18.*

**Nearest outside framings (both vendor blogs).** MindStudio's [loop of loops][mindstudio-lol]
(2026-06-25) has a parent loop coordinate child loops, each running its own repeating task.
TrueFoundry's [fleet article][truefoundry-fleet] (Boyu Wang, 2026-06-15, updated 2026-11-27; the German
edition was read) says loops come in fleets that share state, compete for the same models and tools,
and trigger each other, and recommends per-loop ownership, lifecycle policy, eval gates,
decommissioning and billing. Neither names a discipline.

**How it fits this doc.**

- **Rings:** Olumide's diagram stays at four rings. The drawing above adds estate engineering as a
  fifth ring around the loop; that ring is ours, not the diagram's author's.
- **Outermost-ring debate:** whichever reading of "harness" holds, one harness or one loop belongs to
  one agent's work; an estate spans several harnesses and loops, so it sits outside both readings.
- **Beside graph engineering:** a graph wires loops into one pipeline; an estate runs many pipelines
  and kinds of work under shared goals. LangChain's four stacked loops (above) stay inside one agent.
- **Five-layer stack:** not a sixth layer. The stack describes how the work in each repo is done;
  estate engineering is the part of Feedback and Compound (Layers 4–5) that crosses repos, plus the
  goals that direct it.
- **Software factory:** what one factory serving these repos consists of (shared versions, gates, drift) is in
  [software-factory-landscape.md § Estate factory](software-factory-landscape.md#estate-factory-the-factory-across-a-repo-set).

**One level up: a system of estates (our working term, 2026-11-30).** Estate engineering steers one
estate: one owner, one set of guardrails and KPIs. Steering several estates that each keep their own
owner, guardrails and KPIs is a different problem, and systems engineering already names its shape: a
system of systems (SoS). The [SEBoK][sebok-sos] quotes the ISO/IEC/IEEE 21839 definition of an SoS: a "Set of systems or system elements
that interact to provide a unique capability that none of the constituent systems can accomplish on its
own". Citing Maier (1998), it names operational and managerial independence of the component systems "the
two principal distinguishing characteristics"; a set of systems without them is not an SoS, however large.
It sorts SoS into four types by how independent the constituents are of a central authority: directed, acknowledged,
collaborative and virtual (citing Maier 1998, Dahmann and Baldwin 2008 and ISO/IEC/IEEE 21839). The
standards are ISO/IEC/IEEE [21839:2019][iso-21839] (SoS considerations in life cycle stages),
[21840:2019][iso-21840] (using ISO/IEC/IEEE 15288 for SoS) and [21841:2019][iso-21841] (taxonomy); ISO
lists all three as published and each as expected to be replaced; the second edition of 21839 is listed as under publication (read 2026-11-30). We call the agent case a
**system of estates**: estates that keep their own owners, guardrails and KPIs but share some goals,
evidence or learnings. In SEBoK's terms, separately owned estates would be acknowledged, collaborative or, with no shared manager or purpose, virtual
(our reading); qte77 is one owner's estate, so this level is not something it runs today. Web searches on
2026-11-30 found no use of "system of estates" in this sense (search only, not proof of absence).
Maier's paper itself was not read (the publisher blocked automated fetches), so the Maier attribution
rests on SEBoK.

**Reference implementation (ours, partly dormant; read 2026-12-23).**

- [qte77/qte77 operating model][qte77-opmodel]: one human steers from the top (goals, a few approval
  gates) while evidence flows back up, intervening by exception; "two loops, one apex" places a dev loop
  and an office loop under one `goals.json`, with the intended flow goal → plan tagged with a goal ID →
  parallel fan-out → eval-gated PRs → exception review.
- [polyforge-orchestrator][polyforge] (dev loop): `cc-parallel.sh` runs one Claude Code prompt across
  many repos in parallel; `learnings-sync.sh` is written to distil local session data into learnings committed to this
  research repo, where its target folder `docs/learnings/cc-bigpicture/` has no commits (the separate weekly
  aggregator that mirrors each repo's `AGENT_LEARNINGS.md` into `docs/learnings/per-repo/` does run); `estate-status.sh`
  is a read-only sweep of open PRs, issues, alerts and CI across the estate. `contributions.schema.json` calls itself
  cross-project task state written by `cc-parallel.sh`, but that script does not mention the file, and the state file's
  last commit is from 2026-05-16.
- [office-forge-orchestrator][office-forge] (office loop): `sessions.sh` opens one parallel Claude Code
  session per managed project.
- **Caveat:** the apex is only starting. `goals.json` (v0.3.0, 2026-12-31) holds six goals with eleven
  key results, one of them achieved, and [STATUS.md][qte77-status] is now a goal rollup generated from it
  (read 2027-01-01). The fan-out and status-sweep scripts are in the repos (read, not run); the task state
  file is not being updated and the learnings sync has no committed output here (the weekly aggregator does); goal-directed steering is designed,
  not shipped.

### Delivery metrics for agentic work

**Have DORA-style metrics been updated for agentic coding? Only in part (read 2027-01-02).** The DORA,
DX and GitHub sources read here add AI and agent signals next to their existing delivery metrics. None
of them defines new versions of those metrics for fleets of coding agents; DX says to count
agent-authored pull requests in a team's pull request throughput.

- **DORA keeps its five metrics.** The [metrics guide][dora-metrics-guide] says "DORA has identified
  five software delivery performance metrics". The fifth, deployment rework rate, came in 2024, when the
  researchers tested whether change fail rate stood in for rework ([history][dora-metrics-history]). The
  history page gives rework as the reason and does not mention AI.
- **A post on the DORA site advises outcome metrics over token counts.** The post
  ([Conaway, 2026-06-02][dora-tokenmaxxing]; one author's post, not a study) argues against token
  leaderboards: "You don’t need a new, highly gameable metric to understand if generative AI is making
  your team better". It suggests looking at existing outcome metrics, paired with indicators such as
  "cost per accepted change and code rework rates". It says "company-wide aggregates are meaningless,
  and individual scores are harmful", and asks what measuring token use by team, application or use
  case instead might show.
- **DORA's ROI report adds one leading indicator.** The [2026 ROI report][dora-roi] ([PDF][dora-roi-pdf],
  p. 45) says to monitor "experiment frequency, which is how often teams leverage agents to explore new
  solutions", next to deployment frequency.
- **No new DORA survey data for 2026.** DORA did not run its annual survey in 2026, per
  [LeadDev (2026-10-26)][leaddev-dora], which cites a DORA LinkedIn post from September 2026 (not read
  here). The [DORA 2025 report][dora-2025] is the latest annual report listed on DORA's
  [research page][dora-research] (read 2027-01-02).
- **DX names agent metrics directly.** The [DX Core 4][dx-core4] "encapsulates DORA, SPACE, and DevEx".
  DX's [AI Measurement Framework][dx-ai-framework] (PDF, table 1) marks some metrics as "Metrics for
  autonomous AI agents", among them human-equivalent hours (HEH) of work and "Agent hourly rate (HEH / AI
  spend)". It says to "treat agents as extensions of the developers and teams that oversee their work",
  so a team's pull request throughput includes pull requests authored by agents. These are vendor
  definitions, not validated benchmarks.
- **GitHub counts pull requests authored by Copilot cloud agent.** The Copilot usage metrics API
  ([fields][gh-metrics-fields]) has `pull_requests.total_created_by_copilot`,
  `pull_requests.total_merged_created_by_copilot` and
  `pull_requests.median_minutes_to_merge_copilot_authored`, all for pull requests created by Copilot
  cloud agent. Review-time figures leave out any pull request "created by a bot, including Copilot cloud
  agent", so those review times cover only pull requests a person opened (which may still hold
  agent-written code).

**Gap:** none of the sources above defines rework caused by agents or review load per agent-authored
change, and none has survey data after 2025 on how the five DORA metrics move under heavy agent use. The
[review-capacity evidence above](#loop-engineering-in-practice) is the closest substitute.

## §2. The "-driven development" ladder

The trajectory is *bounding the unboundable* — from deterministic asserts toward probabilistic-output verification.

```text
TDD (2002)            BDD (2006)               EDD (2023–)              SDD (2024–)
deterministic tests → behavioral specs    →   eval suites          +  specs as source of truth
Red-Green-Refactor    Given-When-Then          LLM-judge + human       Spec→Plan→Tasks→Implement
```

| Methodology | Originator | Agentic relevance |
|---|---|---|
| **TDD** | Kent Beck (2002) | R-G-R = a deterministic stop-condition per agent task (Ralph loop already does this). Farley: "TDD is **design**, not testing." |
| **BDD** | Dan North ([Introducing BDD][bdd], 2006) | Given-When-Then = LLM-readable executable specs ≈ ideal agent task boundaries (Given=setup, When=action, Then=assert) |
| **EDD** | **provenance uncertain** — no single coiner; Hamel Husain ([Your AI Product Needs Evals][husain-evals], 2024), LangChain/Dosu (2024) | evals = the regression suite for non-deterministic output. **Husain cautions against strict "eval-first"** — discover failures, *then* write evaluators |
| **SDD** | category, 2024–25 (Spec-Kit, Kiro, OpenSpec) | spec → plan → tasks → implement *is* the core agentic loop; human review shifts from code to spec. Complements EDD: SDD = *what*, EDD = *how to verify* |
| siblings | ATDD (Uncle Bob/Farley "executable specifications"), DDD (Eric Evans 2003 — "a trained model is a bounded context"), README-driven (Preston-Werner 2010), contract/schema-driven, prompt-driven (vibe coding, Karpathy 2025; synthesized end-to-end in the Kaggle/Google [*New SDLC With Vibe Coding*][kaggle-sdlc] whitepaper — Osmani/Saboo/Kartakis — which frames the vibe-coding→agentic-engineering arc as *Agent = Model + Harness*, a formula [Osmani credits][osmani-harness] to Vivek Trivedy of LangChain) | — |

**Dave Farley** (Continuous Delivery Ltd; *Continuous Delivery* 2010, *Modern Software Engineering* 2021; courses at `courses.cd.training`) is the throughline authority: TDD as a *design* tool (the *Driven* is load-bearing) with three mindsets (developer/tester/architect); BDD as *outside-in* acceptance testing ("Executable Specifications"); and CD/MSE as **empirical, small-step, fast-feedback** engineering — the same discipline a compounding agent fleet needs. *(davefarley.net carried an expired TLS cert at the 2026-06-23 access; cited from secondary sources.)*

NEW vs current repo coverage: **BDD, ATDD, EDD-as-methodology, Dave Farley, DDD+LLM, README-driven, contract-driven** — none were covered when this was written; BDD and EDD-as-methodology now are, in [test-eval-driven-development-landscape.md](test-eval-driven-development-landscape.md). The eval *tools* (DeepEval/RAGAs/TruLens) are in [CC-evaluation-data-resources-landscape.md][eval-data]; EDD is the *methodology* that gives them purpose.

## §3. Spec-driven frameworks (the 2025–26 inflection)

By 2026 every major coding tool shipped an SDD flavor. The frameworks: [github/spec-kit][spec-kit], [Fission-AI/OpenSpec][openspec], [bmad-code-org/BMAD-METHOD][bmad], buildermethods/agent-os, [Kiro][kiro-doc] and Tessl. Dated stars, licenses, releases and the workflow comparison live in [spec-driven-frameworks-landscape.md](../non-cc/frameworks/spec-driven-frameworks-landscape.md), the single home for those figures.

**Adjacent 2026 developments:** Anthropic's own [The AI-Native SDLC Playbook][anthropic-sdlc] (Aug 2026) operationalizes SDD as a committed artifact chain — "the intent, the spec, the plan, the diff and the review findings are the audit trail" — across six loop stages (Plan/Design/Build/Test/Deploy/Maintain), with a control-band breach in production writing the next `intent.md` to restart the loop. `CLAUDE.md` carries institutional knowledge across sessions; **Skills** encode organizational policy as advisory, reusable constraints; **Hooks** are the deterministic enforcement layer (blocking unsafe edits, gating approvals); **Evals** form the regression suite triggered on config/prompt changes. A human always accepts the spec before build starts, consulting a technical lead for anything the org classes as higher-risk; humans also approve the implementation plan and hold exclusive PR-merge and deploy authorization (a [December 2026 post](#vendor-guide-anthropic-the-path-to-an-ai-native-sdlc) goes further: at the highest level of its Deploy stage, Claude Approvals (beta) lets Claude approve some changes under rules and risk levels the team sets). In an adjacent domain, [SMART][smart] (Kushnir, Noorbakhsh, Sreedhar et al., Sep 2026) pushes design-docs-as-source past code review into ML systems tooling: an ML performance-modeling repo holds "almost no code," only a DAG of natural-language design docs, and coding sub-agents regenerate the implementation from the docs on each version update — validated against hand-audited reference models including DeepSeek-V3.

## Reference implementation: open-agentic-coding-harness

qte77's sibling project [open-agentic-coding-harness][oach] implements the whole stack — `ralph-loop` (Layers 2–3: TDD + loop), `claude-code-plugins` (Layer 1: harness), `cc-recursive-team-mode` (Layer 3: teams), `coding-harness-eval` (Layer 4: deterministic EDD), and `LEARNINGS.md` refeeding (Layer 5: compound) — under "faithful adoption + measurability" ("you can't trust a harness you can't measure"). Per cross-repo routing, deep product analysis stays in that repo; here it is cited as the reference implementation of the disciplines above.

## Rollout and governance (vendor guidance)

The ladders above cover how to build; one vendor guide adds how to hand an agent real autonomy. [Databricks' "Guide to Agentic Systems and AI Agents"][databricks-guide] (undated page, © 2026; it promotes the vendor's own agent product, so read as vendor guidance, not measured evidence) recommends, in its own words paraphrased:

- **Shadow before autonomy** — a human watches the agent's decisions for roughly the first several hundred workflow runs before it acts alone.
- **Test before scaling** — test first, because a pilot at 100 runs a day may meet new failure modes at 10,000. The page says to test before scaling; it does not prescribe a re-test at every step.
- **Regression-test before a model swap** — replay a representative sample of historical tasks before promoting a new model to production.
- **A named human owner per workflow** — one person accountable for outcomes.

These map onto the Layer 4 evals (regression suite) and the human-approval gates above; the shadow period and the named owner are the parts this landscape did not state. The guide also quotes an analyst forecast about future autonomous decisions, which is omitted here as unnamed and unverified.

### Vendor guide: Anthropic, "The path to an AI-native SDLC"

Anthropic's [post of 2026-12-17][anthropic-sdlc-path] (read 2026-12-18) is the how-to-start companion to the playbook above. It is
vendor guidance that points to the vendor's own products. The order of work carries over to other tools:

1. **Before starting.** For at least one team: it uses the coding agent on real work every week; agents can read and check the code
   and the ticket system; sessions export telemetry to a system that is already monitored; limits on what agents can reach are set
   before they get more autonomy; one command runs the build and the tests, so the agent can check its own work; and one person or
   team owns the rollout, with a senior leader as its champion.
2. **Agree on targets.** One number for speed and one for quality, so that speed is not bought with quality. The post's example: median days from
   ticket to deploy from 20 to 15 in 30 days, with no rise in the share of merged pull requests that get reverted. It calls pull request counts
   an imperfect measure.
3. **Sort changes by risk.** A senior engineer and the control owner sort recent changes into exploration, routine and critical. The stated aim is fewer human
   approvals on low-risk changes, but only after the safeguards are in place. A person can still approve every change: the lists
   only say how closely that person should look. Block, for example, leaves merges to main and production deploys to people.
4. **Build a small eval set** from incidents, reverts, bugs that review missed and review comments that found real problems. Name the
   owners: an executive sponsor, a product owner for intent and specs, a tech lead for the review policy, a security lead from the
   start, and a platform engineer with a release or change manager for the approval gates.
5. **Find the longest wait.** Time each stage from its own start to its own end (for example, pull request ready to approvals done)
   with data from the last one to three months. Pick the slowest stage, and only if its owner is willing and keeps time free each week.
6. **Fix it on one real change.** Run the steps by hand at first and automate only those that prove reliable. A policy starts as a
   skill; it becomes a hook only when the rule allows no exceptions.
7. **Shadow, compare, expand.** A new agent is graded on the eval set, then judges live changes without acting, and its output is compared with the team's
   decisions. More teams join once the speed target is met and reverts stay flat. The eval set runs again after any change to a rule, a skill or the model.

The post describes three maturity levels for each stage: **crawl** (people prompt), **walk** (people approve) and **run** (people set limits or policies).

| Stage | Walk | Run |
| --- | --- | --- |
| Plan | Claude drafts an intent file with a governed skill; the product owner accepts or closes it | The intent format is defined once and shared as a plugin; Claude drafts the intent file, which is merged into the feature branch as its source of truth |
| Design | One spec written from the accepted intent, with security, compliance and privacy policies applied | Anthropic's own Claude Code team plans more in pull requests and prototypes than in design docs; if Claude rates a launch low risk, the team can approve its own project security review |
| Build | Claude builds from the spec in auto mode with shared skills and hooks | Engineers run several isolated sessions, each with a definition of done |
| Test | Claude runs build, tests and lint before it reports the work as done | Verification skills run before a pull request opens; evals judge changes to the set-up |
| Deploy | Claude reviews every pull request, a code owner approves every one, and a hook holds deploy commands for a release manager | Tests are chosen by impact; Claude Approvals (beta) applies the team's rules and risk levels to decide who approves, and when Claude may |
| Maintain | A metric outside its range starts a read-only investigation; a person decides | For serious problems, Claude opens a pull request or starts a pre-approved runbook; each fixed incident adds an eval |

**Making a codebase readable for agents.** For modern apps that change often: a map of the main areas, how to build and test each
one, and the team's conventions, drafted by Claude and corrected by the repository's owner. Legacy apps and monorepos may need
more, such as API docs, business rules and how key workflows run, kept where the agent can read them. If the test command takes more than about two minutes, find a faster subset. For old code, start with a small task and not with the
most fragile system. Existing trackers can stay: pick one source of truth per artifact and link the copies.

**Vendor figures, with no method given in the post:** merged pull requests to the Claude Code codebase more than doubled from June to September (the post gives
no year), while the share reverted fell by more than 40%.

### Vendor interview study: Anthropic, "Working with AI"

This is a vendor-authored interview study of Anthropic's own enterprise customers, drawn from a non-random sample, so read it as illustrative stories, not as measured evidence of the economy. Anthropic's Economics team ([Wilmers, Massenkoff and McCrory, 2026-11-23][anthropic-wwai]) held 66 face-to-face video interviews (25 to 40 minutes each, one per person) with people at 58 US companies that were adopting AI, from executives to individual contributors (read 2026-12-04). The authors picked companies for range across industry, size and AI use, and only some of those asked agreed; they code about 300 discussed "applications" with an automated coder (read 2026-12-04). Figures below are the study's own, drawn from interviewees' descriptions:

- **Value:** most uses were said to add output rather than cut cost; of 100 software pieces described in detail, 80% automated manual work and 20% replaced existing software (read 2026-12-04).
- **Staffing:** people at about two-thirds of companies reported reduced hiring due to AI, ten companies reported hiring more, two saw a position fully eliminated, and nine cut contractors (read 2026-12-04).
- **Bottlenecks:** reviewing AI output, uneven adoption, tasks AI does not speed up and missing context or infrastructure; customer skepticism and regulation were rarely cited (read 2026-12-04). This fits the review and context layers above.
- **Limits it states:** not representative of the US economy or of Anthropic's customers; value is mostly interviewee description, not A/B tests; automated coding; a census-survey (BTOS) comparison shows more software and finance firms than AI adopters overall (read 2026-12-04).

Separately, Anthropic's [customer-story index][claude-customers] is vendor marketing: it lists 299 stories, filterable by industry, product (including Claude Code), size, partner and geography (read 2026-12-04). One example, [Zendesk][claude-zendesk-story], states that customers' custom agents ran 1 million times in the first seven weeks of early access, a vendor-reported figure; the passages read do not define a run (read 2026-12-04).

### Course: DeepLearning.AI, *Adapting Teamwork for AI-Assisted Software Development*

DeepLearning.AI lists this as a short course: beginner level, 1h20m, with 8 video lessons and 1 graded
assignment, marked PRO (read 2027-01-02; the page shows "Updated Dec 16, 2026"). It was built
with Microsoft and is taught by Adrián González Sánchez, a Senior AI & Search Product Manager at
Microsoft. The live page returns 403 to automated clients, so we read it through a Wayback Machine
capture we made on 2027-01-02 ([capture][dlai-teamwork-capture]); the lessons were not read, and the
page does not list the lesson titles. The page:

- starts from the claim that faster code writing has raised individual output, while teams that have
  not changed their process have not got the full benefit: with more code arriving, integration,
  testing, merging, coordination and deciding what to build next become the new bottlenecks (the
  course's claim, not checked here);
- compares team setups (specialised roles against more generalist developers), ways of passing work
  (sequential handoffs against parallel AI-assisted work) and development styles (prompt-driven,
  spec-driven and test-driven, as in the [§2 ladder](#2-the--driven-development-ladder));
- covers which decisions people keep and which can be handed to AI, and how to trace a bottleneck
  from its symptoms to a cause;
- ends with a teamwork evaluation framework, applied to a case study in which one team builds three
  features, each with a different setup;
- targets people on or leading software teams with coding agents who want to reorganise how the
  team works; it recommends knowing the software development process.

It is a course, not a study: the course page gives no measured results. Its bottlenecks (integration,
merging, coordination) differ from the interview study above, which names reviewing AI output first;
merge time is one of the Copilot metrics under [delivery metrics](#delivery-metrics-for-agentic-work).

## Diverge and converge

Many agentic workflows widen first (several angles, candidates or attempts) and then narrow (merge, verify,
select, go deep on one). The design-process name for this is the Double Diamond: the Design Council
describes four phases in two diamonds, Discover and Define for the problem, then Develop and Deliver
for the solution. Develop asks for "different answers" and Deliver rejects the solutions "that will
not work" and improves the rest [Design Council][double-diamond]. The live page returns a bot check to our
fetcher, and the archive's two December captures (2026-12-03 and 2026-12-07) hold only that check, so the page was read
through a snapshot made on 2026-12-09 ([capture][double-diamond-capture]); the page has moved from
`/our-resources/` to `/resources/`. The page does not use the words diverge and
converge, so naming the broad half and the narrow half that way is our reading. A related idea in
reinforcement learning is the exploration-exploitation trade-off ([Sutton & Barto][sutton-barto];
the book page was read, the chapter text was not, so the link to it is unverified).

How agent harnesses implement it (our synthesis, not a vendor claim):

- **Fan-out, then synthesis.** Anthropic's *parallelization* (sectioning or voting) and
  *orchestrator-workers* patterns widen; aggregation or a synthesizing lead narrows
  ([Building Effective Agents][anthropic-bea]).
- **Search, then select.** Run several attempts or tree branches, then keep the best: a human
  picking among attempts, majority voting, or MCTS over a refinement tree.
- **Read-only first, then act.** Explore and plan with edits denied, then act on the chosen plan.
- **Budget the wide half.** Fan-out adds token cost ([Codex subagents](../non-cc/coding-agents/codex-cli-analysis.md)), so the narrow half needs a stated stop or cap
  (see Loop engineering in practice above).

Where this knowledge base mentions or does the pattern. "Mentions" means the doc describes it;
"does" means the doc's own method follows it. The table lists the clearest cases; the full audit is in
[plan 0018 § N86 audit](../plans/2026-11-27-0018-hypergraphs-github-platforms-sources.md#n86-audit-diverge-and-converge).

| Place | Wide phase | Narrow phase | Mentions or does |
|---|---|---|---|
| [Explore-Plan-Act][epa] | Explore, read-only | Act with full tools | Mentions, phases named |
| [Fork-Join Parallelism][forkjoin] | Parallel subagents in worktrees | Join: merge the results when all finish | Mentions |
| [`/deep-research`][dr] | Search angles in parallel | Cross-check, vote per claim, drop unsupported | Mentions, phases named |
| [Deep-research agent mapping][ra] | Fan-out in each agent | Cross-check, cited synthesis | Mentions |
| [Anthropic's five patterns][bea5] | Parallelization (sectioning or voting), orchestrator-workers | Aggregating the parallel outputs; the lead's synthesis | Mentions |
| [Superpowers stages][sp] | Brainstorming (our reading: the stage is described as design refinement) | Plan, execute, review | Mentions |
| [Addy Osmani agent-skills][osm] | `idea-refine`: "divergent/convergent thinking" | Its convergent half, then the plan phase (our reading) | Mentions, terms named |
| [Vibe Kanban attempts][vk] | Several runs per task | Manual best-of-N pick | Mentions |
| [Harness search results][hsr] | Propose-Probe-Compose; MCTS refinement tree | One kept or composed harness (the selection rule differs per method) | Mentions, not run by us |
| [Enrich a topic][enrich] | Gap survey, up to three lanes | Falsification passes, then integrate | Does |

## Skills and certifications

What AI and agent credentials examine across certification bodies and platform vendors, including CompTIA AgentOps+ and SecAI+ and the Paul Jerimy chart, is compared in [ai-certifications-landscape.md][ai-certs]. CompTIA's adjacent credentials are listed here. All details are from CompTIA's own pages (read 2026-11-29); an exam page states what CompTIA plans to test, not that the skills are proven.

- **[CompTIA DataAI][ct-dataai]** (DY0-001): launched 2024-07-25, for highly experienced data-science professionals; maths and statistics, modeling, machine learning, operations (read 2026-11-29).
- **[CompTIA SecurityX][ct-securityx]** (CAS-005): senior security architecture and engineering. Its page cites AI as an emerging trend and lists generative AI under security-engineering automation, but it is not an AI-specific exam (read 2026-11-29).
- **[CompTIA CloudNetX][ct-cloudnetx]** (CNX-001): network architecture, security and troubleshooting; its page does not mention AI, so it is adjacent, not AI-specific (read 2026-11-29).
- **Where they sit:** CompTIA's [product-series post][ct-series] (2026-04-30) places DataAI, SecurityX and CloudNetX in the Xpert series and SecAI+ in the Expansion series; it does not place AgentOps+. Its [career-roadmap post][ct-roadmap] (2024-12-18) describes the career-path tool and names none of the AI certifications (both read 2026-11-29).

## Books: reading list

Books on the principles behind AI-assisted and agentic software engineering, from publishers in Germany, the US,
Japan, Italy and France. We list them from the publishers' own catalogue pages (read 2026-12-22) and have not
reviewed them; dates and International Standard Book Numbers (ISBNs; 13-digit, unhyphenated) are those shown there. We chose books on concepts and working methods
that carry across tools, and left out titles built around one product (for example a single vendor's platform);
the one exception is marked in its row. Announced and early-access titles are marked.

| Title | Authors | Publisher (country) | Edition, date | ISBN | Focus (our words) |
|---|---|---|---|---|---|
| [Vibe Coding: Building Production-Grade Software With GenAI, Chat, Agents, and Beyond][bk-vibe] | Gene Kim, Steve Yegge | IT Revolution (US) | 2025-10-21 | 9781966280026 | Working principles for building software with chat and coding agents |
| [Vibe Coding: Prinzipien der Softwareentwicklung mit GenAI, Chat und Agenten][bk-vibe-de] | Gene Kim, Steve Yegge | dpunkt.verlag (DE) | 2026-04-30 | 9783988890672 | Same authors and subject in German; the page does not say it is a translation |
| [Vibe Coding. Metodologie e pratiche per lo sviluppo software con GenAI, Chatbot e Agent][bk-vibe-it] | Gene Kim, Steve Yegge | Apogeo (IT) | 2026-05 | 9788850339761 | Same authors and subject; the page does not say it is a translation |
| [Generative KI-Systeme entwickeln][bk-huyen-de] | Chip Huyen | dpunkt.verlag, O'Reilly German line (DE) | 2025-12-11 | 9783960092766 | Building applications on foundation models: evaluation, context, fine-tuning; matches AI Engineering, though the page does not name it |
| [AIエンジニアリング (Japanese edition of AI Engineering)][bk-huyen-jp] | Chip Huyen | O'Reilly Japan (JP) | 2025-11-28 | 9784814401383 | Same book in Japanese |
| [KI-Agenten entwickeln][bk-albada-de] | Michael Albada | dpunkt.verlag, O'Reilly German line (DE) | 2026-05-29 | 9783960092865 | Designing, building and monitoring agent systems; matches Building Applications with AI Agents, though the page does not name it |
| [Building Agentic AI: Workflows, Fine-Tuning, Optimization, and Deployment][bk-ozdemir] | Sinan Ozdemir | Addison-Wesley (US) | 1st, 2025-11-16 | 9780135489680 | Agent workflows from design to deployment |
| [Context Engineering][bk-context] | Boni García | Manning (US) | 1st, print 2026-12-28 (announced) | 9781633434257 | Deciding what goes into a model's context |
| [Designing AI Agents][bk-designing-agents] | Jia Huang | Manning (US) | 1st, early access since 2026-05; print est. spring 2027 | 9781633433632 | Design patterns for reliable agents |
| [Vibe Engineering: Best practices, mistakes, and tradeoffs][bk-vibe-eng] | Tomasz Lelek, Artur Skowroński | Manning (US) | 1st, early access since 2025-12 | 9781633434363 | AI assistance across the whole development lifecycle |
| [Process Over Magic: Beyond Vibe Coding][bk-process] | Uberto Barbini | Pragmatic Bookshelf (US) | 1st, 2026-06 | 9798888652008 | A disciplined process for working with AI assistants |
| [A Common-Sense Guide to AI Engineering][bk-commonsense] | Jay Wengrow | Pragmatic Bookshelf (US) | 1st, 2026-05 | 9798888651933 | Engineering LLM applications for production |
| [The Developer's Guide to AI][bk-devguide] | Jacob Orshalick, Jerry Mannel Reghunadh, Danny Thompson | No Starch Press (US) | 2026-06 | 9781718504769 | Developer-level AI adoption, ending with agents |
| [Coding mit KI. Das Praxisbuch für die Softwareentwicklung][bk-kofler] | Michael Kofler, Bernd Öggl, Sebastian Springer | Rheinwerk (DE) | 2nd, 2026 | 9783367110247 | Practical AI-assisted and agentic coding for developers |
| [AI-Assisted Coding: The Practical Guide for Software Development][bk-kofler-en] | Michael Kofler, Bernd Öggl, Sebastian Springer | Rheinwerk (DE, English) | 2025 | 9781493226931 | English counterpart, first edition 2025 |
| [Von Vibe Coding zu Agentic Engineering][bk-raffelsieper] | Thomas Raffelsieper | Hanser (DE) | 1st, 2026-09 | 9783446488540 | From ad hoc prompting to disciplined agentic work |
| [プロフェッショナルAI駆動開発 (professional AI-driven development)][bk-gihyo-pro] | 松本淳太郎, サカモト | Gijutsu-Hyoron (JP) | 2026-08-27 | 9784297157883 | A framework for keeping non-deterministic AI output under control |
| [ハーネス＆ループで自走するAI駆動開発 (harness and loop AI-driven development)][bk-gihyo-harness] | 武井宜行 | Gijutsu-Hyoron (JP) | 2026-11-13 | 9784297160432 | Harness and loop practice from requirements to tests; built on Claude Code, kept as the one single-product exception because the harness-and-loop method is general |
| [Préparer les tests logiciels avec l'IA générative][bk-eni-tests] | Julien Prévost | Éditions ENI (FR) | 2026-12 | 9782409056383 | Preparing and controlling software tests with generative AI |

**Not listed, could not be checked at the publisher (2026-12-22):** O'Reilly's English pages (the originals of the
Huyen and Albada books, and Addy Osmani's Beyond Vibe Coding), Packt (for example Agentic Architectural Patterns for
Building Multi-Agent Systems by Ali Arsanjani and Juan Pablo Bustos) and Springer/Apress block automated readers, so
their titles, dates and ISBNs come only from retailer listings. We found no fitting title in Anaya Multimedia's
catalogue (Spain) and did not check Dutch publishers.

## Cross-References

- [CC-dynamic-workflows-analysis.md][workflows] — execution + observability + verify surfaces (Layers 3–4)
- [CC-agentic-harness-patterns-analysis.md][harness-patterns] — the 12 harness patterns (Layer 1/3)
- [agent-frameworks-infrastructure-landscape.md][frameworks] — orchestration frameworks, Retrieval-Augmented Generation (RAG), §8 output validation
- [agentic-sdlc-patterns.md][sdlc-patterns] — the ADLC this stack instantiates
- [CC-ralph-enhancement-research.md][ralph] — the Ralph loop in this repo's tooling
- [Startup CTO Handbook → qte77 mapping][cto-map] — the traditional human-team engineering-leadership baseline these agentic disciplines diverge from

## Sources

| Source | Content |
|---|---|
| [Books: reading list](#books-reading-list) | Publisher catalogue pages: IT Revolution, dpunkt.verlag, Apogeo, O'Reilly Japan, InformIT, Manning, Pragmatic Bookshelf, No Starch Press, Rheinwerk, Hanser, Gijutsu-Hyoron, Éditions ENI (read 2026-12-22) |
| [Design Council — The Double Diamond][double-diamond] · [Sutton & Barto][sutton-barto] | Four-phase, two-diamond process (read via a capture of 2026-12-09); RL textbook page (chapter text not read) |
| [Agent Frameworks, Runtimes, and Harnesses- oh my!][lc-fhr] | LangChain's three-way split (Chase, 2025-10-25; read 2026-12-13) that the framework, harness, runtime and builder subsection compares with ours |
| [How the agent loop works][cc-agent-loop] · [Tool use with Claude][claude-tool-use] | Anthropic docs defining a turn, the end of the loop, and client vs server tools (no page date shown; read 2026-12-03) |
| [HarnessFlow (arXiv 2611.06254)][harnessflow] · [Meta-Harness repo][meta-harness] | Tree search over whole agent harnesses; its baseline |
| [Shittu Olumide, four-ring diagram][rings-img] · [KDnuggets roundup][kdn-roundup] | Prompt, context, harness and loop engineering as nested rings with dates; article page not readable (HTTP 403), read 2026-11-25; both links are archived copies (read 2026-12-19) |
| [Avi Chawla, Daily Dose of Data Science][chawla-rings] · [Simpliaxis][simpliaxis-rings] | Practitioner posts that disagree on the outermost layer (loop vs harness), read 2026-11-25 |
| [Lulla et al. (arXiv 2608.21884)][loop-study] · [Guo et al. (arXiv 2606.20683)][harness-survey] | Loop-engineering study (grey literature, 217 repositories) and agent-harness survey; abstracts read 2026-11-25 |
| [Anthropic, "Working with AI"][anthropic-wwai] · [Claude customer stories][claude-customers] · [Zendesk story][claude-zendesk-story] | Vendor-authored interview study (66 interviews, 58 customers, non-random; PDF appendix read) and the vendor customer-story index (299 stories); Zendesk figure is vendor-reported (read 2026-12-04) |
| [Anthropic — Effective Context Engineering][anthropic-ce] | Context-engineering article (context elements; compaction, note-taking, sub-agents) |
| [LangChain — New context engineering challenges in late 2026][lc-ce-late26] | Vendor (2026-11-02, Harrison Chase; read 2026-12-06): standard practices vs six open problems; sells LangSmith |
| [Anthropic — Building Effective Agents][anthropic-bea] | Workflows-vs-agents; 5 patterns |
| [OpenAI — Harness Engineering][openai-harness] | Convergent harness definition; Codex throughput evidence |
| [Pydantic — The Harness Thesis][pydantic-thesis] · [What Makes a Good Harness][pydantic-good-harness] | Harness > model; *disclosure* + *steering* operational axioms |
| [Pydantic — Applied GenAI Maturity Model][pydantic-maturity] | 5-dimension org-adoption maturity diagnostic |
| [The Harness Effect (arXiv 2607.06906)][harness-effect] | Orchestration-layer cost/token economics; quantitative *Agent = Model + Harness* evidence |
| [HarnessX analysis][harnessx] | Composable, trace-evolved harness foundry — the repo's existing harness-evolution coverage |
| [HarnessDev (arXiv 2609.01437)][harnessdev] | Benchmark: can LLMs build and evolve their own harness? |
| [AutoDesign (arXiv 2608.13560)][autodesign-paper] · [repo][autodesign-repo] | Meta-harness optimization for long-horizon agentic design |
| [RobustSGPO (arXiv 2609.09646)][robustsgpo] | Search-space control for agent harness evolution |
| [RHE (arXiv 2612.33053)][rhe] | Rubric-guided harness evolution: abstract page and full HTML (method, Table 1, transfer results, no code link; read 2026-12-22) |
| [Anthropic — The path to an AI-native SDLC][anthropic-sdlc-path] | Targets, risk lists, longest wait, shadow mode; crawl, walk and run per stage (2026-12-17, read 2026-12-18) |
| [Anthropic — The AI-Native SDLC Playbook][anthropic-sdlc] | intent.md→spec.md→plan.md artifact chain; CLAUDE.md/Skills/Hooks/Evals loop |
| [SMART (arXiv 2609.05364)][smart] | Design-docs-as-source ML performance tool; docs-only repo regenerated by coding sub-agents |
| André Lindenberg — *From Loops to Graphs* (LinkedIn, 2026-07-25; `linkedin.com/pulse/from-loops-graphs-andré-lindenberg-m8jae`) | Design lens: graph engineering as the wiring already present in shipped software factories (LinkedIn — not link-checked) |
| Hamel Husain — "Loop Engineering Is Dead. Enter Graph Engineering." (X, 2026-07-18; `x.com/HamelHusain/status/2078346425621237935`) | Coining post for "graph engineering" (X returns HTTP 402 — not fetchable/link-checked; existence and content verified via Turing Post) |
| [Turing Post — Is Graph Engineering Real?][turingpost-graph] | Independent verification of Hamel Husain's coining post + debunks Microsoft/Stanford/Anthropic misattribution |
| [LangChain — 3 Years of Graph Engineering with LangGraph][lc-graph] | Vendor response to the coining post (2026-07-22): buzzword, but graphs a "very reasonable" way to constrain agents; LangGraph downloads are a vendor claim |
| [Graph Engineering in the Era of LLM Agents (arXiv 2608.21156)][graph-eng-survey] | Survey framing graph engineering as an emerging paradigm for agent systems (abstract read 2026-12-10; § 5 and § 6 read in the v2 HTML 2026-12-10) |
| André Lindenberg — *The Most Expensive Rung on the Ladder* (LinkedIn, 2026-08-08; `linkedin.com/pulse/most-expensive-rung-ladder-andré-lindenberg-l2oqe`) | Design lens: Level-3 review-cost trap vs. Level-4 verifier build-out (LinkedIn — not link-checked) |
| [Dan Shapiro — The Five Levels][shapiro-five-levels] | Zero-indexed six-level AI-dev framework; Level 3 "your life is diffs" / Level 4 spec-manager |
| [METR — Measuring the Impact of Early-2025 AI][metr-rct] | RCT: 16 developers, 246 tasks; forecast 24% faster, believed 20% faster afterwards, measured 19% slower; marked out of date by METR (read 2026-12-10) |
| [DORA metrics guide][dora-metrics-guide] · [history][dora-metrics-history] · [tokenmaxxing post][dora-tokenmaxxing] · [ROI report][dora-roi] ([PDF][dora-roi-pdf]) | Five delivery metrics (guide updated 2026-01-05), the 2024 fifth metric, one author's post on token use (2026-06-02), experiment frequency as a leading metric (PDF p. 45); read 2027-01-02 |
| [LeadDev — What's next for DORA][leaddev-dora] · [DORA research page][dora-research] | Press report (2026-10-26) that DORA did not run its annual survey in 2026, citing a DORA LinkedIn post from September 2026; secondary source. The research page lists annual reports up to 2025; both read 2027-01-02 |
| [DX Core 4][dx-core4] · [DX AI Measurement Framework][dx-ai-framework] | Vendor frameworks: Core 4 scope, agent metrics marked in table 1 (HEH, agent hourly rate); read 2027-01-02 |
| [GitHub Copilot usage metrics API fields][gh-metrics-fields] | Counts and merge time for pull requests authored by Copilot cloud agent; review times exclude bot pull requests; read 2027-01-02 |
| [Faros AI — The Acceleration Whiplash][faros-whiplash] | Telemetry, correlational: 22K developers/4K teams/2yr; +242.7% incidents per PR, +54% bugs/developer (analysis as of March 2026; read 2026-12-10) |
| [Shaw and Nave, PsyArXiv][shaw-nave] · [Osmani, *Cognitive surrender*][osmani-surrender] | Preprint naming cognitive surrender (OSF record: posted 2026-01-12, N = 1,372, 9,593 trials; PDF not read); Osmani's summary with the 73% figure (read 2027-01-01) |
| [Osmani, *Orchestration tax*][osmani-orch-tax] · [Osmani, agentic code review][osmani-review] | Orchestration tax (name credited to Richard Seroter); review effort scaled to blast radius (read 2027-01-01) |
| [Shen and Tamkin, arXiv 2601.20245][shen-tamkin] | Paper behind the Anthropic skills trial: n = 52, 4.15 of 27 points, d = 0.738, p = 0.01 (v3, read 2027-01-01) |
| [Mitchell Hashimoto, *My AI adoption journey*][mitchellh-adoption] · [Osmani, agent harness engineering][osmani-harness] · [Vivek Trivedy, *The anatomy of an agent harness*][lc-anatomy] · [HumanLayer, *Skill Issue*][hl-skill-issue] | The harness ratchet and who first used "harness engineering"; *Agent = Model + Harness* (read 2027-01-01) |
| [Osmani, practical loop engineering][osmani-loop-practice] · [Osmani, agentic autonomy levels][osmani-autonomy] | Loop stop rule and `/goal` evaluator scope; autonomy on two axes, levels 0–5 (read 2027-01-01) |
| André Lindenberg — *The Half We Don't Budget For* (LinkedIn, 2026-08-01; `linkedin.com/pulse/half-we-dont-budget-andré-lindenberg-pinxe`) | Design lens: verification-budget asymmetry; Specula as a closing move (LinkedIn — not link-checked) |
| [Specula (arXiv:2607.25333)][specula-arxiv] | TLA+ trace+invariant verifier; 48 projects, 249 bugs (207 new), 68 confirmed/24 fixed, $19–168/median $57 |
| [SysMoBench (arXiv:2509.23130)][sysmobench-arxiv] | Companion benchmark: AI-generated TLA+ model-code conformance, per-system/per-model scores |
| [SysMoBench SIGOPS write-up][sysmobench-writeup] | Confirms ~46%/41% conformance/invariant aggregate + 3 named LLM modeling failure modes |
| André Lindenberg — *Laws Instead of Diffs* (LinkedIn, 2026-09-19; `linkedin.com/pulse/laws-instead-diffs-andré-lindenberg-wxlmf`) | Design lens: proof-gated compiler as a harder Level-4 bet (LinkedIn — not link-checked) |
| [bendlang/bend][bend-repo] | Apache-2.0, 23,165★ (`gh api`, 2026-09-30); proof-gated language, HN launch |
| [Bend Hacker News thread][bend-hn] | 616 points/327 comments (2026-09-30); "vibecode all the laws" skepticism quoted |
| [CompTIA DataAI][ct-dataai] · [SecurityX][ct-securityx] · [CloudNetX][ct-cloudnetx] | Exam pages: codes, status, domains (read 2026-11-29) |
| [CompTIA product series][ct-series] · [career roadmap post][ct-roadmap] | First-party certification series and career-path tool (read 2026-11-29) |
| [Databricks — Guide to Agentic Systems and AI Agents][databricks-guide] | Vendor guidance: shadow period, test before scaling, regression tests before a model swap, named owner per workflow (read 2026-11-23) |
| [Martin Kleppmann — AI and formal verification][kleppmann-sel4] | seL4: 8,700 LOC / 20 person-years / 200,000 Isabelle lines (2025-12-08) |
| [kim-em/exotic-s4][exotic-s4] | Lean blueprint DAG with agent-owned directories; commit trailers (`gh api` and `PLAN.md` read 2026-12-08) |
| [Lean][lean] · [leanprover/lean4][lean4-repo] · [Lean FRO roadmap][lean-roadmap] | Licence and latest release via `gh api`; AI projects Tau Ceti, Hex and Palomar; lean-beam under tooling (read 2026-12-08) |
| [teorth/analysis][teorth-analysis] | README: exercises as `sorry`s, no solutions in the repo; licence and dates via `gh api` (read 2026-12-08) |
| [AlphaCodium (arXiv 2401.08500)][alphacodium] | Flow engineering; Itamar Friedman / CodiumAI |
| [ReAct (arXiv 2210.11610)][react] | Inner-loop foundation |
| [WalkingLabs learn-harness-engineering][walkinglabs] | 5-subsystem harness model (MIT) |
| [Dan North — Introducing BDD][bdd] | BDD origin / Given-When-Then |
| [Hamel Husain — Your AI Product Needs Evals][husain-evals] | EDD primary practitioner reference |
| [Martin Fowler — SDD tools][fowler-sdd] | Spec-driven development survey |
| [Kaggle/Google — The New SDLC With Vibe Coding][kaggle-sdlc] | Vibe-coding→agentic-engineering synthesis by Osmani, Saboo and Kartakis; uses *Agent = Model + Harness* (formula credited to Vivek Trivedy, LangChain) |
| [Addy Osmani — Loop Engineering][osmani-loop] | Practitioner post (2026-06-07): loop as recursive goal; blocks; maker/checker split; comprehension-debt warning; earliest dated use found |
| [Anthropic — Getting started with loops][claude-loops] | First-party (2026-06-30): four loop types by hand-off, `/goal`, `/loop`, `/schedule`, token-budget guidance |
| [LangChain — The Art of Loop Engineering][lc-loop] | Vendor (2026-06-16): four stacked loops; sells LangSmith |
| [DeepLearning.AI *Loop Engineering with LangChain Deep Agents* course page, Wayback capture][dlai-loop-capture] | Format, level, length, teachers and four-loop outline (§1 Loop engineering in practice); captured and read 2026-12-12; summarised, not quoted (the site's terms allow personal, non-commercial use only) |
| [DeepLearning.AI *Context Engineering* course page, Wayback capture][dlai-ce-capture] | Format, level, length, instructors and module topics (§1, after the late-2026 vendor view); captured and read 2026-12-12; summarised, not quoted (the site's terms allow personal, non-commercial use only) |
| [DeepLearning.AI *Adapting Teamwork for AI-Assisted Software Development* course page, Wayback capture][dlai-teamwork-capture] | Format, level, length, instructor, partner, outcomes and audience (Rollout and governance, after the interview study); captured and read 2027-01-02; summarised, not quoted beyond the update date (the site's terms allow personal, non-commercial use only) |
| [IBM Think — Loop engineering][ibm-loop] | Vendor (2026-07-17): goal/action/observation/adjustment; names IBM Bob among the agents |
| [Anthropic (claude.dev) — Unhobbling agent harnesses][unhobbling] | First-party (2026-12-08; Anthropic's developer blog, per claude.com's navigation and the page metadata): removing harness structure; vendor-reported benchmark cost figures |
| [swyx — Loopcraft: the art of stacking loops, Wayback capture][swyx-loopcraft] | Newsletter (2026-06-12; live URL 404 on 2026-12-14, capture of 2026-06-25 read 2026-12-14): stacking loops |
| [Sarthak Rastogi — Harness, Graph, and Loop Engineering, Wayback capture][sarthak-graph] | Practitioner newsletter (2026-08-04; live page HTTP 403 to our fetchers, capture of 2026-11-15 read 2026-12-14): the five-layer stack |
| [Analytics Vidhya — Harness vs loop vs graph engineering][av-graph] | Vendor (2026-08-04): graph engineering as explicit control flow around node-level loops |
| [Barbaste et al. — Harness Engineering source-code study][arxiv-harness-study] | arXiv (2026-07-15): eleven coding harnesses; no framework imports, no vector retrieval |
| [codecentric — Loop, harness, context engineering][cc-loop] | Consultancy (2026-07-06, part 1 of 6; read 2026-12-14): layer ordering; names Osmani as coiner |
| [Data Science Dojo — Loop engineering design patterns][dsd-loop] | Vendor (2026-06-24): ten patterns incl. circuit breaker, heartbeat; sells bootcamps |
| [Augment — What is loop engineering][augment-loop] | Vendor (2026-07-22, updated 2026-09-05): five stages, risk-based checkpoints; sells Cosmos |
| [Kilo — What is loop engineering][kilo-loop] | Vendor (2026-06-10): core loop, failure modes; sells Kilo Code |
| [alindnbrg/loop-engineering-canvas][lindenberg-canvas] | Author's one-page template; 36 stars, NOASSERTION (`gh api`, 2026-11-23) |
| André Lindenberg — *Point It at Something* (LinkedIn, 2026-11-21; slug in the design-lens paragraph) | Design lens: pointable-work trust ladder; single-source (LinkedIn, not link-checked) |
| André Lindenberg — *Comprehension Debt* (LinkedIn, 2026-11-07; slug in the design-lens paragraph) | Design lens: code/cognitive/intent debt split |
| [Storey — Technical to Cognitive and Intent Debt (arXiv:2603.22106)][storey-debt] | Triple Debt Model; submitted 2026-03-23, v4 2026-04-06; abstract page read 2026-12-10 |
| [Thoughtworks Radar — Codebase cognitive debt][tw-cognitive] | Radar technique entry, 15 April 2026, Caution; volume number not stated on the page (read 2026-12-10) |
| [Osmani — Comprehension Debt][osmani-comp] | Practitioner essay, 2026-03-14, first-party site, read 2026-12-10 |
| [cobusgreyling/loop-engineering][loop-eng] | Concrete loop-engineering reference — production patterns, readiness/scaffold/cost CLIs, CC/Grok/Codex starter kits |
| [GitHub Spec-Kit][spec-kit] · [OpenSpec][openspec] · [BMAD-METHOD][bmad] · [Kiro specs][kiro] | SDD frameworks |
| [qte77/open-agentic-coding-harness][oach] | Reference implementation (sibling repo) |
| [qte77 operating model][qte77-opmodel] · [STATUS.md][qte77-status] · [polyforge-orchestrator][polyforge] · [office-forge-orchestrator][office-forge] | Estate engineering: our own steering model and its dev/office loops; six goals in `goals.json`, one key result achieved (read 2027-01-01) |
| [MindStudio, loop of loops][mindstudio-lol] · [TrueFoundry, loop engineering fleet][truefoundry-fleet] | Nearest outside framings of many loops run together (vendor blogs, read 2026-11-29) |
| [SEBoK, Systems of Systems][sebok-sos] · [ISO/IEC/IEEE 21839][iso-21839] · [21840][iso-21840] · [21841][iso-21841] | System-of-systems definition, Maier's two distinguishing characteristics, the four SoS types and the standards, for the system-of-estates level (read 2026-11-30) |
| [AvePoint, AI agent management][avepoint-estate] · [Microsoft Agent 365][ms-agent365] · [Spotify, Honk part 1][spotify-honk] · [Rezolve, agent estate][rezolve-estate] · [qte77/qte77#109][qte77-109] | Prior art for "agent estate", the agent control plane and fleet-wide agent changes across repos (vendor and engineering blogs, read 2026-11-30) |
| Tobi Lütke / Karpathy (X, Jun 2025); Dave Farley (davefarley.net / courses.cd.training); Geoffrey Huntley Ralph loop (2025) | Attributions cited in prose (no stable/linkable URL) |
| Zach Lloyd / Warp — *We are now factory engineers, not product engineers* (LinkedIn memo, 2026) | Industry framing of the "-engineering" shift: build the system that builds the product (LinkedIn — not link-checked) |
| *Talking AI* podcast — agentic development & the future of engineering (Hatchworks, 2026) | Practitioner perspective on the agentic-engineering shift (LinkedIn — not link-checked) |
| [Lenny's Newsletter — AI][lennys] | Practitioner essays on agentic adoption & AI-first product/eng workflows (e.g. "Not all AI agents are created equal") — perspective layer, not a technical reference |
| [Startup CTO Handbook (Goldberg)][cto-handbook] · [qte77 mapping][cto-map] | Traditional engineering-leadership baseline — contrast to the agentic disciplines |
| [anthropics/rattle][rattle-repo] · [threat model][rattle-threat] | README, LICENSE and threat model of the verified Rust-like language (research preview, not maintained); `gh api` metadata (stars and commits rechecked 2026-12-24); no Anthropic post found on the news and research listings (read 2026-12-22) |
| [rattle.fast][rattle-fast] · [prover comparison][rattle-fast-provers] · [audits][rattle-fast-audits] · [den][rattle-den] | Independent guide to Rattle by Dr. Alexy Khrabrov, not Anthropic; secondary (read 2026-12-24) |
| [Verus][verus-repo] · [Anneal][anneal-repo] · [Kani][kani-repo] · [Creusot][creusot-repo] · [Aeneas][aeneas-repo] | Verified-Rust tools: README, license files and `gh api` metadata (read 2026-12-24) |
| [anomalyco/blood][blood-repo] | README (pre-alpha warning, features, 0.2 s check figure), LICENSE (MIT, Anomaly) and `gh api` metadata (read 2026-12-25) |

[anthropic-ce]: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
[lc-ce-late26]: https://www.langchain.com/blog/context-engineering-challenges-late-2026
[anthropic-bea]: https://www.anthropic.com/research/building-effective-agents
[openai-harness]: https://openai.com/index/harness-engineering/
[pydantic-thesis]: https://pydantic.dev/articles/the-harness-thesis
[pydantic-good-harness]: https://pydantic.dev/articles/what-makes-a-good-harness
[pydantic-maturity]: https://pydantic.dev/articles/applied-generative-ai-maturity-model
[alphacodium]: https://arxiv.org/abs/2401.08500
[react]: https://arxiv.org/abs/2210.11610
[walkinglabs]: https://github.com/walkinglabs/learn-harness-engineering
[cto-handbook]: https://github.com/ZachGoldberg/Startup-CTO-Handbook
[lennys]: https://www.lennysnewsletter.com/t/ai
[cto-map]: https://github.com/qte77/qte77/blob/main/docs/cto-handbook-mapping.md
[bdd]: https://dannorth.net/blog/introducing-bdd/
[husain-evals]: https://hamel.dev/blog/posts/evals/
[fowler-sdd]: https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
[kaggle-sdlc]: https://www.kaggle.com/whitepaper-the-new-SDLC-with-vibe-coding
[loop-eng]: https://github.com/cobusgreyling/loop-engineering
[spec-kit]: https://github.com/github/spec-kit
[openspec]: https://github.com/Fission-AI/OpenSpec
[bmad]: https://github.com/bmad-code-org/BMAD-METHOD
[kiro]: https://kiro.dev/docs/specs/
[oach]: https://qte77.github.io/open-agentic-coding-harness/
[qte77-opmodel]: https://github.com/qte77/qte77/blob/main/docs/operating-model.md
[qte77-status]: https://github.com/qte77/qte77/blob/main/STATUS.md
[polyforge]: https://github.com/qte77/polyforge-orchestrator
[office-forge]: https://github.com/qte77/office-forge-orchestrator
[avepoint-estate]: https://www.avepoint.com/topics/ai-agent-management
[rezolve-estate]: https://www.rezolve.ai/blog/ai-agent-governance-what-it-takes-to-run-an-agent-estate
[qte77-109]: https://github.com/qte77/qte77/pull/109
[ms-agent365]: https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/18/microsoft-agent-365-the-control-plane-for-ai-agents/
[spotify-honk]: https://engineering.atspotify.com/2025/11/spotifys-background-coding-agent-part-1
[sebok-sos]: https://sebokwiki.org/wiki/Systems_of_Systems_(SoS)
[iso-21839]: https://www.iso.org/standard/71955.html
[iso-21840]: https://www.iso.org/standard/71956.html
[iso-21841]: https://www.iso.org/standard/71957.html
[mindstudio-lol]: https://www.mindstudio.ai/blog/what-is-loop-of-loops-ai-agents-recurring-work/
[truefoundry-fleet]: https://www.truefoundry.com/de/blog/loop-engineering-fleet-runtime
[double-diamond]: https://www.designcouncil.org.uk/resources/the-double-diamond/
[double-diamond-capture]: https://web.archive.org/web/20261209200233/https://www.designcouncil.org.uk/resources/the-double-diamond/
[sutton-barto]: http://incompleteideas.net/book/the-book-2nd.html
[epa]: ../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#6-explore-plan-act-loop
[forkjoin]: ../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#8-fork-join-parallelism
[dr]: ../cc-native/agents-skills/CC-dynamic-workflows-analysis.md#bundled-workflow-deep-research
[ra]: ../non-cc/knowledge-management/research-agents-landscape.md#mapping-to-the-cc-deep-research-harness
[bea5]: ../non-cc/frameworks/workflow-frameworks-landscape.md#workflows-vs-agents-anthropics-5-patterns
[sp]: ../cc-community/CC-community-skills-landscape.md#foundational-workflow-stages
[osm]: ../cc-community/CC-community-skills-landscape.md#sdlc-phase-mapping
[vk]: ../cc-community/CC-office-worker-workflows.md#vibe-kanban-sunsetting--apache-20-288k-stars-as-of-2026-11-26
[hsr]: ../non-cc/reference/weco-aide-recursive-self-improvement-analysis.md#harness-search-results
[enrich]: ../../.claude/skills/adding-research-source/SKILL.md#mode-enrich-a-topic
[workflows]: ../cc-native/agents-skills/CC-dynamic-workflows-analysis.md
[harness-patterns]: ../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md
[frameworks]: ../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md
[observability]: ../non-cc/protocols/agent-observability-methods-analysis.md
[memory]: ../cc-native/context-memory/CC-memory-system-analysis.md
[eval-data]: evaluation-data-resources-landscape.md
[sdlc-patterns]: agentic-sdlc-patterns.md
[ralph]: ../cc-native/agents-skills/CC-ralph-enhancement-research.md
[kiro-doc]: ../non-cc/coding-agents/kiro-analysis.md
[harness-effect]: https://arxiv.org/abs/2607.06906
[harnessx]: ../non-cc/reference/harnessx-analysis.md
[harnessdev]: https://arxiv.org/abs/2609.01437
[autodesign-paper]: https://arxiv.org/abs/2608.13560
[autodesign-repo]: https://github.com/Yaxin9Luo/AutoDesign
[robustsgpo]: https://arxiv.org/abs/2609.09646
[rhe]: https://arxiv.org/abs/2612.33053
[anthropic-sdlc-path]: https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start
[anthropic-sdlc]: https://claude.com/blog/the-ai-native-sdlc-playbook
[smart]: https://arxiv.org/abs/2609.05364
[turingpost-graph]: https://www.turingpost.com/p/is-graph-engineering-real-why-everyone-is-talking-about-it
[shapiro-five-levels]: https://www.danshapiro.com/blog/2026/01/the-five-levels-from-spicy-autocomplete-to-the-software-factory/
[metr-rct]: https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
[faros-whiplash]: https://www.faros.ai/research/ai-acceleration-whiplash
[faros-speed-trap]: https://www.faros.ai/blog/ai-speed-trap-takeaways
[metr-uplift]: https://metr.org/blog/2026-02-24-uplift-update/
[jevons-ch7]: https://www.econlib.org/library/YPDBooks/Jevons/jvnCQ7.html
[sorrell-revisited]: https://ideas.repec.org/a/eee/enepol/v37y2009i4p1456-1469.html
[sorrell-direct]: https://ideas.repec.org/a/eee/enepol/v37y2009i4p1356-1371.html
[epoch-price]: https://epoch.ai/data-insights/llm-inference-price-trends
[dora-2025]: https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf
[dora-metrics-guide]: https://dora.dev/guides/dora-metrics/
[dora-metrics-history]: https://dora.dev/insights/dora-metrics-history/
[dora-tokenmaxxing]: https://dora.dev/insights/finding-balance-in-the-era-of-tokenmaxxing/
[dora-roi]: https://dora.dev/ai/roi/report/
[dora-roi-pdf]: https://services.google.com/fh/files/misc/dora-roi-of-ai-assisted-software-development-2026.pdf
[leaddev-dora]: https://leaddev.com/reporting/whats-next-for-dora
[dora-research]: https://dora.dev/research/
[dx-core4]: https://getdx.com/research/measuring-developer-productivity-with-the-dx-core-4/
[dx-ai-framework]: https://getdx.com/uploads/ai-measurement-framework.pdf
[gh-metrics-fields]: https://docs.github.com/en/copilot/reference/copilot-usage-metrics/metrics-api-fields
[anthropic-skills]: https://www.anthropic.com/research/AI-assistance-coding-skills
[specula-arxiv]: https://arxiv.org/abs/2607.25333
[sysmobench-arxiv]: https://arxiv.org/abs/2509.23130
[sysmobench-writeup]: https://www.sigops.org/2026/can-llms-model-real-world-systems-in-tla/
[bend-repo]: https://github.com/bendlang/bend
[bend-hn]: https://news.ycombinator.com/item?id=49746163
[kleppmann-sel4]: https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html
[exotic-s4]: https://github.com/kim-em/exotic-s4
[lean]: https://lean-lang.org/
[lean4-repo]: https://github.com/leanprover/lean4
[lean-roadmap]: https://lean-lang.org/fro/roadmap/y4-1
[teorth-analysis]: https://github.com/teorth/analysis
[truss-repo]: https://github.com/finiteloop/truss
[rattle-repo]: https://github.com/anthropics/rattle
[rattle-threat]: https://github.com/anthropics/rattle/blob/main/rattle/docs/THREAT_MODEL.md
[rattle-fast]: https://rattle.fast/
[rattle-fast-provers]: https://rattle.fast/rust-provers
[rattle-fast-audits]: https://rattle.fast/audits
[rattle-den]: https://den.rattle.fast/
[verus-repo]: https://github.com/verus-lang/verus
[anneal-repo]: https://github.com/google/anneal
[kani-repo]: https://github.com/model-checking/kani
[creusot-repo]: https://github.com/creusot-rs/creusot
[aeneas-repo]: https://github.com/AeneasVerif/aeneas
[blood-repo]: https://github.com/anomalyco/blood
[vericontest]: https://arxiv.org/abs/2605.08553
[rust-prover]: https://arxiv.org/abs/2610.03994
[vacuous]: https://arxiv.org/abs/2611.05590
[acal]: agent-code-analysis-landscape.md
[software-factory]: software-factory-landscape.md
[harnessflow]: https://arxiv.org/abs/2611.06254
[meta-harness]: https://github.com/stanford-iris-lab/meta-harness
[databricks-guide]: https://www.databricks.com/blog/agentic-systems-guide
[osmani-loop]: https://addyosmani.com/blog/loop-engineering/
[claude-loops]: https://claude.com/resources/articles/getting-started-with-loops
[lc-loop]: https://www.langchain.com/blog/the-art-of-loop-engineering
[swyx-loopcraft]: https://web.archive.org/web/20260625104939/https://www.latent.space/p/ainews-loopcraft-the-art-of-stacking
[sarthak-graph]: https://web.archive.org/web/20261115173123/https://sarthakai.substack.com/p/harness-graph-and-loop-engineering
[av-graph]: https://www.analyticsvidhya.com/blog/2026/08/agent-harness-loop-graph-engineering/
[unhobbling]: https://claude.dev/blog/unhobbling-agent-harnesses/
[arxiv-harness-study]: https://arxiv.org/abs/2609.00006
[dlai-loop-capture]: https://web.archive.org/web/20261212163305/https://www.deeplearning.ai/courses/loop-engineering-with-langchain-deep-agents
[dlai-ce-capture]: https://web.archive.org/web/20261212163217/https://www.deeplearning.ai/courses/context-engineering
[dlai-teamwork-capture]: https://web.archive.org/web/20270102174610/https://www.deeplearning.ai/courses/adapting-teamwork-for-ai-assisted-software-development
[lc-graph]: https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph
[langgraph-repo]: https://github.com/langchain-ai/langgraph
[graph-eng-survey]: https://arxiv.org/abs/2608.21156
[ibm-loop]: https://www.ibm.com/think/topics/loop-engineering
[cc-loop]: https://www.codecentric.de/en/knowledge-hub/blog/loop-harness-context-engineering-explained
[dsd-loop]: https://datasciencedojo.com/blog/loop-engineering-design-patterns/
[augment-loop]: https://www.augmentcode.com/blog/what-is-loop-engineering-and-how-are-leading-software-engineering-teams-using-it
[kilo-loop]: https://kilo.ai/articles/what-is-loop-engineering
[lindenberg-canvas]: https://github.com/alindnbrg/loop-engineering-canvas
[storey-debt]: https://arxiv.org/abs/2603.22106
[tw-cognitive]: https://www.thoughtworks.com/en-us/radar/techniques/codebase-cognitive-debt
[osmani-comp]: https://addyosmani.com/blog/comprehension-debt/
[cc-goal]: ../cc-native/sessions/CC-goal-analysis.md
[cc-loop-cron]: ../cc-native/configuration/CC-loop-cron-analysis.md
[cc-sched]: ../cc-native/ci-remote/CC-web-scheduled-tasks-analysis.md
[rust-anything]: https://github.com/erkamyaman/rust-anything
[rings-img]: https://web.archive.org/web/20260823120133/https://www.kdnuggets.com/wp-content/uploads/KDN-Shittu-A-nested-rings-diagram-of-four-concentric-circles.png
[kdn-roundup]: https://web.archive.org/web/20260728183619/https://www.kdnuggets.com/kdnuggets-weekly-roundup-2026-07-20
[chawla-rings]: https://blog.dailydoseofds.com/p/prompt-context-harness-and-loop-engineering
[simpliaxis-rings]: https://www.simpliaxis.com/resources/prompt-context-loop-harness-engineering
[loop-study]: https://arxiv.org/abs/2608.21884
[harness-survey]: https://arxiv.org/abs/2606.20683
[ai-certs]: ai-certifications-landscape.md
[ct-dataai]: https://www.comptia.org/en-us/certifications/dataai/
[ct-securityx]: https://www.comptia.org/en-us/certifications/securityx/
[ct-cloudnetx]: https://www.comptia.org/en-us/certifications/cloudnetx/
[ct-series]: https://www.comptia.org/en-us/blog/comptias-product-series-explained-the-roadmap-from-foundational-skills-to-expert-credentials/
[ct-roadmap]: https://www.comptia.org/en-us/blog/plot-your-next-move-with-the-new-comptia-career-roadmap/
[cc-agent-loop]: https://code.claude.com/docs/en/agent-sdk/agent-loop
[claude-tool-use]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
[anthropic-wwai]: https://www.anthropic.com/research/working-with-ai
[claude-customers]: https://claude.com/customers
[claude-zendesk-story]: https://claude.com/customers/zendesk
[lc-fhr]: https://www.langchain.com/blog/agent-frameworks-runtimes-and-harnesses-oh-my
[fw-list]: ../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#1-multi-agent-orchestration-frameworks
[codex-cli]: ../non-cc/coding-agents/codex-cli-analysis.md#what-it-is
[hermes]: ../non-cc/agents/hermes-agent-analysis.md#what-it-is
[deepagents]: ../non-cc/frameworks/deepagents-analysis.md
[durable]: ../non-cc/frameworks/workflow-frameworks-landscape.md#durable-execution-the-layer-the-catalog-omits
[agentcore]: ../non-cc/agents/aws-agent-stack-analysis.md#build-and-deploy-agentcore-services
[cma]: ../cc-native/agents-skills/CC-managed-agents-analysis.md#what-it-is
[copilot-studio]: ../non-cc/agents/microsoft-agent-stack-analysis.md#agent-builder-copilot-studio-and-declarative-agents
[bk-vibe]: https://itrevolution.com/product/vibe-coding-book/
[bk-vibe-de]: https://dpunkt.de/produkt/vibe-coding/
[bk-vibe-it]: https://www.apogeonline.com/libri/vibe-coding-gene-kim-steve-yegge/
[bk-huyen-de]: https://dpunkt.de/produkt/generative-ki-systeme-entwickeln/
[bk-huyen-jp]: https://www.oreilly.co.jp/books/9784814401383/
[bk-albada-de]: https://dpunkt.de/produkt/ki-agenten-entwickeln/
[bk-ozdemir]: https://www.informit.com/store/building-agentic-ai-workflows-fine-tuning-optimization-9780135489680
[bk-context]: https://www.manning.com/books/context-engineering
[bk-designing-agents]: https://www.manning.com/books/designing-ai-agents
[bk-vibe-eng]: https://www.manning.com/books/vibe-engineering
[bk-process]: https://pragprog.com/titles/ubaidev/process-over-magic-beyond-vibe-coding/
[bk-commonsense]: https://pragprog.com/titles/jwpaieng/a-common-sense-guide-to-ai-engineering/
[bk-devguide]: https://nostarch.com/developers-guide-to-ai
[bk-kofler]: https://www.rheinwerk-verlag.de/coding-mit-ki-das-praxisbuch-fuer-die-softwareentwicklung/
[bk-kofler-en]: https://www.rheinwerk-verlag.de/ai-assisted-coding-practical-guide-for-software-development/
[bk-raffelsieper]: https://www.hanserpublications.com/Von-Vibe-Coding-zu-Agentic-Engineering/978-3-446-48854-0
[bk-gihyo-pro]: https://gihyo.jp/book/2026/978-4-297-15788-3
[bk-gihyo-harness]: https://gihyo.jp/book/2026/978-4-297-16043-2
[bk-eni-tests]: https://www.editions-eni.fr/livre/preparer-les-tests-logiciels-avec-l-ia-generative-comprendre-experimenter-et-controler-ses-usages-9782409056383
[faros-whiplash-pdf]: https://pages.faros.ai/hubfs/AI_Engineering_Report_2026_The_Acceleration_Whiplash_Faros.pdf
[shaw-nave]: https://osf.io/preprints/psyarxiv/yk25n_v1
[osmani-surrender]: https://addyosmani.com/blog/cognitive-surrender/
[osmani-orch-tax]: https://addyosmani.com/blog/orchestration-tax/
[osmani-review]: https://addyosmani.com/blog/agentic-code-review/
[shen-tamkin]: https://arxiv.org/abs/2601.20245
[mitchellh-adoption]: https://mitchellh.com/writing/my-ai-adoption-journey
[osmani-harness]: https://addyosmani.com/blog/agent-harness-engineering/
[lc-anatomy]: https://www.langchain.com/blog/the-anatomy-of-an-agent-harness
[hl-skill-issue]: https://www.humanlayer.dev/blog/skill-issue-harness-engineering-for-coding-agents
[osmani-loop-practice]: https://addyosmani.com/blog/practical-loop-engineering/
[osmani-autonomy]: https://addyosmani.com/blog/agentic-autonomy-levels/
