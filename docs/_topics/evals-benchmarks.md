# Topic Hub: Evals and Benchmarks

How agents are measured: eval methods and judges, benchmark catalogues and their validity, building
and maintaining a benchmark, and domain benchmarks. Pointers only; see [the hub index](README.md).

## Eval methods

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agent-evaluation-metrics-landscape.md § Judge Calibration, Trace Evals and Eval Statistics](../sdlc-lcm/agent-evaluation-metrics-landscape.md#judge-calibration-trace-evals-and-eval-statistics) | Judge bias and drift, judging a change before running it, trace and process grading, error bars, pass@k vs pass^k, frozen snapshots and private held-out grading, Inspect AI | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Verifiable rewards (RLVR)](../sdlc-lcm/agent-evaluation-metrics-landscape.md#verifiable-rewards-rlvr) | Where RLVR comes from (Tulu 3), the training papers built on it, and the eval-side lesson that needs no training: grade with a deterministic check where one exists; Habit, human corrections as training data | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Update-regression gate](../sdlc-lcm/agent-evaluation-metrics-landscape.md#update-regression-gate) | Adopt a self-edit to an agent's instructions only if replayed cases show no safety regression (Safe Personal RSI); TRUST, a statistical variant for self-edited harnesses | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Long-Horizon Task Persistence](../sdlc-lcm/agent-evaluation-metrics-landscape.md#long-horizon-task-persistence-long-transduction) | Long-Transduction diagnostic: accuracy across context length (4K to 128K), input format and task complexity on synthetic tasks (arXiv 2609.38712) | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Code Erosion and Verbosity (SlopCodeBench)](../sdlc-lcm/agent-evaluation-metrics-landscape.md#code-erosion-and-verbosity-slopcodebench) | Multi-checkpoint coding benchmark: strict pass rate plus code-erosion and verbosity metrics | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Code Necessity](../sdlc-lcm/agent-evaluation-metrics-landscape.md#code-necessity-unneeded-edits-in-agent-patches) | How much of a coding agent's patch is needed: unneeded edits measured by reverting each unit against the task's tests (arXiv 2611.34875) | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Cost-Performance Efficiency (Pareto)](../sdlc-lcm/agent-evaluation-metrics-landscape.md#cost-performance-efficiency-pareto) | Harness benchmarking by cost against score (Pareto knee); HAL and infrastructure noise | sdlc-lcm |
| [evaluation-data-resources-landscape.md § Why This Catalog Exists: EDD as Methodology](../sdlc-lcm/evaluation-data-resources-landscape.md#why-this-catalog-exists-edd-as-methodology) | Eval-driven development; `/claude-api build-eval` and `/claude-api hillclimb` | sdlc-lcm |
| [evaluation-data-resources-landscape.md § 1. Evaluation & Testing Frameworks](../sdlc-lcm/evaluation-data-resources-landscape.md#1-evaluation--testing-frameworks) | Eval and testing frameworks, LiteLLM `agent_eval` (preview) among them | sdlc-lcm |
| [test-eval-driven-development-landscape.md](../sdlc-lcm/test-eval-driven-development-landscape.md) | TDD, BDD (Gherkin, Cucumber), property-based testing (Hypothesis) and eval-driven development compared; EDDOps; tripwire tests and evals, mutation testing | sdlc-lcm |
| [test-eval-driven-development-landscape.md § How Agents Use Them](../sdlc-lcm/test-eval-driven-development-landscape.md#how-agents-use-them) | CrewAI's `crewai eval` beta: scores the last traced run and writes a brief a coding agent can act on (vendor blog); Bombadil, property tests for web and terminal interfaces; PDD Kit (Microsoft Research and GitHub Next research prototype), agents write a specification and a verifier checks the proof | sdlc-lcm |
| [CC-output-verification-analysis.md § No first-party eval runner → DIY](../cc-native/agents-skills/CC-output-verification-analysis.md#no-first-party-eval-runner--diy) | Claude Code ships no eval runner; what to build instead | cc-native |
| [agentic-legacy-migration-validation-analysis.md](../sdlc-lcm/agentic-legacy-migration-validation-analysis.md) | American Express's agentic test synthesis for validating COBOL-to-Java migrations; shadow comparison of old and new code as the oracle (Anthropic's Messages API move to Rust, GitHub Scientist) | sdlc-lcm |
| [agent-silent-failure-taxonomy-analysis.md](../sdlc-lcm/agent-silent-failure-taxonomy-analysis.md) | A five-class taxonomy of silent failures from an 8-week production case study | sdlc-lcm |
| [agent-silent-failure-taxonomy-analysis.md § MANDATE](../sdlc-lcm/agent-silent-failure-taxonomy-analysis.md#mandate-the-users-view-of-delegation-failures-added-2026-12-04) | MANDATE (arXiv 2610.34748): delegation failures as users report them, clustered from public posts | sdlc-lcm |
| [automata-agent-traces-analysis.md](../sdlc-lcm/automata-agent-traces-analysis.md) | Finite-state machines rebuilt from agent traces to predict failures and audit behaviour | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Meta-benchmarking for indirect prompt injection](../sdlc-lcm/agent-evaluation-metrics-landscape.md#meta-benchmarking-for-indirect-prompt-injection) | Turning a utility benchmark into an indirect-prompt-injection suite so a defense is scored on attack success and utility cost (MetaPI, self-reported) | sdlc-lcm |
| [agent-evaluation-metrics-landscape.md § Agent-security benchmarks](../sdlc-lcm/agent-evaluation-metrics-landscape.md#agent-security-benchmarks) | InjecAgent, AgentHarm and CyberSecEval with metrics, sizes and licences; AgentDojo and Cybench linked to their owner sections | sdlc-lcm |
| [CC-plugin-packaging-research.md § Evals](../cc-native/plugins-ecosystem/CC-plugin-packaging-research.md#evals-claude-plugin-eval) | `claude plugin eval`: eval suites for a Claude Code plugin, with-and-without-plugin runs, graders and exit codes | cc-native |

## Benchmark catalogue and validity

| Doc / section | What it covers | Bucket |
|---|---|---|
| [evaluation-data-resources-landscape.md § 2. Benchmarks](../sdlc-lcm/evaluation-data-resources-landscape.md#2-benchmarks) | Benchmarks by domain; dated status table, validity audits, contamination detection, cyber benchmarks; Singularity-Bench (arXiv 2611.16591: agents building agents, Harbor reward hacking, the Breakwater extension; author-run); SWE-sweep (autonomous bug discovery, review-only licence) and FDE-Gym (forward-deployed engineering, arXiv 2610.22350) | sdlc-lcm |
| [research-agents-landscape.md § Mapping to the CC `/deep-research` Harness](../non-cc/knowledge-management/research-agents-landscape.md#mapping-to-the-cc-deep-research-harness) | Agent4Sci (arXiv 2610.28763): a testbed measuring how far agents get on 20 scientific ML benchmarks | non-cc |
| [mas-benchmarking-best-practices.md § 3.2 Trust & Validation](../sdlc-lcm/mas-benchmarking-best-practices.md#32-trust--validation) | Why benchmark scores can mislead: dataset bias and trust issues | sdlc-lcm |
| [ai-trend-signals-landscape.md § Prediction markets](../non-cc/reference/ai-trend-signals-landscape.md#prediction-markets) | AI prediction markets that settle on leaderboards (LMSYS Chatbot Arena, Epoch AI): a "best model" price is a bet on one ranking method on one date | non-cc |

## Building and maintaining a benchmark

| Doc / section | What it covers | Bucket |
|---|---|---|
| [mas-benchmarking-best-practices.md § 3.5 Creating and maintaining a benchmark](../sdlc-lcm/mas-benchmarking-best-practices.md#35-creating-and-maintaining-a-benchmark) | Design, validate, release, maintain; agentic-cax-gauge and Text2WetLab as worked examples | sdlc-lcm |
| [mas-benchmarking-best-practices.md § 3.1 Design Checklist](../sdlc-lcm/mas-benchmarking-best-practices.md#31-design-checklist) | Design criteria, outcome validity first | sdlc-lcm |

## Domain benchmarks

| Doc / section | What it covers | Bucket |
|---|---|---|
| [computer-use-agents-landscape.md § The OSWorld family](../non-cc/agents/computer-use-agents-landscape.md#the-osworld-family) | OSWorld-Verified and OSWorld 2.0 results, vendor scores labelled | non-cc |
| [cad-benchmarking-landscape.md](../non-cc/cax/cad-benchmarking-landscape.md) | What a CAD benchmark needs, published CAD benchmarks and ArchLang's evaluation | non-cc |
| [hermes-agent-analysis.md § Hermes Index](../non-cc/agents/hermes-agent-analysis.md#hermes-index-leaderboard) | Nous Research's vendor-run leaderboard across four suites, run inside Hermes Agent, with cost per task | non-cc |
| [browser-agents-landscape.md § Browser benchmarks with dates](../non-cc/agents/browser-agents-landscape.md#browser-benchmarks-with-dates) | Web-agent benchmarks with dates; HAL vs a vendor-run aggregator | non-cc |
| [agentic-database-access-landscape.md § Text-to-SQL benchmarks](../non-cc/infrastructure/agentic-database-access-landscape.md#text-to-sql-benchmarks) | BIRD and Spider 2.0 with dates, BIRD-RL | non-cc |
| [programmatic-tool-calling-analysis.md § LLM function-calling benchmarks](../non-cc/protocols/programmatic-tool-calling-analysis.md#llm-function-calling-benchmarks) | Function-calling benchmarks | non-cc |
| [agentic-ai-vulnerability-landscape.md § Benchmarks](../sdlc-lcm/agentic-ai-vulnerability-landscape.md#benchmarks) | Prompt-injection benchmarks | sdlc-lcm |
| [CC-memory-tooling-landscape.md § Benchmarks](../cc-community/CC-memory-tooling-landscape.md#benchmarks) | Memory benchmarks (LongMemEval) | cc-community |
| [CC-skills-adoption-analysis.md § Does Skill Injection Help? (WebDev-Skills-Bench)](../cc-native/agents-skills/CC-skills-adoption-analysis.md#does-skill-injection-help-webdev-skills-bench) | Whether injecting skills helps, per WebDev-Skills-Bench | cc-native |
| [fm-bench-analysis.md](../sdlc-lcm/fm-bench-analysis.md) | FM-Bench: long-horizon management with competing agents | sdlc-lcm |
| [mas-benchmarking-best-practices.md § Wet-lab protocol references](../sdlc-lcm/mas-benchmarking-best-practices.md#wet-lab-protocol-references) | Wet-lab benchmarks, including OpenAI's vendor-reported BioBasicsBench (100 data-interpretation tasks, no dataset link) | sdlc-lcm |

## Harness and agent comparisons

| Doc / section | What it covers | Bucket |
|---|---|---|
| [weco-aide-recursive-self-improvement-analysis.md § RSI-Exam, RSI-Compass, SearchEvo](../non-cc/reference/weco-aide-recursive-self-improvement-analysis.md#rsi-exam-rsi-compass-searchevo--measuring-whether-self-improvement-holds-up-added-2026-12-15) | Benchmarks for self-improvement: visible versus hidden inputs, and transfer to related tasks | non-cc |
| [weco-aide-recursive-self-improvement-analysis.md § Harness search results](../non-cc/reference/weco-aide-recursive-self-improvement-analysis.md#harness-search-results) | Harness-search methods (HarnessFlow, Harness², AIDE², RRSI, Self-HPO, SearchEvo, Meta-Harness): what is searched, reported result | non-cc |
| [agent-skill-evolution-research-landscape.md § Meta-Harness on Harvey's Legal Agent Benchmark](../non-cc/frameworks/agent-skill-evolution-research-landscape.md#meta-harness-on-harveys-legal-agent-benchmark) | Evolved vs vanilla harness on a legal benchmark: held-out split, one trial, model judge, transfer to other models | non-cc |
| [CC-agent-teams-orchestration.md § Benchmarking a MAS vs CC-Style Baselines](../cc-native/agents-skills/CC-agent-teams-orchestration.md#benchmarking-a-mas-vs-cc-style-baselines) | Comparing a multi-agent system against Claude Code-style baselines | cc-native |
| [llm-routers-gateways-landscape.md § When to Use What](../non-cc/infrastructure/llm-routers-gateways-landscape.md#when-to-use-what) | LiteLLM `agent_eval` (preview): pass rate, cost and duration per harness | non-cc |
| [llm-routers-gateways-landscape.md § Open / Self-Hostable Gateways](../non-cc/infrastructure/llm-routers-gateways-landscape.md#open--self-hostable-gateways) | LiteLLM Lens (early access): trace service plus a private-preview CLI comparing pass rate and cost across harness × model pairs | non-cc |

Related hubs: [security.md](security.md), [harness.md](harness.md), [agentic-web.md](agentic-web.md), [data.md](data.md), [cost.md](cost.md).
