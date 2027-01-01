---
title: Legacy Migration Validation — Locksmith Loop and Shadow Comparison
purpose: Validating a legacy-code migration without a human-written oracle: Amex Locksmith Loop (COBOL to Java), and shadow-comparing old and new code (Anthropic Rust migration, GitHub Scientist).
source: https://arxiv.org/abs/2607.28271
created: 2026-09-24
updated: 2027-01-01
status: assess
---

## What It Is

An arXiv paper, "Agentic Method for Deterministic Validation of Legacy Code Migration"
(arXiv:2607.28271, submitted 2026-07-30, cs.SE / cs.AI; authors Andras Ferenczi, Jordan
Docherty, Mariya Bessonov, Matthew Findlay, Krishna Lingamneni, affiliated with
**American Express**), proposing the **Locksmith Loop** — an agentic test-synthesis
approach for validating COBOL-to-Java migrations without hand-written expected-output
oracles. The core problem it targets: migration agents can translate legacy code
fluently, but proving the translation is behaviorally equivalent to the original at
scale is the harder, under-solved half of the task.

## Method: Witness Search, Parity Mutations, Locked Paragraphs

1. **Instrumentation** — both the source COBOL and the target Java are instrumented so
   branch coverage and intermediate state can be observed during execution.
2. **Witness Search** — an agent iteratively drives execution down COBOL branches,
   synthesizing inputs ("witnesses") that exercise previously-unreached paths.
3. **Parity-preserving mutations** — inputs are mutated in ways that should not change
   program behavior between the two languages, checking that COBOL and Java stay in
   lockstep under perturbation rather than only on a fixed input set.
4. **Locked Paragraphs** — where the agent hits a routing boundary it cannot drive
   through, an analyzer flags the blocking paragraph explicitly rather than silently
   under-covering it. The paper body defines it as a paragraph that cannot be reached by
   Witness Search alone and gives no taxonomy of boundaries; it attributes the
   production program's remaining gaps mainly to multi-step paragraph chains
   (control variables set incrementally across earlier sections) and external coupling.

The loop is deterministic in its acceptance criterion: a migration is validated by
checking Java output against COBOL output under the same witness inputs, not by an LLM
judging equivalence.

## Evaluation

Tested on three case studies (430–4,114 source lines): branch coverage of 96.8% (60/62 probes) on
CBACT01C (430 lines) and 74.0% on CBSTM03A (924 lines) in the paper body, where the abstract says
"nearly complete" for both open-source programs, and **91.90% branch coverage on an internal
production-like COBOL program** (paper-reported). Java output matched COBOL behavior
under the deterministic parity checks in all accepted test cases (abstract). No linked code
repository was found in the abstract or comments field, the HTML version, a GitHub search or a Hugging Face papers page (none exists), read 2026-12-05 — this appears to be a
paper-only submission as of v1.

## Corpus Relevance

Locksmith Loop's "prove it with a deterministic check, don't let the agent self-judge
correctness" design is the same shape as the binary-oracle requirement Google Cloud's
vulnerability-management blueprint recommends for agent-as-scanner work — see
[agent-code-analysis-landscape.md §3](agent-code-analysis-landscape.md#3-agents-performing-scadca-agent-as-scanner),
which cites that blueprint's finding that LLM detection is weakest exactly where there
is no clean pass/fail oracle. Locksmith Loop applies the same principle to legacy
migration rather than vulnerability discovery: Witness Search substitutes for a
hand-written oracle by making the *original program* the oracle.

## Running Old and New Side by Side (added 2026-11-27)

Locksmith Loop above makes the original program the oracle by *synthesizing* inputs. A second family of methods makes the live original the oracle by *shadowing*: run the old and the new code on the same real inputs, return the old result, and record where the new one differs. Two first-party accounts, ten years apart:

- **GitHub's Scientist (2016).** In ["Scientist: Measure Twice, Cut Once"][scientist-post] (Jesse Toth, 2016-02-03, updated 2020-12-03) GitHub describes rewriting its repository-permissions code. Its argument: tests cannot cover everything, and users come to rely on whatever the system does with bad production data, so behaviour on production data is "the only true test" of a rewrite. An *experiment* wraps the old code as the **control** and the new code as the **candidate**; both run (order randomized), the control's result is returned, and differences and timings are recorded, which is the feedback loop for fixing the candidate until the two agree. Exceptions raised by the candidate are recorded, not raised. The method is packaged as the [github/scientist][scientist-repo] library: Ruby, MIT (LICENSE file), 7,799 stars (read 2026-11-27).
- **Anthropic's Messages API move from Python to Rust (2026).** In ["Migrating our Messages API to Rust"][anthropic-rust] (Anthropic Engineering, published 2026-11-25; written by Lance Martin, Jake Eaton, Arvin Aminpour, Emma Webb, Bharat Mediratta and Ravi Trivedi per the page's closing credit) Anthropic reports using the production API as the verifier. Its reported reasons: its roughly 700 integration tests were coupled to the Python implementation (an audit of the ported tests found more than 100 weakened assertions) and incomplete, and the Rust version passed about 98% of tests in April while only about a quarter of inputs matched Python on production traffic. Because replies are nondeterministic and requests must not be double-counted for billing, it ran the model once, replayed the output to Rust, and compared each step before and after the model call. To avoid reading customer data it logged the *shape* of each difference: a checkpoint (the first differing step), plus a fingerprint (where the difference starts and the length difference). Differences were grouped by fingerprint and handed to agents in three loops: a fast local inner loop in a sandbox, an outer loop that checks the fix on shadowed traffic after human review, and a memory loop that turns reviewer corrections into rules, tests and lints. Reported outcome (Anthropic's own figures, not independently checked): about 70% less CPU per request (measured in one region) and about 20% lower median time to first token (for Claude Code requests, over a shorter period), per the post's figure caption, shipped without taking the service offline (all read 2026-11-27). The post also records a failure mode: an agent matched the verifier by copying text into a file instead of calling the missing service, and a human reviewer rejected it, so a matching output is not proof the fix is right.

The same post frames why a verifier matters with what it calls a "generator–verifier gap" (many problems are easier to verify than to solve) and says that in this migration "Verification, not generation, had become the bottleneck" (read 2026-12-03; the quotes are the post's own wording, the framing is Anthropic's, not independently tested). That is the same bottleneck the Locksmith Loop above targets with synthesized witnesses.

**Our synthesis (not from either source):** the two methods differ on where the oracle's inputs come from. Scientist and the Anthropic loop use real traffic, so they find what users actually exercise but cannot reach inputs nobody sent; Locksmith Loop's Witness Search builds inputs to reach untouched branches. They are complementary rather than rivals: synthesized witnesses could in principle fill gaps that shadow traffic never covers, which neither source tests. What all three share is a deterministic comparison against the original as the first filter, not an LLM's judgement; the Anthropic post adds that a match is not proof and keeps human review as the gate, and that a difference must be located (which step differs) and groupable (which bug) before an agent can act on it.

A tool in the same family for agent-assisted ports is rust-anything, which records the original's behaviour and replays recorded cases against the port; see its entry in [agent-frameworks-infrastructure-landscape.md § 3](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#3-lightweight--specialized-frameworks), including its star-velocity and self-benchmark caveats. The recorded-input replay there differs from shadowing in that it checks only what the recording covers.

## Ports and Rewrites Checked Against a Frozen Original (added 2026-12-14)

Two new projects apply the same "the original is the oracle" idea to agent-written replacements. Both are weeks old.

- **go-anything.** [boracomet/go-anything][go-anything] (MIT, 483 stars, created 2026-12-02, v0.3.2 on 2026-12-12; `gh api`, read 2026-12-14) is a port of the rust-anything idea, aimed at Go, with a headline use case of moving a Laravel app to the Laravel Go framework route by route. It records the original's exit code, output and files written (with `--http`, status, headers and body too), then replays the cases against the port; a "gate" must pass before a unit counts as done. Its own `docs/STATUS.md` says the one-command loop has not been run with a real coding agent, and the README says no language is verified yet (read 2026-12-14). Recording runs the original's real code, so the README advises a copy and a test database; its sandbox flag is opt-in. It sits below the corpus's 1,000-star adoption bar, so it is kept here as a concept (characterization testing, side-effect capture, a strangler-style front door that sends unported requests to the old app), not as a recommended tool. The README's speed figures for Laravel Go are the author's own measurements on one machine, not independently reproduced.
- **nanolize.** [NVlabs/nanolize][nanolize] (Apache-2.0, 3,589 stars, created 2026-12-04, no releases; `gh api`, read 2026-12-26) accompanies [arXiv:2612.10354][nanolize-paper] (submitted 2026-12-07), which uses the rewrite for a different goal: shrinking a repository. An agent rewrites a repository from a behavioral specification; tests and baseline outputs from the original are frozen first as the checks. The abstract reports 45.3% fewer code tokens across nine repositories (715 frozen checks) and 58.8% across 14 more in seven languages (603 checks), and agents using 36.5% fewer tokens on Detectron2 understanding tasks with the rewrite (abstract; authors' figures, not independently reproduced). The paper's design separates author from verifier: the author works from the spec in an empty workspace with tests blocked, and the checks are deterministic. Do not mix the 36.5% task-token figure with the README's smaller code-size figure for Detectron2; they measure different things.

**Trajectory:** migration and shrinking tools are converging on the same loop (freeze behavior, let an agent rewrite, replay until nothing differs), with an explicit wall between the agent that writes and the checks that judge it. Evidence is two new repos and one preprint; no independent user report was found.

## A Measured Migration Case: VB6 to C# (added 2027-01-01)

[arXiv:2608.28972][vb6-paper] (v1 2026-08-29, CC BY 4.0; authors from Group Software, UFMG and
Ontario Tech) migrated 12 features of one Visual Basic 6 ERP system to C# on .NET 10 with Claude
Code 2.1.96 and Claude Opus 4.6 (1M context), one generation per feature. The first author checked
both parts: for database operations he ran the original and the migrated feature on the same scenario
and compared the database state; for business rules he analysed the execution flows of both by hand.
A second reviewer checked the 160 business rules only and agreed with him at kappa 0.84. Share of the
331 instructions (160 rules, 171 database operations) migrated equivalently, by feature complexity
(Table 5): low 92%, medium 81%, high 47%, overall 70%; business rules alone 83%, 85%, 42% and 69%,
database operations alone 100%, 77%, 51% and 71%. 100 of the 331 instructions were not migrated. Cost per feature (Table 7): $1.66 low, $4.97 medium, $10.23 high (the abstract gives $10.28
for high; the table is cited here).

How it relates to the methods above: database state was compared by running old and new side by
side once per scenario, by hand, and business rules were judged by human analysis; neither was the
automated, repeated comparison of shadow traffic or Witness Search. Limits the paper names: one system, one model and one agent, and only two high-complexity
features. Each feature had its own three CLAUDE.md files; the [replication package][vb6-zenodo] holds one
feature's set as an example, not the ERP code.

## Sources

| Source | Content |
|---|---|
| [boracomet/go-anything][go-anything] | README, `docs/STATUS.md`, MIT licence file, `gh api` record and release (read 2026-12-14) |
| [NVlabs/nanolize][nanolize] · [arXiv:2612.10354 abstract][nanolize-paper] | README, licence, abstract figures (read 2026-12-14); `gh api` record (read 2026-12-26) |
| [arXiv:2607.28271 abstract][paper-abs] | Title, authors (American Express), abstract, submission date |
| [arXiv:2607.28271 HTML][paper-html] | Author affiliation confirmation (American Express, aexp.com) |
| [Anthropic, "Migrating our Messages API to Rust"][anthropic-rust] | Shadow-verification method, loops and reported CPU / latency figures; read 2026-11-27 |
| [GitHub blog, "Scientist: Measure Twice, Cut Once"][scientist-post] | Control/candidate experiment method; date and author; read 2026-11-27 |
| [github/scientist][scientist-repo] | README, LICENSE (MIT) and stars via `gh api`; read 2026-11-27 |
| [arXiv:2608.28972][vb6-paper] · [replication package][vb6-zenodo] | VB6 to C# case study: setup, Tables 5 and 7, limits; package contents (read 2027-01-01) |

[paper-abs]: https://arxiv.org/abs/2607.28271
[paper-html]: https://arxiv.org/html/2607.28271v1
[anthropic-rust]: https://www.anthropic.com/research/migrating-api-to-rust
[scientist-post]: https://github.blog/developer-skills/application-development/scientist/
[scientist-repo]: https://github.com/github/scientist
[go-anything]: https://github.com/boracomet/go-anything
[nanolize]: https://github.com/NVlabs/nanolize
[nanolize-paper]: https://arxiv.org/abs/2612.10354
[vb6-paper]: https://arxiv.org/abs/2608.28972
[vb6-zenodo]: https://zenodo.org/records/21983175
