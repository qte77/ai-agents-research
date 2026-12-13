---
title: Evaluation & Data Resources Landscape
purpose: Catalog of agent/LLM evaluation frameworks, agentic benchmarks, and evaluation datasets — the tools, benchmarks, and data behind the metrics defined in the evaluation-metrics landscape.
status: research
created: 2026-06-14
updated: 2026-12-13
---

Catalog of the **tools, benchmarks, and datasets** for evaluating agents and LLMs — the companion to [agent-evaluation-metrics-landscape.md](agent-evaluation-metrics-landscape.md), which defines the *metrics* themselves. Folded in from `docs/archive/landscape-evaluation-data-resources.md` (archived 2026-04-23) and distilled; project-specific boilerplate dropped. Tool/benchmark facts are a **February–March 2026 snapshot** — verify before relying. Web-scraping, browser-automation, and enterprise-infrastructure sections from the source are out of scope here (see [CC-web-scraping-plugins-analysis.md](../cc-native/plugins-ecosystem/CC-web-scraping-plugins-analysis.md) for scraping).

## Why This Catalog Exists: EDD as Methodology

The tools below serve **eval-driven development (EDD)** — evals authored *before* the agent capability they measure, then used as the iteration oracle. The term has **no single coiner** (see the provenance-uncertain framing in [agentic-engineering-disciplines-landscape.md §2](agentic-engineering-disciplines-landscape.md)); it is used in parallel by first parties and tool vendors: Anthropic's [Demystifying evals for AI agents][anthropic-evals] (2026-01-09) names the practice directly — "build evals to define planned capabilities before agents can fulfill them, then iterate", "owning and iterating on evaluations should be as routine as maintaining unit tests" — and frames eval-task definition as a stress-test of whether requirements are concrete enough to build. OpenAI's [evaluation best-practices guidance][openai-evals] recommends "adopting eval-driven development … evaluating early and often" and draws the BDD analogy (specify behavior before implementing). Vendors [Braintrust][braintrust-edd] and [DeepEval][deepeval-edd] each market the exact term ("define success early and build toward it … use the eval scores as your oracle"). Counterweight: [Hamel Husain's practitioner essay][husain-evals] cautions against blind eval-first — discover real failure modes, *then* encode them as evals. Husain and Shreya Shankar have since written the book *Evals for AI Engineers* (O'Reilly), which [Shankar's site][shankar-site] lists as out now (read 2026-12-13); its contents were not checked here, because the O'Reilly page refused automated reads. This section names the methodology; the disciplines landscape holds the full "-driven-development" stack.

### Operationalizing EDD: `/claude-api build-eval` and `/claude-api hillclimb`

claude.dev — Anthropic's own developer blog, though the post itself never states the publisher by name;
it links `anthropics/skills` and an Anthropic engineering post, which is the only signal tying it to
Anthropic (same hedge this corpus already applies to claude.dev in
[CC-mods-function-hooks-analysis.md][mods-claudedev]) — published "Automating eval design and
hillclimbing with Claude" (Lance Martin, 2026-09-28), which gives the `claude-api` skill two commands
that operationalize the EDD loop above inside Claude Code itself ([source][claude-api-hillclimb]):

- **`/claude-api build-eval`**: "Claude interviews you, builds the eval inside your codebase, and pauses
  for approval at specific points." It samples inputs in order (production transcripts, bug
  reports/tickets, 5–10 hand-written cases, then codebase-synthesized cases), proposes the cheapest
  grader that fits (programmatic or LLM-as-judge), runs a baseline with a confidence interval, and checks
  grader consistency (does the verdict change on a repeat run of the same output) and noise (timeouts,
  API errors), warning if the baseline is already ~95%+.
- **`/claude-api hillclimb`**: iterates against a built eval. Claude "splits the evaluation set at random
  into test and train," then each round "reads the previous round's train transcripts and proposes one
  change as a patch" to an editable surface the user picks (system prompt, skills, tool descriptions,
  model/effort, harness code). If train improves but test is flat, Claude suspects overfitting and
  reverts; a regression also reverts; only a patch that improves both is kept. The workflow "leaves your
  code at the version that did best on the test set."

**Self-reported result**: Anthropic ran this on its own `claude-api` skill, starting from a 66.1% eval
score and reaching 87.9% (Figure 9 in the post) through intermediate checkpoints reported in the text as
74%, 77%, 80%, and ~88%.

## 1. Evaluation & Testing Frameworks

Observability-first platforms with strong eval features — **LangWatch, Evidently AI, Braintrust** — have full entries in [agent-observability-methods-analysis.md](../non-cc/protocols/agent-observability-methods-analysis.md); not duplicated here.

| Tool | Link | Focus | Notable |
|---|---|---|---|
| RAGAs | [github](https://github.com/vibrantlabsai/ragas) | Retrieval-Augmented Generation (RAG) eval: context precision/recall, faithfulness | — |
| TruLens | [github](https://github.com/truera/trulens) | RAG Triad + agent feedback functions | — |
| DeepEval | [github](https://github.com/confident-ai/deepeval) | Pytest-like LLM testing, 30+ metrics | 30+ research-backed metrics |
| Confident AI | [site](https://www.confident-ai.com/) | Enterprise eval platform (DeepEval cloud) | 30+ judge metrics, HIPAA/SOC2 |
| Giskard | [site](https://www.giskard.ai/) | AI red-teaming / vulnerability detection | — |
| Patronus AI | [site](https://www.patronus.ai/) | Hallucination detection, custom evaluators | +18% vs OpenAI LLM-judges |
| Deepchecks | [docs](https://docs.deepchecks.com/) | OSS validation (tabular/NLP/CV) | — |
| Inspect AI | [repo](https://github.com/UKGovernmentBEIS/inspect_ai) | UK AISI / Meridian Labs eval framework: datasets, agents, scorers, sandboxes; epochs with `pass_at_k` / `pass_k` reducers (see [methods](agent-evaluation-metrics-landscape.md#harness-inspect-ai)) | 200+ pre-built evals (docs); MIT |
| LiteLLM `agent_eval` | [blog](https://docs.litellm.ai/blog/agent-evaluations) | Compares harness-and-model targets (tool loop, Claude Code, Codex) on your own typed tasks; pass rate, cost, duration. Preview: not in published PyPI releases as of the 2026-11-16 post (see [routers landscape](../non-cc/infrastructure/llm-routers-gateways-landscape.md)) | MIT core (per that landscape) |
| HELM (Stanford) | [github](https://github.com/stanford-crfm/helm) | Holistic LLM evaluation | 16 scenarios, 7 metrics |
| MLflow LLM Evaluate | [docs](https://mlflow.org/docs/latest/genai/eval-monitor/index.html) | Eval with experiment tracking | — |
| AgentBench | [github](https://github.com/THUDM/AgentBench) | LLM-as-Agent across 8 environments | 8 environments |
| AutoGenBench | [github](https://github.com/microsoft/autogen/blob/0.2/samples/tools/autogenbench) | AutoGen agent eval, Docker isolation | Archived: its parent repo `microsoft/autogen` (61,956 stars) is archived (`gh api` 2026-11-22) |
| LangChain AgentEvals | [github](https://github.com/langchain-ai/agentevals) | Trajectory / decision-sequence eval (LLM judge) | — |
| LangChain OpenEvals | [github](https://github.com/langchain-ai/openevals) | Prebuilt LLM-judge evaluators | — |
| Google ADK Evaluation | [docs](https://google.github.io/adk-docs/evaluate) | Tool-trajectory + Recall-Oriented Understudy for Gisting Evaluation (ROUGE) response scoring | — |
| Azure AI Evaluation SDK | [docs](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/agent-evaluate-sdk) | Programmatic Azure Foundry agent eval | Likert 1–5 |
| Strands Agents Evaluation | [docs](https://strandsagents.com/docs/user-guide/evals-sdk/quickstart/) | Multi-dimensional agent eval | — |
| Maxim AI | [site](https://www.getmaxim.ai/) | Simulation + eval + observability | — |
| Every Eval Ever | [github](https://github.com/evaleval/every_eval_ever) | Community schema unifying Inspect AI/HELM/lm-evaluation-harness eval outputs into one JSON format | arXiv:2606.14516; backed by Hugging Face, U. Edinburgh, EleutherAI; MIT (code/dataset), paper CC BY 4.0 |

## 2. Benchmarks

**General & real-world agent**: [METR HCAST](https://evaluations.metr.org/) (pre-release autonomy; time-horizon, reward-hacking rate), [τ-bench](https://sierra.ai/blog/benchmarking-ai-agents) & [τ²-bench](https://arxiv.org/abs/2506.07982) (simulated-user tool use), [AgentBoard](https://arxiv.org/abs/2401.13178), [TheAgentCompany](https://arxiv.org/abs/2412.14161), [Exgentic](https://www.exgentic.ai/) (IBM unified protocol; open general-agent leaderboard; [General Agent Evaluation](https://arxiv.org/abs/2602.22953), 2026-02-26, v2 2026-05-11, is the paper behind it; its abstract does not state the "top 0.73 success @ $8.54/task" figure quoted in [agent-evaluation-metrics-landscape.md](agent-evaluation-metrics-landscape.md), so treat that figure as paper-body-reported and unverified here — the site's `results.csv` lists per-benchmark scores with no date column, e.g. 0.88 on TauBench-Telecom for Smolagent + gemini-3-pro).

**Forward-deployed engineering**: [FDE-Gym][fdegym-paper] ("FDE-Gym: The Last Mile of AI Delivery," v1 2026-10-15) has 95 end-to-end customer-delivery tasks from 20 scenarios in 18 sectors. Agents work against simulated customers with scripted stakeholders and systems they can change, and each delivery is scored by how much it improves the customer's success metric (0 to 1), with a penalty for stakeholder interactions. Of 13 model configurations from seven providers, the best averages 0.56 and fully resolves 14 of 95 tasks in the realistic setting, where unstated constraints must be discovered; the authors name that discovery as the main bottleneck (abstract, read 2026-12-03). Code: [deeplethe/fde-gym][fdegym-gh], Apache-2.0 per its LICENSE (114 stars, last push 2026-10-29).

A market forecast on the same delivery model, not evidence: a Gartner press release (2026-09-29, `gartner.com/en/newsroom/press-releases/2026-09-29-gartner-predicts-70-percent-of-enterprises-will-abandon-agentic-ai-built-by-vendor-forward-deployed-engineering-by-2028`; gartner.com is bot-blocked, so plain text and not link-checked; read 2026-12-10 via polyfetch) predicts that by 2028, 70% of enterprises will abandon agentic AI built by vendor forward-deployed engineering, trapped by its costs and unable to evolve it themselves, and that through 2028 fewer than 20% of FDE engagements will turn recurring customer needs into capabilities of the vendor's core product. The release gives no sample or method; the full report is for Gartner clients.

**Reward hacking (coding agents)**: [EvilGenie](https://arxiv.org/abs/2511.21654) (LiveCodeBench tasks where agents can hardcode tests or edit test files; detection via held-out tests, LLM judges and test-file edits; covers Claude Code, Codex, Gemini CLI). Context: [ai-security-governance-analysis.md § Reward Hacking](ai-security-governance-analysis.md#reward-hacking-and-evaluation-awareness-research).

**Agents building agents**: [Singularity-Bench][singbench-paper] ("Can Agents Build Agents?", Zhou et al.; v1 2026-11-12, v2 2026-11-16) gives an agent a long task (4 to 12 hours) of building a piece of the stack used to develop stronger agents, scored against a human-built reference on the same hardware (§ 3). Its six tasks are training a small language model from scratch, mid-training for RL, a multi-turn RL system for a coding agent, an FP8 serving engine, a coding-agent harness and a serverless orchestrator for 28 models (§ 3.1, read 2026-11-29). The Singularity-Index is the mean over tasks of agent score divided by the human baseline (inverted for perplexity), so 1.0 means parity on average; a failed task counts as 0 and ratios are not capped (§ 3.2). Figures differ between the two first-party sources, so each is attributed:

- Abstract (v2): 11 agents from 7 frontier models and 2 harnesses; "Opus 5.5 with Claude Code" matches or beats the human baseline on all six tasks at an index of 1.25; the other agents average 0.60 (read 2026-11-29).
- [Project page][singbench-page]: 13 agents from 9 models and 3 harnesses (Claude Code, Codex and Muse Code; the third harness appears only on the page); top index 1.251; the other 12 average 0.62 (read 2026-11-29). The page is later or broader than the abstract; the paper text does not reconcile the two, and I did not find an explanation in the part read.
- Reward hacking: the paper's red team (§ 4, covering 9 of the 10 OWASP agentic categories) reports that plain Harbor v0.15.0 is vulnerable on all six tasks (landmines run with verifier privileges, hidden sidecar processes, swapped packages, API-allowlist abuse), and that adding an LLM judge does not close this. Breakwater, the authors' Harbor extension (binary fingerprinting, API router, process termination, an external log the agent cannot reach, a restricted pre-verification phase), blocks every attack in their tables (§ 4.3); the project page puts this at 28 of 28 attacks. Author-run, not independently replicated. Related: Reward hacking line above.
- Harbor: the paper does not link the framework. The v0.15.0 it names matches a tag of [harbor-framework/harbor][harbor-gh] (tag dated 2026-06-19, read 2026-11-29), which makes it the same framework by strong inference, not by anything the paper states. The corpus's existing Harbor mention is in [agent-skill-evolution-research-landscape.md § NVlabs Skill2Env](../non-cc/frameworks/agent-skill-evolution-research-landscape.md#nvlabs-skill2env).
- Code: [Infini-AI-Lab/singularity-bench][singbench-gh], MIT per its LICENSE (22 stars, created 2026-11-13, read 2026-11-29).

**LLM**: [LiveBench](https://livebench.ai/) ([paper][livebench-paper], White et al., 2024; revised 2025-04-18) (self-described contamination-free, with a LiveBench 2.0 edition per its page title; the earlier "18 tasks, top models <70%" figure is undated and was not re-sourced on 2026-11-18).

**Web agent** (dated browser benchmarks: [browser-agents-landscape.md](../non-cc/agents/browser-agents-landscape.md#browser-benchmarks-with-dates)): [WebArena](https://arxiv.org/abs/2307.13854), [BrowseComp](https://www.evidentlyai.com/blog/ai-agent-benchmarks) (1,266 multi-hop questions), [BrowserGym](https://arxiv.org/abs/2412.05467), [OSWorld][osworld-paper] (desktop; the 2024 paper reports humans above 72.36% against 12.24% for the best model then, as of 2024-04-11; OSWorld 2.0 reports 20.6% best binary completion in the paper, as of v2 2026-07-13, and a higher site-file figure — see Benchmark status and validity below), [AppWorld](https://www.evidentlyai.com/blog/ai-agent-benchmarks).

**Code / SWE**: [SWE-EVO](https://arxiv.org/abs/2512.18470) (long-horizon multi-file evolution: 48 tasks from seven Python projects; its abstract (v6, 2026-05-22) reports GPT-5.4 + OpenHands at "only 25%" against 72.80% for GPT-5.2 on SWE-bench Verified; the earlier "21% vs 65%" pair is not in that abstract), [SciCode](https://arxiv.org/abs/2407.13168).

**Autonomous bug discovery (coding agents)**: [SWE-sweep][swesweep-paper] (Meta FAIR and Meta TBD with Harvard, the University of Washington and Stanford per the paper's title block; paper dated 2026-10-01, on arXiv as 2611.35250 since 2026-11-25) gives an agent a repository at a commit where many real bugs coexist, with no bug report or location hint, and scores the bugs it fixes against hidden PR tests plus the existing suite. It covers 4,068 bugs in 22 languages across 100 repositories. The authors report that the best of 7 evaluated models resolves 4.7% of all bugs and that finding bugs, not repairing them, is the hard part (abstract, read 2026-12-03). [facebookresearch/swe-sweep][swesweep-gh] (267 stars, last push 2026-12-03) is not openly licensed yet: its LICENSE file provides the code and data "solely for the purpose of reviewing the accompanying anonymous submission" until a public release.

**Harness-level vs model-level coding-agent comparators** (checked 2026-11-12): [SWE-bench / SWE-bench Verified][swe-bench] is harness-level — leaderboard entries are submitted per agent run; the official [SWE-bench/experiments][swe-bench-experiments] record names each submission folder `<date>_<model>`; its own examples (e.g. `20240402_sweagent_gpt4`) fold a scaffold label into that token, which is this entry's evidence for calling the comparator harness-level (the site itself does not state an "agent+model" field structure). Maintained by the SWE-bench project (its README lists contacts with Princeton and Stanford email domains), MIT licence (`SWE-bench/SWE-bench`, confirmed via `gh api`). The original SWE-bench draws "2,294 task instances" from Pull Requests and Issues across 12 Python repos; **SWE-bench Verified** is "a human-validated subset of 500 SWE-bench instances," created "in collaboration with OpenAI." Submissions go through [sb-cli][sb-cli], "a command-line tool for interacting with the SWE-bench API." [Terminal-Bench][terminal-bench] is harness-level — its leaderboard lists Rank/Model/**Agent**/Resolution Rate/Cost/Tokens per row; Apache-2.0 code at [harbor-framework/terminal-bench][tbench-repo] (confirmed via `gh api`). Its README calls it "a continuous benchmark" with "tagged releases" published "on the Harbor Hub," and says it "is hosted by Harbor and Laude Institute" — the live leaderboard page's own footer additionally credits Stanford ("Hosted by Stanford / Harbor / Laude Institute"), a discrepancy between the two first-party sources, stated here as each source states it. The live board is now on Terminal-Bench 4.1 (checked 2026-11-12), one minor version ahead of the Terminal-Bench 4.0 edition (re-read 2026-11-18: header still 4.1) that [Artificial Analysis's Coding Agent Index](agent-evaluation-metrics-landscape.md#cost-performance-efficiency-pareto) scored against until v2.1, which now uses 4.1 (checked 2026-11-26). [Scale SWE-bench Pro][scale-swe-pro] leans model-level: Scale AI's [paper][scale-swe-pro-paper] frames the evaluation as running "under a unified scaffold," but the public leaderboard's own legend tags only asterisked rows "Run with mini-swe-agent harness," while its narrative separately says frontier models ran under "the SWE-Agent scaffold" — not one disclosed harness across every row. The board separates results run with "a capped cost limit and turn limit of 50" (now linked off to a page named `..._deprecated`) from current results run with "an uncapped cost and ... a turn limit of 250," without stating the two groups are directly comparable — that comparability caveat does not appear on either page checked. The code repo, [scaleapi/SWE-bench_Pro-os][scale-swe-pro-repo], is MIT (confirmed via `gh api`); the paired Hugging Face dataset's licence is not stated on the paper page and was not separately checked. By contrast, [Epoch AI's SWE-bench Verified page][epoch-swebv] is not scaffold-free (correcting an initial assumption that it was): it runs its own default tool-calling scaffold — "a simple loop where models can take an individual action (e.g. reasoning and tool call)" — plus named third-party scaffolds including Claude Code and Codex, over "484 samples that are validated on [Epoch's] infrastructure" out of the 500-instance Verified set, and Epoch states site-wide that its data is under CC BY 4.0 ("All data is freely available under CC BY 4.0", [epoch.ai/llms.txt][epoch-llms]; benchmark questions and answers stay "the property of their respective creators", [data hub][epoch-data]).

**Fixed-model harness comparison**: the [Harness Leaderboard][harness-lb] (Hugging Face Space by Joel Niklaus; the old `joelniklaus/` URL now lands on the `harness-hub` org; Apache-2.0 per its README) holds the model fixed and ranks about 20 coding-agent harnesses (including Claude Code, Codex, OpenCode and mini-SWE-agent) on Terminal-Bench 2.1 and DeepSWE v1.1 through Harbor, with the same reasoning effort, three attempts per task and confidence intervals, and statistically tied harnesses sharing a rank. Per its README, reading hidden tests or reference solutions counts as a fail even when the grader passes it, and trajectories are public. This is the harness-level counterpart to the model-level boards above. Scores are not quoted: the leaderboard table did not render when the page was fetched, so only the README was read (2026-12-04; the model list and harness count are the README's own, unchecked against the table).

**Benchmark upkeep**: [Benchmarks as Software][tb-maintenance] (Buchanan et al., Stanford and Cornell, arXiv 2611.08417) audited Terminal-Bench 2.0, found "issues in roughly 30% of the benchmark", and released the repairs as [Terminal-Bench 2.1][tb21] (Apache-2.0); accuracy rose by over 10 points and ranks moved by up to three, with Claude Code + Opus 4.6 gaining the most. The live board tracked below is a later version.

**Benchmark status and validity** (checked 2026-11-18). A companion table keyed by benchmark rather than extra columns on the prose lists above, which are too wide for them. Cells state what the cited source says unless marked "our reading"; "Not stated" means the source says nothing on that point. Every score carries the date of the version it was read from, and live leaderboards that render client-side were not read.

| Benchmark | Reported best score (source) | Contamination | Successor or repair | As-of and source |
| --- | --- | --- | --- | --- |
| OSWorld | 12.24% best model vs humans above 72.36% (2024 paper); on OSWorld 2.0 the site's results file (reported updatedAt 2026-11-14) lists Claude Opus 5 at 44.33% binary on the full set as the best official end-to-end row | Not stated | [OSWorld-Verified][osworld-site] (announced 2025-07-28, fixed examples); [OSWorld 2.0][osworld2] (108 long-horizon workflows). Our reading: Verified and 2.0 differ in task design, so they are not one trend. Dated score table, vendor claims and open models: [computer-use-agents-landscape.md](../non-cc/agents/computer-use-agents-landscape.md#the-osworld-family) | 2024-04-11 paper; 2.0 results file read 2026-11-19 |
| SWE-bench Verified | 72.80% for GPT-5.2, quoted in the SWE-EVO abstract (a third-party paper's figure, not the leaderboard) | Not stated in the sources read | Dataset-quality assessor [ExLabel / SWE-TQ][exlabel]; other comparators: SWE-EVO (above), [SWE-bench Pro][scale-swe-pro] | SWE-EVO v6 2026-05-22 |
| Terminal-Bench | Not stated | Not stated | 2.0 → [2.1][tb21] after an audit found issues in roughly 30% of the benchmark (the 2.1 repo records 26 modified tasks); leaderboard header reads 4.1 | Paper 2026-11-05; leaderboard header read 2026-11-18 |
| LiveCodeBench | Not stated | Time-windowed problems; see [mas-benchmarking-best-practices.md § 3.1](mas-benchmarking-best-practices.md) | Rolling new problems | arXiv v2 2024-06-06 |
| CyberGym | See [mas-benchmarking-best-practices.md](mas-benchmarking-best-practices.md) (CyberGym entry) | Not stated | Vendor claim of 88.45% (MDASH) is separate and unaudited; see [agentic-ai-vulnerability-landscape.md](agentic-ai-vulnerability-landscape.md) | Abstract revised 2026-03-24 |
| Cybench | Not stated | Not stated | None in the sources read | v4 2025-04-12 |

**Validity audits.** Findings from benchmark audits, each read on its arXiv page. The checklist method itself (ABC, [arXiv 2507.02825][abc]) is already summarised in [mas-benchmarking-best-practices.md](mas-benchmarking-best-practices.md); not repeated here.

| Audit | What it checked | Finding (as stated in the abstract) | Date |
| --- | --- | --- | --- |
| [ABC][abc] | Task setup and reward design in agentic benchmarks | Flaws can mis-estimate performance by "up to 100% in relative terms"; applied to CVE-Bench it cut overestimation by 33% | v5 2025-08-07 |
| [Benchmarks as Software][tb-maintenance] | Terminal-Bench 2.0 | Problems in roughly 30% of the benchmark; repairs raised accuracy by over 10 points; ranks moved by up to three (Spearman 0.958) | 2026-11-05 |
| [ExLabel][exlabel] (Jiang et al.) | Task clarity and test coverage in SWE-bench-style datasets | An LLM assistant with an evolving experience bank reports the best F1 across all settings on its eight-language SWE-TQ benchmark, against the best baseline; a model trained on filtered data resolves 66.2% of SWE-bench Verified | 2026-10-29 |
| [TRACE][trace] (Gaonkar) | Verifier brittleness | Renaming tools or reformatting output mostly left rewards near unchanged; misleading tool names lowered them; identical reruns flipped 15-36% of outcomes | 2026-10-08 |
| [Agents Are Systems][agent-systems] (Wiedmann et al.) | Configuration effects on four scientific tasks | About 54% of outcome variance came from repeating the same configuration; task information had the largest effect | 2026-10-01 |

**Contamination detection and mitigation.** The corpus holds the principle ([mas-benchmarking-best-practices.md § 3.1](mas-benchmarking-best-practices.md): dynamic benchmarks and a private test subset); this adds sources. [A survey of benchmark data contamination][contam-survey] (Xu et al., 2024-06-06) reviews the problem; its abstract emphasises mitigation and alternative evaluation rather than detection methods, so it is not cited here for any detection technique. Methods below are read at their arXiv abstract pages (2026-11-18); all are paper-reported results, none independently reproduced here, and none of the abstracts states a limit.

- **Time-based avoidance:** [LiveCodeBench][lcb] (2024) avoids rather than detects contamination; see [mas-benchmarking-best-practices.md § 3.1](mas-benchmarking-best-practices.md).
- **Membership inference, Min-K% Prob:** [Shi et al.][mink] (2023-10-25) test whether a black-box model saw a given text, using the WIKIMIA benchmark of pre- and post-training data; the method needs no corpus knowledge or reference model and reports a 7.4% gain on WIKIMIA over prior methods (paper date).
- **Guided prompting:** [Golchin and Surdeanu][timetravel] (2023-08-16) prompt the model to complete a partial benchmark instance, then score partitions with ROUGE-L, BLEURT or a GPT-4 classifier; they report 92% to 100% accuracy against human experts on seven datasets and flag GPT-4 as contaminated on AG News, WNLI and XSum (paper date).
- **Performance-based, ConStat:** [Dekoninck et al.][constat] (2024-05-25) define contamination as inflated performance that does not carry over to rephrased, synthetic or related benchmarks, and test it statistically against reference models; the abstract gives no effect sizes or thresholds.
- **Not covered:** n-gram or substring overlap checks, which several benchmark papers use, were not read at a first-party abstract and are not claimed here.

**Safety and cyber benchmarks.** Safety and prompt-injection benchmarks stay in the **Safety & security** line above. Cyber-capability additions: [Cybench][cybench] (40 professional-level capture-the-flag tasks from 4 competitions, subtask breakdown; submitted 2024-08-15), [CyberGym][cybergym] (1,507 real vulnerabilities in 188 projects; abstract revised 2026-03-24; headline results are in [mas-benchmarking-best-practices.md](mas-benchmarking-best-practices.md)), and [WMDP][wmdp] (3,668 multiple-choice questions on hazardous knowledge in biosecurity, cybersecurity and chemical security, paired with the RMU unlearning method; 2024-03-05). Vendor-reported scores: [agentic-ai-vulnerability-landscape.md](agentic-ai-vulnerability-landscape.md) covers only CyberGym (MDASH); [ai-security-governance-analysis.md](ai-security-governance-analysis.md) uses Cybench as an evaluation task. WMDP has no vendor-score coverage in the corpus.

**Tool use & info-seeking**: [ToolLLM](https://arxiv.org/abs/2307.16789), [StableToolBench](https://github.com/THUNLP-MT/StableToolBench) (stale: 243 stars, last push 2025-04-15 (`gh api` 2026-11-22); still reused as a test bed by independent work, e.g. [MAFBench](https://arxiv.org/abs/2602.03128), 2026-02), [InfoDeepSeek](https://arxiv.org/abs/2505.15872).

**Scientific**: [CORE-Bench](https://arxiv.org/abs/2409.11363) (reproducibility), [BadScientist](https://openreview.net/forum?id=7MPstNz66e) (LLM-reviewer manipulation; 67–82% acceptance via 5 strategies; paper-reported, undated here).

**Memory**: [LongMemEval](https://github.com/xiaowu0162/LongMemEval) (long-history temporal reasoning).

**Multi-agent**: [MultiAgentBench](https://arxiv.org/abs/2503.01935).

**Safety & security**: [SALAD-Bench](https://arxiv.org/abs/2402.05044), [Agent-SafetyBench](https://arxiv.org/abs/2412.14470), [AgentHarm](https://arxiv.org/abs/2410.09024), [WASP](https://arxiv.org/abs/2504.18575) (prompt-injection resilience; see the [prompt-injection taxonomy](agentic-ai-vulnerability-landscape.md#prompt-injection-attacks-and-defenses)).

**Multimodal/general**: [GAIA2](https://openreview.net/forum?id=9gw03JpKK4) (async environments; the earlier "~42% best pass@1" is undated and was not re-sourced).

**Leaderboards**: SciArena, Berkeley Function-Calling, Chatbot Arena, GAIA, [WebDev Arena][webdev-arena] (hosted on Arena.ai, "formerly LMArena" per Arena.ai's own about page; rows are mostly model-named, with some tagging a harness, e.g. "GPT-5.6 Sol (xHigh, Codex Harness)"), MiniWoB++.

**Agent-readiness scoring (websites/APIs)**: a new category (two vendors when first added; a third below) — `git grep` for `ora.ai`,
`lightsage`, and "agent readiness"/"agent experience arena" across `docs/` returns zero hits before
this entry. [Ora][ora] (by era labs) scores how a website or Model Context Protocol (MCP) server endpoint works for AI agents,
pairing a numeric score with a letter grade on its leaderboard (e.g. "96A+", "91A", "77B" — A+/A/B
observed, no C example seen); it self-styles "The standard for agent experience" and ships a CLI
(`npx ax audit <domain>`). Self-reported on its own [research page][ora-research], which runs off a
continuously-updating counter — re-checked twice in one day (2026-10-15) and already different each
time: as last observed, 119,906 sites scanned, an ecosystem-average score of 42/100 (the
score-distribution chart covers a 109,293-site subset of that total), and 5% of sites rated B or
above. Re-checked 2026-10-24: "127,521 sites scanned", "The ecosystem average sits at 43 out of 100",
"6% rank B or above" (chart subset 116,037). Treat the sites-scanned/subset figures as a moving snapshot,
not a fixed count. No pricing or
company
details (team, funding, founding date) appear on the homepage or research page checked; access is
waitlist-gated. [Lightsage][lightsage], "the Agent-Led Growth Platform for software companies," runs a
comparable **[Agent Experience Arena][lightsage-arena]** — self-reported, Lightsage's own methodology,
discovery-data snapshot dated 2026-06-13 — ranking 132 developer tools on a 50/50 blend of a
*discovery score* ("how often coding agents surface a tool when asked to solve tasks in its category")
and a *usability score* (averaged API/CLI/MCP integration results from Lightsage's companion
**[DevTool Arena][lightsage-devtool]**). Neither page states an exact prompt/run count behind the
discovery or usability scores, nor a founder, team, or funding for either vendor (Lightsage's legal
operator is named below) — these are a first,
not-yet-independently-audited example of the category; revisit as a standalone landscape if a third
vendor appears.

*Third vendor: Cloudflare (added 2026-11-14).* [isitagentready.com][cf-agent-ready], announced 2026-04-17, scores a site on "four dimensions": Discoverability (robots.txt, sitemap, Link headers), Content (Markdown for Agents), Bot Access Control (Content Signals, AI bot rules, Web Bot Auth) and Capabilities (Agent Skills, API Catalog, OAuth discovery, MCP Server Card, WebMCP). It also checks x402, UCP and ACP, "but these do not currently count towards the score", and exposes the scan as an MCP `scan_site` tool. The owner's own [agent-readiness-kit][ark] calls both Ora and isitagentready.com as scan sources, so it aggregates this category rather than adding an independent fourth score. A neighbouring but different category measures what AI answer engines *say* about a brand rather than whether a site is agent-callable; see [ai-crawlers-discoverability-landscape.md § GEO and AEO](../non-cc/infrastructure/ai-crawlers-discoverability-landscape.md#geo-and-aeo-what-is-canonical).

*DevTool Arena (re-checked 2026-11-26).* It now lives at devtoolarena.com, and Lightsage's
[terms][lightsage-terms] name the operator: "API-Rex, Inc., doing business as Lightsage" (last updated
October 13, 2026). Its [`llms.txt`][devtoolarena-llms] lists 16 boards across 12 agents (checked 2026-11-26): Claude Code and
Codex each have API, CLI and MCP boards; Muse, Gemini, Grok, Cursor, Kilo Code, Pi, OpenCode, GitHub Copilot, OpenClaw and Hermes have API boards only.
The Claude Code API board shows 187 companies in 45 categories. Each board's intro names what it
compares (for API: "integration scores, documentation discoverability, tool calls, errors, cost, and
runtime"), but no board carries a date or a published method, and the site states no licence for the
data. A separate [discoverability view][devtoolarena-disc] "ranks developer APIs by whether coding agents
discover and recommend them for controlled benchmark prompts" (46 use cases, 5 prompts each, 19
agent/model columns; undated). Its [changelog][devtoolarena-changelog] is the only dated record: newest
entry October 21, 2026, and it logs scoring fixes (2 June: Nimble's Codex boards corrected "after
documentation/help text was counted as tool errors").

**Conflict of interest.** Lightsage sells to the companies it ranks: "Lightsage helps developer tools and
API companies get discovered, recommended, and used by AI coding agents" ([about][lightsage-about]), with
a free plan, Scale plans from $100 to $10,000 per month (15% lower billed yearly, checked 2026-11-26) and custom enterprise ([pricing][lightsage-pricing]), and the free
arena [submission form][devtoolarena-add] asks for "Company and contact details for follow-up." No page
says paying customers are ranked differently — this is an incentive to note, not evidence of
manipulation. Lightsage's name for the goal it sells is
"[Agent-Led Growth][lightsage-alg]" — "a go-to-market strategy for earning discovery, recommendation, and
successful product use through AI agents", split into discoverability, usability and analytics
(vendor framing; the page cites no data and names no author or date). Use the boards as leads to check,
not as evidence, and cite them rather than copying scores.

**Making a business agent-ready (checked 2026-10-24).** Scorers aside, what the platforms themselves
ask for is short:

- **No special markup for AI search.** Google: "There are no additional requirements to appear in AI
  Overviews or AI Mode, nor other special optimizations necessary", and "There's also no special
  schema.org structured data that you need to add" ([AI features][google-ai-features], updated
  2025-12-10). schema.org documents nothing agent-specific; an AI-agent representation proposal
  ([schemaorg#4786][schemaorg-4786]) is still open.
- **Natural-language endpoints over existing data.** [NLWeb][nlweb] (MIT; moved from `microsoft/NLWeb`
  to `nlweb-ai/NLWeb`; 6,259★; no releases or tags; last push 2026-08-11) turns a site's
  schema.org/RSS data into an `ask` endpoint: "It returns responses in JSON using Schema.org", and
  "Every NLWeb instance also acts as an MCP server (and soon A2A)" (A2A = Agent-to-Agent Protocol). Microsoft announced it on
  2025-05-19, crediting R.V. Guha ([announcement][nlweb-announce]).
- **A connector agents can call.** Consumer marketplaces now ship MCP connectors: Checkatrade's
  Claude connector — "Find trusted local tradespeople and book fixed-price jobs — without leaving
  Claude" — is "Made by Checkatrade", Anthropic-verified, added July 2026, with tools
  `findTradespeopleV1` and `bookExpressJobV1` ([directory listing][checkatrade-connector]). Directory
  connectors are remote servers using OAuth 2.0 for authenticated services, with read-only/destructive
  hints on every tool; requirements and the MCP authorization model are in
  [agent-identity-auth-landscape.md § 2](agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable).

## 3. Datasets

| Dataset | Link | Content | Size |
|---|---|---|---|
| PeerRead | [github](https://github.com/allenai/PeerRead), [arxiv][peerread-paper] | Paper drafts + expert peer reviews + decisions (JSONL) | 14K drafts, 10K+ reviews |
| BigSurvey | [IJCAI-22][bigsurvey-paper], [github][bigsurvey-repo] | Survey papers as target summaries, the abstracts of the papers they cite as input, truncated to 200 words (multi-document summarisation); dataset on Google Drive, ODC-BY per the README (no LICENSE file; read 2026-12-05) | 7K+ surveys, 430K–434K abstracts (the paper gives both figures) |
| scientific_papers | [hf](https://huggingface.co/datasets/armanc/scientific_papers) | Long structured arXiv/PubMed papers | 300K+ |
| FEVER | [site](https://fever.ai/dataset/fever.html) | Fact extraction & verification | 185.4K |
| LIAR | [zip](https://www.cs.ucsb.edu/~william/data/liar_dataset.zip) | Fake-news detection | 12.8K |
| MultiFC | [site](https://www.copenlu.com/publication/2019_emnlp_augenstein/) | Multi-domain evidence-based fact checking | 34.9K |
| Plancraft | [arxiv](https://arxiv.org/abs/2412.21033) | Agent planning (text + multimodal) | — |
| IDAT | [arxiv](https://arxiv.org/abs/2407.08898) | Interactive task-solving agent eval | — |
| PDEBench | [github](https://github.com/pdebench/PDEBench) | SciML on partial differential equations | — |

### Graph-based multi-agent research (from the Agents-eval reading list)

Two papers from the [Agents-eval][agents-eval] reading list that are research results, not tools or datasets. Neither abstract page links code (read 2026-11-30).

- **AgentNet** ([Martinkus et al., 2022][agentnet-gnn]): "Agent-based Graph Neural Networks", a graph-level model in which trained neural agents walk a graph and together decide the output, with cost that does not grow with graph size. It is a graph-learning paper, not an LLM-agent one, and is distinct from the computer-use AgentNet in [computer-use-agents-landscape.md](../non-cc/agents/computer-use-agents-landscape.md).
- **MAGEC** ([Goeckner et al., 2024][magec]): a graph-neural-network multi-agent reinforcement-learning method trained with PPO (Proximal Policy Optimization) for multi-robot patrolling that keeps working under robot loss, limited visibility and degraded communication. Robotics scope; relevant here only as a coordination-under-failure reference.

## Cross-References

- [agent-evaluation-metrics-landscape.md](agent-evaluation-metrics-landscape.md) — metric definitions these tools/benchmarks measure
- [agent-observability-methods-analysis.md](../non-cc/protocols/agent-observability-methods-analysis.md) — tracing/observability platforms (LangWatch, Evidently, Braintrust full entries)
- [research-agents-landscape.md](../non-cc/knowledge-management/research-agents-landscape.md) — research/discovery agents
- [agent-frameworks-infrastructure-landscape.md](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md) — agent frameworks & memory infrastructure

## Not included

Entries below fail the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (criteria: 1 usable artifact exists, 2 alive within 12 months, 3 adopted or proven). Star counts are `gh api` 2026-11-22.

| Name | Reason | Date | Link |
|---|---|---|---|
| LoopArena | Criterion 3: 156 stars (`gh api` 2026-11-22); paper from 2026-08-28; no independent users or standards body found beyond paper-summary aggregators; results are the authors' own. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [github](https://github.com/AMAP-ML/LoopArena) |
| E-Commerce Bench | Criterion 3: 131 stars (`gh api` 2026-11-22); results, including the post-publication model rows, are run by the authors; no independent users found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [github](https://github.com/QwenLM/E-CommerceBench) |
| MCPHallu | Criterion 3: 5 stars (`gh api` 2026-11-22); repo README labels itself a double-blind NeurIPS 2026 submission; no independent users found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [github](https://github.com/J1zz/mcp_hallu) |
| LifeVal | Criterion 1: the arXiv HTML version (checked 2026-11-22) links no code or data and states no release; GitHub search by title found no repo. Reassess: an official code release | 2026-11-22 | [arXiv:2611.06687](https://arxiv.org/abs/2611.06687) |
| MiniCorp | Criterion 1: the project site's GitHub link (`github.com/agents-minicorp/minicorp`) returned 404 on 2026-11-22 and the site says the demo is "coming soon"; no downloadable artifact. Reassess: the repo or demo published | 2026-11-22 | [arXiv:2610.05912](https://arxiv.org/abs/2610.05912) |
| Omi medical STT benchmark | Criterion 3: vendor-run, the vendor's own model tops its own tables (the measured result is a self-score); scorer repo 54 stars (`gh api` 2026-11-22); no independent users found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [site](https://omi.health/benchmark) |
| awesome-reasoning | Criteria 2 and 3: last push 2024-08-04, 143 stars (`gh api` 2026-11-22); a link list, not a dataset. Reassess: a commit or release in the last 12 months, plus 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [github](https://github.com/neurallambda/awesome-reasoning) |
| SqueezeBench | Criterion 3: 10 stars (`gh api` 2026-11-22), 6 weeks after the 2026-10-09 paper; the records are mostly the authors' own baseline runs and the paper says the runs "were not a controlled comparison"; no independent users found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [arXiv:2610.13461](https://arxiv.org/abs/2610.13461) |
| CLEAR | Criterion 1: the arXiv HTML version (checked 2026-11-22) links no code or data and says only that the author "aim[s] to release" the task suite and evaluation code; GitHub search found no repo; the expert study (N=15) is the author's own. Reassess: an official code release | 2026-11-22 | [arXiv:2511.14136](https://arxiv.org/abs/2511.14136) |
| AgentQuest | Criteria 2 and 3: 31 stars, last push 2025-04-03 (`gh api` 2026-11-22); NAACL 2024 demo paper; no independent paper reporting results on it found. Reassess: a commit or release in the last 12 months, plus 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [github](https://github.com/nec-research/agentquest) |
| X-Fact | Criteria 2 and 3: 31 stars, last push 2024-10-04 (`gh api` 2026-11-22); ACL 2021 dataset, no independent paper reporting results on it found. Reassess: a commit or release in the last 12 months, plus 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [github](https://github.com/utahnlp/x-fact/) |
| Yupp.ai | Criterion 2: the service shut down on 2026-03-31 ([TechCrunch](https://techcrunch.com/2026/03/31/yupp-ai-shuts-down-raising-33m-from-a16z-cryptos-chris-dixon/)). Reassess: the service relaunches | 2026-11-22 | [site](https://yupp.ai/) |
| SWIF2T | Criterion 3: Findings of ACL 2024; authors' repo 9 stars, last push 2024-07-16 (`gh api` 2026-11-22); no independent users found; the paper links no test-set release. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [arXiv:2405.20477](https://arxiv.org/abs/2405.20477) |
| SciXGen | Criteria 2 and 3: EMNLP 2021 Findings; repo 13 stars, last push 2022-02-14 (`gh api` 2026-11-22); no follow-up work using it found. Reassess: a commit or release in the last 12 months, plus 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [arXiv:2110.10774](https://arxiv.org/abs/2110.10774) |
| StatLLM | Criterion 3: arXiv preprint only, repo 7 stars (`gh api` 2026-11-22); no independent users found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [arXiv:2502.17657](https://arxiv.org/abs/2502.17657) |
| MatSci-NLP | Criterion 3: ACL 2023; repo `BangLab-UdeM-Mila/NLP4MatSci-ACL23` 19 stars, last push 2023-11-21 (`gh api` 2026-11-22); no independent results on it found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [arXiv:2305.08264](https://arxiv.org/abs/2305.08264) |
| Trelis Function Calling | Criterion 3: the vendor's own dataset behind its own fine-tuned models; full v3 is gated and sold; 232 downloads, last modified 2024-03-06 (Hugging Face API, 2026-11-22); no independent use found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [hf](https://huggingface.co/datasets/Trelis/function_calling_v3) |
| KnowLM-Tool | Criterion 3: 18 downloads, last modified 2023-07-29 (Hugging Face API, 2026-11-22); no independent use found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [hf](https://huggingface.co/datasets/zjunlp/KnowLM-Tool) |
| UltraTerminal (harness-hub; 4,923 runnable terminal-agent tasks for reinforcement learning) | Criterion 3: the card's licence tag is "mixed-per-task", and it says the difference between its trained arm and a control arm on knowledge-work tasks "was within noise" (+1.9 points, 95% interval -0.6 to +4.5); the pilot gain on its held-out dev panel, +5.6 pp, has a 95% bootstrap interval of -1.4 to +12.7 pp (Hugging Face page read 2026-12-08). Reassess: an independent user, or a measured gain whose interval excludes zero | 2026-12-08 | [hf](https://huggingface.co/datasets/harness-hub/UltraTerminal) |
| SynthCorp (arXiv:2611.14765, generator of enterprise data environments and benchmarks for data agents) | Criterion 1: the abstract page's comments say "We will release the benchmarks soon" and it links no code; `gh search repos` for the title and the ID found no matching repo, and the Hugging Face papers page returns 404 (2026-12-08). Reassess: a released benchmark or repository from the authors | 2026-12-08 | [arXiv:2611.14765](https://arxiv.org/abs/2611.14765) |

## Sources

Each framework, benchmark, and dataset links to its first-party page (repo / Hugging Face / arXiv) inline in the tables above. Agent-readiness-scoring sources (checked 2026-10-15; DevTool Arena and Lightsage re-checked 2026-10-22; Cloudflare checked 2026-11-14):

[singbench-paper]: https://arxiv.org/abs/2611.16591
[singbench-page]: https://infini-ai-lab.github.io/singularity-bench/
[singbench-gh]: https://github.com/Infini-AI-Lab/singularity-bench
[swesweep-paper]: https://arxiv.org/abs/2611.35250
[swesweep-gh]: https://github.com/facebookresearch/swe-sweep
[fdegym-paper]: https://arxiv.org/abs/2610.22350
[fdegym-gh]: https://github.com/deeplethe/fde-gym
[harbor-gh]: https://github.com/harbor-framework/harbor
[ora]: https://ora.ai
[cf-agent-ready]: https://blog.cloudflare.com/agent-readiness/
[ark]: https://github.com/qte77/agent-readiness-kit
[google-ai-features]: https://developers.google.com/search/docs/appearance/ai-features
[schemaorg-4786]: https://github.com/schemaorg/schemaorg/issues/4786
[nlweb]: https://github.com/nlweb-ai/NLWeb
[nlweb-announce]: https://news.microsoft.com/source/features/company-news/introducing-nlweb-bringing-conversational-interfaces-directly-to-the-web/
[checkatrade-connector]: https://claude.com/connectors/checkatrade
[ora-research]: https://ora.ai/research
[lightsage]: https://lightsage.com
[lightsage-arena]: https://lightsage.com/agent-experience-arena
[lightsage-devtool]: https://devtoolarena.com/claudecode/api
[lightsage-terms]: https://lightsage.com/terms
[lightsage-about]: https://lightsage.com/about
[lightsage-pricing]: https://lightsage.com/pricing
[lightsage-alg]: https://lightsage.com/resources/what-is-agent-led-growth
[devtoolarena-llms]: https://devtoolarena.com/llms.txt
[devtoolarena-disc]: https://devtoolarena.com/discoverability
[devtoolarena-changelog]: https://devtoolarena.com/changelog
[devtoolarena-add]: https://devtoolarena.com/add.md

Harness-comparison sources (checked 2026-11-12):

[swe-bench]: https://www.swebench.com/
[swe-bench-experiments]: https://github.com/SWE-bench/experiments
[sb-cli]: https://swebench.com/sb-cli/
[terminal-bench]: https://www.tbench.ai/leaderboard
[tbench-repo]: https://github.com/harbor-framework/terminal-bench
[scale-swe-pro]: https://labs.scale.com/leaderboard/swe_bench_pro_public
[scale-swe-pro-paper]: https://labs.scale.com/papers/swe_bench_pro
[scale-swe-pro-repo]: https://github.com/scaleapi/SWE-bench_Pro-os
[epoch-swebv]: https://epoch.ai/benchmarks/swe-bench-verified
[epoch-llms]: https://epoch.ai/llms.txt
[epoch-data]: https://epoch.ai/data/benchmarking
[webdev-arena]: https://arena.ai/leaderboard/webdev

EDD-methodology sources:

[anthropic-evals]: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
[openai-evals]: https://developers.openai.com/api/docs/guides/evaluation-best-practices
[braintrust-edd]: https://www.braintrust.dev/articles/eval-driven-development
[deepeval-edd]: https://deepeval.com/blog/eval-driven-development
[husain-evals]: https://hamel.dev/blog/posts/evals
[shankar-site]: https://www.sh-reya.com/
[claude-api-hillclimb]: https://claude.dev/blog/automating-eval-design-and-hillclimbing/
[mods-claudedev]: ../cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md#the-other-built-in-mods-and-a-sample-set
[tb-maintenance]: https://arxiv.org/abs/2611.08417
[tb21]: https://github.com/harbor-framework/terminal-bench-2-1
[osworld-paper]: https://arxiv.org/abs/2404.07972
[osworld-site]: http://osworld-v1.xlang.ai/
[osworld2]: https://arxiv.org/abs/2606.29537
[exlabel]: https://arxiv.org/abs/2610.39417
[trace]: https://arxiv.org/abs/2610.11678
[agent-systems]: https://arxiv.org/abs/2610.01618
[abc]: https://arxiv.org/abs/2507.02825
[contam-survey]: https://arxiv.org/abs/2406.04244
[lcb]: https://arxiv.org/abs/2403.07974
[cybench]: https://arxiv.org/abs/2408.08926
[cybergym]: https://arxiv.org/abs/2506.02548
[wmdp]: https://arxiv.org/abs/2403.03218
[mink]: https://arxiv.org/abs/2310.16789
[timetravel]: https://arxiv.org/abs/2308.08493
[constat]: https://arxiv.org/abs/2405.16281
[livebench-paper]: https://arxiv.org/abs/2406.19314
[peerread-paper]: https://arxiv.org/abs/1804.09635
[bigsurvey-paper]: https://www.ijcai.org/proceedings/2022/591
[bigsurvey-repo]: https://github.com/StevenLau6/BigSurvey
[agentnet-gnn]: https://arxiv.org/abs/2206.11010
[magec]: https://arxiv.org/abs/2403.13093
[agents-eval]: https://github.com/qte77/Agents-eval
[harness-lb]: https://huggingface.co/spaces/harness-hub/harness-leaderboard
