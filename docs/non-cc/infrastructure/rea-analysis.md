---
title: REA — Reverse Engineer Anything
source: https://github.com/morluto/rea
purpose: Assess REA, an MCP server and CLI giving coding agents reverse-engineering tools for native binaries, JS/Electron apps, .NET assemblies, and websites.
platform_scope: [claude-code, codex, cursor, gemini-cli]
created: 2026-10-11
updated: 2026-12-27
status: assess
---

## What It Is

[REA][repo] ("Reverse Engineer Anything") connects a coding agent to reverse-engineering tooling
through one Model Context Protocol (MCP) server, distributed as the npm package `rea-agents`. The README's own framing:
"See a feature you like. Understand how it works, down to the binary level." An agent (or a human
from the terminal, via the same tool surface) can inspect a target without its source — a native
binary, a JavaScript/Electron app, a .NET assembly, a website, an Android APK, firmware, and more —
and REA returns findings with their evidence, which the agent then uses to explain the behavior or
reimplement it.

`npx rea-agents setup` registers REA's MCP server and matching workflow instructions. The README (checked 2026-11-26)
says "Any agent that supports local MCP servers" and that setup configures the supported agents; the
[installation guide][rea-install]
lists many clients (Claude Code, Claude Desktop, Codex, Cursor, Gemini CLI, Windsurf, Devin, OpenCode, Grok Build, DeepSeek Harness (`dsh`) and others) — Claude Code is one of several named targets, not the product's differentiator.
Deep native-binary analysis (pseudocode, assembly, symbols) can drive an existing Hopper, Ghidra, IDA or Kuna installation; static JavaScript/Electron and .NET analysis need no native engine at all. The
supported-targets reference ([docs/reference/supported-targets.md][rea-targets]; the README itself now has a prose summary instead of a table) lists over a dozen formats beyond native binaries and JS/.NET,
including WASM artifacts, EVM bytecode, HAR network captures, Android APKs/devices, JEB projects,
firmware, and raw process-behavior capture — each with its own requirements and a dedicated guide.
Analysis runs locally; the README states results "include the evidence and limitations behind each
conclusion."

## License, stars, dates

**Refresh, 2026-11-17** (`gh api repos/morluto/rea`): still MIT (`LICENSE` unchanged, "Copyright (c) 2026
morluto"). 466,058 stars, 114,052 forks, 1,528 open issues and PRs combined, 1,751 subscribers; last push
2026-11-17; latest release at that date `rea-agents-6.9.0` (2026-11-12, `gh api repos/morluto/rea/releases/latest`; by 2026-11-26 the latest is `rea-agents-6.10.1`, 2026-11-20). The
README's star milestone now reads 400,000. The star count rose from 101,489 on 2026-10-11 to about 466,000
in five weeks. We have no explanation for that jump, and it is an anomaly in a platform metric, not
evidence of adoption. The 2026-10-11 values below are kept as the dated baseline. For how REA compares with
other agent tooling in this space, see the offensive-security section of
[agentic-ai-vulnerability-landscape.md](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md#7-offensive-security-agents-authorized-testing);
[bethington/ghidra-mcp][ghidra-mcp] (Apache-2.0, 219 MCP tools per its README) is the nearest open
reverse-engineering MCP server for comparison.

**Baseline, 2026-10-11:** MIT (confirmed by reading the `LICENSE` file directly: "Copyright (c) 2026 morluto"). 101,489 stars,
22,286 forks, 170 open issues, 314 watchers (all `gh api repos/morluto/rea`, 2026-10-11). Created
2026-04-14; last pushed 2026-10-11 (same day) — under six months old. The README's own star-history
section reports crossing 90,000 stars as a milestone, and the repo carries a Trendshift badge. A star
count this large for a six-month-old repo is unusual; this is reported as an observed GitHub metric,
not evidence of production adoption, which this review did not independently assess. The README as of 2026-10-11 also included a disclaimer stating REA has "not issued or endorsed any cryptocurrency or token" and
that tokens using the REA name are unaffiliated; that disclaimer is no longer in the README (checked 2026-11-26).

The repo's own GitHub topics (`gh api repos/morluto/rea`) include `dsh-plugin` and `cordis` alongside
the expected `mcp`/`reverse-engineering`/`ctf` tags — Cordis is the dependency-injection framework
[DeepSeek Harness][dsh] is built on, so REA appears designed to also install as a DeepSeek Harness
(`dsh`) plugin, in addition to its MCP-server path for Claude Code/Codex/Cursor/Gemini CLI/Grok Build.
This review did not independently verify the `dsh-plugin` integration beyond the topic tag.

## Why a new doc, not an extension

Per this corpus's "extend, don't create" convention, three existing landscapes were checked as
possible homes before writing a standalone doc:

- [CC-reverse-engineering-landscape.md](../../cc-community/CC-reverse-engineering-landscape.md) — its
  own purpose line scopes it to tools that "reverse engineer Claude Code internals — system prompts,
  binary analysis, env vars, API interception." That is reverse-engineering of Claude Code itself;
  REA is the opposite direction — an agent (Claude Code or otherwise) reverse-engineering *other*
  software. No topical overlap.
- [CC-code-tooling-landscape.md](../../cc-community/CC-code-tooling-landscape.md) — scoped to
  "code-understanding tools that integrate with Claude Code" (knowledge graphs, semantic LSP,
  structural search, repo packers) for an agent's *own* repository, and CC-exclusive by its own
  framing. REA targets black-box binaries/apps the agent does not own the source of, and is explicitly
  multi-agent (Claude Code, Codex, Cursor, Gemini CLI, Grok Build). Wrong subject and wrong scope.
- [agent-code-analysis-landscape.md](../../sdlc-lcm/agent-code-analysis-landscape.md) — scoped to
  static/dynamic analysis *of agent-produced code* for security (SCA/DCA), not reverse engineering of
  arbitrary third-party binaries or apps. Different subject (security scanning vs. feature-level
  reverse engineering).

None of the three fits REA's actual subject, so this doc is new, following the existing
single-product pattern in this directory (e.g. [corsair-analysis.md](corsair-analysis.md),
[goclaw-analysis.md](goclaw-analysis.md)).

## Adoption Decision

**Assess.** REA is MIT-licensed, multi-agent (not CC-exclusive), and ships a genuinely broad analysis
surface (native binaries via Hopper/Ghidra/IDA, static JS/Electron/.NET with no native engine
required, Android, firmware, and more) with per-target documentation. The scale of its star count (and its unexplained growth since; see the 2026-11-17 refresh) and
its recent creation date (2026-04-14) both argue for caution: this review did not independently
verify any of the showcased case studies (DX-Ball, Notion, TH04) or run REA against a target, and the
"90,000 GitHub stars" milestone (README as of 2026-10-11; "400,000" on 2026-11-17) is a platform metric, not an adoption or correctness signal. Revisit
once independent usage reports or security review of the MCP surface (a tool that drives
reverse-engineering binaries and can launch native analysis engines) are available.

## Related: zword (added 2026-12-14)

[sai2fast/zword][zword] is a second reverse-engineering engine aimed at agents: Apache-2.0, 6,816
stars (read 2026-12-27), created 2026-12-07, release v0.2.2 on 2026-12-13 (`gh api`, read 2026-12-14). Its README says
it reads executables, libraries, firmware and app packages, decompiles machine code to typed C, and
ships a `zword` CLI plus `zword-mcp`, an MCP server several agents can share. Where REA drives
existing engines (Hopper, Ghidra, IDA), zword is its own decompiler.

The concept worth keeping is evidence labelling: each answer says what was read from the file and
what was inferred, and each function carries a `complete` or `partial` status. That is the same
idea as quote-checked facts in knowledge pipelines, applied to binaries. The speed and accuracy
figures (42 times faster than Ghidra 12.2 across eight binaries; the top DecBench Union score among
decompilers that use no LLM, scored by the vendor on 2026-12-13) are vendor claims, not checked here.

Trajectory: a one-week-old repo with fast star growth, the same pattern REA showed. Reassess when
an independent DecBench submission or a named user appears.

## Sources

| Source | Content |
|---|---|
| [morluto/rea][repo] (README) | Product description, target summary, agent support list, FAQ, disclaimer (removed by 2026-11-26), star-history (accessed 2026-10-11, checked 2026-11-26) |
| [morluto/rea][repo] (repo metadata) | Stars/forks/issues/watchers, license, created/pushed dates (accessed 2026-10-11 via GitHub API) |
| `LICENSE` file, decoded via GitHub API, 2026-10-11 | MIT license text, copyright "morluto" |
| [sai2fast/zword][zword] (README, repo metadata) | zword facts, evidence labels and vendor benchmark claims (read 2026-12-14) |
| [morluto/rea][repo] (repo metadata, latest release) | Refreshed stars/forks/issues, license, push date, `rea-agents-6.9.0` (accessed 2026-11-17 via GitHub API) |
| [bethington/ghidra-mcp][ghidra-mcp] | Nearest open reverse-engineering MCP server; Apache-2.0, 219 tools per README (accessed 2026-11-17) |

[repo]: https://github.com/morluto/rea
[zword]: https://github.com/sai2fast/zword
[rea-install]: https://github.com/morluto/rea/blob/main/docs/getting-started/installation.md#supported-agents
[rea-targets]: https://github.com/morluto/rea/blob/main/docs/reference/supported-targets.md
[ghidra-mcp]: https://github.com/bethington/ghidra-mcp
[dsh]: ../coding-agents/deepseek-harness-analysis.md
