---
title: Office Document Skills & MCP Servers
purpose: Ecosystem analysis of document generation/manipulation capabilities — Anthropic official skills, knowledge-work plugins, community skills, and MCP servers for docx, xlsx, pptx, and pdf.
created: 2026-03-26
updated: 2026-12-29
status: research
---

**Details:** 2026-03-26

## Summary

Four layers of document handling are available for Claude workflows: Anthropic's built-in document skills (docx/xlsx/pptx/pdf), Anthropic's knowledge-work plugins (18 business domain plugins), community CC skills (OOXML editing, batch processing), and standalone Model Context Protocol (MCP) servers for direct file manipulation. Together they cover the full office document lifecycle.

## Layer 1: Anthropic Built-in Document Skills

**Source**: [anthropics/skills](https://github.com/anthropics/skills). The four skills were source-available under a proprietary license until 2026-11-06, when Anthropic moved them to Apache 2.0 ([commit 2c5958e](https://github.com/anthropics/skills/commit/2c5958e)). Install in Claude Code with `/plugin marketplace add anthropics/skills`, then `/plugin install document-skills@anthropic-agent-skills`.

These are the production skills powering Claude.ai, Cowork, and the Skills API. Their skill type and IDs are in [CC-cowork-skills-api-workflows.md § Skill Types](CC-cowork-skills-api-workflows.md#skill-types).

| Skill | Create | Edit | Read | Key Capabilities |
|-------|--------|------|------|-----------------|
| `docx` | Yes | Yes | Yes | Tracked changes, redlining, comments, OOXML, templates |
| `xlsx` | Yes | Yes | Yes | Formulas, data validation, conditional formatting, pivots |
| `pptx` | Yes | Yes | Yes | Template-aware generation (slide masters), OOXML, thumbnails |
| `pdf` | Yes | Limited | Yes | Form filling, merging, extraction. No full content editing |

**Access**: Skills API (`/v1/skills`), Cowork, Claude.ai. Up to 20 skills per request. Model: a model supporting the code execution tool (current docs exemplify `claude-opus-5-5`).

## Layer 2: Anthropic Knowledge-Work Plugins

**Source**: [anthropics/knowledge-work-plugins][kw] (verified 2026-07-23 — 18 plugin directories, latest commit 2026-07-23)

18 official open-source plugins for business domain workflows (corrected from prior count of 11; actively maintained with automated SHA-pin bumps):

| Plugin | Domain | Office-Relevant Capabilities |
|--------|--------|------------------------------|
| **Finance** | Accounting, reporting | Journal entries, reconciliation, financial statements, variance analysis |
| **HR** | People ops | Offer letters, onboarding docs, performance reviews, compensation analysis |
| **Sales** | CRM, pipeline | Proposals, battlecards, pipeline reports |
| **Operations** | Process management | SOPs, process documentation, workflow templates |
| **Productivity** | Communication | Aggregates Slack, Notion, GitHub context |
| **Design** | Creative | Design briefs, asset specifications |
| **Engineering** | Development | Technical specs, architecture docs |
| **Enterprise Search** | Knowledge | Cross-platform document search |
| **Product Management** | Strategy/roadmap | PRDs, roadmap docs, OKR tracking |
| **Marketing** | Growth/content | Campaign briefs, content calendars |
| **Legal** | Compliance | Contract review, policy documentation |
| **Customer Support** | Service ops | Knowledge base articles, response templates |
| **Small Business** | SMB workflows | Business ops across functions |
| **Data** | Analytics | Data reports, dashboards, analysis docs |
| **Bio Research** | Life sciences | Research protocols, lab documentation |
| **Cowork Plugin Management** | Meta | Manage and configure Cowork plugins |
| **Partner-Built** | Various | Partner-contributed plugins |
| **PDF Viewer** | Document reading | PDF viewing and extraction |

**Install**: `claude plugin marketplace add anthropics/knowledge-work-plugins`

**Key insight**: These plugins combine document skills with domain expertise — the Finance plugin doesn't just create spreadsheets, it knows accounting conventions (journal entry format, P&L structure, reconciliation workflows). Serves both Cowork and Claude Code.

### claude-for-legal (Anthropic)

[anthropics/claude-for-legal][legal] (Apache-2.0 per its LICENSE; 10,330 stars, newest `main` commit 2026-07-23, earlier than the GitHub API's `pushed_at` of 2026-12-23; read 2026-12-25) is a separate Anthropic marketplace, "A suite of plugins for legal workflows". Its `marketplace.json` lists 13 plugins: one per practice area (commercial, privacy, product, corporate, employment, regulatory, AI governance, litigation, IP), plus `law-student`, `legal-clinic`, `legal-builder-hub` and `cocounsel-legal`. `commercial-legal` alone has 12 skills, among them NDA review, SaaS MSA review, vendor-agreement review, amendment history, renewal tracking and an escalation flagger. The Legal plugin in the table above covers the same domain in a single plugin.

A German-law community adaptation, Klotzkette/claude-fuer-deutsches-recht, and smaller ports for other jurisdictions are tracked in [CC-community-skills-landscape.md § Domain skills: legal](../../cc-community/CC-community-skills-landscape.md#domain-skills-legal).

## Adjacent: Claude app features (claude.ai, beta)

Not document skills, but claude.ai app features that have no other home in this corpus.

Office output, Motion and Dashboards (Anthropic [article][motion-article] and [support page][motion-support], both dated 2026-10-08, read 2026-12-03):

- **Claude Motion** turns content into short animated explainers; the support page's examples are an explainer for an all-hands, an animated chart for a board deck and a product walkthrough for customer onboarding. Beta on Team and Enterprise. Owners turn it on under Organization settings > Artifacts (on by default for Team, off for Enterprise). Each animation is code rather than the output of a video model ("It doesn't use a video generation model, so there's no generated footage and no AI-generated people."), so a word, number or timing can be changed directly; export is MP4. Users ask for an animation in chat or pick Motion from the Output menu; the article also shows `/motion` in the message box.
- **Dashboards** builds a live dashboard from a plain-language question over a connected data platform (BigQuery, Databricks, Snowflake and others) or a CRM such as Salesforce, and keeps it current as the data changes; clicking a number shows its query. Beta on paid plans.

Other app features, from the Claude changelog (entries [3D Builds][cl-3d] dated 2026-12-21 and
[Personal Finance privacy mode][cl-pf] dated 2026-12-18, both read 2026-12-29):

- **3D Builds** designs a 3D model from a description, photo, sketch or CAD file; the user refines it in chat or by
  hand, can run a simulation, or a stress test that gives an early estimate of where a part might bend or break (the
  changelog says to also test in real life anything that holds weight or affects safety), and gets parts and
  step-by-step instructions to build it. Export is STL or 3MF for 3D printing and STEP for other CAD software; Claude
  can also help build with other materials, including printable templates. Start it by asking for 3D Builds in a chat,
  or from Your library or Artifacts in the sidebar. Beta on Pro, Max and Ultra, on the web, desktop, iOS and Android.
- **Personal Finance privacy mode** hides balances in Personal Finance; chats are not hidden. On phones, while it is
  on, balances can be shown again by unlocking with Face ID or passcode (iPhone) or fingerprint or passcode (Android). Personal Finance itself is in beta on Pro, Max
  and Ultra in the US; privacy mode works on the web, desktop, Android 13 or later and the latest iPhone app.

## Layer 3: Community CC Skills

### claude-office-skills (tfriedel)

**Repo**: [tfriedel/claude-office-skills](https://github.com/tfriedel/claude-office-skills) (2026-03-26)

CC-native SKILL.md files for office document workflows. Mirrors the Anthropic skills pattern with added capabilities:

- OOXML editing (direct XML manipulation for precise formatting)
- Tracked changes and redlining
- Batch processing (multiple documents in sequence)
- Database-driven report generation
- CI/CD pipeline integration (automated document generation in builds)
- Python/JS validation scripts

**Maintainer note (2026-07-23)**: The repo's README states it was published before Anthropic made these skills public and now points readers to [anthropics/skills](https://github.com/anthropics/skills) (Layer 1) instead, since skills there may be getting updates. Treat this community repo as superseded by Layer 1 for OOXML work.

### ade-document-processing-skills (LandingAI)

**Repo**: [landing-ai/ade-document-processing-skills][ade-skills] (69 stars, MIT license, checked 2026-11-26)

Vendor-published agent skills teaching coding assistants to call LandingAI's own Agentic Document Extraction (ADE) API — a hosted document-AI service that parses complex real-world documents into structured Markdown/JSON without templates or ML training. The skills follow the Agent Skills convention (`SKILL.md` files) and cover parsing to Markdown, JSON-schema field extraction, page classification, and multi-document batch splitting, plus patterns for batch processing, Retrieval-Augmented Generation (RAG) preparation, and table stitching.

**Supported platforms** (per the repo): Claude Code, Cursor, Roo Code, and any agent following the Agent Skills convention.

**Install**: Claude Code plugin marketplace (`/plugin install`), or manual copy to `.claude/skills/` (project or global scope). The skills guide the agent to write Python/TypeScript code against ADE's REST API or official client libraries — this is a thin agent-skill wrapper around a vendor SaaS API, not a self-contained document-processing engine like Layer 1/2 above.

### ~~jezweb/claude-skills~~ (no longer office-document relevant)

Repo restructured (verified 2026-07-23) — its current README/description cover Cloudflare/full-stack scaffolding, Shopify, WordPress, and other dev tooling, with no `docx`/SheetJS/`pdf-lib`/`pptxgenjs` office-document-generation content remaining (confirmed via in-repo code search for those terms: zero hits). No longer a recommended option for serverless/CI document generation.

## Layer 4: MCP Servers for Document Operations

Standalone MCP servers enabling Claude Code (or any MCP client) to manipulate documents programmatically:

| Server | Formats | Key Capability | URL |
|--------|---------|---------------|-----|
| **Office-Word-MCP-Server** | DOCX | Word document creation/editing (archived, unmaintained since 2025-12-31) | [GongRzhe/Office-Word-MCP-Server](https://github.com/GongRzhe/Office-Word-MCP-Server) |
| **docx-mcp** | DOCX + PDF conversion | Word + PDF format conversion | [hongkongkiwi/docx-mcp](https://github.com/hongkongkiwi/docx-mcp) |
| **excel-mcp-server** | XLSX | Read/write with formulas | [negokaz/excel-mcp-server](https://github.com/negokaz/excel-mcp-server) |
| **excel-to-pdf-mcp** | XLSX/Numbers → PDF | LibreOffice-based conversion | [kmexnx/excel-to-pdf-mcp](https://github.com/kmexnx/excel-to-pdf-mcp) |
| **document-edit-mcp** | PDF + Word + Excel | Multi-format CRUD | [alejandroBallesterosC/document-edit-mcp](https://github.com/alejandroBallesterosC/document-edit-mcp) |
| **mcp-server-doccreator** | PDF, DOCX, PPTX, XLSX | Multi-format generation | ~~Git-Fg/mcp-server-doccreator~~ (repo removed) |

**When to use MCP servers vs built-in skills**: MCP servers give fine-grained programmatic control (specific API calls for cell operations, page manipulation). Built-in skills provide higher-level natural language interaction ("create an invoice spreadsheet"). Use MCP servers for automation pipelines; use skills for interactive work.

## Adoption Decision

| Use Case | Best Option |
|----------|-------------|
| Interactive document creation in Cowork | Built-in skills (`docx`, `xlsx`, `pptx`, `pdf`) |
| Domain-specific business documents | Knowledge-work plugins (Finance, HR, Sales) |
| CC CLI automation / batch processing | MCP servers + community skills |
| Complex OOXML manipulation | Built-in skills (Layer 1) — tfriedel/claude-office-skills's own maintainer now redirects here |

## Cross-References

- [CC-cowork-skills-api-workflows.md](CC-cowork-skills-api-workflows.md) — Skills API endpoints, skill type details, capability table
- [CC-connectors-overview.md](CC-connectors-overview.md) — Built-in connectors, including Microsoft 365
- [CC-business-api-integrations.md](CC-business-api-integrations.md) — Business APIs (accounting, CRM, payments) that feed into document workflows
- [CC-office-worker-workflows.md](../../cc-community/CC-office-worker-workflows.md) — End-to-end workflow patterns combining these capabilities

### Engine-layer view (added 2026-04-26 per #131)

For the Python-library landscape behind office-document generation (python-docx, python-pptx, openpyxl, docxtpl, WeasyPrint, ReportLab, Pandoc, Typst — including license/runtime trade-offs), see [doc-pipeline-engine / landscape/output.md](https://github.com/qte77/doc-pipeline-engine/blob/main/docs/landscape/output.md). This file covers the CC orchestration layer above those libraries.

## Sources

| Source | Content |
|---|---|
| [Anthropic skills][skills] | Official built-in document skills |
| [Knowledge-work plugins][kw] | 18 business domain plugins |
| [claude-for-legal][legal] | 13 legal plugins (`marketplace.json`), `commercial-legal` skills; licence, stars, `pushed_at` and newest `main` commit via the GitHub API (read 2026-12-25) |
| [Dashboards and Motion article][motion-article] · [Claude Motion support page][motion-support] | Motion and Dashboards: plans, beta status, admin setting, code-based animation, MP4 export (2026-12-03) |
| Claude changelog: [3D Builds][cl-3d] · [Personal Finance privacy mode][cl-pf] | 3D Builds inputs, simulation, exports, plans and platforms; privacy mode scope, unlock, plans, region and platforms (read 2026-12-29) |
| [claude-office-skills][office] | Community OOXML editing skills (maintainer now redirects to anthropics/skills) |
| [ade-document-processing-skills][ade-skills] | Vendor (LandingAI) agent skills for its ADE document-extraction API |
| [Office-Word-MCP-Server][word] | Word document MCP server (archived) |
| [excel-mcp-server][excel] | Excel MCP server |
| [document-edit-mcp][docedit] | Document editing MCP server |
| ~~mcp-server-doccreator~~ | Multi-format document generator (repo removed) |

[skills]: https://github.com/anthropics/skills
[kw]: https://github.com/anthropics/knowledge-work-plugins
[legal]: https://github.com/anthropics/claude-for-legal
[cl-3d]: https://claude.com/changelog/design-3d-parts-in-claude
[cl-pf]: https://claude.com/changelog/personal-finance-privacy-mode
[motion-article]: https://claude.com/resources/articles/dashboards-and-motion
[motion-support]: https://support.claude.com/en/articles/17454997-get-started-with-claude-motion
[office]: https://github.com/tfriedel/claude-office-skills
[ade-skills]: https://github.com/landing-ai/ade-document-processing-skills
[word]: https://github.com/GongRzhe/Office-Word-MCP-Server
[excel]: https://github.com/negokaz/excel-mcp-server
[docedit]: https://github.com/alejandroBallesterosC/document-edit-mcp
