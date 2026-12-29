---
title: Test- and Eval-Driven Development Landscape (TDD, BDD, PBT, EDD, Tripwires)
purpose: Compares the write-the-check-first practices (TDD, BDD, property-based testing, EDD) and the tripwire tests and evals that guard them, with first-party sources and how coding agents use each.
status: assess
created: 2026-11-27
updated: 2026-12-29
---

**Details:** read from first-party pages on 2026-11-27. Vendor and company statements are labelled as their own claims.
Volatile facts carry `(read 2026-11-27)`. Abbreviations are expanded at first use; shared terms are in the [glossary](../glossary.md).

Four practices share one loop: state what correct looks like as a runnable check, watch it fail, then make the
code (or the prompt, tools and harness) pass it. They differ in who writes the check, what a pass means and whether
the check can be repeated exactly. This doc compares them, goes deep on eval-driven development (EDD), and then covers
**tripwires**: checks whose job is to fail when something drifts, including when the test suite itself has gone soft.

Existing coverage is linked, not repeated: the discipline ladder (TDD to BDD to EDD to spec-driven development) is in
[agentic-engineering-disciplines-landscape.md](agentic-engineering-disciplines-landscape.md); eval tools, datasets and
the EDD-as-methodology framing are in
[evaluation-data-resources-landscape.md](evaluation-data-resources-landscape.md#why-this-catalog-exists-edd-as-methodology);
metrics are in [agent-evaluation-metrics-landscape.md](agent-evaluation-metrics-landscape.md); spec-driven
frameworks are in [spec-driven-frameworks-landscape.md][sdd]; guardrail tripwires are in
[openai-agents-sdk-analysis.md § Guardrails][oai-guard].

## What It Is

| Variant | The loop in one line | What changes versus the others |
|---|---|---|
| **TDD** (test-driven development) | Write a failing unit test, make it pass with the least code, refactor, repeat | The baseline. A developer writes the test; the answer is exact and repeatable |
| **BDD** (behaviour-driven development) | Write the behaviour as a business-readable scenario, automate it, then build to it | The check doubles as a shared specification for non-programmers |
| **PBT** (property-based testing) | State a rule that must hold for every input; a library generates the inputs and reports the simplest failing example it finds | The author writes the property, not the examples; inputs are machine-chosen; for LLM output, see [property-based checks on agent output](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#verification--fact-checking) |
| **EDD** (eval-driven development) | Write the eval (dataset plus grader) for the behaviour first, run a baseline, change the agent, compare experiments | Outputs are non-deterministic and several answers can be right, so a score replaces a boolean |

- **TDD.** Martin Fowler's page, updated 2023-12-11, gives the steps as write a test, write the code until it passes,
  refactor, after an initial list of test cases ([Fowler][fowler-tdd]). It credits Kent Beck with developing it in the
  late 1990s as part of Extreme Programming and names neglecting the refactor step as the commonest way to get it
  wrong. Fowler's second benefit is design pressure: writing the test first forces the interface to be thought
  through before the implementation.
- **BDD.** Dan North's origin essay started from renaming tests: methods named as sentences (a "should" template),
  so a failing test names the intended behaviour, and acceptance criteria made executable ([North][north-bdd]).
  Cucumber's Gherkin reference defines the executable-specification format: a Feature holds Scenarios made of
  Given (context), When (action) and Then (outcome) steps in plain language ([Gherkin][gherkin]). Wikipedia states
  that BDD is often mistaken for a refinement of TDD; its purpose is shared understanding ([Wikipedia BDD][w-bdd],
  secondary).
- **PBT.** Hypothesis, the Python library, describes the practice as writing tests that should pass for all inputs in
  a described range, letting the library pick inputs including edge cases the author did not think of; on failure
  it reports the simplest failing example it can find ([Hypothesis docs][hyp-docs], [Hypothesis site][hyp-site]).
  The origin paper (QuickCheck, Claessen and Hughes, 2000) was not readable in this pass (see Not included).
- **EDD.** Covered in depth below.

## Comparison

| Practice | The check | Written by | Pass criterion | Deterministic? | Typical tooling | First-party source |
|---|---|---|---|---|---|---|
| TDD | Unit test with exact expected value | Developer | Assertion holds | Yes | xUnit-family frameworks (pytest, JUnit) | [Fowler][fowler-tdd] |
| BDD | Gherkin scenario bound to step code | Developer plus business and test roles | Every step passes | Yes (the step code is ordinary tests) | Cucumber | [Gherkin][gherkin], [North][north-bdd] |
| PBT | Property over generated inputs | Developer | Property holds for every generated input | How a failure is replayed was not read (the docs list a "Replaying failed tests" page) | Hypothesis (Python); other languages have their own libraries | [Hypothesis docs][hyp-docs] |
| EDD | Dataset of inputs, optional reference outputs, plus code and LLM-judge graders | Product, domain experts and engineers, often seeded from real runs | Score at or above a threshold, with no regression on previously passing examples | No: model output varies run to run | LangSmith, DeepEval, Inspect, Harbor and similar ([catalog][eval-cat]) | [Paper][arxiv-abs], [LangChain][lc-edd], [Airbnb][airbnb-edd] |

Reading the table: the first three produce a boolean you can trust to repeat; EDD produces a distribution, so the pass
criterion, the grader's own reliability and the dataset's coverage all become things to maintain. The practices stack
rather than compete: an agent harness still needs TDD-style tests for its deterministic code, and EDD for the model
behaviour on top.

## EDD in Depth

### The paper's process model

Xia, Lu, Zhu and others, [Evaluation-Driven Development and Operations of LLM Agents][arxiv-abs] (arXiv 2411.13768;
first submitted 2024-11-21, revised through v3 on 2025-11-17, marked "submission under review" (read 2026-11-27)).
Its framing: evaluation should be a continuous, governing function across the lifecycle, not a terminal checkpoint,
and the authors call the approach EDDOps (evaluation-driven development and operations). The abstract page shows v3
under that title; the full text was read from the v2 HTML ([v2 HTML][arxiv-html]), whose title is "Evaluation-Driven
Development of LLM Agents", so details below are v2 and may differ in v3.

- **Evidence base.** A multivocal literature review (MLR, academic plus industry sources) of 134 academic and 27
  grey-literature sources. In the academic set, 93.28% (125/134) of evaluations happen before deployment, while
  post-deployment (2.24%) and continuous (4.48%) evaluation are rare (v2, authors' own count).
- **How it relates to TDD and BDD.** The paper says its approach builds on their iterative feedback (TDD) and shared
  requirements (BDD) but extends past their pre-deployment, deterministic focus to non-deterministic behaviour and
  post-deployment evolution.
- **Process model, four steps.** (1) define an evaluation plan (goals, governance and risk-based priorities);
  (2) develop evaluation test cases, choosing benchmarks and frameworks; (3) conduct offline (development-time) and
  online (runtime) evaluations; (4) analyse and improve, where results drive both runtime adaptation and offline
  redevelopment.
- **Reference architecture.** Three layers, namely a supply-chain layer, an agent layer and an operation layer; the
  operation layer holds the evaluation component and AgentOps (agent operations) infrastructure for logging and
  observability. The paper's case study is an Australian tax-assistant agent, evaluated with DeepEval, pre-deployment
  and offline only, with a pilot of online tracing in a simulated environment (the authors' own report).

### LangChain's practice (vendor blog, 2026-11-09)

[What is eval-driven development?][lc-edd] (Divya Santhanam, LangChain) calls EDD the agent analogue of TDD and
reduces it to three steps (all statements are the vendor's own, written around its LangSmith product):

1. **Define what good looks like**, one behaviour at a time, as a short spec: when it should happen, what the agent
   does, what it must not do, and which existing behaviours must keep working. The spec must be scoreable as pass or
   fail.
2. **Write the eval before building.** Build a dataset (real runs are the preferred source), write an evaluator (code
   when the check is deterministic, LLM-as-judge when not), and run a baseline experiment. Examples for the missing
   feature fail at baseline; the rest record what already works.
3. **Make the change and compare experiments.** Look past the average to per-example regressions, read traces to see
   why something failed, and turn production failures into new dataset examples.

The post's "Common mistakes" section lists five, among them checking only the average score and adding evals not tied to a specific failure or change.
For agents that act in an environment, it says to check the state left behind, not just the answer, using
the Harbor harness (an open-source framework, per the post; not checked further here).

### Airbnb's practice (company engineering blog)

[Eval-driven development: Lessons from evaluating GenAI at scale][airbnb-edd] (Airbnb Engineering, five named authors)
calls EDD the generative-AI analogue of TDD and says the habit starts from looking at real outputs. Its recommendations,
stated as the company's own and explicitly "not intended to be prescriptive":

- Five principles: define goals and gates up front, let observed errors define metrics, keep the evaluator set small
  (3 to 5 calibrated LLM judges preferred over 20 to 30 noisy ones), appoint a human decision-maker, collaborate
  with product partners continuously.
- Three layered methods: programmatic checks first, LLM-as-judge second, human evaluation to calibrate the stack.
- Calibrate a judge against a golden set of 50 to 100 labelled examples that includes bad examples, targeting
  agreement in the high 80s to 90s per cent.
- For agents, evaluate the trajectory (traces, tool calls, subagent order), not only the final answer.
- Mirror evals in production: its walkthrough samples 5% of live de-identified traffic daily and feeds new failure
  modes back as new evals.

### Anthropic's forward deployed engineering practice (vendor article, 2026-12-07)

[How Anthropic's engineers turn ideas into AI agents][anthropic-fde] (Abby Sticha, Anthropic, read 2026-12-09) describes
the process Anthropic's forward deployed engineers use with large enterprises, in five phases: prioritize, discover and
design, build and prove it in production, go live, sustain. The eval-relevant parts, all stated as Anthropic's own practice:

- **Acceptance criteria before the build.** Accuracy targets, a short list of critical errors agreed with risk and
  compliance, human-in-the-loop checkpoints and business metrics are agreed in writing with the teams who sign off.
  Targets start as estimates, are adjusted after real experiments, then locked before production testing, "because a
  bar that keeps moving is a common reason a go-live is delayed". The bar gates go-live; it is not a ceiling.
- **Golden dataset from production.** Real cases with the inputs the agent sees and the outputs the work should produce,
  ideally built from snapshots of live systems rather than hand-picked historical cases; each SME correction becomes a
  new eval case.
- **Hillclimbing loop.** Run the full set (several trials per case), have SMEs read the traces, cluster the failures
  (the team parses trajectories with Claude Code and fixes the most common failure mode first, not the most recent
  case), patch the primitives (system prompt, tools or skills), then rerun the full set to check for regressions. The
  team often corrects the ground truth as well as the agent.
- **Guards against overfitting and cost.** Keep a held-out set that hillclimbing never uses and check it before each
  release, since repeated prompt and skill changes "can tune the agent to the eval set rather than the task"; set a
  budget and a stop rule before starting, because every round reruns all cases and graders.
- **Shadow mode before go-live.** The agent runs in production shadow mode next to the team that does the work today,
  and the go/no-go decision rests on that evidence.

The hillclimb figure's caption says "Figures are illustrative", so no rates are read off the article's charts here. The structure matches the LangChain and
Airbnb practices above (criteria first, traces read by people, failures fed back as cases); what it adds is the
sign-off side: criteria agreed with risk and compliance, and a bar locked before production testing.

Anthropic also publishes a self-paced [Claude Forward Deployed Engineer learning path][anthropic-fde-path] for builders who work with client teams. The path page lists 11 numbered courses and about 9.5 hours, ending in a pilot plan for a customer use case, and says nine of the courses are shared with its Developer path (read 2026-12-16). Which of these courses, if any, cover evals was not checked. Concept: the customer-facing engineering role taught as a course path that ends in a pilot plan. Trajectory: unknown.

### Offline versus online, and regression sets

| Aspect | Offline evals | Online evals |
|---|---|---|
| When | Before release, in development and continuous integration (CI) | On live traffic after release |
| Inputs | Curated dataset, golden outputs | Sampled real traces |
| Role | Compare versions, block regressions | Find cases the dataset never had, feed the dataset |
| Sources | [Paper][arxiv-abs], [LangChain][lc-edd] (CI plus production) | [Paper][arxiv-abs], [Airbnb][airbnb-edd] (5% sampling) |

A **regression set** is the part of the dataset that records behaviour that already works, so a change that fixes one
case but breaks another shows up per example (LangChain's VPN how-to versus ticket example is its own illustration).
Both vendors tie the dataset's growth to observed failures, which is the EDD counterpart of "add a test for every bug".

Contrast worth keeping: Hamel Husain's cautionary essay, cited in the
[existing EDD section](evaluation-data-resources-landscape.md#why-this-catalog-exists-edd-as-methodology), argues for
finding real failure modes before encoding evals; Airbnb's "look at your data" rule says the same.

## Tripwires

A tripwire here means a check that is designed to fail loudly when something drifts, and so protects the other checks.
No single standard term covers all of the cases below; the names are the sources' own.

| Tripwire | What it detects | Mechanism | Source |
|---|---|---|---|
| **Mutation testing** | A test suite that cannot catch faults | Tool seeds small faults ("mutants") into the code, runs the tests, and counts mutants killed (tests fail) versus survived (tests pass) | [Stryker][stryker], [PIT][pit], [mutmut][mutmut] |
| **RED-first check** | A new test that can never fail | See the TDD step: run the new test, confirm it fails for the expected reason before writing the code | [Wikipedia TDD][w-tdd] (secondary) |
| **Guardrail tripwire** | Unsafe or off-policy agent input, output or tool call at runtime | A guardrail function sets a tripwire flag; the runner raises an exception and halts the run | [OpenAI Agents SDK guardrails][oai-guardrails], KB: [Guardrails][oai-guard] |
| **Eval regression gate** | A change that degrades a behaviour that used to work | Baseline-versus-experiment comparison in CI per example | [LangChain][lc-edd] |
| **Judge calibration** | A drifting LLM judge | Re-score the golden set; Airbnb says to "Recalibrate periodically as failure modes evolve" (treating falling agreement as drift is our synthesis) | [Airbnb][airbnb-edd] |

Details per row:

- **Mutation testing.** Stryker's docs: mutants are inserted automatically, tests are run for each, a failing run kills
  the mutant, a passing run means it survived; the killed percentage measures test effectiveness ([Stryker][stryker]).
  PIT (Java) makes the contrast with line coverage explicit: coverage shows only which code ran, not whether the tests
  could detect a fault in it, and tests without assertions are the extreme case; PIT calls itself fast and
  build-tool-integrated, which is its own claim ([PIT][pit]). mutmut (Python) runs pytest per mutant, can resume
  interrupted runs and applies a mutant to disk for inspection; the docs warn to commit the file first ([mutmut][mutmut]).
  Cost: one test-suite run per mutant, so these are scheduled or scoped runs, not every-commit gates.
- **Never-failing tests.** Wikipedia's TDD page gives the purpose of the RED step as showing that new code is needed,
  that the harness works and that the new test is not flawed and will always pass ([Wikipedia TDD][w-tdd], secondary).
  Mutation testing is the after-the-fact version of the same check. Our synthesis: a test that pattern-matches source
  text can pass forever when the pattern is over-broad, because it also matches comments or look-alike names (one project's case, below).
- **Guardrail tripwires** are a runtime concept, not a test: the OpenAI Agents SDK runs input and output guardrails and
  raises a tripwire exception when triggered; in default parallel mode the agent may already have spent tokens or
  run tools before an input tripwire fires, while blocking mode stops it first ([docs][oai-guardrails]). The same
  idea turned into an eval: feed known-bad inputs and assert the tripwire fires.
- **Canary and sentinel tests** (a fixed known-answer probe that must always pass or always fail) are a common
  practice name, but no first-party definition was read in this pass; not claimed here.

### A practitioner protocol (one project's report)

A practitioner from another project (2026-11-24, unverified beyond that project) reports one check and proposes a
protocol around it; treat both as one team's experience, not a standard.

Reported: a manual mutation probe. Eight hand-picked bugs were injected one at a time in a throwaway worktree, and
the tests caught all eight (the report says the sample was hand-picked and is not a coverage claim). The same report
found a source-text test that could never fail: a case-insensitive pattern also matched a longer look-alike name,
fixed by anchoring the pattern and checking that the test now fails.

Proposed, not reported as practised:

1. Commit the new tests alone first (RED) and require each to fail by assertion, not by a syntax or setup error.
2. Record that commit; implement (GREEN) with the test directory unchanged, checked by a diff of the test paths since
   the RED commit being empty.

The adds over the primary sources are the read-only-tests rule (it would stop an agent from weakening a test to get
green) and the RED-commit record. Whether to enforce it with a hook is a settings decision for the repository owner.

## How Agents Use Them

- **Coding agents as test consumers.** The Ralph loop already uses TDD red-green-refactor markers as its stop
  condition and notes it has no BDD switch: see [CC-ralph-enhancement-research.md](../cc-native/agents-skills/CC-ralph-enhancement-research.md).
  The discipline ladder maps TDD's red-green-refactor to a per-task stop condition and BDD's Given-When-Then to
  task boundaries: [agentic-engineering-disciplines-landscape.md](agentic-engineering-disciplines-landscape.md).
- **Agents writing tests first.** The test-first order protects against an agent writing tests that merely mirror its
  own implementation; the RED-first and read-only rules above are the proposed controls. This is our synthesis, not a measured
  result.
- **Agents writing property tests.** The Hypothesis team published a paper and a Claude Code command in which Claude
  writes and runs Hypothesis tests and found real bugs in numpy, pandas and other packages (their own report, linked
  from the [Hypothesis articles page][hyp-articles], read 2026-11-27; the linked paper itself was not read).
- **Agents writing generators for property tests.** Datadog Systems Research's [Ephyra][ephyra] is a Rust property-based testing library whose README says it has an agent write a simple input generator, measure code coverage, and rewrite the generator to reach new regions (the README contrasts this with coverage-guided fuzzing, which mutates inputs). It is MIT-licensed (LICENSE file), created 2026-10-16, last pushed 2026-12-07, 851 stars, no GitHub releases (one tag, v0.0.1); the README calls almost all the code experimental and subject to change (`gh api` and README read 2026-12-08). The measured benefit is the repository's [TROPHIES.md][ephyra-trophies], a self-reported list of upstream bug reports: 514 bugs in 27 projects, 318 fixed or partly fixed (as stated there, read 2026-12-08; the file warns statuses may be stale). Three linked reports were opened and exist: Turso issue 10339 (closed as completed), a SQLite forum post on R-Tree and Geopoly NULL storage (posted 2026-11-03, marked resolved) and PostgreSQL BUG 19758 (nested BETWEEN, no reply on the page). The other counts were not checked, and the list repeats a few links and contains a row labelled "weak candidate, not filed", so treat the totals as the authors' tally.
- **Property tests for user interfaces.** [Bombadil][bombadil] (Antithesis, MIT) explores a web or terminal interface with weighted random actions and checks properties written in TypeScript, with time operators such as `always`, `eventually` and `next` ([manual][bombadil-manual]). The built-in browser properties already flag HTTP errors, uncaught exceptions and console errors. No model runs in the loop; an agent can write the specification and gets back a trace that `--reproduce` replays, although the manual does not guarantee that every replay succeeds. Chromium is the default, Firefox and Ladybird work through WebDriver BiDi. Version 0.9.0 released 2026-12-17, 4,139 stars (`gh api` and manual read 2026-12-18). Its author Oskar Wickström calls it property-based testing, not formal verification, because testing cannot prove the absence of bugs, and reports that random walks beat a model choosing the next action in their trials, with targeted walks better still ([ai-that-works, 2026-12-08][aiw-bombadil]; single source, no figures given).
- **Agents writing proofs.** [PDD Kit][pdd-kit] (Proof-Driven Development Kit, MIT `LICENSE.md`, copyright GitHub) gives a coding agent skills and a command-line tool for formal verification: the agent writes the wanted behaviour as logical rules (a specification), a person approves them (for anything larger than one small pure function), and the agent runs a verifier and adds the proof check to CI. A passed proof covers every input the specification covers, under its stated assumptions, where a test covers its examples. The README lists Lean, Verus (Rust), LemmaScript (TypeScript), Pulse (C and C#) and Gobra (Go). Protocols and some state machines get a TLA+ model (TLA+ is a language for specifying systems) that is model-checked and tied to the code by tests, which does not prove the code, and a language with no backend, such as Python, stays trusted with tests ([proof backends][pdd-backends]). The README warns that a wrong or missing rule can let proven code do the wrong thing. It calls the kit a research prototype from Microsoft Research and GitHub Next that can change significantly between releases: created 2026-12-09, release 0.0.20 and last push on 2026-12-26, 1,189 stars (`gh api`, README and docs read 2026-12-29). The [0.0.20 release notes][pdd-rel] say TLA+ checks no longer pass a model when the checker checked nothing or warned that it could miss a violation, so a verifier's wiring needs its own tripwire (our reading). Documented only: we installed and ran nothing, and the README reports no measured benefit. Verus and other verified-Rust tools are compared in [the disciplines landscape][loop-verif].
- **Agents as the system under EDD.** [Evaluation-data catalog][eval-cat] lists the graders and datasets;
  `/claude-api build-eval` and `hillclimb` are documented there as EDD loops inside Claude Code. For checks that must
  hold when the verifier is itself probabilistic, see
  [agent-probabilistic-verification-analysis.md](agent-probabilistic-verification-analysis.md).
- **Eval output written for coding agents.** CrewAI's [`crewai eval` beta][crewai-evals] is described by its vendor as an experimental open-source CLI that scores the most recent traced crew or Flow run, names the failing role or step, and writes a structured markdown brief plus a non-zero exit code so Claude Code, Codex or CI can decide to iterate or revert (vendor blog, read 2026-12-04; the blog states no date and no licence, and humans still review the resulting changes). The code is in the MIT-licensed `crewAIInc/crewAI` repository (`lib/cli`, an `experimental` eval module whose docstring says it evaluates the last traced run through CrewAI AMP, the hosted platform; `gh api` read 2026-12-04); no result showing the loop improves agents was read.

## Not Included

- **QuickCheck origin paper** (Claessen and Hughes, 2000): the copy found returned binary data and the publisher page
  returned 403; cited only through Hypothesis's own docs.
- **Kent Beck's "Canon TDD"** and the practitioner Medium post "From TDD to EDD": both returned 403 to the browser
  tier; Fowler's page (which summarises Beck) stands in. Wikipedia and GeeksforGeeks were read only as secondary
  sources; GeeksforGeeks is not cited.
- **Mutation testing cost and score thresholds**: no first-party benchmark read; none stated.
- **Seeded random generators as a stand-in for a PBT library** (from the practitioner lead): not verified against
  any library docs, so dropped.
- **Other eval vendors' EDD posts** (Braintrust, DeepEval): already cited in the
  [existing section](evaluation-data-resources-landscape.md#why-this-catalog-exists-edd-as-methodology).

Entries that fail the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (checked 2026-12-29):

| Name | Reason | Date | Link |
|---|---|---|---|
| TransForge (Mercedes-Benz Research and Development India) | (criterion 3) adopted or proven: 33 stars, no GitHub releases (`gh api` 2026-12-29); alive (last push 2026-12-21), EPL-2.0 `LICENSE`; the README names no independent users and states no measured benefit. It is an agent loop for converting legacy code. In the code read (not run), the [salvage check][tf-check] confirms that each citation not marked unknown names a declared file at the pinned commit with a line or byte range inside it, and that extracted PNG images match their declared dimensions and hash; the cited text itself is matched only for rule records with a definition pattern. The README says the public snapshot omits the internal tests. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-29 | <https://github.com/mercedes-benz/transforge> |

## Sources

| Source | Used for |
|---|---|
| [arXiv 2411.13768 abstract][arxiv-abs] | EDDOps paper: title, dates, abstract (read 2026-11-27) |
| [arXiv 2411.13768v2 HTML][arxiv-html] | Process model, architecture, MLR counts |
| [LangChain: What is EDD?][lc-edd] | Three-step practice (vendor blog) |
| [Airbnb: EDD lessons][airbnb-edd] | Principles, calibration, production sampling (company blog) |
| [Anthropic: How Anthropic's engineers turn ideas into AI agents][anthropic-fde] | Acceptance criteria, golden dataset, hillclimbing loop, held-out set (vendor article, 2026-12-07, read 2026-12-09) |
| [Martin Fowler: Test Driven Development][fowler-tdd] | TDD loop and benefits (first-party practitioner page) |
| [Dan North: Introducing BDD][north-bdd] | BDD origin |
| [Cucumber Gherkin reference][gherkin] | Executable-specification format |
| [Wikipedia: TDD][w-tdd], [Wikipedia: BDD][w-bdd] | Secondary context only |
| [Hypothesis docs][hyp-docs], [site][hyp-site], [articles][hyp-articles] | PBT definition, agent-written tests |
| [Stryker][stryker], [PIT][pit], [mutmut][mutmut] | Mutation testing |
| [OpenAI Agents SDK guardrails][oai-guardrails] | Guardrail tripwires |
| [Ephyra][ephyra], [TROPHIES.md][ephyra-trophies] | Agentic property-based testing library; self-reported upstream bug list (read 2026-12-08) |
| [Bombadil][bombadil], [manual][bombadil-manual], [ai-that-works 2026-12-08][aiw-bombadil] | Property-based testing for web and terminal interfaces; its author's talk (read 2026-12-18) |
| [PDD Kit][pdd-kit], [proof backends][pdd-backends], [0.0.20 release notes][pdd-rel] | Proof-driven development kit for coding agents; README, `LICENSE.md`, `gh api` (read 2026-12-29) |
| [TransForge salvage check][tf-check] | What TransForge's citation check verifies; with its README, `LICENSE` and `gh api` record (read 2026-12-29) |
| [CrewAI Evals beta][crewai-evals] | Vendor blog: experimental `crewai eval` CLI, agent-readable brief, exit code (read 2026-12-04) |

[sdd]: ../non-cc/frameworks/spec-driven-frameworks-landscape.md
[pdd-kit]: https://github.com/githubnext/pdd-kit
[pdd-backends]: https://github.com/githubnext/pdd-kit/blob/main/packages/core/docs/proof-backends.md
[pdd-rel]: https://github.com/githubnext/pdd-kit/releases/tag/0.0.20
[loop-verif]: agentic-engineering-disciplines-landscape.md#loop-engineering-in-practice
[tf-check]: https://github.com/mercedes-benz/transforge/blob/main/src/checks/salvage.ts
[oai-guard]: ../non-cc/frameworks/openai-agents-sdk-analysis.md#guardrails
[eval-cat]: evaluation-data-resources-landscape.md
[arxiv-abs]: https://arxiv.org/abs/2411.13768
[arxiv-html]: https://arxiv.org/html/2411.13768v2
[lc-edd]: https://www.langchain.com/blog/what-is-eval-driven-development
[airbnb-edd]: https://airbnb.tech/ai-ml/eval-driven-development-lessons-from-evaluating-genai-at-scale/
[anthropic-fde]: https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents
[anthropic-fde-path]: https://anthropic-partners.skilljar.com/path/claude-fde
[fowler-tdd]: https://martinfowler.com/bliki/TestDrivenDevelopment.html
[north-bdd]: https://dannorth.net/blog/introducing-bdd/
[gherkin]: https://cucumber.io/docs/gherkin/reference/
[w-tdd]: https://en.wikipedia.org/wiki/Test-driven_development
[w-bdd]: https://en.wikipedia.org/wiki/Behavior-driven_development
[hyp-docs]: https://hypothesis.readthedocs.io/en/latest/
[hyp-site]: https://hypothesis.works/
[hyp-articles]: https://hypothesis.works/articles/
[stryker]: https://stryker-mutator.io/docs/
[pit]: https://pitest.org/
[mutmut]: https://mutmut.readthedocs.io/en/latest/
[oai-guardrails]: https://openai.github.io/openai-agents-python/guardrails/
[crewai-evals]: https://www.crewai.com/blog/crewai-evals-beta-built-for-claude-code-codex-and-antigravity-first
[ephyra]: https://github.com/datadog-labs/ephyra
[ephyra-trophies]: https://github.com/datadog-labs/ephyra/blob/main/TROPHIES.md
[bombadil]: https://github.com/antithesishq/bombadil
[bombadil-manual]: https://antithesishq.github.io/bombadil/
[aiw-bombadil]: https://github.com/ai-that-works/ai-that-works/tree/main/2026-12-08-property-testing-formal-verification-for-uis
