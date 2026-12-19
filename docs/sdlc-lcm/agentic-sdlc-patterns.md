---
title: Agentic SDLC Patterns
purpose: Emerging lifecycle patterns for AI agent-driven development.
created: 2026-03-24
updated: 2026-12-18
status: assess
---

## Agentic SDLC Patterns

Lifecycle patterns designed for AI agent-driven development, not traditional
human-driven SDLC.

> **Legacy note:** RAPID is legacy — the `RAPID-spec-forge` repo was archived 2026-04-26 and superseded by [qte77/qte77](https://github.com/qte77/qte77). RAPID references below are retained for historical SDLC/LCM-pattern context.

## 1. ADLC (Agentic Development Lifecycle)

**Source:** EPAM

A lifecycle for systems where LLMs are core product behavior, not just assistants.

| Dimension | Traditional SDLC | ADLC |
|-----------|-----------------|------|
| Behavior | Fully specified at build time | Emergent, non-deterministic |
| Testing | Pass/fail against spec | Observation and correction loops |
| Failure mode | Bug (deviation from spec) | Drift (behavior changes without code change) |
| Lifecycle focus | Build -> Ship | Build -> Observe -> Correct -> Repeat |

**Phases:** Define -> Build -> Evaluate -> Deploy -> Observe -> Correct

**qte77 mapping:** Ralph = Build+Evaluate, RAPID = Define+Evaluate.
Gap: no formal Observe+Correct phases (post-deployment feedback loop).

**Practitioner variant — artifacts as the loop (opinion, 2026-10-22).** A LinkedIn post by Rakesh
Gohel (plain-text URL, LinkedIn blocks link checks:
linkedin.com/posts/rakeshgohel01_aiagents-agenticai-generativeai-activity-7519013305848315904-i4rL)
frames ADLC as a loop where "every stage commits an artifact the next stage reads": an intent file,
skills, `CLAUDE.md`, hooks and continuous evals, with "the chain of commits" becoming the audit trail and
"Guardrails run as hooks, not as habits." Its Maintain stage speaks to the gap above — "A production
alert writes a new intent.md and flows back through the pipeline with no human in the invocation
path" — an Observe→Correct step expressed as repository artifacts. **Caution:** with no human in that
path, alert and log text becomes an instruction to the agent, so a crafted error message is a prompt
injection that can end in a deploy (two replies to the post make this point). Keep a human or a
validated-schema gate between an alert and a new intent file. No data or sources; the post links to
the author's commercial "governing AI agents" offer. Anthropic does use the term "AI-native SDLC", in its playbook and in
a post of 2026-12-17 ([summary](agentic-engineering-disciplines-landscape.md#vendor-guide-anthropic-the-path-to-an-ai-native-sdlc)).
That post keeps a person in the Maintain stage: at its highest level, for serious problems, Claude opens a pull request
for review or starts a runbook approved beforehand.

## 2. Agentic SDLC (Microsoft/GitLab/PwC)

Specialized agents per SDLC phase, orchestrated in parallel (unverified: the GitLab and PwC pages in Sources were not read for this claim).

```text
Orchestrator
  +-- Requirements Agent    (Ralph: RAPID BRD->PRD->FRD)
  +-- Coding Agent          (Ralph: TDD loop)
  +-- Review Agent          (gap: no formal review agent)
  +-- Deploy Agent          (gap: manual CI/CD)
  +-- Monitor Agent         (gap: no monitoring agent)
```

**Measured impact (early 2026):** 38.7% of AI review comments lead to code fixes, as the
[Microsoft Tech Community article](https://techcommunity.microsoft.com/blog/appsonazureblog/an-ai-led-sdlc-building-an-end-to-end-agentic-software-development-lifecycle-wit/4491896)
reports it, attributing it to an Atlassian RovoDev 2026 study (secondhand, the Atlassian study itself is unverified). An earlier "~55% faster task completion" figure is removed: that article does not state it.

## 3. Spec-Driven Development (SDD)

"Version control for your thinking" — specs are the primary artifact.

- Specs version-controlled alongside code
- Agents consume specs, produce code
- Spec changes trigger agent re-execution (like code changes trigger CI)
- Human review shifts from code to specs

**qte77 mapping:** RAPID pipeline + Ralph prd.json already spec-driven.
Gap: no automated spec-change -> agent-trigger pipeline.

**SpecShip** (`aws-samples/sample-specship`, MIT, 258 stars, created 2026-07-10,
`gh api` 2026-11-26) is AWS Samples' own instance of the SDD pattern: a five-stage
pipeline (brownfield recon -> plan, with market research -> TDD build -> adversarial
validation -> ship with PR + changelog) packaged as a "Kiro Power" -- a reusable skill
package for the Kiro agent-orchestration platform. Its quality gate is the "human
review shifts from code to specs" idea made concrete: the builder agent cannot judge
its own code, so up to seven independent validator subagents (code review, security, browser
QA, design, alignment, load testing; list not exhaustive, and load testing runs only when a performance requirement exists) run in parallel with typed verdicts before a
milestone is accepted, on top of failing-tests-first TDD. Installed via a single
`./install.sh` that auto-detects dependencies (superpowers, gstack, Playwright MCP — a Model Context Protocol server) and
copies steering files to `~/.kiro/steering/`; runs guided (pauses for plan approval) or
autonomous (end-to-end).

## 4. Agent-First Developer Toolchain (Amplify Partners)

Traditional SDLC artifacts reimagined as coordination layers for agents.

| Traditional | Agent-First | qte77 Status |
|------------|-------------|-------------|
| IDE | Agent workspace | Claude Code |
| VCS branches | Agent task boundaries | Polyforge, Ralph worktrees |
| CI/CD | Continuous validation | Gap: manual `make validate` |
| Code review | Agent review + human oversight | [Jev pre-CI gate](../non-cc/infrastructure/jev-analysis.md) (Trial — measured, not adopted) |

## Synthesis

| Pattern | Have | Gap |
|---------|------|-----|
| ADLC Observe+Correct | -- | Post-deployment feedback loop |
| Parallel agents | Ralph (build), RAPID (req) | Review, Monitor agents |
| SDD spec-as-trigger | RAPID, prd.json | Automated trigger pipeline |
| Agent-first toolchain | CC, worktrees, Polyforge | Agent-triggered CI/CD |

**sdlc-lcm-manager priorities:**

1. Codify Observe+Correct as formal phases (extend maintain)
2. Gate predicates agents can evaluate programmatically
3. Phase inference from repo artifacts (SDD alignment)

## Sources

| Source | Content |
|---|---|
| [SpecShip][specship] (`aws-samples/sample-specship`) | Kiro Power SDD workflow; 258★, MIT, `gh api` 2026-11-26 |
| [EPAM: agentic development lifecycle explained](https://www.epam.com/insights/ai/blogs/agentic-development-lifecycle-explained) | Background reading |
| [Microsoft Tech Community: an AI-led SDLC](https://techcommunity.microsoft.com/blog/appsonazureblog/an-ai-led-sdlc-building-an-end-to-end-agentic-software-development-lifecycle-wit/4491896) | Background reading |
| [Amplify Partners: the agent-first developer toolchain](https://www.amplifypartners.com/blog-posts/the-agent-first-developer-toolchain-how-ai-will-radically-transform-the-sdlc) | § 4 |
| [PwC: future of solutions development and delivery (PDF)](https://www.pwc.com/m1/en/publications/2026/docs/future-of-solutions-dev-and-delivery-in-the-rise-of-gen-ai.pdf) | Background reading |
| [GitLab and TCS: agentic SDLC orchestration](https://about.gitlab.com/blog/agentic-sdlc-gitlab-and-tcs-deliver-intelligent-orchestration-across-the-enterprise/) | Background reading |
| [CIO: how agentic AI will reshape engineering workflows in 2026](https://www.cio.com/article/4134741/how-agentic-ai-will-reshape-engineering-workflows-in-2026.html) | Background reading |

[specship]: https://github.com/aws-samples/sample-specship
