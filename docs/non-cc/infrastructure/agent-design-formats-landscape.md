---
title: Agent-Consumable Design Formats — Tool Landscape
purpose: Catalog of agent-consumable design-system formats and tooling (the DESIGN.md corpus + Google Labs format spec/CLI; the upstream Figma/W3C token chain) — multi-agent, not Claude Code-specific.
created: 2026-06-27
updated: 2026-12-14
status: research
---

## What It Is

A small but coherent category: **design systems encoded for coding agents** — a
visual identity (colors, typography, spacing, components) captured as
LLM-consumable Markdown/tokens so any coding agent can apply it consistently.
These are **agent-agnostic** (Google Stitch, Cursor, Copilot, Claude Code, …), not
CC-specific, which is why they live here rather than in the cc-community tooling
docs. Two complementary pieces — a hand-authored **corpus** (awesome-design-md) and
a **format spec + CLI** (Google Labs `design.md`) — plus the upstream Figma → W3C
token chain that feeds them.

For Claude Code's own design surface, see the first-party
[Figma MCP plugin](../../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md#figma-mcp).

## awesome-design-md (VoltAgent)

**Repo**: [VoltAgent/awesome-design-md][awesome-design-md] | **Stars**: 128.6K (2026-11-22) | **License**: MIT

Curated collection of **DESIGN.md files** (58 when first reviewed on 2026-06-27; 84 in the repo on 2026-11-22) capturing design systems from popular websites in LLM-consumable Markdown. Each file includes color palettes, typography rules, component styles, layout principles, responsive behavior, and an explicit **Agent Prompt Guide** section. Format designed for Google Stitch and general-purpose coding agents.

### DESIGN.md Format (9 Sections)

1. Visual Theme & Atmosphere — mood, density, design philosophy
2. Color Palette & Roles — semantic names with hex codes (40+ per file)
3. Typography Rules — font families, 16-role hierarchy with px/weight/line-height
4. Component Stylings — buttons (5 variants), cards, inputs, navigation
5. Layout Principles — spacing scale (8px base), grid widths, border-radius (7 levels)
6. Depth & Elevation — 5-level system with exact CSS shadow values
7. Do's and Don'ts — design guardrails and anti-patterns
8. Responsive Behavior — 5 breakpoints, collapsing strategies, touch targets (44x44px min)
9. Agent Prompt Guide — color reference table, 4 example component prompts, 7 iteration principles

### Design Systems (7 categories, as of 2026-06-27)

At first review, 58 files: AI & ML (12): Claude, Mistral AI, Replicate, xAI, ElevenLabs. Developer Tools (14): Cursor, Linear, PostHog, Sentry, Vercel. Infrastructure (6): Stripe, MongoDB, HashiCorp. Design & Productivity (10): Figma, Notion, Framer, Miro. Fintech (4): Coinbase, Revolut, Wise. Enterprise (7): Airbnb, Apple, IBM, SpaceX, Spotify. Car Brands (5): BMW, Ferrari, Tesla.

### Key Differentiator

A new artifact type: design systems encoded for LLM consumption rather than human developers or design tool plugins. The Agent Prompt Guide section is a novel contribution — ready-to-use component prompts with iteration instructions. Files capture publicly visible CSS values, not proprietary design tokens. 128.6K stars on 2026-11-22 (21.8K in its first 6 days, riding the Google Stitch launch wave).

**Who is VoltAgent**: Open-source [TypeScript AI Agent Framework](https://voltagent.dev) for enterprise multi-agent systems (tool calling, persistent memory, supervisor orchestration, 40+ integrations). The awesome-design-md repo is a community/marketing project.

**Gap**: No public tooling for generating DESIGN.md from arbitrary sites — extraction appears manual/internal.

Cross-ref: [CC-domain-claudemd-showcase.md](../../cc-community/CC-domain-claudemd-showcase.md) — CLAUDE.md as domain controller, analogous pattern

## DESIGN.md format spec + CLI (Google Labs)

**Repo**: [google-labs-code/design.md][google-design-md] | **Stars**: 29.0K (2026-11-22) | **License**: Apache-2.0 (format version `alpha`)

Google Labs' canonical **format specification + CLI** for the artifact awesome-design-md collects by hand: a `DESIGN.md` encodes a visual identity for coding agents as YAML front matter (machine-readable design tokens — color, typography, spacing, components) plus prose rationale (the *why* behind each decision), giving agents a persistent, structured design system instead of scattered Figma links. The `@google/design.md` CLI adds the validation/generation tooling the awesome-design-md "Gap" note flags as missing:

- **Lint / validate** — broken token references, contrast violations, structural issues
- **Diff** — compare design versions to catch regressions
- **Export** — tokens → Tailwind, CSS, or W3C Design Token format
- **Structured JSON output** — for programmatic agent consumption

### Key Differentiator

awesome-design-md is a *corpus* of hand-authored DESIGN.md files; Google Labs `design.md` is the *spec + toolchain* that makes the format machine-checkable (lint/diff/export). The two are complementary — the spec defines the contract, the corpus demonstrates it. Format is **alpha**; expect changes.

### Related: design source + token standard

DESIGN.md sits downstream of two adjacent pieces. **Source of truth:** the [Figma MCP server][figma-mcp] (MCP = Model Context Protocol; remote or desktop server; on 2026-11-22 Figma's guide labels writing to the canvas as beta, free during the beta and later usage-based) feeds AI coding agents structured design context — components, variables, layout — straight from Figma files (and can write frames/variables back to the canvas), supported in Claude Code, Copilot/VS Code, Cursor, and Windsurf. **Token format:** the [W3C Design Tokens (DTCG) format][dtcg] (`$value`/`$type`; first stable version [2025.10][dtcg-stable], published 2025-10-28) is the interchange standard that Amazon's [Style Dictionary][style-dictionary] (v4 onward; latest release v5.8.0, 2026-11-03) emits — the same token shape DESIGN.md's CLI exports. The chain: Figma MCP supplies live design context to the agent → DTCG/Style Dictionary standardizes the tokens → DESIGN.md packages them as agent-readable Markdown.

### Related: an agent-native design file (pen.dev)

[pen.dev][pendev] (High Agency Inc.; read 2026-12-09) calls itself "an agentic canvas": a desktop app, web app and
VS Code-compatible extension where an on-canvas agent, or an external agent over MCP, edits the design. Where Figma's
server reads Figma's own files, pen.dev stores documents in its own `.pen` format, which its homepage calls an "Open design format" with the schema "fully opened":

- **Format.** A `.pen` file is JSON describing an object tree, "not unlike HTML or SVG", with a TypeScript schema as the
  authoritative reference. The [format page][pen-format] calls it live documentation and reserves the right to
  introduce breaking changes; a version field identifies the schema, and the page tells developers to use the app, its
  MCP tools or the CLI rather than editing IDs and references by hand.
- **Agent access.** The [AI integration page][pen-ai] documents an MCP server named `pencil`: the client talks to it over
  stdio and it reaches the running app through a local socket or named pipe; the homepage names Claude Code, Codex, Cursor and others as clients, and a CLI designs headlessly.
  Tools include reading styles and skills, app state, an `execute` tool, comments and save; saving can be switched off
  with a flag, and spawning sub-agents is off unless enabled. The built-in agent can use a custom endpoint speaking the
  OpenAI or Anthropic Messages API.
- **Output and status.** Frames export as HTML and CSS/Tailwind. The app's terms are an EULA linked from the site
  footer; the extension's Open VSX licence field reads "SEE LICENSE IN LICENSE" (licence text not checked here). Open
  VSX shows about 1.57 million downloads and version 0.6.86 published 2026-12-02 (Open VSX API, 2026-12-09).

Relation to DESIGN.md (our reading): DESIGN.md hands an agent a design system as text; `.pen` hands it the design itself
as a structured file, so the two can sit side by side in one repository.

### Related: a hosted DESIGN.md library (Refero Styles)

[Refero Styles][refero-styles] is a hosted, browsable library of website styles, each with a `DESIGN.md` for agents (page read 2026-12-14). Its page says it holds 2,000+ design systems from product websites, shows colours, typography, spacing and components per style, and offers a DESIGN.md "you can use" in Cursor, Claude Code, Codex, v0 or Lovable; the page labels it Beta and says styles are added weekly. Those counts and host names are the site's own claims, not checked by us; we read no licence or pricing for the styles, and the site is a JavaScript app we could read only as served HTML. A community MCP wrapper ([fidgetcoding/refero-design-mcp][refero-mcp-community], 22 stars, MIT, `gh api` 2026-12-14) exists but is not Refero's. Our reading: it is the hosted counterpart of the hand-curated awesome-design-md corpus above, which also qualifies the "no public tooling" gap noted there: extraction is done by a vendor service, though how it extracts is not documented on the page we read.

## Cross-References

- [CC-community-tooling-landscape.md](../../cc-community/CC-community-tooling-landscape.md) — the CC dev-tooling landscape this cluster moved out of
- [CC-official-plugins-landscape.md](../../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md#figma-mcp) — Claude Code's first-party Figma MCP plugin (design-to-code)

## Sources

| Source | Content |
|---|---|
| [VoltAgent/awesome-design-md][awesome-design-md] | DESIGN.md files for agent-consumable UI generation (84 files, 128.6K stars on 2026-11-22; MIT) |
| [google-labs-code/design.md][google-design-md] | Canonical DESIGN.md format spec + `@google/design.md` CLI (lint/diff/export to Tailwind/CSS/W3C tokens); 29.0K stars on 2026-11-22, Apache-2.0, format version alpha |
| [Figma MCP server][figma-mcp] | Feeds Figma design context to coding agents (Claude Code/Copilot/Cursor/Windsurf); write-to-canvas in beta (2026-11-22) |
| [pen.dev][pendev] · [.pen format][pen-format] · [AI integration][pen-ai] | Agentic design canvas, open JSON `.pen` format, `pencil` MCP server and tools; Open VSX downloads, version and licence field via its API (2026-12-09) |
| [Refero Styles][refero-styles] | Hosted DESIGN.md style library (Beta; 2,000+ styles per the site; page read 2026-12-14); community MCP wrapper repo metadata via `gh api` 2026-12-14 |
| [W3C Design Tokens (DTCG)][dtcg] · [2025.10 announcement][dtcg-stable] · [Style Dictionary][style-dictionary] | Design-token interchange standard (first stable version 2025.10, 2025-10-28) + Amazon's token transformer (DTCG support from v4; latest v5.8.0, 2026-11-03) |

Moved here from [CC-community-tooling-landscape.md](../../cc-community/CC-community-tooling-landscape.md) on 2026-06-27 (tracked in [#329](https://github.com/qte77/ai-agents-research/issues/329)) — agent-consumable design formats are multi-agent, not CC-specific.

[awesome-design-md]: https://github.com/VoltAgent/awesome-design-md
[refero-styles]: https://styles.refero.design
[refero-mcp-community]: https://github.com/fidgetcoding/refero-design-mcp
[google-design-md]: https://github.com/google-labs-code/design.md
[figma-mcp]: https://help.figma.com/hc/en-us/articles/32132100833559-Guide-to-the-Figma-MCP-server
[pendev]: https://www.pen.dev/
[pen-format]: https://docs.pen.dev/for-developers/the-pen-format
[pen-ai]: https://docs.pen.dev/getting-started/ai-integration
[dtcg]: https://www.w3.org/community/design-tokens/
[dtcg-stable]: https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/
[style-dictionary]: https://styledictionary.com/
