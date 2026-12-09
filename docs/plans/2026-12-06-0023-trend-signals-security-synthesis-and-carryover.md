---
title: Trend signals, security landscape synthesis and owner-gated carry-over
status: approved
issue: "#1071"
created: 2026-12-06
updated: 2026-12-09
---

Tracking issue: #1071 (kept from plan 0022). Successor to
[plan 0022](2026-12-05-0022-otel-falsify-enrich-and-carryover.md): its open rows moved here with their IDs,
so there is one live plan, and `make reconcile`, which reads only the newest plan, checks all of it. Shipped
rows and their history stay in plan 0022 and its predecessors.

## Handoff (read first)

**State on 2026-12-06:** v0.34.0 is released (N176, `#1284`). The owner asked for:

- trend signals from AI prediction markets, investor requests and GitHub Trending (N184, shipped in the PR
  that opens this plan), and whether GitHub Trending can be followed on a schedule (N186);
- an approach for strengthening, enriching and falsifying the security, analysis, evaluation, permission,
  runtime and harness coverage into one current landscape with best practices, certifications and
  governance (N185; the owner approved the default approach on 2026-12-06).

The owner dropped the history rewrite that was one of 13-O10's options (2026-12-06) and closed 13-O10 (2026-12-07). Next free row
ID: N234.

**State on 2026-12-07:** every agent row from N184 to N209 has shipped (the last were N206 in `#1318`
and N205 with N207 in `#1319`). The same day's monitor issues were triaged in their own PRs: the
newsletter (`#1323`), GitHub Trending (`#1324`), the bot outputs landed as signed commits (`#1325`) and the
Microsoft 365 docs drift (`#1326`).

**State on 2026-12-08:** N210 shipped in `#1332` (tier-3 review; its two blocking findings were fixed
before the merge), and its first run, a manual dispatch, filed `#1333`: 250 series, 862 open markets, all
of them kept in the state block. Also merged: the Microsoft 365 admin pages re-read (`#1328`), the media
skills index row (`#1329`) and the 2026-12-08 rxiv triage landed as a signed commit (`#1331`).

N203 ships on the recommended approach (owner reply "proceed", 2026-12-08).

Later on 2026-12-08 the owner's eight-item request and link batches shipped: N203 (`#1335`), N211
(`#1336`), N212 (`#1337`), the Kalshi baseline guard (`#1338`), N213 (`#1339`), N214 (`#1340`), N215
(`#1341`), N216 (`#1342`) and N217 (`#1343`). The owner approved widening the GitHub Trending monitor:
N218 (`#1344`) adds keyword queries on the repo name and description, with no star floor, since results
are already sorted by stars and capped at 100 per query. N219 (`#1345`) adds Lean FRO's AI projects with
teorth/analysis, onyx-robotics/onyx-agent and Bending Spoons' Q3 2026 cost per pull request. One owner question is open: where to keep dated
snapshots of monitored sources. The owner suggested a separate `data` branch, as in analyze-stock-kpi;
publishing there waits on a terms check per source. Recommended default (2026-12-08): the branch does not exist yet; when it does, it gets its own ruleset that blocks deletion and force-pushes and requires signed commits, not the `main` ruleset, whose pull-request and status-check rules would block the monitors' direct pushes.

**State on 2026-12-09:** N230 shipped (create an archive snapshot when no fresh capture exists). A re-read of the N212 M365 Maps leads with polyfetch and screenshots corrected two lead summaries (the E7 diagram's components, the AI development stack's layers); neither had reached the corpus, which uses M365 Maps for no fact. `qte77/polyfetch-scrape#327` closed on 2026-12-09, so N227 is now agent work.

The same day, N231 folded in five Product Hunt leads: two were added and three were dropped as off scope or failing the well-known filter.

N232 checked the owner's report of a basic Agent Map without E7 against Microsoft's pages; the service description lists the map as premium only. The same day's lead No-Spy (Mitosis Labs, already covered in `mitosis-cortex-analysis.md`) was assessed and not added: a closed, sign-up-gated Mac security app released 2026-12-01 whose agent angle is an optional local MCP server, which fails the well-known filter. N233 then added the Agent Map details, Graph access and Global Secure Access for agents from Learn.

**Next, in order:** N229 (bring the two older archive citations under the N228 rule), then N227. The other open rows wait on the owner or on data: N225 (held leads),
N199 (copies of the posts), N38 (the `SYNC_PAT` secret), 13-O5 (container rebuild) and 13-A5 (threshold
data).

**How to run:** one worktree and branch per row from `origin/main`; strike the row in the PR that ships
it; merges one at a time (bring the branch up to date, diff link-check failures against `main`, merge
pinned to the head commit, confirm MERGED, delete the worktree and both branches).

**Stop when:** every agent row has shipped, or the owner pauses the arc. The other rows wait on the owner
or on data; their defaults are in
[plan 0020 § Owner decisions](2026-12-01-0020-gold-set-refresh-and-carryover.md#owner-decisions).

**Watch-outs:**

- **Market figures and star counts are dated readings.** Every figure carries its read date; for markets,
  the settlement source comes from Kalshi's API record, not from a front end.
- **Absence claims:** check a site's navigation, docs and GitHub organisation before writing "no X".
- **CI link check:** a failure counts only if it is in the PR's diff or still fails a local recheck. No
  excludes without the owner.
- **Never write operator commands into repo files:** merge-bypass flags, token-unsetting wrappers and local
  absolute paths.

## Source map

| Row | Files and functions | External references | First step once unblocked |
|---|---|---|---|
| N184 | `docs/non-cc/reference/ai-trend-signals-landscape.md`; `docs/non-cc/README.md`; `docs/_topics/evals-benchmarks.md` | Kalshi help and API docs; EVDESK; Polymarket and Manifold; YC RFS; Sequoia; GitHub Trending, search API and Acceptable Use Policies | Shipped |
| N185 | `docs/sdlc-lcm/agent-code-analysis-landscape.md`, `docs/sdlc-lcm/ai-security-governance-analysis.md`, `docs/sdlc-lcm/agent-evaluation-metrics-landscape.md`, `docs/sdlc-lcm/ai-certifications-landscape.md`; `docs/_topics/security.md` | Vendor docs (Wiz and other CNAPP/ASPM vendors, DAST tools, Joern); EU AI Act text; benchmark papers and repos | Shipped (both waves) |
| N186 | New `.github/workflows/` monitor and script under `.github/scripts/` with tests; pattern: `link-rot-monitor.yaml`, `newsletter-reminder.yaml` | GitHub repository search API | Shipped |
| N187 | `docs/non-cc/protocols/agent-observability-methods-analysis.md` only | Each platform's own docs and releases | Shipped |
| N189 | `docs/sdlc-lcm/agentic-engineering-disciplines-landscape.md` §1; `docs/_topics/context.md` | <https://www.langchain.com/blog/context-engineering-challenges-late-2026> | Add the paragraph after the ladder table |
| N190 | `docs/sdlc-lcm/software-factory-landscape.md` | <https://adamtornhill.substack.com/p/dark-software-factories-before-you> | Read the article first-party, then decide what to add |
| N191 | `docs/non-cc/frameworks/agent-frameworks-infrastructure-landscape.md` §1 "Agent session runtimes" | <https://aws.amazon.com/blogs/opensource/introducing-infinity-a-runtime-for-extreme-agent-concurrency/>; <https://github.com/hydro-project/infinity> | Read the post and the repo README and LICENSE; the 75,000-agent figure is the post's own benchmark |
| N192 | `docs/sdlc-lcm/agentic-ai-vulnerability-landscape.md` "Policy engines" row of the guardrail table | <https://www.openpolicyagent.org/docs>; <https://kyverno.io/docs/>; <https://www.conftest.dev/>; CNCF project pages | Replace "OPA … not checked here" with checked facts; Conftest's LICENSE file is an Apache-2.0 header only |
| N193 | `docs/sdlc-lcm/agent-code-analysis-landscape.md` §2, next to garak | <https://github.com/microsoft/PyRIT> (the `Azure/PyRIT` repo is archived) | Read the README and LICENSE |
| N194 | `docs/cc-native/plugins-ecosystem/CC-business-api-integrations.md` "Manufacturing and industrial" table | Each vendor's own MCP page: Infor, Autodesk Fusion Data, Siemens WinCC OA, AVEVA (announced only), Poka, 3DEXPERIENCE | Several were read only as search snippets; read each page before adding a row; post counts stay out |
| N195 | `docs/sdlc-lcm/agentic-engineering-disciplines-landscape.md`, `docs/sdlc-lcm/software-factory-landscape.md`, `docs/sdlc-lcm/agent-silent-failure-taxonomy-analysis.md` | <https://kevinferron.com/lab/agent-neuron/business-like-a-video-game>; <https://github.com/overfocus/agent-neuron> | Practitioner source (one author; 2 stars as of 2026-12-06): concepts only, run numbers labelled unverified |
| N196 | `docs/non-cc/coding-agents/cursor-analysis.md`, `docs/non-cc/coding-agents/coding-agents-comparison-landscape.md` | <https://cursor.com/changelog>; <https://docs.grok.com/> | Read the changelog entry and the Grok Build docs first-party |
| N197 | `docs/sdlc-lcm/lcm-spec.md`, `docs/sdlc-lcm/sdlc-spec.md` | NIST-hosted AI RMF to ISO/IEC 42001 crosswalk (draft numbering) | `git grep -n 'A\.[0-9]' -- docs/sdlc-lcm/*-spec.md`, then name each control by topic |
| N38 | This repo: `triage/kb-papers/arxiv-kb.jsonl`, `.github/scripts/build-kb-papers-feed.py` | `qte77/paperverse` plan 0001 lanes D and S1 to S3, and paperverse#187 | Run it in a paperverse session from that plan's handoff |
| 13-A5 | `.github/workflows/issue-triage.yaml` | `qte77/gha-issue-triage` | Once about 50 shadowed issues carry the shadow section, sweep `hi` against the labels |
| 13-O5 | None | The Codespace's devcontainer secrets | Owner rebuilds the Codespace |
| 13-O10 | None (fixes shipped in `qte77/ldnmxx-hack` and `qte77/qte77.github.io`) | The owner's private checklist | Owner closes the checklist |
| N126 | `docs/sdlc-lcm/ai-certifications-landscape.md` | `qte77/agentic-job-offer-to-application-kit#544` (open, deferred) | Read the fields #544 lists |
| N127 | None yet | `qte77/agentic-job-offer-to-application-kit#544`, `#545` (open, deferred) | Wait for ajoa's aggregates |
| N175 | `docs/sdlc-lcm/agent-code-analysis-landscape.md` § Not included (everystate row) | The everystate repo (`gh api`: stars, push date, releases) and any named users | Re-check pruning criterion 3 |

## N185 approach (approved by the owner on 2026-12-06)

Use the enrich-topic mode of the `adding-research-source` skill, in two waves.

- **Wave 1, three lanes on separate files:**
  - (A) the code analysis landscape: cloud and application security posture platforms (Wiz and its
    peers), a DAST table next to SAST, code property graphs, and the stale facts the gap survey found;
  - (B) the security governance analysis: an EU AI Act section, control IDs checked at source, and what
    SOC 2 audits ask of agent deployments;
  - (C) the evaluation metrics landscape: a security benchmark table and a cross-agent permission
    enforcement matrix.
- **Wave 2:** one synthesis landscape in `docs/sdlc-lcm/` that links the wave-1 sections, runtimes and
  harnesses, and maps certifications to controls, with a row in the security hub.
- Two falsification passes per wave; the `refresh-docs` workflow on any doc the gap survey found lagging.

## N210 design: Kalshi AI-market watch (built 2026-12-08 after the owner replied "proceed" to the recommended build)

- **What:** a weekly scheduled read of Kalshi's public market-data API (no authentication, per the quick
  start cited in `ai-trend-signals-landscape.md`) for the AI contracts that doc tracks, filing or updating
  one issue, like `gh-trending-monitor`.
- **Scope:** series in the API's AI-related categories and tags (the tags-by-category endpoint answered on
  2026-12-07); the full series list is over 10 MB, so filter by category before listing markets.
- **Per market:** title, close date, last price, volume and `settlement_sources` from the API record,
  never from a front end; the previous run's prices are kept in the issue body to report moves.
- **Failure handling:** a known exit code for "nothing new" and one for "new items"; any other code, a
  rate-limit reply or an empty category fails the run with a warning.
- **Gate:** owner approval to build; tier-3 review (new workflow and network calls); TDD for the script.
- **As built:** categories Science and Technology and Companies; series kept when tagged `AI`, `AI Labs` or
  `AI Indices` (read from the tags-by-category endpoint on 2026-12-08; the Politics `AI` tag is left out);
  moves of 0.05 or more in the last price; settlement sources shown as name and host (in code spans), never as links; retries on 429, 5xx and
  network errors; warns when the state block drops markets or the previous state is unreadable.

## Remaining work

| Row | Item | Gate | Done when |
|---|---|---|---|
| ~~N184~~ | ~~AI trend signals: prediction markets, investor requests, GitHub Trending (owner 2026-12-06)~~ | agent | Shipped in this PR: new reference landscape with a dated snapshot, index row and evals-benchmarks hub row |
| ~~N185~~ | ~~Security, analysis (SAST, DAST, repo graphs), evaluation, permission enforcement, runtime and harness coverage as one current landscape with best practices, certifications and governance (owner 2026-12-06)~~ | agent (approach approved 2026-12-06) | Shipped: wave 1 in #1295 (code analysis), #1296 (governance) and #1297 (evaluation and permissions); wave 2 in #1298 (the lifecycle synthesis `agent-security-lifecycle-landscape.md` with hub, index and glossary rows), 2026-12-07; two falsification passes per wave |
| ~~N186~~ | ~~Weekly GitHub trending monitor through the search API, filing an issue like the link-rot monitor~~ | agent (tier-3 review: new workflow and token) | Shipped in #1292: `gh-trending-monitor` with tests (new repos per AI topic this week; stars gained since the last run, state in the issue body); its first run (dispatched 2026-12-07) filed `#1293` |
| ~~N187~~ | ~~Refresh the observability methods doc against first-party sources~~ | agent | Shipped in this PR: two `refresh-docs` passes; Neptune and Weave status notes, Phoenix, MLflow, Gemini CLI and Logfire facts, moved URLs; listicle-only AgentOps and LangSmith figures marked unverified; `validated_links_on` 2026-12-07 |
| ~~N188~~ | ~~arXiv 2612.05071: how many LangGraph "multi-agent" systems are agents (inbox_2 batch 2)~~ | agent | Shipped in this PR: section in `workflow-frameworks-landscape.md` and a harness hub row |
| ~~N189~~ | ~~LangChain, "New context engineering challenges in late 2026" (2026-11-02): standard practices vs open problems (inbox_2 batch 2)~~ | agent | Shipped in this PR: paragraph in `agentic-engineering-disciplines-landscape.md` §1 and a context hub row, labelled vendor opinion |
| ~~N190~~ | ~~Adam Tornhill, "dark software factories" (Substack): extend `software-factory-landscape.md`~~ | data | Shipped in this PR: subsection in `software-factory-landscape.md` from an owner-supplied copy (the site returns 403 to fetchers), labelled practitioner opinion |
| ~~N191~~ | ~~"Infinity" agent runtime (`hydro-project/infinity`, Apache-2.0 per its repo; AWS open-source blog post): a paragraph in the agent session runtimes section (owner LinkedIn links, 2026-12-06)~~ | agent | Shipped in #1303 (2026-12-07): own subsection after herdr and Zeron (it hosts agents written against its API, not coding-agent CLIs), from the AWS post and the repo README, LICENSE.txt and releases; long-running hub row |
| ~~N192~~ | ~~Policy engines beyond Cedar: OPA, Kyverno, Conftest in the guardrail comparison (from a governance-as-code post)~~ | agent | Shipped in #1300 (2026-12-07): the Policy engines row names OPA, Kyverno and Conftest with language, runtime, CNCF level and licence read first-party; hub rows unchanged |
| ~~N193~~ | ~~PyRIT (Microsoft, MIT) next to garak in dynamic analysis~~ | agent | Shipped in #1301 (2026-12-07): entry next to garak with README, LICENSE (MIT), latest release and the archived `Azure/PyRIT` repo read first-party |
| ~~N194~~ | ~~Manufacturing MCP servers: vendor-official servers missing from the N183 table (Infor, Autodesk, WinCC OA; AVEVA announced)~~ | agent | Shipped in #1305 (2026-12-07): Infor, Autodesk Fusion and WinCC OA rows from each vendor page or repo read first-party; AVEVA marked announced only from its 2026-05-20 release; Poka and 3DEXPERIENCE stay out (no dedicated server page read) |
| ~~N195~~ | ~~Practitioner notes from Kevin Ferron's agent-neuron write-up: share of run time spent waiting, loop-to-graph layering, a timeout-mismatch failure example (low priority)~~ | agent | Shipped in #1308 (2026-12-07): the timeout-mismatch example added to the silent-failure taxonomy as a practitioner source. Dropped: the 58% figure, which measures the author's own waiting in one run, not agent run time; the loop-to-graph layering, which is quoted from another author and was not checked at source |
| ~~N196~~ | ~~Cursor is now Grok Build: the cursor.com changelog banner says so and `cursor.com/docs` redirects to `docs.grok.com` (read 2026-12-07); refresh the Cursor analysis and the coding-agents comparison~~ | agent | Shipped in #1302 (2026-12-07): rename section in the Cursor analysis (what carried over, observed redirects, what is unconfirmed), a note in the comparison landscape, and the non-cc index row. The other ~35 Cursor mentions in the corpus are dated reads of Cursor and stay as written |
| ~~N197~~ | ~~ISO/IEC 42001 control IDs in `lcm-spec.md` and `sdlc-spec.md` (for example A.6.4, A.6.6, A.7.3) were never checked; the governance analysis now names controls by topic (#1296)~~ | agent | Shipped in #1299 (2026-12-07): topic names from the NIST-hosted crosswalk (FDIS titles) replace the IDs in both specs and the sdlc-lcm index line |
| ~~N198~~ | ~~Narrow the AgentOps and LangSmith "not in docs" wording in `agent-observability-methods-analysis.md` to what was checked~~ | agent | Shipped in #1306 (2026-12-07): AgentOps figures traced to the agentops.ai homepage (absent from the README and two docs pages); the LangSmith note names three docs pages and the SDK README, none with an overhead claim, all read 2026-12-07 |
| N199 | Four more posts on Adam Tornhill's Substack (the welcome post; controlling the uncertainty machine; compressed cognition; coding is dead but it still smells), owner links 2026-12-07 | data: all five URLs, including the profile page, returned HTTP 403 to fetchers on 2026-12-07; needs owner-supplied copies, as for N190 | Each post's claims checked and folded into the docs they fit, or dropped with a reason |
| ~~N200~~ | ~~Microsoft 365 security tooling: Maester (`maester.dev`, `maester.cloud`, `maester365/maester`), Microsoft365DSC (`microsoft365dsc.com`, `Microsoft365DSC/Microsoft365DSC`) and `securigeek/M365-Investigation-Toolkit` (owner links 2026-12-07)~~ | agent | Shipped in #1307 (2026-12-07): Maester and Microsoft365DSC in a new section of the Microsoft agent stack analysis, facts from each site, README, LICENSE and `gh api`; M365-Investigation-Toolkit under Not included (pruning rule) |
| ~~N202~~ | ~~Basalt (`jesdga95/basalt`, MIT), owner link 2026-12-07~~ | agent | Shipped in #1311 (2026-12-07): a bullet in `kv-cache-serving-landscape.md` § Edge MoE serving with state reuse, with Strata (the project it forks); no speed figures used |
| ~~N201~~ | ~~OpenWorker (`andrewyng/openworker`, MIT), owner link 2026-12-07~~ | agent | Shipped in #1310 (2026-12-07): new `docs/non-cc/agents/openworker-analysis.md` from the README, LICENSE and `gh api`; index and hub rows |
| ~~N203~~ | ~~AI-assisted infrastructure: monitoring, infrastructure-as-code (Terraform, Ansible, Bicep) and hypervisor or hosting (Hetzner, OVHcloud and similar) MCP servers and agent integrations, starting from Netdata (owner 2026-12-07)~~ | agent | Shipped in this PR (2026-12-08): a section in `CC-business-api-integrations.md` with twelve rows (vendor servers read first-party, community servers only where no vendor server was found: Hetzner, Proxmox, VMware), three falsifier passes, and a `plugins` hub row |
| ~~N204~~ | ~~Agent runtimes and durable execution: strengthen with Restate (`restate.dev`, `restatedev/restate`) and a current comparison of the widely adopted runtimes (owner 2026-12-07)~~ | agent | Shipped in #1315 (2026-12-07): `workflow-frameworks-landscape.md` § Durable execution, a 12-runtime comparison (license, hosting, durability model, agent frameworks named, human-in-the-loop wait, billing unit) from each vendor's docs and `gh api`; `_topics/long-running.md` row |
| ~~N205~~ | ~~AI assistants in self-hosted collaboration suites: Nextcloud Assistant and AI as a Service, OpenCloud, ownCloud; owner links include two third-party comparisons (owner 2026-12-07)~~ | agent | Shipped in #1319 (2026-12-07): agentic-enterprise-os-landscape § Microsoft 365 alternatives and their AI assistants, self-hosted suites subsection (Nextcloud Assistant, Context Agent, AI as a Service backends; OpenCloud and ownCloud: no assistant found, MCP bridges); nextcloud.com and owncloud.com unreachable, prices marked not read |
| ~~N206~~ | ~~Smaller cloud vendors as AWS, GCP and Azure replacements for AI work: re-check Infomaniak, add OVHcloud, Scaleway, IONOS, STACKIT, Hetzner (models, prices, OpenAI-compatible APIs, data location claims) (owner 2026-12-07)~~ | agent | Shipped in #1318 (2026-12-07): CC-model-provider-configuration § EU-hosted OpenAI-compatible inference providers (OVHcloud, Scaleway, IONOS, STACKIT, Hetzner; Infomaniak re-read, unchanged); Mistral left out (no per-model price table); certification detail and OVHcloud AI Agents (Labs) left as routing notes |
| ~~N207~~ | ~~Microsoft 365 competitors: where Google Workspace, AWS, Zoho, Proton, Infomaniak kSuite, Nextcloud, OpenCloud, ownCloud and EU suites overlap with Microsoft 365 and Copilot (owner 2026-12-07)~~ | agent | Shipped in #1319 (2026-12-07): overlap matrix in the same section (Microsoft 365 reference row, Google Workspace, Zoho, Proton, Infomaniak kSuite, Nextcloud, OpenCloud, ownCloud, openDesk, La Suite); AWS not a row (WorkMail end of support 2027-03-31; AWS Quick is no mail suite) |
| ~~N208~~ | ~~Fold in the peer session's Microsoft 365 configuration-tool findings: Maester Cloud, Microsoft365DSC 2.x and TCM, broader posture tools (owner 2026-12-07)~~ | agent | Shipped in #1314 (2026-12-07): `microsoft-agent-stack-analysis.md` § Checking agent configuration, each fact re-read first-party (`gh api`, READMEs, maester.cloud); unchecked vendors left out |
| ~~N209~~ | ~~Standing rule for paywalled standards: catalogue page, first-party crosswalks marked with their draft numbering, controls by topic (owner "do recoms" 2026-12-07)~~ | agent | Shipped in #1316 (2026-12-07): CONTRIBUTING § Source Citation Rules |
| ~~N210~~ | ~~Kalshi AI-market watch: a weekly read of the public market-data API for the AI contracts in `ai-trend-signals-landscape.md`, filing an issue (design in § N210 design)~~ | agent | Shipped in #1332 (2026-12-08) with 23 module tests; the first run, dispatched by hand, filed `#1333` with settlement sources from the API record |
| ~~N211~~ | ~~Vendor reference diagrams, like the M365 Maps navigation aid, for the other agent stacks in the KB: AWS, Google Cloud, Salesforce, IBM, Oracle, Alibaba Cloud (owner 2026-12-08)~~ | agent | Shipped in this PR (2026-12-08): one navigation-aid line each for AWS, Google Cloud, Salesforce, IBM and Oracle, all first-party pages. Skipped: Alibaba Cloud (no first-party agent diagram in the searched scope), icon kits, and third-party sites (none widely used found) |
| ~~N212~~ | ~~Clarify and enrich the Microsoft agent landscape from the owner's M365 Maps, Agent 365, Intune and Defender links (owner 2026-12-08)~~ | agent | Shipped in this PR (2026-12-08): Defender local-agent discovery now GA (was "announced, not shipped"), what Defender adds with Agent 365, policy templates and the Tools page, the Copilot tier labels, the M365 Maps line corrected (it states it does not represent Microsoft; no public source repository of the current site), the MSPortals.io line corrected (it names its owner and says it is not Microsoft-endorsed), duplicated price lines in the Copilot doc replaced by a pointer. Left out: Intune Copilot and Defender Vulnerability Management (security operations, not agent building or governance), Agent Framework lineage (already in the frameworks landscape), M365 Maps facts (navigation aid only) |
| ~~N213~~ | ~~Fold in the owner's portal and certification links (msportals.io, msfthub.com and mscerts/hub, LPI) and assess similar offers for other vendors (owner 2026-12-08)~~ | agent | Shipped in this PR (2026-12-08): AI certifications landscape gains Linux Foundation SAIA and Salesforce Agentforce Specialist rows; AWS AI Business Strategist, Google Generative AI Leader and CNCF KAIA/CKIE read and dropped for naming no agent topic; Oracle unreachable; LPI has no AI credential, so nothing added; a tracking note names the Microsoft Learn Catalog API (documented as planned for deprecation) and msfthub.com as a discovery aid. The MSPortals.io owner correction shipped in N212. |
| ~~N214~~ | ~~AWS IAM Credential Broker (preview) for outbound credentials of agents on other AWS compute (owner screenshot lead 2026-12-08)~~ | agent | Shipped in this PR (2026-12-08): `aws-agent-stack-analysis.md` § Identity and IdP integration and a pointer in `agent-identity-auth-landscape.md`, every fact from the IAM User Guide pages |
| ~~N215~~ | ~~Hugging Face harness adapters (a LoRA trained per agent harness) as a third harness direction (owner screenshot lead 2026-12-08)~~ | agent | Shipped in this PR (2026-12-08): `CC-agentic-harness-patterns-analysis.md` § Minimal Harness and Generated Harness Papers plus the harness hub row; quotes checked against the post |
| ~~N216~~ | ~~Refresh codebase-memory-mcp facts from the owner's link batch (owner 2026-12-08)~~ | agent | Shipped in this PR (2026-12-08): `CC-code-tooling-landscape.md` section refreshed from the README and releases API (stars, release, grammars, sourced token claim, test selection, CBM Lens); two stale rows in `CC-community-tooling-landscape.md` corrected |
| ~~N217~~ | ~~Concepts and tactics from the owner's GitHub link batch: vouch, BBuf serving skills, exotic-s4; drop google-ai, r3, gemini-pstack, teorth/analysis (owner 2026-12-08)~~ | agent | Shipped in this PR (2026-12-08): vouch in `github-platform-capabilities-analysis.md`, BBuf pack in `CC-community-skills-landscape.md` plus a skills hub row, exotic-s4 in `agentic-engineering-disciplines-landscape.md`; the four drops are listed with reasons in the PR |
| ~~N218~~ | ~~Widen the GitHub trending monitor with name/description keyword searches (agent, llm, mcp, claude)~~ | agent | 18 searches a run; live dry run 2026-12-08 tracked 1,206 repos, state block 37,388 chars |
| ~~N219~~ | ~~Lean FRO AI projects + teorth/analysis, onyx-robotics/onyx-agent, Bending Spoons Q3 2026 cost per PR (owner items 4 and 6)~~ | agent | three docs extended, claims falsified at source 2026-12-08 |
| ~~N220~~ | ~~Keep the four credentials dropped on 2026-12-08 (AWS AIB-C01, Google Generative AI Leader, CNCF KAIA and CKIE) as dated status rows (owner 2026-12-08)~~ | agent | four rows with read date and status; the re-read found Google's exam guide does name agent tooling |
| ~~N221~~ | ~~Re-falsified drops, part 1: includes (owner ask 2026-12-08)~~ | agent | Shipped in this PR: Datadog Ephyra in the test-eval landscape (upstream-linked bug list as first-party measured benefit); PLE as a metric in the evaluation-metrics landscape; Plandex and MetaMCP as dated stale lines (D8); Pax refreshed (pydantic-ai-pax 0.79.0, beta) and Apple's macOS 27 `fm` command in the frameworks landscape; Restate Harness on the owner's word in the workflow-frameworks landscape; reassess triggers on the Not-included rows this PR touches (backfill of the rest: N223) |
| ~~N222~~ | ~~Re-falsified drops, part 2: drop records with reasons and reassess triggers (owner ask 2026-12-08)~~ | agent | Shipped in this PR: Not-included rows with failed criterion and a closing "Reassess:" trigger for Ratchet, Relate, UltraTerminal and SynthCorp; WikiSkill, Skill++ and AutoTailor rows refreshed; Frontier Tuning dated as private preview; triggers on the drop rows this PR touches; CONTRIBUTING pruning rule now requires the trigger (owner rule 2026-12-08). Truss stays an entry in the engineering-disciplines landscape, so it gets no drop row. Drops with no fitting doc, recorded here (re-checked 2026-12-08): mini-AGI (volotat, 1,332 stars, MIT) is off scope, a continual-learning language model, not an agent tool (Reassess: a documented agent use); tla-diagram (37 stars, no licence asserted) and agentest (the name matches two repos, 67 and 77 stars) fail criterion 3 (Reassess: 1,000 stars, a named independent user, or a first-party measured benefit); rust-blender-mcp (986 stars, created 2026-12-03, five releases) fails criterion 3 on a self-benchmark only (Reassess: an independent benchmark or a named user); RightNow-Mini fails criterion 3, its card's results being self-reported on 100 random SWE-bench Verified tasks run "in one day, on one machine" (Reassess: an independent evaluation); pplx-embed-v2-late (MIT) is off scope, a late-interaction retriever with model-card ViDoRe v3 scores (Reassess: a documented agent-retrieval use); TreeFlex (arXiv 2610.20334) fails criterion 1, with no code in its HTML, on Hugging Face or in a GitHub search (Reassess: a code release); the Poka and Dassault 3DEXPERIENCE MCP servers fail criterion 1, with no first-party MCP page found by web search (Reassess: a vendor docs page) |
| ~~N223~~ | ~~Backfill a closing "Reassess:" trigger, tied to the failed criterion, on every `## Not included` row that lacks one (rule added in N222)~~ | agent | Shipped in this PR: 110 rows in 32 docs gained a trigger, standard per failed criterion (criterion 1: a public, usable release, or an official code release for papers; 2: a commit or release in the last 12 months; 3: 1,000 stars, a named independent user, or a first-party measured benefit) and row-specific where the reason names no criterion (deferred rows: the page read first-party; source rows: a primary source) |
| ~~N224~~ | ~~GitHub Trending report `#1293` (run 2026-12-07): triage the held in-scope candidates from `#1324` (agy-fast, 100x-engineer-skill, opengame, three video-skill repos) and the week's new repos, starting with sculta~~ | agent | Shipped in this PR: video-shotcraft, rea-video, lemo-opuscar and opengame added under Media skills and 100x-engineer-skill as its own entry in the skills landscape, each with an adoption check (all pass the pruning rule on stars; benefits are self-measured or absent, and the entries say so); agy-fast added as a community add-on in the Antigravity analysis. Held in `#1293`: sculta and HKUDS/Game-Anything, under a week old on 2026-12-08 (the `#1324` precedent). Reassess: the next weekly trending run. Not added: the week's other new repos are under 1,000 stars or lure-pattern forks, and one listed Blender add-on repo returns 404 |
| N227 | Fetch instructions use `uv run --directory <clone>`, which makes the polyfetch clone the working directory, so relative `-o` paths leave scrape files in the clone (seen 2026-11-26, 11-29, 12-03 and 12-07). Fix at the source first: `qte77/polyfetch-scrape#327` (owner 2026-12-08: track there instead of changing this repo now), then switch CONTRIBUTING and the adding-research-source skill to `uv run --project <clone>` | agent | `#327` closed with USING.md recommending `--project`; then both files here say `--project` |
| N225 | Held leads `#588` (Originator, Serova, C3): still no first-party product evidence on the 2026-12-07 re-check | data | A vendor page, docs or repo describes the product; then add it per `#588`'s buckets |
| ~~N228~~ | ~~Owner rule 2026-12-09: archived copies are a fallback only, and an archive used in place of a blocked live page must not serve older data; apply it to `ai4trade.ai/SKILL.md`, timing out since 2026-12-07 (`#865`)~~ | agent | Shipped in this PR: the rule is in CONTRIBUTING § Research Workflow; the AI-Trader doc keeps its live link and adds the 2026-12-03 capture, with every claim re-checked against it on 2026-12-09 (skill paths, simulated cash, points, heartbeat events, auth, API base, tracks, sub-skills, and the absence of a licence, company, repo, or Claude Code/Codex/Cursor mention) |
| N229 | Apply the N228 rule to the two archive citations already in the corpus. `mitosis-cortex-analysis.md` cites only a 2026-10-12 capture of `verginglabs.com` because the live site returned 404 on 2026-11-02, but the live site answers again on 2026-12-09. `agentic-engineering-disciplines-landscape.md` reads the Design Council double-diamond page through a 2026-01-12 capture, older than its last check | agent | Each doc either cites the live page again (claims re-checked there) or keeps the live URL beside its latest capture, with the capture date on the claim |
| ~~N230~~ | ~~Owner decision 2026-12-09: when every polyfetch-scrape tier fails and no capture is fresh enough, create an archive snapshot and cite it~~ | agent | Shipped in this PR: CONTRIBUTING's archived-copies bullet gains the snapshot step, limited to public pages, with `qte77/polyfetch-scrape#332` tracking automation |
| ~~N231~~ | ~~Fold in the 2026-12-09 Product Hunt leads (owner ask)~~ | agent | Shipped in this PR. Pax's 2026-12-09 delta (0.80.0, Alpha classifier, everything-is-a-plugin, default no-sandbox and no-approval warning) is in the agent-frameworks landscape. Mistral Multimodal Embed (Clipstral) is in the on-device semantic search landscape's multimodal section. Dropped: MyClaw (a paid hosted service with no docs, repository or licence found), Xiaomi-Lens-0 (a segmentation VLM whose card does not mention agents, about 2.2k downloads a month), Wizstar R1 (closed video generation, no agent angle) and a sponsored listing for a messaging product |
| ~~N232~~ | ~~Falsify "Agent Map needs E7" (owner ask 2026-12-09: a basic map exists without E7)~~ | agent | Shipped in this PR. The claim held: the Agent 365 service description marks the Agent Map as premium only, and no Microsoft page documents a basic map; standalone Agent 365 also unlocks it. The analysis now lists core versus premium capabilities and narrows the registry page's E7-or-A365 prerequisite to the risk signals it is written under |
| ~~N233~~ | ~~Agent 365 enrichment from the Learn pages linked in the M365 Maps Agent 365 diagram (owner yes 2026-12-09)~~ | agent | Shipped in this PR: Agent Map details (clusters, summary cards, actions, export, the 4,000 limit stated two ways, Single Agent Map preview), Graph access via the package management API, and Global Secure Access for Copilot Studio agents, all from Learn pages read 2026-12-09 |
| ~~N226~~ | ~~Apply the 2026-12-08 re-check of pages that had been blocked: Mistral's pricing page and Nebius' public model catalogue are now readable, Broadcom's blog names a VCF Agentic AI Hub Fling with MCP servers, Monid's site is readable; Berget's per-model prices still don't render and Metaculus' terms still return 403~~ | agent | Shipped in this PR: Mistral's docs pricing table (USD with EUR switch, regional inference labelled +10%) and Nebius' catalogue (no currency named) noted beside the EU inference table, both kept out of the table (Mistral: EU processing is an option there; Nebius: no currency named); Berget recorded with a reassess trigger; the VCF Agentic AI Hub Fling (five MCP servers, lab use, no licence stated) added to the VMware row; Monid a hosted-aggregator row in the routers and gateways landscape (its connector repo `monid-ai/monid` is MIT with 6.6 k stars, so the planned drop was wrong). Metaculus' terms still 403 and are cited nowhere, so nothing to change; reassess when the terms page is readable |
| N38 | paperverse: make the weekly real-feed sync mergeable, add `triage/kb-papers` as a source, one catch-up sync | agent in a paperverse session; owner for the `SYNC_PAT` secret (deferred 2026-12-02) | The sync PR merges unaided; paperverse `main` holds every weekly file and `arxiv-kb.jsonl`; the deployed page shows them |
| 13-A5 | Labels from `decide()` in issue triage at a measured threshold. Recount 2026-12-07: 7 issues carry the bot's shadow section (5 in this repo, 2 in `qte77/gha-issue-triage`); the 2026-12-05 figure of 13 was a search count that also matched PRs that only mention the heading | data | About 50 shadowed issues carry the shadow section; `hi` swept against the labels the existing triage set, and decided |
| 13-O5 | Stale `GH_TOKEN` from an expired secret mapping in the Codespace environment; the full fix is a container rebuild. `GITHUB_TOKEN` stays: the commit signer uses it | owner (deferred 2026-11-22, again 2026-12-02 and 2026-12-05) | Owner has rebuilt the Codespace |
| ~~13-O10~~ | ~~Cloudflare account details in public repos; the open decisions are in the owner's private notes. History rewrite dropped (owner 2026-12-06)~~ | owner | Closed by the owner (2026-12-07); the fixes shipped earlier in `qte77/ldnmxx-hack` and `qte77/qte77.github.io` |
| ~~N126~~ | ~~Certification-name list for ajoa's cert-demand counts (`qte77/agentic-job-offer-to-application-kit#544`, open and deferred)~~ | owner (ajoa) | Dropped here (owner 2026-12-07): handed off to ajoa `#544`, which now owns the match list and covers every cert in `ai-certifications-landscape.md` |
| ~~N127~~ | ~~Career pages built on ajoa's anonymised trend data (`#544`, `#545`)~~ | data | Dropped here (owner 2026-12-07): handed off to ajoa `#544` and `#545`, which track the `qte77.github.io` career page |
| ~~N175~~ | ~~Re-check everystate under the pruning rule, as its Not-included entry promises~~ | data | Shipped in this PR, on the owner's word on 2026-12-08 (four days early): everystate passes all three criteria (1,240 stars, v0.4.6 on 2026-12-01, a README benchmark) and moved from Not included to §3 |
| ~~N176~~ | ~~Release v0.34.0 with N163 to N174~~ | owner | Shipped in `#1284` on the owner's go (2026-12-06); release v0.34.0 published |
