---
title: Agent Skill Evolution Research Landscape
purpose: Research (papers and reference repos) on constructing, evolving and transferring agent skills and tool sets, plus neighbouring harness research; packaging lives in cc-community and cc-native.
created: 2026-09-30
updated: 2026-12-31
status: assess
---

## What It Is

Research efforts from 2026 on the *mechanics* of agent skills — how a skill is authored, tested,
evolved, or compiled — rather than how it is packaged or distributed (see
[CC-community-skills-landscape.md](../../cc-community/CC-community-skills-landscape.md) and
[CC-skills-adoption-analysis.md](../../cc-native/agents-skills/CC-skills-adoption-analysis.md) for the
distribution side). SkillLift and Skill2Env were scored 2026-09-30 against the [agent substrate
rubric][rubric]; Adaptive Skill Granularity (added 2026-11-12), CASD and EvolveTrade (both added 2026-12-03) and the simple-rewriting comparison (added 2026-12-09) are
batch-triage additions, not rubric-scored, as is SkillNet (added 2026-12-25). SkillNet's README documents a Claude Code route
(see its section), as do skill-distill and NVIDIA SkillEvaluator; the paper-only entries ship none and are general agent-harness research
(SkillLift's benchmarks, WildClawBench and SkillsBench, run on OpenClaw and OpenHands harnesses, not
CC). Three paper-only entries were removed 2026-11-22 (see Not included). One earlier work is included as
background: [Voyager](#voyager--a-skill-library-of-executable-code-2023-added-2026-12-27) (2023, added 2026-12-27).
Two neighbouring topics were added 2026-12-29, neither rubric-scored:
[harness evolution on a frozen model](#harness-evolution-on-a-frozen-model-added-2026-12-29) and
[O-Machine](#o-machine--an-asynchronous-harness-added-2026-12-29), an asynchronous harness.

## SkillLift

**Paper**: [arXiv:2609.15396][skilllift-paper] — "SkillLift: Learning Dense Rubrics from Sparse Oracles
for Efficient Skill Evolution" (Kang, Wen; affiliation not stated on the abstract page — not confirmed
as Fudan University despite the plan's lead description). **Repo**: [WalteR-MittY-pro/SkillLift][skilllift]
— MIT, 5★, last push 2026-10-28 (checked 2026-11-22). The paper states "Codes are available at" the repo, confirming the
pairing.

Rubric-guided self-evolution: rather than spending a full agent rollout (an "oracle call") to judge
every candidate skill, SkillLift first learns a *rubric* — binary criteria with signed weights — that
reproduces the oracle's preference *order* over skills ("ranking is a smoother supervision target than
absolute outcome regression"), then scores new candidates with one LLM call at zero oracle cost. A
bilevel loop alternates: an inner loop refines skills under the frozen rubric (never degrading a
candidate — refinement only continues while the rubric score is non-decreasing); an outer loop spends
K+1 oracle rollouts to re-align the rubric via Kendall's τ. Every skill revision applies as a validated
unified diff through a `bounded-edits` engine, "no uncontrolled rewrites." Evaluated on 147 tasks across
WildClawBench and SkillsBench, three backbones (GPT-5.4, GLM-5.1, DeepSeek-V4-Pro): the authors report
winning "all six model × benchmark combinations," +8.8–24.2pp over the one-shot skill ceiling, at
40–70% less token cost than SkillOpt/CoEvoSkills baselines — self-reported by the repo's own
`scripts/plot_readme_figures.py`, not independently replicated.

`subject: skills`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no data [README][skilllift] (single evaluation pipeline per run; no multi-agent shared-rubric-store semantics documented) | no [README][skilllift] (Docker containers run locally per benchmark task; no cluster/remote deployment claim) | yes [README][skilllift] (env-driven model endpoints in `.env`, algorithm-knob YAML profiles selected by `--param-profile`, pinned Python 3.11+/Docker requirements, and figures regenerated from checked-in `RESULTS` data, not screenshots) | yes [README][skilllift] (bounded-edits diff engine constrains how skills change; new baselines register as CLI methods alongside `skilllift`) | yes [README][skilllift] (git-hosted with `CITATION.cff`; every skill revision is a validated unified diff, an inherently versioned edit) | yes [README][skilllift] ("fully auditable per-round records"; the rubric's own criteria are the traceable evaluation surface for why a candidate was accepted or rejected) |

`scored 2026-09-30`

## NVlabs Skill2Env

**Repo**: [NVlabs/Skill2Env][skill2env] — Apache-2.0 per the LICENSE file for project-owned source (third-party
material in `SkillHub/` keeps its own licenses), 585 stars, 73 forks, last push 2026-12-22, no releases or tags
(`gh api`, read 2026-12-29); `pyproject.toml` gives version 0.3.0 (read 2026-12-29). **Paper**:
[arXiv:2612.31936][skill2env-paper] — "Skill2Env: Reinforcing Agents with Collective Skills" (Xu, Hu, Zhang et al.;
NVIDIA per the HTML version; v1 2026-12-19; read 2026-12-29).

Turns [Agent Skills][agentskills-org] into reinforcement-learning-ready terminal tasks in the [Harbor][harbor]
format: a planner/creator pipeline (Codex agents in Docker containers) generates task instructions, a
containerized environment, deterministic tests (`test.sh` + a grading `rubric.md`) and a reference solution per
skill. This converts a *procedural* skill (a `SKILL.md` an agent follows) into a *benchmark task* (an environment
an agent is scored against) — the inverse direction from SkillLift, which evolves skills from task performance.
Requires a Codex command-line interface (CLI) login and Docker; `--resume` makes batch generation over
`SkillHub/skills/` restartable (README, read 2026-12-29).

The README now lists two datasets on Harbor Hub: 7,496 tasks "with paper release" and a 1,508-task easy-to-medium
subset. The paper reports a corpus of 7,971 tasks from about 3.4k skills, and a footnote says the initially
released dataset was generated with a different model (Kimi-K3-max, not GPT-5.6 Sol) "for legal reasons". Its
training results, the authors' own: after 150 steps of reinforcement learning, Qwen-3.8 27B gains 9.0 percentage
points (pp) on Terminal-Bench 2.1 and 7.1 pp on S2EBench, the authors' private benchmark (all read 2026-12-29).

**Name clash**: [arXiv:2609.33772][skill2env-other] is a different paper also named Skill2Env ("Capability-Oriented
Environment Synthesis from Skills for General Agents", by other authors); its HTML version links
[AllSpark-Research/AgentEnv][agentenv], not the NVIDIA repo (read 2026-12-29). The entry and scores here are for
NVlabs/Skill2Env.

`subject: skills`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no data [README][skill2env] (single-operator CLI tool; no multi-user task-generation store documented) | no [README][skill2env] (Docker containers on one host; `--max-parallel-workers` scales locally, not across machines) | partial [README][skill2env] (`--codex-version` pins the Codex CLI in the generator image and `--model`/`--reasoning-effort` are explicit flags, but task generation still depends on an LLM-driven planner/creator with no seed/determinism guarantee across runs) | yes [README][skill2env] (`--input-root` accepts one Skill, a family, or the whole hub; the README says it turns Agent Skills into tasks; "any Agent Skill" is unverified) | yes [README][skill2env] (Apache-2.0 git repo; `--resume` persists partial-batch state across runs; a `_corpus_manifest.json` tracks retained tasks) | partial [README][skill2env] (`SkillHub/skillhub_source_licenses.csv` traces each source skill's license/origin; individual generated tasks carry no lineage back to the LLM decisions that produced them) |

`scored 2026-09-30`

## Adaptive Skill Granularity (added 2026-11-12)

**Paper**: [arXiv:2610.31461][adaptive-skill] — "Adaptive Skill Granularity for Coding Agents: Runtime
Routing and Macro-to-Micro Recovery" (Zhang, Jiang, Wang, Zhou; submitted 2026-10-22). **Repo**:
[Jayceon-3/Adaptive-Skill-Agent][adaptive-skill-repo], which the paper's HTML version names as its code
(2 stars, last push 2026-06-28, no licence file; checked 2026-11-22). An earlier version of this entry
(2026-11-12) left the repo uncited because the abstract page doesn't name it.

Argues that prior skill-evolution work studies skills *before*
execution — retrieval, composition, synthesis — and that for coding agents the *runtime* choice matters
just as much: a task can be solved with primitive tool calls, a macro skill, or a hybrid that falls back
from macro to primitives on mismatch. The authors frame granularity as an action-abstraction policy
driven by task structure, execution state, and macro-skill failures, pairing a feature-based granularity
controller with a finite-state recovery executor. In a deterministic coding-agent evaluation using
verifier-defined success/cost/process metrics, fixed macro execution was efficient when it applied but
brittle on mismatch, while runtime routing plus explicit macro-to-micro recovery improved robustness —
self-reported, no independent replication found.

`subject: skills`

Not rubric-scored: a batch-triage addition; score if promoted to a dedicated analysis.

**skill-distill (practitioner tool, added 2026-12-07).** [sybil-solutions/skill-distill][skill-distill] (MIT, 1,338 stars, created 2026-11-21; `gh api` read 2026-12-07) is a Claude Code or Codex skill: at the end of a good session the teacher model writes a skill for a named open-weight student, runs the student in tmux on a fresh copy of the start state, fixes the skill at the first divergence and repeats with three trials per version until the student matches the reference. Per the README the user accepts the result. Unlike CASD above, the loop does run the student against a reference, but "matches" is judged by the teacher on one task, so there is no held-out gate (our reading).

## CASD — Coding-Agent Skill Distillation (added 2026-12-03)

**Paper**: [arXiv:2609.26261][casd] — "Coding Agents are Strong Prompt Optimizers" (Singh, Gautam, Gupta,
Mehrotra, Bakshi, Gulwani; cs.AI, v1 2026-08-13). No code link found: the abstract page's Comments field
reads only "Preprint", and the PDF text has no repository link or release statement (checked 2026-12-03); no Hugging Face papers page exists and a GitHub search found none (2026-12-05).

Argues that the search loop of prompt optimizers (propose an edit, run fresh rollouts, score, keep what
improves a validation metric) is unnecessary. Given only a static corpus of agent trajectories, an
off-the-shelf coding agent writes and runs its own analysis code over the whole corpus, finds systematic
failure modes, reads representative episodes, and distills behavioral rules into an optimized prompt in one
offline pass; the authors call this CASD and name corpus-wide reflection scope as the key difference from
batch-wise reflection. The authors' own results on four benchmarks (ALFWorld, τ²-bench retail and telecom,
SpreadsheetBench-Verified), under matched data access: one pass beats [GEPA][gepa] (the reflective
optimizer, covered in the infrastructure landscape)
on three of four, beats the validation-gated search method SkillOpt on all four, and lifts the unoptimized
baseline by 16.6 points on average versus 10.9 for GEPA and 5.3 for SkillOpt. They put one optimized prompt
at about $1.60, over 22× cheaper than validation-gated search, and report CASD still ahead on two of four
benchmarks when rivals get extra validation data and environment access (all read 2026-12-03, abstract
page; self-reported, not independently replicated).

Contrast with [SkillLift](#skilllift): that method pays oracle rollouts to keep a learned rubric honest,
while CASD, per its abstract, needs "neither environment access nor validation data"; our reading is that
its output therefore has no held-out gate of its own.

`subject: skills`

Not rubric-scored: a batch-triage addition; score if promoted to a dedicated analysis.

## Simple rewriting versus agentic skill optimizers (added 2026-12-09)

**Paper**: [arXiv:2612.08318][skillrewrite] — "Do Agents Need Optimized Skills? Simple Rewriting Beats Agentic
Optimizers for Coding Agents" (Kasturi, Lumer, Sen, Subbiah, all PricewaterhouseCoopers U.S.; v1 2026-12-04, CC BY 4.0).
No code yet: the paper says code, initial skills, constructed items and per-run logs "will be released on publication"
(HTML version, read 2026-12-09).

Compares two simple rewriters (SkillOpt and PromptChain) with three agentic optimizers (unguided search, teacher-guided
OPSD, and learned edit selection) on four SkillsBench tasks, three with held-out items, in 375 runs, all with GPT-5.5.
The authors report (self-reported, not independently replicated):

- Final skills from the two simple rewriters pass 93% (28/30) and 83% (25/30) of held-out tests; final skills from each
  agentic optimizer pass 53% (16/30).
- The agent with no skill at all passes 97% (29/30), above every optimized skill.
- GPT-5.5, GPT-6 Sol and GPT-6 Astra solve three of the four original tasks; GPT-5.1 passes 15% of runs.
- OPSD takes 28.1 minutes per run against 11.1 for unguided search.

The authors suggest trying the agent without a skill first, then a simple rewriter, and only then agentic search, and
ask papers to report no-skill and initial-skill pass rates and cost. They read the no-skill result as consistent with
strong models already solving most of these tasks, not as proof of it. The scale is small (four tasks, 30 held-out
tests, one model), so it is a caution, not a ranking.

What it means for the entries above (our reading): [SkillLift](#skilllift) reports gains over a one-shot skill, and
[CASD](#casd--coding-agent-skill-distillation-added-2026-12-03) over an unoptimized prompt, as summarised above. This
paper adds a no-skill baseline and shows that on SkillsBench, with a strong model, it can be the higher bar. SkillOpt, the validation-gated trainer
that CASD beats on all four of its benchmarks, is here one of the two rewriters that beat every agentic optimizer
(the paper runs it for one epoch and refines only `SKILL.md`).

`subject: skills`

Not rubric-scored: a batch-triage addition. Reassess when the code is released.

## AIP — skills as typed execution graphs (added 2026-12-22)

**Paper**: [arXiv:2606.04781][aip-paper] — "AIP: A Graph Representation for Learning and Governing Agent Skills"
(Blumenfeld, Webber; v1 2026-06-03, v2 2026-09-03; CC BY-NC-ND 4.0; the abstract page lists no affiliations, the HTML version gives Neo4j for both
authors, read 2026-12-22). A Neo4j webinar page ([registration page][aip-webinar], read 2026-12-22) presents the same work and names
its speaker as a Neo4j AI research engineer. **Code**: [zach-blumenfeld/aip][aip-repo] (Apache-2.0 per its LICENSE, 146
stars, latest release v0.9.2 of 2026-12-17; `gh api` read 2026-12-22), a personal GitHub account, not the `neo4j` or
`neo4j-labs` organization (a repo search of `neo4j`, `neo4j-labs` and `neo4j-contrib` found no AIP repo, 2026-12-22). The
README labels it v0.9, "still taking shape".

The Agent Instruction Protocol (AIP) models a skill as a directed graph of steps, each backed by a script or a
natural-language description, with typed input and output edges in a schema-validated YAML specification. A compiler
meta-skill converts existing human-written skills into that form. Per the abstract (self-reported, one model, not
independently replicated): on 27 SkillsBench tasks with Claude Sonnet, compiled skills raised mean reward from 0.60 to
0.71 and pass rate from 53% to 67% (read 2026-12-22); the webinar page repeats the 53% to 67% figure. The repo README
describes running a procedure through a CLI, a Model Context Protocol (MCP) server or a Python SDK (documented, not tested).

What it adds (our reading): the research above rewrites or distills skill text, while AIP changes the skill's format
and makes each step separately testable. Like the [simple-rewriting comparison](#simple-rewriting-versus-agentic-skill-optimizers-added-2026-12-09), it
compares only human-curated skills with compiled ones (the HTML version, read 2026-12-22, reports no no-skill scores), so the gain is over prose skills only; its results use repo tag v0.3a3 and a separate harness repo, zach-blumenfeld/aip-skillbench (paper statement). `subject: skills`

Not rubric-scored: a vendor-adjacent addition; reassess when a stable 1.0 or an independent replication appears.

## EvolveTrade — a policy agent rewrites a tool-use prompt (added 2026-12-03)

**Paper**: [arXiv:2609.17632][evolvetrade] — "EvolveTrade: Experience-Driven Policy Refinement for
Self-Evolving LLM Trading Agents" (Kim, Choi, Kang, Hwang; v1 2026-09-15). No code link on the abstract
page (no Comments field), and none in the PDF text (checked 2026-12-03); the Hugging Face papers page lists no repository and a GitHub search found only an unrelated project (2026-12-05).

Treats the system prompt of a tool-using trading agent as a text-parameterized policy. After each update
interval a separate Policy Agent revises it from accumulated decision traces and realized portfolio
feedback, with the backbone model frozen, and the revised prompt drives the next batch of decisions. The
abstract reports that across several market regimes and two backbones it "often" improves Sharpe ratio and
cumulative return over fixed-policy baselines, and that evolved policies shift toward more code-mediated
analysis (read 2026-12-03; self-reported; the PDF describes a backtest over historical prices). The domain is
finance and the edited artifact is a system prompt rather than a skill, but the loop resembles the
skill-level ones above (our reading): the procedure governing tool use is edited, with realized outcomes
as the signal.

`subject: skills`

Not rubric-scored: a batch-triage addition; score if promoted to a dedicated analysis.

## ACES / SkillEvaluator and EfficientSkill — measuring and trimming skills (added 2026-12-04)

Two items on either side of skill evolution: one measures whether a skill helps, one prunes what a skill optimizer produced.

### ACES and NVIDIA SkillEvaluator

**Paper**: [arXiv:2608.20614][aces] — "Evaluating Skills, Not Just Agents: Agentic Continuous Evaluation of
Skills" (Kevin, Raghavan, Puget et al., 12 authors; v1 2026-08-20). **Code**: [NVIDIA/SkillEvaluator][skilleval],
Apache-2.0 per the LICENSE file, 5,275 stars, release v1.5.0 published 2026-12-16, last push 2026-12-31
(`gh api`, read 2026-12-31). The [v1.5.0 release notes][skilleval-150] add plugin compatibility checks, checks
on save or in pytest, and a `report-diff` command. The abstract page links the repo (read 2026-12-04); the
README does not use the name ACES and cites the paper by id (read 2026-12-31), so treat the repo as the paper's tool, not as proof the repo
reproduces every paper figure.

ACES runs paired live trials with and without a target skill and reports "Skill Lift" for a fixed task,
harness, workspace and scorer, graded on six runtime metrics. Self-reported over 947 paired cases from 58
production skills and four harnesses: mean composite lift 0.2134, positive in 72.8% of cases; static scans
of skill artifacts and LLM-judge scores measure different things than lift; the largest process-metric
gains are in skill execution, behaviour check and skill efficiency (read 2026-12-04, abstract page). The repo
README describes three tiers: validation (including a Harness Check of whether agents load the skill, which
needs no API key), deduplication, and live agent evaluation; it installs with `pip install skillevaluator` on
Python 3.12 to 3.14 (read 2026-12-31). Relevance here: it supplies the held-out, with/without measurement that
[CASD](#casd--coding-agent-skill-distillation-added-2026-12-03) lacks.

### EfficientSkill

**Paper**: [arXiv:2611.19823][efficientskill] — "EfficientSkill: Learning Skills for Token-Efficient
Multi-Turn Agents" (Shah, Badhe, Kathrotia, Tiwari; v1 2026-11-15). No code link on the abstract page or in
the HTML text read (checked 2026-12-04; the last part of the HTML was truncated in reading); no Hugging Face papers page exists and a GitHub search found only unrelated projects (2026-12-05).

Reflective skill optimizers pile up edge-case rules, which inflates prompts and turns. EfficientSkill
learns a skill with no token penalty first, then prunes under an accuracy guard: compress instructions,
cap turns, and move reusable code into workspace utilities. Self-reported with four models (Claude Opus 5.5,
Gemini 3.8 Flash, Grok 4.1 Fast, Gemma 4 26B) on MATH-500, ALFWorld and SpreadsheetBench against the
unconstrained EvoSkill baseline: fewer output tokens in 11 of 12 pairs, by up to 80%; mean accuracy up on
all three benchmarks (SpreadsheetBench 62.9% to 70.4%); billed input tokens down 8 to 66% (read 2026-12-04,
abstract page and HTML). Two of the 12 pairs show little or no saving (ALFWorld on Grok 4.1 Fast -3.2%
tokens, on Gemma 4 26B +4.4%), so the average hides spread.

`subject: skills`

Not rubric-scored: a batch-triage addition; score if promoted to a dedicated analysis.

## Tool-Selection Training — a small model picks tools from a large corpus (added 2026-12-04)

**Paper**: [arXiv:2610.31483][toolsel] — "Training Small Language Models for Transferable Tool Selection" (Zhou, Magesh, Kwon, Kuriksha, Jiang, Zanette, Jain; v1 2026-10-22, cs.LG). No code link on the abstract page, and Appendix C of the HTML version says the artifacts are not released.

For agents facing more than 10,000 tools, descriptions cannot all fit in context and retrievers only rank. The authors train a small open model with reinforcement learning to decompose the instruction and select from retrieved candidates, the role earlier work gave a commercial LLM. Reported in the abstract (read 2026-12-04; self-reported): a Qwen3-8B trained this way beats Llama-4-Maverick (402B) on ToolBench, transfers across retrievers and generalises to new tool corpora. Selection of tools, not construction or evolution of skills, so it sits at the edge of this doc's scope (our reading).

`subject: skills`

Not rubric-scored: a batch-triage addition.

## SkillNet — a public skill catalog with a paper (added 2026-12-25)

**Paper**: [arXiv:2603.04448][skillnet-paper] — "SkillNet: Create, Evaluate, and Connect AI Skills" (Liang, Zhong,
Xu et al., 50 authors; v1 2026-02-26, v3 2026-08-23; read 2026-12-25). **Code**: [zjunlp/SkillNet][skillnet], MIT per
its LICENSE file, 1,514 stars, 159 forks, created 2026-01-10, last push 2026-12-19, no GitHub releases or tags; the
package is `skillnet-ai` 0.1.5 per `skillnet-ai/pyproject.toml` (`gh api`, read 2026-12-25). The README says external skills
keep their own licences, so MIT covers SkillNet's code, not every skill its search returns.

SkillNet builds, rates and links skills (`SKILL.md` folders). Per the README (read 2026-12-25; documented, not tested),
the SDK and CLI search a public catalog, download and create skills, rate them on safety, completeness,
executability, maintainability and cost awareness, then index a local library and recommend skills for a task. Its
rating is static: it reads a skill's files and does not execute them. It offers Claude Code as a host for its
own skill, and a `claude` routing extra (`[graph,claude]`) beside `codex` and `dsh` (DeepSeek Harness). The public search
endpoint the README documents is plain HTTP, so send it nothing private.

Catalog size depends on the source and date: the [v1 abstract][skillnet-v1] says over 200,000 skills, the v3 abstract over
600,000, and the README's catalog figure is over 500,000 (news item of 2026-07-11, which also mentions improved
deduplication; all read 2026-12-25). Do not quote one without its source.

Per the v3 abstract (the authors' own, not replicated by us): on ALFWorld, WebShop and ScienceWorld, agents using
SkillNet averaged 40% higher rewards and 30% fewer steps (read 2026-12-25); the README's chart compares against
ReAct. The README says each environment used its own skill collection distilled from expert trajectories, so, in our
reading, this measures reuse of prepared skills, not of the public catalog. The paper's limitations section names incomplete coverage, many skills without
rigorous assessment (its safety rating cannot fully stop poisoned skills) and no end-to-end pipeline from a
requirement to a working agent (HTML version, partly read, 2026-12-25).

Two companion repos come with the v3 paper: [SkillNet-Gym][skillnet-gym], a benchmark for retrieving, using and
combining skills (10 stars; Apache-2.0 per its LICENSE file, which GitHub does not detect, while the README badge says MIT), and [SkillNet-Fabric][skillnet-fabric], which routes a
task to skills through a task-specific wiki (MIT, 12 stars; `gh api`, read 2026-12-25). `subject: skills`

Not rubric-scored: a batch-triage addition; score if promoted to a dedicated analysis.

## Voyager — a skill library of executable code (2023, added 2026-12-27)

**Paper**: [arXiv:2305.16291][voyager-paper] — "Voyager: An Open-Ended Embodied Agent with Large Language Models"
(Wang, Xie, Jiang, Mandlekar, Xiao, Zhu, Fan, Anandkumar; v1 2023-05-25, v2 2023-10-19). The [v2 PDF][voyager-pdf]
gives the affiliations NVIDIA, California Institute of Technology (Caltech), University of Texas (UT) Austin, Stanford and University of Wisconsin (UW) Madison; the
[project site][voyager-site] lists Arizona State University (ASU) where the PDF says UW Madison. **Code**: [MineDojo/Voyager][voyager-repo], MIT
per its LICENSE file, 7,398 stars, 710 forks, newest commit on `main` 2023-07-27, last push 2024-04-03, not archived
(`gh api`, read 2026-12-27). All read 2026-12-27.

Voyager is a Minecraft agent that calls GPT-4 as a black box, with no fine-tuning. It has three parts: an automatic
curriculum that proposes the next task to maximize exploration; a growing skill library of executable code, from
which earlier skills are stored and retrieved; and an iterative prompting loop that feeds environment feedback,
execution errors and self-verification back into the program until it works.

Results as the paper states them (its own experiments, not replicated by us): against prior state of the art it
obtains 3.3× more unique items, travels 2.3× longer distances and unlocks tech tree milestones up to 15.3× faster
(counted in prompting iterations), and its skill library carries over to a new Minecraft world to solve new tasks.
In the ablation, GPT-4 as the code writer obtains 5.7× more unique items than GPT-3.5. The stated limitations include GPT-4's cost,
cases where the agent fails to produce a correct skill, and hallucinated tasks and code.

Why it matters here: it is an early design that keeps skills as code in a library (our reading), and later skill
papers in this document cite it, among them [CASD](#casd--coding-agent-skill-distillation-added-2026-12-03) and
[AIP](#aip--skills-as-typed-execution-graphs-added-2026-12-22). A close memory design (our reading) is
[Memory as Program (MemAP)](agent-frameworks-infrastructure-landscape.md#4-agent-memory-infrastructure), which also
makes experience executable but the other way round: Voyager grows a library of model-written programs, while MemAP
keeps its programs fixed and updates the records and thresholds they run over (our reading). The
[MemAP repo][memap-code] is still a skeleton per its README (read 2026-12-29); repo facts are in the MemAP entry
linked above. `subject: skills`

Background entry, not rubric-scored: the reference repo has 7,398 stars (read 2026-12-27) but no commit on `main` since 2023-07-27. The name is
unrelated to [OpenAI's Voyager partner program](../coding-agents/codex-cli-analysis.md#authentication-and-access),
on the pages read.

## Harness evolution on a frozen model (added 2026-12-29)

The same loop applied one level up: the code and policies around a fixed model are what gets rewritten
(RSI-Galaxy's last stage then fine-tunes the model on the results). The method-by-method comparison of harness search lives in
[weco-aide-recursive-self-improvement-analysis.md § Harness search results](../reference/weco-aide-recursive-self-improvement-analysis.md#harness-search-results);
the two entries below are additions from this batch.

### RSI-Galaxy

**Paper**: [arXiv:2612.41368][rsigalaxy] — "RSI-Galaxy: Evolve, Scale and Internalize Harness for General Agents"
(Li, Liu, Jiang et al., 11 authors, KlingAI Research; v1 2026-12-24; CC BY 4.0; read 2026-12-29). Paper only: no
code link in the abstract page or HTML version, the [project page][rsigalaxy-site] shows no code link (its arXiv and
Hugging Face buttons are disabled, with "link coming soon" tooltips), and a GitHub repository search found no
code repo, only the project page's own repo and unrelated ones. The Hugging
Face papers page was not checked (all read 2026-12-29).

Three stages of recursive self-improvement (RSI): evolve five harness modules (prompt, plan, tool, memory, compact)
per task around a fixed main loop; scale this over tasks built from more than 1,000 Model Context Protocol (MCP)
services; then distil passing traces into one model by supervised fine-tuning. Authors' results, not independently
reproduced (read 2026-12-29): with DeepSeek-V4.1-Flash-1017 held fixed under a ReAct loop, evolved harnesses add
6.33 pp on AutomationBench, 5.51 pp on MCPMark Verified and 4.79 pp on SkillsBench, and an average of 4.48 pp on
the Codex harness. The test-time gain is not held out (our reading): each harness is revised up to five times using
that benchmark task's own grader score, then frozen and re-run on the same task against a single run of the
unmodified harness.

### Meta-Harness on Harvey's Legal Agent Benchmark

**Source**: the experiment's [README][ho-lab] in [JoelNiklaus/harness-optimization][ho] (MIT; 83 stars, last push 2026-08-12; a fork of the
[Meta-Harness][meta-harness] repo; `gh api`, read 2026-12-29). The benchmark is
Harvey's ([harveyai/harvey-labs][harvey-labs], MIT); the run is Joel Niklaus's, not Harvey's (his GitHub profile
names Hugging Face as employer, read 2026-12-29).

An automated loop, with Claude as proposer, rewrites the harness around DeepSeek-V4-Pro. Reported on a held-out
100-task test split, one trial, `claude-sonnet-4-6` as judge (author's results, not reproduced by us; read
2026-12-29):

| Harness | Pooled criterion pass rate | All-pass rate (every criterion of a task) |
|---|---|---|
| Legal Agent Benchmark (LAB) vanilla | 63.4% | 0.0% |
| Best evolved (`matter_audit_allwork`) | 80.1% | 5.0% |

Read it with these limits. The split is a seeded approximation of Harvey's unpublished one, and harnesses were
optimized on 24 development tasks and not selected on the test split. Part of the gain is robustness, such as
deliverables not landing where the grader reads and truncated tool-call JSON. A harness variant tuned on V4-Pro kept
its gain on DeepSeek V4 Flash (+14.4 pp) and was flat on Nemotron-3 Ultra (+0.4 pp); the README says robustness
mechanisms transferred and prompt playbooks did not.

`subject: harness`

## O-Machine — an asynchronous harness (added 2026-12-29)

**Paper**: [arXiv:2612.34304][omachine] — "O-Machine: Asynchronous Agent Harnesses for Persistent Intelligence"
(Nie, Yu, Xiang et al., 7 authors; the HTML version names Harbin Institute of Technology, Tongji, Shanghai Jiao Tong
and Sun Yat-sen universities and the Shanghai Innovation Institute; v1 2026-12-21; read 2026-12-29). **Code**:
[EricSanchezok/o-machine][omachine-repo], which the paper names (MPL-2.0 per the LICENSE file, 36 stars, release
v0.1.8 of 2026-12-26; `gh api`, read 2026-12-29). The repo is a personal agent product in Rust; its `experiments/`
directory describes a discrete-event simulator for the paper's setting, and no file path in the tree names AppWorld or
Gaia2, two of the paper's evaluation settings (read 2026-12-29).

This is concurrency inside a harness, not harness evolution. One agent runs speculative trajectories on shared
snapshots, merges revisions while their effects can still be withdrawn, and checks that results commute before
committing. Authors' results (read 2026-12-29): against queueing, 11 to 18 times lower latency for quick requests
and 38% to 55% lower session API cost; 16% to 49% lower cost than buffered strict optimistic concurrency control;
in simulation a 0.14% mean commit violation rate with no uncommitted action leaked.

`subject: harness`

## Cross-References

- [docs/_topics/skills.md](../../_topics/skills.md) — topic hub pointer
- [CC-community-skills-landscape.md](../../cc-community/CC-community-skills-landscape.md) — distribution-side skill libraries (coleam00, cloudflare, superpowers, …)
- [agent-frameworks-infrastructure-landscape.md](agent-frameworks-infrastructure-landscape.md) — `runtypelabs/skills`, the adjacent distribution-side entry for this research batch; also ACM (§1), a general agentic-configuration-governance paper that names "skills" as one of several configuration-item types it covers but gives it no distinct treatment (checked and found not to fill the skills·Shared/Distributed open cells, plan 0010 row L3)
- [weco-aide-recursive-self-improvement-analysis.md § Meta-levels](../reference/weco-aide-recursive-self-improvement-analysis.md#meta-levels-what-is-being-optimized-added-2026-11-27) — the wider ladder this research sits on: prompt and program optimizers, automated agent design, self-referential agents

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| WikiSkill ("Compiling Agent Experience into Persistent Knowledge for Skill Evolution") | Criterion 1: paper only, no official code link on the abstract page, the HTML version (partly read) or the Hugging Face papers page (arXiv:2608.27454; read 2026-12-05); results self-reported; the HTML version (first 100,000 of 119,264 characters) links no code and the Hugging Face papers address returned 404 (re-checked 2026-12-08); `gh search repos` on the title and ID finds third-party ports citing the paper (for example `ashutoshsinghpr7/wikiskill`, 297 stars, MIT, and `Stahl-G/wikiskill`, 55 stars), unofficial and not tied to the authors. Reassess: an official code release by the authors | 2026-11-22 | <https://arxiv.org/abs/2608.27454> |
| AutoTailor ("Automatic, User-Aligned Capability Selection and Adaptation for Web Agents") | Criterion 1: paper only, no code link on the abstract page (read 2026-12-05) or in the HTML version, and `gh search repos` on the title and the ID finds none (`liu-mengyang/AutoTailor` is a different, edge-deployment paper); the Hugging Face papers address returns 404 (arXiv:2609.13548; re-checked 2026-12-08); single-benchmark self-reported results. Reassess: an official code release by the authors | 2026-11-22 | <https://arxiv.org/abs/2609.13548> |
| Skill++ ("Towards Lifelong Agents via Routing-Aware Skill Refinement") | Criterion 1: paper only, no code link on the abstract page or the HTML version (partly read) (read 2026-12-05); the Hugging Face papers address returns 404 (re-checked 2026-12-08); `gh search repos` finds only unofficial ports (`Gjusev/skillpp`, 1 star, MIT, pushed 2026-11-10; `Medenor/skillpp`, 1 star), not tied to the authors; self-reported results (arXiv:2611.00544). Reassess: an official code release by the authors | 2026-11-22 | <https://arxiv.org/abs/2611.00544> |

## Sources

| Source | Content |
|---|---|
| [SkillLift (arXiv:2609.15396)][skilllift-paper] | Abstract, method summary; confirms the GitHub pairing |
| [WalteR-MittY-pro/SkillLift][skilllift] | README (fetched via GitHub contents API, 2026-09-30), MIT license, repo metadata |
| [NVlabs/Skill2Env][skill2env] | README (GitHub contents API, 2026-09-30, for the rubric scores; re-read 2026-12-29), LICENSE, `pyproject.toml`, repo metadata via `gh api` (2026-12-29) |
| [Skill2Env (arXiv:2612.31936)][skill2env-paper] | Abstract page and HTML: corpus size, release footnote, training results (2026-12-29) |
| [Skill2Env, other paper (arXiv:2609.33772)][skill2env-other] · [AgentEnv][agentenv] | Abstract page and HTML: title, authors, repo link (2026-12-29) |
| [MemoryAsProgram/MemAP-code][memap-code] | README skeleton note via `gh api` (2026-12-29) |
| [RSI-Galaxy (arXiv:2612.41368)][rsigalaxy] · [project page][rsigalaxy-site] | Abstract page, HTML and project page: method, results, evaluation protocol, no code link (2026-12-29) |
| [JoelNiklaus/harness-optimization][ho] · [LAB README][ho-lab] · [harveyai/harvey-labs][harvey-labs] · [Meta-Harness][meta-harness] | READMEs and repo metadata via `gh api`: setup, split, results, limits, fork parent (2026-12-29) |
| [O-Machine (arXiv:2612.34304)][omachine] · [repo][omachine-repo] | Abstract page and HTML: method, results; repo: README, LICENSE, file tree, releases (2026-12-29) |
| [Adaptive Skill Granularity (arXiv:2610.31461)][adaptive-skill] | Abstract and method summary (2026-11-12); the HTML version names the code repo (checked 2026-11-22) |
| [Jayceon-3/Adaptive-Skill-Agent][adaptive-skill-repo] | Repo metadata (2026-11-22) |
| [CASD (arXiv:2609.26261)][casd] | Abstract page and PDF text: method, benchmark results, cost, no code link (2026-12-03) |
| [Simple rewriting vs agentic optimizers (arXiv:2612.08318)][skillrewrite] | Abstract page and HTML: method, held-out pass rates, no-skill baseline, timings, release statement (2026-12-09) |
| [AIP (arXiv:2606.04781)][aip-paper] · [zach-blumenfeld/aip][aip-repo] · [Neo4j webinar page][aip-webinar] | Abstract page and HTML version: method, SkillsBench result, Neo4j affiliation (HTML); repo: licence, release, status, interfaces; webinar: speaker, repeated figure (2026-12-22) |
| [EvolveTrade (arXiv:2609.17632)][evolvetrade] | Abstract page and PDF text: method, results framing, no code link (2026-12-03) |
| [ACES (arXiv:2608.20614)][aces] | Abstract page: method, paired-trial results, repo link (2026-12-04) |
| [NVIDIA/SkillEvaluator][skilleval] | README, LICENSE (Apache-2.0), release and stars via `gh api` (2026-12-31) |
| [SkillEvaluator v1.5.0 release notes][skilleval-150] | Release highlights, read 2026-12-31 |
| [EfficientSkill (arXiv:2611.19823)][efficientskill] | Abstract page and HTML: method, token and accuracy results, no code link (2026-12-04) |
| [Tool selection (arXiv:2610.31483)][toolsel] | Abstract page: method and ToolBench claim; HTML Appendix C: artifacts not released (2026-12-04) |
| [SkillNet (arXiv:2603.04448)][skillnet-paper] · [v1][skillnet-v1] | Abstract pages (v1, v3): catalog size, results, dates; HTML v3 partly read: limitations (2026-12-25) |
| [zjunlp/SkillNet][skillnet] · [Gym][skillnet-gym] · [Fabric][skillnet-fabric] | README, LICENSE, `pyproject.toml`, repo metadata via `gh api` (2026-12-25) |
| [Voyager (arXiv:2305.16291)][voyager-paper] · [v2 PDF][voyager-pdf] · [project site][voyager-site] | Abstract page: version dates; PDF: authors, affiliations, method, results, limitations; site: affiliation difference (2026-12-27) |
| [MineDojo/Voyager][voyager-repo] | LICENSE, stars, forks, commit and push dates via `gh api` (2026-12-27) |
| [Plan 0009][plan] | Lead list and rubric scope for this batch |

[skill2env-paper]: https://arxiv.org/abs/2612.31936
[skill2env-other]: https://arxiv.org/abs/2609.33772
[agentenv]: https://github.com/AllSpark-Research/AgentEnv
[memap-code]: https://github.com/MemoryAsProgram/MemAP-code
[rsigalaxy]: https://arxiv.org/abs/2612.41368
[rsigalaxy-site]: https://rsi-galaxy.github.io/
[ho]: https://github.com/JoelNiklaus/harness-optimization
[ho-lab]: https://github.com/JoelNiklaus/harness-optimization/blob/main/legal_agent_bench/README.md
[meta-harness]: https://github.com/stanford-iris-lab/meta-harness
[harvey-labs]: https://github.com/harveyai/harvey-labs
[omachine]: https://arxiv.org/abs/2612.34304
[omachine-repo]: https://github.com/EricSanchezok/o-machine
[voyager-paper]: https://arxiv.org/abs/2305.16291
[voyager-pdf]: https://arxiv.org/pdf/2305.16291v2
[voyager-site]: https://voyager.minedojo.org/
[voyager-repo]: https://github.com/MineDojo/Voyager
[toolsel]: https://arxiv.org/abs/2610.31483
[skillnet-paper]: https://arxiv.org/abs/2603.04448
[skillnet-v1]: https://arxiv.org/abs/2603.04448v1
[skillnet]: https://github.com/zjunlp/SkillNet
[skillnet-gym]: https://github.com/zjunlp/SkillNet-Gym
[skillnet-fabric]: https://github.com/zjunlp/SkillNet-Fabric
[rubric]: ../../sdlc-lcm/agent-substrate-rubric.md
[plan]: ../../plans/2026-09-27-0009-focus-shared-memory-context.md
[skilllift-paper]: https://arxiv.org/abs/2609.15396
[skilllift]: https://github.com/WalteR-MittY-pro/SkillLift
[skill2env]: https://github.com/NVlabs/Skill2Env
[agentskills-org]: https://agentskills.io
[harbor]: https://harborframework.com
[adaptive-skill]: https://arxiv.org/abs/2610.31461
[adaptive-skill-repo]: https://github.com/Jayceon-3/Adaptive-Skill-Agent
[casd]: https://arxiv.org/abs/2609.26261
[evolvetrade]: https://arxiv.org/abs/2609.17632
[skillrewrite]: https://arxiv.org/abs/2612.08318
[aip-paper]: https://arxiv.org/abs/2606.04781
[aip-repo]: https://github.com/zach-blumenfeld/aip
[aip-webinar]: https://go.neo4j.com/WBR-EDU-261006-Procedural-knowledge_Registration.html
[aces]: https://arxiv.org/abs/2608.20614
[skilleval]: https://github.com/NVIDIA/SkillEvaluator
[skilleval-150]: https://github.com/NVIDIA/SkillEvaluator/releases/tag/v1.5.0
[efficientskill]: https://arxiv.org/abs/2611.19823
[skill-distill]: https://github.com/sybil-solutions/skill-distill
[gepa]: agent-frameworks-infrastructure-landscape.md#2-llm-orchestration--routing
