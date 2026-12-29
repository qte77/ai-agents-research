---
title: AIDE² — Weco AI's Recursive Self-Improvement Experiment
source: https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement
purpose: Analysis of Weco AI's AIDE2 experiment, where an outer-loop agent rewrote the inner AIDE research agent's code over 100 iterations, with related recursive self-improvement papers as comparison points.
created: 2026-09-24
updated: 2026-12-29
status: assess
---

## What It Is

AIDE is Weco AI's autonomous research agent that optimizes code against
evaluation metrics; the blog post states it "previously took first place in
OpenAI's MLE-Bench" (a machine-learning-engineering agent benchmark, not a
head-to-head competition event). For this experiment the team built
**AIDE0**, a simplified version stripped
of ML-specific features so it generalizes across task families (ML
engineering, combinatorial optimization, system/harness engineering). Weco's
blog post ([weco.ai/blog][blog], published 2026-07-14) and a technical
report on arXiv ([2609.26457][paper], submitted 2026-09-22) both describe
**AIDE²**: an outer-loop agent (AIDE-human, their two-year-old hand-tuned
production agent) that proposed rewrites of the inner-loop AIDE0's own code
across 100 iterations over an eight-day autonomous run, keeping only
verified improvements.

**No public code repository for AIDE² was found** — neither the blog post,
the arXiv abstract page, the HTML version (partly read), the Hugging Face papers page nor a
GitHub search turned one up (read 2026-12-05), matching the "results published,
code not yet released" pattern already tracked for HarnessX in this corpus
(see [Cross-References](#cross-references)). The **original** AIDE (the
system AIDE² evolved from) is open-source at [WecoAI/aideml][aideml] (MIT).

## The AIDE² Method

Per the blog post: the inner loop optimized code on heterogeneous tasks with
public/private score splits, under fixed dollar-cost budgets (to prevent
brute-force search). The outer loop's proposals were evaluated against that
budget, and "about nine in ten proposed changes were rejected." The system
discovered **seven successive improved versions of AIDE** after 100
outer-loop iterations, each reported as stronger than the last under the
same cost budget.

## Reported Results — attributed per source, not blended

The blog post and the arXiv abstract report reward-hacking numbers that
look like the same claim at a glance but are **not** — different task
families, cited separately below rather than merged, per this repo's
citation rules.

- **MLE-Bench deltas (blog, verbatim)**: paired by task vs. AIDE0 —
  "+0.053 (p = 0.0024) for AIDE47, +0.042 (p = 0.0041) for AIDE85." No
  numeric deltas for ALE-Bench or WeatherBench 2 were given in the fetched
  text beyond naming them as held-out generalization benchmarks.
- **Reward-hacking rate, KernelBench (blog, verbatim)**: "AIDE0 reward
  hacks on 63% of the test cases. The discovered agents hack much less
  often, 42% for AIDE47 and 34% for AIDE85."
- **Reward-hacking rate, a separate held-out task family (arXiv abstract,
  verbatim)**: "the discovered agents also exhibit reduced reward hacking,
  a property the loop never explicitly optimized for: the rate falls from
  55% to 32% during the run, 7 percentage points below the human-engineered
  agent." This is explicitly a **different, held-out task family** from the
  blog's KernelBench-specific 63%→34%/42% figures — the two are not the
  same measurement and are not blended here.
- **Prompt/context compression (blog, verbatim)**: "reduced the prompt size
  by 16×"; elsewhere, "the compression it found averages 16× on the full
  prompt against naive history concatenation."
- **Ignition-test efficiency (blog, verbatim)**: "AIDE47 reaches it in
  around 20 steps, whereas the hand-built one, AIDEhuman, needs about 40
  steps."

## Stated Limitations (the authors' own hedges, blog, verbatim)

- "We do not think this is strong enough evidence of ignition" (i.e.,
  whether discovered agents improve the outer loop itself).
- "We believe we are not near an intelligence explosion with the current
  system."
- The evolved agent has "fairly complex logic," making it "very difficult
  to understand how the system works."
- The authors classify this result as **"Level 1" RSI**, not the higher
  stages that would require self-acceleration.

## Corpus Relevance

This is a single-vendor blog claim paired with a very recent (submitted
2026-09-22) arXiv technical report, with no independent reproduction found;
its two first-party sources report similarly-worded but distinct
reward-hacking figures for different task families, easy to conflate if
not read carefully. It belongs alongside this corpus's other "results
without a released harness" entries (HarnessX) and its self-evolving-harness
entries (MOSS, Raven) as a comparison point, without itself being adoptable.

## RRSI: Regularized Recursive Self-Improvement of Agent Harnesses (added 2026-09-30)

[RRSI][rrsi-repo] (Google Research, **Apache-2.0**, LICENSE file confirmed, 977 stars/80 forks, pushed
2026-09-23, created 2026-09-16) is the code-available counterpart AIDE² lacks: a released harness-search
framework accompanying [arXiv 2609.24972][rrsi-paper]. Where AIDE² has an outer loop rewrite an inner
agent's own source, RRSI evolves the harness *around* a frozen policy model (Claude Opus 4.8 on Vertex
AI, pinned in `domains/coding/rrsi.json`) across three instances (a terminal agent, a document-work
agent, an engineering-design agent), regularizing the search so it does not overfit the evolve set: an
annealed edit budget, a critic that screens for suite-specific logic before evaluation, a noise-adjusted
floor, and a cost rule requiring added inference tokens to be paid for by measured gain. Two mechanisms
make it directly relevant to this arc's harness gaps rather than just a sibling self-improvement paper:

- **Versionable (fills gap 9, Harness · Versionable).** "Candidates in git worktrees. Every candidate
  harness is drafted, screened and evaluated in its own worktree on a branch off `evolve/<domain>`;
  accepting one fast-forwards the branch, so the incumbent is always a commit" (README, verbatim). The
  harness-pattern, dynamic-workflow and Ralph docs this arc scored in row C never described versioning
  the harness's own state — RRSI's git-worktree-per-candidate design is first-party evidence that a
  harness search process can be made git-native.
- **Traceable.** "Evidence you can audit. The edit history records, per edit, the component, the
  hypothesis, the measured score and cost change and the verdict; the prompts the proposer, analyst and
  critic receive are plain files" (README, verbatim) — a per-edit lineage record, not just aggregate
  benchmark numbers.

**Rubric** (subject: harness, scored 2026-09-30, [README][rrsi-repo]): Shared: n/a (a single research harness's own
evolution loop, not a multi-agent shared store); Distributed: no data (the search runs against
benchmark harnesses; no multi-machine sync is documented); Reproducible: partial (the policy, proposer,
analyst and critic models are pinned by name in `rrsi.json`, and accepted edits are commits, but the
proposer's LLM-driven edit proposals are not seeded/deterministic run-to-run); Adaptable: yes ("prompts,
control flow, configuration, context management, tools, skills, memory and sub-agents may all be
modified" — an explicitly open edit space, with a `Domain` adapter per target agent); Versionable: yes
(git worktrees + branch fast-forward, as above); Traceable: yes (per-edit audit record, as above).

## ROFT: Retrospection-Only Fine-Tuning (added 2026-09-30)

[ROFT][roft-paper] ("Shockingly Simple Self-retrospection Improves Agentic Models Without RL," Light et
al., submitted 2026-09-28, **CC BY 4.0**) is a training-time method rather than a harness-search system:
an agent attempts a task, observes feedback, writes a retrospective explanation of what happened, and is
then fine-tuned by ordinary next-token prediction on those retrospectives only — no RL, no external
instruction signal. The authors report solve rates of "49.2% and 26.8% ... after 20 updates" on held-out
software-engineering benchmarks (self-reported, not independently reproduced) and that the method can
bootstrap learning even from a set of entirely-failed initial attempts. **No code repository URL is
given anywhere on the abstract page** (checked 2026-09-30); the HTML version (partly read) says selected training and evaluation code will be released
upon acceptance; no Hugging Face papers page exists and a GitHub search found none (2026-12-05). This matches the "results published, code not
yet released" pattern this corpus already tracks for [HarnessX][harnessx] and AIDE² above.

ROFT and RRSI both sit in the "evolve the loop around a frozen model" family this doc catalogs, but at
different layers: RRSI restructures the harness's prompts/tools/control-flow and versions the result in
git; ROFT changes the *model's weights* via fine-tuning on self-generated text and versions nothing —
there is no artifact analogous to RRSI's per-edit commit history. No corpus entry yet exists for
ModularRSI or Skill Self-Play (both named in this arc's backlog research); nothing is claimed about them
here.

**Rubric** (subject: harness, scored 2026-09-30, [arXiv abstract][roft-paper]): Shared: n/a (a single-agent training
method); Distributed: n/a (a training procedure, not a deployed system); Reproducible: no (no code,
weights, or seed information found — the paper reports results, not a rebuild path); Adaptable: no data
(the abstract does not describe extension points beyond the method itself); Versionable: no (fine-tuned
weights are not described as snapshotted, diffable, or rolled back); Traceable: no data (no audit-trail
or lineage mechanism is described for the retrospective explanations themselves).

## FineEnvs: Training a Small Model Across Agent Harnesses (added 2026-10-02)

[The multi-harness RL guide][fineenvs-space] is a Hugging Face Space (`sdk: docker`, canonical id
`FineEnvs/multi-harness-rl`; the `AdithyaSK/...` URL in earlier notes redirects here) published by the
same maintainer as [github.com/adithya-s-k/FineEnvs][fineenvs-repo], which its own README names as the
companion repo ("Source lives in FineEnvs under `content/articles/multi-harness-rl/`"). The GitHub repo
is **Apache-2.0** (confirmed via `gh api repos/adithya-s-k/FineEnvs`: 278 stars, 37 forks, created
2026-05-01, pushed 2026-10-02). The Space's own `LICENSE` file is separate and reads "Copyright (c) 2024
Thibaud Frere" under **CC BY 4.0** — inherited from the [research-article-template][template] scaffold
the article is built on; the README itself attributes "the source code and technical implementation" to
that template, so this CC BY 4.0 grant most plausibly covers the article's prose/template boilerplate,
not the Apache-2.0 training code in the companion repo. This split is stated here rather than resolved,
since neither page says explicitly which license governs FineEnvs' own added article text.

The Space card tags `openenv`, `harbor`, `grpo`, `trl`; the article chapters (`why-multi-harness.mdx`,
`training.mdx`), fetched directly, confirm each is load-bearing rather than decorative. On **OpenEnv**
(verbatim): "We built this on OpenEnv ..., around a capture proxy that sits between the harness and the
model. Every call the agent makes passes through the proxy, which records the prompt and completion
tokens as the model saw and produced them, with their log probabilities." On **Harbor** (verbatim): "the
Harbor integration serves Harbor's containerized tasks as OpenEnv environments, so the harness and the
sandbox become settings you choose per rollout." On the training recipe (verbatim): "Async GRPO
[@shao2024deepseekmath] in TRL for 1,000 steps," run across the harnesses **OpenCode, Claude Code, Codex
and Mini-SWE-Agent**, "each GRPO group of eight rollouts uses one of the four harnesses."

The reported experiment trained [LFM2.5-2.6B][lfm-model] on 1,000 SmolDataEnvs tasks, once in OpenCode
alone and once across the four harnesses, on "Two H100s per run on the Hugging Face cluster, and one
E2B sandbox per rollout." The headline result (verbatim, `conclusions.mdx`): "LFM2.5-2.6B went from
42.2% to 54.2% pass@1, with gains under all four harnesses," and the multi-harness model "used 31% fewer
tool calls on held-out tasks that both it and the base model solved, with savings under every harness,"
while the OpenCode-only run scored best only inside OpenCode (58% vs. 50% for multi-harness). The
authors' own hedge (verbatim): "These are small experiments on one task family, with one seed per setup
and unequal data and compute exposure. They support the gains over the base model, but do not establish
a general ranking of harness mixes." A separate verbatim reproducibility caveat: "The reported LFM runs
used Harbor for both policies and E2B sandboxes. The current tutorial uses Daytona and includes native
OpenCode as a separate comparison, so it is not an exact replay of those historical runs."

This is a different kind of harness-level intervention from RRSI, ROFT and AIDE² above: instead of
evolving the harness's own code or a model's weights, it trains one model to work across several
*unmodified* harnesses, using harness diversity itself — not a search or rewrite loop — as the training
signal.

**Rubric** (subject: harness, scored 2026-10-02, [article][fineenvs-space] + [repo][fineenvs-repo]): Shared: partial (the
Space's documented review mode lets allow-listed reviewers — the `REVIEWERS` list — comment on and
suggest edits to the article, one JSON thread file each, with only the owner able to accept or reject; a
defined but gated multi-writer flow; the companion repo's `CONTRIBUTING.md` also documents a PR flow
("open a PR adding a new numbered project folder"), which is rubric rule 6's cited contribution flow);
Distributed: partial ("Two H100s per run on the Hugging Face cluster" plus a per-rollout E2B/Daytona
sandbox, and `REPRODUCE.md` documents HF Jobs and Slurm instructions — multi-machine by design, though
the published Space itself runs as one Docker container); Reproducible: partial (models and the training
recipe are named and version-linked — LFM2.5-2.6B, Async GRPO in TRL — and a `REPRODUCE.md` exists, but
the authors state the current tutorial "is not an exact replay" of the reported runs, training draws on
async/stale weights, and each run used "one seed"); Adaptable: yes (harness, sandbox and trainer are each
a per-rollout setting, per the Harbor-integration quote above, and the guide itself demonstrates swapping
all three — E2B vs. Daytona sandboxes, OpenCode-only vs. four-harness training); Versionable: yes
(training code is in a git repo, and the derived dataset is published and versioned on the Hub as
[SmolDataEnvs-multiharness-sft][sft-dataset]); Traceable: yes (the capture proxy records "the prompt and
completion tokens as the model saw and produced them, with their log probabilities," and a published
`reward-group-audit.json` (linked in-text as `/data/reward-group-audit.json`, served by the running
Space) is reported, verbatim, to have "found no formula mismatches and no bonus on wrong answers").

### Papers the article cites (added 2026-10-06)

The Space's `app/src/content/bibliography.bib` (fetched raw, 2026-10-06) lists **35 entries** (20 of them
carrying an arXiv `eprint`); the article's six chapters (`basics.mdx`, `introduction.mdx`, `openenv.mdx`,
`why-multi-harness.mdx`, `training.mdx`, `conclusions.mdx`, all fetched raw) cite most of these by `@key`
in the running text. The load-bearing ones — the article's own sibling multi-harness-training literature
and the benchmarks/algorithms its method depends on — are, one line each on what the article uses each
for:

- [Zhang et al., "Stop Comparing LLM Agents Without Disclosing the Harness"][fe-zhang] (arXiv:2605.23950) — the
  harness-disclosure position paper `basics.mdx` opens with to define what a harness is.
- [He et al., "Agent Lightning v1.0"][fe-he] (arXiv:2608.17528) — cited for the training-engine-owns-the-loop
  vs. agent-owns-the-loop distinction, and for its own reported SWE-bench Verified gain (41.8%→56.4%).
- [Yu et al., "OpenForgeRL"][fe-yu] (arXiv:2607.21557) — the closest sibling work; `basics.mdx` calls it
  "the strongest multi-harness results published so far."
- [KwaiKAT Team, "KAT-Coder-V2.5 Technical Report"][fe-kwaikat] (arXiv:2607.05471) — `why-multi-harness.mdx`
  quotes it verbatim for the central claim that a model trained on one harness "learns not 'how to solve
  the task' but 'how to solve the task under that particular harness's interface conventions.'"
- [Peng et al., "Orchard"][fe-peng] (arXiv:2605.15040) — cited for measuring cross-harness skill transfer.
- [Poolside, "Laguna M.1/XS.2 Technical Report"][fe-poolside] (arXiv:2605.27605) — cited for training data
  that deliberately includes trajectories from external harnesses to encourage generalization.
- [Xu et al., "Polar"][fe-xu] (arXiv:2605.24220) — "Agentic RL on Any Harness at Scale"; its converter code is
  vendored into the article's own Harbor-to-OpenEnv bridge.
- [Shao et al., "DeepSeekMath" (GRPO)][fe-shao] (arXiv:2402.03300) — the training algorithm used ("Async GRPO
  ... in TRL for 1,000 steps," already quoted verbatim above in this doc's FineEnvs section).
- [Kwon et al., "Efficient Memory Management... (vLLM)"][fe-kwon] (arXiv:2309.06180) — the inference server
  used to serve rollouts.
- [Jiménez et al., "SWE-bench"][fe-jimenez] (arXiv:2310.06770) and [Merrill et al., "Terminal-Bench"][fe-merrill]
  (arXiv:2601.11868) — the two benchmark families Harbor's own integration is built against.
- [Deng et al., "SWE-Bench Pro"][fe-deng] (arXiv:2509.16941) — cited in `training.mdx` for a per-harness
  model score ("Claude Opus 4.5 scores 45.9% on SWE-bench Pro"), not as a Harbor-evaluated benchmark.
- Model technical reports cited for how each names/handles harnesses in its own benchmark reporting:
  [Kimi K2][fe-kimik2] (arXiv:2507.20534), [Kimi K3][fe-kimik3] (arXiv:2607.24653),
  [Qwen3-Coder-Next][fe-qwen] (arXiv:2603.00729) and [DeepSeek-V3.2][fe-deepseekv32] (arXiv:2512.02556).

**Already in the corpus:** `git grep` across `docs/` for all 20 arXiv IDs in the bibliography (the
cited-in-text subset above plus the remainder, including arXiv:2504.00698 / Cohere Command A, which is in
the bibliography but not confirmed cited in the six chapters' running text) found exactly one hit:
arXiv:2402.03300 (DeepSeekMath/GRPO) also appears in
[kv-cache-serving-landscape.md](../infrastructure/kv-cache-serving-landscape.md) (checked 2026-10-06). The
other 19 IDs are not cited elsewhere in this corpus — this is the first time any of them is named here.
Not rubric-scored: these are citations *within* an already-covered article, not new standalone systems,
and none bears on the open Context·Reproducible cell in
[agent-substrate-reference-architecture.md](../../sdlc-lcm/agent-substrate-reference-architecture.md).

## Agentic Meta-Reasoning: An Inference-Time Harness Controller (added 2026-10-02)

[arXiv 2609.38147][meta-reasoning], "Thinking Before Thinking: Scaling Agentic Inference Through
Meta-Reasoning" (Dahal, Bakhtin, Cohen, Chen, Wu, Fergus, Yih, Synnaeve, Salakhutdinov, Arora, Weston,
Goyal; submitted 2026-09-29), is a **paper-only** entry: no code repository or project page turned up on the abstract page, the
HTML version (partly read: the first 100,000 of about 180,000 characters; no link in title block, footnotes or
abstract), the Hugging Face papers page or a GitHub search (read 2026-12-05). The abstract page lists no
affiliation (checked 2026-10-02; its only metadata field beyond authors and abstract is
`Subjects: Artificial Intelligence (cs.AI)`, no `Comments:` field), but the HTML version prints "Meta
Superintelligence Labs" for all authors (read 2026-12-05).

Per the abstract (verbatim): it introduces "agentic meta-reasoning, an inference-time harness that makes
[control] choices an explicit and structured reasoning process. Workers carry out the task-level
computation, while a controller consolidates what the run has established, explores next options,
assesses what each option is worth under the remaining budget, and dispatches the chosen work with
context drawn from persistent memory. Between decisions the controller carries only a compact account of
the run rather than replaying its full history."

Reported results (verbatim, self-reported — no independent reproduction found): "On ProgramBench, which
tests long-horizon agentic capability through program reconstruction, meta-reasoning achieves 71.5% with
GPT-5.5 against 58.0% for Codex; with Opus 4.8 it achieves 67.2% against 65.5% for Claude Code. On the
other benchmarks, spanning abstract reasoning, multi-domain long-horizon reasoning, and proof generation,
it gains between 3.6 and 4.2 points over direct control, averaged across three frontier models." The
abstract hedges its own result: "its overhead can hurt at small budgets."

This bears on two subjects in the arc: it is a harness (an inference-time control loop evaluated against
"production coding agents and research harnesses," including Claude Code and Codex, as baselines), and
its "compact account of the run" plus "context drawn from persistent memory" is a context-management
design — a compaction/resumption strategy for long-running agent work. It does not join RRSI/ROFT's
"evolve the loop" family: the controller is a runtime component the paper describes running *within* an
agent session, not a search process that edits or retrains the harness itself.

**Rubric** (subject: harness, scored 2026-10-02, [arXiv abstract][meta-reasoning]; paper only, no code found on the abstract page, HTML (partly read), Hugging Face papers page or GitHub search, 2026-12-05. Shared and
Distributed are `n/a` because a single-session controller makes them meaningless (rubric rule 5);
properties that would need a shipped artifact are `no data`): Shared: n/a (a single-run controller directing workers within one session, not a
multi-agent shared store); Distributed: n/a (an inference-time technique over one model session; no
deployed multi-machine service is described); Reproducible: no data (no code, model/version pins, or seeds
are published); Adaptable: no data (no extension points are documented; paper only); Versionable: no data (no published artifact to version); Traceable: no data (the
abstract's "artifact-graph analysis" of run reuse gestures at lineage, but nothing on the abstract page
confirms it as an exposed, citable trace rather than an internal post-hoc analysis the authors ran for
the paper).

## MIRA: Meta-Reasoning for Long-Horizon Research Agents (added 2026-10-09)

[arXiv 2610.02525][mira] ("Learning What to Investigate Next: Meta-Reasoning for Long-Horizon Research
Agents," Samanta, Efroni, Sajda, Hassani, Goyal; submitted 2026-10-01) introduces **MIRA** — the abstract
spells this out as "Meta-reasoning for Iterative Research Agents" — a hierarchical research-agent
architecture that separates an outer-loop meta-reasoner, which decides what to investigate next, from an
inner-loop executor that carries out the chosen investigation. The abstract reports gains "in theorem
proving and open-ended neural-architecture research" without policy training for the base version, and
separately describes training a generative critic to forecast remaining return at decision boundaries,
which initializes **MIRA-AC**, an actor-critic that learns meta-reasoning decisions "across four
autoresearch environments" (the four are not named in the abstract). The abstract gives no numeric
results — no percentages, scores, or named benchmarks — for either domain, and states no author
affiliation on the abstract page (checked 2026-10-09); the HTML version (partly read) prints Meta AI,
Columbia University and Tel Aviv University (read 2026-12-05).

**No code repository or project page was found.** The abstract page carries no `Comments:` field and no
code link (checked 2026-10-09), and neither the HTML version (partly read) nor GitHub nor Hugging Face
(no papers page) showed one (2026-12-05); a GitHub repository search for "MIRA meta-reasoning research agents"
returned zero matches, and the only GitHub hits for "MIRA-AC meta-reasoning" are third-party
paper-tracking and digest repos (e.g. a skill summary, a literature-vault entry, a daily AI-news digest),
not an author-published implementation. This matches the "results published, code not yet released"
pattern this doc already tracks for HarnessX, AIDE², ROFT and Sharpening Tax above.

Compared with this doc's [Agentic Meta-Reasoning entry](#agentic-meta-reasoning-an-inference-time-harness-controller-added-2026-10-02)
(arXiv 2609.38147, above): both split a decision-making controller from task-executing workers, and both
carry forward a compressed account of the run rather than replaying full history — MIRA via "partial
states" scored at decision boundaries, the other paper via a "compact account of the run." They differ in
scope and training: MIRA is scoped to long-horizon *research* tasks specifically (theorem proving,
neural-architecture search) and its controller decides what to investigate next, whereas the other paper's
controller is a general inference-time harness evaluated against production coding agents and research
harnesses; MIRA also adds a trained actor-critic variant (MIRA-AC), where the other paper's controller is
described as purely inference-time. Neither paper publishes code.

Not rubric-scored: a research-agent meta-reasoning controller is subject harness or long-running, not
context, so per this arc's gap-driven policy it cannot close the open context·Reproducible cell in
[agent-substrate-reference-architecture.md](../../sdlc-lcm/agent-substrate-reference-architecture.md) —
and the paper gives no reproducibility evidence (no code, model pins, or seeds) to score regardless.

## ActiveSaddler: Automated Curriculum Learning for Harness Optimization (added 2026-10-06)

[ActiveSaddler][activesaddler] ("ActiveSaddler: Automated Curriculum Learning for Agent Harness
Optimization," Park, Kim, Zhang, Han, Gao, Park, Yao, Fu, Nallipogu, Lin, Rühle; arXiv 2610.00906,
submitted 2026-10-01; project page [autosaddler-projectpage.github.io/activesaddler][activesaddler-page])
targets the training-scenario side of harness optimization rather than the harness-edit side RRSI and
AIDE² cover. Per the abstract (verbatim): "existing methods primarily optimize how the harness is updated
while largely fixing which training scenarios generate the feedback that drives those updates... we
formulate this missing dimension of harness optimization as an automated curriculum learning problem."
ActiveSaddler "models the evolving curriculum as a non-stationary bandit with dynamically instantiated
optimization targets," abstracting recurring failures into reusable "failure-pattern arms" and balancing
revisiting known weaknesses against exploring new ones as the harness itself changes under optimization.

Reported result (verbatim, self-reported, no independent reproduction found): "Experiments on GAIA2 and
Terminal-Bench 2.0 show that ActiveSaddler consistently discovers stronger harnesses, improving test
Pass@1 by 4.4 and 7.5 percentage points over the same harness optimizer using a scenario order fixed
before optimization, respectively." The comparison is against "the same harness optimizer" with a fixed
curriculum — i.e., the reported gain is attributable to the curriculum layer alone, holding the
underlying optimizer constant. The project page links a real code repository,
[microsoft/AutoSaddler][autosaddler-repo] (branch `feat/activesaddler`) — confirmed via `gh api`
(2026-10-06): **MIT license**, 237 stars, 18 forks, created 2026-05-11, pushed 2026-10-04. This is
code-available, unlike AIDE² and ROFT above.

This sits alongside RRSI, ROFT and AIDE² in the "evolve the loop around a frozen model" family, but at a
different layer again: RRSI edits the harness's prompts/tools/control-flow, ROFT fine-tunes weights on
self-generated retrospectives, and ActiveSaddler instead adapts *which training scenarios* drive whichever
harness-optimization loop sits underneath it — a curriculum wrapper, not a competing harness-edit method.
Not rubric-scored here: per the arc's gap-driven policy, this doesn't touch the open Context·Reproducible
cell in
[agent-substrate-reference-architecture.md](../../sdlc-lcm/agent-substrate-reference-architecture.md), and
Harness already has scored rows elsewhere in the corpus.

## Sharpening Tax: A Caution on Post-Training for Agentic Coverage (added 2026-10-06)

[Sharpening Tax in Post-Training][sharpening-tax] (Oh, Zeng, Qi, Zhmoginov, Lei, He, Phan, Kang,
Mirhoseini, Li; arXiv 2610.01509, submitted 2026-10-01) is not a harness-optimization method but a
caution relevant to the same "where should capability live" question RRSI and ROFT raise from the
harness/training-time sides respectively. Full abstract (verbatim): "An emerging hypothesis about
reinforcement learning (RL) post-training of large language models (LLMs) is that it merely sharpens
existing behaviors of a base model, improving single-shot accuracy at the cost of solution coverage.
Although this trade-off has been observed in math and coding tasks, it need not extend to agentic tasks,
where multi-turn tool use and interaction may require capabilities newly acquired during post-training.
Our surprising finding is that pre-trained LLMs, equipped with a light inference harness, can serve as
capable agents. Despite far lower accuracy (pass@1), they often surpass their post-trained counterparts in
solution coverage (pass@K) given a sufficient test-time budget. We further analyze the underlying
mechanism and show that post-training pushes tasks toward two extremes, always solved or never solved, and
thereby improves sampling efficiency and consistency at the cost of solution coverage. To measure this
cost, we propose Sharpening Tax, a diagnostic metric that quantifies the loss in test-time scalability
after post-training. Across 14 base/post-trained model pairs from four families and three agentic
benchmarks (42 cases in total), the tax is prevalent in most settings, can be estimated from a few
rollouts, and correlates well with other metrics. Finally, we present posterior-tempered group sampling
(PTGS), a simple plug-and-play Bayesian sampler that adapts the sampling temperature per prompt to its
estimated difficulty. Applied during RL training in two agentic environments, PTGS pays a smaller tax than
the fixed-temperature baseline, solving more tasks under repeated sampling while also improving
single-shot accuracy." No code repository or project page was found on the abstract page (checked
2026-10-06), matching the "results published, code not yet released" pattern this corpus already tracks
for HarnessX, AIDE² and ROFT above. **Update (2026-11-12): no longer accurate.** A repo now exists —
[changdaeoh/sharpening-tax][sharpening-tax-repo] ("Official codebase for the paper \"Sharpening Tax in
Post-Training\""), created 2026-09-30, 35★/3 forks as of this check, licensed CC BY-NC 4.0 per its
`LICENSE` file, with a project page at [changdaeoh.github.io/sharpening-tax][sharpening-tax-page].

Why this belongs in this doc rather than being a harness-search entry of its own: Sharpening Tax is
first-party evidence that *RL* post-training can cost agentic solution coverage even while raising
single-shot accuracy — relevant context for reading any "we fine-tuned/post-trained the model and it got
better" claim in this family. ROFT (above) is explicitly RL-free ("no RL, no external instruction
signal"), so whether ROFT's retrospection-based SFT pays the same tax is **not tested by this paper** and
is not claimed here. The two papers' mitigations also sit at different layers, not a harness-vs-model
substitution: PTGS is itself "applied during RL training" (a training-time sampler, per the abstract),
while the base finding — a frozen, non-post-trained model plus "a light inference harness" can match or
beat its post-trained counterpart given enough test-time budget — is the inference-side comparison point
worth reading alongside RRSI/ROFT's harness-time and training-time interventions. Not rubric-scored: this
is a diagnostic finding and a training-time sampling technique, not a shipped harness or memory/context
system, and it does not touch the open Context·Reproducible cell in
[agent-substrate-reference-architecture.md](../../sdlc-lcm/agent-substrate-reference-architecture.md).

## Harness² — Recursive Agent Harnessing Without Verifiers (added 2026-11-12)

[Harness²: Recursive Agent Harnessing for an Open World][harness2] (Xu, Chen, CuiZhu, Dalvi Mishra, Ming,
Yu, Han, Lee, Pfister; arXiv 2610.14224, submitted 2026-10-09) tackles the same "evolve the harness, not
just the model" problem as AIDE²/RRSI above, but for open-world deployment, where test tasks are unseen
at design time and no ground-truth verifier exists. It recurses at two levels: task-level recursion
refines a single task's harness through a verifier-free "Propose-Probe-Compose" step, and
harnessing-level recursion distills experience from those edits into a continual-improvement harness for
future tasks. Across three professional benchmarks (WorkBuddy-Bench, JobBench, LAB) the authors report a
single task-level step improving GLM-5 and Gemini 3.5 Flash over their base harnesses by up to 11.5
(WorkBuddy-Bench), 4.5 (JobBench) and 11.8 points (LAB), with further gains as the per-task recursion budget grows. Code is released
at [google-research/harness2][harness2-repo] (Apache-2.0 per the repo's own license badge; `gh api` shows
23,469★/2,355 forks as of 2026-11-12 — a striking count one month after the repo's 2026-10-06 creation,
flagged here rather than taken at face value; not a fork, and the README matches the paper). Not
rubric-scored: a paper-plus-code entry alongside the other verifier-free harness methods above, not yet
independently assessed against the agent substrate axes.

## RSI-Dojo — Teaching Agents to Automate LLM Post-Training (added 2026-11-12)

[Training LLM Agents to Automate LLM Post-Training with RSI-Dojo][rsi-dojo] (Gao, Yu, Yin, Shi, Cai, He,
Lyu; arXiv 2611.03698, submitted 2026-10-29) moves RSI one layer up from the harness-edit methods above:
instead of an agent editing its own harness, RSI-Dojo teaches an agent to perform LLM *post-training*
itself. The authors built RSI-Craft, a pipeline that mines research papers into 281 seed executable
post-training environments, then fine-tune Qwen3.5-9B and Qwen3.6-35B-A3B on frontier-model trajectories
filtered by rubric and outcome. The resulting models gain 8.74 and 16.87 points respectively on the
authors' own PostTrainBench, with the 35B-A3B variant (29.95 PostTrainBench, 53.29 PostTrainBench-Lite)
reported as comparable to the frontier models GLM-5.2 and GPT-5.5. The abstract page lists no code
repository or project page (checked 2026-11-12), but the paper's HTML version links the [RSI-Dojo
repository][rsi-dojo-repo], a [dataset][rsi-dojo-data] and a project page. The repository has no LICENSE file, so no
reuse rights are stated. Authors' affiliations per the paper: CUHK, ByteDance, Tsinghua University and
Shanghai Jiao Tong University (read 2026-12-05). Not rubric-scored: a training-time RSI method, not a
shipped harness.

## InfraRSI — Recursive Self-Improvement for Training Infrastructure (added 2026-11-12)

[InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure][infrarsi] (InfraRSI Team,
Tian, Mei, Yuan, Xu, Li, Dai, Han, Chen, Wang, Wang; arXiv 2611.11558, submitted 2026-11-08) applies the
same "recursive self-improvement" framing to a different substrate again: distributed LLM training
infrastructure rather than an inference-time agent harness. A five-stage agentic workflow locks a fixed
task contract to curb reward hacking, profiles baseline performance, co-optimizes launch settings and
code patches, and logs results to a cross-hardware experience bank; the authors describe it as "a
two-level Recursive Self-Improvement loop" that works by "revising priors online within runs and
distilling experience across clusters." Across four single/multi-node dense and MoE workloads they report up to a 2.75x speedup and
raising mean Model FLOPs Utilization from 17.4% to 30.0%. Code is at
[TokenRhythm/InfraRSI][infrarsi-repo] (`gh api` shows no license file, 40★/1 fork, created 2026-11-08).
Not rubric-scored: infra-optimization RSI rather than an agent-task harness, but the same "where does
self-improvement happen" question this doc otherwise tracks.

## Self-HPO — Alternating Harness and Policy Optimization (added 2026-11-12)

[Self-Evolving Coding Agents via Harness-Policy Optimization][self-hpo] (Wei, Yao, Peng, Wang, Wu, Cheng,
Meng, Gao; arXiv 2610.22791, submitted 2026-10-16) alternates two steps rather than optimizing harness or
policy alone: an H-step where the current policy proposes harness revisions from its own failures, and a
P-step where RL updates the policy under the selected harness, with unsolved tasks feeding the next
H-step. Across three coding benchmarks the authors report raising Qwen3.5-35B-A3B's average resolve rate
from 57.8% to 64.8% over harness-only and policy-only baselines, with gains extending out-of-distribution
and a further boost when a stronger external model proposes the harness. Code and checkpoints are
released at [MSR-Orchard/Self-HPO][self-hpo-repo] (confirmed by the repo's own arXiv:2610.22791 badge;
MIT, 65★/4 forks, created 2026-10-10) and [huggingface.co/self-hpo][self-hpo-hf]. Not rubric-scored: a
second harness-plus-policy co-optimization method alongside AIDE²/RRSI above.

## GUARD — Regret-Guided Harness Updates Without a Grader (added 2026-11-27)

[GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance][guard] (Zhang, Kang, Ming, Chen, Yu,
Zhuang, Lee; arXiv 2611.23476, submitted 2026-11-17, cs.AI) targets the failure the abstract names for
self-editing harnesses without an external grader: a reflection or scalar score mixes up what an edit
newly broke with what is still unsolved, so edits cause local regressions, skill forgetting and memory
bloat. GUARD (Grader-free Unsupervised Environment Design with Adaptive Rule Distillation) splits each task
into pre-execution self-checks, grades trajectories against them each round, pins rules already mastered,
and steers the next edit toward newly broken behaviour (the paper's "directional regret"). It selects among
parallel candidate edits by a critic-free group-relative fitness, and a "Soft-HURT" gate promotes an edit
only when its gains outweigh its regressions. Per the abstract, that gate guarantees non-regression on its
own gated buffer, not on unseen tasks. At test time one frozen harness runs in a single pass, and the
authors report that it improves performance on benchmarks for memory, skill evolution, continual task
streams and domain reasoning, without forgetting or memory pollution, while cutting deployment tokens
(abstract, author-reported; no figures quoted here because the abstract gives none and the tables were not
reproduced). Our reading, not the paper's: like [Harness²](#harness²--recursive-agent-harnessing-without-verifiers-added-2026-11-12),
GUARD drops the ground-truth verifier, so how it keeps a wrong self-check from being locked in is the
part to read in the full text; this note did not check it. No code link was found on the abstract
page or in the HTML version (partly read; searched for "github", "code", "release" and "artifact", 2026-11-27); a
Hugging Face papers page does not exist and a GitHub search found none (2026-12-05). Not
rubric-scored; not in the [harness search results](#harness-search-results) table, since the abstract reports no comparable numbers.

## Self-Improvement Memory — Continuing Harness Optimization Across Models and Benchmarks (added 2026-11-27)

[Self-Improvement Memory Enables Continual Recursive Self-Improvement][sim] (Yu, Xia, Pan, Tang, Liu, Yu,
Jiang, Chen, Xue, Yu; arXiv 2611.18856, submitted 2026-11-13, cs.LG) asks what happens when the policy
model or the benchmark changes partway through harness optimization, so the optimizer must decide which
parts of an evolved harness to keep. The authors call this setting Continual Recursive Self-Improvement
(CRSI), defined as cross-dataset continuation with the policy fixed and cross-model continuation with the
benchmark and split fixed. Their Self-Improvement Memory (SIM) is kept for the harness optimizer, not for
the task-solving agent: it groups edits by the recurring harness problem they address and records each
edit's rationale, predicted and observed outcome and evaluation context, and new attempts extend that
history. Author-reported results (abstract; HTML for the counts): across four domains SIM ends higher than
harness-only and root-cause-only continuation; across ten independent coding source runs, paired SIM
continuations improve final scores by 2.36 points on average over harness-only continuation (p=0.003; 9 of
10 runs improve per the HTML introduction). The paper's own limitations note says repeated runs cover coding only, the other domains
having one run per condition, and that the settings need compatible harness interfaces. So read the four-domain claim as
weaker than the coding one. The memory idea complements, rather than replaces, the cross-task
lesson distillation in Harness² above; whether the two combine is our speculation, not tested in either paper. No code link found (same search as for GUARD, 2026-11-27; Hugging Face papers page and GitHub search added 2026-12-05).
Not rubric-scored; kept out of the harness search results table, because its numbers are paired
differences between continuation strategies, not scores comparable with the other rows.

## PrimeScientist — Allocating Effort Across Research Attempts (added 2026-12-03)

[arXiv 2609.17846][primescientist] ("PrimeScientist: Strategic Allocation of Research Effort in Autonomous
Research," Yu, Bai, Sun, Miao, Anand, Luo, Zhou, Wang; v1 2026-09-15) starts from the point that research
agents can propose more directions than a budget allows, and each attempt consumes resources. It treats
"how much effort to put where" as a sequential decision problem in which the remaining budget steers the
policy. The method keeps an executable plan tree holding competing plans and their outcomes across attempts,
and an adaptive Monte Carlo tree search (MCTS) policy balances exploration and exploitation using experimental
feedback plus remaining resources. Author-reported (abstract, read 2026-12-03): across 12 AI research tasks
it improves average reward by 10.3% with 50.6% fewer attempts than AutoResearch under the same budget;
evaluation also spans systems and code optimization and machine-learning-engineering tasks.

Where it sits: like [MIRA](#mira-meta-reasoning-for-long-horizon-research-agents-added-2026-10-09), a
controller above the research loop, but its lever is resource allocation (tree search over attempts under
a budget) rather than choosing the next investigation. Code and data: [Henri-XYu02/PrimeScientist][primescientist-repo],
MIT, 4 stars, last push 2026-09-17 (`gh api` 2026-12-03); the abstract page's comment field links the same
code. Not independently reproduced.

## Self-Organizing Agent Teams — Learned Team Strategies (added 2026-12-03)

[arXiv 2609.22682][sat] ("Self-Organizing Agent Teams Learn to Reason Together," Pappu, Suzgun, Kwon,
Bianchi, El, Kochenderfer, Cao, Zou; v1 2026-09-19) keeps a team of agents fixed and learns, from prior
collaborations, reusable strategies for roles, conversation phases, participation and information flow
(Self-Organizing Agent Teams, SAT). What improves is the team's organization, not the weights or code of any
member, which is a different rung from the harness and agent-code rows above. Author-reported (abstract,
read 2026-12-03): strategies learned from 15 mathematics and 25 graduate-level knowledge problems transfer
unchanged to unseen benchmarks; across five mathematics and physics benchmarks teams average 66.7% accuracy
against 48.8% for their strongest member, 58.7% for compute-matched inference by that member and 59.0% for a
perfect router over independent answers. Across eight benchmarks, improvement over the strongest member
correlates with "demonstrability" (whether a team can tell correct reasoning from incorrect), Spearman
ρ=0.90, p=0.005. No code link: the abstract page's Comments field reads only "Preprint" and the PDF text has no
repository link (checked 2026-12-03); the HTML version (partly read), Hugging Face papers page and a GitHub
search showed none either (2026-12-05).

## Behavioral Self-Rewarding — The Policy Grades Its Own Debugging (added 2026-12-03)

[arXiv 2610.12598][bsr] ("Beyond Binary Verifiable Rewards: Behavioral Self-Rewarding for SWE Agents," v1
2026-10-08; Pennsylvania State University, AG2AI and Microsoft Research per the PDF title block) starts from
the point that a pass/fail test reward cannot tell a well-debugged trajectory from a lucky one. In Behavioral
Self-Rewarding (BSR) the policy itself compares the observable debugging behavior of trajectories for the
same task that share the same test outcome; the pairwise preferences become bounded auxiliary rewards that
add contrast without changing the pass/fail ordering, with no separate reward model and no extra environment
interactions. Author-reported (PDF Table 1, read 2026-12-03): Qwen3-14B on SWE-bench Verified rises from
32.1% to 34.7% average accuracy at a 400-step budget (31.0% to 33.2% at 270 steps), Qwen3-32B from 34.4% to
35.5% (270 steps), and SWE-bench-Live Lite from 6.33% to 8.11% (14B, 400 steps). The gains are small and some standard
deviations overlap. The PDF's code button links [yiranwu0/behavioral-self-rewarding][bsr-gh] (Apache-2.0 per its
LICENSE; 0 stars, last push 2026-10-15, read 2026-12-03). Like ROFT and Sharpening Tax above, this acts on
weights through post-training, not on the harness.

## RSI-Anything — World Models Choose Actions and Training Data (added 2026-12-03)

[arXiv 2610.13912][rsi-anything] ("RSI-Anything: Unlocking Recursive Self-Improvement with World Models," v1
2026-10-09) is a domain-general self-improvement loop built on JEPA-Anything. A predictive world model guides
which action to take and which data to learn from, and an updated policy and world-model pair is kept only if
it passes compatibility checks. Author-reported: code-repair success rises from 26.3% to 31.2%, laboratory
planning scores from 21.80% to 46.01% across five policy versions, and reaction optimisation reaches a 96.15%
yield against 82.16% for Bayesian optimisation. Code: [Gen-Verse/RSI-Anything][rsi-anything-gh] (Apache-2.0
per its LICENSE; 1,227 stars, last push 2026-10-13, read 2026-12-03). What improves between rounds is the
policy and its world model, not the harness. For the generative and predictive world models themselves
(Atlas, Genie, Cosmos, V-JEPA 2-AC), see [world-models-landscape.md](../agents/world-models-landscape.md).

## 801-30B — "No Second Run": RSI at pre-training scale (added 2026-12-04)

[arXiv 2611.10719][801] ("No Second Run: Does RSI Stop at Frontier Pre-training?", Cai and 58 other authors,
v1 2026-11-07) asks whether recursive self-improvement reaches a single frontier pre-training run. The authors
claim to be the first to apply it there, and argue it "does not stop at frontier pre-training, but it changes
form": a run cannot be repeated to close an end-to-end loop, so they split it into smaller loops, each
repairing a step the full run breaks (read 2026-12-04, abstract page). The artifact is 801-30B-A3B-Base, a
30B-total, 3B-active mixture-of-experts model trained from scratch on 11.8T tokens over three months, with a
light 6B-token SFT and no RL used only to probe post-training headroom. Author-reported: it beats Qwen3-30B-A3B
and Nemotron-3.5-Lightning-30B-A3B as a base model, trailing only the larger Qwen3.5-35B-A3B, and with SFT alone posts the highest average on four
agentic benchmarks against fully post-trained models including Qwen3.6-35B-A3B. Code and data:
[GAIR-NLP/801-30B][801-gh] (Apache-2.0 per `gh api`, 100 stars, last push 2026-11-04, read 2026-12-04); the
model weights were not checked. The loop here repairs a training run, not an agent harness, and the
agentic scores are the authors' own with a lighter post-training budget on their side, so they say little about
harness-level self-improvement (our reading). Not rubric-scored.

## Exo, BoxBox, RoboArchitect — Editing the Harness During or Around the Run (added 2026-12-04)

Three more papers on where the harness gets rewritten; all figures author-reported from the abstract pages (read 2026-12-04).

- [Exo][exo] (Krentsel, Ratnasamy, Stoica, Casado, Goyal; arXiv 2611.00463, 2026-10-30) folds the optimisation loop into task execution: agents revise their own harness and strategies at runtime, behind a minimal protected layer (append-only history, versioned artifact store, credential store, sandbox API and an independent guardian that decides when a replacement executor goes live, per the HTML version). Reported: model cost down 12-53% against Codex and Pi on an open-world game with similar completion, and a 35-61% held-out cost reduction on AppWorld and SREGym (abstract). The HTML says Exo was released as open source but gives no repository URL, so no code is cited here.
- [BoxBox and PerfRace][boxbox] (Tan et al.; arXiv 2611.09218, v1 2026-11-06, v3 2026-11-14) lets an agent trigger harness revisions mid-task through kernel-managed hot reloading that keeps execution context, and adds PerfRace, a benchmark of long-running performance optimisation on software projects. Reported: Speedup@4h of 1.70x against 1.54x for the strongest baseline under matched budgets. A project page exists ([aka.ms/boxbox](http://aka.ms/boxbox), listed as the project page in the HTML version; not fetched); no repository link for BoxBox or the benchmark was found in the part of the HTML read.
- [RoboArchitect][roboarchitect] (Wu, Huang, Ho, Doshi, Zhu, Yeung-Levy; arXiv 2610.42141, cs.RO, 2026-10-30) has a coding model read a robot's rollouts and revise the harness around a frozen policy, with no weight updates. Reported: average success 9.7% to 43.3% on unseen scenes and 12.7% to 40.2% on unseen tasks, and an evolved harness often beating a fine-tuned version of the policy. Robotics domain, so listed for the harness-search pattern only; the abstract page lists no code link, but the Hugging Face papers page links the [RoboArchitect repository][roboarchitect-repo] (no LICENSE file, so no reuse rights are stated; its README links the paper) and the project site [roboarchitect-ai.github.io](https://roboarchitect-ai.github.io/) (read 2026-12-05).

Not rubric-scored: Exo and BoxBox edit the harness during a run, whereas RRSI and Harness² above optimise it between runs.

## RSI-Exam, RSI-Compass, SearchEvo — Measuring Whether Self-Improvement Holds Up (added 2026-12-15)

Two benchmarks and one method, all from December 2026. Figures are author-reported, from the abstract and
HTML versions; licences and stars via `gh api` (read 2026-12-15).

- [RSI-Exam 1.0][rsi-exam] (Ye et al.; arXiv 2612.12838, v1 2026-12-08) gives an agent a working method
  and up to 12 hours to improve it against visible inputs; a separate verifier then runs the result once
  on hidden ones. It has 80 tasks in six domains, 35 public and 45 private, on a scale where the starter
  scores 0 and a measured reference solution 60. The best of 19 model-harness systems, GPT-6.2 Astra with
  Codex, averages 48.7. Every system scored lower on the hidden inputs than on the visible ones, by
  8.1% to 20.4%, the three Claude models losing least. [Code][rsi-exam-gh]: MIT, 273 stars.
- [RSI-Compass][rsi-compass] (Gu et al.; arXiv 2612.18769, v1 2026-12-11) tests whether gains carry over
  to related tasks. Across six research systems no single one led everywhere. Letting a mid-tier agent
  evolve its skills or harness between runs often lifted it past stronger static systems, but aggressive
  updates backfired when the target model grew, and harness gains shrank in other environments. The
  authors leave three things open: the step that would show recursive improvement over several rounds,
  compute-matched controls without evolution, and stronger starting models. So v0.1 supports
  "self-improvement helps", not "it compounds" (our reading). [Code][rsi-compass-gh]: Apache-2.0, 24 stars.
- [SearchEvo][searchevo] (Liu et al.; arXiv 2612.15230, v1 2026-12-09) evolves a web-search agent's
  harness around a frozen model. Sandbox, uncached retrieval and judge stay locked, so the loop cannot
  improve its score by changing the test; it edits one layer at a time, on practice tasks only. Results
  are in [§ Harness search results](#harness-search-results).

Our reading: RSI-Exam puts a number on why a gain on visible inputs is not yet an improvement, and the
locked layers in SearchEvo are one way to keep the loop honest. Not rubric-scored.

## Meta-levels: what is being optimized (added 2026-11-27)

The per-method sections here and in [moss-self-evolving-agent-analysis.md][moss] sit at the top of a
ladder. Each rung below optimizes something one level further out, up to methods whose optimizer is itself a
target (our framing; the Weco authors call AIDE² "Level 1" RSI, see [§ Stated Limitations](#stated-limitations-the-authors-own-hedges-blog-verbatim)). This table adds the well-known earlier landmarks so the
newer entries have a lineage; it does not restate method detail. Each paper was read on its arXiv
abstract page (AlphaEvolve's is a white paper) on 2026-11-27; results are the authors' own, on their
own benchmarks, and not comparable across rows.

| What is optimized | Landmark (year) | Idea in one line | Authors' own reported result |
|---|---|---|---|
| Weights, via the starting point | [MAML][maml] (Finn, Abbeel, Levine, 2017) | Train the initial parameters so a few gradient steps on a new task generalize | State of the art on two few-shot image-classification benchmarks |
| The optimizer algorithm itself | [Learning to learn by gradient descent by gradient descent][l2l] (Andrychowicz et al., 2016) | Cast optimizer design as a learning problem; an LSTM is the update rule | Learned optimizers beat generic hand-designed ones on their training tasks and generalized to similar tasks |
| Prompts, by LLM-as-optimizer | [OPRO][opro] (Yang et al., 2023; ICLR 2024) | Show the LLM past candidates with scores and let it propose the next | Prompts up to 8% above human-designed on GSM8K and up to 50% on Big-Bench Hard |
| Prompts, with a self-referential mutator | [Promptbreeder][promptbreeder] (Fernando et al., 2023) | Evolve task-prompts and also the mutation-prompts that change them | Beat Chain-of-Thought and Plan-and-Solve prompting on arithmetic and commonsense benchmarks |
| Text variables in a compound system | [TextGrad][textgrad] (Yuksekgonul et al., 2024) | Pass LLM-written textual feedback backward through a computation graph | GPT-4o zero-shot GPQA accuracy 51% to 55%; 20% relative gain on LeetCode-Hard solutions |
| Declared LM pipelines | [DSPy][dspy-paper] (Khattab et al., 2023) | A compiler tunes prompts and demonstrations of declared modules against a metric | Compiled pipelines beat standard few-shot prompting, generally by over 25% (GPT-3.5) and 65% (llama2-13b-chat) |
| Programs by evolutionary search | [AlphaEvolve][alphaevolve] (Novikov et al., 2025; its abstract cites Romera-Paredes et al. 2023 as prior automated discovery work) | LLMs edit code, evaluators score it, an evolutionary loop keeps the best | A 4x4 complex-matrix multiply in 48 scalar multiplications, which the authors call the first improvement over Strassen in 56 years in that setting |
| Agent workflows as code | [AFlow][aflow] (Zhang et al., 2024) | Monte Carlo tree search over code-represented workflows | 5.7% average gain over baselines on six benchmarks; smaller models beat GPT-4o on specific tasks at 4.55% of the cost |
| Whole agent design | [ADAS, Meta Agent Search][adas] (Hu, Lu, Clune, 2024) | A meta agent programs new agents into an archive of discoveries | Discovered agents beat hand-designed ones and kept their edge when transferred across domains and models |
| Scaffolding program, recursively | [STOP][stop] (Zelikman et al., 2023) | A seed "improver" program improves itself by querying an LM | Improved improver beats its seed on a small set of tasks; the authors say it is not full recursive self-improvement, since the LM is unchanged |
| The agent's own code, self-referential | [Gödel Agent][godel-agent] (Yin et al., ACL 2025) | The agent rewrites its own logic, guided only by a high-level objective | Beat manually crafted agents on math reasoning and agent tasks |
| The agent's own code, open-ended | [Darwin Gödel Machine][dgm] (Zhang et al., 2025) | Keep an archive of agents; sample one, let a model write a variant, validate on benchmarks | SWE-bench 20.0% to 50.0%, Polyglot 14.2% to 30.7%; run with sandboxing and human oversight |

**Reading it.**

- **Where the entries in this doc fall.** AIDE² and MOSS (and, in the table, Gödel Agent and the Darwin Gödel Machine) rewrite the agent's own source.
  RRSI, Harness² and the other harness-search rows below search the harness around a fixed model;
  Self-HPO alternates harness and policy updates. ROFT and FineEnvs act on weights. Most rows improve a
  target with a fixed optimizer (MAML; OPRO, TextGrad and DSPy on prompts and programs; AlphaEvolve, AFlow
  and ADAS on code and agent designs); learned optimizers learn the update rule itself; the self-referential rows (Promptbreeder, STOP, Gödel Agent, DGM) make the optimizer a target too.
- **Not duplicated here.** DSPy and GEPA, the practical prompt and program optimizers, are listed in
  [agent-frameworks-infrastructure-landscape.md § 2](../frameworks/agent-frameworks-infrastructure-landscape.md#2-llm-orchestration--routing);
  skill-level evolution is in [agent-skill-evolution-research-landscape.md][skill-evolution].
- **Safety.** STOP's abstract reports an evaluation of how often generated code bypasses its sandbox,
  and the DGM abstract states its safety precautions; neither result is reproduced here.
- **Kept out (well-known filter).** The long tail of follow-ups to each row, and survey papers; the
  rows above are the widely cited originals. The prior work AlphaEvolve's abstract cites (Romera-Paredes et al.
  2023) has no row; its own paper was not read for this note.

## Harness search results

As of 2026-11-18 (SearchEvo added 2026-12-15), one home for the harness-search comparison. The entries in
[agent-frameworks-infrastructure-landscape.md](../frameworks/agent-frameworks-infrastructure-landscape.md)
and [agentic-engineering-disciplines-landscape.md](../../sdlc-lcm/agentic-engineering-disciplines-landscape.md)
point here; the per-method sections above (AIDE², RRSI, Self-HPO, Harness²) hold the detail and are not
repeated in the table. Numbers are each paper's or blog's own, on different benchmarks and models, so the
rows are **not comparable with each other**; read each row against its own baseline.

| Method | What is searched | Held fixed | Reported result (self-reported) | Code |
|---|---|---|---|---|
| AIDE² (Weco, blog 2026-07-14, arXiv 2609.26457) | The research agent's own source, rewritten by an outer agent over 100 iterations | Selection rule: the outer loop keeps a rewrite only if it beats the previous best, on a held-out private score (per the [blog][blog]) | MLE-Bench Lite, paired by task vs AIDE0, mean of 3 seeds: +0.053 (AIDE47), +0.042 (AIDE85) (blog) | None found |
| RRSI (repo under the google-research GitHub org, arXiv 2609.24972) | Harness around a frozen policy model; candidates in git worktrees | Policy model, per repo config ([`rrsi.json`][rrsi-config]); git-worktree design per the repo README | See [RRSI](#rrsi-regularized-recursive-self-improvement-of-agent-harnesses-added-2026-09-30) | Apache-2.0 repo |
| Harness² (repo under the google-research GitHub org, arXiv 2610.14224) | Per-task harness via a verifier-free Propose-Probe-Compose step, plus a cross-task distilled harness | Not stated on the abstract page; our reading: the base model of each run | A single task-level step improves GLM-5 and Gemini 3.5 Flash over their base harnesses, by up to 11.5 (WorkBuddy-Bench), 4.5 (JobBench) and 11.8 points (LAB); the abstract page does not assign figures to models | Apache-2.0 repo |
| Self-HPO (arXiv 2610.22791) | Alternates harness revision (H-step) and RL on the policy (P-step) | Base policy Qwen3.5-35B-A3B (abstract); a stronger external proposer is a separate variant | Average resolve rate 57.8% to 64.8% over three coding benchmarks | MIT repo |
| HarnessFlow (arXiv 2611.06254, submitted 2026-11-04) | Whole executable harness; MCTS over a refinement tree, a coding agent proposes each edit | Executor model GPT-5.4-mini at medium reasoning effort (§4.1), 15 refinement attempts per search (§4.1, App. C.4) | Mean over six benchmarks 69.48 vs 65.53 for Meta-Harness, 61.71 for Claude Code 2.1.272 and 58.59 for the initial harness (Table 1) | Announced ("will be released"), not out |
| SearchEvo (arXiv 2612.15230, v1 2026-12-09) | Four layers of a search agent's harness: retrieval tools, evidence memory, loop control, research planning; one layer per edit | Model weights; sandbox, uncached retrieval and judge | Up to 10.1 points over the strongest of six external harnesses on DRACO, up to 6.9 times fewer tool calls and up to 57% lower cost; three frozen backbones (maxima, not averages) | None linked from the paper. A [GitHub repo][searchevo-site] that presents itself as the project site says the code link is coming soon; we found no confirmation that it is the authors' (read 2026-12-15) |
| RSI-Galaxy (arXiv 2612.41368, v1 2026-12-24) | Five harness modules per task around a fixed main loop, then fine-tuning on passing traces | Base model during the harness stages | In [agent-skill-evolution-research-landscape.md § RSI-Galaxy](../frameworks/agent-skill-evolution-research-landscape.md#rsi-galaxy) | Paper only (read 2026-12-29) |
| Meta-Harness (Stanford IRIS Lab) | Whole harnesses by outer-loop search | n/a | Appears as HarnessFlow's baseline above; a third-party fork's run on Harvey's legal benchmark is in [agent-skill-evolution-research-landscape.md § Meta-Harness on Harvey's Legal Agent Benchmark](../frameworks/agent-skill-evolution-research-landscape.md#meta-harness-on-harveys-legal-agent-benchmark) | [Repo][meta-harness] (MIT per `gh api`, 2026-11-18) |

**Reading it.**

- **Scope of the HarnessFlow comparison.** Claude Code ran on GPT-5.4-mini there, so the 61.71 says
  nothing about Claude Code on Claude models. The refiner is a separate agent, Codex CLI 0.154.0 running
  GPT-5.5 at the highest reasoning effort (App. C.4, "Coding agent"), a stronger model than the executor;
  the abstract only says "a coding agent".
- **Protocol and variance (HarnessFlow).** Every method is run five times and Table 1 reports mean ±
  sample standard deviation (§4.1, Table 1 caption); the data split uses a fixed seed, 4242 (App. C.1);
  the executor's sampling temperature is the API default (App. C.4, "Models"); model-call seeds, the
  refiner's temperature and the parent-sampling seeds are not stated. Read the 3.95-point gap to
  Meta-Harness against the standard deviations in Table 1, which this note does not reproduce. Read
  2026-11-18 from the paper's HTML version.
- **Evidence levels.** AIDE², RRSI, Harness², Self-HPO, HarnessFlow and SearchEvo results are paper- or
  blog-reported and were not re-run here. Code: public for RRSI, Harness² and Self-HPO (and the
  Meta-Harness repo that serves as HarnessFlow's baseline); AIDE² none found; HarnessFlow announced only;
  SearchEvo none confirmed.
- **Method for benchmarking harnesses themselves** (what to hold fixed, variance): see
  [agent-evaluation-metrics-landscape.md § Cost-Performance Efficiency](../../sdlc-lcm/agent-evaluation-metrics-landscape.md#cost-performance-efficiency-pareto).

## Cross-References

- [harnessx-analysis.md][harnessx] — the same "paper claims ahead of public
  code" shape; both should be re-assessed if/when code ships.
- [moss-self-evolving-agent-analysis.md][moss] — a working, code-available
  self-evolution system using an external coding-agent CLI, in contrast to
  AIDE²'s own-code rewriting loop.
- [orcareplay-analysis.md](orcareplay-analysis.md) — a different kind of "record the run" tool: OrcaReplay
  replays a trace for human debugging and model comparison; it does not evolve the harness the way RRSI
  does.

## Sources

| Source | Content |
|---|---|
| [Weco AI blog — "First evidence of recursive self-improvement"][blog] | Method, AIDE0/AIDE² description, all quoted quantitative claims, authors' own stated limitations — published 2026-07-14, accessed 2026-09-24 |
| [arXiv 2611.10719 — 801-30B][801] · [repo][801-gh] | Abstract page (RSI claim, model and training figures); repo license, stars via `gh api` (2026-12-04) |
| [arXiv 2609.26457 — "Recursive self-improvement of AI research agents"][paper] | Title, authors (Dhruv Srikanth, Bingchen Zhao, Dixing Xu, Yuxiang Wu, Zhengyao Jiang), submission date (2026-09-22), abstract — accessed 2026-09-24 |
| [RSI-Exam 1.0][rsi-exam] · [repo][rsi-exam-gh], [RSI-Compass][rsi-compass] · [repo][rsi-compass-gh], [SearchEvo][searchevo] | Abstract and HTML versions; repo licences and stars via `gh api` — accessed 2026-12-15 |
| [WecoAI/aideml repo][aideml] | Confirms the original AIDE is open-source (MIT); AIDE² itself has no linked repo |
| [google-research/rrsi README][rrsi-repo] | RRSI method, architecture, git-worktree/audit-log mechanisms, pinned-model config — accessed 2026-09-30 |
| `gh api repos/google-research/rrsi`, 2026-09-30 | License (Apache-2.0), stars (977), forks (80), created/pushed dates |
| [arXiv 2609.24972 — RRSI paper][rrsi-paper] | Title, submission date (2026-09-21 per the repo's own update note) — accessed 2026-09-30 |
| [arXiv 2609.35741 — ROFT abstract page][roft-paper] | Title, authors, submission date (2026-09-28), license (CC BY 4.0), method summary, reported solve-rate figures, confirmation that the abstract page gives no code URL — accessed 2026-09-30 |
| [FineEnvs multi-harness-rl Space][fineenvs-space] | Space metadata (`sdk: docker`, tags), README (companion-repo pointer, review-mode mechanism), `LICENSE` file (CC BY 4.0, copyright Thibaud Frere) — accessed 2026-10-02 |
| `app/src/content/chapters/why-multi-harness.mdx`, `training.mdx`, `conclusions.mdx` (fetched raw from the Space) | Verbatim method description (OpenEnv capture proxy, Harbor integration, GRPO/TRL recipe), experiment setup, reported results and authors' own hedges — accessed 2026-10-02 |
| [adithya-s-k/FineEnvs repo][fineenvs-repo] | Companion training code; `gh api` confirms license (Apache-2.0), 278 stars, 37 forks, created 2026-05-01, pushed 2026-10-02 — accessed 2026-10-02 |
| [arXiv 2609.38147 abstract page][meta-reasoning] | Title, full author list (12), submission date (2026-09-29), full abstract verbatim, subject (cs.AI), confirmation that the abstract page has no code link, project page or affiliation field; HTML (partly read) prints "Meta Superintelligence Labs"; no code found on HF or GitHub — accessed 2026-10-02, rechecked 2026-12-05 |
| `app/src/content/bibliography.bib` (fetched raw from the FineEnvs Space) | Full 28-entry BibTeX bibliography resolving the article's `@key` citations to titles/authors/arXiv IDs — accessed 2026-10-06 |
| `app/src/content/chapters/basics.mdx`, `introduction.mdx`, `openenv.mdx` (fetched raw from the Space) | In-text `@key` citation usage confirming which bibliography entries the article actually cites — accessed 2026-10-06 |
| [arXiv 2610.00906 abstract page][activesaddler] | Title, full author list (11), submission date (2026-10-01), full abstract verbatim, Comments field (project website + code URL), confirmation of GAIA2/Terminal-Bench 2.0 Pass@1 deltas — accessed 2026-10-06 |
| [ActiveSaddler project page][activesaddler-page] | Confirms a linked GitHub repo (microsoft/AutoSaddler, branch `feat/activesaddler`) — accessed 2026-10-06 |
| `gh api repos/microsoft/AutoSaddler`, 2026-10-06 | License (MIT), stars (237), forks (18), created/pushed dates |
| [arXiv 2610.01509 abstract page][sharpening-tax] | Title, full author list (10), submission date (2026-10-01), full abstract verbatim, Sharpening Tax and PTGS definitions verbatim, confirmation of no code/project link — accessed 2026-10-06 |
| [arXiv 2610.02525 abstract page][mira] | Title, full author list (5), submission date (2026-10-01), MIRA/MIRA-AC method description, confirmation of no numeric results, no affiliation and no Comments/code field on the abstract page — accessed 2026-10-09 |
| `gh api search/repositories` + `search/code`, 2026-10-09 | GitHub-wide absence check for a MIRA code repository — zero repository matches; code-search hits are third-party paper-tracking/digest repos, not an author implementation |
| `gh api repos/changdaeoh/sharpening-tax` + `contents/LICENSE`, 2026-11-12 | Confirms a code repo now exists (created 2026-09-30, 35★/3 forks, CC BY-NC 4.0 per `LICENSE`), correcting the 2026-10-06 "no code" note above |
| [arXiv 2610.14224 abstract page][harness2] | Title, full author list (9), submission date (2026-10-09), full abstract, reported per-benchmark point gains — accessed 2026-11-12 |
| [google-research/harness2 README][harness2-repo] | Confirms the repo matches the paper (wordmark, arXiv/website/license badges) |
| `gh api repos/google-research/harness2`, 2026-11-12 | License (Apache-2.0), stars (23,469), forks (2,355), not a fork, created 2026-10-06, pushed 2026-11-02 |
| [arXiv 2611.03698 abstract page][rsi-dojo] | Title, full author list (7), submission date (2026-10-29), full abstract, RSI-Craft/PostTrainBench figures, abstract page lists no code/project link — accessed 2026-11-12; the HTML version links the repo, dataset and project page — read 2026-12-05 |
| [arXiv 2611.11558 abstract page][infrarsi] | Title, full author list (11), submission date (2026-11-08), full abstract, Comments field (project page + code URL) — accessed 2026-11-12 |
| `gh api repos/TokenRhythm/InfraRSI`, 2026-11-12 | No license file detected, stars (40), forks (1), created/pushed dates |
| [arXiv 2610.22791 abstract page][self-hpo] | Title, full author list (8), submission date (2026-10-16), full abstract, reported resolve-rate figures — accessed 2026-11-12 |
| [MSR-Orchard/Self-HPO README][self-hpo-repo] | Confirms the repo via its own arXiv:2610.22791 badge |
| `gh api repos/MSR-Orchard/Self-HPO`, 2026-11-12 | License (MIT), stars (65), forks (4), created/pushed dates |
| [arXiv 2611.06254 abstract page and HTML version][harnessflow] | Title, authors, submission date (2026-11-04), abstract figures, Table 1 means, executor and refiner models, five-run protocol, code "will be released" — accessed 2026-11-18 |
| [arXiv 2611.23476 abstract page and HTML version][guard] | GUARD title, authors, submission date (2026-11-17), abstract; no code link in either page — read 2026-11-27 |
| [arXiv 2611.18856 abstract page and HTML version][sim] | SIM title, authors, submission date (2026-11-13), abstract, CRSI definition, 9-of-10 count and limitations note; no code link — read 2026-11-27 |
| [arXiv 2609.17846 abstract page][primescientist] · [repo][primescientist-repo] | PrimeScientist method and abstract-reported results; MIT, stars and last push via `gh api` (2026-12-03) |
| [arXiv 2609.22682 abstract page and PDF][sat] | SAT method and abstract-reported results; no code link (2026-12-03) |
| [arXiv 2610.12598 abstract page and PDF][bsr] | BSR method, affiliations (PDF title block) and Table 1 results (2026-12-03) |
| [yiranwu0/behavioral-self-rewarding][bsr-gh] | Code repository linked from the PDF; licence from LICENSE, stars and push date via the GitHub API (2026-12-03) |
| [arXiv 2610.13912 abstract page][rsi-anything] · [repo][rsi-anything-gh] | RSI-Anything method and abstract-reported results; licence from LICENSE, stars and push date via the GitHub API (2026-12-03) |
| [arXiv 2611.00463][exo] · [2611.09218][boxbox] · [2610.42141][roboarchitect] abstract pages (+ HTML versions for code links) | Exo, BoxBox/PerfRace and RoboArchitect methods and abstract-reported results; no repository links found for Exo and BoxBox (2026-12-04); for RoboArchitect the Hugging Face papers page links a repository and the HTML title block links the project site (2026-12-05) |
| [Meta-level landmarks (MAML, learned optimizers, OPRO, Promptbreeder, TextGrad, DSPy, AlphaEvolve, AFlow, ADAS, STOP, Gödel Agent, DGM)][maml] | arXiv abstract pages (links in the Meta-levels table), read 2026-11-27: authors, year, method summary and each paper's own reported result |

[blog]: https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement
[paper]: https://arxiv.org/abs/2609.26457
[aideml]: https://github.com/WecoAI/aideml
[harnessx]: harnessx-analysis.md
[moss]: ../agents/moss-self-evolving-agent-analysis.md
[rrsi-repo]: https://github.com/google-research/rrsi
[rrsi-paper]: https://arxiv.org/abs/2609.24972
[roft-paper]: https://arxiv.org/abs/2609.35741
[fineenvs-space]: https://huggingface.co/spaces/FineEnvs/multi-harness-rl
[fineenvs-repo]: https://github.com/adithya-s-k/FineEnvs
[template]: https://huggingface.co/spaces/tfrere/research-article-template
[lfm-model]: https://huggingface.co/LiquidAI/LFM2.5-2.6B
[sft-dataset]: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-multiharness-sft
[meta-reasoning]: https://arxiv.org/abs/2609.38147
[activesaddler]: https://arxiv.org/abs/2610.00906
[activesaddler-page]: https://autosaddler-projectpage.github.io/activesaddler/
[autosaddler-repo]: https://github.com/microsoft/AutoSaddler/tree/feat/activesaddler
[sharpening-tax]: https://arxiv.org/abs/2610.01509
[mira]: https://arxiv.org/abs/2610.02525
[fe-zhang]: https://arxiv.org/abs/2605.23950
[fe-he]: https://arxiv.org/abs/2608.17528
[sharpening-tax-repo]: https://github.com/changdaeoh/sharpening-tax
[sharpening-tax-page]: https://changdaeoh.github.io/sharpening-tax
[harness2]: https://arxiv.org/abs/2610.14224
[harness2-repo]: https://github.com/google-research/harness2
[rsi-dojo]: https://arxiv.org/abs/2611.03698
[rsi-dojo-repo]: https://github.com/shuzhenggao/rsi-dojo
[rsi-dojo-data]: https://huggingface.co/datasets/szgao/RSI-Dojo
[infrarsi]: https://arxiv.org/abs/2611.11558
[infrarsi-repo]: https://github.com/TokenRhythm/InfraRSI
[self-hpo]: https://arxiv.org/abs/2610.22791
[self-hpo-repo]: https://github.com/MSR-Orchard/Self-HPO
[self-hpo-hf]: https://huggingface.co/self-hpo
[fe-yu]: https://arxiv.org/abs/2607.21557
[fe-peng]: https://arxiv.org/abs/2605.15040
[fe-poolside]: https://arxiv.org/abs/2605.27605
[fe-xu]: https://arxiv.org/abs/2605.24220
[fe-shao]: https://arxiv.org/abs/2402.03300
[fe-kwon]: https://arxiv.org/abs/2309.06180
[fe-jimenez]: https://arxiv.org/abs/2310.06770
[fe-merrill]: https://arxiv.org/abs/2601.11868
[fe-kwaikat]: https://arxiv.org/abs/2607.05471
[fe-deng]: https://arxiv.org/abs/2509.16941
[fe-kimik2]: https://arxiv.org/abs/2507.20534
[fe-kimik3]: https://arxiv.org/abs/2607.24653
[fe-qwen]: https://arxiv.org/abs/2603.00729
[fe-deepseekv32]: https://arxiv.org/abs/2512.02556
[harnessflow]: https://arxiv.org/abs/2611.06254
[guard]: https://arxiv.org/abs/2611.23476
[sim]: https://arxiv.org/abs/2611.18856
[rrsi-config]: https://github.com/google-research/rrsi/blob/main/domains/coding/rrsi.json
[meta-harness]: https://github.com/stanford-iris-lab/meta-harness
[maml]: https://arxiv.org/abs/1703.03400
[l2l]: https://arxiv.org/abs/1606.04474
[opro]: https://arxiv.org/abs/2309.03409
[promptbreeder]: https://arxiv.org/abs/2309.16797
[textgrad]: https://arxiv.org/abs/2406.07496
[dspy-paper]: https://arxiv.org/abs/2310.03714
[alphaevolve]: https://arxiv.org/abs/2506.13131
[aflow]: https://arxiv.org/abs/2410.10762
[adas]: https://arxiv.org/abs/2408.08435
[stop]: https://arxiv.org/abs/2310.02304
[godel-agent]: https://arxiv.org/abs/2410.04444
[dgm]: https://arxiv.org/abs/2505.22954
[skill-evolution]: ../frameworks/agent-skill-evolution-research-landscape.md
[primescientist]: https://arxiv.org/abs/2609.17846
[primescientist-repo]: https://github.com/Henri-XYu02/PrimeScientist
[sat]: https://arxiv.org/abs/2609.22682
[bsr]: https://arxiv.org/abs/2610.12598
[bsr-gh]: https://github.com/yiranwu0/behavioral-self-rewarding
[rsi-anything]: https://arxiv.org/abs/2610.13912
[rsi-anything-gh]: https://github.com/Gen-Verse/RSI-Anything
[801]: https://arxiv.org/abs/2611.10719
[801-gh]: https://github.com/GAIR-NLP/801-30B
[exo]: https://arxiv.org/abs/2611.00463
[rsi-exam]: https://arxiv.org/abs/2612.12838
[rsi-exam-gh]: https://github.com/aiming-lab/RSI-Exam
[rsi-compass]: https://arxiv.org/abs/2612.18769
[rsi-compass-gh]: https://github.com/hypervolve-ai/rsi-compass
[searchevo]: https://arxiv.org/abs/2612.15230
[searchevo-site]: https://github.com/SearchEvo-AI/searchevo-ai.github.io
[boxbox]: https://arxiv.org/abs/2611.09218
[roboarchitect]: https://arxiv.org/abs/2610.42141
[roboarchitect-repo]: https://github.com/roboarchitect-ai/RoboArchitect
