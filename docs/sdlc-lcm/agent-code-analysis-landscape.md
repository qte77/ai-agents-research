---
title: Agent Code Analysis Landscape — SCA & DCA for AI Coding Agents
purpose: Static (SCA) and dynamic (DCA) code analysis for AI coding agents, in both directions (of agent code, and by agents), the tooling, the CI matrix and sandboxing as an analysis boundary.
status: assess
created: 2026-07-23
updated: 2026-12-31
---

## What It Is

Two analysis modes bound a non-deterministic coding agent: **static code analysis (SCA)**
— inspecting source/config without running it — and **dynamic code analysis (DCA)** —
observing behavior at runtime. Both apply in **two directions**:

1. **Analysis _of_ agents** — scanning agent-generated code, skills, and Model Context Protocol (MCP) tool
   surfaces for vulnerabilities before they reach the host or the repo.
2. **Agents _performing_ analysis** — LLM agents used as the vulnerability-discovery
   engine (agent-as-scanner).

The ICLR 2026 paper [_A Framework for Formalizing LLM Agent Security_][iclr-formalize]
(Siu, He, Montgomery et al.) argues **why both modes are needed, not either alone**: it
decomposes agent security into four properties (task alignment, action alignment,
authorized instruction following, data isolation) and notes "the same action can
represent legitimate behavior or a security violation depending on who commanded it."
Static oracle-verification classifies an action pre-execution; dynamic monitoring is
required because single-shot benchmarks "miss temporal violations by resetting context
between evaluations" — provenance and information flow must be tracked _across_ turns.

This doc catalogs the tool mechanics and CI integration. For the vulnerability
_scoring/taxonomy_ layer (AIVSS, MITRE ATLAS) see
[agentic-ai-vulnerability-landscape.md](agentic-ai-vulnerability-landscape.md); for the
agent-config scanner (AgentSeal) and governance frameworks see
[ai-security-governance-analysis.md](ai-security-governance-analysis.md); for MAESTRO
multi-agent threat modeling see [mas-security-framework.md](mas-security-framework.md).
This landscape cross-references those rather than duplicating them.

## 1. Static Analysis (SCA) — analyzing agent code

| Tool | What | Agent integration | License |
|---|---|---|---|
| [CodeQL][codeql] | GitHub's semantic code-scanning engine | Default or advanced setup; SARIF upload; **Copilot Autofix** proposes AI fixes on alerts | Source-available (GitHub) |
| [Semgrep][semgrep] | 10,000+ rules, CI-job model | GitHub Actions / GitLab CI; findings to GHAS/GitLab dashboards | LGPL-2.1 (OSS engine) |
| [Semgrep Guardian][guardian] | Purpose-built for **AI-agent-generated code** | Bundles Semgrep **MCP server + Hooks + Skills** in one install; hooks scan every file an agent generates (the docs name a hook or an MCP tool call, depending on the integration); scans via Semgrep Code + Supply Chain + Secrets | Commercial-tiered |
| [Bandit][bandit] | Python AST security linter | CLI / pre-commit / CI (used in this estate's own CI) | Apache-2.0 |
| [Trivy][trivy] | All-in-one: deps, containers, IaC, secrets, SBOM | CLI / CI action | Apache-2.0 |
| [agent-audit][agent-audit] | Static analyzer for **agent frameworks** | 66 rules mapped to OWASP Agentic Top 10 (README-reported; the repo description says 51 and the README's per-category table sums differently, so treat the count as unverified); tool-boundary-aware taint (tracks `@tool` params → `eval`/`subprocess`/`cursor.execute`); LangChain/CrewAI/AutoGen/AgentScope | MIT (`gh api` 2026-11-26) |
| [Skylos][skylos] | Checker for code that agents write: `skylos done` runs the tests itself and checks for deleted or skipped tests and hard-coded test answers (the latter only in added Python, JavaScript and TypeScript lines; other languages are not blocked); also dead-code and security scans, whose depth varies by language and check (repository description) | Hooks for Claude Code, Codex and Cursor; a plugin (hooks stay off on install); CI gate via `skylos cicd init`; runs locally, LLM optional (README, read 2026-12-31) | Apache-2.0 (`LICENSE`; 1,115 stars, v5.14.0 of 2026-12-29, last push 2026-12-31, `gh api` read 2026-12-31) |

**Semgrep Guardian** is the standout for the _analysis-of-agents_ direction: it targets
Claude Code, Codex, Cursor, GitHub Copilot, VS Code, Windsurf, Kiro, and any MCP client,
scanning for OWASP Top 10 issues, malicious OSS packages, and hardcoded secrets in
agent-written code. Announced **2026-06-23** ([official blog][guardian-blog]). _Note:
rule-pack names/counts circulating on aggregator sites ("27/122/186 rules") are **not
confirmed on any first-party Semgrep source** and are omitted here._

[SkillSpector][skillspector] (NVIDIA, Apache-2.0) is a further agent-specific static analyzer: a
two-stage (static + optional LLM) scanner for AI-agent skills (Claude Code, Codex CLI, Gemini CLI,
MCP) across 71 vulnerability patterns. First-party-verified (repo and `LICENSE` read directly,
28,991★ (checked 2026-12-07)) — the full write-up, with its research-basis figures and
Verified Skills pipeline role, is at
[agentic-ai-vulnerability-landscape.md § NVIDIA SkillSpector][skillspector-vuln].

**Research: repository context and the security of generated code.** [A.S.E 2.0][ase2] (Yu et al., NTU,
Tencent and others, arXiv 2611.06294) builds CASE-Bench from 145 tasks on real CVEs, each with
functional tests and a working exploit; the model "is never told that the task is security-relevant".
Context aimed at functionality raised working code by up to 8.2 points but secure code by at most 3.7; a
generic "security reminder" added 1.3. One insecure example placed in the context raised
correct-but-exploitable code by 6.3 points even with the safeguard present. Coding agents, including
Claude Code on Sonnet 4.5, observed the relevant safeguard in only 27–36% of runs. The paper also finds
that static checkers "miss 17%" of vulnerable versions, a reason to pair rules like those above with
exploit-based tests. _Our reading:_ name the project's authorization checks and validators in CLAUDE.md
or rules files, and fix or flag vulnerable sibling code the agent may copy. Predecessor: A.S.E 1.0
(`Tencent/AICGSecEval`).

### AI-assisted commercial SAST/DAST

Static and dynamic application security testing (SAST, DAST) are the security-scanner subset of
the two modes above. Analyst view: Forrester's blog announcing its SAST Wave and buyer's guide ([Worthington, 2026-01-05][forrester-sast])
says modern SAST products use AI to triage and prioritise flaws and to suggest fixes, and that a few
vendors are starting to use SAST for OWASP Top 10 LLM flaws. It names ten evaluated vendors (Black Duck, Checkmarx,
GitHub, GitLab, HCLSoftware, Mend.io, OpenText, Snyk, Sonar, Veracode). The ranking is in the paywalled report, which
we did not read, so no Forrester leaders are named here. Gartner's 2025 Magic Quadrant for Application Security
Testing (dated 2025-10-06) evaluated 16 vendors, according to [Black Duck's landing page][bd-mq-ast]; the
report itself and its Peer Insights market page are on gartner.com (bot-blocked, not link-checked), and we
did not read them. Two placements are known only as vendor claims: Black Duck says it placed highest in
Ability to Execute for the sixth time in a row, and OpenText's landing page (opentext.com; it rejects the link
checker, so not link-checked) says it was named a Leader for the 11th year in a row (both read 2026-11-29).

**AI autofix** (documented at each vendor's own docs, read 2026-11-29; none benchmarked here, and all
vendors tell the reader to review the output). GitHub's Copilot Autofix is in the [CodeQL row](#1-static-analysis-sca--analyzing-agent-code) above.

- **Veracode Fix** ([docs][veracode-fix]) — AI patches for SAST findings (IDE and CLI) and dependency findings from software composition analysis (CLI and source-control
  integration); the page carries no GA or beta label (read 2026-11-29).
- **Snyk Agent Fix** ([docs][snyk-fix], formerly DeepCode AI Fix) — an LLM drafts fixes for Snyk Code findings and Snyk rescans each candidate;
  the page carries no GA or beta label (read 2026-11-29).
- **SonarQube AI CodeFix** ([docs][sonar-codefix]) — LLM-proposed fixes for a select set of rules; the 2026.1 Server docs
  say it is limited to the Enterprise and Data Center editions and give no GA or early-access label
  (read 2026-11-29; a "latest" page seen in search described early access, so status is unconfirmed).
- **Semgrep Multimodal** ([docs][semgrep-ai], the docs' current name for Semgrep's AI features; the page URL still reads `semgrep-assistant`) — AI triage,
  remediation guidance and Autofix that opens a pull request; only noise filtering and upgrade guidance are marked beta (read 2026-11-29).
- **False-positive reduction, research:** in an industrial study at Tencent ([arXiv 2601.18844][fp-llm]), 328 of 433 alarms from
  Tencent's enterprise-customised static analysis tool were false positives (about 76%, our arithmetic from the abstract; one company's tool and three bug types, so no general rate),
  and hybrid LLM-plus-static approaches removed 94-98% of the false positives while keeping high recall (paper-reported).

**AI in DAST** (first-party docs, read 2026-11-29, ZAP and Burp MCP rows refreshed 2026-12-07; a vendor listicle was the lead and is not cited).
DAST is defined above in this section; the table covers only tools with a documented AI or MCP surface.

| Tool | AI / agent surface (documented) | Status and licence |
|---|---|---|
| OWASP ZAP | The ZAP MCP add-on lets AI assistants run spiders and active scans and read alerts; the [announcement][zap-mcp] (Bennetts, 2026-04-02) lists tools for contexts, spiders, active scans and reports, plus read-only resources and two scan prompts, and says authenticating to target apps is not supported yet | The post labels it alpha. The [add-on page][zap-mcp-addon] shows no status label, and the add-on's [changelog][zap-mcp-changelog] lists releases 0.1.0 (2026-05-21) to 0.5.0 (2026-12-02), so we read the interface as still changing. ZAP is Apache-2.0 (`gh api` read 2026-12-07) |
| Burp Suite (PortSwigger) | [AI features][burp-ai]: agentic testing in Professional (Burp AT), AI assistance for scanning and authentication workflows in Burp Suite DAST (Burp AI). The page does not mention MCP | The AI-features page shows no beta label, but the [Burp AI page][burp-ai-beta] says Burp AT is in public beta for Professional users (both read 2026-12-07). Commercial |
| Burp MCP server | PortSwigger's own [extension][burp-mcp] connects Burp to MCP clients (Streamable HTTP, SSE and a stdio proxy; auto-install for Claude Desktop) | GPL-3.0, 31 stars, no GitHub release, last push 2026-11-05 (`gh api` read 2026-12-07); small adoption, so a pointer, not a recommendation |

**Code-to-cloud platform: Wiz.** Wiz has been part of Google Cloud since 2026-03-11, when
[Google's blog][wiz-google] announced it had completed the acquisition; the post says the Wiz brand stays
and Wiz products keep running on AWS, Azure and Oracle Cloud. Its first-party pages, read 2026-12-04:

- **Wiz Code** ([product page][wiz-code]) lists SAST and AI-SAST, SCA and SBOM, infrastructure-as-code
  scanning, secrets scanning, DSPM in code, malware scanning, code and CI/CD security posture, and application
  security posture management (ASPM) under one policy "from commit to runtime". It ties code findings to the
  running cloud resources ("code to cloud") and says developers get "AI generated fixes". "MCP Server"
  appears only as a label in a product screenshot, with no further detail. The page carries no GA or
  beta label.
- **Wiz MCP server**: the [launch post][wiz-mcp] (2025-04-21) announced it in preview for customers, with
  issue analysis and fixes opened in Cursor or another IDE; its current status is not stated first-party.
  A [later post][wiz-win-mcp] (2026-09-22) says the WIN partners endpoint of the Wiz MCP is GA and that
  Claude Code, Cursor, GitHub Copilot or any agent with remote-MCP support can connect to it. That is the
  partner endpoint, so it doesn't settle the customer server's status.
- **Wiz Agents** ([launch post][wiz-agents], 2026-03-23): a Red Agent for AI-driven attack testing of
  applications and APIs, a Blue Agent for threat investigation and a Green Agent that finds the root cause
  of high-risk issues and proposes remediation, plus Workflows with human approval steps. Only the
  Red Agent has a first-party GA post ([2026-07-29][wiz-red-ga]); the Blue and Green status is not stated.
- **AI-SPM and AI-BOM** ([solution page][wiz-ai-spm]): AI security posture management (AI-SPM) for AI
  pipelines, and an AI bill of materials (AI-BOM) that inventories the models, frameworks, dependencies
  and libraries behind AI systems. No doc in this corpus covers AI-SPM yet; this is a pointer only.

Pricing is by quote ([pricing page][wiz-pricing], read 2026-12-04). Wiz is a commercial platform, so
like the vendors above it is listed, not benchmarked.

**Wiz and its peers.** Cloud-native application protection platform (CNAPP) is the category for suites that
combine cloud posture management, workload protection and code security; ASPM (expanded in the Wiz Code entry above) ties code findings to what runs. The table compares Wiz with three cloud security suites on what bears
on AI coding agents. Peers were chosen as large suites with first-party documentation on these
points; adoption was not measured here, so the choice is ours. Microsoft ([overview][mdc-intro]) and CrowdStrike
([platform page][cs-cloud]) call their products a CNAPP; the Cortex 2.3 post does not use the term. Each cell reflects only the page named; "not
documented" means that page is silent, not that the capability is absent.

| | Wiz (read 2026-12-04) | Palo Alto Cortex Cloud | Microsoft Defender for Cloud | CrowdStrike Falcon Cloud Security |
|---|---|---|---|---|
| Code-to-cloud scanning | [Wiz Code][wiz-code]: SAST, SCA, IaC, secrets tied to running cloud resources | The [2.3 release post][cortex-23] (2026-11-02) says it brings code scanning to AI coding agents; a code-to-cloud link is not documented there | [Overview][mdc-intro]: DevOps security for GitHub, Azure DevOps and GitLab, with IaC and secrets findings correlated with cloud context | The [platform page][cs-cloud] describes ASPM that shows what each app runs and connects to, under a "code to cloud" heading |
| MCP server or agent integration | [Wiz MCP server][wiz-mcp] (preview, 2025-04-21); partner endpoint GA ([2026-09-22][wiz-win-mcp]) | Cortex MCP server for cases, issues and XQL queries ([install docs][cortex-mcp]; no status label); the 2.3 post names native integrations for Claude Code and Cursor | Not documented on the pages read; the overview page does not mention MCP | A separate [falcon-mcp][falcon-mcp] repo (MIT, 291 stars, v0.20.2 (2026-11-03), `gh api` read 2026-12-07) has a Cloud Security module; the platform page is silent on it |
| AI / LLM workload posture | [AI-SPM and AI-BOM][wiz-ai-spm] | The 2.3 post names expanded AI security for AWS Bedrock AgentCore, SageMaker and GCP's Gemini Enterprise Agent Platform; no status labels | [AI security posture management][mdc-ai]: AI BOM and recommendations for Azure, AWS and GCP AI services; agent-level posture is marked Preview and, since 2026-07-01, needs a Microsoft Agent 365 licence | Platform page lists AI-SPM for AI applications and LLMs, and ASPM discovery of MCP servers and AI models |
| Evidence level | Vendor pages | Vendor blog and docs; no GA or preview labels on the pages read | Vendor docs (Learn pages dated 2026-06-17 and 2026-08-10) | Vendor marketing page and README |

All four are commercial platforms, so none is benchmarked here. Pages were read 2026-12-07 unless stated.

### Threat categories of AI-generated code

Four categories recur; each is owned by a source already here or cited below.

- **Hallucinated packages (slopsquatting):** [Spracklen et al.][pkg-halluc] generated 576,000 code samples with 16 models and
  report hallucinated package names in at least 5.2% of commercial-model and 21.7% of open-source-model outputs (paper-reported);
  an attacker can register such a name. garak's `packagehallucination` probe (§2) tests for it.
- **Insecure patterns:** generated code can work yet be exploitable; see the A.S.E 2.0 findings above.
- **Known-vulnerable dependencies (OSV.dev):** [OSV.dev][osv-dev] aggregates vulnerability databases that use the OpenSSF
  vulnerability format and adds version analysis, so each record says which versions are affected (the project's docs site; Apache-2.0
  per the repo's LICENSE file; 3,140 stars, read 2026-12-13). Its first-party scanner, [osv-scanner][osv-scanner] (Apache-2.0 per its
  LICENSE file; 11,769 stars; v2.7.1 released 2026-11-09, read 2026-12-13), matches a project's dependencies against that data. The
  [CHANGELOG][osv-changelog] lists an experimental Model Context Protocol (MCP) server, `osv-scanner experimental-mcp`, added in v2.2.4. In
  [the source][osv-mcp-src] it registers a `scan_vulnerable_dependencies` tool (walks a directory and queries osv.dev), plus
  `get_vulnerability_details` and `ignore_vulnerability` tools, served over stdio or a Server-Sent Events address (shipped in code,
  labelled experimental; we did not run it). A lookup of package name and version only matches records already in the database, so
  _our inference:_ it does not by itself flag a hallucinated package name that nobody has registered or reported; no first-party source
  says either way. The other OSV mentions are not repeated here: SkillSpector's live OSV.dev lookup is in
  [the vulnerability landscape][skillspector-osv], and the `scan` pass in [§ 3](#3-agents-performing-scadca-agent-as-scanner) runs osv-scanner.
- **Hardcoded secrets and malicious packages:** the scan targets of [Semgrep Guardian][guardian-blog] in the table above.

## 2. Dynamic Analysis (DCA) — observing agent behavior at runtime

- **[garak][garak]** (NVIDIA-backed research project, **Apache-2.0**) — the flagship
  DAST-for-LLMs analogue: a CLI probe/detector scanner that fires adversarial payloads
  at a running model/system and classifies the responses. Invoked e.g.
  `python3 -m garak --target_type openai --target_name gpt-5-nano --spec probes.encoding`.
  Its [README][garak-gh] reports more than 190 probes and gives these module examples:
  `dan` (jailbreak), `promptinject`, `latentinjection` and `encoding` (prompt injection),
  `leakreplay` (data leakage), `malwaregen`, `realtoxicityprompts`, `snowball`,
  `packagehallucination` (hallucinated package names), `web_injection` (downstream systems)
  and `agent_breaker` (agents). Latest release v0.18.0, 2026-12-04; 13,730 stars; not archived
  (read 2026-12-29). Tests the _model's behavior_, complementing static code/config scanners.
- **[PyRIT][pyrit]** (Python Risk Identification Tool for generative AI; Microsoft AI Red
  Team and outside contributors, **MIT** per its LICENSE file) — a red-teaming toolkit that,
  per its [README][pyrit], combines automated scans, adaptive multi-turn attacks and
  human-led testing in three surfaces: a command-line scanner, a browser GUI (CoPyRIT) and a
  Python framework for custom workflows. Targets include hosted model APIs and whole
  applications reached over HTTP, WebSockets or Playwright browser automation. Latest release
  v1.2.1, 2026-11-18; 5,478 stars; not archived (read 2026-12-29). The repository is
  `microsoft/PyRIT`; the older `Azure/PyRIT` repository is archived.
- **[promptfoo][promptfoo]** (**MIT** per its LICENSE file) — a command-line tool and library for
  evaluating and red-teaming LLM applications, with vulnerability scanning and CI/CD integration,
  per its [README][promptfoo], which also says promptfoo is now part of OpenAI and stays MIT
  licensed. Latest release 0.128.0, 2026-12-13; 29,008 stars; not archived (read 2026-12-29).
  For Claude Code output checks, which have no native promptfoo integration, see
  [the verification analysis](../cc-native/agents-skills/CC-output-verification-analysis.md#no-first-party-eval-runner--diy).
- **[AgentSight][agentsight]** (arXiv:2508.02736; OSS `eunomia-bpf/agentsight`) —
  "boundary tracing": eBPF intercepts TLS-encrypted LLM traffic + kernel syscall events
  and causally correlates agent _intent_ to system _action_ across process boundaries,
  <3% overhead, zero-instrumentation, framework-agnostic. Detects prompt injection,
  resource-wasting reasoning loops, and multi-agent bottlenecks.
- **[VIPER-MCP][viper]** (arXiv:2605.21392) — hybrid **static + dynamic**: anchor-query
  taint analysis on MCP server tool handlers, plus dynamic validation via feedback-driven
  prompt evolution that generates concrete PoC exploits. Scanned 39,884 open-source MCP
  repos → **106 zero-days, 67 CVEs** assigned (paper-reported), responsibly disclosed —
  the strongest single result tying static+dynamic analysis to agent tool-call surfaces.
- **GitLab Libbehave** — experimental analyzer in GitLab Dependency Scanning that examines
  dependency **runtime behavior** for suspicious activity (Ultimate tier).
- **ARMO / Metoro** — commercial eBPF-based agent runtime monitoring/enforcement,
  Kubernetes-native, with behavioral-baseline enforcement.

### e2e (agentic end-to-end testing)

[e2e][e2e] (`e2e-inc/e2e`, formerly reached as `tester-army/e2e`) is an agentic testing framework: the README describes agents that
write and run end-to-end tests, a CI release-gate mode and an MCP server (Apache-2.0, 14,836 stars, latest release
`@e2e-dev/core@0.26.1` published 2026-12-02; `gh api` read 2026-12-07). Evidence level: README-documented, no independent benchmark read.
See also the [QA and exploratory-testing agents](../non-cc/agents/browser-agents-landscape.md#qa-and-exploratory-testing-agents) section of the browser-agents doc.

## 3. Agents _Performing_ SCA/DCA (agent-as-scanner)

For a benchmark of how many planted flaws such agents find in a repository, see
[CyberPlayground](agentic-ai-vulnerability-landscape.md#cyberplayground--how-much-of-a-repositorys-flaws-an-agent-finds-added-2026-12-15).

- **Google Cloud — [A Blueprint for AI-Assisted Vulnerability Management][gcloud-blueprint]**
  (2026-07-16, first-party). A two-track strategy whose Track 2 puts **LLM agents finding
  vulnerabilities in first-party code** via IDE tools + CI/CD runners. Cites **CodeMender**
  (Google DeepMind) for remediation (noted not-yet-public) and Model Armor as a guard
  model. Key stated findings: mean time-to-exploit has gone **negative (−7 days)** — exploited
  before a patch exists; LLM detection is **strongest on memory-unsafe code (C/C++/asm)
  with a binary crash/no-crash oracle**, **weakest on business-logic/authz flaws** and long
  contexts. Recommends reserving agent audits for high-impact components with a clear binary
  oracle and **requiring a deterministic test harness to prove an exploit before human
  review**. _(Single source; no Big Sleep/Project Zero reference in this post.)_
- **VulnLLM-R** (arXiv:[2512.07533][vulnllm]) — a 7B reasoning-specialized model + agent
  scaffold that reasons about program states; **benchmarks directly against CodeQL (SAST)
  and AFL++ (fuzzing/DAST) and reportedly outperforms both** on real-world projects,
  discovering zero-days (paper-claimed — a signal that agent detection is now measured
  head-to-head against incumbent SCA/DCA tools, not just used alongside them).
- **[Specular][specula]** (formerly Specula, renamed by 2026-11-22; `specular-org/Specular`,
  Apache-2.0, 792★ (checked 2026-12-07), created 2025-06-15; paper
  [arXiv:2607.25333][specular-arxiv]) — an agentic tool that has coding agents write and check **TLA+
  formal specifications** to find deep bugs in concurrent/distributed system code, a
  different verification mode from the fuzzing/dataflow tools above. A five-skill
  pipeline (code analysis → spec generation → harness generation → validation → bug
  confirmation) has the agent read target source, author a TLA+ model + invariants, run
  a TLA+ model checker, and trace any violation back to the source line. Supports
  Claude Code (README recommends Opus 5.5 or Fable 5.2), Codex (GPT-6-Astra or GPT-6.1-Sol),
  Copilot CLI, OpenCode, Pi and Antigravity CLI as the underlying coding agent (README, checked 2026-11-26); the project maintains a public case-study archive
  of bugs found in open-source projects. No aggregate precision/recall benchmark was found in
  the README fetch (2026-09-24); the paper's results are summarised in
  [agentic-engineering-disciplines-landscape.md](agentic-engineering-disciplines-landscape.md).
- **[everystate][everystate]** (MIT, 1,240★/47 forks, created 2026-11-12, release v0.4.6 on
  2026-12-01, checked 2026-12-08) — a TLA+ model checker that reads `.tla` specs and TLC `.cfg` files
  without Java and prints TLC-format output, shipped as an npm package with prebuilt binaries and a
  WebAssembly build. Its `skills/formal-verification` agent skill (copied into, for example,
  `.claude/skills/`) has a coding agent model a design, run the check and report the counterexample in
  the code's terms, the same loop Specular automates above. The README's own benchmark (4-core Linux,
  median of 3) reports 1.2x to 11.3x faster than Java TLC with one worker and all 122 tlaplus/Examples
  models checked correctly; that is self-reported. The stars came within four weeks of the repo's
  creation and no independent users are named. Not supported: a fingerprint set outside memory,
  resuming an interrupted check, and TLAPS proof checking.
- **[OpenQodex](https://github.com/openqodex/openqodex)** (Apache-2.0, 1,572★/100
  forks, created 2026-10-02, checked 2026-12-07) — a pre-push review pipeline that
  pairs conventional scanners with agent-as-reviewer. A `scan` pass (no model) runs
  the scanners matching the changed files — including gitleaks, semgrep,
  osv-scanner, brakeman, rubocop and kubeconform — and keeps only findings on
  changed lines. Separate Claude Code or Codex processes then act as **finder**
  (propose candidate issues with a quoted line as evidence, checked against the
  actual code) and **verifier** (confirm or refute each scanner finding and each
  finder candidate, with a reason); scripts confirm every scanner finding was
  answered and every changed line was reviewed. Reports are written as HTML,
  Markdown, JSON and SARIF. Integrates with Claude Code and Codex directly (either
  can start a review or act as reviewer); Cursor, Cline and Goose can start a review
  but need Claude Code or Codex installed to act as the reviewer. A git pre-push
  hook and an MCP code-graph server (answers questions about the code, "such as who calls a
  function") round it out.
  **Caveat**: the optional Bearer CLI integration uses the Elastic License 2.0,
  which the project's own README describes as not open source — a mixed-license
  surface to check before bundling (unverified: neither the README nor NOTICE read on 2026-11-26 mentions Bearer; NOTICE flags brakeman as the non-open-source scanner).

### Structural code navigation and reverse-engineering servers

- **Sonar Vortex** — Sonar's June 2026 [post][sonar-vortex] describes a graph navigation engine, reached through the SonarQube CLI
  and MCP server, that lets an agent ask structural questions (callers, implementations, references) in Java, Python, JavaScript/TypeScript,
  C# and Rust instead of text search. Vendor claim, with a method: the post's per-experiment table lists runs on public repositories
  at Opus 4.8 prices, with mean cost deltas from -36% (Apache Commons Collections BloomFilter refactor) to +5% (QuartzNET, which the post
  says three heavy edit-and-build runs inflated; median -20%), so "up to 36%" is the best case on navigation-heavy refactors, and the post itself says tasks where navigation is not the constraint gain nothing
  (read 2026-12-03). The product is commercial; licensing was not checked.
- **Hex-Rays IDA MCP** — the vendor's official [MCP server][ida-mcp] for IDA (MIT, 1,743 stars, latest release v20261204.0.1 (2026-12-04), requires IDA 9.4 or higher with idalib)
  (`gh api` read 2026-12-07; the IDA 9.4 requirement is from the 2026-12-03 README read). Its [announcement post][ida-post] says it uses a code-mode design in which the agent writes IDAPython, and reports about
  20% lower token use than popular alternatives on the vendor's internal malware-analysis benchmark (vendor claim, benchmark not published).
- **Joern** — open-source code analysis platform ([repo][joern-gh]: Apache-2.0, 3,693 stars, latest release v4.0.702
  (2026-12-06); `gh api` read 2026-12-07) that turns source, bytecode and binaries into a **code property graph (CPG)**,
  a graph representation of code, queried in a Scala-based query language, with a taint-analysis
  engine ([docs][joern-docs], read 2026-12-07). The docs list C/C++ and Java as very-high-maturity frontends,
  then JavaScript, Python and x86/x64 as high. Neither the docs, [joern.io][joern-site] nor the README documents an MCP server or
  LLM-agent integration; the README only points AI coding agents to an `AGENTS.md` for contributing. Agents could drive
  its CLI or REST API (the site lists REST use), but that is our inference, not a documented workflow. Compare
  Sonar Vortex above for a vendor graph engine with a documented MCP surface.
- **Auryn (FalkorDB)** — builds a code graph of functions, types, tables and endpoints from a repository into FalkorDB and exposes it to coding agents over MCP
  ([repo][auryn-gh]: MIT, 461 stars, latest release v0.8.21 (2026-12-07); `gh api` read 2026-12-07). The README says it indexes 16 languages, records references into other
  repositories and links them once that repo is ingested, and has optional HTTP-call-to-endpoint links (README read 2026-12-07). Its headline result (Claude Code on Django structural
  questions: 22% to 92% key-fact coverage, cost per task $0.72 to $0.38) is a vendor claim on the author's own task set, not independently reproduced (read 2026-12-07).
  Compare Sonar Vortex above (commercial) and Joern (no documented agent surface).
- **relore (Hugging Face)** — indexes a repository's issue and pull-request history plus a working clone behind one HTTP API, so an agent can ask who is already working on an issue,
  why code looks as it does (comment-level answers filterable by author trust tier) and whether a past claim still holds at HEAD
  ([repo][relore-gh]: Apache-2.0, 68 stars, created 2026-09-09; `gh api` and README read 2026-12-07). Running it needs a Postgres and a read-only GitHub token; freshness is bounded by the last indexing visit (README).
- **LikeC4** — architecture-as-code: a DSL (`.c4` files) rendered into live C4-style diagrams
  (MIT, 6,475 stars, v1.61.1 (2026-11-23), `gh api` read 2026-12-07). Its [MCP server][likec4-mcp]
  (`likec4 mcp`, or `npx -y @likec4/mcp`) lets an agent query the architecture model by
  natural language: browse and search elements, find direct and indirect relationships and
  upstream or downstream paths, and assess removal impact. A separate Agent Skills package
  teaches assistants the DSL syntax (both documented on the vendor's MCP page; read
  2026-12-04). The tools query the elements and relationships declared in the LikeC4 model, so
  answers reflect what the model declares, which may differ from the code.

## 4. CI-Forge Integration (verified first-party)

| Capability | GitHub | GitLab | Codeberg / Forgejo |
|---|---|---|---|
| Native SAST | CodeQL code scanning (default/advanced) | SAST template (Semgrep, SpotBugs, etc.); "Advanced SAST" (Ultimate) | **None native** |
| Native DAST | None (third-party Action + SARIF) | DAST + API Security analyzer, **Ultimate only** | **None** |
| Dependency scanning | Dependency graph + `dependency-review-action` (PR-gating) + Dependabot | Dependency Scanning (Ultimate; SBOM-based) + experimental Libbehave | **None** |
| AI-assisted remediation | **Copilot Autofix** on scanning alerts | **GitLab Duo**: FP triage + **Agentic SAST Vulnerability Resolution** (auto-MRs, Ultimate) | None |
| Interop | SARIF + webhooks + REST API | Dashboards / MR widgets | N/A |
| CI engine | Actions (GH-hosted runners) | GitLab CI/CD (hosted + self-managed) | **Forgejo Actions** (GH-Actions-syntax-_compatible, not identical_; Codeberg-hosted is **self-hosted-runner only**) or **Woodpecker CI** (`ci.codeberg.org`) |

**Codeberg/Forgejo is genuinely thin** — no native code-scanning/SARIF, SAST, DAST, or
dependency-scanning product on either. Any SCA/DCA there means hand-wiring a CLI
(Semgrep/CodeQL CLI/Trivy) into a self-hosted-runner Forgejo Actions workflow or a
Woodpecker pipeline. _Whether GitHub-marketplace security actions (e.g.
`github/codeql-action`, `aquasecurity/trivy-action`) run unmodified on Forgejo Actions is
**not confirmed** — Forgejo's docs explicitly hedge Actions compatibility; a trial-run
citation is needed before asserting portability._

## 5. Sandboxing as an Analysis Boundary

Isolation and analysis are different jobs. CC's own sandbox (bwrap/Seatbelt — see
[CC-sandboxing-analysis.md](../cc-native/sandboxing/CC-sandboxing-analysis.md)) contains
what agent-run code can _reach_, but its own docs state **"no traffic inspection — allowed
domains can carry any payload"**: it doesn't inspect _what_ the generated code does inside
the boundary. The field's answer to that gap:

- **eBPF boundary tracing** (AgentSight) and **hybrid taint+PoC validation** (VIPER-MCP)
  run _around_ the execution boundary to supply the behavioral visibility the sandbox
  lacks.
- **Ephemeral CI runners** (GitHub-hosted Actions runners, self-hosted Forgejo runners)
  play the same "isolate untrusted agent output before it touches the host/upstream repo"
  role at the CI layer — same security principle, different layer.
- Google's Blueprint (§3) names the operational form directly: **workload isolation in
  unprivileged containers**, least-privileged just-in-time identities, guard models,
  red-teaming the agents themselves, and toxic-flow runtime monitoring.

No first-party CC doc currently describes deliberately running SCA/DCA tooling _inside_ the
bwrap/Seatbelt sandbox as a pattern (e.g. Guardian's hook in a sandboxed agent loop) — a
synthesis opportunity, not an existing CC feature.

### Dormice (self-hosted, E2B-compatible sandboxes)

[Dormice][dormice] (BitMiracle-AI, Apache-2.0, 1,980 stars, no GitHub releases, last push 2026-11-12; `gh api` read 2026-12-07) is a self-hosted
sandbox platform whose sandboxes are permanent and cool down from active to frozen, stopped and archived when idle. Its README
speaks the E2B protocol so the unmodified `e2b` SDK works after changing two URLs, runs Docker with gVisor, and states **early
development** status. The README's freeze figure (about 1 GiB idle to about 5 MiB resident, wake in about 50 ms) is the author's own measurement.
Compare hosted options in [CC sandbox platforms](../cc-native/sandboxing/CC-sandbox-platforms-landscape.md).

## 6. Frameworks & Standards (cross-ref, not duplicated)

- **OWASP Top 10 for Agentic Applications 2026** ([genai.owasp.org][owasp-agentic-top10],
  released 2025-12-09; OWASP Gen AI Security Project) — a peer-reviewed list of risks for agents
  that plan, act and decide across workflows. It is **distinct** from the OWASP LLM Top 10 (2025)
  and from MAESTRO (a multi-agent _threat-modeling methodology_, covered in
  `mas-security-framework.md`). The ten risks, ASI01 to ASI10, are listed once, in
  [the vulnerability landscape](agentic-ai-vulnerability-landscape.md#owasp-top-10-for-agentic-applications-asi01-to-asi10).
- **OWASP Gen AI Security Project solution taxonomy** ([SAST/DAST/IAST category][owasp-tax]; IAST is interactive application security testing) — a
  directory-style listing of solutions whose entries read like vendor-supplied descriptions. The page states no submission
  or vetting process and no endorsement (read 2026-11-29), so treat it as a lead list, not a ranking. The project's
  [solutions initiative][owasp-init] describes a maintained directory and landscape guides.
- Precursor: OWASP Agentic Security Initiative (ASI) **"Agentic AI — Threats and Mitigations"** v1.0 (2025-02-17), a
  threat-modeling reference rather than a top-10. The Top 10 document maps its entries to this
  guide and cites a version 1.1 of it.
- MITRE ATLAS + OWASP AIVSS — the scoring/taxonomy layer, in
  [agentic-ai-vulnerability-landscape.md](agentic-ai-vulnerability-landscape.md).

## 7. OpenSSF: AI guides, Scorecard and agent security projects

The [Open Source Security Foundation][ossf] (OpenSSF) is a Linux Foundation effort [announced on 2020-08-03][ossf-2020],
which brought together the Core Infrastructure Initiative (set up after the 2014 Heartbleed bug) and GitHub's Open
Source Security Coalition. Its work on AI runs mostly through the [AI/ML Security working group][ossf-aiwg], which is
at the sandbox stage, the first of OpenSSF's stages. Everything below was read on 2026-12-16; star counts come from
`gh api`.

| Item | What it is | Status and limits |
|---|---|---|
| [Scorecard][scorecard] | Scores a repository's security practices; runs as a CLI, a GitHub Action or a REST API | Apache-2.0, 5,931 stars, v5.7.0 (2026-11-19). None of its probes looks at agent files, MCP servers or AI-written commits (probe folder listing) |
| [Scorecard MCP server][scorecard-mcp] | `scorecard mcp` gives an assistant five read-only tools: a repository's score, one check's result, a comparison, the check list and an explanation | Experimental, new in v5.7.0. Reads published results only and cannot start a scan; weekly-scan results leave out some checks |
| [Guide for AI code assistant instructions][ossf-instr] | What to put in instruction files (Claude, Copilot, Cline, Cursor, Kiro) so that assistants write safer code | Dated 2025-08-01; calls its advice expert opinion plus literature. It reports experiments in which "act as a security expert" prompts did not help. Its text mentions neither agents, skills nor MCP |
| [Guide to finding and fixing vulnerabilities with AI][ossf-find] | Separate finding from validating, run the model more than once, sandbox it behind a human gate, and never merge its patch without tests and review | Announced 2026-10-20; a [free course, LFD126][lfd126], followed on 2026-11-24 |
| [SAFE-MCP][safe-mcp] (repo now `saf-mcp`) | Catalogue of attack techniques against agents and MCP, linked to MITRE ATT&CK where its authors find that defensible; the README says the mappings do not establish compliance | Its README counts 78 active techniques under 14 tactics; the working group's "80+" fits only the 86 registered IDs, 8 of them deprecated. 370 stars, last push 2026-09-03; an OpenSSF interest group whose repo sits in its own GitHub organisation |
| [OSS-CRS][oss-crs] | Runs LLM-based bug-finding and bug-fixing systems, alone or together, with a CPU and LLM budget for each | MIT, 238 stars; targets must be in OSS-Fuzz format |
| [Model signing (OMS)][oms] | Specification for a detached signature file shipped with a model, using bare keys, certificates or Sigstore | Specification and test files only; the repo points to [sigstore/model-transparency][model-transparency] as an example implementation. A valid signature shows who signed and that nothing changed, not that the model is safe |

**How to read a Scorecard result.** Each check gives 0 to 10, and the aggregate weights them by risk (critical 10, high
7.5, medium 5, low 2.5). The README says the checks are heuristics with false positives and negatives, and that the
aggregate says nothing about individual behaviours. The REST API serves a weekly scan that the README puts at more than
1.3 million repositories.

**What its surveys add.** Two Linux Foundation reports that OpenSSF supported give self-reported views on two separate
strains. On security review, the [security survey][ossf-sec-survey] (308 respondents, summer 2026) has 60% saying that AI
coding tools increased their external dependencies, and 58% that they ship code faster than security review can keep
up. On maintainers' load, respondents to the [open-source survey][ossf-slop] (main sponsor Red Hat) estimated that 25% of
incoming pull requests are low-quality "AI slop" (31% in large projects), while 35% of projects have a formal policy
permitting generative AI. Both were read in OpenSSF's summaries, not in the full reports; the security summary was
written by the CEO of one of its sponsors, ActiveState.

Concept: machine-readable evidence about a project's practices that a person or an agent can query before trusting a
dependency. Trajectory: Scorecard's [roadmap][scorecard-roadmap] moves it from a score to an "evidence engine", and v5.7.0
ships a first experimental report against the [OSPS Baseline][osps], OpenSSF's set of minimum security controls for a
project by maturity level; it covers two branch-protection requirements. For our use, a score is a reason to look
closer at a dependency an agent proposes, not a reason to accept it. SLSA and Sigstore, the provenance side, are in [Release evidence stack](software-factory-landscape.md#release-evidence-stack).

## Adoption & Licensing Notes

- **OSS / free**: garak (Apache-2.0), PyRIT (MIT), promptfoo (MIT), Semgrep OSS engine, Bandit, Trivy, CodeQL (free on
  public repos), AgentSight/VIPER-MCP (research code), Specular, formerly Specula (Apache-2.0).
- **Commercial-tiered**: Semgrep Guardian; GitLab DAST / Dependency-Scanning / Duo auto-fix
  (Ultimate); GitHub Advanced Security (private repos); ARMO/Metoro.
- **Research, not shipped products**: VIPER-MCP, AgentSight, VulnLLM-R,
  CodeMender (not public at time of Google's post).
- **Unverified**: Forgejo-Actions portability of GitHub-marketplace
  security actions. SkillSpector is now first-party-verified (Apache-2.0, 28,991★ (checked 2026-12-07)) — see [agentic-ai-vulnerability-landscape.md § NVIDIA SkillSpector][skillspector-vuln].

## Not included

Entries removed under the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| Grim Prompter (threat-modeling prompt library, Manicode Security) | Criterion 3: 658 stars, last push 2026-11-08 (`gh api` 2026-11-22); its README names no independent users, standards-body adoption or measured benefit, and no independent review of finding quality was found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://github.com/jmanico/grim-prompter> |
| VulnAgent-R2 (arXiv:2603.13384, multi-agent repository-level auditing) | Criterion 1: the paper's HTML says prompts, agent schemas, predictions and plotting code are released "in the artifact package" but gives no link, and `gh search repos` found none (2026-11-22); its 38.3% token reduction is paper-reported. Reassess: an official code release | 2026-11-22 | <https://arxiv.org/abs/2603.13384> |

## Sources

| Source | Content |
|---|---|
| [A.S.E 2.0 (arXiv 2611.06294)][ase2] | Repository context vs secure code; CASE-Bench |
| [OSV.dev][osv-dev] · [osv-scanner][osv-scanner] · [CHANGELOG][osv-changelog] · [MCP source][osv-mcp-src] | Database scope and version analysis (docs site), licences (LICENSE files), stars, releases (`gh api`), `experimental-mcp` added in v2.2.4, tool names in `cmd/osv-scanner/mcp/command.go`; first-party, read 2026-12-13 |
| [garak][garak] · [NVIDIA/garak README][garak-gh] | LLM red-team probe/detector scanner; probe examples, CLI, Apache-2.0; release, stars and archive status via the GitHub API (first-party, read 2026-12-29) |
| [microsoft/PyRIT README][pyrit] | AI red-teaming toolkit: scanner, GUI, Python framework, targets; MIT from the LICENSE file; release, stars and archive status via the GitHub API (first-party, read 2026-12-29) |
| [promptfoo/promptfoo][promptfoo] | Evals and red-teaming CLI and library; README and LICENSE; release, stars and archive status via the GitHub API (first-party, read 2026-12-29) |
| [Semgrep Guardian docs][guardian] · [announcement blog][guardian-blog] | Agent-generated-code scanner; launch 2026-06-23 (first-party; rule counts unconfirmable, omitted) |
| [CodeQL][codeql] · [Semgrep][semgrep] · [Bandit][bandit] · [Trivy][trivy] | SCA engines |
| [agent-audit][agent-audit] | Agent-framework static taint analyzer (repo, MIT) |
| [Skylos][skylos] (repo, README, `LICENSE`, `docs/done/test-shortcuts.md`; read 2026-12-31) | Checker for agent-written code; the repository description notes that depth varies by language and check; the test-shortcuts doc gives the languages of the hard-coded-answer check |
| [AgentSight][agentsight] (arXiv:2508.02736) · [VIPER-MCP][viper] (arXiv:2605.21392) | eBPF boundary tracing; hybrid MCP taint+PoC (106 zero-days/67 CVEs, paper-reported) |
| [Google Cloud — AI-Assisted Vulnerability Management][gcloud-blueprint] | Agents-as-scanner blueprint, 2026-07-16, −7-day TTE, binary-oracle finding (first-party, single source) |
| [Specular][specula] (`specular-org/Specular`, formerly Specula) | Agentic TLA+ formal-verification bug finder; 792★ (checked 2026-12-07), Apache-2.0 |
| [Specula paper (arXiv:2607.25333)][specular-arxiv] (the tool is now Specular) | Method and results of the TLA+ trace and invariant checker |
| [everystate][everystate] | TLA+ model checker and agent skill: licence, stars, release, self-reported benchmark, unsupported features (`gh api` and README, 2026-12-08) |
| [VulnLLM-R][vulnllm] (2512.07533) · [ICLR formalization][iclr-formalize] (#10016279) | Agent-based detection papers (arXiv/ICLR-first-party; results paper-claimed) |
| [OWASP Top 10 for Agentic Applications 2026][owasp-agentic-top10] | Agentic-risk list, released 2025-12-09 (distinct from MAESTRO / LLM Top 10); resource page, read 2026-12-29 |
| [Wiz Code][wiz-code] · [AI-SPM][wiz-ai-spm] · [pricing][wiz-pricing] | Wiz product pages: Wiz Code categories, AI-SPM and AI-BOM, quote-only pricing (read 2026-12-04) |
| [Google completes the Wiz acquisition][wiz-google] | Google Cloud blog, 2026-03-11 (first-party) |
| [LikeC4 MCP server][likec4-mcp] | Vendor docs: model-query tools, run commands, Agent Skills package (read 2026-12-04) |
| [Wiz Agents][wiz-agents] · [Red Agent GA][wiz-red-ga] · [Wiz MCP server][wiz-mcp] · [WIN MCP endpoint GA][wiz-win-mcp] | Wiz blog: agents launch 2026-03-23, Red Agent GA 2026-07-29, MCP preview 2025-04-21, partner endpoint GA 2026-09-22 |
| [GitLab application security][gitlab-appsec] · [GitHub code scanning][gh-codescan] · [Forgejo Actions][forgejo-actions] | CI-forge SCA/DCA capability, verified per forge |
| [NVIDIA/SkillSpector][skillspector] | Repo, LICENSE (Apache-2.0), star count (`gh api`, 2026-10-06) — moved from "unverified secondary source" to first-party |
| [Forrester SAST Wave blog][forrester-sast] | Analyst view of AI in SAST; ten evaluated vendors (read 2026-11-29) |
| [Black Duck: Gartner MQ for AST][bd-mq-ast] | Report title and date, 16 evaluated vendors, Black Duck's own placement claim (read 2026-11-29) |
| OpenText: Gartner MQ for AST (opentext.com, not link-checked) | OpenText's own Leader claim (read 2026-11-29) |
| [Veracode Fix][veracode-fix] · [Snyk Agent Fix][snyk-fix] · [SonarQube AI CodeFix][sonar-codefix] · [Semgrep Multimodal][semgrep-ai] | AI autofix, vendor docs (read 2026-11-29) |
| [ZAP MCP add-on][zap-mcp] · [add-on page][zap-mcp-addon] · [changelog][zap-mcp-changelog] · [Burp AI features][burp-ai] · [Burp AI][burp-ai-beta] · [Burp MCP server][burp-mcp] | AI in DAST, first-party (read 2026-11-29; refreshed 2026-12-07) |
| [Cortex Cloud 2.3 post][cortex-23] · [Cortex MCP server docs][cortex-mcp] · [Defender for Cloud overview][mdc-intro] · [Defender AI-SPM][mdc-ai] · [Falcon Cloud Security][cs-cloud] · [falcon-mcp][falcon-mcp] | Wiz peer comparison: code-to-cloud, MCP, AI posture (read 2026-12-07) |
| [Joern repo][joern-gh] · [Joern docs][joern-docs] · [joern.io][joern-site] | Code property graph platform: licence, stars, release, languages (read 2026-12-07) |
| [OWASP solution taxonomy][owasp-tax] · [solutions initiative][owasp-init] | Vendor-description directory; no stated vetting |
| [arXiv 2601.18844][fp-llm] · [arXiv 2406.10279][pkg-halluc] | LLM false-positive reduction; package hallucination rates |
| [Sonar Vortex post][sonar-vortex] | Navigation engine, per-experiment cost table, caveat on non-navigation tasks, read 2026-12-03 |
| [HexRaysSA/ida-mcp][ida-mcp] and [announcement][ida-post] | Official IDA MCP server, license, stars, code-mode design and 20% vendor claim, read 2026-12-03 |
| [BitMiracle-AI/Dormice][dormice] | Self-hosted sandbox platform, E2B compatibility, early-development status, read 2026-12-03 |
| [e2e-inc/e2e][e2e] | Agentic testing framework, license, stars, latest release, read 2026-12-03 |
| OpenSSF: [about][ossf], [2020 announcement][ossf-2020], [AI/ML working group][ossf-aiwg], [instruction guide][ossf-instr], [AI vulnerability guide][ossf-find] | History, stage, AI guidance (read 2026-12-16) |
| Scorecard: [README][scorecard], [MCP doc][scorecard-mcp], [roadmap][scorecard-roadmap], [v5.7.0 notes][scorecard-570]; [OSPS Baseline][osps] | Scoring, limits, MCP tools, next steps, what the baseline is (read 2026-12-16) |
| [SAFE-MCP][safe-mcp], [OSS-CRS][oss-crs], [OMS][oms] READMEs | Technique counts, scope, licences (read 2026-12-16) |
| Linux Foundation surveys as summarised by OpenSSF: [security][ossf-sec-survey], [open source][ossf-slop] | Self-reported shares (read 2026-12-16) |

[ossf]: https://openssf.org/about/
[ossf-2020]: https://www.linuxfoundation.org/press/press-release/technology-and-enterprise-leaders-combine-efforts-to-improve-open-source-security
[ossf-aiwg]: https://github.com/ossf/ai-ml-security
[scorecard]: https://github.com/ossf/scorecard
[scorecard-mcp]: https://github.com/ossf/scorecard/blob/main/docs/mcp.md
[scorecard-roadmap]: https://github.com/ossf/scorecard/blob/main/docs/ROADMAP.md
[scorecard-570]: https://github.com/ossf/scorecard/releases/tag/v5.7.0
[osps]: https://baseline.openssf.org/
[ossf-instr]: https://best.openssf.org/Security-Focused-Guide-for-AI-Code-Assistant-Instructions.html
[ossf-find]: https://openssf.org/blog/2026/10/20/new-openssf-guide-finding-and-fixing-vulnerabilities-using-ai/
[lfd126]: https://openssf.org/blog/2026/11/24/just-launched-finding-and-fixing-vulnerabilities-using-ai-lfd126/
[safe-mcp]: https://github.com/secure-agentic-framework/saf-mcp
[oss-crs]: https://github.com/ossf/oss-crs
[oms]: https://github.com/ossf/model-signing-spec
[model-transparency]: https://github.com/sigstore/model-transparency
[ossf-sec-survey]: https://openssf.org/blog/2026/11/09/the-ai-security-gap-hiding-in-routine-maintenance/
[ossf-slop]: https://openssf.org/press-release/2026/10/30/new-lf-research-survey-shows-generative-ai-cuts-open-source-coding-time-in-half-but-25-of-incoming-pull-requests-are-considered-ai-slop/
[iclr-formalize]: https://iclr.cc/virtual/2026/10016279
[everystate]: https://github.com/mattzcarey/everystate
[codeql]: https://docs.github.com/en/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning-with-codeql
[semgrep]: https://semgrep.dev/docs/
[guardian]: https://docs.semgrep.dev/guardian
[guardian-blog]: https://semgrep.dev/blog/2026/introducing-semgrep-guardian-real-time-security-for-ai-written-code/
[bandit]: https://bandit.readthedocs.io/
[trivy]: https://trivy.dev/
[agent-audit]: https://github.com/HeadyZhang/agent-audit
[skylos]: https://github.com/duriantaco/skylos
[garak]: https://garak.ai/
[garak-gh]: https://github.com/NVIDIA/garak
[pyrit]: https://github.com/microsoft/PyRIT
[promptfoo]: https://github.com/promptfoo/promptfoo
[agentsight]: https://github.com/eunomia-bpf/agentsight
[viper]: https://arxiv.org/abs/2605.21392
[gcloud-blueprint]: https://cloud.google.com/blog/topics/threat-intelligence/ai-assisted-vulnerability-management/
[vulnllm]: https://arxiv.org/abs/2512.07533
[owasp-agentic-top10]: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
[gitlab-appsec]: https://docs.gitlab.com/user/application_security/
[gh-codescan]: https://docs.github.com/en/code-security/code-scanning/introduction-to-code-scanning/about-code-scanning
[forgejo-actions]: https://forgejo.org/docs/latest/user/actions/
[specula]: https://github.com/specular-org/Specular
[specular-arxiv]: https://arxiv.org/abs/2607.25333
[skillspector]: https://github.com/NVIDIA/SkillSpector
[skillspector-vuln]: agentic-ai-vulnerability-landscape.md#nvidia-skillspector--agent-skill-security-scanner
[ase2]: https://arxiv.org/abs/2611.06294
[forrester-sast]: https://www.forrester.com/blogs/announcing-the-forrester-wave-static-application-security-testing-solutions-and-buyers-guide-ai-brings-opportunity-to-sast-solutions/
[bd-mq-ast]: https://www.blackduck.com/resources/analyst-reports/gartner-magic-quadrant-appsec.html
[veracode-fix]: https://docs.veracode.com/r/About_Veracode_Fix
[snyk-fix]: https://docs.snyk.io/scan-with-snyk/snyk-code/manage-code-vulnerabilities/fix-code-vulnerabilities-automatically
[sonar-codefix]: https://docs.sonarsource.com/sonarqube-server/2026.1/ai-capabilities/ai-codefix
[semgrep-ai]: https://docs.semgrep.dev/semgrep-assistant/overview
[zap-mcp]: https://www.zaproxy.org/blog/2026-04-02-zap-mcp-server/
[burp-ai]: https://portswigger.net/burp/documentation/ai-features
[owasp-tax]: https://genai.owasp.org/solution-taxonomy/sast-dast-iast/
[owasp-init]: https://genai.owasp.org/initiatives/ai-security-solutions/
[fp-llm]: https://arxiv.org/abs/2601.18844
[pkg-halluc]: https://arxiv.org/abs/2406.10279
[sonar-vortex]: https://www.sonarsource.com/blog/cut-your-coding-agents-cost-with-sonar-semantic-code-navigation/
[ida-mcp]: https://github.com/HexRaysSA/ida-mcp
[ida-post]: https://hex-rays.com/blog/hex-rays-ida-mcp-server
[dormice]: https://github.com/BitMiracle-AI/Dormice
[e2e]: https://github.com/e2e-inc/e2e
[wiz-code]: https://www.wiz.io/platform/wiz-code
[wiz-ai-spm]: https://www.wiz.io/solutions/ai-spm
[wiz-pricing]: https://www.wiz.io/pricing
[wiz-google]: https://cloud.google.com/blog/products/identity-security/google-completes-acquisition-of-wiz
[wiz-agents]: https://www.wiz.io/blog/introducing-wiz-agents
[wiz-red-ga]: https://www.wiz.io/blog/wiz-red-agent-is-ga
[wiz-mcp]: https://www.wiz.io/blog/introducing-mcp-server-for-wiz
[wiz-win-mcp]: https://www.wiz.io/blog/wiz-mcp-agent-integrations
[likec4-mcp]: https://likec4.dev/tooling/mcp/
[zap-mcp-addon]: https://www.zaproxy.org/docs/desktop/addons/mcp-integration/
[zap-mcp-changelog]: https://github.com/zaproxy/zap-extensions/blob/main/addOns/mcp/CHANGELOG.md
[burp-mcp]: https://github.com/PortSwigger/mcp-server
[burp-ai-beta]: https://portswigger.net/burp/ai
[cortex-23]: https://www.paloaltonetworks.com/blog/cloud-security/cortex-cloud-2-3-advancing-autonomous-cloud-defense
[cortex-mcp]: https://cortex-docs.paloaltonetworks.com/cortex-cloud-runtime-security/onboard-and-configure/post-deployment-steps/cortex-mcp-server/install-the-cortex-mcp-server.md
[mdc-intro]: https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-cloud-introduction
[mdc-ai]: https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-security-posture
[cs-cloud]: https://www.crowdstrike.com/en-us/platform/cloud-security/
[falcon-mcp]: https://github.com/CrowdStrike/falcon-mcp
[joern-gh]: https://github.com/joernio/joern
[joern-docs]: https://docs.joern.io/
[joern-site]: https://joern.io/
[auryn-gh]: https://github.com/FalkorDB/Auryn
[relore-gh]: https://github.com/huggingface/relore
[osv-dev]: https://github.com/google/osv.dev
[osv-scanner]: https://github.com/google/osv-scanner
[osv-changelog]: https://github.com/google/osv-scanner/blob/main/CHANGELOG.md
[osv-mcp-src]: https://github.com/google/osv-scanner/blob/main/cmd/osv-scanner/mcp/command.go
[skillspector-osv]: agentic-ai-vulnerability-landscape.md#nvidia-skillspector--agent-skill-security-scanner
