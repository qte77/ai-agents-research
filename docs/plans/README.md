---
title: Plans — Design & Decision Docs
purpose: Convention for docs/plans/ — durable plan/design docs (the saved output of plan-mode work). GitHub Issues remain the authoritative backlog/roadmap; each plan doc links its tracking issue.
created: 2026-06-14
updated: 2026-11-12
status: reference
---

**Details:** convention

`docs/plans/` holds **plan / design / decision docs** — the durable output of a plan-mode (or design) session for a non-trivial effort. It is **not** a task list or a roadmap.

## What goes where

| Need | Home |
|---|---|
| Backlog / roadmap / "what to do next" | **GitHub Issues** — the single source of truth ([#191](https://github.com/qte77/ai-agents-research/issues/191) retired the static `docs/TODO.md` to stop CHANGELOG/issue duplication) |
| Detailed plan / design for a specific effort | **`docs/plans/`** (here) — one doc per effort, linked from its tracking issue |
| What has already landed | `CHANGELOG.md` `[Unreleased]` |
| Escalations / blockers needing a human decision | `AGENT_REQUESTS.md` |

## Convention

- **One doc per effort**, named `YYYY-MM-DD-NNNN-<slug>.md` — creation date + a 4-digit sequence (next free number; never reuse or renumber). No separate handoff files: the plan opens with its current status and onboarding.
- **Link the tracking issue both ways**: the plan doc names its issue in frontmatter (`issue:`) and body; the issue links back to the plan doc.
- **Plans are not the backlog.** A plan doc explains *how* a tracked task will be done; the issue tracks *whether/when*. Don't list untracked tasks here — open an issue.
- Frontmatter: `title / status / issue / created / updated`. `status` ∈ `draft` | `approved` | `done` | `superseded`.

## Index

| Plan | Status | Issue(s) |
|---|---|---|
| [2026-06-11-0001-plugin-rules-codeburn-merge.md](2026-06-11-0001-plugin-rules-codeburn-merge.md) | done | #452 |
| [2026-06-14-0002-planning-workflow-and-open-task-triage.md](2026-06-14-0002-planning-workflow-and-open-task-triage.md) | done | #242, #243 |
| [2026-07-05-0003-status-frontmatter-migration.md](2026-07-05-0003-status-frontmatter-migration.md) | done | #348 |
| [2026-07-08-0004-new-sources-batch.md](2026-07-08-0004-new-sources-batch.md) | done | #374 |
| [2026-07-08-0005-source-expansion-wave2.md](2026-07-08-0005-source-expansion-wave2.md) | done | #374 |
| [2026-07-08-0006-graphify-rebuild-354.md](2026-07-08-0006-graphify-rebuild-354.md) | done | #354 |
| [2026-07-23-0007-corpus-update-new-sources.md](2026-07-23-0007-corpus-update-new-sources.md) | done | #374 |
| [2026-09-23-0008-backlog-triage-prs-issues.md](2026-09-23-0008-backlog-triage-prs-issues.md) | done | #438, #433, #417, #410, #254, #347, #348, #309, #382, #232 |
| [2026-09-27-0009-focus-shared-memory-context.md](2026-09-27-0009-focus-shared-memory-context.md) | done | #509, #504, #515, #516, #517, #348 |
| [2026-10-01-0010-open-substrate-cells.md](2026-10-01-0010-open-substrate-cells.md) | done | #576 |
| [2026-10-06-0011-owner-leads-and-followups.md](2026-10-06-0011-owner-leads-and-followups.md) | done | #600 |
| [2026-10-10-0012-decision-models-estate.md](2026-10-10-0012-decision-models-estate.md) | done | #652 |
| [2026-11-12-0013-followups-after-0012.md](2026-11-12-0013-followups-after-0012.md) | superseded | #800 |
| [2026-11-15-0014-kb-strengthening.md](2026-11-15-0014-kb-strengthening.md) | superseded | #848 |
| [2026-11-20-0015-kb-structure-graphify-removal.md](2026-11-20-0015-kb-structure-graphify-removal.md) | superseded | #935 |
| [2026-11-24-0016-graph-ui-sources-paperverse-feed.md](2026-11-24-0016-graph-ui-sources-paperverse-feed.md) | superseded | #1071 |
| [2026-11-26-0017-graph-encoding-enterprise-apis.md](2026-11-26-0017-graph-encoding-enterprise-apis.md) | superseded | #1071 |
| [2026-11-27-0018-hypergraphs-github-platforms-sources.md](2026-11-27-0018-hypergraphs-github-platforms-sources.md) | superseded | #1071 |
| [2026-11-28-0019-owner-gated-carryover.md](2026-11-28-0019-owner-gated-carryover.md) | superseded | #1071 |
| [2026-12-01-0020-gold-set-refresh-and-carryover.md](2026-12-01-0020-gold-set-refresh-and-carryover.md) | superseded | #1071 |
| [2026-12-03-0021-doc-splits-rank-bands-and-carryover.md](2026-12-03-0021-doc-splits-rank-bands-and-carryover.md) | superseded | #1071 |
| [2026-12-05-0022-otel-falsify-enrich-and-carryover.md](2026-12-05-0022-otel-falsify-enrich-and-carryover.md) | superseded | #1071 |
| [2026-12-06-0023-trend-signals-security-synthesis-and-carryover.md](2026-12-06-0023-trend-signals-security-synthesis-and-carryover.md) | superseded | #1071 |
| [2026-12-25-0024-kb-cleaning-leads-and-carryover.md](2026-12-25-0024-kb-cleaning-leads-and-carryover.md) | approved | #1071 |
