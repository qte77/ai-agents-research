---
title: Agentic Enterprise OS Landscape
purpose: Survey of the "agentic enterprise OS" pattern (the operating-environment layer for AI agents) across enterprise platforms, open-source workspaces and the qte77 estate, with registry and pricing views.
platform_scope: [salesforce-agentforce, microsoft-copilot-studio, servicenow, sap-joule, databricks-genie, glean, lyzr, claude-code]
created: 2026-06-28
updated: 2026-12-24
status: assess
---

**Details:**. Also runs on or integrates with: `self-hosted-oss`.

## What It Is

"Agentic enterprise OS" is the convergent idea of an **operating environment for agents** — a place where agents are deployed, governed, given tools and context, and run continuously, the way an OS hosts processes. It is a useful synthesis label, **not an established analyst category**: Gartner's formal 2026 term is *"AI agent development platforms"* (the 2026 Hype Cycle for Agentic AI places the category at the Peak of Inflated Expectations), and **no major enterprise vendor self-describes as an "agent OS"** — each uses its own framing ("digital labor", "AI control tower", "AI-first development environment"). "Agent OS" is mostly positioning language used by infrastructure-layer startups against the incumbents.

This doc maps the pattern across three tiers and contrasts the human-governed enterprise platforms with the agent-native goal-attribution loop in [goal-tracking-attribution-landscape][goal-attr].

## Tier 1 — Enterprise vendor platforms

All are proprietary SaaS; all govern **human-directed** agents (instructions, topics, guardrails); all interoperate via **MCP + A2A** and **none has adopted AG-UI** (see [ag-ui-protocol-landscape][ag-ui]); and — the load-bearing gap — **none exposes a machine-writable goal schema, autonomous goal generation, or per-run cost+outcome attribution**. Cost is billed per action or per consumption, not attributed to a goal. A per-*agent* cost view does exist: Agent 365 breaks Copilot Credits down by user, group, agent and service ([overview][agent365-overview]), but not by run or outcome. Registries are compared in [Agent registries compared](#agent-registries-compared); Microsoft 365 Copilot and Agentforce 360 are compared side by side in [Microsoft 365 Copilot vs Salesforce Agentforce 360](#microsoft-365-copilot-vs-salesforce-agentforce-360).

| Platform | Vendor framing | Commercial model | Notable |
|---|---|---|---|
| **[Salesforce Agentforce 360][agentforce]** | "digital labor" platform | proprietary; Flex Credits (20 credits/standard action × $500/100k credits ≈ $0.10/action, multiplier unchanged between the 2026-08-18 and 2026-11-03 rate cards) + per-conversation (not combinable with Flex Credits in the same org) + per-user editions | Agentforce Builder (Canvas/Script views) / Agent Script (Apache-2.0 authoring toolchain, runtime excluded) / Voice on the Einstein/Atlas engine; the [LLM Open Connector spec][einstein] (Apache-2.0) is the only other OSS-adjacent piece; whether Agentforce Agents have *direct* Agent-to-Agent Protocol (A2A) support is unsettled across Salesforce's own documentation (an architecture recipe and MuleSoft's own A2A-bridge guide say no, Salesforce's own interoperability guide says yes) — MuleSoft Agent Fabric's Agent Governance layer is at least the documented MCP+A2A path either way, no Agent-User Interaction Protocol (AG-UI); see [salesforce-agentforce-analysis.md][sf-agentforce-analysis] for the full first-party fact-check (pricing, Claude-on-Bedrock trust boundary, EU Operating Zone, data-masking scope, the A2A contradiction) |
| **[Microsoft Copilot Studio][copilot-studio]** (+ Agent 365) | "platform for building and managing agents" | proprietary; in M365 Copilot (add-on, $30.00/user/month paid yearly on the en-us pricing page, 2026-11-20) or Azure pay-as-you-go credits | declarative + autonomous (event-triggered) agents; Agent 365 is the governance control plane; A2A GA for the standard harness (April 2026), preview for the Microsoft Copilot harness (formerly the GitHub Copilot harness; the rename appears on both the [licensing FAQ][managed-runtime-licensing-faq] and Copilot Studio's [what's new][copilot-studio-whats-new] page, checked 2026-11-26) — a same-named "Copilot harness", documented separately from Microsoft Foundry's own "Copilot harness" and "managed runtime" (whether they share an implementation is not stated on either page) — see the caveat below; legacy Bot Framework (MIT) being archived |
| **[ServiceNow Otto][servicenow]** | Otto is the AI assistant; the press release calls ServiceNow itself "the AI control tower for business reinvention", and says Otto actions are "governed by AI Control Tower" (announced 2026-05-05) | Licence terms not read. Community posts (not an official pricing page) say the AI Control Tower is bundled into every Foundation/Advanced/Prime tier since April 2026 (community post); another ServiceNow post says monitoring external agents needs an enterprise AI SKU (Brazil release) | Components named by community articles, not by the Otto release: AI Agent Studio, AI Agent Orchestrator, Action Fabric (MCP Server Console, A2A) ([Action Fabric][eda-sn-fabric]); Control Tower and its AI Gateway: see [§ Agent registries compared](#agent-registries-compared). Any MCP-compatible client can connect to the MCP Server Console: "Moveworks, Copilot Studio, Claude, AWS Bedrock, or a custom-built agent" ([Action Fabric][eda-sn-fabric]) |
| **[SAP Joule Studio 2.0][sap-joule]** | "AI-first development environment" | proprietary; free design-time through 2026 (promotional), production terms TBD | NL goal → PRD + code + tests + multi-agent orchestration *at design time*; part of the SAP Business AI Platform ("the Autonomous Enterprise", Sapphire 2026) |
| **[Databricks Genie][genie]** | "agentic data coworker" | proprietary managed; OSS lakehouse base (Spark / Delta / Iceberg) | Genie Ontology semantic graph as the persistent context "kernel"; Genie Agents as reusable autonomous workflows |
| **[Glean Independent Agents][glean]** | "AI coworkers" | not stated in the announcement | Distinct per-agent identity + persistent memory; proactive/event-triggered action (parallel to Copilot Studio's autonomous agents) across Slack/Jira/Teams — still admin-configured, not autonomous goal origination; first instance is the OnCall Assistant (beta) |
| **[Lyzr Agent Studio][lyzr-docs]** (+ Lyzr ADK, [Opencontroller][lyzr-opencontroller] (marketing page, no docs)) | enterprise agent builder with a governance control plane | proprietary; deploys as SaaS, on-premise in your VPC, or hybrid; Build tier $0, governance and workflow tiers custom, fixed-scope proof of concept $20,000; "No token billing: you pay your model provider directly" ([pricing][lyzr-pricing]) | no-code studio plus a Python SDK (`pip install lyzr-adk`); model-agnostic, Claude listed in the [ADK model table][lyzr-adk]; MCP client, with only its Cognis memory exposed as an MCP server ([MCP docs][lyzr-mcp]); A2A both ways, calling LangGraph/CrewAI/Semantic Kernel agents as sub-agents ([A2A docs][lyzr-a2a]) |
| **[Palantir AIP][palantir-ontology]** | the [Ontology][palantir-ontology] as an "operational layer for the organization" that agents act through | proprietary; licence and pricing not read | The Ontology (objects, properties, links, plus action types and functions) is the agent's tool surface. [Chatbot Studio][palantir-chatbot-tools] ([formerly Agent Studio][palantir-agent-studio]) tools, seven listed on the page although its text says six: Action (an Ontology edit, configurable to run automatically or after user confirmation), Object query, Function (any Foundry function, including published AIP Logic functions), Update application variable, Command, Request clarification, and a legacy Ontology semantic search. [AIP Logic][palantir-logic] is a "no-code development environment" for LLM-powered functions whose Ontology edits can be applied automatically or staged for human review. Multi-model: Claude is listed [direct and via Bedrock, Vertex and Azure][palantir-llms]. Two MCP servers documented: [Ontology MCP][palantir-omcp] (external agents read and write Ontology data and run actions, scoped to the authenticated user's permissions) and [Palantir MCP][palantir-pmcp] (for builders; a Claude Code agent appears in a screenshot caption). Apollo is only the continuous-delivery layer ([platforms page][palantir-platforms]) |

**Lyzr caveat** (added 2026-11-14): unlike the rest of the tier it also runs on-premise or hybrid, so "proprietary SaaS" above reads as "proprietary" for Lyzr. Its Model Context Protocol (MCP) and A2A support are documented first-party; its AG-UI posture was not checked. Compliance certifications and adoption figures on its site are vendor claims, not verified here. The public `LyzrCore` GitHub repos are small side projects; the most-starred, `lyzr-automata`, has no LICENSE file and is not the platform.

**Palantir AIP caveat** (added 2026-12-13, first-party docs read that day): Ontology MCP and Palantir MCP pages state no beta/GA status or date, so their maturity is unknown here. The [supported-LLMs table][palantir-llms] lists Claude Haiku 5.5, Opus 5.5 and Sonnet 5.5 among its highest-numbered Claude entries, no dates; availability differs per provider and per enrollment. The [security page][palantir-security] says AIP provides "auditing capabilities" and recommends "points of human review" without describing a mechanism; [AIP observability][palantir-observability] documents metrics, tracing, logs and a 30-day execution history. Per the [AIP Logic overview][palantir-logic], row and column access controls apply at read time only: they "do not extend to the model's output or any Ontology edits it composes". Palantir's A2A and AG-UI posture was not checked, so the "MCP + A2A, none has AG-UI" line above is not extended to it. "k-LLM" in the [platforms page][palantir-platforms] names AIP's multi-model connectivity and is not an agent component. Not found in first-party docs and so left out: "AIP Security Gateway"; "Ontology-Augmented Generation" was seen only in blog titles. A different, open-source ontology-drafting product with a similar name: [Helix Foundry](../context-memory/helixdb-analysis.md#helix-foundry).

**Glean caveat**: added from the announcement blog post alone (2026-06-30). Its MCP support is confirmed first-party (`developers.glean.com/mcp`, IDE/host integrations for Claude Code, Cursor, Codex, and other MCP hosts); its A2A and AG-UI posture were not checked, so this row does not extend the "all interoperate via MCP + A2A, none has adopted AG-UI" line above to Glean — read that line as covering the original five.

**Microsoft Foundry "managed runtime" caveat (2026-11-12)**: Microsoft Foundry uses "managed
runtime" for two further, Copilot-Studio-unrelated things, each verified first-party against
Microsoft's own Learn pages:

- **Foundry Copilot harness** (public preview) — "an optional managed runtime for prompt agents.
  Foundry operates the harness and its execution environment" [foundry-copilot-harness]
  (2026-11-04). It is a same-named "Copilot harness," documented separately from the Copilot
  Studio one in the table above — whether they share an implementation is not stated on either
  page.
- **Foundry hosted agents** — "containerized agentic AI applications that run on Agent Service,"
  bring-your-own framework (Agent Framework, LangGraph, Semantic Kernel) [foundry-hosted-agents]
  (2026-11-09). The Learn concept page states no preview or GA status for this feature at all;
  only the separate marketing product page calls hosted agents "a managed runtime for running
  agent code in Azure" and "a session-isolated managed runtime with autoscaling and zero idle
  cost" [foundry-agent-service] — **GA status is unverified**, confirmed only as marketing-page
  wording, not repeated on the Learn concept page checked.

Full three-way harness disambiguation (Copilot Studio's renamed harness, Foundry's Copilot harness,
and Foundry hosted agents) is in
[microsoft-365-copilot-agents-analysis.md § Three things called "harness"][m365-copilot-harness].

**Read carefully.** SAP Joule's "NL goal → PRD + code + tests" is *design-time code generation*, not runtime goal attribution. ServiceNow's AI Control Tower keeps a CMDB-backed inventory of AI assets and enforces policy through an AI Gateway for MCP traffic (Welcome Guide); the KB found no goal-to-agent attribution store in the pages read, which is an inference from absence, not a vendor statement. These are governance and authoring surfaces layered over human-set objectives — strong on identity, audit, and control; silent on autonomous goal origination.

## Microsoft 365 Copilot vs Salesforce Agentforce 360

Tier 1 has a Copilot Studio row and an Agentforce row; this section widens the Microsoft side to Microsoft 365
Copilot and sets it against Agentforce 360. Each cell points into [the Microsoft analysis][ms-analysis] ("MS") or
[the Salesforce analysis][sf-agentforce-analysis] ("SF"), which carry the evidence levels; this table does not
restate them.

| Dimension | Microsoft 365 Copilot | Salesforce Agentforce 360 |
|---|---|---|
| Target user and surfaces | Employees in Microsoft 365 apps, Copilot Chat and Cowork ([MS stack][ms-stack], [Cowork][ms-cowork]); customer-facing use is not compared here | Service, sales, Slack, Voice and role products ([SF surfaces][sf-surfaces]) |
| Agent builders | Agent Builder (low-code), Agents Toolkit (pro-code), Copilot Studio, Foundry ([MS declarative][ms-da], [MS stack][ms-stack]) | Agentforce Builder (Canvas/Script); Agent Script toolchain is Apache-2.0, runtime excluded ([SF products][sf-products], [SF Agent Script][sf-script]) |
| Runtime / harness | Three things called "harness" ([MS harness][m365-copilot-harness]); Managed Runtime is preview on Learn, while the Ignite post of 2026-11-17 announced GA ([MS Managed Runtime][ms-managed-runtime]); billing differs by harness ([MS stack][ms-stack]) | Atlas-based reasoning in Salesforce's trust boundary ([SF Claude][sf-claude]); Headless 360 exposes capabilities as API, MCP or CLI ([SF products][sf-products]) |
| Models incl. Claude | Anthropic models selectable; only Claude Opus 5.5 and Sonnet 5.5 inside the EU Data Boundary, since 2026-12-09 ([MS residency][ms-residency]) | Claude via Amazon Bedrock inside the Salesforce trust boundary ([SF Claude][sf-claude]) |
| MCP / A2A | A bring-your-own MCP registry is preview and needs the Agent 365 licence ([MS governance][m365-agent365]); Copilot Studio A2A status is in the Tier 1 row; Work IQ is reached over A2A, MCP or REST ([MS grounding][ms-grounding]) | MCP via the registry and MuleSoft Agent Fabric; direct A2A on agents is contradicted in Salesforce's own docs ([SF registry][sf-agentforce-registry], [SF status][sf-status]) |
| Data grounding | Microsoft Graph, SharePoint, connectors, Work IQ ([MS grounding][ms-grounding]) | Salesforce data and Data 360, metered per usage type ([SF pricing][sf-pricing]) |
| Governance and registry | See [Agent registries compared](#agent-registries-compared) | See [Agent registries compared](#agent-registries-compared) |
| Identity | Not compared in the analysis as a whole; Foundry hosted agents each get their own Entra identity ([MS Foundry][ms-stack]), Managed Runtime uses Entra ID ([MS Managed Runtime][ms-managed-runtime]) | Agent-user and permission-set detail not read; SSO/IdP federation for agent identity not found ([SF licences][sf-licences]) |
| Licence model | Per-user add-on, plus Copilot Credits for unlicensed or autonomous use ([MS licences][ms-licences]) | Flex Credits, per-conversation (not combinable in one org), per-user editions ([SF pricing][sf-pricing]) |
| Release status | Mixed GA and preview ([MS timeline][ms-timeline]) | Platform GA; many components pilot or beta ([SF status][sf-status]) |

### Worked pricing example (illustrative; re-check before budgeting)

Sources and what is confirmed:

- **Microsoft credit rate (confirmed from Learn raw text, 2026-11-20):** an agent action is 5 Copilot Credits, premium
  reasoning-model tokens 10 credits per 1,000 tokens ([billing rates][cs-billing-rates], ms.date 2026-11-24; rates re-checked 2026-11-26). The page covers the standard harness only, and its no-charge M365 Copilot inclusion does not apply to agents on the Microsoft Copilot harness.
  Employee-facing use by a Microsoft 365 Copilot-licensed user costs no credits only if the agent runs under that
  user's own identity (footnote 1), and computer-using agents are not included (footnote 4).
- **Microsoft credit price:** "PayGo is priced at $0.01 per Copilot Credit", quoted in the analysis's
  [Cowork section][ms-cowork] from Microsoft's GA blog (2026-06-16); the Managed Runtime FAQ gives the same
  rate ([MS Managed Runtime][ms-managed-runtime], accessed 2026-11-10). Applying it to Copilot Studio is an assumption.
- **Microsoft prices as shown (confirmed from the rendered en-us pages, 2026-11-20):** the
  [enterprise page][m365-pricing-ent] lists Microsoft 365 Copilot as an add-on at "$30.00 user/month, paid yearly",
  needing a qualifying Microsoft 365 plan, and notes that "Prices shown are for marketing purposes only and may not
  reflect the actual list price due to currency, country, and regional variant factors". The
  [Copilot Studio page][m365-pricing-cs] lists "capacity packs of 25,000 Copilot Credits each, priced at $200.00
  /pack/month" (that disclaimer was read on the enterprise page only). Both pages show "$" with no currency code and,
  from the fetching machine, "This product is not available in your market". The pack price is not used in the math
  below, which uses the PayGo rate.
- **Salesforce ([pricing page][agentforce-pricing], raw text read 2026-11-20, consistent with the
  analysis's 2026-11-12 read):** "$500 per 100k Credits" and a "$5 USD/User/Month (Requires Flex Credits)" Agentforce User License (metered agent usage for employees). The 20-credit action figure comes from the
  [rate card PDF][sf-rate-card] ("Updated as of November 3, 2026": Standard/Custom Action 20, sandbox 16), not from
  the pricing page.

Assumptions (invented): 100,000 agent actions per month, 500 employees, one Copilot Studio "agent action" and one
Flex "standard action" treated as comparable (they are not defined identically).

| Line | Microsoft (credits at $0.01) | Salesforce (Flex at $500 per 100,000) |
|---|---|---|
| Credits for 100,000 actions | 100,000 x 5 = 500,000 | 100,000 x 20 = 2,000,000 |
| Monthly credit cost | 500,000 x $0.01 = $5,000 | 2,000,000 / 100,000 x $500 = $10,000 |
| Employee user licence | Scenario 1, users not Copilot-licensed or agent autonomous: credits as above. Scenario 2, licensed users under their own identity: no credits; the seat is $30.00/user/month, paid yearly (as shown on the en-us page; see the disclaimer above) | 500 x $5 = $2,500 on top, as the licence requires Flex Credits ("$500" carries no currency code; the licence is quoted as "$5 USD", raw text 2026-11-20) |

Not captured: base suites (the qualifying Microsoft 365 plan the add-on needs) and other seats, Agent 365, Max Edition and add-ons, overage and enforcement rules, reasoning-token
charges, prompt/LLM rows and Data 360 on the rate card, discounts, commitments, other currencies, and the fair-use
limits. Salesforce's page says to contact sales for detailed pricing. Treat every figure as a snapshot, as both
analyses' Pricing sections ask.

## Microsoft 365 alternatives and their AI assistants

Rows below were read on 2026-12-07 from each vendor's own page unless a cell says otherwise. "Not found on the
pages read" means those pages named nothing, not that the feature is absent. Prices are shown with the currency,
billing basis and tax note the page gave; most are marketing-page figures that vary by country.

### Self-hosted suites and their AI features

- **Nextcloud: documented, shipped as optional apps.** The admin manual calls the Assistant app the main interface to
  the AI features: summarise, headline, free questions, transcription, image generation, a chat interface (with file
  attachments when the backend supports them) and answers about your own files through Context Chat
  ([Assistant][sx-nc-assistant], read against the manual that `latest` pointed to, Nextcloud 36 upcoming).
  Every feature is an optional separate app ([overview][sx-nc-overview]).
  - **Where models run is the admin's choice.** Local backends: `llm2` (language models, MIT), a local translation, speech-to-text, image-generation, OCR and text-to-speech app each. Remote backends: the OpenAI integration app (it also talks to a self-hosted LocalAI or Ollama, or any OpenAI-like API such as IONOS AI Model Hub, Plusserver, Groq, Mistral or Together), IBM watsonx and Replicate ([AI as a Service][sx-nc-aaas]) and DeepL for translation ([Assistant][sx-nc-assistant]). For the OpenAI and watsonx integration apps, Nextcloud has tested only OpenAI models against the OpenAI API and watsonx foundation models against IBM Cloud, so other providers behind those apps carry no guarantee ([AI as a Service][sx-nc-aaas]); the Assistant page lists its text tasks as tested with OpenAI GPT-3.5 and the local Llama 3.1 8B ([Assistant][sx-nc-assistant]). The AI as a Service page, read in full, names no hosted offer from Nextcloud itself and says nothing on how an external provider handles data.
  - **Agent and MCP.** Context Agent lets the chat act in Nextcloud through "tools" (calendar, tasks, teams, Talk and Mail when installed, document generation in Nextcloud Office) and "makes all tools available via an MCP server" for third-party agents; administrators can also attach custom MCP services ([Context Agent][eda-nc-ca]). Context Chat was introduced in Hub 7 (v28) and Context Agent in Hub 9 (v30); the docs warn that Context Chat may be "a little rough around the edges" ([overview][sx-nc-overview]).
  - **Licences (GitHub-detected from each LICENSE file, read 2026-12-07):** `server` AGPL-3.0 ([repo][eda-nc-gh]); `assistant`, `context_agent` and `context_chat` AGPL-3.0, `llm2` MIT ([assistant][sx-nc-assistant-gh], [context_agent][sx-nc-ca-gh], [context_chat][sx-nc-cc-gh], [llm2][sx-nc-llm2-gh]).
  - **Ethical AI rating** (Red to Green, one point each for open-source software, a freely available model and free training data): the local `llm2` text backend rates Green, the OpenAI API route Red, Ollama Yellow, hosted OpenAI-compatible providers Orange ([overview][sx-nc-overview]). This is Nextcloud's own scheme.
  - **Not read:** nextcloud.com (pricing, enterprise terms, which apps need an Enterprise subscription) was unreachable from the research host (plain, curl-impersonation and browser fetch tiers all failed or timed out). The docs only say that customer support for several AI apps is "available upon request".
- **OpenCloud: no built-in assistant found; an MCP bridge exists in lab status.** None found on the home page, subscription page, docs landing page or the MCP README ([plans][eda-oc-subs], [docs][sx-oc-docs]); the home page ([OpenCloud][sx-oc-home]) only says "Built for AI" as marketing. `opencloud-mcp` (Apache-2.0, "Lab status", "not production use") offers a read-only mode and acts as the signed-in user ([repo][eda-oc-mcp]); the table in [Enterprise data APIs for agents](#enterprise-data-apis-for-agents) has the auth detail. The server is Apache-2.0 ([repo][eda-oc-gh]). The docs sub-pages were not searched.
- **ownCloud: no built-in assistant found; an MCP server exists.** The docs landing page lists oCIS and Classic, and a "MCP Server (coming soon)" entry under oCIS, with the header "A Kiteworks Company" ([docs][sx-owncloud-docs]); no AI feature was named on that page or the oCIS README. `owncloud/ocis-mcp-server` (Apache-2.0, v1.1.0, 2026-07-14 per the releases API, read 2026-12-07) exposes oCIS as "80+" tools over LibreGraph, WebDAV and OCS to MCP clients such as Claude or Ollama ([repo][sx-ocis-mcp]). oCIS is Apache-2.0 ([repo][sx-ocis-gh]); ownCloud Classic (`core`) is AGPL-3.0 ([repo][sx-owncloud-core-gh]). owncloud.com sits behind a bot check and was not read, so pricing and any marketing-page AI claims are not read.

### Overlap matrix

Column meanings: "AI and where models run" separates the vendor's own statement from our reading. Microsoft's cells point
to existing analyses rather than restating them ([Microsoft 365 Copilot][ms-analysis], [Microsoft agent stack][ms-stack]).

| Suite | Mail | Office | Files | Chat / meetings | AI assistant and where its models run | Agent or API access | Self-host | Entry price |
|---|---|---|---|---|---|---|---|---|
| Microsoft 365 + Copilot (reference) | Yes (Business Basic page) | Web and mobile Word, Excel, PowerPoint | Cloud storage | Teams in the "with Teams" plan | Copilot Chat in the plans; Microsoft-operated; only Claude Opus 5.5 and Sonnet 5.5 can run inside the EU Data Boundary, since 2026-12-09 and only when an admin selects it ([residency][ms-residency]) | See [MS stack][ms-stack] | No self-host offer on the page read | Business Basic $7.00 user/month, paid yearly, no currency code; page said "not available in your market" from the fetching host ([page][sx-ms-basic], read 2026-12-07); Copilot add-on $30.00 user/month, paid yearly ([enterprise page][m365-pricing-ent], read 2026-11-20) |
| Google Workspace + Gemini | Gmail, custom domain | Docs, Sheets, Slides, Vids | Drive, pooled storage (Starter 30 GB per user) | Chat, Meet (100 participants on Starter) | Gemini in Gmail on Starter; Gemini in Docs, Meet and more from Standard; Google-operated, model location not stated (a "Data regions" row sits in the plan-comparison table, not read in detail); company data "not used to train models" ([pricing][sx-goog]) | Not on the pricing page; Workspace API access (OAuth, domain-wide delegation) is in [Enterprise data APIs](#enterprise-data-apis-for-agents) | No self-host offer on the page read | Starter EUR 6.80 user/month, "All plans billed monthly", excludes tax; an annual commitment is offered at 16% off; a 50% promotion for new customers is shown for 2026-12-21 to 2027-03-21, the footnote limits the introductory price to the first 20 users added, for 12 months; Starter to Plus can be bought for at most 300 users ([pricing][sx-goog], read 2026-12-07) |
| Zoho Workplace + Zia | Zoho Mail | Writer, Sheet, Show (Workplace) | WorkDrive | Cliq, Meeting | an AI assistant (Zia) is a listed feature of the Workplace and Mail plans (the page was served in Dutch with EUR prices); its scope and model location not found on the page read ([pricing][sx-zoho]) | Not found on the page read | Not found on the page read | Workplace Standard EUR 2.70 user/month paid yearly, EUR 3.60 monthly; local taxes such as VAT are added ([pricing][sx-zoho], read 2026-12-07) |
| Proton | Proton Mail | Docs, Sheets | Drive | Meet (100 participants on Standard) | Lumo, from Workspace Premium or as the Lumo Professional add-on; vendor says Lumo is a European service, does not log chats and never trains on your data (vendor claims). Lumo is the assistant product, not a model: Proton's [Lumo privacy page][sx-lumo-privacy] (undated, read 2026-12-24) lists GLM 5.3 Flash, GLM 5.3, Image-Turbo, FireRed-Image-Edit-1.1 and Apertus 1.5, run "exclusively on servers Proton controls", and gives no inference location beyond "built and based in Europe". [Lumo 2.0][sx-lumo-2] (2026-06-30) adds Fast and Thinking modes and names no models. Hetzner's inference API sells the same GLM 5.3 models ([EU providers](../../cc-native/configuration/CC-model-provider-configuration.md#eu-hosted-openai-compatible-inference-providers)); Proton's pages don't say who hosts them ([plans][sx-proton], [Lumo][sx-lumo]) | Not found on the page read | No self-host offer on the pages read | Workspace Standard EUR 12.99 user/month billed yearly, EUR 14.99 monthly, "taxes may apply"; Premium (with Lumo) EUR 19.99 yearly; Lumo Professional add-on EUR 11.99 yearly ([plans][sx-proton], read 2026-12-07) |
| Infomaniak kSuite Pro + Euria | Mail Service | Docs, Grids, Points (OnlyOffice); Microsoft Office Online from Business | kDrive | kChat, kMeet | Euria: the page says "Hosted exclusively in Switzerland" on open-source models, data not stored or used for training (vendor claims); email writing from Standard, file-content search from Business ([Euria][sx-euria], [prices][sx-kpro]) | Infomaniak's separate AI platform serves open-source models over an OpenAI-compatible API (the Euria page does not say Euria itself is that API), see [Infomaniak AI][ik-ai] | No self-host offer on the pages read | Free tier (up to 200 users), then Standard CHF 1.76 user/month, excluding VAT; the page's monthly/annual toggle state was not captured, and Business shows CHF 7.34 with 3.67 for the first year ([prices][sx-kpro], read 2026-12-07) |
| Nextcloud | Mail app | Nextcloud Office (Collabora Online) | Files | Talk | Assistant app with the backends above: local, OpenAI-compatible or hosted, the admin's choice ([Assistant][sx-nc-assistant]) | Context Agent MCP server and custom MCP services ([Context Agent][eda-nc-ca]) | Yes, AGPL-3.0 server ([repo][eda-nc-gh]) | Not read (nextcloud.com unreachable) |
| OpenCloud | Not found on the pages read | Collabora integration on all plans; Writer, Calc, Impress and Draw licences optional on Professional and Premium, not on Basic | Core product | Not found on the pages read | None found | `opencloud-mcp`, lab status ([repo][eda-oc-mcp]) | Yes, Apache-2.0 ([repo][eda-oc-gh]) | Basic EUR 2 user/month from 100 users, Professional EUR 4, Premium EUR 8, "price examples" ([plans][eda-oc-subs], read 2026-12-07) |
| ownCloud | Not found on the pages read | Not found on the pages read | Core product | Not found on the pages read | None found | `ocis-mcp-server` ([repo][sx-ocis-mcp]) | Yes, oCIS Apache-2.0, Classic AGPL-3.0 | Not read (owncloud.com bot check) |
| openDesk (ZenDiS, Germany) | Email | Docs | File storage | Chat, video calls | None found on the landing page ([openDesk][sx-opendesk]) | Not found on the page read | "Platform agnostic"; whether it can be self-hosted, its licence and prices not read | No price on the page read |
| La Suite numerique (France) | Messagerie | Docs, Grist | Fichiers | Tchap, Visio | AI in Visio (call transcription) and Docs (summarise, rephrase, improve); data hosted in France, Docs and Visio on SecNumCloud hosting; models not stated ([La Suite][sx-lasuite]) | Not found on the page read | The page says any organisation not eligible for the state offer may deploy its own instance and run it under its own responsibility; licence of each tool not read | Access reserved to French state agents and invited partners via ProConnect; not for private companies' internal use ([La Suite][sx-lasuite], read 2026-12-07) |

AWS is not a row because it sells no suite on the pages read: [WorkMail][sx-aws-wm] carries an end-of-support notice
for 2027-03-31, and [AWS Quick][sx-aws-quick] is an agentic AI workspace with chat, research, Flows and app building
(Free $0; Plus $20 user/month billed annually, $25 monthly; organisation plans from $3 user/month plus a $250 infrastructure fee per account, no currency code), with no mail product listed (it can create documents, sheets and decks and index connected sources); the AWS side of the stack is in the [AWS agent stack analysis][aws-stack].
openDesk and La Suite numerique were read on their landing pages only; their rows are partial.

Reading the matrix (our synthesis): Infomaniak states where its AI runs ("Hosted exclusively in Switzerland"), Nextcloud lets the
admin choose, and La Suite states France-hosted data; Google, Zoho and Proton pages read give no inference location
(Proton's gives a European base only). Of the three self-hosted platforms, on the pages read, only Nextcloud ships an
in-product assistant and an agent; OpenCloud and ownCloud are file stores with an MCP bridge, not Copilot equivalents.

## Tier 2 — Open-source self-operating workspaces & runtimes

The OSS layer gives you the runtime instead of a managed platform. Each has a dedicated analysis or is covered in the frameworks landscape; they are gathered here for the pattern:

- **[AutoAgent][autoagent]** (HKUDS, MIT; stale: 9.8k stars, last push 2025-10-16, `gh api` 2026-11-22) — explicitly an "autonomous Agent Operating System": a self-managing file system, an LLM-powered actionable engine, and self-play customization that generates its own tools and agents at runtime inside a Docker sandbox. The closest literal "agent OS" in this corpus.
- **[Odysseus][odysseus]** (AGPL-3.0) — self-hosted all-in-one AI workspace (chat, agents, deep research, email, calendar, notes) in one Docker Compose deploy with MCP integration — the breadth-over-depth "operating environment" model.
- **[Goose][goose]** (AAIF / Linux Foundation, Apache-2.0) — MCP co-creator and reference implementation; extensions *are* MCP servers and ACP handles agent-to-agent/IDE messaging — the protocol-native runtime an agent OS is built on.
- **multica** (in [agent-frameworks-infrastructure-landscape §1][frameworks]; source-available, modified Apache-2.0 — not OSI) — turns coding-agent CLIs into managed teammates: issues route to an agent or squad, a local daemon executes with autopilot (cron/webhook) scheduling.
- **[Octop][octop]** (TencentCloud, MIT) — self-hosted multi-user, multi-agent assistant: one admin account serves a household or small team, each user's "experts" (agents) isolated per database row inside a single Python process (no queue, no separate worker); an **AgentTeams (Beta)** coordinator schedules multiple experts on multi-step work, and outbound ACP delegates coding tasks to Claude Code, OpenCode, CodeBuddy, and Codex.

## Tier 3 — Estate worked examples (the self-operating pattern, built from primitives)

The qte77 estate assembles the self-operating environment from primitives rather than buying a platform:

- **[polyforge-orchestrator][polyforge]** — orchestrates parallel coding agents across a polyrepo from one devcontainer/workspace; it bridges the VS Code multi-root lifecycle gap by replaying each sibling repo's `onCreateCommand`/`postCreateCommand` hooks and generating a `workspace.code-workspace` with per-repo terminal tasks.
- **[office-forge-orchestrator][office-forge]** — the same pattern applied to office/business workflows, in three layers: `.claude/skills` (deterministic invoice/contract/report workflows) + `mcp/` (a business-API MCP catalog) + `config/` (project and credential definitions).
- **[liminal-flux-gh-acc][liminal]** ("Lim Sid") — a self-evolving, agent-operated GitHub account where agents **plan, code, review, reflect, supervise, and evolve** their own infrastructure (six action roles) across an **8-phase autonomy progression** (Phase 0–7; Phase 0 is deployment-ready, no live infra running yet). Humans set goals and handle security escalations. Its per-run attribution and cost gates are detailed in [goal-tracking-attribution-landscape][goal-attr].

## Company brain (adjacent synthesis label)

"Company brain" is a fresh (mid-2026; YC-Summer-2026-RFS- and essayist-coined) umbrella for a
**shared, permissioned, continuously-updated operational memory/context layer** over an organization's
data and decisions that both humans and agents query and act through: ingest → consolidate (typed
entities, contradictions auto-resolved, provenance + temporal tags) → retrieve (semantic + entity +
graph, permissioned at query time) → act (agents read/act/write outcomes back). It is **not a distinct
technology** but a *synthesis* of layers this repo already tracks — agent-memory infrastructure
([agent-frameworks-infrastructure-landscape.md](agent-frameworks-infrastructure-landscape.md) §4),
knowledge-graph/GraphRAG + informal ontology
([semantic-layers-data-catalog-landscape.md](../infrastructure/semantic-layers-data-catalog-landscape.md)) — plus
retrieval-time permissioning and a write-back loop, applied org-wide.

Two of the four canonical sources are vendor marketing (a LinkedIn "context graph" pitch; a
Vectorize build-guide plugging its own ecosystem); the more substantive are an early OSS prototype
([caelstewart/company-brain](https://github.com/caelstewart/company-brain) — a temporal-KG engine on
Postgres+pgvector with an MCP server, ~alpha) and a concept note in
[hornof/llm-wiki](https://github.com/hornof/llm-wiki) (Karpathy-pattern KB). Treated here as an
**adjacent framing** of the same goal-attribution gap the enterprise platforms leave — not a separate
category. A standalone doc is deferred until the term accrues non-vendor traction.

Notion's [field guide "A new shape for work"][notion-shape] (vendor-authored, v1.0, no date on the page, read 2026-12-04) is a vendor framing of the same layer. It pairs a **context system**, which the page describes as what lets a team's agents learn together over time, with **factories**, which it describes as shared AI systems designed for specific organisational tasks. It names Notion Custom Agents and the Notion MCP as ways to run and connect them, and advises syncing data into the context system instead of granting agents direct access to dozens of sources, which it calls "harder to govern". Its autonomy advice is shadow runs (drafts, not actions), a small sample or manual triggers first, incremental grants of consequential actions, evals, and autonomous merge only when adversarial review agents judge a change safe enough. Its permissions model is groups, with row- and column-level access. The page's numbers (for example a 10 to 100 times work multiplier) are illustrative vendor claims without evidence; see the [Notion API row](#enterprise-data-apis-for-agents) for its auth and MCP terms.

## Agent registries compared

A registry answers "which agents and tools exist, who owns them, which version is live, and how is one
retired". Read 2026-11-20 at each source (the ServiceNow, IBM and Workday rows 2026-12-10; SAP's LeanIX AI agent hub page is JavaScript-rendered and was not readable, so it has no row); Microsoft and Salesforce detail stays in their analyses.

| Registry | What it registers | Version and ownership | Retirement | Status (as read) |
|---|---|---|---|---|
| **[A2A Agent Card][a2a-spec]** | One agent, self-described at `/.well-known/agent-card.json`; the spec lists curated registries as one discovery route but defines no registry API; an AI Catalog at `/.well-known/ai-catalog.json` is merged to `dev-1.1`, unreleased ([ag-ui § A2A][ag-ui-a2a]) | Card has a free-form `version`; optional `provider`; cards may be JWS-signed | None for agents; the spec's deprecation rules cover protocol names only | Spec site 1.0.0; GitHub release v1.0.1 ([ag-ui § A2A][ag-ui-a2a]) |
| **[Official MCP Registry][mcp-registry]** | Metadata (`server.json`) for publicly reachable MCP servers; namespace proven by a GitHub, DNS or HTTP challenge; no private servers | Version string unique per publication and immutable; ranges rejected ([versioning][mcp-registry-versioning]) | `mcp-publisher status --status deleted` hides a server; it can be restored, never permanently removed ([FAQ][mcp-registry-faq]) | Preview: "Breaking changes or data resets may occur before general availability" |
| **[AWS Agent Registry][aws-agent-registry-ga]** (AgentCore) | Agents (A2A cards), MCP servers, skills and custom records; auto-detects agents on AgentCore runtime and gateways | Record `name` + `recordVersion` unique; publisher, curator and admin roles; tags for cost allocation and access control ([concepts][aws-registry-concepts]) | Curators approve or reject records and deprecate them to remove them from discovery ([curating][aws-registry-curating]) | GA, posted 2026-08-31, five regions at launch; 10 regions in the [AgentCore region table][aws-agentcore-regions] (read 2026-11-20) |
| **[Google Cloud Agent Registry][gcp-agent-registry]** | Agents, MCP servers and tools, endpoints and skills in a governance project, optionally across a folder or organization; automatic registration from supported runtimes or manual; Agent Gateway checks it before routing | Not compared here | Not stated on the two pages read | GA 2026-06-18 per the [Agent Platform release notes][gcp-agent-platform-relnotes] (the overview pages carry no label); standalone skills Preview, cross-cloud registration Limited Preview |
| **Microsoft Agent 365** | Agents built across Microsoft's tools plus synced third-party agents | Registry shows owner, usage and risk per agent; ownerless agents can be reassigned ([overview][agent365-overview]) | Approve, block, delete ([M365 analysis][m365-agent365]) | GA, commercial segment, per user |
| **Salesforce Agentforce Registry / MuleSoft Agent Fabric** | MCP servers (allowlist with sync states) and agents | Not stated in the analysis | Not stated in the analysis | No GA label on the first-party pages ([Agentforce analysis][sf-agentforce-registry]) |
| **[ServiceNow AI Control Tower][sn-launch]** (renamed Super Intelligence Control Tower in the Brazil release) | AI assets as configuration items in the CMDB; discovery of assets in AWS Bedrock, Azure AI Foundry, GCP Vertex AI and Copilot Studio via Store connectors (Welcome Guide, community) | Not read | Kill switch: "one-click credential revocation across identity providers, vaults and gateways" (Brazil release) | GA since 2025-05-06; 2026 enhancements announced with GA expected August 2026 (read 2026-12-10) ([launch][sn-launch], [expansion][sn-expand]) |
| **[IBM watsonx.governance AI Asset Discovery][ibm-discovery]** | Agents and their metadata (versions, environments, tools, MCP servers, models) found on supported platforms; the page links AWS Bedrock, Azure AI Foundry and watsonx.orchestrate | Versions are part of the discovered metadata | Not read | Announced 2026-07-09; GA or preview not stated (read 2026-12-10) |
| **[Workday Agent System of Record][wd-asor-page]** | A directory of agents; each has its own identity ("Agent System User") | Not read | Lifecycle stated as register, configure, activate, deactivate, archive | Marketing page; no release status stated (read 2026-12-10) |

**ServiceNow AI Control Tower.** ServiceNow's launch release (2025-05-06) says the product "is now generally available" ([launch][sn-launch], read 2026-12-10). The 2026-05-05 expansion release organises it into five pillars: Discover, Observe, Govern, Secure and Measure, adds an AI Gateway for MCP transactions, and says the enhancements enter an Innovation Lab in May with GA expected August 2026 ([expansion][sn-expand], read 2026-12-10). The Brazil release notes (community blog, updated 2026-11-17) list it as "Super Intelligence Control Tower (formerly AI Control Tower)" and tell readers to update governance documents, training and runbooks (Brazil release, read 2026-12-10). This doc keeps the older name where it cites pre-rename sources.

**Reading the table.** Of the rows read, only AWS and Microsoft document ownership, approval and
retirement together (Google and Salesforce state less on the pages read); the two open formats stop at self-description (A2A) or public metadata
(MCP Registry). Claude Code has no org-level agent registry: fleets get policy through managed settings
and see agents only through telemetry ([CC-managed-settings-fleet-analysis.md][cc-fleet]). Per-cloud
depth: [aws-agent-stack-analysis.md][aws-stack] and [google-cloud-agent-stack-analysis.md][gcp-stack].

## Enterprise data APIs for agents

How an agent reaches the data each vendor holds: who it signs in as, what plan that needs, whether it can
run without a person present, what the terms say about automation or AI, and whether the vendor runs an
MCP server. Read 2026-11-26 and 2026-11-27 at each vendor's own pages; quotes are verbatim, and a cell
that could not be read says **unverified**. "Unattended" means an app identity (service account,
service principal, client credentials) rather than a signed-in person. This is not legal advice; the
terms pages are the authority. Vendor depth: [M365 Copilot][ms-graph-copilot],
[Salesforce][sf-agentforce-analysis], [Databricks Genie][genie], [AWS][aws-stack], [Google Cloud][gcp-stack].

| Vendor | Auth model | Licence or plan | Unattended access | Terms on automation or AI | Official MCP server |
|---|---|---|---|---|---|
| Microsoft Graph and Copilot APIs | Both: delegated ("an app acting on behalf of a signed-in user") and app-only ("an app acting with its own identity") ([auth][eda-ms-auth]) | Copilot Chat and Retrieval APIs: "available at no extra cost to users with a Microsoft 365 Copilot add-on license" ([chat][eda-ms-chat], [retrieval][eda-ms-retrieval]); Graph base licence unverified | Graph: yes, app-only. Copilot Chat, Retrieval and Search: delegated only; interaction export: application only ([endpoint table][ms-graph-copilot]) | API Terms (October 2025): you may not "Scrape, build databases or otherwise create copies of any data accessed or obtained using the Microsoft APIs" ([terms][eda-ms-terms]); the Copilot APIs have their own preview terms ([summary][ms-graph-copilot]) | Yes: Work IQ MCP, user-bound ([analysis][ms-analysis]); Microsoft's Graph MCP page marks its Enterprise server as deprecated ([page][eda-ms-mcp]) |
| Google Workspace | User OAuth 2.0 client ID; service accounts alone cannot reach user data "customarily accessed using Google Workspace APIs" ([auth][eda-gw-auth]) | Edition needed for the APIs: unverified | Yes, by domain-wide delegation: the service account names a user to impersonate and "cannot access data that the impersonated user themselves cannot access" ([service accounts][eda-g-sa]) | User Data Policy: "Limit your use of data to providing or improving user-facing features"; restricted scopes need an annual security assessment unless the app serves only your own domain ([policy][eda-g-udp]); no generative-AI clause seen | Yes, remote servers per app, e.g. Gmail `https://gmailmcp.googleapis.com/mcp/v1`; the OAuth client needs "Use this client for an AI-powered agent" ([MCP][eda-gw-mcp]) |
| Salesforce | OAuth 2.0 through external client apps; new connected apps can no longer be created since Spring '26 ([OAuth][eda-sf-oauth]) | Client credentials flow: "Available in: All Editions" ([flow][eda-sf-cc]); the "API Enabled" permission and per-edition API access: unverified | Yes: the client credentials flow runs as a named integration user and "eliminates the need for explicit user interaction" ([flow][eda-sf-cc]) | Unverified (no terms clause found on the pages read) | Yes, hosted: a "Salesforce Hosted MCP Servers" docs page exists ([overview][eda-sf-hosted]); its body did not render here, so auth and terms are unverified. The local `salesforcecli/mcp`: "End of Life: November 2nd, 2026", now archived ([repo][eda-sf-mcp]) |
| Databricks | Both: OAuth U2M ("Attended authentication scenario") and a service principal with OAuth M2M ("Unattended, automated, and CI/CD workflows") ([auth][eda-dbx-auth]) | Plan tier: unverified | Yes: an OAuth secret for the service principal; tokens last one hour ([M2M][eda-dbx-m2m]) | Acceptable Use Policy bars interacting "through automated means", naming computer-use agents and robotic process automation, unless through a Databricks validated integration, and bars using "outputs of Databricks AI services to create or improve AI systems" ([AUP][eda-dbx-aup]) | Yes, managed: "The Genie One MCP is generally available"; `system.ai.dbsql` is Beta; some server URLs need a workspace admin to enable Managed MCP Servers ([MCPs][eda-dbx-mcp]) |
| AWS | IAM for AWS services; AgentCore Gateway outbound auth: caller IAM credentials, OAuth client credentials ("Machine-to-machine"), OAuth authorization code ("User-delegated access"), token exchange or API key ([Gateway][eda-aws-gw]) | Unverified (no plan statement found) | Yes: the client credentials grant acts "on the application's behalf, rather than on behalf of the user" ([Gateway][eda-aws-gw]) | Unverified (Service Terms not re-read) | `awslabs/mcp`: "The Agent Toolkit for AWS is the successor to the MCP servers, plugins, and skills available on AWS Labs" ([repo][eda-aws-labs]) |
| Google Cloud (BigQuery, Cloud Storage) | User credentials, service-account impersonation or attached service accounts; client libraries use Application Default Credentials ([auth][eda-bq-auth]) | Unverified (pricing page returned no text) | Yes: service accounts ([auth][eda-bq-auth]) | Service Terms §18: "Google will not use Customer Data to train or fine-tune any AI/ML models without Customer's prior permission or instruction." ([terms][eda-gcp-terms]) | Yes: `https://bigquery.googleapis.com/mcp` and `https://storage.googleapis.com/storage/mcp` ([MCP][eda-gcp-mcp]) |
| Atlassian (Jira, Confluence) | Jira Cloud REST v3: Forge scopes, Connect JWT, OAuth 2.0 (3LO), and "For personal scripts, bots, and ad-hoc execution of the REST APIs use basic authentication" ([Jira][eda-jira-auth]); Confluence: unverified | Unverified (no plan statement found) | API-token basic auth for scripts and bots ([Jira][eda-jira-auth]); "API token-based traffic is not affected" by the 65,000-point hourly app quota ([rate limits][eda-atl-rate]) | Developer Terms §6(d), written for Marketplace developers: no calls "that are not driven by a request from an end user or the Marketplace App itself" ([terms][eda-atl-terms]) | Yes: Rovo MCP server `https://mcp.atlassian.com/v2/mcp`, OAuth 2.1 or API token ([MCP][eda-atl-mcp]) |
| Slack | Bot tokens (`xoxb-`) are "not tied to a user's identity"; user tokens (`xoxp-`) ([tokens][eda-slack-tokens]) | Unverified (no plan gating found beyond equal rate-limit tiers) | Yes: bot tokens ([tokens][eda-slack-tokens]) | API Terms (effective 2025-10-10), for apps offered outside your organisation: you may not "(A) use API Data to train a large language model" or "(B) bulk export Slack message and file data except where expressly allowed by an additional agreement" ([terms][eda-slack-terms]) | Yes: `https://mcp.slack.com/mcp`; "Only directory-published apps or internal apps may use MCP"; user tokens through OAuth ([MCP][eda-slack-mcp]) |
| ServiceNow | Inbound REST takes OAuth, ID token, mTLS and Basic by default; admins can deny Basic ([community post][eda-sn-auth]) | Unverified (product docs and legal pages not readable here) | Yes: for autonomous agents an admin signs in once "as a dedicated ServiceNow integration user account" ([FAQ][eda-sn-faq]) | Unverified (legal pages returned HTTP 403) | Yes: "MCP Server Console", "ServiceNow's native implementation of an MCP server", OAuth 2.0 authorization code ([FAQ][eda-sn-faq], [Action Fabric][eda-sn-fabric]). All ServiceNow cells come from community articles on servicenow.com, not product docs |
| Snowflake | SQL API: OAuth, key-pair authentication or workload identity federation; a key-pair JWT "is valid for at most one hour after the token is issued", even with a longer expiry set ([SQL API][eda-snow-auth]) | Edition and cost: unverified | Key-pair and workload identity need no interactive sign-in (our reading of [SQL API][eda-snow-auth]) | AI Terms (updated 2026-10-27) §3.2: Snowflake will not use Customer Data or Usage Data "to train, re-train or fine-tune any Model that Snowflake makes available for use by other parties" ([AI Terms][eda-snow-ai]) | Yes, Snowflake-managed: "Snowflake OAuth by default, with optional External OAuth"; "Tool results leave Snowflake." ([MCP][eda-snow-mcp]) |
| Box | Both: "Apps that people sign in to are User apps, which always use OAuth 2.0."; "Apps that run on their own are Server apps, which use either Client Credentials Grant (CCG) or JWT." ([auth][eda-box-auth]) | Free Developer plan: "Full Box API access", "10K API calls per month" ([pricing][eda-box-pricing]) | Yes: CCG: "No one logs in, so it suits code that runs unattended."; JWT apps can act for a user through the `as-user` header once an admin enables it ([auth][eda-box-auth], [as-user][eda-box-asuser]) | ToS (effective 2026-08-17) §10(d): you must not "use any automated process or service (such as a bot, a spider, or periodic caching of information stored by Box) to access or use the Services" ([ToS][eda-box-tos]); whether API apps fall under it is not stated. §25.3: "Box will not train Box AI using your queries or outputs without explicit consent." AI AUP: "Customers are responsible for the configuration, instruction and testing of their own customized agents" ([AUP][eda-box-aup]) | Yes: hosted `https://mcp.box.com` ([MCP][eda-box-mcp]) |
| Notion | Internal connection (one static token), personal access token (acts as its creator) or OAuth ([authorization][eda-notion-auth], [tokens][eda-notion-pat]) | Internal connections need a workspace owner; who may create a personal access token varies by plan ([tokens][eda-notion-pat]); plan for API use: unverified | Yes, by internal connection, but each page "must be manually shared with the connection" ([authorization][eda-notion-auth]) | Unverified (developer terms pages not reachable) | Yes: hosted `https://mcp.notion.com/mcp` over OAuth ([MCP][eda-notion-mcp]); the self-hosted `makenotion/notion-mcp-server` is "no longer actively maintained or supported" ([repo][eda-notion-gh]) |
| SAP | Unverified (api.sap.com and help.sap.com need JavaScript the fetcher could not render) | Unverified (same pages) | Unverified (same pages) | Unverified (API policy page returned HTTP 403) | No general business-data server found; for products and tooling: LeanIX MCP Server ([repo][eda-sap-leanix]), an Integration Suite MCP Gateway sample ([repo][eda-sap-imcp]), MDK ([repo][eda-sap-mdk]) and an Asset Administration Shell adapter ([repo][eda-sap-aas]) (GitHub search of the SAP and SAP-samples orgs) |
| Workday | REST and integration system user: unverified; Workday says its "REST, SOAP, GraphQL, and RaaS catalog remains the standard for system-to-system integrations" ([agent tools][eda-wd-tools]) | Unverified (developer.workday.com returned no text) | Agents get "a unique identity (Agent System User) for authentication, authorization and auditing" ([system of record][eda-wd-asor]) | Unverified (no AI-specific legal page found; the Acceptable Use Policy PDF was not read) | Yes, early: "Agent-Ready Tools are available in Early Availability for MCP-based agent stacks." ([blog][eda-wd-blog]); the tools "Scope every action to the user's identity" ([agent tools][eda-wd-tools]) |
| OpenCloud | OIDC; app tokens for clients that cannot use OIDC ([auth-app][eda-oc-app], read 2026-11-26) | Community Edition "can be run yourself free of charge"; Basic 2 €, Professional 4 € and Premium 8 € per user per month, from 100 users ([plans][eda-oc-subs]); Apache-2.0 ([repo][eda-oc-gh]) | No app-only grant found: app tokens belong to a user ([auth-app][eda-oc-app]) | Unverified (no terms page read) | `opencloud-eu/opencloud-mcp` (Apache-2.0), in "Lab status", acts "always as the signed-in user" ([repo][eda-oc-mcp]) |
| Nextcloud | User-bound: Login Flow v2, an app password "for WebDAV clients and scripts", OAuth2 for "only confidential clients" ([Login Flow][eda-nc-lf], [WebDAV][eda-nc-dav], [OAuth2][eda-nc-oauth]) | Server AGPL-3.0 ([repo][eda-nc-gh]); Community vs Enterprise terms: unverified | No app-only grant found; app passwords belong to a user ([WebDAV][eda-nc-dav]) | Unverified (nextcloud.com unreachable from here) | Yes, inside the Context Agent app: "Context Agent exposes an MCP server that can be used by other large language models or applications", authenticated with an app password ([Context Agent][eda-nc-ca]) |

Reading the table (our synthesis, not a vendor statement):

- **Hosted MCP servers mostly act as a signed-in user.** Workday, OpenCloud and the Work IQ server say
  so outright; Slack's uses user tokens and Nextcloud's a user's app password. ServiceNow's answer for
  agents with no user present is a dedicated integration user signed in once. An unattended agent
  otherwise goes through the REST API with an app identity (Databricks, Salesforce, Box, AWS, Microsoft
  Graph) or, in Google Workspace, a service account that impersonates a user.
- **Training clauses point two ways.** Slack bars the *app provider* from training a large language
  model on API data; Google Cloud, Snowflake and Box bind *themselves* not to train on customer data
  without consent.
- **Automation clauses exist but rarely name agents.** Box §10(d), the Databricks AUP and Atlassian
  §6(d) restrict automated access; only the Databricks AUP names agents (computer-use agents), and none
  of the pages read says how these clauses apply to an agent calling the vendor's API with its own
  credentials. Check the vendor's terms before building on it.

## Synthesis

Three tiers, one axis — **who sets and owns the goals**:

- **Enterprise platforms** instrument and govern agents that execute *human-authored* objectives. Strong on governance, identity, and audit; silent on autonomous goal origination and per-run attribution.
- **OSS runtimes** hand you the operating environment but leave the goal/attribution model to you.
- **The estate pattern** wires the missing loop — machine-writable goals, per-run `cost_usd` + `outcome` tracing, cost gates — on top of OSS primitives.

The enterprise "agent OS" is real as a **governance-and-authoring layer**; it is not (yet) an **autonomous goal-attribution system**. That gap is the research thread this corpus tracks in [goal-tracking-attribution-landscape][goal-attr].

## Cross-References

- [goal-tracking-attribution-landscape.md][goal-attr] — the agent-native goal/attribution loop these platforms do not close
- [databricks-genie-analysis.md][genie] · [autoagent-analysis.md][autoagent] · [odysseus-analysis.md][odysseus] · [goose-analysis.md][goose] · [octop-analysis.md][octop] — per-tool deep dives
- [agent-frameworks-infrastructure-landscape.md][frameworks] — multica + the broader orchestration catalog
- [ag-ui-protocol-landscape.md][ag-ui] — the AG-UI protocol none of these enterprise platforms adopt

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| HugAgentOS (ZJU-REAL) | (criterion 3) 635 stars, last push 2026-11-20 (`gh api` 2026-11-22); no paper (arXiv search for the name returns nothing), no named independent users and no measured benefit in the README. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | [ZJU-REAL/HugAgentOS](https://github.com/ZJU-REAL/HugAgentOS) |

## Sources

| Source | Content |
|---|---|
| [M365 Copilot pricing][m365-pricing-ent], [Copilot Studio pricing][m365-pricing-cs], [billing rates][cs-billing-rates], [Agentforce pricing][agentforce-pricing], [Flex Credits rate card][sf-rate-card] | Rates for the worked example; Learn billing rates, the rate card and the Salesforce pricing page confirmed from raw text 2026-11-20; Microsoft pricing pages from the rendered en-us pages (headless browser) 2026-11-20 |
| [Microsoft 365 alternatives](#microsoft-365-alternatives-and-their-ai-assistants) (read 2026-12-07): Microsoft [Business Basic][sx-ms-basic], Google [pricing][sx-goog], Zoho [pricing][sx-zoho], Proton [plans][sx-proton] and [Lumo][sx-lumo] (plus [Lumo privacy][sx-lumo-privacy] and [Lumo 2.0][sx-lumo-2], read 2026-12-24), Infomaniak [kSuite Pro][sx-kpro] and [Euria][sx-euria], Nextcloud [Assistant][sx-nc-assistant], [overview][sx-nc-overview] and [AI as a Service][sx-nc-aaas], [OpenCloud docs][sx-oc-docs], [ownCloud docs][sx-owncloud-docs], [openDesk][sx-opendesk], [La Suite][sx-lasuite], [OpenCloud home][sx-oc-home], [ocis-mcp-server][sx-ocis-mcp], AWS [WorkMail][sx-aws-wm] and [Quick][sx-aws-quick] | Vendor pages for the matrix; licences from the GitHub repos ([assistant][sx-nc-assistant-gh], [context_agent][sx-nc-ca-gh], [context_chat][sx-nc-cc-gh], [llm2][sx-nc-llm2-gh], [oCIS][sx-ocis-gh], [core][sx-owncloud-core-gh]) |
| [Notion, "A new shape for work"][notion-shape] | Vendor field guide: context system plus factories, synced context over direct tool access, autonomy and permissions advice; undated, numbers not evidenced (read 2026-12-04) |
| [Salesforce Agentforce (news)][agentforce] | Agentforce 360 "digital labor" platform; per-action/Flex-Credit billing |
| [salesforce/einstein-platform][einstein] | LLM Open Connector spec (Apache-2.0) — the OSS-adjacent connector piece |
| [Microsoft Copilot Studio overview][copilot-studio] | "Platform for building and managing agents"; declarative + autonomous agents |
| [ServiceNow Otto (newsroom)][servicenow] | Otto release (2026-05-05); calls ServiceNow "the AI control tower"; names no Studio, Orchestrator or Action Fabric |
| [ServiceNow AI Control Tower launch][sn-launch], [2026 expansion][sn-expand] (newsroom); Brazil release notes (`servicenow.com/community/upgrades-and-patching-blogs/discover-what-s-new-in-the-servicenow-brazil-release-blog-series/ba-p/3617256`), Welcome Guide (`servicenow.com/community/si-control-tower-articles/ai-control-tower-welcome-guide/ta-p/3560221`), licensing post (`servicenow.com/community/upgrades-and-patching-forum/servicenow-ai-native-licensing-in-2026-a-practical-guide-to/m-p/3565858`) (community, not product docs; plain text because the community site returns 403 to link checkers) | Control Tower GA, pillars, rename, inventory, bundling |
| [IBM AI Asset Discovery][ibm-discovery], [Workday ASOR][wd-asor-page] | Registry rows (first-party pages) |
| [SAP Joule Studio (news)][sap-joule] | "AI-first development environment"; design-time NL→PRD→code→tests |
| [Databricks Genie analysis][genie] | Agentic data coworker; Genie Ontology context graph |
| [Glean — "Introducing independent agents"][glean] | AI coworker agents; independent identity, memory, proactive action |
| [Lyzr docs][lyzr-docs], [ADK overview][lyzr-adk], [MCP][lyzr-mcp], [A2A][lyzr-a2a], [pricing][lyzr-pricing] | Lyzr deployment modes, SDK and models, MCP/A2A support, tiers |
| [Palantir AIP docs][palantir-ontology]: [Chatbot Studio tools][palantir-chatbot-tools], [Agent Studio rename][palantir-agent-studio], [AIP Logic][palantir-logic], [supported LLMs][palantir-llms], [Ontology MCP][palantir-omcp], [Palantir MCP][palantir-pmcp], [security][palantir-security], [observability][palantir-observability], [platforms][palantir-platforms] | Ontology as tool surface, tool types and Action confirmation, Logic staging, Claude availability, two MCP servers, governance wording, Apollo, k-LLM (read 2026-12-13) |
| [Lyzr Opencontroller page][lyzr-opencontroller] | Marketing page (checked 2026-11-18): pitches a single control plane over all of an org's agents; no docs or repo link on it, so treat the capability as a vendor claim |
| Gartner — 2026 Hype Cycle for Agentic AI (gartner.com; bot-blocked, not link-checked) | First-party anchor for the formal category "AI agent development platforms" |
| [A2A specification][a2a-spec] | Agent Card, discovery (§ 8.2), signing (§ 8.4); latest released version 1.0.0 (read 2026-11-20) |
| [MCP Registry: about][mcp-registry], [versioning][mcp-registry-versioning], [FAQ][mcp-registry-faq] | Preview status, public-only metadata, immutable versions, `deleted` status (read 2026-11-20) |
| [AWS Agent Registry GA][aws-agent-registry-ga], [concepts][aws-registry-concepts], [curating][aws-registry-curating] | GA 2026-08-31, record types and versions, roles, deprecation (read 2026-11-20) |
| [Google Cloud Agent Registry overview][gcp-agent-registry], [Agent Platform page][gcp-agent-registry-govern] | Governance project, management boundary, automatic vs manual registration, Agent Gateway (read 2026-11-20); GA date from the [release notes][gcp-agent-platform-relnotes] |
| [Microsoft Agent 365 overview][agent365-overview] | Registry per-agent owner, usage and risk; Copilot Credits by user, group, agent and service (read 2026-11-20) |
| [Use the Microsoft Copilot harness with prompt agents][foundry-copilot-harness] | Foundry's own "Copilot harness" — a different thing from Copilot Studio's harness |
| [Hosted agents in Foundry Agent Service][foundry-hosted-agents] | Foundry hosted agents — containerized, bring-your-own-framework; no stated preview/GA status |
| [Microsoft Foundry Agent Service (product page)][foundry-agent-service] | Marketing-page-only "managed runtime" wording for hosted agents |
| [AutoAgent][autoagent] · [Odysseus][odysseus] · [Goose][goose] · [multica][frameworks] · [Octop][octop] | OSS self-operating workspaces / runtimes (in-corpus analyses) |
| [polyforge-orchestrator][polyforge] · [office-forge-orchestrator][office-forge] · [liminal-flux-gh-acc][liminal] | qte77 estate self-operating orchestrators (public repos) |
| Enterprise data APIs ([section](#enterprise-data-apis-for-agents)): Microsoft [auth][eda-ms-auth], [Chat API][eda-ms-chat], [Retrieval API][eda-ms-retrieval], [API Terms][eda-ms-terms], [Graph MCP][eda-ms-mcp]; Google [Workspace auth][eda-gw-auth], [service accounts][eda-g-sa], [User Data Policy][eda-g-udp], [Workspace MCP][eda-gw-mcp], [BigQuery auth][eda-bq-auth], [Cloud Service Terms][eda-gcp-terms], [Cloud MCP][eda-gcp-mcp]; Salesforce [OAuth][eda-sf-oauth], [client credentials][eda-sf-cc], [CLI MCP][eda-sf-mcp], [Hosted MCP Servers][eda-sf-hosted]; Databricks [auth][eda-dbx-auth], [M2M][eda-dbx-m2m], [AUP][eda-dbx-aup], [MCPs][eda-dbx-mcp]; AWS [Gateway outbound auth][eda-aws-gw], [awslabs/mcp][eda-aws-labs] | Read 2026-11-27 (Workspace, Microsoft, Salesforce, Databricks, AWS, Google Cloud) |
| Atlassian [Jira auth][eda-jira-auth], [rate limits][eda-atl-rate], [Developer Terms][eda-atl-terms], [Rovo MCP][eda-atl-mcp]; Slack [tokens][eda-slack-tokens], [API Terms][eda-slack-terms], [MCP][eda-slack-mcp]; ServiceNow community articles: [REST auth][eda-sn-auth], [MCP FAQ][eda-sn-faq], [Action Fabric][eda-sn-fabric]; Snowflake [SQL API auth][eda-snow-auth], [MCP][eda-snow-mcp], [AI Terms][eda-snow-ai] | Read 2026-11-27; ServiceNow product docs and legal pages could not be read, so its cells rest on community articles |
| Box [auth][eda-box-auth], [as-user][eda-box-asuser], [pricing][eda-box-pricing], [ToS][eda-box-tos], [AI AUP][eda-box-aup], [MCP][eda-box-mcp]; Notion [authorization][eda-notion-auth], [tokens][eda-notion-pat], [MCP][eda-notion-mcp], [repo][eda-notion-gh]; SAP [LeanIX plugins][eda-sap-leanix], [MCP Gateway sample][eda-sap-imcp], [MDK][eda-sap-mdk], [AAS][eda-sap-aas]; Workday [agent tools][eda-wd-tools], [system of record][eda-wd-asor], [blog][eda-wd-blog]; OpenCloud [auth-app][eda-oc-app], [plans][eda-oc-subs], [repo][eda-oc-gh], [MCP][eda-oc-mcp]; Nextcloud [Login Flow][eda-nc-lf], [WebDAV][eda-nc-dav], [OAuth2][eda-nc-oauth], [Context Agent][eda-nc-ca], [repo][eda-nc-gh] | Read 2026-11-27 (OpenCloud auth-app 2026-11-26); SAP, Workday and Notion terms pages not readable. The Box legal and pricing pages and the Snowflake AI Terms return 403 to the link checker and are excluded there; they were verified live with polyfetch on 2026-11-27 |

[ms-analysis]: ../agents/microsoft-365-copilot-analysis.md
[ms-stack]: ../agents/microsoft-agent-stack-analysis.md
[ms-cowork]: ../agents/microsoft-365-copilot-agents-analysis.md#microsoft-copilot-cowork-ga-june-2026
[ms-da]: ../agents/microsoft-365-copilot-agents-analysis.md#declarative-agents
[ms-residency]: ../agents/microsoft-365-copilot-analysis.md#residency-only-two-claude-models-in-the-eu-data-boundary-claude-on-foundry-has-no-eu-data-zone-either
[ms-grounding]: ../agents/microsoft-agent-stack-analysis.md#grounding-layers
[ms-licences]: ../agents/microsoft-agent-stack-analysis.md#licences-2026-11-18
[ms-timeline]: ../agents/microsoft-365-copilot-analysis.md#timeline
[ms-managed-runtime]: ../agents/microsoft-365-copilot-agents-analysis.md#microsoft-copilot-managed-runtime-preview
[sf-surfaces]: ../agents/salesforce-agentforce-analysis.md#naming-lineage-agentexchange-role-products-and-agent-surfaces
[sf-products]: ../agents/salesforce-agentforce-analysis.md#products-and-timeline-what-agentforce-360-comprises
[sf-script]: ../agents/salesforce-agentforce-analysis.md#agent-script-and-agentforce-dx
[sf-claude]: ../agents/salesforce-agentforce-analysis.md#claude-inside-salesforces-trust-boundary-via-amazon-bedrock
[sf-status]: ../agents/salesforce-agentforce-analysis.md#announced-vs-shipped
[sf-pricing]: ../agents/salesforce-agentforce-analysis.md#pricing-flex-credits-rate-card-as-of-2026-11-03
[sf-licences]: ../agents/salesforce-agentforce-analysis.md#licences-and-roles-for-agentforce-agents
[m365-pricing-ent]: https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise
[m365-pricing-cs]: https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/copilot-studio
[cs-billing-rates]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
[agentforce-pricing]: https://www.salesforce.com/agentforce/pricing/
[sf-rate-card]: https://www.salesforce.com/en-us/wp-content/uploads/sites/4/assets/pdf/agentforce/Flex-Credits-Rate-Card-11.3.2026.pdf
[agentforce]: https://www.salesforce.com/news/stories/agentforce-operations-announcement/
[sf-agentforce-analysis]: ../agents/salesforce-agentforce-analysis.md
[einstein]: https://github.com/salesforce/einstein-platform
[copilot-studio]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio
[copilot-studio-whats-new]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
[sn-launch]: https://newsroom.servicenow.com/press-releases/details/2025/ServiceNow-Launches-AI-Control-Tower-a-Centralized-Command-Center-to-Govern-Manage-Secure-and-Realize-Value-From-Any-AI-Agent-Model-and-Workflow/
[sn-expand]: https://newsroom.servicenow.com/press-releases/details/2026/ServiceNow-expands-AI-Control-Tower-to-discover-observe-govern-secure-and-measure-AI-deployed-across-any-system-in-the-enterprise/
[ibm-discovery]: https://www.ibm.com/new/announcements/ai-asset-discovery-in-watsonx-governance
[wd-asor-page]: https://www.workday.com/en-us/ai-platform/agent-system-of-record.html
[servicenow]: https://newsroom.servicenow.com/press-releases/details/2026/ServiceNow-Otto-creates-the-unified-AI-experience-for-the-enterprise/default.aspx
[sap-joule]: https://news.sap.com/2026/05/new-joule-studio-enterprise-scale-agentic-development/
[glean]: https://www.glean.com/blog/introducing-independent-agents
[lyzr-docs]: https://docs.lyzr.ai/
[lyzr-adk]: https://docs.lyzr.ai/enterprise/adk/overview
[lyzr-mcp]: https://docs.lyzr.ai/enterprise/agent-studio/tools/MCP
[lyzr-a2a]: https://docs.lyzr.ai/enterprise/integrations/a2a-protocol
[lyzr-pricing]: https://www.lyzr.ai/pricing/
[lyzr-opencontroller]: https://www.lyzr.ai/opencontroller/
[octop]: ../agents/octop-analysis.md
[polyforge]: https://github.com/qte77/polyforge-orchestrator
[office-forge]: https://github.com/qte77/office-forge-orchestrator
[liminal]: https://github.com/qte77/liminal-flux-gh-acc
[goal-attr]: ../../sdlc-lcm/goal-tracking-attribution-landscape.md
[palantir-ontology]: https://www.palantir.com/docs/foundry/ontology/overview/
[palantir-chatbot-tools]: https://www.palantir.com/docs/foundry/chatbot-studio/tools/
[palantir-logic]: https://www.palantir.com/docs/foundry/logic/overview/
[palantir-agent-studio]: https://palantir.com/docs/foundry/agent-studio/overview/
[palantir-llms]: https://www.palantir.com/docs/foundry/aip/supported-llms/
[palantir-omcp]: https://www.palantir.com/docs/foundry/ontology-mcp/overview/
[palantir-pmcp]: https://www.palantir.com/docs/foundry/palantir-mcp/overview
[palantir-security]: https://www.palantir.com/docs/foundry/aip/aip-security
[palantir-observability]: https://www.palantir.com/docs/foundry/aip-observability
[palantir-platforms]: https://www.palantir.com/docs/foundry/architecture-center/platforms
[genie]: ../agents/databricks-genie-analysis.md
[autoagent]: autoagent-analysis.md
[odysseus]: ../agents/odysseus-analysis.md
[goose]: ../agents/goose-analysis.md
[frameworks]: agent-frameworks-infrastructure-landscape.md
[ag-ui]: ../protocols/ag-ui-protocol-landscape.md
[managed-runtime-licensing-faq]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-faq?view=o365-worldwide
[foundry-copilot-harness]: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness
[foundry-hosted-agents]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents
[foundry-agent-service]: https://azure.microsoft.com/en-us/products/ai-foundry/agent-service
[m365-copilot-harness]: ../agents/microsoft-365-copilot-agents-analysis.md#three-things-called-harness
[a2a-spec]: https://a2a-protocol.org/latest/specification/
[mcp-registry]: https://modelcontextprotocol.io/registry/about
[mcp-registry-versioning]: https://modelcontextprotocol.io/registry/versioning
[mcp-registry-faq]: https://modelcontextprotocol.io/registry/faq
[aws-agent-registry-ga]: https://aws.amazon.com/about-aws/whats-new/2026/08/aws-agent-registry-generally-available
[aws-registry-concepts]: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-concepts.html
[aws-registry-curating]: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-curating.html
[gcp-agent-registry]: https://docs.cloud.google.com/agent-registry/overview
[aws-agentcore-regions]: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-regions.html
[gcp-agent-platform-relnotes]: https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
[gcp-agent-registry-govern]: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/agent-registry
[agent365-overview]: https://learn.microsoft.com/en-us/microsoft-agent-365/overview
[m365-agent365]: ../agents/microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills
[sf-agentforce-registry]: ../agents/salesforce-agentforce-analysis.md#agentforce-registry-and-mulesoft-agent-fabric
[ag-ui-a2a]: ../protocols/ag-ui-protocol-landscape.md#a2a-agent-to-agent-protocol
[gcp-stack]: ../agents/google-cloud-agent-stack-analysis.md
[cc-fleet]: ../../cc-native/configuration/CC-managed-settings-fleet-analysis.md
[ms-graph-copilot]: ../agents/microsoft-365-copilot-agents-analysis.md#microsoft-graph-copilot-apis-learn-read-2026-11-26
[eda-ms-auth]: https://learn.microsoft.com/en-us/graph/auth/auth-concepts
[eda-ms-chat]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/chat/overview
[eda-ms-retrieval]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/retrieval/overview
[eda-ms-terms]: https://learn.microsoft.com/en-us/legal/microsoft-apis/terms-of-use
[eda-ms-mcp]: https://learn.microsoft.com/en-us/graph/mcp-server/overview
[eda-gw-auth]: https://developers.google.com/workspace/guides/auth-overview
[eda-g-sa]: https://developers.google.com/identity/protocols/oauth2/service-account
[eda-g-udp]: https://developers.google.com/terms/api-services-user-data-policy
[eda-gw-mcp]: https://developers.google.com/workspace/guides/configure-mcp-servers
[eda-sf-oauth]: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_oauth_and_connected_apps.htm
[eda-sf-cc]: https://help.salesforce.com/s/articleView?id=sf.remoteaccess_oauth_client_credentials_flow.htm
[eda-sf-mcp]: https://github.com/salesforcecli/mcp
[eda-sf-hosted]: https://developer.salesforce.com/docs/platform/hosted-mcp-servers/overview
[eda-dbx-auth]: https://docs.databricks.com/aws/en/dev-tools/auth/
[eda-dbx-m2m]: https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m
[eda-dbx-aup]: https://www.databricks.com/legal/acceptable-use-policy
[eda-dbx-mcp]: https://docs.databricks.com/aws/en/agents/mcp-tools/built-in-mcp-services
[eda-aws-gw]: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-outbound-auth.html
[eda-aws-labs]: https://github.com/awslabs/mcp
[eda-bq-auth]: https://docs.cloud.google.com/bigquery/docs/authentication
[eda-gcp-terms]: https://cloud.google.com/terms/service-terms
[eda-gcp-mcp]: https://docs.cloud.google.com/mcp/supported-products
[eda-jira-auth]: https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/
[eda-atl-rate]: https://developer.atlassian.com/cloud/confluence/rate-limiting/
[eda-atl-terms]: https://developer.atlassian.com/platform/marketplace/atlassian-developer-terms/
[eda-atl-mcp]: https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/
[eda-slack-tokens]: https://docs.slack.dev/authentication/tokens
[eda-slack-terms]: https://slack.com/terms-of-service/api
[eda-slack-mcp]: https://docs.slack.dev/ai/slack-mcp-server/
[eda-sn-auth]: https://www.servicenow.com/community/platform-privacy-security-blog/eliminating-basic-auth-across-all-inbound-surfaces-rest-apis/ba-p/3552359
[eda-sn-faq]: https://www.servicenow.com/community/servicenow-otto-articles/mcp-server-console-faq/ta-p/3550125
[eda-sn-fabric]: https://www.servicenow.com/community/servicenow-otto-articles/action-fabric-mcp-server-mcp-client-and-a2a-explained/ta-p/3557794
[eda-snow-auth]: https://docs.snowflake.com/en/developer-guide/sql-api/authenticating
[eda-snow-mcp]: https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-agents-mcp
[eda-snow-ai]: https://www.snowflake.com/en/legal/optional-offerings/offering-specific-terms/ai-features/ai-terms/
[eda-box-auth]: https://developer.box.com/guides/authentication/
[eda-box-asuser]: https://developer.box.com/guides/authentication/jwt/as-user/
[eda-box-mcp]: https://developer.box.com/guides/box-mcp/
[eda-box-pricing]: https://www.box.com/pricing
[eda-box-tos]: https://www.box.com/legal/termsofservice
[eda-box-aup]: https://www.box.com/legal/boxaiacceptableusepolicy
[eda-notion-auth]: https://developers.notion.com/guides/get-started/authorization
[eda-notion-pat]: https://developers.notion.com/guides/connections-and-tokens/personal-access-tokens
[eda-notion-mcp]: https://developers.notion.com/docs/mcp
[eda-notion-gh]: https://github.com/makenotion/notion-mcp-server
[eda-sap-leanix]: https://github.com/SAP/leanix-ai-plugins
[eda-sap-imcp]: https://github.com/SAP-samples/integration-mcp-gateway
[eda-sap-mdk]: https://github.com/SAP/mdk-mcp-server
[eda-sap-aas]: https://github.com/SAP/aas-mcp-server
[eda-wd-tools]: https://www.workday.com/en-us/ai-platform/agent-tools-mcp.html
[eda-wd-asor]: https://www.workday.com/en-us/ai-platform/agent-system-of-record.html
[eda-wd-blog]: https://blog.workday.com/en-us/workday-agentic-era-paths-build.html
[eda-oc-app]: https://github.com/opencloud-eu/docs/blob/main/docs/_static/env-vars/auth-app_readme.md
[eda-oc-subs]: https://opencloud.eu/en/subscription-support
[eda-oc-gh]: https://github.com/opencloud-eu/opencloud
[eda-oc-mcp]: https://github.com/opencloud-eu/opencloud-mcp
[eda-nc-lf]: https://docs.nextcloud.com/server/latest/developer_manual/client_apis/LoginFlow/index.html
[eda-nc-dav]: https://docs.nextcloud.com/server/latest/developer_manual/client_apis/WebDAV/basic.html
[eda-nc-oauth]: https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/oauth2.html
[eda-nc-ca]: https://docs.nextcloud.com/server/latest/admin_manual/ai/app_context_agent.html
[eda-nc-gh]: https://github.com/nextcloud/server
[sx-ms-basic]: https://www.microsoft.com/en-us/microsoft-365/business/microsoft-365-business-basic
[sx-goog]: https://workspace.google.com/pricing
[sx-zoho]: https://www.zoho.com/workplace/pricing.html
[sx-proton]: https://proton.me/business/plans
[sx-lumo]: https://proton.me/lumo
[sx-lumo-privacy]: https://proton.me/support/lumo-privacy
[sx-lumo-2]: https://proton.me/blog/lumo-2
[sx-kpro]: https://www.infomaniak.com/en/ksuite/ksuite-pro/prices
[sx-euria]: https://www.infomaniak.com/en/euria
[ik-ai]: ../../cc-native/configuration/CC-model-provider-configuration.md#infomaniak-ai-swiss-hosted-openai-compatible
[sx-nc-assistant]: https://docs.nextcloud.com/server/latest/admin_manual/ai/app_assistant.html
[sx-nc-overview]: https://docs.nextcloud.com/server/latest/admin_manual/ai/overview.html
[sx-nc-aaas]: https://docs.nextcloud.com/server/latest/admin_manual/ai/ai_as_a_service.html
[sx-nc-assistant-gh]: https://github.com/nextcloud/assistant
[sx-nc-ca-gh]: https://github.com/nextcloud/context_agent
[sx-nc-cc-gh]: https://github.com/nextcloud/context_chat
[sx-nc-llm2-gh]: https://github.com/nextcloud/llm2
[sx-oc-docs]: https://docs.opencloud.eu/
[sx-owncloud-docs]: https://doc.owncloud.com/
[sx-ocis-mcp]: https://github.com/owncloud/ocis-mcp-server
[sx-ocis-gh]: https://github.com/owncloud/ocis
[sx-owncloud-core-gh]: https://github.com/owncloud/core
[sx-oc-home]: https://opencloud.eu/en
[sx-opendesk]: https://www.opendesk.eu/en
[sx-lasuite]: https://lasuite.numerique.gouv.fr/
[aws-stack]: ../agents/aws-agent-stack-analysis.md
[sx-aws-wm]: https://aws.amazon.com/workmail/
[sx-aws-quick]: https://aws.amazon.com/quick/pricing/
[notion-shape]: https://www.notion.com/a-new-shape-for-work
