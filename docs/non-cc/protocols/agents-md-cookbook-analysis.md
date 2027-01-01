---
title: agents-md-cookbook — Tool-Agnostic AGENTS.md Template Kit
purpose: Assess a tested AGENTS.md template/linter/migrator kit and its claim of cross-tool AGENTS.md support
source: https://github.com/Taiizor/agents-md-cookbook
platform_scope: [cursor, codex, github-copilot, windsurf, cline, zed, amp, google-jules, opencode, roocode, claude-code]
created: 2026-07-23
updated: 2027-01-01
status: assess
---

## What It Is

A tested, tool-agnostic [AGENTS.md][agents-standard] kit: 16 stack-specific
AGENTS.md templates, a CI linter (`agents-md-lint`), and a migrator
(`agents-md-migrate`) that converts an existing `CLAUDE.md`/`.cursorrules`/
`GEMINI.md`/Copilot/Windsurf/Cline/Aider config into a single AGENTS.md.
MIT-licensed, single-maintainer ([Taiizor][repo]), v1.0.1 (tagged
2026-08-08; the `v1` alias for its GitHub Action points at a later commit, also 2026-08-08), last pushed 2026-08-08.
30 stars, 1 watcher, 2 forks, 0 open issues (GitHub API,
checked 2026-11-26).

## Contents and Verification

- **16 templates** (`templates/`, directory listing checked 2026-11-26): typescript-node,
  python, go, rust, java-spring, dotnet-csharp, nextjs, react-vite, django,
  fastapi, rails, monorepo, data-ml, react-native, minimal, tuurio-oidc-react-vite.
- **`packages/*`** npm monorepo (root Node >=20, linter Node >=18, Bun+TS): `agents-md-lint` (scores/lints
  AGENTS.md, fails CI on regressions) and `agents-md-migrate` (converts other
  agents' configs into AGENTS.md). Plus a first-party GitHub Action and a docs
  handbook (`anatomy.md`, `best-practices.md`, `nesting-monorepos.md`,
  `common-mistakes.md`); CI dogfoods its own linter on its own templates.
- **Template justification**: README cites three studies converging on a
  100-150 line, command-first AGENTS.md — GitHub's review of 2,500+ repos,
  ETH Zurich's AGENTbench ([arXiv:2602.11988][agentbench], Feb 2026), and
  Augment Code's golden-PR (AuggieBench) eval — the project's own framing,
  not independently re-verified here.
- **Compatibility matrix** (`COMPATIBILITY.md`, summarized in README): Cursor,
  OpenAI Codex, GitHub Copilot (coding agent), Windsurf/Cascade, Cline, Zed,
  Amp, Google Jules, and opencode/RooCode are marked **NATIVE** AGENTS.md
  readers. **Claude Code is marked ADAPTER** (needs a symlink or `@AGENTS.md`
  import) — confirming this doc's `non-cc/` placement over `cc-community/`.
- License and version were independently re-verified against the LICENSE
  file and `package.json` (root + `packages/linter`) via the GitHub API.

### Field-Study Evidence (Coldtea, Aug 2026)

Independent corroboration for this kit's "100-150 line, command-first"
template thesis: a [field study of AGENTS.md files][field-study] published
2026-08-21 by Ohans Emmanuel (Coldtea Engineering) sampled 100 of the 273
top-1,000 GitHub repositories (by stars, combined 11.4M stars) that carry an
AGENTS.md file at HEAD — a 27% adoption rate across the top 1,000. Findings
(regex-based section classification, not independently re-run here):

| Metric | Value |
|---|---|
| Adoption (top 1,000 repos) | 27% (273 repos) |
| Median file length | 1,198 words |
| Repos with explicit "don't" rules | 86% of sample (784 bullets total) |
| Must/always/never phrasing | 90% of sample |
| Testing instructions present | 74% of sample |
| Commit/PR guidelines present | 79% of sample |

The study frames "orientation and verification" content as roughly half of
total AGENTS.md word count, with rules-and-boundaries sections alone
averaging 11.3% — this cookbook's per-template line-count guidance is
consistent with, though not derived from, this dataset.

Coldtea Engineering also ships [abide][abide], a hooks-based tool that enforces individual
AGENTS.md rules at edit/turn time in Claude Code, Codex, and OpenCode by asking TypeSafe's Jev
decision model one typed question per rule — the enforcement counterpart to this field study's
measurement of what rules repositories actually write. See
[CC-community-tooling-landscape.md § abide][abide-analysis].

### Research Papers on Agent Context Files (read 2027-01-01)

Addy Osmani cites these four papers in two posts: [Stop Using /init for AGENTS.md][osmani-agents-md]
(2026-02-23) and [Audit your Agent files][osmani-audit] (2026-08-27). Each
paper was read at arXiv; the figures below are the papers' own. Only the first two study
AGENTS.md files themselves; the last two bear on what agent context should contain.

| Paper | Setup | Result | Limits |
|---|---|---|---|
| [Configuration Smells in AGENTS.md Files][smells] (2606.15828; UFMG, IFMG; v5 2026-07-30) | Six smells from 14 grey-literature articles, detected by heuristics (some LLM-based) in 100 popular repos (39 AGENTS.md, 61 CLAUDE.md), checked by hand by one author | At least one smell in 91 of 100 files; lint leakage detected in 62 (58 confirmed), context bloat (200+ lines) in 42, skill leakage in 35 (29 confirmed), conflicting instructions in 28 (16 confirmed) | One checker; 62, 35 and 28 are detections, of which hand checking confirmed 58, 29 and 16, and no confirmed count is given for context bloat; the paper gives skill-leakage precision as 82% in its table and 86% in its text. [Dataset][smells-data] CC BY 4.0 |
| [On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents][efficiency] (2601.20404; SMU, Heidelberg, Bamberg, King's College London; JAWs 2026) | 10 repos, 124 PRs, each run with and without AGENTS.md by OpenAI Codex (gpt-5.2-codex) | Median run time 98.57 s to 70.34 s (-28.64%); median output tokens 2,925 to 2,440 (-16.58%) | Median total tokens rose 1.29% (mean fell 9.93%); correctness was not measured. [Dataset][efficiency-data] CC BY 4.0 |
| [What Context Does a Coding Agent Actually Need to Act?][act-context] (2607.09691; Integrallis; 2026-06-19) | 70 multi-file SWE-bench Verified tasks with the files given, Claude Sonnet 4.6 single-shot, plus 45 behaviour probes | Source code answered 27 of 45 probes, natural-language summaries 4; compressed context resolved 25 of 70 at 19,300 tokens per resolve against 19 of 70 at 93,700 for full files | Compressed against full files on tasks resolved: p=0.07, which the authors do not call significant; the registered hypothesis (tiered against keep/drop compression) was null (p=0.754); the compressed context also hinted the edit locations; about code representation, not AGENTS.md. [Code][act-context-code] MIT |
| [Do Personalized Skills Help Coding Agents?][skills] (2608.10319; UMass Amherst, OpenRefinery.ai; v3 2026-10-28) | 206 sessions from 13 developers, 42 of them held out and replayed over five seeds, with an LLM developer simulator and an LLM judge | Main setting (Table 2): no skill 65.27, own personalised skill 67.64, another developer's 67.75, generic 68.38; only the generic skill beat no skill (p=.003); personalised against no skill p=.084, against generic p=.392, against another developer's p=.838 | Simulated developer and judge; across eight generator-executor settings, personalised beat no skill significantly in one (p=.031); no code linked |

Read together: AGENTS.md files shortened runs (2601.20404) and most popular files carry at least
one smell (2606.15828), but neither of these two measured whether task results got better. In the
other two, compressed context cut tokens per resolved task but did not resolve significantly more
tasks, and personalised skills beat no skill significantly in one setting of eight.

## Corpus Relevance

No prior coverage — `git grep` across `docs/` for `agents-md-cookbook`,
`Taiizor`, `agents-md-lint`, `agents-md-migrate` returns zero hits. The only
tangential mention of AGENTS.md itself is
[opencode-analysis.md](../coding-agents/opencode-analysis.md) (~L93-95, 138, 147), which
covers it only as opencode's own context-seeding file — not this cookbook.

This kit is a concrete tooling instance of the convergence trend traced in
[multi-agent-onboarding-outlook.md](../../sdlc-lcm/multi-agent-onboarding-outlook.md)
("AGENTS.md Convergence" section): that doc covers the config-format
fragmentation problem across agents; this one is a templates+linter+migrator
answer to it.

## Unverifiable / Hedged

- README's claim of "60,000+ repositories" and "24+ tools" reading AGENTS.md
  natively, and stewardship by the "Linux Foundation's Agentic AI
  Foundation," is the project's own framing of the external standard — not
  independently verified here.
- `agents-md-migrate`'s exact version and npm download counts for either
  package were not independently checked.

## Sources

| Source | Content |
|---|---|
| [agents-md-cookbook repo][repo] | README, templates/, packages/, action.yml, docs handbook (first-party) |
| [LICENSE][license] | MIT text, verified via decode against `Copyright (c) 2026 Taiizor` |
| [package.json][pkg] | Root + `packages/linter` version 1.0.1, root `node >=20`, linter `node >=18`, Bun+TS scripts |
| [COMPATIBILITY.md][compat] | Native-vs-adapter classification (Claude Code = ADAPTER) |
| GitHub API repo metadata, 2026-09-24 | Stars(30)/watchers(1)/forks(2)/issues(0), dates, latest tag v1.0.1 (checked 2026-11-26) |
| [Coldtea AGENTS.md field study][field-study] | 100-repo sample stats: adoption, word count, rule-language prevalence |
| [abide][abide] | Coldtea's own AGENTS.md rule-enforcement tool (cross-ref) |
| [Osmani, AGENTS.md post][osmani-agents-md] and [agent-file audit][osmani-audit] | Lead: where the four papers are cited (read 2027-01-01) |
| [2606.15828][smells], [2601.20404][efficiency], [2607.09691][act-context], [2608.10319][skills] | The four papers, abstract and full text (read 2027-01-01) |

[agents-standard]: https://agents.md
[repo]: https://github.com/Taiizor/agents-md-cookbook
[license]: https://github.com/Taiizor/agents-md-cookbook/blob/main/LICENSE
[pkg]: https://github.com/Taiizor/agents-md-cookbook/blob/main/package.json
[compat]: https://github.com/Taiizor/agents-md-cookbook/blob/main/COMPATIBILITY.md
[agentbench]: https://arxiv.org/abs/2602.11988
[field-study]: https://www.coldtea.ai/blog/agents-md-field-study
[abide]: https://github.com/coldteadotai/abide
[abide-analysis]: ../../cc-community/CC-community-tooling-landscape.md#abide-coldteadotai
[osmani-agents-md]: https://addyosmani.com/blog/agents-md/
[osmani-audit]: https://addyosmani.com/blog/audit-your-agent-files/
[smells]: https://arxiv.org/abs/2606.15828
[smells-data]: https://doi.org/10.5281/zenodo.20600327
[efficiency]: https://arxiv.org/abs/2601.20404
[efficiency-data]: https://doi.org/10.5281/zenodo.18348507
[act-context]: https://arxiv.org/abs/2607.09691
[act-context-code]: https://github.com/integrallis/act-context
[skills]: https://arxiv.org/abs/2608.10319
