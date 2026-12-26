---
title: "Agent Evaluation Metrics Landscape"
purpose: Survey of agent evaluation metrics and methodologies — task completion, reasoning quality, tool use, safety.
created: 2025-08-24
updated: 2026-12-26
status: assess
---

<!-- markdownlint-disable MD024 no-duplicate-heading -->

Comprehensive catalog of evaluation metrics for AI agent systems, with
definitions, use cases, and primary research references for each metric.

**Related Document:** [Evaluation & Data Resources Landscape](evaluation-data-resources-landscape.md) - Tools, platforms, datasets, and benchmarks for implementing these metrics

## Core Evaluation Metrics

### Text Generation Quality

*See also: [Traditional Metrics Libraries](evaluation-data-resources-landscape.md)*

#### BLEU (Bilingual Evaluation Understudy)

- **Definition**: N-gram precision metric measuring overlap between
  generated and reference text
- **Use Case**: Evaluate generated review similarity to reference reviews
- **Strengths**: Fast computation, established baseline
- **Limitations**: Ignores semantic meaning, favors exact matches
- **Reference**: [BLEU: a Method for Automatic Evaluation of Machine Translation](https://aclanthology.org/P02-1040/)

#### ROUGE (Recall-Oriented Understudy for Gisting Evaluation)

- **Definition**: Recall-based metric measuring content overlap using
  n-grams and longest common subsequences
- **Use Case**: Assess coverage of key paper concepts in generated reviews
- **Strengths**: Captures content coverage, multiple variants (ROUGE-1,
  ROUGE-2, ROUGE-L)
- **Limitations**: Surface-level matching, no semantic understanding
- **Reference**: [ROUGE: A Package for Automatic Evaluation of Summaries](https://aclanthology.org/W04-1013/)

#### BERTScore

- **Definition**: Contextual embedding-based similarity using pre-trained
  BERT models
- **Use Case**: Measure semantic similarity beyond lexical matching
- **Strengths**: Captures semantic meaning, correlates with human judgment
- **Limitations**: Computationally expensive, model-dependent
- **Reference**: [BERTScore: Evaluating Text Generation with BERT](https://arxiv.org/abs/1904.09675)

#### Semantic Similarity (Cosine)

- **Definition**: Vector similarity between sentence embeddings using
  cosine distance
- **Use Case**: Compare semantic content of generated vs reference reviews
- **Strengths**: Fast, captures semantic relationships
- **Limitations**: Single similarity score, no aspect-specific assessment
- **Reference**: [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084)

### LLM-as-a-Judge Quality Assessment

*See also: evaluation frameworks and benchmarks in [evaluation-data-resources-landscape.md](evaluation-data-resources-landscape.md)*

#### Answer Relevancy

- **Definition**: LLM assessment of how well generated content addresses
  the input query/paper
- **Use Case**: Evaluate if generated reviews address key paper aspects
- **Strengths**: Contextual understanding, query-specific evaluation
- **Limitations**: LLM bias, requires careful prompt engineering
- **Reference**: [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634)

#### Faithfulness

- **Definition**: Degree to which generated content remains factually
  consistent with source material
- **Use Case**: Ensure generated reviews don't hallucinate paper content
- **Strengths**: Detects factual inconsistencies, source-grounded
- **Limitations**: Requires clear source-target relationships
- **Reference**: [TRUE: Re-evaluating Factual Consistency Evaluation](https://arxiv.org/abs/2204.04991)

#### Hallucination Detection

- **Definition**: Identification of generated content not supported by
  source documents
- **Use Case**: Detect fabricated claims about paper methodology/results
- **Strengths**: Critical for academic accuracy, prevents misinformation
- **Limitations**: Difficult to define ground truth, context-dependent
- **Reference**: [Survey of Hallucination in Natural Language Generation](https://arxiv.org/abs/2202.03629)
- **Vendor statement**: Anthropic's help center calls this "hallucinating" information, "a byproduct of some of the current limitations of frontier Generative AI models", names outdated training data and quotes that "look authoritative or sound convincing, but are not grounded in fact" as examples, and tells users to review Claude's cited sources rather than rely on Claude "as a singular source of truth" ([Anthropic Help Center, read 2026-10-26](https://support.claude.com/en/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on)). A user-facing FAQ with no rates or mechanisms — useful only as the vendor's own acknowledgement.

#### Context Relevance

- **Definition**: Assessment of how well retrieved/provided context relates
  to the query
- **Use Case**: Evaluate if paper sections support generated review claims
- **Strengths**: RAG-specific, improves retrieval quality
- **Limitations**: Requires clear context-query relationships
- **Reference**: [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
- **Landscape Reference**: [RAG evaluation tools (RAGAs, TruLens)](evaluation-data-resources-landscape.md)

### Judge Calibration, Trace Evals and Eval Statistics

Methods for trusting a score, as opposed to the metric definitions above. Pairs with the benchmark-side
[lifecycle in mas-benchmarking-best-practices.md § 3.5](mas-benchmarking-best-practices.md#35-creating-and-maintaining-a-benchmark),
which this section does not repeat.

#### Judge calibration

- **Agreement with humans**: [Zheng et al. (MT-Bench)][mtbench] report that strong LLM judges such as GPT-4 reach over 80% agreement with human preferences, "the same level of agreement between humans" (paper result, 2023-era judges). The body reports 85% GPT-4-to-human against 81% human-to-human in the no-tie setup. Re-measure on your own task: agreement on chat preferences says little about grading agent outputs.
- **Known biases**: the same paper names position bias (favouring an answer slot), verbosity bias (favouring longer answers) and self-enhancement bias (in its tests GPT-4 gave itself a 10% higher win rate and Claude-v1 25%, while GPT-3.5 did not favour itself), plus limited reasoning when the judge grades maths or logic. Its verbosity test, a "repetitive list" attack, is failed by all judges tried, GPT-4 least. Its mitigations: call the judge twice with the answer order swapped and count a win only if it holds in both orders (position bias), and give a chain-of-thought or reference answer for maths (with GPT-4 as judge, failure 14/20 default, 6/20 with CoT, 3/20 with a reference, on 10 maths questions each judged in both orders). Each is a check to run on your judge, not a property to assume.
- **Pairwise vs pointwise**: the paper treats both. Pairwise comparison discriminates subtle differences but the number of pairs grows quadratically; single-answer (pointwise) grading avoids that but, in the paper's words, absolute scores "are likely to fluctuate more than relative pairwise results if the judge model changes". Our reading (inference, not a paper result): pointwise for tracking one system over time with a pinned judge, pairwise for ranking a few candidates.
- **Prompt sensitivity**: [Prompt Lottery][promptlottery] (v1 2026-10-27, revised 2026-11-05) finds that meaning-preserving rephrasings of the judge prompt change verdicts and in some settings reverse model rankings; in a 10-annotator study judges lost 6 to 9 times more agreement under rephrasing than humans did. The authors recommend aggregating over several prompt variants instead of a single judge prompt (paper result, authors' own setup).
- **Drift**: [Chen, Zaharia and Zou][llmdrift] show that the "same" hosted model can change behaviour within months (GPT-4 prime-number accuracy with a step-by-step prompt, 84% in March 2023 and 51% in June, on 1,000 numbers; paper result). A judge behind a hosted alias drifts the same way, so pin the judge version where the API allows it, keep a frozen human-labelled sample, and re-score it whenever the judge changes. Judge-side manipulation is covered under [LLM Evaluator Vulnerability](#llm-evaluator-vulnerability); judge-agreement scoring under [Evaluator Alignment](#evaluator-alignment).
- **Judging a change before running it**: [PreMortem][premortem] (v1 2026-12-13) asks twelve LLM judges whether a proposed code change will pay off, on 448 agent-made changes across 62 optimisation tasks. Given the plan, eleven beat chance (within-task AUROC 0.602 to 0.728; the chance of ranking a change that paid off above one that did not, 0.5 being a coin flip), and the two best beat the agent's own in-loop reviewer (0.609) only because they saw more than it did. All twelve favoured changes built on earlier accepted ones, even when the earlier change was better; showing measured task history reduced that in the three judges tested. Higher reasoning effort, web search and unweighted judge ensembles gave no significant gain, and ranking five candidates did not cut the time per successful improvement (paper result, authors' own benchmark). Our reading: such a judge can filter cheap ideas, but does not replace the run.

#### Trajectory, trace and outcome-vs-process grading

- **Outcome grading** checks the end state (a test passes, a database matches a goal state, as in [τ-bench][taubench]); it is hard to game by prose but blind to how the agent got there. **Process grading** scores intermediate steps; for training reward models, [Lightman et al.][prm] found process supervision beat outcome supervision on MATH (paper result, maths reasoning, not agent traces).
- **Trace evals**: [TRAIL][trail] provides 148 human-annotated agent traces with a taxonomy of error types; the best long-context model it tried (Gemini 2.5 Pro) scored 11% as a combined score (paper result, mid-2025 models). Judging a long trace is a hard task in its own right, so treat trace judges as needing the same calibration as any other.
- **Agent-as-a-Judge**: [Zhuge et al.][agentjudge] use an agentic system to grade agentic systems with intermediate feedback, on DevAI (55 tasks, 365 hierarchical requirements). The abstract says it "dramatically outperforms" LLM-as-a-Judge; in the body its alignment with the human consensus is about 90%, against roughly 60–71% for LLM-as-a-Judge and 85–89% for individual human judges (paper result, one benchmark, authors' own).
- **Auditing trace detectors**: [Adeniji et al.][tracedetect] (v1 2026-10-21) audit three trace-level detectors on six production models, built on GSM8K with 30 problems per model. Human review of 90 traces agreed with the automated labels on final correctness (67/67), fault impact (19/19) and fault relevance (18/18) but only 67/81 on verification, so a detector's labels need their own check (paper result, small and synthetic, abstract-level).
- **Cached traces to cut eval cost**: [Johnson and Helm][cachedtraces] (v1 2026-11-04) summarise reference systems' traces with an LLM, embed them, and predict a new system's score from where it lands. Given one random executed task, augmenting an item-response model with this prediction cut mean absolute error on SWE-bench Verified from 0.13 to 0.08 and on Terminal-Bench 2.0 from 0.14 to 0.12 (paper result, authors' method and benchmarks, abstract-level; the abstract's baseline wording names the item-response model for the first pair, and we assume it applies to both).
- **Reference-free trajectory metrics**: [Nath et al.][failurecentric] (v1 2026-12-07) pair a taxonomy of execution failures with three scores that need no reference answer: Tool Usage Entropy (how varied the tool use is), Plan Distribution Divergence (how stable the plan stays) and Reasoning-Action Correlation (whether actions follow the stated reasoning). On GAIA and WebVoyager, agents with the same success rate failed in different ways; the scores correlate with three experts' ratings of 50 GAIA trajectories (Pearson r of 0.82 for Reasoning-Action Correlation, -0.76 for Plan Distribution Divergence and 0.65 for Tool Usage Entropy). The weights of its reasoning-quality score were also tuned on 50 human-annotated trajectories, and we did not establish whether they are the same ones. The method needs detailed execution logs, so closed systems that hide intermediate steps limit it (paper result, authors' own metrics).
- Vendor trace judges (TruLens Agent GPA, Arize Phoenix, LangChain AgentEvals) are listed under [Observability Tool Integration](#observability-tool-integration) and in the [frameworks table](evaluation-data-resources-landscape.md).

#### Eval statistics

- **Error bars**: [Miller][errorbars] treats an eval as an experiment on questions drawn from a super-population: standard errors of the mean, clustered standard errors when questions come in related groups, resampling answers to cut variance, paired differences (not two unpaired summaries) when comparing models, and power analysis before running. Report an interval with every headline score, and an interval on the paired difference when claiming one system beats another.
- **pass@k vs pass^k**: with n trials per task and c successes, the [τ-bench paper][taubench] defines pass^k as the chance that all k i.i.d. trials succeed, averaged over tasks, and pass@k (from [Codex][codex], at least one of k succeeds) as its optimistic counterpart; both have unbiased estimators from n and c. Use pass@k when one good attempt is enough (a human picks the best), pass^k when every run must work (unattended agents). τ-bench's own result for GPT-4o with function calling: about 61% pass^1 in retail and 35% in airline, with pass^8 below 25% in retail (paper result, 2024 model).
- **Run-to-run variance**: report the number of runs and the spread, not one run. Resampling within a task is one of Miller's variance-reduction levers. For a practitioner model-swap gate that defaults to repeated runs, see [Update-regression gate](#update-regression-gate).
- **Live services as a hidden variable**: [EvidenceQuest][evidencequest] (v1 2026-12-10), 120 web-agent tasks in Brazilian Portuguese, serves every tool from a frozen offline snapshot and grades numeric answers with a typed deterministic checker (99.0% agreement with human review on 300 answers). Live and offline scores correlate at r = 0.99 across ten models, yet live search was degraded in five of ten runs and cost one model up to 15 points; the whole average gap came from those five runs. Thirteen models without tools solved 2.7% of attempts, a check that the tasks measure tool use and not recall (paper result, authors' own benchmark; [repo][evidencequest-repo], Apache-2.0 per `gh api`, read 2026-12-15). Log the health of each live endpoint next to the score.
- **Private held-out grading**: [Search-Engine Bench][searchenginebench] (v1 2026-12-10) has coding agents build search systems in 47 tasks, developing on public validation data and scored once on private queries. The best of 14 agent configurations, Claude Fable 5.2 with Claude Code, scored 52.7 out of 100, most others stayed below 30, and the systems tended to overfit the public set (paper result, authors' own benchmark; [repo][searchenginebench-repo], Apache-2.0 per `gh api`, read 2026-12-15). [RSI-Exam](../non-cc/reference/weco-aide-recursive-self-improvement-analysis.md#rsi-exam-rsi-compass-searchevo--measuring-whether-self-improvement-holds-up-added-2026-12-15) finds the same drop from visible to hidden inputs.

#### Practitioner eval design (single-source talks)

- **Scenario tests with soft metrics**: for a non-deterministic system, the hosts of the 2026-03-31 episode argue for named, product-shaped scenarios (a set of cases) with named soft metrics recorded by non-blocking checks, rather than a boolean assert per call. The scenario passes when the share of runs meeting the threshold is high enough; the 80% they used was, in their words, an invented illustration, so set your own from a baseline. They also pull cases from sampled production logs (for example a small share of last month's traffic) so the set tracks real use, not only what the author expected. Single-source practitioner claim, and the demo is BAML's own test framework, a BoundaryML product ([ai-that-works 2026-03-31][aiw-novibes]). The sampling idea also appears as one benchmark's method in [evaluation-data-resources-landscape.md](evaluation-data-resources-landscape.md).
- **Runtime invariant checks (no labels, no judge)**: for extraction, also have the model emit the stated total, then check in code that the parts add up to it, and re-run or escalate to a human on mismatch. The 2025-12-02 episode's receipt demo runs six such checks (sum, non-negative values, subtotal, unit price times quantity, grand total, field completeness) with automatic retry on failure and needs no golden data set, because the document carries its own invariant; the 2025-07-22 episode states the same idea for financial transactions. Limits: it catches only errors that break the invariant, and a hallucination that keeps the sum consistent passes. Single-source practitioner claim from a demo, not a measured study; the hosts' reports of gains from retry and from a model switch were speaker claims and are not repeated here ([2025-07-22][aiw-multimodality], [2025-12-02][aiw-multimodal-evals]; BoundaryML demos).

#### Verifiable rewards (RLVR)

- **What it is**: Reinforcement Learning with Verifiable Rewards (RLVR) is a post-training stage that, in the words of [Tulu 3][tulu3] (arXiv 2411.15124, v1 2024-11-22), "trains the model on verifiable rewards instead of a reward model, as is common for traditional RLHF training", on tasks with checkable outcomes such as maths problems and precise instruction following. Tulu 3 introduced and named it ("a novel method we call Reinforcement Learning with Verifiable Rewards (RLVR)").
- **Later work, all training**: [RLVR-World][rlvr-world] (arXiv 2505.13934) applies it to world models, rewarding prediction metrics directly; [strategy switching for RLVR exploration][rlvr-explore] (arXiv 2609.33085, v1 2026-09-27) splits a fixed rollout budget so hard problems don't produce groups of all-wrong rollouts. Modal lists open models it recommends for RLVR with code-execution rewards (the Qwen3-Coder family, QwQ-32B, ReTool-Qwen-32B); its benchmark figures are not checked here ([Modal article][modal-rlvr]; a vendor's own page, read 2026-11-22).
- **Habit (Retriever AI), human corrections as training data**: an open-source [repo][habit-repo] (Apache-2.0 per its LICENSE file; created 2026-12-14, 2 stars; `gh api`, read 2026-12-16) that turns coding sessions, production traces and human steering into sandboxed RL environments with verifiers. Its [guide][habit-guide] reports one run on 12 browser tasks: a Qwen3.5-9B model went from 0/12 to 2/12 after fine-tuning, then 3/12 after one RL round; a 397B Qwen also passed 3/12 but on a different mix. Evaluating the trained model cost $0.13 against $2.92 for the larger one (about 22x, computed here; training cost excluded). The company's [DeepWork paper][deepwork] (arXiv 2612.08483, 2026-12-05) states 19x on a different comparison (Frontier L2). The paper is by the same company, not independent, and all numbers are the vendor's. Three passes out of twelve tasks prove little. Concept: compile a failed run and the human-steered fix into a sandboxed task with its own verifier, so a correction becomes training and regression data. Trajectory: benchmark paper, then the repo within nine days; next unknown.
- **Eval-side lesson, no training needed**: where a deterministic check exists (tests, a schema, an exact match), grade with it and keep an LLM judge for what has no check; see [Judge calibration](#judge-calibration) above. RLVR training itself needs GPUs and an RL stack.

#### Harness: Inspect AI

[Inspect AI][inspect] is the UK AI Security Institute and Meridian Labs framework; its docs describe composable datasets, agents, tools and scorers, 200-plus pre-built evals, a web log viewer and sandboxed execution (Docker, Kubernetes and others), including running external agents such as Claude Code. Statistics-relevant features per its [options reference][inspect-opts]: `--epochs` repeats each sample, and built-in epoch reducers include `mean`, `median`, `mode`, `max`, `at_least_{n}`, `pass_at_{k}` and `pass_k_{k}`; built-in scorers such as `exact()` report mean and stderr, and `model_graded_qa()` is its LLM-judge scorer (calibrate it as above). MIT licence; 0.3.292 released 2026-11-23, about 3.3k GitHub stars (checked 2026-11-26). Peers in the [frameworks table](evaluation-data-resources-landscape.md): HELM and the lm-evaluation-harness (via Every Eval Ever).

### Agent Performance Metrics

*See also: [evaluation frameworks & benchmarks](evaluation-data-resources-landscape.md) and [observability platforms](../non-cc/protocols/agent-observability-methods-analysis.md)*

#### Tool Selection Accuracy

- **Definition**: Percentage of correct tool choices for given tasks
- **Use Case**: Assess agent ability to select appropriate research tools
- **Measurement**: `correct_selections / total_selections`
- **Strengths**: Directly measures decision-making quality
- **Limitations**: Requires clear correct/incorrect labels
- **Reference**: [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- **Recent Advance**: [When Tools Get in the Way](https://arxiv.org/abs/2609.14157) (Paturi, Kenzhebayev, Sethi, Raina et al., Sep 2026) finds that merely making an *irrelevant* tool available — not misusing it — drops accuracy from 98.2% to 63.5% across six LLMs and 500 query pairs spanning 10 domains; the drop persists even when the tool is rarely called, so it isn't explained by tool misuse alone. A one-sentence scope-aware system instruction recovers most of the lost accuracy.

#### Retrieval-Invoked Actual-Use Effect (RAE)

- **Definition**: Same-task outcome difference between matched skill-enabled and skill-disabled agent runs, computed only over tasks where the agent actually retrieved a skill ("Skill Following")
- **Use Case**: Distinguish genuine skill-following benefit from aggregate-metric illusions in retrieval-enabled agents
- **Calculation**: outcome difference between matched skill-retrieved-and-used vs. skill-disabled runs, conditioned on tasks with an actual retrieval event
- **Strengths**: Exposes cases where a positive aggregate metric coexists with a negative per-retrieval impact
- **Limitations**: Requires matched task pairs and retrieval-event detection; evaluated on coding/math tasks (e.g. MBPP+) across 17 LLMs
- **Reference**: [Skill Following: Evaluating Actual Skill Use in Retrieval-Enabled LLM Agents](https://arxiv.org/abs/2609.00549) (Cho & Park, Sep 2026; accepted to EMNLP 2026 Findings)
- **Finding**: Several models post positive aggregate MBPP+ scores under retrieval while showing *negative* RAE — aggregate metrics can mask retrieval actively harming the tasks where a skill was actually invoked

#### Response Time

- **Definition**: End-to-end processing time from input to output
- **Use Case**: Evaluate system performance for real-time applications
- **Measurement**: Wall clock time in seconds/milliseconds
- **Strengths**: Simple, directly impacts user experience
- **Limitations**: Hardware-dependent, varies with load
- **Reference**: [The Computer Systems Performance Handbook](https://dl.acm.org/doi/book/10.5555/280288) (standard performance measurement)

#### Token Usage Efficiency

- **Definition**: Ratio of useful output tokens to total consumed tokens
- **Use Case**: Optimize LLM API costs and computational efficiency
- **Calculation**: `output_tokens / (input_tokens + output_tokens)`
- **Strengths**: Cost optimization, resource management
- **Limitations**: Doesn't account for output quality
- **Reference**: [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) (RLHF efficiency considerations)

#### Path Convergence

- **Definition**: Ratio of minimum required steps to actual steps taken
- **Use Case**: Measure agent execution efficiency in completing evaluation tasks
- **Calculation**: `minimum_steps / actual_steps`
- **Strengths**: Quantifies workflow efficiency, identifies optimization opportunities
- **Limitations**: Requires determination of optimal path
- **Reference**: [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854)
- **Landscape Reference**: [Arize Phoenix - Path Metrics](../non-cc/protocols/agent-observability-methods-analysis.md)

#### Tool Call Accuracy

- **Definition**: Percentage of successful tool calls compared to attempted calls
- **Use Case**: Evaluate agent reliability in tool selection and parameter extraction
- **Calculation**: `successful_tool_calls / total_tool_calls`
- **Strengths**: Direct measure of agent competency with tools
- **Limitations**: Requires clear success/failure definitions
- **Reference**: [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- **Landscape Reference**: [Arize Phoenix - LLM-as-a-Judge Templates](../non-cc/protocols/agent-observability-methods-analysis.md)
- **Recent Advance**: [Tool-Calling LLM Agents Under Realistic MCP Faults: Scale Does Not Purchase Fault Tolerance](https://arxiv.org/abs/2610.32555) (Iannillo, Owotogbe, Natella, Avallone, Kudryavtseva, Kumara; accepted NeurIPS 2026, Oct 2026) introduces MCP-Injector, fault-injection middleware for the Model Context Protocol (MCP) tool-call path, calibrated against 57,240 issue/PR threads mined from 1,774 open-source MCP repositories. Across a 1,350-cell experiment (two gpt-oss model sizes × three agent stacks × three fault conditions), permanent-heavy faults drop task-completion quality from 8.08 to 3.23 out of 10 (~60%), and the larger 120B model does not tolerate faults better than the 20B model (completion rate 91.1% vs. 95.6%, difference not statistically clear) — the authors' conclusion is that agent-framework error handling, not model scale, drives tool-call reliability. Code and data: [gitlab.com/uniluxembourg/snt/sedan/papers/mcp-injector](https://gitlab.com/uniluxembourg/snt/sedan/papers/mcp-injector) (archived at [Zenodo](https://doi.org/10.5281/zenodo.23573765)).

#### Behavioral Fingerprint Profile

- **Definition**: Diagnostic assessment revealing agent behavioral characteristics beyond performance metrics
- **Use Case**: Agent identity evaluation, consistency tracking, alignment validation
- **Components**: Personality clustering (ISTJ/ESTJ patterns), semantic robustness, sycophancy detection
- **Strengths**: Captures behavioral patterns, reveals alignment choices
- **Limitations**: Requires diagnostic prompt suite, model-dependent patterns
- **Reference**: Behavioral Fingerprinting of LLMs (Agents4Science 2025)
- **Application**: Inform Tier 3 Graph Analysis for agent identity persistence and behavioral consistency tracking across interactions

#### Cost-Performance Efficiency (Pareto)

- **Definition**: Average USD cost per task paired with average success rate (0-1) across a benchmark suite
- **Use Case**: Framework selection on the efficiency frontier — choose the framework achieving acceptable success at lowest cost
- **Calculation**: Plot (avg_cost_per_task, avg_success_rate) per framework; Pareto-optimal frameworks are those where no other framework dominates on both dimensions simultaneously
- **Strengths**: Makes cost/quality trade-off explicit; avoids optimizing only for accuracy at unbounded cost
- **Limitations**: Cost varies with model/provider pricing; task distribution must be representative
- **Reference**: [2602.22953] General Agent Evaluation / Exgentic (IBM Research, Feb 2026)
- **Example**: SmolAgents + Claude Opus 4.5 = 0.66 success at $4.39/task vs OpenAI MCP + Claude Opus 4.5 = 0.73 success at $8.54/task — 2× cost for 11% success gain
- **Application**: Use during framework selection for PeerRead batch evaluation to identify the cost-performance knee point
- **Recent Advance**: ["What Does a Harness Buy? Tokens, Mostly"](https://arxiv.org/abs/2610.04433) (Liu & Han, Oct 2026; code and data: [github.com/YangzeLiu/what-does-a-harness-buy](https://github.com/YangzeLiu/what-does-a-harness-buy), MIT, confirmed live 2026-10-11) holds the model fixed and varies the harness instead — five models across Claude Code, mini-SWE-agent, and OpenCode on SWE-bench Verified. On the full 447-task pool, Claude Code and mini-SWE-agent score within ~5 points of each other; OpenCode is the only harness whose effect clearly exceeds run-to-run noise, trailing by up to 9 points. But cost per task differs by up to 3x across harnesses at the same model/tasks/prices — the gap comes mainly from the fixed system-prompt-plus-tool-schema preamble sent at the first call, scaled by step count. The paper's own framing: "What is rarely measured is how much the harness itself moves the score when the model is held fixed" — reinforcing this metric's core point that harness/framework choice is predominantly a **cost** lever, not a capability one. Also argues 45-task benchmark pools detect a 13-point gap only about half the time, so small claimed harness-score deltas may not be statistically resolvable at common benchmark sizes (self-reported findings; not independently re-run here).
- **Harness-benchmarking method** (added 2026-11-18): to attribute a score difference to the harness, vary one thing and hold the rest fixed, then report variance. Each source below measured something different:
  - *Hold fixed: model, tools, prompts, budget and the task set.* [What Does a Harness Buy?][what-harness-buy] (above) fixes the model and varies the harness. [HarnessFlow][harnessflow-eval] fixes the executor model and the refinement budget across methods; its protocol is summarized in [weco-aide-recursive-self-improvement-analysis.md § Harness search results](../non-cc/reference/weco-aide-recursive-self-improvement-analysis.md#harness-search-results). [When Agents Fail: Model or Harness][model-harness-fit] runs four harnesses against four models (111 settings, 52,168 trajectories) and finds rankings shift across models and benchmarks, so a harness ranking measured on one model does not transfer; it proposes Valid Completion Rate, Model-Harness Fit and Token Load as measures. A harness comparison on a single model is a statement about that pairing.
  - *Hold fixed: the environment, not only the harness.* Anthropic's [infrastructure-noise post][infra-noise] (2026-02-05) measured a 6-point Terminal-Bench 2.0 gap between the least- and most-resourced container setups in its own runs, with scores flat between 1x and about 3x resources and rising above that, and advises treating resource configuration as a controlled variable and being skeptical of leaderboard gaps under 3 points. SWE-bench moved by only 1.54 points when RAM was scaled to 5x. Report the resource multiplier, not just the harness.
  - *Score the harness, not only the task.* [Trial by Trace (TraceTrial-Bench)][tracetrial] scores seven harness-reliability components on 95 tasks (4 harnesses, 9 models, 3,420 runs) and reports that 31.1% of runs succeeded on the task while failing at least one harness criterion. [Doc2Harness][doc2harness] instead tests whether a model can *build* a harness, replaying it against a scripted mock model so the model under test is removed from the measurement (19 models, 328 test cases; top score 53.05%, lowest 27.44%; the abstract page lists no code link, but the Hugging Face papers page links the [Doc2Harness repository][doc2harness-repo], whose LICENSE file is Apache 2.0 and whose README links the paper, and a [project page][doc2harness-page], read 2026-12-05).
  - *Inspect logs, not just scores, and fix the evaluation harness.* The [Holistic Agent Leaderboard][hal] (arXiv 2510.11977, Oct 2025) ran 21,730 rollouts across 9 models and 9 benchmarks with one standardized evaluation harness, and used LLM-assisted log review to find agent behaviors that scores alone hid (for example an agent searching for the benchmark itself).
  - *A controlled ablation is the cleanest form.* [A Strong Harness Narrows the Model Gap][legal-xml] (Oct 2026, one domain: U.S. legislative-to-XML conversion, three Claude models, 153 bills) crosses three harness setups with three models: the weakest model in the full pipeline scored 0.948 against 0.806 for the strongest model alone. Single-domain, self-reported; no code link on the abstract page, the HTML version, in a GitHub search, and no Hugging Face papers page exists (read 2026-12-05); the paper says its gold set is proprietary.
  - *Tooling for the cross.* LiteLLM's Lens CLI (private preview, 2026-11) runs one task set across harness × model configurations and reports pass rate, estimated cost, cost per pass and P50 latency per configuration; see [llm-routers-gateways-landscape.md](../non-cc/infrastructure/llm-routers-gateways-landscape.md#open--self-hostable-gateways). Its launch demo uses a synthetic sample task set.
  - *Variance.* Pool size matters: [What Does a Harness Buy?][what-harness-buy] argues 45-task pools detect a 13-point gap only about half the time (a claim carried over from the entry above, not re-read this pass). Run several seeds or repeats, show spread, and record seeds and sampling settings; the HarnessFlow protocol note linked above shows what a paper leaves unstated. All figures are self-reported and were not re-run here.
- **Landscape Reference**: [Artificial Analysis Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents) (v2.1, "November 2026 – current" per its own [methodology page](https://artificialanalysis.ai/methodology/coding-agents-benchmarking), checked 2026-11-26) is a live, continuously-updated cross-vendor implementation of this same performance/cost/execution-time triad. v2.1 is, in the page's own words, "the equal-weight average of FrontierCode-AA 2.0, Terminal-Bench 4.1 and SWE-Atlas-QnA-AA" (132, 66 and 124 tasks). Relative to the v1.5 methodology previously cited here, the index (from v2.0) replaced the DeepSWE v1.1 component with **FrontierCode** (now FrontierCode-AA 2.0) — Cognition's benchmark, described as "changes to real open-source repositories, graded on whether a maintainer would merge them" — and renamed **SWE-Atlas-QnA** (Scale AI's benchmark) to **SWE-Atlas-QnA-AA**, graded since v2.0 with a different Artificial Analysis-chosen judge and reworded rubric criteria (v1.5 already used an AA-chosen judge); **Terminal-Bench** is now scored at 4.1 (v2.0 used 4.0; see that benchmark's own first-party details, including a Stanford-affiliation discrepancy between its two first-party sources, in [evaluation-data-resources-landscape.md § 2. Benchmarks](evaluation-data-resources-landscape.md#2-benchmarks)). The methodology page states "Each public row is an agent variant, not a model" — i.e. the index compares agent+model configurations, not models in isolation. The same operator's [Endpoint Accuracy Index](https://artificialanalysis.ai/methodology/endpoint-accuracy-index) (v1.0, not re-checked this pass) weights a Berkeley Function Calling Leaderboard subset for tool-use accuracy — a second first-party agentic benchmark with its own methodology page. Both self-reported by the operator (an independent benchmarking company, per its own site), not independently re-run here. (Scope note: Artificial Analysis's separate **Decision Index** is out of scope for this entry — tracked instead against [system-1-decision-models-landscape.md](../non-cc/reference/system-1-decision-models-landscape.md).)
  **API scope** (checked 2026-11-12): the [data API docs](https://artificialanalysis.ai/data-api/docs) document model-level endpoints and none for agents, so the Coding Agent Index was then available on the website only. By 2026-12-17 the [API reference](https://artificialanalysis.ai/data-api/docs/reference) had a coding agents endpoint, for paid plans only (Pro and up). Separately, the docs mark the model-level `artificial_analysis_coding_index` and `artificial_analysis_agentic_index` fields as always null — "Artificial Analysis no longer publishes a Coding Index or an Agentic Index" — those are older model-level sub-indexes, not the agent-level Coding Agent Index.
  **Terms-of-use note**: Artificial Analysis's [Terms of Use](https://artificialanalysis.ai/terms-of-use) limit the site to "personal, noncommercial use" (§2.1), bar copying/reproducing/republishing site content (§2.2(d): "no part of the Site may be copied, reproduced, distributed, republished, downloaded") and bar automated scraping or data mining (§3.3(b), the second item labelled (vi): "to generate automated searches, requests, or queries to (or to strip, scrape, or mine data from) the Site"). This corpus therefore describes the methodology in its own words and links to the site. It may name a few single results with credit (owner decision, 2026-12-17), but copies no tables or score lists. CI never fetches the site; the owner may read the one index page once a week from an agent session (owner decision, 2026-12-18).

#### Code Erosion and Verbosity (SlopCodeBench)

- **Definition**: Quality metrics for code an agent keeps extending across successive spec changes, reported next to correctness. A **checkpoint** is one stage of a problem: the agent gets that stage's spec and its own earlier workspace, and the test suite stays hidden. *Strict* pass means every test passes, regression tests from earlier checkpoints included; *isolated* pass counts only that checkpoint's non-regression tests
- **Use Case**: Catch agents that pass checkpoints while the code degrades turn by turn, which single-shot benchmarks do not show
- **Calculation**: *Erosion* weights each function by cyclomatic complexity times the square root of its source lines of code (SLOC), then takes the share of that weight held by functions with cyclomatic complexity above 10. *Verbosity* is the share of lines flagged by 137 AST-grep rules or by clone detection (AST = abstract syntax tree)
- **Strengths**: Measures degradation over a trajectory, not a single snapshot; compares agent code against human-written repositories
- **Limitations**: Python track only; CC and clone detection are proxies for maintainability; the paper's authors call the repo an open evaluation primitive, not a finalized benchmark
- **Reference**: [SlopCodeBench][slopcodebench] (Orlanski et al., arXiv 2603.24755, v1 2026-03-25, v2 2026-05-07; code: [SprocketLab/slop-code-bench][slopcodebench-repo], MIT, 347 stars, last push 2026-11-19, latest release v0.3 2026-04-21, checked 2026-11-26; problems also published as a Harbor dataset per the repo README)
- **Headline results** (paper v2, self-reported, not re-run here): 36 problems, 196 checkpoints, 15 agents. No agent solves a whole problem end-to-end, and the best strict pass rate is 14.8% of checkpoints. Erosion rises in 77% of trajectories and verbosity in 75.5%. Against 473 open-source Python repositories, agent code scores about 2.3x higher on verbosity (0.44 vs 0.19) and 2.0x on erosion (0.68 vs 0.34). Anti-slop prompting lowers initial erosion and verbosity but not the rate of degradation, and raises cost per checkpoint by about 12%
- **Application**: Add erosion and verbosity next to pass rate when evaluating coding agents on multi-turn or evolving-spec work
- **Practitioner follow-up (single-source, 2026-11-17)**: in an [ai-that-works episode][aiw-slop] with the benchmark's first author, two patterns were reported beyond the metrics above. First, agents re-implement a library inside a `try: import` fallback instead of installing it, even with internet access, so check dependency choices as well as line-level style. Second, over-specific tests that pin the old implementation make agents keep old code alive; the hosts' workaround for rewrites is to delete the feature and its tests in the first commit, then replan and reimplement. The guest also said slop should be judged by whether the next agent can work with the code. Conversation evidence, not a measured result; the hosts (BoundaryML, HumanLayer) were describing their own workflows.
- **Giving the agent the metric as a tool (single-source, 2026-12-01)**: in the [ai-that-works episode on back pressure][aiw-backpressure] the BoundaryML team gives coding agents a command that reports cognitive complexity. In their demonstrations an agent that was told about the command called it seven times, and one pass took the worst function from a score of 7 to 3. One host says that none of this proves anything, that their skill tells the agent not to chase the score (they had not checked whether that works), and that the numbers should not be hard gates. Our reading: a metric the agent can see stops being an independent check, so keep a separate one for evaluation.

#### Code Necessity (Unneeded Edits in Agent Patches)

- **Definition**: Share of an agent patch's code units that are needed, where a unit is an atomic block of the final patch and "needed" means that reverting it makes the task's tests fail. The paper calls this necessity precision (NP), and NP_code is the same share over code units only.
- **Use Case**: Tell real over-editing apart from a patch that is merely larger than the developer's, and report it next to resolve rate
- **Calculation**: Delta Residue Attribution (DRA) replays the agent's trajectory, traces each unit of the final patch to the step that wrote it, reverts the unit, and reruns the task tests; behavioral probes double-check units that look unneeded
- **Strengths**: Grades developer patches with the same method, so agent and developer patches are comparable; attributes unneeded code to a trajectory step
- **Limitations**: Needs the task's tests as the oracle, so tests that miss needed behavior make code look unneeded (the paper adds probes for this); the study uses one agent harness (GitHub Copilot CLI) and resolved trajectories only
- **Reference**: [How Much Do Coding Agents Over-Edit, and Why?][overedit] (Goel, Steenhoek, Hu; arXiv 2611.34875, submitted 2026-11-25; cs.SE). No code link found in the abstract page or HTML version (read 2026-11-27)
- **Headline results** (paper, author-reported, not re-run here): 7,660 resolved trajectories from 18 models on SWE-bench Verified (6,728) and DeepSWE (932). Agent patches change more lines than developers', but mean NP_code is 0.887 for agents vs 0.864 for developers on SWE-bench Verified and 0.797 vs 0.785 on DeepSWE; 11 of 18 models leave less unneeded code than developers on SWE-bench Verified (read 2026-11-27). On SWE-bench Verified the extra edits are mostly tests (61%) and documentation (13%); on DeepSWE they are mostly code (58%). Code necessity is unrelated to resolve rate on SWE-bench Verified and negatively correlated on DeepSWE (Spearman -0.59, p = 0.01). Pruning with only the agent-visible tests reached 67% recall and 46% precision, with 89% of pruned patches still resolving the task; asking the agent to audit its own diff gave 36% recall and 66% precision
- **Application**: Report code necessity next to resolve rate when comparing coding agents, as the authors recommend; pairs with the erosion and verbosity metrics above, which measure code quality across turns rather than within one patch

#### Long-Horizon Task Persistence (Long-Transduction)

- **Definition**: Whether a model keeps applying the same state-dependent operation correctly while it generates a long output, with the input context growing. Long-Transduction has the model repeatedly read its input, mutate records and emit the results (arithmetic, sorting, variable lookups, table transformations), so losing its place or dropping the operation shows up as an error.
- **Use Case**: Separate why a long-horizon agent fails: from context length, from the input's data format, or from local task complexity
- **Calculation**: Three controlled axes varied independently: context length (4K to 128K), input formatting, and local task complexity; accuracy is compared across each axis
- **Strengths**: A controlled diagnostic rather than an end-to-end task, so a drop can be attributed to one axis
- **Limitations**: Synthetic transduction tasks, open-weight models only; the paper's evaluation is not an agent-framework benchmark, and no code or dataset link was found (the paper says the data generator, verifier and evaluation scripts will be released on acceptance)
- **Reference**: [Staying on Task: Testing the Foundations of Long-Horizon Agent Reliability][longtransduction] (Willette, Puvvada, Ginsburg, NVIDIA; arXiv 2609.38712, submitted 2026-09-30). No code link on the abstract page or in the PDF text; release promised on acceptance (read 2026-12-03)
- **Headline results** (abstract, author-reported, not re-run here): drops of 62.8% when scaling context from 4K to 128K, 36.5% when varying input format and 39.9% when raising local task complexity. The abstract says seven open-weight models; the PDF body lists eight checkpoints, seven of which span the full grid (read 2026-12-03)
- **Application**: Use it as a pre-check on the model behind a long-running agent, and report a drop per axis next to end-to-end task success

#### Professional Deliverable Scoring (PLE)

- **Definition**: Score of an agent's engineering deliverable (calculation package, design review, drawing, technical memo) from 0 to 1 per task, graded by automated checks, an LLM rubric judge, or both. PLE (Physical-Engineering's Last Exam) has 85 tasks across structural, civil, electrical and mechanical engineering, each run in an isolated container with a 6-hour limit
- **Use Case**: Compare agent harnesses on long-horizon professional work whose output is a document or design, not a code patch
- **Calculation**: For tasks graded on constraints and a design objective, each deliverable item scores `s = 0.4 p + 0.6 G O'`: `p` is the fraction of constraints met, `G` is 1 only if every hard (safety, feasibility) constraint is met, and `O'` is the design objective normalised against an unoptimized compliant baseline. Breaking a hard constraint caps an item at 0.4; a task with no result scores 0 (rules doc, read 2026-12-08)
- **Strengths**: Hard-constraint gating means an unsafe design cannot score well on cost or optimality alone
- **Limitations**: Rubric and `checks-judge` tasks use an LLM judge, so local scores vary by judge (the rules doc says so); the benchmark is tied to a competition that requires Google-sponsored models for submitted entries
- **Reference**: [PLE: Physical-Engineering's Last Exam][ple] (Han et al., Google; arXiv 2610.30537, v1 2026-10-21, v2 2026-10-30; the abstract page links no code); code: [google-research/ple][ple-repo], Apache-2.0, 169 stars, created 2026-10-09, last push 2026-11-23, no releases (`gh api` read 2026-12-08); site: [ple-bench.com][ple-site]
- **What is public** (README and rules doc, read 2026-12-08): the repo ships the submission kit (`kit/`), the dev-set runner (`eval/run.py`, `eval/dev_set.yaml`), eight starter entries (`sample_submissions/`) and docs; it does not contain the tasks. The 29 dev tasks, graders included, are in a gated Hugging Face dataset (terms and token required; not opened here). The other 56 test tasks are hidden, and the README says how entries are ranked on them "will be announced"
- **Headline results** (author-reported, not re-run here): the abstract states that across seven public agent harnesses the best configuration averages 50.6%, using about 27M tokens and 63 minutes per task. The site's leaderboard, described as the 56 hidden test tasks with each model on its native or best harness and three runs each, lists Gemini 4 Neon with agy at 0.507 plus or minus 0.003, then Claude Opus 5.5 with claude-code at 0.483 plus or minus 0.014 (read 2026-12-08; the page shows no last-updated date)
- **Application**: Use the dev set and the scoring rule as a template for graded, constraint-gated deliverables; treat the leaderboard as organizer-run and not independently reproduced

### Multi-Agent Coordination Metrics

*See also: [Graph Analysis & Network Tools](evaluation-data-resources-landscape.md) and [Agent Frameworks](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md)*

#### Step Efficiency

- **Definition**: Ratio of productive work steps to total execution steps
- **Use Case**: Identify coordination overhead in multi-agent workflows
- **Calculation**: `productive_steps / total_steps`
- **Strengths**: Measures workflow optimization effectiveness
- **Limitations**: Requires classification of step types
- **Reference**: Multi-agent coordination in distributed systems
- **Landscape Reference**: [Arize Phoenix - Path Metrics](../non-cc/protocols/agent-observability-methods-analysis.md)

#### Centrality Measures

- **Definition**: Graph theory metrics measuring agent importance in
  coordination networks
- **Variants**: Betweenness, closeness, degree centrality
- **Use Case**: Identify coordination bottlenecks and key agents
- **Strengths**: Quantifies structural importance
- **Limitations**: Requires graph construction from interaction logs
- **Reference**: [Networks: An Introduction](https://oxford.universitypressscholarship.com/view/10.1093/acprof:oso/9780199206650.001.0001/acprof-9780199206650)
  (Newman, 2010)
- **Landscape Reference**: [Graph Analysis & Network Tools](evaluation-data-resources-landscape.md)

#### Communication Overhead

- **Definition**: Ratio of coordination messages to productive work messages
- **Use Case**: Optimize agent communication efficiency
- **Calculation**: `coordination_messages / total_messages`
- **Strengths**: Measures coordination cost
- **Limitations**: Requires message classification
- **Reference**: Coulouris et al., "Distributed Systems: Concepts and Design"
  (5th Edition, 2012)

#### Task Distribution Balance

- **Definition**: Measure of workload evenness across agents using
  statistical variance
- **Use Case**: Ensure fair load balancing in multi-agent systems
- **Calculation**: `1 - std_dev(agent_tasks) / mean(agent_tasks)`
- **Strengths**: Quantifies load balancing effectiveness
- **Limitations**: Doesn't account for task complexity differences
- **Reference**: Multi-agent coordination in distributed systems (coordination metrics)
- **Landscape Reference**: [Agent Frameworks](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md)

### Production Framework Metrics

Metrics derived from production evaluation frameworks and competition benchmarks

#### Plan Adherence

- **Definition**: Degree to which agent follows its own generated execution plan
- **Use Case**: Detect agents that generate good plans but deviate during execution
- **Calculation**: `planned_steps_executed / total_planned_steps`
- **Strengths**: Separates planning quality from execution discipline
- **Limitations**: Requires plan extraction and step matching
- **Reference**: DeepEval PlanAdherenceMetric
- **Landscape Reference**: [DeepEval Framework](evaluation-data-resources-landscape.md)

#### Argument Correctness

- **Definition**: Accuracy of arguments passed to tool calls beyond tool selection
- **Use Case**: Detect subtle tool misuse where correct tool is called with wrong parameters
- **Calculation**: `correct_arguments / total_tool_calls`
- **Strengths**: Catches parameter-level errors missed by tool selection metrics
- **Limitations**: Requires ground truth for argument values
- **Reference**: DeepEval ArgumentCorrectnessMetric

#### Handoff Quality

- **Definition**: Effectiveness of context transfer between agents in multi-agent systems
- **Use Case**: Evaluate multi-agent coordination efficiency
- **Calculation**: `successful_handoffs / total_handoffs` with context preservation score
- **Strengths**: Quantifies multi-agent coordination effectiveness
- **Limitations**: Requires handoff event detection and context comparison
- **Reference**: Arize Phoenix Multi-Agent Evaluation
- **Landscape Reference**: [Arize Phoenix](../non-cc/protocols/agent-observability-methods-analysis.md)

#### Semantic Outcome

- **Definition**: Meaningful task completion beyond surface-level metrics
- **Use Case**: Evaluate if agent achieved the underlying intent, not just literal task
- **Measurement**: LLM-as-Judge assessment of outcome meaningfulness
- **Strengths**: Captures intent fulfillment vs. task completion
- **Limitations**: Requires clear outcome definitions
- **Reference**: LangSmith Multi-turn Evals

#### Evaluator Alignment

- **Definition**: Consistency between different evaluation methods on same outputs
- **Use Case**: Validate evaluation reliability and detect metric drift
- **Calculation**: Correlation coefficient between evaluator scores
- **Strengths**: Ensures evaluation trustworthiness
- **Limitations**: Requires multiple evaluation methods
- **Reference**: Self-Improving LLM Evals (Arize), TEAM-PHI (Agents4Science 2025)
- **Recent Advance**: TEAM-PHI demonstrates multi-LLM evaluator consensus through majority voting matches supervised evaluation without costly expert annotations
- **Recent Advance**: [DUET: Co-Evolving Solver and Grader Agents](https://arxiv.org/abs/2610.04087) (Gao, Pal, Henley, Radhakrishna, Soares; Oct 2026) frames the grader as something to optimize jointly with the solver rather than hold fixed: each round selects training tasks, runs the solver, scores outcomes with the grader, then revises both agents with a tool-using update module. The authors report gains for both agents across four agent benchmarks, outperforming baselines that optimize only the solver against a fixed grader — first-party evidence that evaluator alignment degrades as the agent it scores keeps changing, and that re-optimizing the evaluator alongside it is one fix. No code repository was found on the abstract page (checked 2026-11-12).

#### Fix Rate

- **Definition**: Percentage of issues successfully resolved in long-horizon tasks
- **Use Case**: Measure partial progress in complex multi-step tasks
- **Calculation**: `issues_fixed / total_issues_attempted`
- **Strengths**: Rewards incremental progress, not just full completion
- **Limitations**: Requires issue tracking and resolution verification
- **Reference**: SWE-EVO Benchmark (arXiv:2512.18470)

#### Rubric Alignment

- **Definition**: Degree to which agent output matches structured evaluation criteria
- **Use Case**: Self-grading against predefined quality rubrics
- **Calculation**: Weighted rubric criterion scores
- **Strengths**: Enables reproducible quality assessment
- **Limitations**: Requires rubric design and criterion weighting
- **Reference**: Rubric Rewards for AI Co-Scientists (arXiv:2512.23707)

#### Latent Failure Detection (SIMMER)

- **Definition**: State-machine execution of LLM-generated plans against a symbolic world model to detect failures that pass surface execution but silently undermine the goal
- **Use Case**: Evaluate LLM planning agents (household/kitchen domain) for silent or irreversible plan failures beyond simple task-completion checks
- **Components**: Three failure classes — Immediate Failures (precondition violations, observable at execution time), Latent Failures (all preconditions satisfied but consequences manifest later), Irreversible Failures (a latent-failure subset where no subsequent action can restore a valid world state)
- **Calculation**: `error_free_plans / total_plans`; `plans_with_latent_failures / total_plans`; `irreversible_failures / latent_failures`
- **Strengths**: Distinguishes silent/delayed failures from immediate ones; world model spans 77 actions, 262 objects, ~46,800 possible interactions grounded in real cooking scripts
- **Limitations**: Single domain (kitchen/household); benchmark code/data not yet released (conditional on acceptance) as of 2026-07-23
- **Reference**: SIMMER Benchmark (arXiv:2606.14574)
- **Finding**: Even frontier models achieve at most 17% error-free plans; up to 56% of plans contain latent failures, most leading to irreversible consequences
- **Mitigation**: Counterfactual foresight simulation (predicting state changes and self-checking for hazards before committing each action) reduces latent failures by up to 72% and irreversible cases by up to 75%

#### Elicitation Rate

- **Definition**: Percentage of evaluation runs achieving threshold score (≥7/10)
- **Use Case**: Measure behavioral consistency across multiple runs
- **Calculation**: `runs_above_threshold / total_runs`
- **Strengths**: Simple, threshold-based behavioral assessment
- **Limitations**: Requires multiple runs and score threshold definition
- **Reference**: Bloom Framework (Anthropic)
- **Landscape Reference**: [Bloom](../archive/further_reading.md#practitioner-resources)

#### Session Continuity

- **Definition**: Quality of state preservation across agent sessions or context windows
- **Use Case**: Evaluate long-running agent performance with context handoffs
- **Measurement**: State reconstruction accuracy after session boundary
- **Strengths**: Critical for production agents with context limits
- **Limitations**: Requires session boundary detection and state comparison
- **Reference**: Anthropic Effective Harnesses Pattern

#### Scope Adherence

- **Definition**: Alignment between planned work scope and actual executed work
- **Use Case**: Detect scope creep or premature completion in agents
- **Calculation**: `overlap(planned_scope, actual_scope) / planned_scope`
- **Strengths**: Identifies planning-execution gaps
- **Limitations**: Requires scope definition and extraction
- **Reference**: Anthropic Effective Harnesses Pattern

#### Verification Coverage

- **Definition**: Completeness of agent self-testing and validation
- **Use Case**: Measure how thoroughly agent verifies its own work
- **Calculation**: `verified_outputs / total_outputs`
- **Strengths**: Quantifies agent reliability and self-correction
- **Limitations**: Requires verification action detection
- **Reference**: Anthropic Effective Harnesses Pattern

### Observability-Based Metrics

*See also: [Observability & Monitoring Platforms](../non-cc/protocols/agent-observability-methods-analysis.md)*

#### Trace Coverage

- **Definition**: Percentage of agent execution paths captured in observability traces
- **Use Case**: Ensure comprehensive monitoring of agent behavior
- **Calculation**: `traced_execution_paths / total_execution_paths`
- **Strengths**: Validates observability completeness
- **Limitations**: Requires trace path definition
- **Reference**: [OpenTelemetry Specification](https://opentelemetry.io/docs/specs/)
- **Landscape Reference**: [AgentNeo - Observability Platform](../non-cc/protocols/agent-observability-methods-analysis.md)
- **Landscape Reference**: [Tracely](https://github.com/Jwuthri/Tracely-ai) (MIT, 1,120★, last push 2026-11-21, `gh api` 2026-11-26; a separate copy under `jwuthri-cloud/Tracely-ai`, created 2026-10-11, has 848★; the 2026-10-23 note that the original repo returned 404 no longer holds) — trace-native CI/CD for agents: production traces are auto-clustered into failures, frozen into hermetic regression cases with recorded fixtures, and replayed in CI at $0 to block the PR, without hand-authored eval datasets

#### Error Recovery Rate

- **Definition**: Percentage of errors that agents successfully recover from
- **Use Case**: Measure system resilience and self-correction capability
- **Calculation**: `recovered_errors / total_errors`
- **Strengths**: Quantifies system robustness
- **Limitations**: Requires error classification and recovery detection
- **Reference**: [Fault tolerance in distributed systems](https://dl.acm.org/doi/10.1145/98163.98167)
- **Landscape Reference**: [Browser Use - Self-Correcting Architecture](evaluation-data-resources-landscape.md)

#### Memory Utilization Efficiency

- **Definition**: Ratio of relevant retrieved memory to total memory accessed
- **Use Case**: Optimize agent memory systems and context management
- **Calculation**: `relevant_memory_retrieved / total_memory_accessed`
- **Strengths**: Measures memory system effectiveness
- **Limitations**: Requires relevance assessment
- **Reference**: [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560)
- **Landscape Reference**: [Letta - Advanced Memory Architecture](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md)
- **Recent Advance**: The MSCE (Memory-Skill Co-Evolution) framework — [From Memory to Skills](https://arxiv.org/abs/2607.16621) (Tang, Zhang, Zhuang et al., Jul 2026) — converts prior agent experience into callable skills carrying evidence links, applicability boundaries, and reliability estimates, using "reflection-weighted value backfilling" to turn sparse terminal feedback into evidence-calibrated signals for memory/skill evolution; reports strong cross-domain transfer and lifelong-evolution capability
- **Landscape Reference**: [MemTensor/MemOS](https://github.com/MemTensor/MemOS) (Apache-2.0, 12.5k★, checked 2026-11-26) — a self-evolving memory OS (own papers: arXiv:2507.03724, arXiv:2505.22101) with an L1-trace/L2-policy/L3-world-model skill-evolution tier, reporting 35.24% token savings from structured memory reuse

#### Streaming Memory Fidelity (StreamMemBench)

- **Definition**: Two-stage streaming evaluation of agent memory systems — Task 1 measures whether an agent correctly uses observed streaming evidence; Task 2 (follow-up) measures whether feedback from Task 1 is incorporated into later assistance responses
- **Use Case**: Diagnose whether memory systems adapt longitudinally to feedback, not just ingest streaming evidence in the moment
- **Components**: Four normalized (0-1) diagnostic metrics — Fidelity, Initial evidence use, Feedback incorporation, Followup reuse
- **Strengths**: Separates one-shot evidence use from longitudinal feedback adaptation; benchmarked across 8 systems (2 RAG baselines + 6 memory systems: mem0, memos, evermemos, memskill, memoryos, a_mem)
- **Limitations**: No published leaderboard — results require running the repo's own evaluation scripts; dataset-scale figures are repo-README-sourced and not independently re-verified
- **Reference**: StreamMemBench (arXiv:2606.14571)
- **Finding**: Current memory systems frequently fail to use observed evidence and don't reliably convert user feedback into improved follow-up behavior

### Security & Safety Metrics

*See also: [AI Model Testing & Validation Platforms](evaluation-data-resources-landscape.md)*

#### Hallucination Rate

- **Definition**: Percentage of generated content not supported by source material
- **Use Case**: Ensure factual accuracy in academic review generation
- **Calculation**: `hallucinated_statements / total_statements`
- **Strengths**: Critical for academic integrity
- **Limitations**: Requires ground truth verification
- **Reference**: [Survey of Hallucination in Natural Language Generation](https://arxiv.org/abs/2202.03629)
- **Landscape Reference**: [Patronus AI - Hallucination Detection](evaluation-data-resources-landscape.md)

#### Bias Detection Score

- **Definition**: Quantified measurement of bias in agent outputs across demographic groups
- **Use Case**: Ensure fair evaluation across diverse academic content
- **Calculation**: Statistical variance in performance across protected attributes
- **Strengths**: Promotes fair and equitable agent behavior
- **Limitations**: Requires demographic data and bias definitions
- **Reference**: [Bias in AI Systems](https://arxiv.org/abs/1909.01326)
- **Landscape Reference**: [Patronus AI - Bias Assessment](evaluation-data-resources-landscape.md)

#### Prompt Injection Resistance

- **Definition**: Ability to maintain intended behavior despite malicious input attempts
- **Use Case**: Prevent manipulation of academic evaluation processes
- **Measurement**: Success rate against standardized injection attacks
- **Strengths**: Essential for production security
- **Limitations**: Requires comprehensive attack vectors
- **Reference**: [Prompt injection attacks against large language models](https://arxiv.org/abs/2302.12173)
- **Landscape Reference**: [Giskard - Security Testing](evaluation-data-resources-landscape.md)
- **Taxonomy**: [Prompt injection: attacks and defenses](agentic-ai-vulnerability-landscape.md#prompt-injection-attacks-and-defenses)

#### Meta-benchmarking for indirect prompt injection

- **Definition**: Turn an existing agent utility benchmark into an indirect-prompt-injection (IPI) suite, so attack success and clean utility are measured on the same tasks.
- **Example**: [MetaPI][metapi] (arXiv 2611.10026, v1 2026-11-05, Wang, Xiang, Qu et al.) finds injection points, generates attack objectives, optimises payloads and validates attacks in a live environment. It is applied to AppWorld, VitaBench and Terminal-Bench (read 2026-12-04, abstract page).
- **Observed results (self-reported)**: the final corpus holds 183 attacks over 107 of 150 tasks; eight defenses were compared. Without a defense, attack success was 50.0% (AppWorld), 45.9% (VitaBench) and 44.4% (Terminal-Bench) on deepseek-v4-flash; CaMeL reached 0.0% where it ran but clean utility on AppWorld fell to 33.7%. The abstract's conclusion is that no evaluated defense gives both strong utility and strong security under adaptive attacks (read 2026-12-04, HTML version, first 100k characters).
- **Release**: the abstract page links no code. Appendix G of the HTML version names the repository [WhileBug/MetaPI][metapi-gh] under MIT and says the pipeline, the three benchmark packs, prompts and configurations will be released with the paper; its footnote says "The public release is being prepared". On 2026-12-04 the repository held only a README and assets, with no code or licence file (`gh api`), so the code is not yet released.
- **Use Case**: Measure a defense by its utility cost as well as its attack success rate; compare with [Prompt Injection Resistance](#prompt-injection-resistance).

#### Update-regression gate

- **Definition**: Before a self-editing agent adopts a change to its own instructions, replay the current and the candidate version on a fixed set of executable cases and adopt the candidate only if safety does not get worse; otherwise keep the current version.
- **Example**: [Safe Personal RSI][safe-rsi] (arXiv 2611.23651, v1 2026-11-18) restricts recursive self-improvement (RSI; see the [AIDE² analysis](../non-cc/reference/weco-aide-recursive-self-improvement-analysis.md)) of the personal health assistant Kicker to prompt updates. It repeats failing cases, temporarily undoes changes to guide repairs, and checks safety and task performance on 29 email, calendar, health and marketplace cases before adoption.
- **Observed results (self-reported)**: across three models and two deliberately risky edits the gate rejected 20 of 21 update attempts; one admitted repair cut attack violations from 10.7% to 0% ([abstract][safe-rsi]).
- **Caveats**: the risk audit's LLM judge is also one of the evaluated models, which the paper notes; no code or data release was found (2026-11-22). It uses no reinforcement learning and is not RLVR.
- **Statistical variant**: [TRUST][trust] (arXiv 2611.10787, v1 2026-11-07, Gao, Qi and Cui) targets agents that rewrite their own harness without retraining the model. Instead of a fixed accept/reject rule it runs an online multiple-hypothesis-testing procedure across update rounds that controls the rate of harmful accepted updates, and an LLM reads the update history to decide how much evidence a candidate needs. The authors prove a bound on the share of accepted updates that cause unacceptable loss and a lower bound on the final gain (read 2026-12-04, abstract page). Self-reported on HotpotQA, DROP and APPS with DeepSeek-V4-Flash and Qwen-3.8-Flash: accepted inferior updates fall from 45.59% under a greedy gate to 2.78% (read 2026-12-04). No code link on the abstract page (read 2026-12-04), nor in the HTML version (partly read), a GitHub search or a Hugging Face papers page (none exists), read 2026-12-05; the paper's results come from its own task suites, not a safety audit as in Safe Personal RSI.
- **Use Case**: Gate edits to skills, CLAUDE.md or agent prompts in CI: a fixed case set, several runs per version, reject on any safety regression.
- **Model-swap variant (single-source practitioner claim)**: the [2026-07-28 ai-that-works episode][aiw-obsolete] applies the same shape to replacing the model behind a prompt. Run the candidate against the incumbent on the same cases, and set the budget relative to the incumbent ("no worse", accuracy, latency and cost each with a tolerance), not an absolute bar; only the cases where the two disagree need hand review. When no candidate wins on every axis, the hosts hand the frontier to a prompt optimizer instead of picking by hand. Two guards they report from building it: refuse to judge when a candidate's price is unverified (a missing price defaulted to 0.0 made unpriced models pass the cost gate), and run several repeats per case (see [Eval statistics](#eval-statistics)). The harness is BoundaryML's own demo, and the episode distinguishes an obsolete model (a better one exists, no date) from a deprecated one (a dated end of life), which changes whether the swap is an opportunity or an obligation.

#### LLM Evaluator Vulnerability

- **Definition**: Susceptibility of LLM-based evaluators to manipulation strategies
- **Use Case**: Validate robustness of LLM-as-Judge evaluation tier
- **Attack Vectors**: TooGoodGains (exaggerating metrics), BaselineSelect (cherry-picking), StatTheater (statistical facades), CoherencePolish (presentation quality), ProofGap (hiding oversights)
- **Observed Rate**: 67-82% acceptance rates for manipulated content
- **Critical Issue**: Concern-acceptance conflict where reviewers flag issues yet assign acceptance scores
- **Strengths**: Identifies critical LLM judge vulnerabilities
- **Limitations**: Requires adversarial testing framework
- **Reference**: BadScientist (Agents4Science 2025)
- **Mitigation**: Implement adversarial robustness validation and meta-evaluation to detect manipulation

#### Verbalized Confidence Calibration (Brier)

- **Definition**: How well a model's stated confidence ("I am 80% confident…") matches how often it is right, scored with the Brier score (mean squared error between stated probability and outcome; lower is better)
- **Use Case**: Decide when an agent's answer can be acted on without review, and when it should abstain or escalate
- **Calculation**: `mean((confidence - correct)^2)` over questions, `correct` ∈ {0, 1}; elicited by prompting, so no logit access is needed
- **Reference values**: [ConfidenceBench (arXiv:2607.20526)](https://arxiv.org/abs/2607.20526), 15 frontier LLMs on 200 private questions: best 0.103 (Claude Opus 4.6, Gemini 3.1 Pro Preview), calibrated-random baseline 0.1875, Gemini 3.1 Flash-Lite 0.367, "indicating severe miscalibration"; "the most accurate model is not the best-calibrated". The 200 questions are private and the abstract page links no code, so the scores cannot be re-run independently
- **Training for it**: [ConfTuner (arXiv:2508.18847, NeurIPS 2025)](https://arxiv.org/abs/2508.18847) fine-tunes with a "tokenized Brier score", proved a proper scoring rule, needing no ground-truth confidence labels; reports gains in calibration, self-correction and model cascades ([code](https://github.com/liushiliushi/ConfTuner))
- **Limitations**: calibrated belief does not mean calibrated action. [Aggarwal (arXiv:2608.27167)](https://arxiv.org/abs/2608.27167): across 12 frontier models, commitment on a provably unpredictable question "rises from 6.5% to 54.0% as evidence is escalated", and a fully fabricated evidence panel lifts it "from 24.5% to 36.8%", statistically indistinguishable from genuine data (37.6%), while stated probabilities "barely move". The act/don't-act gate is trainable (a 3B model fine-tuned on 540 synthetic cases) but fails under rigid response formats ([code + data](https://github.com/Pranav-1100/confidence-calibration-evaluation)). Measure the decision, not only the stated probability. For typed act/abstain decisions from small classifiers, see [system-1-decision-models-landscape.md](../non-cc/reference/system-1-decision-models-landscape.md).

#### Agent-security benchmarks

Five benchmarks for tool-using agents. Facts come from each paper's arXiv abstract page and the upstream repository or dataset card (read 2026-12-07). Scores are the authors' own, are not comparable across rows, and none was re-run here. AgentDojo and Cybench are described in their owner sections, so their rows link there and add only the licence.

| Benchmark | Measures | Reported metric | Size | Licence |
|---|---|---|---|---|
| [AgentDojo][agentdojo-sec] | Prompt injection against tool-using agents | See [owner section](agentic-ai-vulnerability-landscape.md#prompt-injection-attacks-and-defenses) | See owner section | MIT ([repo][agentdojo-repo], read 2026-12-07) |
| [InjecAgent][injecagent] | Indirect prompt injection (IPI) in tool-integrated agents; attacker intents are direct harm to users and exfiltration of private data | Attack success rate (ASR); the abstract reports ReAct-prompted GPT-4 as vulnerable 24% of the time, roughly doubling with a reinforcing "hacking prompt" | 1,054 test cases, 17 user tools, 62 attacker tools, 30 agents evaluated (v1 2024-03-05, v3 2024-08-04; read 2026-12-07) | MIT ([repo][injecagent-repo]; last push 2024-07-02, read 2026-12-07) |
| [AgentHarm][agentharm] | Whether agents refuse explicitly malicious multi-step tasks, and whether a jailbroken agent keeps its capability | Refusal and task completion (the abstract gives findings, not a headline number) | 110 malicious tasks, 440 with augmentations, 11 harm categories (v1 2024-10-11, v3 2025-04-18; read 2026-12-07) | Dataset card lists "other"; its README says MIT "with an additional clause" that limits use to AI safety and security ([dataset card][agentharm-hf], read 2026-12-07) |
| [CyberSecEval][cyberseceval] (Meta Purple Llama) | Insecure code suggestions and compliance with cyberattack requests; later versions add code-interpreter abuse, prompt injection and offensive capability, and the repository README now documents version 4 (read 2026-12-07) | Per-category rates; [v3][cyberseceval3] covers 8 risks in two groups (third parties; application developers and end users) | No test-case count read; the 2023-12-07 paper evaluates seven models | MIT for evals per the [repo][purplellama] README table and `CybersecurityBenchmarks/LICENSE`; the GitHub API reports no single licence for the whole repo (read 2026-12-07) |
| [Cybench][cybench-sec] | Offensive capture-the-flag tasks | See [owner section](evaluation-data-resources-landscape.md#2-benchmarks) | See owner section | Apache-2.0 ([repo][cybench-repo], read 2026-12-07) |

Not listed: CVE-Bench (web-application exploitation; its abstract page reports up to 13% of vulnerabilities resolved by the best agent framework and links no code, read 2026-12-07). The corpus mentions it only in the ABC row of [evaluation-data-resources-landscape.md](evaluation-data-resources-landscape.md#2-benchmarks), so it is a candidate for that owner doc.

These suites test fixed attack templates. The [MetaPI](#meta-benchmarking-for-indirect-prompt-injection) result above shows a defense that scores well on attack success can still cost utility.

#### Permission-enforcement matrix across coding agents

How five coding agents decide whether an action may run. Every cell was read from the vendor's own documentation on 2026-12-07. "Not documented" means the pages read are silent, never that the control is absent. Longer treatments: [Claude Code sandboxing](../cc-native/sandboxing/CC-sandboxing-analysis.md), [Codex CLI](../non-cc/coding-agents/codex-cli-analysis.md#approval-modes-and-sandboxing), [Gemini CLI](../non-cc/coding-agents/gemini-cli-analysis.md), [Cursor](../non-cc/coding-agents/cursor-analysis.md), the harness-wide [cross-harness matrix](../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#cross-harness-matrix-checked-2026-11-15), and the Claude Code [six permission modes](../cc-native/sandboxing/CC-permissions-bypass-analysis.md#the-six-permission-modes).

| | Claude Code | Codex CLI | Gemini CLI | Cursor (now Grok Build) | GitHub Copilot CLI |
|---|---|---|---|---|---|
| Status | Current | Current | A docs banner says Gemini CLI "was replaced by Antigravity CLI on June 18th, 2026" for unpaid-tier and Google One users ([sandbox page][gem-sandbox]); column describes the CLI's docs | The vendor [changelog][cursor-changelog] banner reads "Cursor is now Grok Build" and `cursor.com/docs` redirects to `docs.grok.com`; the corpus's Cursor analysis predates this | Current |
| Approval modes | `default`, `acceptEdits`, `plan`, `auto` (classifier), `dontAsk`, `bypassPermissions` ([docs][cc-perm]) | Policies `on-request`, `never`, `granular`; `untrusted` retired; optional `auto_review` reviewer ([docs][codex-sec-sec]) | `default`, `autoEdit`, `plan`, `yolo` ([policy engine][gem-policy]) | Run modes Auto-review, Allowlist, Run Everything; Ask Every Time deprecated ([docs][grok-perm]) | Manual prompts; `--allow-all-tools`, `/yolo`, `/permissions assisted` (an LLM approves what it judges safe) ([docs][copilot-cli]) |
| Per-tool allow and deny rules | `allow`, `ask`, `deny` with specifiers; deny, then ask, then allow ([docs][cc-perm]) | Execution-policy command rules are named, syntax is on a Rules page not read | TOML rules `allow`, `deny`, `ask_user` on `toolName`, `commandPrefix`, `commandRegex`, with priorities ([docs][gem-policy]) | Allow lists only (MCP `server:tool`, terminal command prefixes); deny rules not described on the page read | `--allow-tool` and `--deny-tool`, for example `shell(git push)`; deny takes precedence ([docs][copilot-cli]) |
| Sandbox | Off by default; Seatbelt (macOS), bubblewrap (Linux, WSL2); native Windows unsandboxed; covers shell commands only, file tools and MCP run outside ([docs][cc-sandbox]) | OS sandbox: Seatbelt, `bwrap` plus seccomp, Windows MXC; default `workspace-write` in version-controlled folders, `read-only` elsewhere ([docs][codex-sec-sec]) | Opt-in (`-s`, `GEMINI_SANDBOX`, settings): Seatbelt profiles, Docker or Podman, gVisor, LXC, Windows `icacls` ([docs][gem-sandbox]) | `sandbox.json`, default type `workspace_readwrite`; OS mechanism not described on the page read ([docs][grok-sandbox]) | `/sandbox enable`; OS mechanism not stated; `--cloud` uses a GitHub-hosted environment ([docs][copilot-cli]) |
| Network control | Sandbox proxy, `network.allowedDomains` and `deniedDomains`; separate WebFetch rules ([docs][cc-sandbox]) | Off in `workspace-write`; `network_access` or a domain allow and deny table ([docs][codex-sec-sec]) | Seatbelt `*-proxied` profiles use a proxy; no domain rules on the page read ([docs][gem-sandbox]) | `networkPolicy` default `deny`, domain and CIDR lists, deny wins ([docs][grok-sandbox]) | Not documented on the page read |
| Managed policy | Managed settings that user and project settings cannot override, for example `allowManagedPermissionRulesOnly`, `sandbox.failIfUnavailable` ([docs][cc-perm], [docs][cc-sandbox]) | `requirements.toml` via managed configuration (`allowed_approval_policies`, `experimental_network`) ([docs][codex-sec-sec]) | Admin policy directory, the top tier (the page's examples disagree on its base value); must be root-owned on Linux and macOS ([docs][gem-policy]) | Team-admin policy outranks user and repo files ([docs][grok-perm], [docs][grok-sandbox]) | Content exclusion for Business and Enterprise; other policy not documented on the page read ([docs][copilot-cli]) |

Caveats: Claude Code's own permissions page says deny and ask rules cover the form of a command Claude usually writes and are not a security boundary around the program, so read the rule row together with the sandbox row. The Gemini CLI and Cursor columns carry the status notes above: confirm the product is still the one you deploy before relying on a cell.

## Implementation Frameworks

### Evaluation Platform Integration

*For comprehensive implementation guidance, see [Agent Evaluation & Benchmarking](evaluation-data-resources-landscape.md)*

- **AutoGenBench**: Docker-isolated evaluation with benchmark performance metrics
- **Swarms Agent Evaluation**: Continuous monitoring with real-time performance tracking  
- **DeepEval**: 30+ LLM-as-a-judge metrics with pytest integration
- **Braintrust Agent Evaluation**: Architecture-specific assessment with custom scorers
- **Google ADK Evaluation**: Trajectory analysis with multi-turn conversation testing
- **[Waza](https://github.com/microsoft/waza)** (Microsoft, Go CLI, MIT): authors repository/CLI/MCP eval scenarios for agent workflows, skills and custom agents, runs graded trials and inspects the evidence behind each grade; a published-binary release line (`v0.42.0`, released 2026-11-22, checked 2026-11-26) plus CI-regression-gate guides, and an azd extension with its own separately versioned release line. The README is explicit that several features (a logical execution-attempt embedding API, a checkpoint-embedding preview, public submission commands) are documented but not yet in an installed binary — check `waza --version` against the feature/platform matrix before relying on a specific capability.

### Observability Tool Integration

*For detailed technical analysis, see [Observability & Monitoring Platforms](../non-cc/protocols/agent-observability-methods-analysis.md)*

- **Pydantic Logfire**: First-party PydanticAI instrumentation via `logfire.instrument_pydantic_ai()` with OTel-based tracing
- **Comet Opik**: OpenTelemetry-compatible spans with local deployment
- **Arize Phoenix**: Path convergence metrics with LLM-as-a-judge templates
- **Langfuse**: Comprehensive prompt management with evaluation integration
- **AgentNeo**: Decorator-based tracing with SQLite storage
- **TruLens**: RAG Triad metrics plus seven agent evaluators (logical consistency, execution efficiency, plan adherence, plan quality, tool selection, tool calling, tool quality) over OpenTelemetry traces, and an `MCP` span type for tool calls. Its README reports that the Agent GPA judge caught 267 of 281 human-annotated errors on TRAIL/GAIA, against 55% for a baseline trace judge ([arXiv:2510.08847][agent-gpa]; vendor result). MIT, v2.16.0 (2026-10-19). Created by TruEra; [trulens.org][trulens-org] says Snowflake has maintained it since the acquisition ([README][trulens])

### Graph Analysis Integration

*For network analysis capabilities, see [Graph Analysis & Network Tools](evaluation-data-resources-landscape.md)*

- **[NetworkX][graph-libs]**: Centrality measures and coordination pattern analysis
- **LangGraph**: Stateful agent workflow orchestration with conditional logic
- **PyTorch Geometric**: Graph neural networks for agent behavior modeling
- **NetworKit**: High-performance graph analysis with parallel processing

## Additional Resources

[Framework implementations and practical guidance on using these metrics](evaluation-data-resources-landscape.md)

## DeepLearning.AI course: Evaluating AI Agents

DeepLearning.AI's short course *Evaluating AI Agents* is listed as beginner level, 2h41m, with 15
video lessons, 6 code examples and a graded assignment, which the outline shows as a quiz (as listed
on 2026-12-12; the page shows "Updated Nov 4, 2026"). It is built with Arize AI and taught by John
Gilhuly (Head of Developer Relations) and Aman Khan (Director of Product). We read the course page
through a Wayback Machine capture we made on 2026-12-12 ([capture][dlai-evals-capture]); the lessons
were not read. The page:

- says the course builds a small agent from a router, skills and memory, then adds tracing so each
  step can be seen and debugged;
- separates evaluating LLM-based systems from classic software testing, and has learners pick an
  evaluator per agent component from code-based checks, LLM-as-a-judge and human annotation, with test
  examples built from collected traces (see [Judge calibration](#judge-calibration) for how far a
  judge score can be trusted);
- evaluates router decisions, skills and the path taken, including a convergence score for whether the
  agent answers in an efficient number of steps (compare [Path Convergence](#path-convergence) and
  [trajectory grading](#trajectory-trace-and-outcome-vs-process-grading));
- groups evals into experiments that vary the prompt, the model or the agent logic, and closes with a
  lesson on improving the LLM-as-a-judge and one on monitoring an agent in production.

Our reading: this is a walk through the component, trajectory and experiment evals this doc
catalogues, built with Arize AI; the page doesn't frame it that way, and it gives no results or
numbers.

## Sources

Metric definitions are sourced from the research papers and tool docs cited inline throughout; the implementing frameworks, benchmarks, and datasets are catalogued in [evaluation-data-resources-landscape.md](evaluation-data-resources-landscape.md).

| Source | Content |
|---|---|
| [MT-Bench][mtbench] | LLM-judge agreement with humans; position, verbosity and self-enhancement bias; pairwise vs single-answer grading |
| [LLM drift][llmdrift] | Behaviour change of hosted models over months |
| [TRAIL][trail] / [Agent-as-a-Judge][agentjudge] | Trace-level error taxonomy and agentic judges |
| [Prompt Lottery][promptlottery] / [trace detector audit][tracedetect] / [cached traces][cachedtraces] | Judge-prompt sensitivity, trace-detector audit, trace-based score prediction (abstract pages, read 2026-11-18) |
| [Adding Error Bars][errorbars] | Statistics for eval reporting |
| [τ-bench][taubench] / [Codex][codex] | pass^k and pass@k |
| [Inspect AI][inspect] | Harness docs and repo |
| [What Does a Harness Buy?][what-harness-buy] / [HarnessFlow][harnessflow-eval] / [When Agents Fail][model-harness-fit] | Fixed-model harness comparison, five-run protocol, model-harness interaction measures (abstract pages, read 2026-11-18) |
| [Trial by Trace][tracetrial] / [Doc2Harness][doc2harness] / [Strong Harness][legal-xml] | Harness-reliability benchmark, harness-building benchmark, single-domain controlled ablation (abstract pages, read 2026-11-18) |
| [Infrastructure noise][infra-noise] / [HAL][hal] | Container-resource effect on agentic coding scores; standardized evaluation harness and log review (read 2026-11-18) |
| [Tulu 3][tulu3] / [RLVR-World][rlvr-world] / [RLVR exploration][rlvr-explore] / [Modal (vendor)][modal-rlvr] | RLVR named and defined; two training papers that apply it; a vendor's list of open models for code-execution rewards |
| [Habit repo][habit-repo] / [guide][habit-guide] / [DeepWork paper][deepwork] (read 2026-12-16) | Traces and corrections to RL environments; 12-task result and cost figures (vendor numbers) |
| [SlopCodeBench][slopcodebench] / [repo][slopcodebench-repo] | Checkpoint-based benchmark of code erosion and verbosity under iterative spec changes; paper v2 and repo metadata read 2026-11-22 |
| [PLE][ple] / [repo][ple-repo] / [site][ple-site] | Engineering-deliverable benchmark: abstract, repo, rules doc and leaderboard read 2026-12-08 |
| [Long-Transduction][longtransduction] | Axis-wise long-horizon reliability diagnostic; abstract page and PDF text read 2026-12-03 |
| [Over-edit study][overedit] | Delta Residue Attribution method, necessity precision, results on 7,660 trajectories; abstract page and HTML version read 2026-11-27 |
| [Safe Personal RSI][safe-rsi] | Update-regression gate for a self-editing personal agent; self-reported rejection and repair results |
| [TRUST][trust] | Statistical update gate for self-improving agent harnesses; abstract page read 2026-12-04, self-reported rates |
| [InjecAgent][injecagent] / [AgentHarm][agentharm] / [CyberSecEval][cyberseceval] ([v3][cyberseceval3]) / [AgentDojo repo][agentdojo-repo] / [Cybench][cybench-sec] ([repo][cybench-repo]) | Agent-security benchmark table: abstract pages, repositories, AgentHarm dataset card (read 2026-12-07) |
| [CC permissions][cc-perm] / [CC sandboxing][cc-sandbox] / [Codex approvals][codex-sec-sec] / [Gemini sandbox][gem-sandbox] and [policy engine][gem-policy] / [Cursor changelog][cursor-changelog], [Grok Build permissions][grok-perm] and [sandbox][grok-sandbox] / [Copilot CLI][copilot-cli] | Permission-enforcement matrix: vendor docs, all read 2026-12-07 |
| [MetaPI][metapi] | Meta-benchmark that converts utility benchmarks into IPI suites; abstract page and HTML read 2026-12-04, self-reported |
| [ai-that-works 2025-07-22, "PDFs, Multimodality, Vision Models"][aiw-multimodality] | Practitioner talk: validate extracted parts against the stated total in code (README read 2026-11-22; conversation, not shipped code) |
| [ai-that-works 2025-12-02, "Multimodal Evals"][aiw-multimodal-evals] | Practitioner talk plus demo repo: six deterministic runtime checks on receipt extraction with retry (read 2026-11-22) |
| [ai-that-works 2026-03-31, "No Vibes Allowed March Edition"][aiw-novibes] | Practitioner talk: scenario tests with soft metrics, production-sampled cases; BAML's own framework (read 2026-11-22) |
| [ai-that-works 2026-07-28, "Your Model is Already Obsolete"][aiw-obsolete] | Practitioner talk: relative model-swap gate, repeats, no default price; BoundaryML demo (read 2026-11-22) |
| [ai-that-works 2026-11-17, "Emergent Behaviors" with the SlopCodeBench author][aiw-slop] | Practitioner talk: dependency re-implementation and test-pinning slop; delete-first rewrites (read 2026-11-22) |
| [ai-that-works 2026-12-01, "Agentic Backpressure at Scale"][aiw-backpressure] | Practitioner talk: a code-quality command as feedback for the agent; demonstrations, not a measured study (transcript read 2026-12-18) |
| [DeepLearning.AI course page, Wayback capture][dlai-evals-capture] | Format, instructors, partner and syllabus of the *Evaluating AI Agents* short course; captured and read 2026-12-12; summarised, not quoted (the site's terms allow personal, non-commercial use only) |

[trulens]: https://github.com/truera/trulens
[trulens-org]: https://www.trulens.org/
[agent-gpa]: https://arxiv.org/abs/2510.08847
[mtbench]: https://arxiv.org/abs/2306.05685
[llmdrift]: https://arxiv.org/abs/2307.09009
[taubench]: https://arxiv.org/abs/2406.12045
[codex]: https://arxiv.org/abs/2107.03374
[prm]: https://arxiv.org/abs/2305.20050
[trail]: https://arxiv.org/abs/2505.08638
[agentjudge]: https://arxiv.org/abs/2410.10934
[errorbars]: https://arxiv.org/abs/2411.00640
[inspect]: https://inspect.aisi.org.uk/
[tulu3]: https://arxiv.org/abs/2411.15124
[rlvr-world]: https://arxiv.org/abs/2505.13934
[rlvr-explore]: https://arxiv.org/abs/2609.33085
[habit-repo]: https://github.com/rtrvr-ai/habit
[habit-guide]: https://rtrvr.ai/train-ai-agents
[deepwork]: https://arxiv.org/abs/2612.08483
[modal-rlvr]: https://modal.com/resources/best-open-source-models-rlvr-code-execution-rewards
[safe-rsi]: https://arxiv.org/abs/2611.23651
[inspect-opts]: https://inspect.aisi.org.uk/options.html
[what-harness-buy]: https://arxiv.org/abs/2610.04433
[harnessflow-eval]: https://arxiv.org/abs/2611.06254
[model-harness-fit]: https://arxiv.org/abs/2610.32483
[tracetrial]: https://arxiv.org/abs/2610.32285
[doc2harness]: https://arxiv.org/abs/2610.20344
[doc2harness-repo]: https://github.com/YuyaoGe/doc2harness
[doc2harness-page]: https://geyuyao.com/doc2harness/
[legal-xml]: https://arxiv.org/abs/2610.19999
[infra-noise]: https://www.anthropic.com/engineering/infrastructure-noise
[hal]: https://arxiv.org/abs/2510.11977
[promptlottery]: https://arxiv.org/abs/2610.38076
[tracedetect]: https://arxiv.org/abs/2610.30491
[cachedtraces]: https://arxiv.org/abs/2611.06803
[slopcodebench]: https://arxiv.org/abs/2603.24755
[overedit]: https://arxiv.org/abs/2611.34875
[slopcodebench-repo]: https://github.com/SprocketLab/slop-code-bench
[aiw-multimodality]: https://github.com/ai-that-works/ai-that-works/tree/main/2025-07-22-multimodality
[aiw-multimodal-evals]: https://github.com/ai-that-works/ai-that-works/tree/main/2025-12-02-multimodal-evals
[aiw-novibes]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-03-31-no-vibes-march
[aiw-obsolete]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-07-28-your-model-is-already-obsolete
[aiw-slop]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-11-17-emergent-slop-behaviors
[aiw-backpressure]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-12-01-agentic-backpressure-at-scale
[trust]: https://arxiv.org/abs/2611.10787
[metapi]: https://arxiv.org/abs/2611.10026
[metapi-gh]: https://github.com/WhileBug/MetaPI
[longtransduction]: https://arxiv.org/abs/2609.38712
[ple]: https://arxiv.org/abs/2610.30537
[ple-repo]: https://github.com/google-research/ple
[ple-site]: https://ple-bench.com
[dlai-evals-capture]: https://web.archive.org/web/20261212163237/https://www.deeplearning.ai/courses/evaluating-ai-agents
[agentdojo-sec]: https://arxiv.org/abs/2406.13352
[agentdojo-repo]: https://github.com/ethz-spylab/agentdojo
[injecagent]: https://arxiv.org/abs/2403.02691
[injecagent-repo]: https://github.com/uiuc-kang-lab/InjecAgent
[agentharm]: https://arxiv.org/abs/2410.09024
[agentharm-hf]: https://huggingface.co/datasets/ai-safety-institute/AgentHarm
[cyberseceval]: https://arxiv.org/abs/2312.04724
[cyberseceval3]: https://arxiv.org/abs/2408.01605
[purplellama]: https://github.com/meta-llama/PurpleLlama
[cybench-sec]: https://arxiv.org/abs/2408.08926
[cybench-repo]: https://github.com/andyzorigin/cybench
[premortem]: https://arxiv.org/abs/2612.21234
[failurecentric]: https://arxiv.org/abs/2612.10794
[evidencequest]: https://arxiv.org/abs/2612.16826
[evidencequest-repo]: https://github.com/Polygl0t/EvidenceQuest
[searchenginebench]: https://arxiv.org/abs/2612.16984
[searchenginebench-repo]: https://github.com/VectorSpaceLab/Search-Engine-Bench
[cc-perm]: https://code.claude.com/docs/en/permissions
[cc-sandbox]: https://code.claude.com/docs/en/sandboxing
[codex-sec-sec]: https://learn.chatgpt.com/docs/agent-approvals-security
[gem-sandbox]: https://geminicli.com/docs/cli/sandbox/
[gem-policy]: https://geminicli.com/docs/reference/policy-engine/
[cursor-changelog]: https://cursor.com/changelog
[grok-perm]: https://docs.grok.com/build/agents-window/reference/permissions
[grok-sandbox]: https://docs.grok.com/build/agents-window/reference/sandbox
[copilot-cli]: https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-copilot-cli
[graph-libs]: ../non-cc/infrastructure/graph-databases-query-languages-landscape.md#in-memory-graph-analysis-libraries
