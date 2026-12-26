---
title: KB cleaning, leads and owner-gated carry-over
status: approved
issue: "#1071"
created: 2026-12-25
updated: 2026-12-25
---

Tracking issue: #1071 (kept from plan 0023). Successor to
[plan 0023](2026-12-06-0023-trend-signals-security-synthesis-and-carryover.md): its open rows moved here with
their IDs and wording, so there is one live plan, and `make reconcile`, which reads only the newest plan, checks
all of it. Shipped rows, their history and the design notes for N185, N210 and N369 stay in plan 0023.

## Handoff (read first)

- **State, 2026-12-25:** 29 rows carried from plan 0023, six new rows (N457 to N462); N463 added 2026-12-26. Next free ID: N464.
- **Owner decisions, 2026-12-25:** a lean plan with grouped rows; lead details stay in the triage notes outside
  the repo. Owner-only ideas (model comparison, contacts, new projects, the website post, the release) are not
  rows here; they are asked about when due.
- **Order:** N458; N461, then N459 and N462 by topic; N451 once `lex.lab.i.ai.gov.uk` answers again (connection reset on 2026-12-25), then N452 and N455;
  N457; the other agent rows; N460 and N225 on their dates.
- **Rules:** one PR per topic, the owner's merge OK for each PR, and the merge pinned to the reviewed head commit.

## Source map

| Row | Files and functions | External references | First step once unblocked |
|---|---|---|---|
| N38 | This repo: `triage/kb-papers/arxiv-kb.jsonl`, `.github/scripts/build-kb-papers-feed.py` | `qte77/paperverse` plan 0001 lanes D and S1 to S3, and paperverse#187 | Run it in a paperverse session from that plan's handoff |
| 13-A5 | `.github/workflows/issue-triage.yaml` | `qte77/gha-issue-triage` | Once about 50 shadowed issues carry the shadow section, sweep `hi` against the labels |
| 13-O5 | None | The Codespace's devcontainer secrets | Owner rebuilds the Codespace |

Other carried rows have no source-map line.

## Remaining work

| Row | Item | Gate | Done when |
|---|---|---|---|
| N38 | paperverse: make the weekly real-feed sync mergeable, add `triage/kb-papers` as a source, one catch-up sync | agent in a paperverse session; owner for the GitHub App token (decided 2026-12-13 over `SYNC_PAT`; the workflow change, `paperverse#202`, merged 2026-12-14; the owner deferred the App setup on 2026-12-14 and again on 2026-12-15, and merges the weekly sync PR by hand until then) | The sync PR merges unaided; paperverse `main` holds every weekly file and `arxiv-kb.jsonl`; the deployed page shows them |
| N225 | Held leads `#588` (Originator, Serova, C3): still no first-party product evidence on the 2026-12-07 re-check. Last check on 2027-01-07 (owner 2026-12-15) | data | A vendor page, docs or repo describes the product; then add it per `#588`'s buckets. A lead without evidence on 2027-01-07 is dropped with a reason, and `#588` closes |
| N288 | Convergence checker over signal records: list the concepts that several distinct entities took up, from the records N286 defines | data: records from a producer; one hand-written example is not enough to run it on | A producer writes signal records, and the checker groups them by concept with a test |
| N322 | Repoint the Agent Map link in `microsoft-agent-stack-analysis.md`: the old Learn URL now redirects to an Agent 365 admin path that returns 404 (seen 2026-12-14; owner 2026-12-15: add the row, repoint later) | agent | The link points at the page's new live URL, or the row stays open until Microsoft publishes it |
| N415 | Tech radars as an adoption lens (owner, 2026-12-23, "Lens + enhance graph"): a pre-registered trial, with rules fixed before reading, of the Thoughtworks Technology Radar as an adoption signal for tools already in the corpus; name Zalando's tech-radar (MIT) and Thoughtworks' build-your-own-radar (AGPL-3.0) only as visualisation tools. Read the licenses and counts again when the row runs | agent | Open |
| ~~N417~~ | ~~Copilot coding agent price (owner, 2026-12-23, "Add as rows"): the GitHub Actions doc's agent comparison table gives "$10-39/mo" with no read date; re-read GitHub's own plans page and date the price, or drop it~~ | agent | Shipped in #1629 (dated plan range, with a footnote on GitHub's plans docs contradicting themselves about Free) |
| ~~N418~~ | ~~VS Code Copilot Chat plans (owner, 2026-12-23, "Add as rows"): the doc's subscription table is "as of 2026-06-16" and has no Max row; re-read GitHub's Copilot plans page and update the table with a read date~~ | agent | Shipped in #1629 (table read 2026-12-26, with Student and Copilot access rows; the Max row was already there) |
| N419 | Transports cross-links (owner, 2026-12-23, "Add as rows"): six docs mention Unix domain sockets or inter-process messaging without linking the agent transports and IPC landscape (`CC-community-reimplementations-landscape.md`, `CC-reverse-engineering-landscape.md`, `CC-vlm-screen-sharing-landscape.md`, `CC-agent-teams-orchestration.md`, `CC-cross-session-messaging-analysis.md`, `CC-tools-inventory.md`); add the link where the topic is discussed | agent | Open |
| N420 | A2A name (owner, 2026-12-23, "Add as rows"): docs spell the protocol both "Agent2Agent" and "Agent-to-Agent (A2A)"; use the name the A2A project's own site uses | agent | Open |
| N421 | Transports extras (owner, 2026-12-23, "Add as rows"): an SSE row, Codex's WebSocket transport and AP2 with FIDO, left out of N412; add each only where a first-party page states it, with read dates | agent | Open |
| N423 | Microsoft's own local agents from the matrix (owner, 2026-12-23, "Table + rows"): Clawpilot, Microsoft Scout, Foundry Local and the two VS Code extensions (AI Foundry, Windows AI Studio); say what each is from Microsoft's pages, and whether Microsoft Scout is the Scout that became Autopilot | agent | Open |
| N424 | OpenAI desktop apps from the matrix (owner, 2026-12-23, "Table + rows"): ChatGPT Classic, ChatGPT Desktop and Codex Desktop; what each is and how they differ, from OpenAI's pages | agent | Open |
| N425 | Matrix agents from Alibaba Cloud, Moonshot AI, Tencent and Z.ai (owner, 2026-12-23, "Table + rows"): Qwen Code Desktop and Qwen Studio (Alibaba Cloud), Kimi Work (Moonshot AI), QClaw (Tencent), ZCode (Z.ai); first-party pages only | agent | Open |
| N426 | Other uncovered agents from the matrix (owner, 2026-12-23, "Table + rows"): Buzz (Block), CoCo CLI and CoCo Desktop (Snowflake), Poe Desktop (Quora), LM Studio Bionic (Element Labs), Perplexity Desktop, Junie CLI (JetBrains), Droid CLI and Factory App (Factory); first-party pages only | agent | Open |
| N427 | Matrix names to confirm (owner, 2026-12-23, "Table + rows"): nanobot and ZeroClaw (the matrix's vendor is "Claw"), the matrix listing Cursor and Grok Build as separate agents after the announced rename, and Devin Desktop and Windsurf as separate agents after the rebrand | agent | Open |
| N431 | xQc's deleted Unreal Engine 5 snowboarding game and his AI agents (NDTV headline: "fires his AI agents") (owner, 2026-12-24, "Open all six rows"): facts from the two YouTube video transcripts first (the row also tests transcript fetching; a gap goes to polyfetch, not built here); the NDTV article is a secondary source; the Twitch, Kick and X channels are leads only; place where agent failure cases are covered | agent | Open |
| N434 | Claude product pages refresh (owner, 2026-12-24, "Open all six rows"): Duet, Tag, Claude Security and its Academy tutorial (settle "public beta" vs Enterprise), Claude Science, Managed Agents, Code Review and Claude Ship, read from their product pages and folded into the docs that already cover them; also the Haiku and Mythos product pages (carried from N433) | agent | Open |
| N439 | Data branch for dated source snapshots (owner, 2026-12-24, "Open a plan row"): decide and set up a branch that holds dated snapshots a monitor needs (feeds, pages), kept out of `main`'s docs and link checks | agent; owner for the branch rules | Open |
| N440 | Agent-built rewrites and their evidence (owner, 2026-12-24, "Rows for all leads", newsletter #1541): RSCode (VS Code in Rust, its own parity ledger, cost and issue figures, dated) into the frozen-original section of the legacy-migration doc, with a pointer from the disciplines doc; Rustify beside rust-anything; refresh fast-anything (now a profiler, v4; community tooling doc) and Agensh (stars, time and cost frontier; frameworks doc); state "done" that later reopens and the cost of triage after launch only if a first-party source says it | agent | Open |
| N441 | Agent testing and review evidence (owner, 2026-12-24, "Rows for all leads", #1541): web-agent-testers (new) and the mobile-agent-testers refresh (replay, web, Codex) in the community tooling doc, GitHub pull request artifacts (public preview, 2026-12-15) in the GitHub platform doc, Chrome DevTools MCP comments and its BSD-3-Clause / v1.17.0 refresh in the browser agents doc | agent | Open |
| N442 | Agent UX refresh (owner, 2026-12-24, "Rows for all leads", #1541): Freefall stars and version and OpenAI Skydive on Windows (2026-12-18) in the computer-use doc; exxperts memory now saves by itself with Undo, in the frameworks doc (flag the newsletter author's stated tie to it); the agent-skills simplify-ignore hook (placeholders on disk until Stop) in the community skills doc | agent | Open |
| N444 | Proofs for agent patches (owner, 2026-12-24, "Rows for all leads", #1541): Meta's code-proof skill (Lean 4; quick, flight and cert modes; what each report leaves unchecked; its licence bars ML training and evaluation use) in the agent code-analysis doc | agent | Open |
| N445 | Semantic and ontology layers for agents (owner, 2026-12-24, "Rows for all leads", #1541): Cube Core access policies (row and member level, in the open-source core); Databricks Unity Ontology (renamed from Genie Ontology 2026-12-16; drafts that a curator publishes; MCP endpoint) in the Genie doc and the Unity Catalog row | agent | Open |
| N446 | Small and local models (owner, 2026-12-24, "Rows for all leads", #1541): llmfit refresh (measured, community, calibrated and estimated speed labels; agent-turn sizing); Grad from PostHog's Gradiated (trains small routers and classifiers on traces, downloadable weights) in the decision-models doc | agent | Open |
| N451 | Document extraction and data labelling (owner, 2026-12-25): Docling, opendatalab/PDF-Extract-Kit (AGPL-3.0, last push 2025-01-03), RAGFlow (listed today in the frameworks landscape, not the SSOT), V7, Encord, Midship, Trellis (not the Trellis in the Ralph doc), natif.ai and DocFlow (the owner note seems to join two companies under that name) in the extraction SSOT; owner-note descriptions are unverified; check each is alive and apply the pruning rule | agent | Open |
| N452 | Agent interop and context plumbing (owner, 2026-12-25): Project NANDA (an MIT project per the owner note, unverified), agents.json from Wildcard (MIT, last push 2025-08-21), mcp-use (MIT) and uithub in the protocol docs; owner-note descriptions are unverified; check liveness and licences at source | agent | Open |
| N455 | Vertical and go-to-market AI vendors (owner, 2026-12-25, mostly 2025 notes): viz.ai, Siena AI, Listen Labs, DesignArena, useBear, Hypercubic, Everest, Lemma, Hightouch, FuseAI, Woz, bilds, crosslike, Forerunner, Karmen and Canny, plus rechecks of VibeFlow and GoWatch (already in the KB); owner-note descriptions are unverified; liveness first, then place each or route marketing ones to the GTM repo, with a reason for each drop | agent | Open |
| 13-A5 | Labels from `decide()` in issue triage at a measured threshold. Recount 2026-12-07: 7 issues carry the bot's shadow section (5 in this repo, 2 in `qte77/gha-issue-triage`); the 2026-12-05 figure of 13 was a search count that also matched PRs that only mention the heading | data | About 50 shadowed issues carry the shadow section; `hi` swept against the labels the existing triage set, and decided |
| 13-O5 | Stale `GH_TOKEN` from an expired secret mapping in the Codespace environment; the full fix is a container rebuild. `GITHUB_TOKEN` stays: the commit signer uses it | owner (deferred 2026-11-22, again 2026-12-02 and 2026-12-05) | Owner has rebuilt the Codespace |
| N457 | `make audit`: a report-only KB audit script (stdlib, built test-first) (owner, 2026-12-23, "Audit script only") | agent, around 2026-12-29 | The target and its tests are merged; it reports and changes nothing |
| ~~N458~~ | ~~KB facts (owner, 2026-12-25): GitHub Enterprise Cloud trial, data residency and managed users in `github-platform-capabilities-analysis.md`; facts the holiday usage promotion section of `CC-session-cost-analysis.md` still lacks (eligibility, plan switches, reset and expiry, guest pass); claude-for-legal dates in `CC-office-document-skills.md`. Facts only: no sign-up and no trial~~ | agent | Shipped in #1613 (Enterprise Cloud managed users, data residency and trial rows; holiday promotion eligibility, plan switches, reset and guest pass; claude-for-legal star count and commit dates), each checked at its first-party page |
| N459 | Leads from the inbox_2 screenshots of 2026-12-23 and 2026-12-25 (owner, 2026-12-25): one PR per topic, a reason for each lead left out | agent | Every lead is placed in the KB or closed with a reason |
| N460 | Deprecation rechecks due 2027-01-04 to 2027-01-08 | dated | Each recheck is done and the doc updated |
| ~~N461~~ | ~~Agent memory leads (owner, 2026-12-25): `huggingface/funes` and arXiv 2612.37536 (MemoraX), placed in the existing agent memory coverage~~ | agent | Shipped in #1614 (funes section in the CC memory tooling landscape; MemoraX in the agent frameworks landscape, figures checked against the paper PDF; both in the memory hub) |
| ~~N462~~ | ~~Leads from the seven inbox_2 screenshots of 2026-12-25 from 21:02 (owner, 2026-12-25)~~ | agent | Shipped in #1616 (quantization formats and where they run) and #1617 (SkillNet; single vs multi-agent comparison); the two agent memory leads went to N461 (#1614); FLiTo routed to agentic-cax-gauge (owner, 2026-12-25); the Grand Prix event page names no tracks or technologies, so no KB edit |
| N463 | Fold-ins (owner, 2026-12-26, "Rows for all leads"): check the claim that AGENTS.md works from Claude Code 2.1.281 on when telemetry is off; the ContextCon hackathon page and its HackerEarth post; yugabyte.com; five pasted notes that arrived only as placeholders; the inbox_2 folder | agent | The claim is checked at source, each lead is placed or given a reason, and the pasted notes are re-pasted or dropped by the owner |
