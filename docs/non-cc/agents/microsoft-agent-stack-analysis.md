---
title: Microsoft Agent Stack Analysis — Foundry, Copilot Studio, Agent 365, Frontier
purpose: Map of the Microsoft agent stack (Foundry, Copilot Studio, Agent 365, Frontier, Microsoft IQ) with roles, identity, licences, Claude availability and community config checks; no prices.
created: 2026-12-03
updated: 2026-12-27
status: assess
---

## What It Is

A first-party map of the Microsoft agent stack (Foundry Agent Service, Copilot Studio, Agent
Builder, declarative agents, Agent 365, the Frontier program and the Microsoft IQ grounding layers)
for business and developer agents, aimed at the roles, identity and licence questions a platform
team asks. Split on 2026-12-03 out of
[microsoft-365-copilot-analysis.md](microsoft-365-copilot-analysis.md), which keeps the fact-check
of the Microsoft 365 Copilot family; the agent surfaces inside Microsoft 365 Copilot are in
[microsoft-365-copilot-agents-analysis.md](microsoft-365-copilot-agents-analysis.md).

Where Microsoft's agent products sit relative to each other, checked at Microsoft's own pages on
2026-11-18. Statuses move fast here: the Ignite post of 2026-11-17 announced several GAs that the
Learn pages did not yet show, so each status below names its page.

## What each name is

The names below are often used as if they were one stack. They are different kinds of thing; the
sections after this table hold the detail.

| Name | What kind of thing | Who uses it | Where it runs / how it is bought | Relation to the others | Source |
|---|---|---|---|---|---|
| Frontier | An early-access program for features before general availability (GA), not a product or platform. It has three separate enrolment paths (see [The Frontier program](#the-frontier-program)) | Admins enrol a tenant; individual subscribers opt in themselves | A switch in the Microsoft 365 admin center or the Office web apps; no price of its own | Other products ship features through it (Cowork, Copilot Code, Agent 365) | [frontier-admin], [frontier-individuals] |
| Microsoft Foundry (Foundry Agent Service) | An Azure developer platform for models, agents and tools; Agent Service hosts prompt and hosted agents | Developers | An Azure resource, billed by Azure ([price basis](#foundry-as-an-agent-platform)) | Agents can publish into Copilot and Teams; Work IQ and Fabric IQ are listed platform tools for hosted agents, and Foundry IQ knowledge bases connect to its agents | [foundry-overview], [foundry-agents] |
| Copilot Studio | A low-code studio for building and managing agents and workflows | Makers and business developers | A standalone web app; billing depends on the harness you pick (the Microsoft Copilot harness and the standard harness have separate billing pages) | Makes agents that Agent 365 can list; Agent Builder is its lighter sibling ([comparison](#agent-builder-copilot-studio-and-declarative-agents)) | [studio-overview] |
| Agent 365 | An admin-side registry and governance layer (Microsoft's overview page calls it "the observability platform for AI"), not an agent builder | IT, security and compliance admins | Microsoft 365 admin center; licensed per user, "works best when using Microsoft E5" per the overview; bought inside Microsoft 365 E7 or standalone at USD15 per user per month [agent365-ga-blog] | Lists agents built in Studio, Foundry, Agent Builder and elsewhere ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)) | [agent365-overview] |
| Work IQ | A grounding layer over Microsoft 365 work data, reached over Agent2Agent Protocol (A2A), Model Context Protocol (MCP) or REST | Agent builders (any of the platforms above) | Billed in Copilot Credits | One of the four Microsoft IQ layers | [work-iq-overview], [microsoft-iq] |
| Fabric IQ / Foundry IQ | Grounding layers: business entities over OneLake data (Fabric IQ, preview); permission-aware knowledge bases (Foundry IQ, mixed GA/preview) | Data teams / agent builders | Inside Fabric and Foundry respectively | Siblings of Work IQ under Microsoft IQ ([table](#grounding-layers)) | [fabric-iq], [foundry-iq] |
| Dataverse | A data store for business applications (Power Platform and Dynamics 365 data) | App makers | Part of the Power Platform; its own licensing not checked. As agent knowledge it works for Copilot Chat users only with usage-based billing or a Copilot licence ([Licences](#licences-2026-11-18)) | Data an agent can be given access to, not an agent layer by its own page | [dataverse-intro] |
| Microsoft Fabric | An analytics platform around OneLake | Data engineers and analysts | A SaaS platform; the data agent needs a paid F2-or-higher capacity [fabric-data-agent] | Fabric IQ is a workload inside it; the Fabric data agent sits on it | [fabric-overview], [fabric-data-agent] |
| Microsoft Graph | An API: one endpoint, `graph.microsoft.com`, to Microsoft 365 and Entra data | Developers | Called with authorised access; licensing not checked | Not an agent product; the overview page does not say how Work IQ or Agent 365 use it | [graph-overview] |
| MXC (Microsoft Execution Containers) | A sandbox SDK and executor for running agent-generated code, tools and plugins on Windows, Linux and macOS; not an agent | Developers of agent hosts | Open source (MIT) on GitHub; Intune management of its Windows process containers is announced, not shipped | Adjacent containment layer: no Microsoft page this corpus read ties it to Agent 365. Its v1.1.0 (2026-11-15) adds a Windows 365 for Agents backend (listed with the experimental backends in the MXC analysis, whose launch-blog note calls Windows 365 support GA), the Cloud PC type that [Project Opal](#computer-using-agents) runs in | [microsoft-mxc-analysis.md](../infrastructure/microsoft-mxc-analysis.md) |

Copilotforce (Salesforce's plugin inside Microsoft 365 Copilot and Teams, announced 2026-11-17) is
covered in [salesforce-agentforce-analysis.md](salesforce-agentforce-analysis.md#copilotforce-salesforce-inside-microsoft-copilot-announced-2026-11-17).

## How the products depend on each other (2026-12-03)

A summary of facts stated elsewhere in this doc and in its two companion docs (see
[What It Is](#what-it-is)), with the section that holds the detail and the
source. Rows marked with a read date add a fact from that page.

| Product | Requires | Gives / affects |
|---|---|---|
| Microsoft 365 Copilot | An add-on licence on an eligible base (E3, E5, F1, F3, Business plans); included in E7 ([Licences](#licences-2026-11-18)) | Full Copilot Chat and agent experiences, grounding on SharePoint and Graph data; SharePoint skills, Copilot Search and Analyst come with it ([Timeline](microsoft-365-copilot-analysis.md#timeline), [Researcher and Analyst](microsoft-365-copilot-agents-analysis.md#researcher-and-analyst)) |
| Copilot Chat | Nothing extra: "available to all Microsoft 365 users" | Agents grounded on instructions or the web; organisational data needs Copilot Credits or the Copilot licence ([Licences](#licences-2026-11-18)); Copilot Search is not included ([Timeline](microsoft-365-copilot-analysis.md#timeline)) |
| Agent 365 | Microsoft 365 E7, or standalone at USD15 per user per month; the overview says it "works best when using Microsoft E5" ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)) | Registry, lifecycle actions and observability for agents; gates the BYO MCP registry, the Package Management API and Conditional Access for agents |
| Microsoft 365 E7 | A suite licence; no prerequisite stated | E5 plus Microsoft Copilot, the Entra Suite and Agent 365; the gate for Agent 365 Frontier ([Licences](#licences-2026-11-18)) |
| Entra Agent ID | Entra ID as the identity provider; Conditional Access for agents needs E7, or Agent 365 plus at least Entra ID P1 or Microsoft 365 E3 ([Roles, identity and licences](#roles-identity-and-licences)) | An agent identity per Foundry agent (from a parent blueprint); Copilot Studio agents get one too, with the creator as sponsor (per [entra-agent-identities], read 2026-12-03); Conditional Access can only block agent identities, while agent users (preview) can also be allowed from a compliant device |
| Copilot Studio | Available to all Microsoft 365 users; grounding on organisational data needs billing or a licence; whether authoring needs the Copilot licence is unsettled ([Licences](#licences-2026-11-18)) | Agents that Agent 365 lists and that get Entra agent identities; a supported client of the BYO MCP registry |
| Foundry | An Azure subscription, no seat; Foundry User to build ([Roles, identity and licences](#roles-identity-and-licences)) | Prompt, voice and hosted agents with Entra agent identities; publishes to Teams, Microsoft Copilot and the Entra Agent Registry; agents listed by Agent 365 ([Foundry](#foundry-as-an-agent-platform)) |
| Frontier | Per program: admin enrolment (Business), the subscription (individuals), or at least one E7 licence and a global admin (Agent 365) ([Frontier](#the-frontier-program)) | Pre-GA features; for Agent 365, 25 "Microsoft 365 Frontier for AI Teammates" licences, the SDK's agent user accounts and notifications, and third-party agent observability |
| Work IQ | Copilot Credits; independent of Microsoft 365 Copilot licensing ([Licences](#licences-2026-11-18)) | Grounding on Microsoft 365 work data over A2A, MCP or REST for agents on any of the platforms above ([Grounding layers](#grounding-layers)) |
| Copilot Credits | An Azure subscription and a billing policy; not supported in Government Community Cloud (GCC) or GCC High (GCCH) ([Licences](#licences-2026-11-18)) | Pays for Work IQ, agents used without a Copilot licence, and Cowork and Managed Runtime usage; newly released services are auto-enrolled into the default policy ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)) |

**Agent 365 end to end.**

- **What it is:** an admin-side registry and governance layer, "the observability platform for
  AI", not an agent builder; GA for the commercial segment on 2026-05-01
  ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)).
- **How a tenant gets it:** inside Microsoft 365 E7, or standalone at USD15 per user per month
  [agent365-ga-blog]; or, before buying, through Agent 365 Frontier: a tenant with at least one E7
  licence, where a global admin accepts the terms and gets 25 Frontier licences
  ([Frontier](#the-frontier-program)). At GA, agents need no licence of their own: "All agents managed or
  owned by a licensed user, regardless of type, are covered", per [frontier-agent365] (read
  2026-12-03).
- **How admins reach it:** Microsoft 365 admin center > Agents > All agents > Registry. The
  registry shows risk signals from Defender, Entra and Purview. The prerequisite "Your tenant must
  have an E7 or A365 license" sits under the page's "Prerequisites for viewing risk signals", so it
  gates the risk signals, not the registry list, per [a365-registry] (read 2026-12-03, re-read 2026-12-09).
- **What comes without Agent 365:** the [service description][a365-sd] (updated 2026-11-18, read
  2026-12-09) splits each feature into a "Core capability included with Microsoft cloud subscription"
  and a "Premium capability". The core list includes the Agent Registry, the Tools Registry, connected
  platforms, multi-tenant management, the admin governance actions (publish, deploy, block, delete,
  assign owner and others), tenant-wide tool control, and usage insights for Microsoft-built agents.
  Premium only: the Agent Map ("Visual representation of agent connections, usage, behavior and
  relationships across the tenant"), the Graph API, usage insights for third-party agents, policy
  templates, rule-based lifecycle automation, and most of the Purview, Entra Conditional Access and
  Defender protections for agents. The [Agent Map page][a365-agent-map] (updated 2026-10-15, read
  2026-12-09) agrees: the map is for Copilot administrators "with an E7 (Agent 365) license" who hold
  the Global Administrator or AI Administrator role. Standalone Agent 365 also counts, since the
  service description sells it for "eligible Microsoft 365 subscriptions". A [community post][a365-qa] on
  Microsoft Q&A reports that a Global Administrator without Agent 365 could open the map page; no
  Microsoft page documents a basic map, so treat any map shown without the licence as unlicensed.
- **How developers reach it:** the Agent 365 SDK "connects an agent you already own and run" and
  "Doesn't build agents"; it lists the Claude Agent SDK among the frameworks it sits beside
  ([Build paths](microsoft-365-copilot-agents-analysis.md#build-paths)). Remote tool servers go through the BYO MCP registry (preview),
  where Claude Code is a supported client ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)).
- **How third-party platforms reach it:** connected platforms sync agents from Bedrock, Vertex AI,
  Agentforce, Databricks Genie, Claude Managed Agents (preview), Oracle and Snowflake, read-only
  and by manual sync only. Local agents on Windows and macOS come in separately, through Defender
  for Endpoint, which lists Claude Code; the Claude Code extension for VS Code on macOS is
  preview. Discovery "is generally available on supported Windows and macOS
  devices, except for the preview scenarios identified in this section", such as Windows Subsystem
  for Linux, per Microsoft's support matrix (last updated 2026-12-16, read 2026-12-18)
  [defender-agent-matrix]. The GA blog of 2026-05-01 had listed Claude Code as coming
  ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)).
- **What it does:** one registry and one set of lifecycle actions (approve, block, delete, pin,
  reassign owner) across agent types; observability, with observability data kept 30 days; a
  cost view in Copilot Credits by user, group, agent and service, per [agent365-overview] (read
  2026-12-03).
- **What it affects:** every agent owned or managed by a licensed user. Copilot Studio agents get
  an Entra agent identity with the creator as sponsor (per [entra-agent-identities], read
  2026-12-03); Conditional Access for agents needs E7, or Agent 365 plus at least Entra ID P1 or
  Microsoft 365 E3, and can only block agent identities; agent users (preview) can also be allowed
  from a compliant device ([Roles, identity and licences](#roles-identity-and-licences)). Its observability
  honours EU Data Boundary commitments, without Advanced Data Residency ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)).
  It does not cover SharePoint skills, which have no registry entry or Entra identity
  ([Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills)).
- **What Defender adds:** "When you enable an Agent 365 license, Microsoft Defender integrates with
  Agent 365 to secure all managed agents, including local AI agents on supported endpoints". For
  tool calls of Agent 365 agents that use Work IQ MCP or customer MCP tools onboarded to Agent 365,
  "The default rule audits activity, while custom rules can block matching actions before they
  execute"; that page gives no preview or GA label (read 2026-12-08) [defender-ai]. The support
  matrix labels runtime protection for local agents on Windows as preview [defender-agent-matrix]. Inventory queries use the `AgentsInfo` table, which replaces `AIAgentsInfo`; in
  GCC, discovery and inventory are supported, but agent risk assessment, security recommendations and
  the attack surface graph are not (read 2026-12-18) [defender-agent-inventory]. Details:
  [Microsoft Defender for AI agents](#microsoft-defender-for-ai-agents-read-2026-12-18).
- **Admin policies and tools:** policy templates "bundle predefined policies and protections from
  Microsoft Entra, Purview, SharePoint Online, and Defender", but "Agent 365 policy templates
  support only new agent activation", so they do not reach agents already approved, and
  "Scenarios for AI templates are in preview and available only for Frontier tenants" (ms.date
  2026-07-08, read 2026-12-08) [a365-policy-template]. The Tools page lists plugins, skills, MCP
  servers and connectors with block and unblock actions; "An approval or block doesn't
  necessarily apply across all products or connected components", and "Blocking a plugin doesn't
  block associated MCP servers or connectors that other plugins use" (ms.date 2026-11-06, read
  2026-12-08) [a365-tools]. It does not mention SharePoint skills.
- **Agent Map** (premium, see above): the map groups agents by the platform or builder that made
  them. The clusters are Microsoft Copilot Agent Builder, Copilot Studio and its legacy version, the
  Microsoft 365 Agents Toolkit, SharePoint, Azure AI Foundry, Amazon Bedrock, Google Vertex AI,
  Microsoft's own agents, external partners and others. Summary cards count all agents, agents at
  risk (at least one high security risk from the security platforms), agents without owners, and
  unmanaged agents, "created or managed outside of Agent 365, without its risk protection and
  observability". From the map an admin can assign a new owner, block, unblock, install or pin an
  agent, and export the list to Excel. The usage filters rest on Agent 365 observability data, and
  the page states their size limit two ways: "tenants with below 4,000 agents" and "tenants with
  fewer than 4,000 users". A Single Agent Map (preview) shows one agent with its top 50 users and top
  50 tools (updated 2026-10-15, read 2026-12-09) [a365-agent-map].
- **Graph access:** the Agent 365 Graph API page points to two calls of the Copilot package
  management API, list packages and get package details, which "require the AI admin or Global
  admin role" (updated 2026-08-04, read 2026-12-09) [a365-graph-api]. The service description lists
  this Graph access as premium [a365-sd]. Endpoints and permissions are in
  [microsoft-365-copilot-agents-analysis.md § Microsoft Graph Copilot APIs](microsoft-365-copilot-agents-analysis.md#microsoft-graph-copilot-apis-learn-read-2026-11-26).

## Microsoft agent estate (2026-12-03)

Agent offerings across Microsoft's product lines and the control plane they share, drawn from
[What each name is](#what-each-name-is), [Foundry](#foundry-as-an-agent-platform),
[Studio and Agent Builder](#agent-builder-copilot-studio-and-declarative-agents),
[Grounding layers](#grounding-layers), [Computer-using agents](#computer-using-agents),
[Roles, identity and licences](#roles-identity-and-licences) and
[Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills). GitHub Copilot is covered in
[github-copilot-cloud-agent-analysis.md](github-copilot-cloud-agent-analysis.md) and
[github-copilot-cli-analysis.md](github-copilot-cli-analysis.md), MXC in
[microsoft-mxc-analysis.md](../infrastructure/microsoft-mxc-analysis.md). Agent 365 is a
registry across these lines, not a builder; a line is marked "listed" only where this doc or a companion doc says
Agent 365 lists it, and no page this corpus read ties GitHub Copilot, the Fabric data agent or MXC
to Agent 365.

```text
 BUILD AND RUN, by product line
  Microsoft 365   Copilot Chat · Researcher/Analyst · Cowork
                  Agent Builder (declarative agents)                 [listed]
  Power Platform  Copilot Studio (low-code)                          [listed]
  Azure           Foundry Agent Service (pro-code, Azure sub)        [listed]
  Any host        Agent 365 SDK (connects agents you already run)
  Fabric          Fabric data agent (F2+ capacity)         [no listing stated]
  GitHub          Copilot cloud agent · Copilot CLI        [no listing stated]
  Windows 365     Project Opal (Frontier; Cloud PC)
  3rd party       Bedrock, Vertex AI, Agentforce, ... (read-only sync) [listed]
         │ grounding ◄── Microsoft IQ: Work IQ · Fabric IQ (preview) ·
         │               Foundry IQ (mixed GA/preview)
 CONTROL PLANE, shared ────────────────────────────────────────────────────────
  ┌─ Agent 365: registry · lifecycle · observability · cost (E7 or USD15) ─┐
  └───▲──────────────────▲──────────────────▲───────────────────────────────┘
      │ identity         │ threat signals   │ data/compliance signals
  Entra Agent ID      Defender           Purview
  (Foundry and Studio agents get one; Conditional Access: Block only for them)
 CONTAIN (adjacent): MXC sandbox SDK for agent-generated code
```

## Overview diagram (2026-12-03)

This zooms into the Microsoft 365 slice of the estate above: a picture of the tables above, scoped
to licences, use, build and govern inside Microsoft 365 (Agent 365 is its govern box); each box points to facts held in the sections it names
([Licences](#licences-2026-11-18), [Governance](microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills),
[Build paths](microsoft-365-copilot-agents-analysis.md#build-paths), [The Frontier program](#the-frontier-program)). MXC sits outside the
stack: no Microsoft page this corpus read ties it to Agent 365.

```text
 LICENCES ─────────────────────────────────────────────────────────────────────
  M365 E3/E5 ──(+ Copilot add-on)──► Microsoft 365 Copilot licence
  M365 E7 = E5 + Microsoft Copilot + Entra Suite + Agent 365   (Frontier gate)
  Agent 365 standalone      Copilot Credits (Azure subscription, pay as you go)
         │                           │ pay for: Work IQ, unlicensed agent use,
         │                           │ Cowork, Managed Runtime
 USE ────┼───────────────────────────┼─────────────────────────────────────────
  Copilot Chat (all M365 users, web-grounded)
  With the Copilot licence: Researcher/Analyst · Copilot Search ·
  SharePoint skills
  Copilot Cowork (own model picker; since 2026-12-09 the EU Data Boundary
  can cover Claude Opus/Sonnet 5.5 if an admin selects EU-hosted models
  and flex routing is off)
         │ agents
 BUILD ──┼─────────────────────────────────────────────────────────────────────
  Copilot Studio (low-code) │ Foundry (Azure, pro-code) │ Agent 365 SDK (BYO)
  Third-party, read-only sync: Bedrock, Vertex AI, Agentforce, Databricks
  Genie, Claude Managed Agents (preview connector), Oracle, Snowflake
         │ grounding ◄── Work IQ (M365 work data over A2A / MCP / REST)
         │ framework: Microsoft Agent Framework 1.0 (unifies SK + AutoGen)
 GOVERN ─▼─────────────────────────────────────────────────────────────────────
  ┌─────────── Agent 365 (admin center > Agents > All agents > Registry) ─────┐
  │ registry · lifecycle · observability · cost view · BYO MCP registry       │
  └───▲────────────────▲──────────────────▲───────────────────────────────────┘
      │ identity       │ threat signals   │ data/compliance signals
  Entra Agent ID       Defender           Purview
  (agent identities; Conditional Access: Block only for agent identities)
 CONTAIN (adjacent; no Microsoft page read ties it to Agent 365) ─────────────
  MXC: sandbox SDK for agent-generated code (MIT; stable contract GA
  2026-10-07, some backends experimental); backends include Windows 365
  for Agents (v1.1.0, maturity unclear); Intune management announced
 EARLY ACCESS: Frontier (pre-GA features, e.g. Agent 365 Frontier, Opal)
```

## Computer-using agents

Microsoft ships four ways for an agent to drive a screen, plus Cowork's local Edge browsing
(above):

| Product | What it drives | Where it runs | Status | Controls |
|---|---|---|---|---|
| Copilot Studio computer use [studio-computer-use] | "websites and desktop apps," by selecting buttons and menus and entering text | A Windows machine you set up, a hosted browser [studio-computer-use-standalone], or a Microsoft-hosted Cloud PC pool (preview) [studio-cloud-pc-pool] | GA since May 2026 per What's new [studio-whats-new] (standard harness; the Microsoft Copilot harness has its own preview page); the standalone tool is preview and "rolling out across supported regions" [studio-computer-use-standalone] | Allow-list (which "only prevents the model from taking actions" on unlisted sites, it doesn't stop it opening them), enforced HTTPS, human supervision by email, stored credentials [studio-computer-use] |
| Foundry computer use tool [foundry-computer-use] | "desktop and browser applications," from screenshots | Your own sandbox: the model proposes an action and your code executes it | The `computer-use-preview` model; access needs registration and is granted "based on eligibility criteria" | Pending safety checks need user approval; Microsoft warns of "significant security and privacy risks, including prompt injection attacks" |
| Project Opal [opal-support] | A browser only: "The agent operates within a Microsoft Edge browser" [opal-admin] | "a secure, Entra-joined, and Intune-enrolled Windows 365 for Agents Cloud PC" [opal-admin] | Frontier: "only available to users in the Frontier early access program with a Microsoft Copilot subscription" [opal-support] | Admin enablement and setup portal; up to three jobs at once; the user can take over the Cloud PC [opal-support] |
| Researcher's Computer Use | Public, gated and interactive web content through a "virtual computer" | Microsoft-hosted | Admin setting (see [Researcher and Analyst](microsoft-365-copilot-agents-analysis.md#researcher-and-analyst)) | User and website scoping [researcher-computer-use] |

- **Copilot Studio models and price:** the model list names OpenAI's Computer-Using Agent, GPT-6
  Sol and Claude Sonnet 4.5 as GA, with Claude Sonnet 4.6 and Claude Opus 4.6 experimental; "Each
  step consumes 5 Copilot Credits, or 15 Copilot Credits when using a premium model"
  [studio-computer-use]. It needs agents with generative orchestration on [studio-orchestration];
  Anthropic models also need the admin to allow external models, and agents published to Microsoft
  Copilot, Teams included, "don't support computer use" [studio-computer-use]. A shared agent that uses
  the maker's credentials lets "anyone using it" act "with the original author's access on the
  configured machine" [studio-computer-use].
- **Copilot Studio computer use, supervision and credentials (page updated 2026-12-05, read
  2026-12-22):** human supervision sends an Outlook email to a named contact when the agent "detects
  potentially harmful instructions that could alter model behavior". Each run is tied to the user who
  started it, so a reviewer other than that user "likely" can't see the activity. If nobody answers
  within the response time limit, the request expires and the run stops. Besides the maker's
  credentials (the default), an agent can use each end user's own credentials. Stored sign-in
  passwords sit in Power Platform's internal storage or in an Azure Key Vault you provide. Password
  fields work on websites and most Windows app types, but Microsoft says Electron, Java, Unity, games,
  command-line interfaces, Citrix and other virtualised environments "might not be supported". Computer
  use doesn't support coauthoring, and its connection can't be shared with other makers
  [studio-computer-use].
- **Copilot Studio Cloud PC pools (preview, page updated 2026-11-14):** "Powered by Windows 365
  for Agents", Entra-joined and Intune-enrolled Cloud PCs on Windows 11 Enterprise 24H2 that scale
  automatically, up to five pools per environment and 10 Cloud PCs per pool, hosted in the Power
  Platform environment's geography. Billing is pay-as-you-go through Azure meters; up to two pools
  per tenant work without a Windows 365 for Agents billing plan, test-chat use isn't billed, and no
  separate Windows or Microsoft 365 Unattended licence is needed [studio-cloud-pc-pool] (read
  2026-12-21). The same page lists its limitations (read 2026-12-22). Only a Microsoft Entra user
  account can run computer use, and it must be the account that owns the computer use connection.
  Customer-managed keys (CMK) aren't supported. Creating a pool outside the tenant's geography can fail
  with a "disabled outside the tenant location" error until an admin turns on cross-geo support for Windows 365-based features in the Power Platform admin
  center. Provisioning a pool "can take up to 30 minutes". Runs sign in over a Remote Desktop
  Protocol (RDP) session with a Microsoft Entra account, so the tenant must allow Entra sign-in to the
  Cloud PCs; turning off Network Level Authentication through Intune is the documented fallback,
  "supported but isn't the preferred configuration". Separately, the run fails with a consent-required
  error if the consent prompt isn't hidden for the target device group. A pool is shared with Co-owner (run, share, edit,
  delete) or User (run only) rights.
- **Windows 365 for Agents:** agents check a Cloud PC out of a shared pool and check it back in
  after the task. Microsoft lists four solutions that use it: Copilot Studio computer use, Project Opal,
  Researcher's Computer Use (on Linux Cloud PCs) and Agent 365 [w365-agents-intro], [w365-agent-pools].
  Its MCP server, for desktop, browser and UI-inspection control of a Cloud PC, is GA since June 2026
  per Copilot Studio's What's new [studio-whats-new] (read 2026-12-21). MXC's own Windows 365 for
  Agents backend is a separate, experimental path ([MXC](../infrastructure/microsoft-mxc-analysis.md)).
  The [product page][w365-agents-product] and [plans page][w365-agents-pricing] (read 2026-12-22) call it
  "a distinct offering", "not a feature add-on to user-assigned Windows 365 plans". The product page
  adds that "Agent 365 governs the agent" while Windows 365 for Agents provides the Cloud PC where the
  work runs, and names Windows and Linux. Both pages describe hourly pay-as-you-go billing on its own
  invoice line; the plans page adds a fixed monthly charge per always-available Cloud PC and rates by
  geography (not repeated here). Microsoft Learn's [pricing page][w365-agents-paygo] (updated
  2026-06-03, read 2026-12-22) adds two details: usage is the time spent running agent tasks within
  each hourly window, "rounded up to the next full hour"; batch workloads such as Copilot Studio use
  on-demand Cloud PCs billed by runtime, while interactive ones such as Agent 365 use always-available
  Cloud PCs with the monthly charge on top of usage. The trial offers 50 free hours, which the plans page limits to published
  agents running autonomously, and both pages say Microsoft may end it. Neither of these two marketing
  pages says preview or general availability, gives a date, or mentions MCP.
- **Naming topics and tools for the planner (page updated 2026-11-10, read 2026-12-22):** generative
  orchestration, which computer use requires, chooses topics and tools by their names and descriptions.
  Microsoft's guidance: give each a short, descriptive, unique name ("Weather Forecast" rather than
  "Weather"); keep the description to one or two sentences of plain language, in the active voice and
  the present tense; it can also help to say what it can't do. If several topics have similar descriptions, the agent picks
  only one and "the overlap makes that selection unpredictable". For MCP tools that discover data,
  name the data and fields the agent needs in its instructions, because broad requests can make the
  planner search and call tools repeatedly [studio-orchestration].
- **Opal open questions:** neither Opal page names the model. Microsoft's pages disagree on the
  default website policy: the admin page says "Opal now allows access to all websites by default"
  [opal-admin], while the support page describes an admin blocklist [opal-support]. (Editorial
  note: Microsoft's Project Opal is unrelated to Google Labs' Opal mini-app builder. It is also unrelated to
  Microsoft Research's [OPAL][msr-opal], a project established in 2016 on a programming language and
  environment for natural-language intelligent assistants; the two share only the name.)

## The Frontier program

Frontier is a way to get features before general availability, not a product. Microsoft says
such features are preview, "subject to change", and may be modified, suspended or discontinued
[frontier-admin]. There are three separate programs with separate gates (as of 2026-11-18):

| Program | Eligibility | Who switches it on, and where | Licence prerequisite | Source |
|---|---|---|---|---|
| Business (Microsoft 365) | A tenant; the admin picks "All users" or "Specific users and groups" | AI Administrator, Security Administrator or Office Apps Administrator: Copilot > Settings > Copilot Frontier, or, rolling out gradually from mid-November 2026, Settings > Org settings > Release preferences > "Turn on Frontier". Tenant-level; features can take about three hours to appear | The prerequisites bullet says a Copilot licence "isn't required to enroll users", though Copilot-related Frontier features need a Copilot licence and other products need their own (Teams example). A Note says that once unified release preferences arrive, admins "will no longer be required" to hold a Copilot-including licence to opt in, which implies they still need one today; the page also says the admin's own account needs a "corresponding license" or some settings may not appear. Ambiguous: confirm in your tenant | [frontier-admin] |
| Individuals | Microsoft 365 Personal, Family, Pro or Premium subscribers; no extra fee | The user: Word, Excel or PowerPoint on the web > File > Options > Copilot settings > "Preview Frontier Features", per app. The Microsoft 365 Copilot desktop app needs no opt-in | The subscription | [frontier-individuals] |
| Agent 365 | A tenant with at least one Microsoft E7 licence that accepts the Agent 365 terms | A global admin only: admin center > Agents > Overview > Try now. Then Billing > Licenses should show 25 "Microsoft 365 Frontier for AI Teammates" licences | E7; licensed per agent instance in Frontier, per user at GA. Re-confirmed against the page (dated 2026-11-30, read 2026-12-03) | [frontier-agent365] |

- **Region limits:** the admin, individuals and Agent 365 pages list no supported regions. Three
  stated limits: the support overview says early Frontier features are "initially in English for
  U.S.-based subscribers" [frontier-what-is]; App Builder is English and US only
  [frontier-app-builder]; EEA customers can get Agent 365 Frontier without Teams licences
  [frontier-agent365].
- **Agents and models:** new Frontier agents published since 2026-03-29 reach only enrolled
  users. They show in the Agent store as "(Frontier)". The admin setting "Allow agents and plugins
  built by Microsoft" must be on, and an agent an admin turned off stays off regardless of
  enrolment. Frontier never turns on an AI provider (for example Anthropic) for you
  [frontier-admin].
- **Terms:** no HIPAA Business Associate Agreement coverage; the page says Frontier features do not
  comply with ISO 27001, 27002 or 27018; some features are paid only [frontier-admin]. Agent 365
  Frontier has no SLA and Microsoft advises trials, not Frontier, for product evaluation
  [frontier-agent365].
- **Disagreement:** the Agent 365 FAQ says Frontier is for customers "with a Copilot or E7 license"
  [frontier-agent365] and the support overview says business users with "a Microsoft Copilot
  license" are eligible [frontier-what-is]; the admin page (updated 2026-11-17) says a Copilot
  licence "isn't required to enroll users" but is ambiguous about the admin's own licence today
  (see the table) [frontier-admin]. Treat enrolment rules as unsettled; the licence is the gate for
  seeing Copilot features.
- **Related changes:** Targeted release retires in January 2027; users already in Frontier stay
  enrolled [frontier-admin].

Items the three pages and the program pages name as Frontier:

| Item | Program | Status on the page |
|---|---|---|
| Copilot Cowork incl. model choice and Edge browsing | Business | Features page lists both; Edge browsing moved to GA per [cowork-whats-new], so the features page lags |
| Cowork plugins and mobile (iOS, Android) | Business | Named on [frontier-features]; plugin status not stated |
| Researcher refresh; new Microsoft 365 Copilot app design | Business | Named on [frontier-program] with no detail |
| Autopilot | Business | Preview, with a Learn page ([autopilot-docs], read 2026-11-22; see [The new Copilot](microsoft-365-copilot-agents-analysis.md#the-new-copilot-2026-09-25-home-copilot-code-autopilot)). Rolling out progressively from 2026-11-17 to Frontier customers with a Copilot licence, usage-based billing and the required security controls, per [frontier-features] (a page that lags elsewhere) and [ignite-2026-blog] |
| Sharing a link to an agent | Business | Named on [frontier-features] (read 2026-11-22) as a way to help someone find a specific agent; no status or detail beyond that |
| Copilot Code; Workspaces; Cowork App skill | Business | Frontier [code-use], [ignite-2026-blog], [cowork-whats-new] |
| Project Opal | Business, Copilot subscription | Frontier [opal-support] |
| AI-enabled Cloud PCs | Business | "Frontier Preview"; needs Intune settings [frontier-admin] |
| Workflows in Microsoft 365 Copilot ("Workflows Agent (Frontier)") | Business and individuals | Rolling out to Frontier early access; individuals in select markets starting with the US in English; Copilot-licensed users add it from the Agent Store [workflows-agent-start] |
| App Builder (agent that makes lightweight apps; GPT-5 required, no external APIs, code not viewable) | Business, via Agent Store | Requires Frontier program membership; page dated October 2026 steers app building to Cowork and Copilot Studio; admins manage it in the Microsoft 365 and Power Platform admin centers [frontier-app-builder] |
| Frontier features in Copilot Chat; Word and Excel on the web | Business and individuals | Support overview: enterprise users need a Copilot licence and admin settings allow it; its eligibility text names Word and Excel while its web-apps text names Word and PowerPoint, and it says capabilities are "coming soon to all apps" [frontier-what-is] |
| Office Agent (Word and PowerPoint creation, "Powered by Anthropic models") | Individuals | Named on [frontier-individuals]; no other detail |
| Agents with their own identity; Shadow AI | Agent 365 | Preview via Frontier [frontier-agent365]; "Shadow AI" was not seen on the pages read 2026-12-03 |
| Agent user account (own mailbox and chat) and notifications for agents built with the Agent 365 SDK | Agent 365 | "available only to tenants participating in the Frontier preview program", per [agent365-sdk] (read 2026-12-03) |
| Third-party agent observability (Bedrock, Vertex AI, Claude Managed Agents, Agentforce, Databricks Genie) | Agent 365 | "This feature is part of Frontier preview program", per [a365-third-party-obs]; the connected-platforms page repeats it for Genie in a note [a365-connected-platforms] (read 2026-12-03) |
| Home | Business | Was Frontier; "now generally available" per [ignite-2026-blog] |

No page gives a complete list: the features page's "All Frontier features" section named no
features when fetched with a browser, so treat these tables as an index, not a status source, and check each item's own page.

## Agent Builder, Copilot Studio and declarative agents

- **Declarative agents are the artifact.** A declarative agent is defined "by configuration" —
  identity, knowledge, capabilities, distribution [da-overview]; see
  [Declarative agents](microsoft-365-copilot-agents-analysis.md#declarative-agents).
- **Agent Builder makes declarative agents:** it "provides an easy way to build declarative agents
  for Microsoft 365," inside Microsoft 365 Copilot chat and Teams [agent-builder]. It "doesn't
  support authoring actions that integrate external services," and admins "can't disable agent
  creation in Agent Builder separately while keeping agents enabled" [agent-builder].
- **Copilot Studio is the full studio** [studio-overview]. Microsoft's guidance: "Use Agent Builder for
  guided configuration of declarative agents in Microsoft 365 Copilot. Use Copilot Studio when you
  need its workflow, integration, publishing, or application lifecycle capabilities"; copying an
  agent from Agent Builder to Copilot Studio "creates a separate snapshot, not a synchronized
  upgrade" [agent-builder-vs-studio].
- **Docs moved:** Microsoft's extensibility docs now live under `learn.microsoft.com/en-us/plugins/`
  [agent-builder]; this doc's older `microsoft-365/copilot/extensibility/` links were not re-checked
  in this pass.

## Foundry as an agent platform

Foundry Agent Service is "a managed platform for building, deploying, and scaling AI agents," with
three agent types — prompt agents, voice-based prompt agents and hosted agents [foundry-agents].
Workflow agents are not among the listed types (the preview workflow designer is retiring, see
[foundry-workflow]).

- **Hosted agents** bring their own code: "Agent Framework, LangGraph, the OpenAI Agents SDK, the
  Anthropic Agent SDK, or your own code," each with its own Entra identity [foundry-agents] (identity layer:
  [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md)); see
  also [Three things called "harness"](microsoft-365-copilot-agents-analysis.md#three-things-called-harness).
- **Tools:** web search, file search, code interpreter, memory, MCP servers, OpenAPI and functions,
  with platform tools "like SharePoint, WorkIQ, and Fabric IQ" for hosted agents; publishing goes
  to Teams, Microsoft Copilot and the Entra Agent Registry [foundry-agents].
- **Claude on Foundry:** Claude models are offered hosted on Azure or hosted on Anthropic, and
  the Fable models are listed as Anthropic-hosted only; billing is in Claude Consumption Units through Azure Marketplace, per Anthropic's own
  Foundry page [claude-foundry]. For
  Claude Code against Foundry see
  [CC-model-provider-configuration.md](../../cc-native/configuration/CC-model-provider-configuration.md#microsoft-azure-foundry).
- **Price basis:** "There is no additional charge for creating or running Foundry-native agents
  using prompts and workflows"; "Hosted agents are billed based on the underlying container compute
  consumed per hour"; model tokens and tools are billed separately [foundry-agent-pricing].
- **Foundry plugin in the GitHub Copilot app:** Microsoft's Foundry devblog post of 2026-12-14 says the `microsoft-foundry`
  plugin "is now generally available" in the GitHub Copilot app (documented, read 2026-12-16). It installs from the
  awesome-copilot plugin marketplace, needs a Foundry project, and covers the loop from choosing a template to deploying
  to Foundry; hosted agents can be tested locally in Agent Inspector, prompt agents are tested in the Foundry portal.
  Still preview per the same post: prompt agents with the Microsoft Copilot harness, and Agent Optimizer. The prompt
  gallery needs plugin version 1.0.18 or later, and for prompt agents with azd-managed orchestration the tool attachments
  are read-only in the plugin. Concept: an agent-authoring canvas inside a coding-agent app, delivered as a plugin.
  Trajectory: the post says the earlier preview "focused on hosted agents" and lists a scenario-based prompt gallery and
  prompt agents with the Microsoft Copilot harness as new since then; next steps unknown.
- **Decision models:** Foundry also hosts Microsoft-Decision-1, covered in
  [system-1-decision-models-landscape.md](../reference/system-1-decision-models-landscape.md#microsoft-decision-1-microsoft-foundry).

### Design guidance: what an agent may propose versus what policy allows (read 2026-12-16)

Two Microsoft pages, an engineer's blog post and an Azure Architecture Center guide, advise on agent systems; neither
is a shipped product.

- **"Swap the agent, keep the decision"** ([Azure Architecture Blog][swap-agent], published 2026-11-30, one Microsoft
  author's proposal): the contract for a business capability, not the agent, is the unit of design and replacement.
  The agent decides how to do the task; the business side decides what may happen and executes the transaction. A
  policy decision point answers allow, escalate or deny on each consequential action, so what an agent may propose
  (autonomy) is kept separate from what it may make happen (authority). Model and tool calls go through the Azure API
  Management AI gateway, with network rules that make the gateway the only route, so a prompt cannot widen the
  boundary; each agent has its own Entra Agent ID with read-only roles and a separate executor writes. The post's own
  three autonomy levels (its classification, not a standard): L1 assist (a person decides and acts), L2 recommend (a
  person approves, then the executor acts) and L3 act within limits. The contract sets the maximum level; a registry
  sets the current one. A new agent can first run in shadow mode on copies of live tasks with proposals only
  evaluated. It names existing Azure services but calls the build "one way to build it"; its Agent Action Decision
  Protocol is an individual draft, work in progress.
- **[AI agent orchestration patterns][azure-patterns]** (Azure Architecture Center, page footer "Last updated on
  2026-02-12"): a ladder of three levels, a direct model call, a single agent with tools, then multiagent orchestration,
  with the advice to use the lowest level that works. The multiagent level has five patterns: sequential, concurrent,
  group chat, handoff and magentic. Its security section asks for least privilege and authentication
  between agents, and its human-participation section asks which steps need a person, whether the input is optional or
  mandatory, and whether it is an approval or feedback.

Concept: put the limit of an agent's reach in infrastructure (identity, a gateway as the only route, an external
policy check), not in its prompt. Trajectory: unknown; both pages are guidance and the second is updated in place.

## Roles, identity and licences

What it takes to build, deploy and invoke an agent with least privilege, from Microsoft's RBAC and
agent-identity pages read on 2026-11-20 [foundry-rbac], [foundry-agent-identity]. Prices are
deliberately left out.

**Foundry roles.** Microsoft renamed the Foundry built-in roles; its RBAC page says "You might still
see the previous names in some places" and that role IDs and core permissions are unchanged
[foundry-rbac]. Both names, so a portal or older doc still matches:

| Job | Current role | Previous name | What the page says it grants |
|---|---|---|---|
| Invoke agents only | Foundry Agent Consumer | (none listed) | Interact with agent endpoints in a project; "least-privilege" for principals that only call agents (for example through the Responses API) |
| Build and test agents | Foundry User | Azure AI User | Reader access plus project data actions; the least-privilege developer role. Also the role to give a project's managed identity |
| Run a project; hand out access | Foundry Project Manager | Azure AI Project Manager | Project management and build; may assign only the Foundry User role |
| Create accounts and projects | Foundry Account Owner | Azure AI Account Owner | Manage projects and resources; may assign Foundry User, ACR and monitoring roles; no build data actions |
| Everything | Foundry Owner | Azure AI Owner | Full management plus build |

- **Deploying Claude** needs a Foundry resource role "such as Foundry User or Cognitive Services
  User" and an Azure subscription [claude-foundry]. The two first-party pages conflict here: the RBAC
  page says not to assign built-in roles that start with "Cognitive Services" (Usages Reader
  excepted) because they are meant for direct AI Services access and do not apply to Foundry
  scenarios [foundry-rbac]; prefer Foundry User. Whether the first Azure Marketplace
  subscription needs a further subscription-level permission is not stated (unchecked). For
  setup see [CC-model-provider-configuration.md](../../cc-native/configuration/CC-model-provider-configuration.md#microsoft-azure-foundry).
- **Quota views** need Cognitive Services Usages Reader at subscription scope [foundry-rbac].
- **Agent identity.** Foundry provisions a Microsoft Entra agent identity (a specialised identity
  type with a parent "blueprint") per agent, so tool calls authenticate without secrets in prompts or
  code; some tool connections use the project managed identity instead, and the page's advice is to
  grant each downstream resource a narrow role at resource or resource-group scope rather than
  subscription-wide [foundry-agent-identity]. Incoming access to the blueprint endpoint is a
  separate, preview scheme. Identity concepts across vendors:
  [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal).
- **Conditional Access for agents** needs Microsoft 365 E7, or a Microsoft Agent 365 licence
  "paired with at least Microsoft Entra P1 or Microsoft 365 E3" [entra-ca-agent-id], per Entra's
  pages (dated 2026-07-31, read 2026-12-03). For agent identities the only grant control is Block
  ("Block access: The only available option for agent identities, because there's no interactive
  remediation possible"), and the only condition is Agent risk (preview). Agent users are preview
  targets and can also be granted access with "Require device to be marked as compliant"
  [entra-ca-agents].
- **Network controls for agents:** Global Secure Access for agents sends Copilot Studio agents'
  outbound traffic through Microsoft's globally distributed proxy, so web content filtering, threat
  intelligence filtering and network file filtering apply to agents as they do to users. Forwarding
  is switched on in the Power Platform admin center per environment or environment group; it covers
  HTTP node traffic, custom connectors and the MCP Server Connector, and policies come from the
  tenant-wide baseline profile. The page says "Extending Microsoft Entra security features to agents
  requires Microsoft Agent 365" (updated 2026-06-15, read 2026-12-09) [gsa-agents]. It covers
  Copilot Studio agents only.
- **IdP:** Entra ID is the identity provider for all of this; no other IdP is documented on the pages
  read.
- **Licences, who needs one:** Foundry needs no seat (Azure consumption, see the
  [price basis](#foundry-as-an-agent-platform); Claude is billed via Azure Marketplace
  [claude-foundry]); for Copilot Studio, Microsoft 365 Copilot and Agent 365 see the
  [Licences](#licences-2026-11-18) table rather than a second list here.

### At a glance: Microsoft

| Dimension | Foundry Agent Service | Copilot Studio / Microsoft 365 Copilot |
|---|---|---|
| Runtime | Prompt, voice and hosted (container) agents [foundry-agents] | Studio-hosted agents; Managed Runtime for apps ([Managed Runtime](microsoft-365-copilot-agents-analysis.md#microsoft-copilot-managed-runtime-preview)) |
| Claude availability | Yes, Azure-hosted or Anthropic-hosted; Anthropic-hosted is Global Standard only, and US Data Zone Standard applies only to Azure-hosted [claude-foundry] | Claude models are offered in Copilot; the EU Data Boundary covers only Claude Opus 5.5 and Sonnet 5.5, since 2026-12-09 ([Residency](microsoft-365-copilot-analysis.md#residency-only-two-claude-models-in-the-eu-data-boundary-claude-on-foundry-has-no-eu-data-zone-either)) |
| MCP / A2A | MCP servers as tools; A2A v1.0 generally available, v0.3 in preview [foundry-agents] | Work IQ over A2A, MCP, REST ([work-iq-overview]); BYO MCP servers are preview ([byo-mcp]) |
| Memory | Memory is a listed Foundry tool [foundry-agents] | Not checked in this pass (see [Three things called "harness"](microsoft-365-copilot-agents-analysis.md#three-things-called-harness)) |
| Agent identity and IdP | Entra agent identity per agent; Entra ID | Entra; [Agent 365 registry](../frameworks/agentic-enterprise-os-landscape.md#agent-registries-compared) |
| Least-privilege roles | Foundry Agent Consumer (invoke), Foundry User (build) | Maker and invoke roles not checked; the tenant-admin roles are in [Licences](#licences-2026-11-18) |
| Licences | Azure consumption; no seat | Per-user Copilot or usage-based billing; Agent 365 per user |
| Regions | Claude: no EU Data Zone (see Residency) | EU Data Boundary covers Claude Opus 5.5 and Sonnet 5.5 only |
| Release status | Foundry Learn pages read 2026-11-20 (no status label recorded); Entra agent identity status in [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal) | See [Timeline](microsoft-365-copilot-analysis.md#timeline) |

## Checking agent configuration in a tenant (community tools, 2026-12-07)

The Microsoft pages above say what an agent can be granted. Two open-source PowerShell projects check
what a tenant has actually configured. Neither is a Microsoft product page: the facts below come from each
project's own site, README and LICENSE (read 2026-12-07) and from `gh api` (2026-12-07).

**Maester** ([maester.dev][maester], [`maester365/maester`][maester-repo]; MIT, copyright "Maester Team";
1,214 stars; release 3.0.0 on 2026-11-30) is a test framework for Microsoft security configuration. It
runs locally or in CI (GitHub Actions, Azure DevOps and others) and exports results as CSV, Excel, HTML,
JSON or Markdown. Since 3.0 its checks run on its own engine; custom tests written for 2.x with Pester
still run when Pester 5.7.1 or later is installed (README). Its
[test list][maester-tests] has an "AI and agents" area (34 checks on 2026-12-07) and a
[Copilot Studio filter][maester-copilot-studio] with ten checks, among them:

- MT.1113 "AI agents should not be shared with broad access control policies."
- MT.1114 "AI agents should require user authentication."
- MT.1119 "AI agents should not have hard-coded credentials in topics."
- MT.1120 "AI agents should not use MCP server tools without review."
- MT.1122 "AI agents should not have orphaned ownership."

For Entra agent identities (see [Roles, identity and licences](#roles-identity-and-licences)) it lists
preview checks, for example MT.1181 "Conditional Access policy is present that blocks high agent risk
sign-ins.", MT.1209 "Agent Identities and Blueprint Principals should not be assigned privileged Entra
directory roles (Preview)." (filed under privileged access, not the AI area) and MT.1223 "Agent Identities
should not have high-risk Microsoft Graph permissions (Preview)." These are a sample, not the full list.
The homepage also suggests that an agent which changes tenant configuration run the Maester tests to check
its own work; that is a described use, not a check. [Maester Cloud][maester-cloud] is a paid layer for run
history, drift detection and evidence, built on the open-source runner. maester.dev describes it as
running in the customer's own Azure subscription; maester.cloud marks a hosted version "coming soon".
Its [pricing page][maester-cloud-pricing] lists "SOC 2 / ISO 27001 and vendor review support" under
enterprise readiness: help with a buyer's review, not a certificate it holds. Its two pages describe
reports kept as JSON and HTML, with changes pinned to a date and run ID; neither says the evidence is
signed or attested (read 2026-12-07).

**Microsoft365DSC** ([microsoft365dsc.com][m365dsc], [`Microsoft365DSC/Microsoft365DSC`][m365dsc-repo];
MIT, copyright Microsoft Corporation; the site says it is "led by Microsoft engineers and maintained by the
community"; 2,480 stars; release 2.26.1202.1 on 2026-12-02) keeps tenant configuration as code with
PowerShell Desired State Configuration: export a snapshot, compare tenants, and report or correct drift.
Its resource index names two AI-related resources, `TeamsAIPolicy` and
`O365CopilotSettingsPeopleEnhancedPersonalization`, and no resource for agent identities or Copilot Studio
agents. It collects telemetry by default; the README gives the opt-out. The 2.x line began with
2.26.1007.1 (2026-10-08), whose notes mark many changes `[BREAKING CHANGE]`, after a refactor to
class-based resources ([PR #7445][m365dsc-7445], merged 2026-09-13). Microsoft's own tenant configuration
management API in Microsoft Graph (UTCM/TCM, see
[Microsoft 365 Copilot analysis](microsoft-365-copilot-analysis.md)) overlaps it. A project collaborator
wrote on 2026-03-18 ([issue #6975][m365dsc-6975]) that there is "no roadmap to start "migrating" to cover
the TCM APIs"; the project will reuse TCM's open schema instead. Microsoft publishes a converter from
Microsoft365DSC files to TCM templates ([`microsoft/M365DSC-to-TCM`][m365dsc-to-tcm], MIT).

**Broader tenant posture tools.** These check Microsoft 365 configuration in general; we did not check
them for agent-specific tests. Repository facts from `gh api` (2026-12-07), scope from each README.

| Tool | Repository, license, stars | Latest release | What its README says it checks |
|---|---|---|---|
| ScubaGear | [`cisagov/ScubaGear`][scubagear], CC0-1.0, 2,845 | v2.0.0 (2026-10-22) | A tenant against CISA's Secure Cloud Business Applications (SCuBA) baselines for Entra ID, Exchange Online, Power BI, Power Platform, SharePoint, Teams and the security suite, plus a "Super Intelligence (SI)" baseline for "SI and SI Agents security and governance settings" marked "in development"; HTML, JSON and CSV reports |
| Monkey365 | [`silverhack/monkey365`][monkey365], Apache-2.0, 1,427 | v1.2.0 (2026-12-04) | Microsoft 365, Azure and Entra ID, with rulesets for the CIS Microsoft 365 Foundations Benchmark v7.0.0 and CIS Azure benchmarks |
| Prowler | [`prowler-cloud/prowler`][prowler], Apache-2.0, 15,404 | 5.54.0 (2026-12-04) | A multi-cloud security platform; its provider table lists M365 with 144 checks |
| CIPP | [`CyberDrain/CIPP`][cipp], AGPL-3.0, 119 | v11.5.0 (2026-11-30) | "a multi-tenant management portal for Microsoft Partners"; the older `KelvinTegelaar/CIPP` (1,259 stars) last released v10.7.0 (2026-07-24) |

## Microsoft Defender for AI agents (read 2026-12-18)

What Microsoft documents for defending agents with Defender, and what each part depends on. Nothing here
was tested. Of the four pages read, the support matrix labels local agent discovery and runtime protection as
GA or preview per platform, and the detection page is in public preview; the overview gives no labels.

**Risks the overview names** [defender-ai]: compromised models and dependencies; agents with too many
permissions or badly configured tool sign-in; unsafe actions at run time; attacks through content, including
hidden instructions in an email that nobody has to click; and a stolen user identity that drives a trusted
agent, so the actions look legitimate.

| Part | What it does | What it depends on |
|---|---|---|
| Inventory and posture | Lists cloud and local agents with risk, exposure and blast-radius levels, configuration, tools and MCP servers. `N/A` as a risk level doesn't mean the agent is without risk [defender-agent-inventory] | Cloud agents need security for AI agents enabled, with the Microsoft 365 connector. Local agents are onboarded separately |
| Real-time protection | Checks tool calls and responses against rules. The default rule only audits; blocking needs a custom rule. Both are recorded in `BehaviorInfo` [defender-ai] | Agent 365 agents that use Work IQ MCP, or customer MCP tools onboarded to Agent 365 |
| Threat detection (public preview) | Near-real-time alerts for jailbreaks, indirect prompt injection, spread of malicious content, leaked secrets, evasion, reconnaissance of the model, and suspicious users or IP addresses [defender-detect] | Security for AI agents enabled, with the Microsoft 365 connector that collects Agent 365 observability data. Copilot Studio, Foundry and Agent Builder agents send it by default, others through the Agent 365 SDK. Foundry agents must be published. Local agents are onboarded separately and need runtime protection set up |
| Identity attacks | Correlates identity, authorization and resource signals to find misuse of trusted agent workflows [defender-ai] | Not stated on the overview |
| Local agents on devices | Discovery is GA on Windows and macOS apart from marked preview rows, and preview on Linux and Windows Subsystem for Linux. Runtime protection on Windows is preview [defender-agent-matrix] | Defender for Endpoint, in active mode for threat detection [defender-detect]. Finding MCP server configurations on Linux needs the Insiders-Slow update channel [defender-agent-matrix] |
| AI infrastructure | Discovers models and services, scans models for malware, unsafe operators, serialization flaws and exposed secrets, and alerts on Foundry applications [defender-ai] | The overview points to AI security posture management for models and to threat protection for AI services for alerts; neither page was read |

**Claude Code:** Defender discovers it on Windows, macOS and Linux (preview), and for runtime protection on Windows
(preview) reads its events through Claude Code's own hooks. The matrix warns that a supported agent isn't thereby a protected one:
audit or block mode has to be set up on the device [defender-agent-matrix].

**Hunting:** agent activity is in `CloudAppEvents`, inventory in `AgentsInfo`, rule hits in `BehaviorInfo` and
`BehaviorEntities`, alerts in `AlertInfo` and `AlertEvidence` [defender-detect]. `AgentsInfo` keeps several
snapshots per agent, so a query has to pick the latest one [defender-agent-inventory].

**What to take from it:** check these before counting on it:

- **Setup:** is there an Agent 365 licence, and is the Microsoft 365 connector on?
- **Data:** does the agent send Agent 365 observability data, and is each Foundry agent published?
- **Blocking:** does the agent use Work IQ MCP or customer MCP tools onboarded to Agent 365, and does a
  custom rule block? The default rule only logs, and the overview describes no real-time checks for other tools.
- **Local agents:** is runtime protection set up on each device (Windows only, preview)?

### Local agents named in the support matrix (read 2026-12-23)

The matrix [defender-agent-matrix] (updated 2026-12-16) names 66 local agents and VS Code extensions, each
with a vendor. A combination it doesn't list isn't currently documented as supported. The vendor names are
Microsoft's, and the discovery tables give no link or version, so a name alone doesn't pin down a product.
For example, it lists Devin Desktop and Windsurf as separate agents, although Windsurf was rebranded Devin
Desktop ([windsurf-analysis.md](../coding-agents/windsurf-analysis.md)). It also lists Cursor (Anysphere) and
Grok Build (SpaceXAI) as separate agents, although Cursor's changelog announced "Cursor is now Grok Build"
([cursor-analysis.md § Rename](../coding-agents/cursor-analysis.md#rename-cursor-is-now-grok-build)).

Platforms: W = Windows and M = macOS, both GA; M\* = macOS in preview; S = Windows Subsystem for Linux and
L = Linux, both preview. Runtime protection exists only on Windows, in preview: *events* means Defender reads
the agent's own event interface (its hooks); *network* means Defender inspects traffic to well-known
inference services, which doesn't cover agents that use certificate pinning or HTTP/3. For the VS Code
extensions, discovery comes from the Defender client's inventory of installed extensions; finding MCP
server configurations still needs antivirus active mode and real-time protection.

| Vendor (as the matrix names it) | Agents and platforms | Runtime protection | Covered here |
|---|---|---|---|
| Agentic AI Foundation | Goose CLI (W, M, S, L); Goose Desktop (W, M, S, L) | None | [goose-analysis.md](goose-analysis.md) |
| Alibaba Cloud | Qwen Code (W, M, S, L); Qwen Code Desktop (W, S, L); Qwen Studio (W, M) | None | Qwen Code: rows in [coding-agents-comparison-landscape.md](../coding-agents/coding-agents-comparison-landscape.md); Qwen Code Desktop, Qwen Studio: none yet |
| Amazon | Kiro CLI (W, M, S, L); Kiro IDE (W, M, S, L) | None | [kiro-analysis.md](../coding-agents/kiro-analysis.md) |
| Amp | Amp CLI (W, M, S, L) | None | [amp-analysis.md](../coding-agents/amp-analysis.md) |
| Anomaly | OpenCode (W, M, S, L) | None | [opencode-analysis.md](../coding-agents/opencode-analysis.md) |
| Anthropic | Claude Code (W, M, S, L); Claude Desktop (W, M, S, L); VSCode Claude Code Extension (W, M\*) | Claude Code: events; Claude Desktop: events (Code mode); VSCode Claude Code Extension: events | The whole corpus; [cc-native/](../../cc-native/README.md) |
| Anysphere | Cursor (W, M, S, L) | None | [cursor-analysis.md](../coding-agents/cursor-analysis.md) |
| Block | Buzz (W, M, S, L) | None | None yet |
| ByteDance | Trae IDE (W, M, S, L) | None | [trae-analysis.md](../coding-agents/trae-analysis.md) |
| Claw | Nanobot (W, M, S, L); ZeroClaw (W, M, S, L) | None | Name only: nanobot and ZeroClaw rows in [always-on-teammate-agents-landscape.md](always-on-teammate-agents-landscape.md) |
| Cline | Cline CLI (W, M, S, L); VSCode Cline Extension (W, M\*) | None | [cline-analysis.md](../coding-agents/cline-analysis.md) |
| Cognition | Devin CLI (W, M, S, L); Devin Desktop (W, M, S, L); Windsurf (W, M, S, L) | None | [devin-cli-analysis.md](../coding-agents/devin-cli-analysis.md), [windsurf-analysis.md](../coding-agents/windsurf-analysis.md) |
| DeepSeek | DeepSeek Harness (W, M, S, L) | None | [deepseek-harness-analysis.md](../coding-agents/deepseek-harness-analysis.md) |
| Earendil Works | Pi Coder (W, M, S, L) | None | [pi-analysis.md](../coding-agents/pi-analysis.md) (Pi's npm packages moved to the `@earendil-works` scope) |
| Element Labs | LM Studio (W, M, S, L); LM Studio Bionic (W, M) | None | LM Studio: rows in [CC-model-provider-configuration.md](../../cc-native/configuration/CC-model-provider-configuration.md); LM Studio Bionic: none yet |
| Factory | Droid CLI (W); Factory App (W) | None | Droid: only mentioned, in cc-community docs; Factory App: none yet |
| GitHub | GitHub Copilot App (W, M, S, L); GitHub Copilot CLI (W, M, S, L); VSCode GitHub Copilot Extension (W, M\*, S, L) | GitHub Copilot App: events; GitHub Copilot CLI: events; VSCode GitHub Copilot Extension: events | [github-copilot-cli-analysis.md](github-copilot-cli-analysis.md), [github-copilot-cloud-agent-analysis.md](github-copilot-cloud-agent-analysis.md) |
| Google | Antigravity CLI (W, M, S, L); Antigravity Desktop (W, M, S, L); Antigravity IDE (W, M, S, L); Gemini CLI (W, M, S, L); VSCode Gemini Code Assist Extension (W, M\*) | None | [antigravity-analysis.md](../coding-agents/antigravity-analysis.md), [gemini-cli-analysis.md](../coding-agents/gemini-cli-analysis.md) |
| JetBrains | Junie CLI (W, M, S, L) | None | None yet (Junie is only mentioned) |
| Kilo Code | Kilo CLI (W, M, S, L) | None | [kilo-code-analysis.md](../coding-agents/kilo-code-analysis.md) |
| Microsoft | Clawpilot (W, M); Foundry Local (W, M); Microsoft Scout (W, M); VS Code AI Foundry Extension (W); VS Code Windows AI Studio Extension (W) | None | Microsoft Scout: name only, Autopilot was previously called Scout ([microsoft-365-copilot-agents-analysis.md § The new Copilot](microsoft-365-copilot-agents-analysis.md#the-new-copilot-2026-09-25-home-copilot-code-autopilot)); Foundry Local: only mentioned, in [coding-agents-comparison-landscape.md](../coding-agents/coding-agents-comparison-landscape.md); the rest: none yet |
| Moonshot AI | Kimi Code CLI (W, M, S, L); Kimi Work (W); VSCode Kimi Code Extension (W, M\*) | None | Kimi Code CLI: [kimi-code-analysis.md](../coding-agents/kimi-code-analysis.md), which only mentions the VS Code extension; Kimi Work: none yet |
| Nous Research | Hermes Agent (W, M, S, L) | None | [hermes-agent-analysis.md](hermes-agent-analysis.md) |
| Ollama | Ollama Desktop (W, M, S, L) | Ollama Desktop: network | Rows in [CC-model-provider-configuration.md](../../cc-native/configuration/CC-model-provider-configuration.md) |
| OpenAI | ChatGPT Classic (W, M); ChatGPT Desktop (W, M, S, L); Codex CLI (W, M, S, L); Codex Desktop (W, M); VSCode Codex Extension (W, M\*) | ChatGPT Classic: network; ChatGPT Desktop: network (Chat mode) | Codex CLI: [codex-cli-analysis.md](../coding-agents/codex-cli-analysis.md), which only mentions the IDE extension; Codex Desktop: its background computer use in [computer-use-agents-landscape.md § Closed products compared](computer-use-agents-landscape.md#closed-products-compared-read-2026-12-18); ChatGPT Desktop: only mentioned, in [browser-agents-landscape.md](browser-agents-landscape.md); ChatGPT Classic: none yet |
| OpenClaw Foundation | OpenClaw (W, M, S, L) | OpenClaw: network | [always-on-teammate-agents-landscape.md](always-on-teammate-agents-landscape.md) |
| Perplexity | Perplexity Desktop (W, M) | None | None yet (only mentioned) |
| Quora | Poe Desktop (W, M) | None | None yet |
| Replit | Replit Agent (W) | None | Rows in [coding-agents-comparison-landscape.md](../coding-agents/coding-agents-comparison-landscape.md) |
| Roo Code | VSCode Roo Code Extension (W, M\*) | None | Only mentioned, in [kilo-code-analysis.md](../coding-agents/kilo-code-analysis.md) |
| Snowflake | CoCo CLI (W, M, S, L); CoCo Desktop (W, M) | None | None yet |
| SpaceXAI | Grok Bot (W, M, S, L); Grok Build (W, M, S, L) | None | Grok Build: [cursor-analysis.md § Rename](../coding-agents/cursor-analysis.md#rename-cursor-is-now-grok-build); Grok Bot: [always-on-teammate-agents-landscape.md](always-on-teammate-agents-landscape.md) |
| Stencil | Oh My Pi (W, M, S, L) | None | [pi-analysis.md § Fork: omp](../coding-agents/pi-analysis.md#fork-omp-oh-my-pi) |
| Tencent | QClaw (W, M) | None | None yet (only mentioned) |
| Warp | Warp (W, M, S, L) | None | Rows in [coding-agents-comparison-landscape.md](../coding-agents/coding-agents-comparison-landscape.md) |
| Z.ai | ZCode (W, M, S, L) | None | Name only: a list of supported agents in [CC-community-tooling-landscape.md](../../cc-community/CC-community-tooling-landscape.md) |

"Name only" means a doc covers a product of that name, but the matrix gives nothing to confirm it is the
same one. Plan rows N423 to N426 track the agents with no coverage here yet, by vendor group; N427 checks the
names that may be one product (nanobot and ZeroClaw under "Claw", Cursor and Grok Build, Devin Desktop and
Windsurf). Roo Code, which this corpus only mentions, has no plan row.

## Grounding layers

"Microsoft IQ is a unified intelligence layer for enterprise AI" with four parts [microsoft-iq]:

| Layer | Grounds on | Status (2026-11-18) |
|---|---|---|
| Work IQ | Microsoft 365 work data plus "business and workflow data from Dynamics 365 and Power Platform"; reached over A2A, a remote MCP server or REST, billed in Copilot Credits [work-iq-overview] | API GA since 2026-06-16 [work-iq-ga] |
| Fabric IQ | Business entities over OneLake data, through an ontology and Power BI semantic models: "Fabric IQ provides context on business entities and data" [fabric-iq] | Preview ("IQ (preview) workload," "ontology (preview)") |
| Foundry IQ | Permission-aware knowledge bases over Blob Storage, SharePoint, OneLake and the web; "Azure AI Search is now Foundry IQ" [foundry-iq] | Mixed: "Some Foundry IQ features are now generally available, while others remain in preview" |
| Web IQ | Web data, per the hub page only [microsoft-iq] | Not checked further |

- **Dataverse:** its own intro page does not call it a data layer for agents [dataverse-intro];
  agents reach it as a declarative-agent knowledge source (see
  [Declarative agents](microsoft-365-copilot-agents-analysis.md#declarative-agents)) and Managed Runtime apps use it as a data source
  [managed-runtime-licensing-faq].
- **Microsoft Fabric** is the analytics platform around OneLake, "the centralized, logical data lake
  for Fabric" [fabric-overview]. Its **data agent** "is a generally available feature" — read-only,
  up to five data sources, a paid F2-or-higher capacity, answers capped at 25 rows by 25 columns
  [fabric-data-agent] — though Fabric's overview files it under the preview Fabric IQ workload.
- **Azure Service Fabric is unrelated:** "a distributed systems platform" for "microservices and
  containers" [service-fabric], not part of the agent or data stack.

### Microsoft's own MCP servers (read 2026-12-27)

Besides Work IQ's remote MCP server (above), Microsoft documents MCP servers for Dataverse and for
tenant administration. Business Central's server is in
[CC-business-api-integrations.md § ERP](../../cc-native/plugins-ecosystem/CC-business-api-integrations.md#erp).

| Server | Reaches | Status | Notes |
|---|---|---|---|
| Dataverse MCP server | Dataverse tables and records, remote at `https://{org}.crm.dynamics.com/api/mcp` [dataverse-mcp] or through the `@microsoft/dataverse` local proxy, which Learn recommends for most non-Microsoft clients that can run local servers [dataverse-mcp-clients] | "The /api/mcp endpoint provides the generally available set of Dataverse MCP tools"; `/api/mcp_preview` adds preview tools once an admin enables them [dataverse-mcp-faq] | Copilot Studio is enabled by default; other clients, among them GitHub Copilot, Claude desktop and Claude Code, need a Power Platform admin to enable them per environment [dataverse-mcp] [dataverse-mcp-config]. Dataverse security roles and row-level security apply; billable use is measured in Copilot Credits, and whether use is billed depends on the access route and licence [dataverse-mcp-faq] |
| Microsoft MCP Server for IT Admins | Microsoft Graph: Entra read and write, Intune read-only, at `https://mcp.svc.cloud.microsoft/admin` | Renamed from Microsoft MCP Server for Enterprise, whose `/enterprise` endpoint is deprecated and "keeps working for a few months"; the overview page gives the server no preview or GA label, only the related Entra Dynamic permissions feature is marked preview [graph-mcp-admins] | Delegated permissions only; write tools ask for confirmation; no extra cost or separate license; 100 requests per minute per user; offered under the Microsoft APIs Terms of Use [graph-mcp-admins] |

- **Catalog:** the `microsoft/mcp` repository (MIT, 3,958 stars, read 2026-12-27) builds the Azure and
  Fabric MCP servers and lists 33 Microsoft MCP servers; its only status label is "(Public Preview)" on
  Fabric. On 2026-12-27 it still listed the deprecated `/enterprise` endpoint, described that server as
  read-only while Learn now lists Entra writes, and listed Dataverse only as `Local`, while Learn
  documents both the remote URL and the local proxy [ms-mcp-catalog] [dataverse-mcp-clients].

### Process mining and its MCP server (read 2026-12-27)

Power Automate's process mining builds process maps and metrics from an event log, which needs a
case ID, an activity name and a timestamp for each event [pm-data]. Task mining is its desktop
counterpart: it analyses recordings of what people do on their desktops [task-mining].

- **Data in:** Power Query connectors, with a pointer to the general Power Query connector list. The
  pages walk through Text/CSV, which needs OneDrive for Business, and Dataverse through OData
  [pm-data]. Incremental refresh is documented from Azure Data Lake Storage Gen2 and Fabric OneLake
  [pm-refresh].
- **SharePoint, by inference only:** the process mining pages in Sources don't name SharePoint. The
  SharePoint folder, SharePoint list and SharePoint Online list connectors list Power Query Online
  among their products [pq-sp-folder] [pq-sp-list] [pq-sp-online-list], and the Power Query
  overview names Process Advisor, process mining's former name [pm-security], in a non-exhaustive
  list of products that use Power Query Online [pq-overview]. The same overview warns that a
  product's use of Power Query Online "doesn't establish support for every connector", so the
  SharePoint route is inferred, not documented: check that the connector is offered when choosing
  the process's data source.
- **Copilot:** in Microsoft's words, Copilot "can support ingestion only in a process created through
  Azure Data Lake as a source", and analysis only in the Process Mining desktop application
  [pm-copilot-faq].
- **MCP server:** "Process Mining MCP", added to a Copilot Studio agent through the Process Mining
  connector. Its tools cover case-based and object-centric processes, and saving a change (a view,
  a dashboard tab and the like) needs the user's explicit confirmation. Prerequisites include an
  active Process Mining license and "Copilot Studio licensing that covers the Premium Process Mining
  connector" [pm-mcp-agent] [pm-mcp-ref]. Neither page gives it a preview or GA label, and it isn't
  among the catalog's 33 servers (above).
- **Licences:** a 90-day trial. The per-user Power Automate Premium licence includes task mining and
  adds 50 MB of process mining capacity to a tenant pool of up to 100 GB. Beyond that, the
  tenant-wide Process Mining add-on adds 100 GB of capacity, 2 GB of Dataverse database and 1 TB of
  Dataverse file capacity. The page links to pricing instead of stating prices [pm-licensing].

## Licences (2026-11-18)

What a tenant needs, from Microsoft's pages as of 2026-11-18. Microsoft's licence pages call the
product "Microsoft Copilot"; this doc keeps "Microsoft 365 Copilot". In the apps, users see a
label of "Copilot Chat (Basic)", "M365 Copilot (Basic)" or "M365 Copilot (Premium)" under their
name, per [copilot-chat-labels] (read 2026-12-08). Both Learn pages warn that
licensing availability and terms can change, so confirm in the Product Terms before buying.

| Licence | What it gives for agents | Source |
|---|---|---|
| Microsoft 365 E3, E5 | The base. Copilot is an add-on for both. Agent 365 is not included in either; Agent 365 works best with E5 as the base, and at least one user needs a qualifying Agent 365 licence | [m365-licence-compare], [agent365-overview] |
| Microsoft 365 E7 "Frontier Suite" | E5 plus Microsoft Copilot, the Microsoft Entra Suite and Agent 365 in one licence, per Learn's comparison page (ms.date 2026-10-28, read 2026-12-03), which gives no dates. The Microsoft 365 blog of 2026-03-09 announced it: "Microsoft 365 E7 will be available for purchase on May 1 at a retail price of $99 per user per month" (no region stated) [e7-m365-blog]. The Agent 365 product page lists an E7 (No Teams) price of $90.45, region not stated (per that page, read 2026-12-03) [agent365-pricing]. Agent 365 alone is "standalone at USD15 per user per month" [agent365-ga-blog]. E7 is also the gate for Agent 365 Frontier ([Frontier table](#the-frontier-program)) | [m365-licence-compare], [e7-m365-blog], [agent365-pricing] |
| Business Premium, Standard, Basic, Apps for Business, Teams Essentials | Eligible bases for "Microsoft Copilot Business", an add-on for tenants of up to 300 users, annual commitment. Business Premium is also an eligible base for the Microsoft 365 Copilot add-on | [copilot-licence-options] |
| Microsoft 365 Copilot add-on | Full Copilot Chat and agent experiences; grounding on SharePoint and Graph data. The same page's licensing table calls the licence required for authoring in Copilot Studio, while its Copilot Studio section says Copilot Studio is available to all Microsoft 365 users, so treat the authoring rule as unsettled [da-prerequisites]. Eligible bases include E3, E5, F1, F3 and the Business plans | [copilot-licence-options], [da-prerequisites] |
| Usage-based billing (Copilot Credits) | Agents without a Copilot licence, with limits: SharePoint, Copilot connectors, embedded file and Dataverse knowledge work; email, People and Teams knowledge need the licence. Needs an Azure subscription and a billing policy; not supported in GCC or GCCH | [da-prerequisites] |
| No Copilot licence, no billing | Copilot Chat is "available to all Microsoft 365 users" with agents grounded on instructions or the web; Copilot Studio is available to all Microsoft 365 users, with grounding on organisational data needing billing or a licence | [da-prerequisites] |
| Developer tenants | A Microsoft 365 Developer Program instant sandbox (E5, add-ons purchasable); a configurable sandbox cannot buy Copilot, so agents are limited to web grounding | [da-prerequisites] |

- **Copilot UX components (SPFx):** need the Copilot add-on on top of E3, E5 or E7, also for development and testing; see [Copilot UX components](microsoft-365-copilot-agents-analysis.md#copilot-ux-components-spfx).
- **Work IQ:** the Work IQ API is independent of Microsoft 365 Copilot licensing, billed by usage in Copilot Credits shared with other eligible services [work-iq-overview].
- **Frontier:** licence rules differ by program; see [The Frontier program](#the-frontier-program)
  rather than a second list here.
- **Admin roles seen on Microsoft's pages:** AI Administrator, Security Administrator or Office
  Apps Administrator to switch on business Frontier [frontier-admin]; a global admin for Agent 365
  Frontier [frontier-agent365]; a Power Platform or Dynamics 365 admin to enable generative AI
  features for Copilot Studio; a Teams admin to allow custom-app upload for Agents Toolkit
  sideloading [da-prerequisites]. The agent settings page lists the tenant controls (agent
  management rules, agent and plugin access, user access, sharing) but names no role
  [a365-agent-settings].
- **Navigation aids, not sources:** [M365 Maps][m365maps] is a licensing-diagram and
  feature-matrix site by Aaron Dinnage (page dated August 2026, read 2026-11-18). Its
  [guide][m365maps-guide] says "This site does not represent Microsoft, and no warranty is given
  or implied" and that it runs as an Azure Static Web App; its [change log][m365maps-changes] is
  grouped by month (both read 2026-12-08). The guide links no source repository, and a GitHub
  repository search for "m365maps" found none for the current site. An older repository of the
  licensing diagrams, `ksagala/Licensing` (created 2019, last pushed 2023, its homepage a
  LinkedIn article by Dinnage), has no licence file, so link to the diagrams, never copy them.
  [MSPortals.io][msportals] is an index of Microsoft admin and other portals (974 listed on
  2026-11-18), set up and owned by Adam Fowler; its About page says it "is not owned or endorsed
  by Microsoft in any way", and corrections go through its GitHub repository, which has no
  licence file (read 2026-12-08). Neither was used for any fact above; every licence statement rests on a
  Microsoft page.

## Cross-References

- [microsoft-365-copilot-analysis.md](microsoft-365-copilot-analysis.md) — the Microsoft 365
  Copilot family fact-check this map was split from: SharePoint Skills, Copilot Studio, Agent 365
  governance, residency, pricing and training
- [microsoft-365-copilot-agents-analysis.md](microsoft-365-copilot-agents-analysis.md) — Cowork,
  the new Copilot, Managed Runtime, declarative agents and the build paths
- [aws-agent-stack-analysis.md](aws-agent-stack-analysis.md),
  [google-cloud-agent-stack-analysis.md](google-cloud-agent-stack-analysis.md),
  [oracle-cloud-agent-stack-analysis.md](oracle-cloud-agent-stack-analysis.md),
  [ibm-agent-stack-analysis.md](ibm-agent-stack-analysis.md),
  [alibaba-cloud-agent-stack-analysis.md](alibaba-cloud-agent-stack-analysis.md) — sibling cloud
  agent stacks
- [cloud-agent-platforms-landscape.md](../infrastructure/cloud-agent-platforms-landscape.md) — the
  cloud agent platforms compared
- [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md) — Entra Agent
  ID, the identity layer under Agent 365 and Copilot Studio agents
- [microsoft-mxc-analysis.md](../infrastructure/microsoft-mxc-analysis.md) — Microsoft's sandbox SDK
  for agent-generated code (MXC), shown in the [overview diagram](#overview-diagram-2026-12-03)
- [glossary.md](../../glossary.md) — abbreviations used here

## Not included

| Name | Reason | Date | Link |
|---|---|---|---|
| M365-Investigation-Toolkit (securigeek) | Off scope (not an agent tool): read-only PowerShell evidence collector for Microsoft 365 and Entra ID incident response, with no agent or Copilot checks in its README; 90 stars, created 2026-03-07, last push 2026-03-09, v1.0.0 only (`gh api` 2026-12-08). Reassess: 1,000 stars, a named independent user, or agent and Copilot checks added | 2026-12-07 | [repo](https://github.com/securigeek/M365-Investigation-Toolkit) |

## Sources

| Source | Content |
|---|---|
| [Maester][maester], [`maester365/maester`][maester-repo], [checks][maester-tests], [Copilot Studio checks][maester-copilot-studio], [Maester Cloud][maester-cloud], [pricing][maester-cloud-pricing] | Community test framework: license, engine, CI targets, agent check titles, the cloud layer (read 2026-12-07) |
| [Microsoft365DSC][m365dsc], [`Microsoft365DSC/Microsoft365DSC`][m365dsc-repo] | Tenant configuration as code: scope, AI-related resources, telemetry, 2.x release notes; [PR #7445][m365dsc-7445], [issue #6975][m365dsc-6975] on TCM, [`microsoft/M365DSC-to-TCM`][m365dsc-to-tcm] (read 2026-12-07) |
| [ScubaGear][scubagear], [Monkey365][monkey365], [Prowler][prowler], [CIPP][cipp] | Broader tenant posture tools: README scope; license, stars and releases via `gh api` (read 2026-12-07) |
| [Foundry plugin in the GitHub Copilot app (GA post)][foundry-plugin-ga] | GA statement, preview carve-outs, requirements (read 2026-12-16) |
| [Swap the agent, keep the decision][swap-agent] · [AI agent orchestration patterns][azure-patterns] | Contract-driven architecture, gateway as only route, L1 to L3; orchestration ladder and human-participation advice (read 2026-12-16) |
| [Microsoft Agent 365 — Overview][agent365-overview] | GA date, registry scope, per-user licensing model |
| [Agent 365 GA blog (2026-05-01)][agent365-ga-blog] | GA statement, E7 or standalone USD15 price, local-agent discovery plan naming Claude Code (read 2026-12-03) |
| [Agent 365 connected platforms][a365-connected-platforms], [Anthropic Claude connector][a365-connected-claude], [Third-party agent observability][a365-third-party-obs] | Seven synced platforms, read-only, manual sync, key-based credentials; Claude connector preview; third-party observability a Frontier preview (read 2026-12-03) |
| [Agent 365 registry overview][a365-registry] | Admin path, Defender/Entra/Purview risk signals, E7-or-A365 prerequisite for the risk signals (read 2026-12-03, re-read 2026-12-09) |
| [Microsoft Agent 365 service description][a365-sd], [Use Agent Map][a365-agent-map] | Core versus premium capability per feature (Agent Map premium); the map's E7 (Agent 365) and admin-role prerequisites (read 2026-12-09) |
| [Agent 365 Graph API][a365-graph-api] | Registry access through the package management API; admin roles (read 2026-12-09) |
| [Secure Web and AI Gateway for Copilot Studio agents][gsa-agents] | Agent traffic forwarding, filters, traffic types, Agent 365 requirement (read 2026-12-09) |
| [What are agent identities (Entra)][entra-agent-identities] | Copilot Studio agents get an agent identity with the creator as sponsor (read 2026-12-03) |
| [Conditional Access for agent identities][entra-ca-agents], [Conditional Access for agents][entra-ca-agent-id] | Licence prerequisites; Block as the only grant control for agent identities, compliant device also for agent users; the agent user account's mailbox and chat (read 2026-12-03) |
| [Microsoft 365 admin — Manage BYO MCP servers][byo-mcp] | Preview status, supported/excluded client surfaces |
| [Claude in Microsoft Foundry][claude-foundry] | Deployment types, absence of an EU-region type |
| [Microsoft Foundry — Workflows (preview)][foundry-workflow] | December 2026 retirement, YAML continuity, JSON Schema output format per agent step |
| [Work IQ overview][work-iq-overview] | REST/MCP/A2A surfaces, licensing model, Workspaces |
| [Dataverse MCP server][dataverse-mcp], [FAQ][dataverse-mcp-faq], [configure][dataverse-mcp-config], [other clients][dataverse-mcp-clients] | Remote URL, local proxy, clients, GA and preview endpoints, default client, billing (read 2026-12-27) |
| [Microsoft MCP Server for IT Admins][graph-mcp-admins] | Rename and deprecated endpoint, scope, permissions, cost, limits (read 2026-12-27) |
| [microsoft/mcp catalog][ms-mcp-catalog] | Licence, stars, catalog entries and labels (read 2026-12-27) |
| [Process mining data][pm-data] (updated 2026-09-01), [data refresh][pm-refresh] (updated 2025-08-07), [licensing][pm-licensing] (updated 2026-09-01), [task mining][task-mining] (updated 2025-12-06) | Event log fields, connectors, refresh sources, licences and capacity (read 2026-12-27) |
| [Process mining security][pm-security] (updated 2023-10-30) | Process mining's former name, Process Advisor (read 2026-12-27) |
| [Copilot in process mining FAQ][pm-copilot-faq] (updated 2026-01-16) | Copilot's ingestion and analysis limits (read 2026-12-27) |
| [Process Mining MCP agent][pm-mcp-agent], [server reference][pm-mcp-ref] (both updated 2026-11-30) | Connector, tools, confirmation of saves, prerequisites (read 2026-12-27) |
| [SharePoint folder][pq-sp-folder] (updated 2026-09-29), [SharePoint list][pq-sp-list] (updated 2026-10-09), [SharePoint Online list][pq-sp-online-list] (updated 2026-09-29) connectors; [What is Power Query][pq-overview] (updated 2026-09-30) | Connector products; products that use Power Query Online and the host-support caveat (read 2026-12-27) |
| [Get started with Workflows in Microsoft 365 Copilot][workflows-agent-start] | Frontier early access, not GA |
| [Microsoft Agent 365][agent365-pricing] | Pricing pointer; E7 (No Teams) $90.45 figure only (read 2026-12-03) |
| [Work IQ general availability][work-iq-ga] | GA date, licensing model, "illustrative"-labelled pricing examples |
| [Copilot Cowork — what's new][cowork-whats-new] | GA date, model timeline, Edge local browsing, usage-based billing, MCP apps |
| [Use Copilot Code (Frontier)][code-use] | Local/cloud execution, Managed Runtime publishing |
| [Copilot Managed Runtime licensing FAQ][managed-runtime-licensing-faq] | Credit rate, harness rename, build/run billing split |
| [Declarative agents for Microsoft 365 Copilot][da-overview] | Definition, build tools, MCP-based tools |
| [Set up your development environment for a Microsoft 365 Copilot plugin][da-prerequisites] | Per-capability licensing table, usage billing scope |
| [Researcher with Computer Use admin configuration][researcher-computer-use] | Virtual computer, admin scoping, URL allow/block lists |
| [Microsoft Agent 365 SDK overview][agent365-sdk] | "Doesn't build agents", Claude Agent SDK peer listing, Claude tooling package; OpenTelemetry Distro move, Frontier-only mailbox and notifications (read 2026-12-03) |
| [Microsoft Copilot blog — Ignite 2026 (2026-11-17)][ignite-2026-blog] | Announced GA of Copilot Managed Runtime and Home, Copilot Code GA "in the coming weeks," Autopilot rolling out to Frontier |
| [Copilot Studio — Computer use][studio-computer-use] (updated 2026-12-05), [standalone tool][studio-computer-use-standalone] | Computer-use scope, models, credits per step, controls, human supervision, credential options, unsupported app types; standalone tool preview |
| [Copilot Studio — What's new][studio-whats-new] (updated 2026-12-16) | Computer use GA (May 2026), Windows 365 for Agents MCP server GA (June 2026) |
| [Copilot Studio — Cloud PC pool (preview)][studio-cloud-pc-pool] (updated 2026-11-14) | Pool limits, OS, billing, free tier, licences; limitations and known issues (Entra-only accounts, no CMK, cross-geo toggle, RDP sign-in) |
| [Copilot Studio — generative orchestration][studio-orchestration] (updated 2026-11-10) | Planner behaviour that computer use depends on; naming and description guidance for topics and tools |
| [Windows 365 for Agents — introduction][w365-agents-intro] (updated 2026-08-18), [Cloud PC agent pools][w365-agent-pools] (updated 2026-12-12), [docs hub][w365-agents] | Check-out/check-in model, four consumers, pool reset and provisioning policies |
| [Windows 365 for Agents — product page][w365-agents-product], [plans and pricing][w365-agents-pricing] (undated, read 2026-12-22) | Distinct offering, governance split with Agent 365, Windows and Linux, billing model, trial terms |
| [Windows 365 for Agents — pricing (Microsoft Learn)][w365-agents-paygo] (updated 2026-06-03) | Hourly-window round-up, on-demand vs always-available Cloud PCs by workload |
| [Foundry — Computer use tool][foundry-computer-use] | `computer-use-preview`, gated access, client-side execution |
| [Project Opal — support][opal-support], [admin settings][opal-admin] | Frontier gate, Edge-only Cloud PC agent, default website access |
| [Microsoft Research OPAL][msr-opal] | Unrelated 2016 NL-assistant programming project; name collision only (checked 2026-11-18) |
| [Frontier program][frontier-program], [Frontier features][frontier-features] | Enrolment paths; partial and stale feature index |
| [Autopilot (Frontier) overview][autopilot-docs] (short link aka.ms/autopilot-documentation) | Preview status, identity, oversight, skills and plugins, difference from Cowork and Code |
| [Frontier admin guide][frontier-admin], [Frontier for individuals][frontier-individuals], [Agent 365 Frontier][frontier-agent365], [What is Frontier][frontier-what-is], [App Builder (Frontier)][frontier-app-builder] | Three programs: roles, toggles, licences, terms, regions, named items (2026-11-18) |
| [Compare E3, E5, E7][m365-licence-compare], [Copilot licence options][copilot-licence-options], [E7 announcement (Microsoft 365 blog)][e7-m365-blog], [Agent 365 agent settings][a365-agent-settings], [M365 Maps][m365maps], [MSPortals.io][msportals] | Licences subsection; the last two are third-party navigation aids |
| [Microsoft Foundry overview][foundry-overview], [Agent 365 overview][agent365-overview], [Microsoft Graph overview][graph-overview] | Kind-of-thing characterisations in the disambiguation table |
| [Agent Builder][agent-builder], [Agent Builder vs Copilot Studio][agent-builder-vs-studio], [Copilot Studio overview][studio-overview] | Who builds what; snapshot copy; app creation in preview |
| [Foundry Agent Service overview][foundry-agents], [pricing][foundry-agent-pricing] | Agent types, tools, publishing; price basis |
| [Microsoft IQ][microsoft-iq], [Fabric IQ][fabric-iq], [Foundry IQ][foundry-iq] | Grounding layers and their status |
| [Dataverse][dataverse-intro], [Fabric overview][fabric-overview], [Fabric data agent][fabric-data-agent], [Service Fabric][service-fabric] | Data layer facts; data-agent limits; Service Fabric disambiguation |
| [Foundry RBAC][foundry-rbac] | Role names (current and previous), build/invoke/admin split, quota role (2026-11-20) |
| [Foundry agent identity][foundry-agent-identity] | Entra agent identity, blueprint, tool-call authentication, least-privilege guidance (2026-11-20) |

[agent365-overview]: https://learn.microsoft.com/en-us/microsoft-agent-365/overview
[byo-mcp]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server
[claude-foundry]: https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry
[foundry-workflow]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow
[work-iq-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/
[dataverse-mcp]: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-mcp
[dataverse-mcp-faq]: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-mcp-faq
[dataverse-mcp-config]: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-mcp-disable
[dataverse-mcp-clients]: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-mcp-other-clients
[graph-mcp-admins]: https://learn.microsoft.com/en-us/graph/mcp-server/overview
[ms-mcp-catalog]: https://github.com/microsoft/mcp
[pm-data]: https://learn.microsoft.com/en-us/power-automate/process-mining-processes-and-data
[pm-refresh]: https://learn.microsoft.com/en-us/power-automate/process-mining-data-source
[pm-licensing]: https://learn.microsoft.com/en-us/power-automate/process-advisor-overview
[task-mining]: https://learn.microsoft.com/en-us/power-automate/task-mining-overview
[pm-copilot-faq]: https://learn.microsoft.com/en-us/power-automate/faqs-copilot-in-process-mining
[pm-mcp-agent]: https://learn.microsoft.com/en-us/power-automate/process-mining-mcp-create-cps-agent
[pm-mcp-ref]: https://learn.microsoft.com/en-us/power-automate/process-mining-mcp-server-reference
[pq-sp-folder]: https://learn.microsoft.com/en-us/power-query/connectors/sharepoint-folder
[pq-sp-list]: https://learn.microsoft.com/en-us/power-query/connectors/sharepoint-list
[pq-sp-online-list]: https://learn.microsoft.com/en-us/power-query/connectors/sharepoint-online-list
[pm-security]: https://learn.microsoft.com/en-us/power-automate/process-advisor-security
[pq-overview]: https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query
[workflows-agent-start]: https://support.microsoft.com/topic/get-started-with-workflows-in-microsoft-365-copilot-8c6aba25-db31-443d-8319-bc79747b280a
[agent365-pricing]: https://www.microsoft.com/en-us/microsoft-agent-365
[work-iq-ga]: https://www.microsoft.com/en-us/licensing/news/work-iq-general-availability
[cowork-whats-new]: https://learn.microsoft.com/en-us/copilot/cowork/whats-new
[code-use]: https://learn.microsoft.com/en-us/copilot/code/use-code
[managed-runtime-licensing-faq]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-faq?view=o365-worldwide
[da-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-declarative-agent
[da-prerequisites]: https://learn.microsoft.com/en-us/plugins/prerequisites
[researcher-computer-use]: https://learn.microsoft.com/en-us/copilot/manage/researcher-agent-computer-use
[agent365-sdk]: https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk
[agent365-ga-blog]: https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/
[a365-connected-platforms]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms
[a365-connected-claude]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-anthropic-claude
[entra-ca-agents]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities
[entra-ca-agent-id]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id
[a365-third-party-obs]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability
[a365-registry]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview
[a365-sd]: https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365
[a365-agent-map]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map?view=o365-worldwide
[a365-graph-api]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/graph-api
[gsa-agents]: https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents
[a365-qa]: https://learn.microsoft.com/en-us/answers/questions/6059531/clarity-on-licensing-requirements-for-agent-365
[entra-agent-identities]: https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities
[ignite-2026-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
[frontier-features]: https://www.microsoft.com/en-us/copilot/resources/frontier-features
[frontier-program]: https://www.microsoft.com/en-us/copilot/resources/frontier-program
[autopilot-docs]: https://learn.microsoft.com/en-us/copilot/autopilot/overview
[frontier-admin]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier?view=o365-worldwide
[frontier-individuals]: https://www.microsoft.com/en-us/copilot/resources/frontier-individuals
[frontier-agent365]: https://learn.microsoft.com/en-us/microsoft-agent-365/frontier
[frontier-what-is]: https://support.microsoft.com/en-us/microsoft-365-copilot/what-is-frontier
[m365-licence-compare]: https://learn.microsoft.com/en-us/copilot/plan/compare-copilot-e3-e5-e7
[copilot-licence-options]: https://learn.microsoft.com/en-us/copilot/plan/copilot-license-options
[e7-m365-blog]: https://www.microsoft.com/en-us/microsoft-365/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents/
[a365-agent-settings]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings
[m365maps]: https://m365maps.com/
[m365maps-guide]: https://m365maps.com/guide.htm
[m365maps-changes]: https://m365maps.com/changes.htm
[defender-agent-matrix]: https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix
[defender-ai]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/defender-security-for-ai
[defender-detect]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection
[defender-agent-inventory]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory
[a365-policy-template]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template
[a365-tools]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview
[copilot-chat-labels]: https://support.microsoft.com/microsoft-365-copilot/how-copilot-chat-works-with-and-without-a-microsoft-365-copilot-license
[msportals]: https://msportals.io/
[frontier-app-builder]: https://support.microsoft.com/en-us/microsoft-365-copilot/build-apps-with-microsoft-365-copilot-frontier
[foundry-overview]: https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
[graph-overview]: https://learn.microsoft.com/en-us/graph/overview
[studio-computer-use]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use
[studio-computer-use-standalone]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use-standalone
[studio-whats-new]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new
[studio-cloud-pc-pool]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/use-cloud-pc-pool
[studio-orchestration]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions
[w365-agents]: https://learn.microsoft.com/en-us/windows-365/agents/
[w365-agents-intro]: https://learn.microsoft.com/en-us/windows-365/agents/introduction-windows-365-for-agents
[w365-agent-pools]: https://learn.microsoft.com/en-us/windows-365/agents/cloud-pc-agent-pools
[w365-agents-product]: https://www.microsoft.com/en-us/windows-365/agents
[w365-agents-pricing]: https://www.microsoft.com/en-us/windows-365/agents/compare-plans-pricing
[w365-agents-paygo]: https://learn.microsoft.com/en-us/windows-365/agents/pricing-paygo-always-available
[foundry-computer-use]: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/computer-use
[opal-support]: https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier
[opal-admin]: https://learn.microsoft.com/en-us/copilot/manage/opal-settings-manage
[msr-opal]: https://www.microsoft.com/en-us/research/project/opal/
[agent-builder]: https://learn.microsoft.com/en-us/plugins/agent-builder
[agent-builder-vs-studio]: https://learn.microsoft.com/en-us/plugins/copilot-studio-experience
[studio-overview]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio
[foundry-agents]: https://learn.microsoft.com/en-us/azure/foundry/agents/overview
[foundry-agent-pricing]: https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
[foundry-rbac]: https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry
[foundry-agent-identity]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity
[microsoft-iq]: https://learn.microsoft.com/en-us/microsoft-iq/
[fabric-iq]: https://learn.microsoft.com/en-us/fabric/iq/overview
[foundry-iq]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq
[dataverse-intro]: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-intro
[fabric-overview]: https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview
[fabric-data-agent]: https://learn.microsoft.com/en-us/fabric/data-science/concept-data-agent
[service-fabric]: https://learn.microsoft.com/en-us/azure/service-fabric/service-fabric-overview
[maester]: https://maester.dev/
[maester-repo]: https://github.com/maester365/maester
[maester-tests]: https://maester.dev/docs/tests
[maester-copilot-studio]: https://maester.dev/docs/tests/products/copilot-studio
[maester-cloud]: https://maester.cloud/
[m365dsc]: https://microsoft365dsc.com/
[m365dsc-repo]: https://github.com/Microsoft365DSC/Microsoft365DSC
[maester-cloud-pricing]: https://maester.cloud/pricing
[m365dsc-7445]: https://github.com/Microsoft365DSC/Microsoft365DSC/pull/7445
[m365dsc-6975]: https://github.com/Microsoft365DSC/Microsoft365DSC/issues/6975
[m365dsc-to-tcm]: https://github.com/microsoft/M365DSC-to-TCM
[scubagear]: https://github.com/cisagov/ScubaGear
[monkey365]: https://github.com/silverhack/monkey365
[prowler]: https://github.com/prowler-cloud/prowler
[cipp]: https://github.com/CyberDrain/CIPP
[foundry-plugin-ga]: https://devblogs.microsoft.com/foundry/plugin-for-microsoft-foundry-is-now-generally-available-in-the-github-copilot-app
[swap-agent]: https://techcommunity.microsoft.com/blog/azurearchitectureblog/swap-the-agent-keep-the-decision/4577674
[azure-patterns]: https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns
