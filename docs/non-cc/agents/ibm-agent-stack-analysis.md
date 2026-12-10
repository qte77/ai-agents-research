---
title: IBM Agent Stack Analysis — watsonx Orchestrate, its Agent Development Kit and IBM Bob
purpose: First-party fact-check of IBM's agent stack (watsonx Orchestrate, ADK, MCP/A2A, models incl. Claude, identity, licences, regions) and IBM Bob, its coding agent, with list prices.
created: 2026-11-20
updated: 2026-12-10
status: assess
---

**Details:** Feeds the cloud-agent-stacks synthesis (plan 0014 K34). Scope is the business-and-dev agent path on IBM: **watsonx Orchestrate** (agent builder,
runtime, catalog) and its open-source **Agent Development Kit (ADK)**. ML training is out of scope; data
platforms are only linked ([data-platforms-lakehouse-landscape.md][data-platforms]). No watsonx Orchestrate prices are
given; licence metrics are named only. The [IBM Bob section](#ibm-bob-coding-agent) is the exception: it records Bob's published list prices (read 2026-11-27). Evidence is as of 2026-11-20 (the IBM Bob section: 2026-11-27) and labelled *documented* (vendor
docs read now), *index entry only* (listed in the ADK docs index, page not read) or **unverified**
(could not be read first-party). The IBM product docs site (`ibm.com/docs`) and
`cloud.ibm.com/docs` are JavaScript-rendered and were not read, so IAM role names and workforce SSO stay unverified (re-tried 2026-11-20 with a headless browser: `ibm.com/docs` returned 403 and `cloud.ibm.com/docs` failed at the network layer); the
ADK docs site and the pricing page were readable.

## What each name is

| Name | What it is | Evidence |
|---|---|---|
| watsonx Orchestrate | IBM's SaaS agent platform: build native agents, import external ones, tools/catalog, control plane, chat channels | documented ([ADK docs][adk-agents], [pricing page][wxo-pricing]) |
| Agent Development Kit (ADK) | Python library + `orchestrate` CLI to author, import and deploy agents/tools; the ADK repo is MIT-licensed | documented ([repo][adk-repo], licence field via GitHub API) |
| Developer Edition | local, self-contained copy of Orchestrate run via a docker engine for iteration before connecting to a remote instance; needs a valid Developer Edition licence | documented ([ADK README][adk-readme], [setup][adk-setup]) |
| watsonx.ai agents / Agent Lab | IBM's model-platform side; Orchestrate can register watsonx.ai agents as *external* agents | documented for external-agent registration ([agents overview][adk-agents]); Agent Lab itself **unverified** |
| IBM Bob | IBM's coding and SDLC agent, separate from Orchestrate; see [IBM Bob](#ibm-bob-coding-agent) | documented (read 2026-11-27) |
| watsonx.governance | AI Asset Discovery finds agents on supported platforms (AWS Bedrock, Azure AI Foundry, watsonx.orchestrate) and surfaces them for governance | documented as announced 2026-07-09; GA or preview not stated ([announcement][wxg-discovery], read 2026-12-10); lifecycle monitoring itself still unverified; the ADK docs expose a "governance-monitoring" API (agent monitoring setup), see [Governance hooks](#governance-hooks) |

## Build and runtime

- **Native agents** combine an LLM, instructions, tools, collaborator agents, optional knowledge and
  optional scheduling; **external agents** are integrated from other platforms (watsonx.ai,
  Salesforce Agentforce, third-party frameworks) through protocols such as `external_chat` or Agent-to-Agent Protocol (A2A)
  (documented, [agents overview][adk-agents]).
- ADK 2.20.0 (2026-11-11 per the [release notes][adk-release]) adds live-agent escalation, registering
  external agents for the **control plane only**, PKCE for OAuth 2.0 authorization-code connections and
  an `external_chat/A2A/1.0.0` provider. GitHub's latest *release* object is 2.19.1 (2026-10-22, as of
  2026-11-20; MIT), so the docs run ahead of GitHub releases — treat the docs date as the newer signal.
- Agents are versioned and released per **environment** (draft/live) through ADK commands and an
  agent-releases API (index entry only, [docs index][adk-index]).
- Memory: an Agentic SDK exposes `/memories` and `/memories/search` APIs for "runs-on" custom agents
  ([memory page][adk-memory]); runtime memory for native agents beyond that was not read.

## Models and Claude

- Built-in models listed in the [LLM docs][adk-llm]: gpt-oss-120b (Groq or AWS Bedrock; watsonx.ai on
  AWS GovCloud), Gemma 4 31B via Bedrock (public preview), GPT-5.4 via Azure OpenAI, and
  **claude-sonnet-4-6 via AWS Bedrock (public preview)**.
- Claude is "available only on SaaS tenants (not available in EU regions, HIPAA, AWS GovCloud
  environments, or Developer Edition)" ([LLM docs][adk-llm], [availability][adk-llmstart], as of
  2026-11-20). Regions: AWS us-east-1, ap-southeast-1, ap-south-1; IBM Cloud Dallas, Toronto, Sydney,
  Tokyo, São Paulo. The availability table also shows no on-premises support.
- Bring-your-own: virtual models can be registered for providers including `anthropic` (API key via a
  connection) and Bedrock-hosted Claude ([managing models][adk-llm]); model policies (public preview)
  add load-balance/fallback across virtual models ([policies][adk-policies]). Premier models such as
  GPT-5.4 are off by default and need a tenant admin to enable them; the docs state they add cost
  measured in MAUs ([premier models][adk-premier]).

## MCP and A2A

- **MCP:** local and remote Model Context Protocol (MCP) toolkits can be imported as tools, and a page titled "Running
  agentic workflows with MCP (Public Preview)" exists (both **index entry only**, [docs
  index][adk-index]); the ADK agent-design docs list "MCP tools & integration considerations" (also
  index entry only).
- **A2A:** external agents can be discovered from an A2A agent card; A2A 1.0.0 provider added in ADK
  2.20.0; LangGraph agents can be A2A-enabled ([connect to external agents][adk-connect]).
- **A2A server role:** the ADK API reference for the "supported A2A protocol versions" call ([page][adk-a2av],
  read 2026-11-20) says the client role is implemented and the server role is "not yet implemented"
  (the call returns HTTP 501 for `role=server`). That is documented, but it is an API-reference
  description of the server API with no stated ADK or product version (its OpenAPI block shows `version: 0.1.0`), so it may lag the product; treat
  "no Orchestrate-agent A2A endpoint" as the documented position, not a re-tested one.

## Identity, IdP and least privilege

- **Authentication to an instance** (documented, [environment page][adk-env]): environment types
  `ibm_iam` (IBM Cloud IAM), `mcsp` (AWS, Multi-Cloud SaaS Platform; v2 by default) and `cpd` (on-prem);
  a custom IAM token endpoint is required for HIPAA clusters.
- **Connections** carry per-tool credentials (OAuth2, API key, SSO on-behalf-of); a tutorial shows
  OAuth On-Behalf-Of SSO from Microsoft Entra ID to Workday ([index][adk-index]). This is outbound
  agent-to-system identity; **no separate "agent identity" object** was found.
- **IdP (workforce SSO into Orchestrate):** **unverified.** The only first-party SSO material read is
  the Entra-to-Workday outbound tutorial above; IBM IAM federation/App ID options were not confirmed.
- **Roles for build/deploy/invoke:** **not confirmed.** IBM Cloud IAM role pages (`ibm.com/docs`,
  `cloud.ibm.com/docs`) are JS-rendered and were not read, 2026-11-20. No role names are given here.

## Governance hooks

The ADK API index lists tenant-permission sync/revoke, model-policy and "governance-monitoring"
endpoints (check availability, set up and read agent monitoring). The enterprise-OS doc compares how
registries/inventories work across vendors: see
[Agent registries compared][registries]; IBM is not a row there as of this pass.

## Licences — who needs one

From the [pricing page][wxo-pricing] (plan names and allowance *types* only, no prices):

- Plans: Trial (30-day free), Essentials, Standard, Premium (Premium adds data isolation, HIPAA-ready
  option; contact sales).
- The tiers are differentiated by **monthly active users (MAU) allowance**, **messages per month**,
  document volume for agent knowledge, channels (webchat, voice, Slack, Teams) and caps on message
  use per user. This is a consumption/capacity model keyed to *active users*, not a named per-seat
  licence (reading of the table; vendor documents, not a contract).
- Premier LLMs and some add-on agents are separately metered (MAU-based or API-call allowances).
- The ADK repo is MIT-licensed, but the [Developer Edition setup page][adk-setup] states you need a
  valid Developer Edition licence, obtained by purchasing a SaaS or on-premises licence or via IBM
  Sales; sign-in is by watsonx Orchestrate account (including a 30-day trial), myIBM entitlement key
  or a custom image registry. So the ADK is open source; running the Developer Edition is not free
  of an Orchestrate entitlement.

## IBM Bob (coding agent)

IBM Bob is a separate product from watsonx Orchestrate: IBM's AI coding and software-development-lifecycle (SDLC)
agent, which its [docs][bob-docs] call "an AI SDLC (Software Development Lifecycle) partner". The launch release calls it the evolution of IBM's code assistants:
existing watsonx Code Assistant (WCA) clients stay supported and get an adoption path to Bob ([launch release][bob-news]).
Evidence below is documented (IBM's own pages), with marketing quotes and customer testimonials on the
[product page][bob-home] left out.

- **Surfaces.** An IDE (Agent, Ask and Plan modes), Bob Shell for the command line and CI/CD
  pipelines, subagents you approve before each spawn, MCP (the client moved to the 2026-07-28 spec in the
  September 2026 release, and HTTP+SSE transport was removed), skills, hooks and plugin directories, plus
  Bobalytics for usage analytics ([docs][bob-docs], [September release post][bob-sep], posted 2026-10-01). Premium packages add modes,
  skills and workflows for DevSecOps, Java modernization, IBM i and IBM Z.
- **Models.** The launch release says Bob routes each task across a mix of Claude, Mistral open models, IBM Granite
  and fine-tuned models. For self-hosted deployments the docs name one core model per install: frontier Claude
  Sonnet 5, Claude Opus 4.8, Gemini 3.7 Flash or GPT5.6 Sol through the customer's own cloud account, or open-weight
  Mistral Medium 3.5 (Z package only), Nemotron 3 Ultra, Nemotron 3.5 Super or Poolside Laguna S 2.1 for air-gapped
  sites ([supported models][bob-models], read 2026-11-27). The release post names only Nemotron 3 Ultra and Laguna S 2.1
  as the tuned and evaluated open-weight route, so the docs list is wider than the announcement.
- **Pricing (list, read 2026-11-27).** The [pricing page][bob-pricing] shows a free 30-day trial with 50 Bobcoins, Pro at
  $20 per month (50 Bobcoins), Pro+ at $60 (180) and Ultra at $200 (1,000), with opt-in overage billed monthly;
  prices are "indicative", vary by country and exclude taxes. Premium packages: DevSecOps and Java Modernization
  $20 per month each, IBM i $40, IBM Z enterprise-only and annual. Enterprise-only features include on-premises or
  air-gapped deployment, team and Bobcoin management and Bobalytics. Bobcoins are the plans' usage credits; what one buys is on an FAQ we did not read.
- **Status.** Generally available as SaaS since the 2026-04-28 launch release (read 2026-11-27). The self-hosted
  deployment on Red Hat OpenShift is generally available as of 2026-09-24 and sales-led (September release post, read
  2026-11-27). The docs banner says support for IDE versions 2.0.2 and 2.1.0 ends on 2027-01-06.

Not verified: licensing terms of the client, benchmark results (none are given on the pages read) and the
customer figures quoted on the product page (testimonials, not evidence).

## At a glance

| Dimension | IBM watsonx Orchestrate (+ ADK) |
|---|---|
| Runtime | SaaS on AWS and IBM Cloud, AWS GovCloud (US), on-premises; local Developer Edition (needs a licence) |
| Claude availability | claude-sonnet-4-6 via AWS Bedrock, public preview, SaaS tenants only (not EU, HIPAA, GovCloud, Developer Edition); BYO Anthropic key possible (documented) |
| MCP / A2A | MCP toolkits (index entry only); A2A external-agent client (1.0.0 provider type in ADK 2.20.0, documented); A2A server role documented as not yet implemented (API reference, undated) |
| Memory | Agentic SDK `/memories` APIs for custom agents (documented); native-agent memory unverified |
| Agent identity and IdP | `ibm_iam`/`mcsp`/`cpd` auth; per-tool connections (OAuth, OBO SSO); no distinct agent-identity object found; workforce SSO/IdP unverified |
| Least-privilege roles | Not confirmed: IBM Cloud IAM role pages (ibm.com/docs, cloud.ibm.com/docs) are JS-rendered and were not read, 2026-11-20 |
| Licences and who needs one | Plan tiers by MAU, messages, doc volume; premier models metered extra; no per-seat licence found; Developer Edition needs a licence; no Orchestrate prices here (IBM Bob's list prices are in its section) |
| Regions | AWS and IBM Cloud regions, GovCloud (US), on-prem; Claude in 3 AWS + 5 IBM Cloud regions |
| Release status | ADK 2.20.0 docs 2026-11-11 (GitHub latest release 2.19.1, 2026-10-22); Claude preview; model policies preview |

## Cross-References

- [microsoft-agent-stack-analysis.md](microsoft-agent-stack-analysis.md) — sibling cloud agent stack
  (same conventions, licences table)
- [salesforce-agentforce-analysis.md](salesforce-agentforce-analysis.md) — Agentforce, an external
  agent type Orchestrate can integrate
- [agentic-enterprise-os-landscape.md][registries] — agent registries compared
- [data-platforms-lakehouse-landscape.md][data-platforms] — data platforms (linked only)
- Vendor diagrams (navigation aid; no fact in this doc rests on it): IBM Architecture Center [An IBM Guide to Agentic AI Systems][ibm-arch-agentic],
  a pattern with an IBM product mapping; updated 2025-02-21, so product names may predate this doc (read 2026-12-08).

## Sources

| Source | Content |
|---|---|
| [ADK documentation index][adk-index] | page inventory: agents, MCP toolkits, A2A, environments, governance APIs, versions |
| [Agents overview][adk-agents] | native vs external agents, collaborators, scheduling |
| [Connect to external agents][adk-connect] | A2A / external_chat integration, LangGraph |
| [A2A supported versions API][adk-a2av] | client role implemented, server role not yet implemented |
| [LLM docs: managing models][adk-llm] | built-in models, virtual models, Anthropic/Bedrock providers |
| [LLM getting started][adk-llmstart] | availability by deployment type; Claude region list |
| [Model policies][adk-policies] | fallback/load-balance, public preview |
| [Enabling premier models][adk-premier] | premier models off by default, MAU cost note |
| [Environments][adk-env] | `ibm_iam` / `mcsp` / `cpd` environment types |
| [Developer Edition setup][adk-setup] | licence requirement, sign-in methods |
| [SDK memory][adk-memory] | memory APIs for custom agents |
| [ADK release notes][adk-release] | 2.20.0 (2026-11-11) |
| [ADK repo][adk-repo] / [README][adk-readme] | MIT licence, Developer Edition, latest GitHub release 2.19.1 |
| [Orchestrate pricing page][wxo-pricing] | plan names and allowance metrics (prices deliberately not recorded) |
| [IBM Bob product page][bob-home], [docs][bob-docs], [pricing][bob-pricing] | Bob surfaces, modes, plans and list prices (read 2026-11-27) |
| [Bob supported models][bob-models] · [September 2026 release][bob-sep] | Self-hosted model list; self-hosted GA 2026-09-24; MCP client v2 |
| [Bob launch release][bob-news] | 2026-04-28 SaaS GA, multi-model routing, WCA adoption path |

[data-platforms]: ../infrastructure/data-platforms-lakehouse-landscape.md
[registries]: ../frameworks/agentic-enterprise-os-landscape.md#agent-registries-compared
[adk-index]: https://developer.watson-orchestrate.ibm.com/llms.txt
[wxg-discovery]: https://www.ibm.com/new/announcements/ai-asset-discovery-in-watsonx-governance
[adk-agents]: https://developer.watson-orchestrate.ibm.com/agents/overview.md
[adk-connect]: https://developer.watson-orchestrate.ibm.com/agents/connect_agent.md
[adk-llm]: https://developer.watson-orchestrate.ibm.com/llm/managing_llm.md
[adk-llmstart]: https://developer.watson-orchestrate.ibm.com/llm/getting_started_llm.md
[adk-policies]: https://developer.watson-orchestrate.ibm.com/llm/model_policies.md
[adk-premier]: https://developer.watson-orchestrate.ibm.com/llm/enable_premier_models.md
[adk-env]: https://developer.watson-orchestrate.ibm.com/environment/initiate_environment.md
[adk-a2av]: https://developer.watson-orchestrate.ibm.com/apis/a2a-protocol/get-supported-a2a-protocol-versions.md
[adk-setup]: https://developer.watson-orchestrate.ibm.com/developer_edition/wxOde_setup.md
[adk-memory]: https://developer.watson-orchestrate.ibm.com/sdk/memory.md
[adk-release]: https://developer.watson-orchestrate.ibm.com/release/release.md
[adk-repo]: https://github.com/IBM/ibm-watsonx-orchestrate-adk
[adk-readme]: https://github.com/IBM/ibm-watsonx-orchestrate-adk/blob/main/README.md
[wxo-pricing]: https://www.ibm.com/products/watsonx-orchestrate/pricing
[bob-home]: https://bob.ibm.com/
[bob-docs]: https://bob.ibm.com/docs
[bob-pricing]: https://bob.ibm.com/pricing
[bob-models]: https://bob.ibm.com/docs/ide/enterprise/on-premises/model-gateway/supported-models
[bob-sep]: https://bob.ibm.com/blog/september-2026-release/
[bob-news]: https://newsroom.ibm.com/2026-04-28-introducing-ibm-bob-ai-development-partner-that-takes-enterprises-from-ai-assisted-coding-to-production-ready-software
[ibm-arch-agentic]: https://www.ibm.com/think/architectures/patterns/agentic-ai
