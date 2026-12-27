---
title: Business API & MCP Server Integrations
purpose: Landscape of business-oriented MCP servers for Claude Code — payments, accounting, CRM, ERP, legal/IP, and universal hubs. First-party and official sources prioritized.
created: 2026-03-26
updated: 2026-12-27
status: research
---

**Details:** 2026-03-26

## Summary

20+ business Model Context Protocol (MCP) servers are available for Claude Code, covering payments, accounting, CRM, ERP, productivity, and legal/IP domains. Three are official first-party servers (Stripe, HubSpot, Oracle NetSuite); one is from the vendor's official GitHub org (Xero). Microsoft (Dynamics 365 finance and operations, and Business Central, read 2026-12-27) and several manufacturing software vendors also document MCP servers on their own pages; see [ERP](#erp) and [Manufacturing and industrial](#manufacturing-and-industrial-plm-mes-cmms-plc) (read 2026-12-05). Monitoring, infrastructure-as-code and hosting vendors are in [Infrastructure operations](#infrastructure-operations-monitoring-infrastructure-as-code-hosting) (read 2026-12-08). Composio provides a universal hub covering about 1,900 toolkits (checked 2026-11-26).

## Payments

### Stripe (Official)

**Source**: Official hosted MCP server | **URL**: `https://mcp.stripe.com` (2026-03-26)

```bash
claude mcp add --transport http stripe https://mcp.stripe.com
```

- Create customers, manage subscriptions, issue refunds
- Generate invoices, confirm payment intents
- Query transaction history, balance, payouts
- Configuration storable in `.mcp.json` (team-shareable via version control)

## Accounting

### Xero (Official XeroAPI)

**Source**: [XeroAPI/xero-mcp-server](https://github.com/XeroAPI/xero-mcp-server) | [Glama listing](https://glama.ai/mcp/servers/XeroAPI/xero-mcp-server) (2026-03-26)

- Retrieve contacts, manage connections, update invoices, monitor quotes
- PDF invoice parsing to Xero bill creation fields
- Conversational accounting queries ("Will I have enough cash to pay vendors next week?")
- Auth: OAuth 2.0

### QuickBooks

**Source**: [laf-rge/quickbooks-mcp](https://github.com/laf-rge/quickbooks-mcp) (community, 2026-03-26)

- Query, create, edit QuickBooks Online data
- Pull P&L, Balance Sheet, Trial Balance by month/department/class
- All write operations default to draft/preview mode before committing
- Auth: OAuth 2.0

**Intuit + Anthropic Partnership** (Feb 2026): TurboTax, Credit Karma, QuickBooks, and Mailchimp will be surfaced inside Anthropic products via MCP. Rolling out spring 2026. ([Intuit investor announcement](https://investors.intuit.com/news-events/press-releases/detail/1305/intuit-and-anthropic-partner-to-bring-trusted-financial-intelligence-and-custom-ai-agents-to-consumers-and-businesses))

### FreshBooks

**Source**: [roboulos/freshbooks-mcp](https://github.com/roboulos/freshbooks-mcp) (community, 2026-03-26)

- Invoicing and time tracking automation
- Auth: OAuth 2.0

### Accountable

No public MCP server found (2026-03-26). Accountable is a German freelancer accounting app — potential gap for European freelancer use cases.

## CRM

### HubSpot (Official)

**Source**: [developers.hubspot.com/mcp](https://developers.hubspot.com/mcp) (2026-07-23)

- Setup: `hs mcp setup` (gated on Developer Platform v2025.2)
- Full read/write access to CRM objects (contacts, companies, deals, tickets) and engagements (calls, emails, meetings, notes, tasks); read-only limited to organizational context and marketing content
- Auth: OAuth 2.0 (vendor page still says OAuth 2.1 alignment is planned, stated target later 2025; not confirmed shipped, checked 2026-11-26)

### Salesforce

**Source**: [Composio Salesforce](https://composio.dev/toolkits/salesforce/framework/claude-code) (2026-03-26)

- Full CRUD: contacts, opportunities, campaigns, accounts
- Enterprise, Unlimited, and Developer editions
- Salesforce's own native [Hosted MCP Servers][sf-ga] reached General Availability 2026-04-29 (piloted spring 2025, beta Oct 2025), available to every Enterprise Edition org and above
- Auth: OAuth 2.0
- For the Agentforce platform side of this same MCP surface (the Agentforce Registry's per-tool MCP server registration and risk assessment, Security Center's separate tenant-wide MCP Risk Score, MuleSoft Agent Fabric, Claude via Amazon Bedrock inside the Salesforce trust boundary, pricing) see [salesforce-agentforce-analysis.md][sf-agentforce-analysis]

## ERP

### Oracle NetSuite (Official)

**Source**: [netsuite.com AI Connector](https://www.netsuite.com/portal/products/artificial-intelligence-ai/mcp-server.shtml) | [Oracle Developer Blog](https://blogs.oracle.com/developers/talking-to-your-erp-netsuite-meets-claude-via-mcp) | [Oracle NetSuite Help][netsuite-tools] (2026-07-23)

- MCP Standard Tools SuiteApp: 25 tools in 7 categories (checked 2026-11-26), all `ns_`-prefixed; the original 14 are `ns_createRecord`, `ns_getRecord`, `ns_getRecordTypeMetadata`, `ns_updateRecord`, `ns_getAccountingBooks`, `ns_getAccountingContexts`, `ns_getNexusIds`, `ns_getSubsidiaries`, `ns_listAllReports`, `ns_runReport`, `ns_listSavedSearches`, `ns_runSavedSearch`, `ns_runCustomSuiteQL`, `ns_getSuiteQLMetadata`; newer additions include six File Cabinet tools (`ns_attachFile`, `ns_detachFile`, `ns_getFolderByPath`, `ns_getIdFromPath`, `ns_getPathFromId`, `ns_searchFiles`), `ns_getRecordTransformMetadata`, `ns_transformRecord`, `ns_getRecordActionMetadata`, `ns_executeRecordAction` and `ns_getSessionInfo` — supersedes the deprecated MCP Sample Tools SuiteApp (discontinued for new installs Sept 2025)
- Bring-your-own-AI model (Claude, ChatGPT, or custom LLM)
- Auth: OAuth 2.0 + PKCE
- Launched August 2025 (2025-08-12)

### Microsoft Dynamics 365 finance and operations (Official)

**Source**: [Microsoft Learn][d365-mcp] (page dated 2026-08-18, read 2026-12-05)

- The "Dynamics 365 ERP MCP" server reads and writes: data tools "create, read, update, and delete data", form tools fill in and save forms, and action tools call custom API classes.
- Other agent platforms can connect once an admin adds them on the Allowed MCP Clients page; licensing has a separate column for other agent clients.
- Needs app version 10.0.47 (or 10.0.46 PQU-2, 10.0.45 PQU-7); not supported on cloud-hosted environments. The page doesn't say preview or GA. The page says the older static server with 13 tools "will be retired on October 1, 2026".

### Microsoft Dynamics 365 Business Central (Official)

**Source**: [Microsoft Learn][bc-mcp] (page dated 2026-11-11, read 2026-12-27) | [update 28.0 notes][bc-28]

- One hosted endpoint for Business Central online, `https://mcp.businesscentral.dynamics.com`; HTTP headers pick the tenant, environment, company and server configuration.
- The built-in default configuration is read-only: discovery tools over the API pages and API queries the signed-in user may use. Admins can enable create, modify, delete and API actions per configuration, or make another configuration the default.
- Auth: OAuth 2.0 authorization code flow with PKCE, with Microsoft Entra ID as the authorization server.
- Hosts named: VS Code with GitHub Copilot, Copilot Studio, and other MCP clients such as Claude, ChatGPT and MCP Inspector. VS Code and Copilot Studio use a preregistered application; other clients need their own app registration.
- Status: the update 28.0 notes list "Create agentic experiences with enhanced MCP server (now from Visual Studio Code and other MCP-compliant clients)" as general availability, though the overview still marks its Data Query Tools as preview. The overview page says "Microsoft plans to introduce charges for Business Central MCP tools", with details to come.

**SAP**: SAP's own GitHub orgs publish MCP servers for developer tooling, for example [cap-js/mcp-server](https://github.com/cap-js/mcp-server) and [SAP/mdk-mcp-server](https://github.com/SAP/mdk-mcp-server) (checked 2026-11-26); a first-party MCP server for SAP business data was not found as of 2026-03-26 (unverified).

## Manufacturing and industrial (PLM, MES, CMMS, PLC)

Vendor-documented MCP servers for factory, engineering and construction software, read at each vendor's own page on 2026-12-05
(Infor, Autodesk, WinCC OA and AVEVA read 2026-12-07; MathWorks and Ansys read 2026-12-09; the engineering, simulation and
SAP rows at the end of the table read 2026-12-13; the BIM and infrastructure rows 2026-12-27).
Read or write is stated only as the page documents it. Wiring an agent into plant systems puts it
next to physical equipment, so start from the read-only setting where one exists. Government guidance and the
IEC 62443 ideas behind that advice are in [industrial and OT security standards](../../sdlc-lcm/industrial-ot-security-standards-landscape.md).

| Vendor and product | Layer | What the server lets an agent do | Source |
|---|---|---|---|
| PTC Windchill (AI Assistant plugin) | PLM | Six tools that answer, search and summarise documents and help content; the page lists no tool that changes data, and which tools appear depends on configuration and licence | [PTC help][windchill-mcp] |
| Tulip | Frontline operations (MES-like apps) | Tool groups `read-only`, `write` and `admin`, plus groups by resource (tables, machines, apps, stations and others); "By default, for safety, the server enables only `read-only` and `table` tools". Apache-2.0 repo | [setup][tulip-mcp-docs] · [repo][tulip-mcp] |
| Limble | CMMS | Limble calls it its "Official MCP Server"; the setup guide (2026-09-15) lists no tools or permissions, and the client lists them at run time | [setup guide][limble-mcp] |
| CODESYS Development System | PLC programming (IDE) | Read, write and edit Structured Text, browse and save projects, manage libraries, check compile errors, log in, start and stop applications, read and write online values; graphical-language objects "can be read, but not created or modified" | [CODESYS help][codesys-mcp] |
| B&R (ABB) | Automation knowledge | Gives an assistant "B&R automation knowledge and community data" (2026-06-24); the post describes no control of Automation Studio projects | [B&R community news][br-mcp] |
| Infor (Claude connector) | ERP for industrial sectors | "The connector goes beyond read-only": Claude recommends a next step, such as a purchase order or a stock move, and "executes it once the user gives the go-ahead"; access follows role-based permissions. The page states no release status | [Infor][infor-mcp] |
| Autodesk Fusion | CAD/CAM and manufacturing data | Two servers. The local Fusion MCP Server lets an agent "drive modeling, execute commands, and inspect the active document" with Fusion running and no sign-in; the cloud Fusion Data MCP Server covers "Querying and managing" hubs, projects, folders and items after an Autodesk sign-in. Tools are discovered at connection, and the page does not split read from write. Autodesk's MCP index groups its servers by status (read 2026-12-13): General Availability for Fusion (local), Fusion Data, Flow Studio and Product Help (all remote); Public Beta for Fusion Compute (remote), Alias 2027.1 or later, Inventor 2027.2 or later and VRED 2027.2 or later (all local); Tech Preview (Public Beta) for AutoCAD and Civil 3D, and Revit 2027.2 or later (both local). 3ds Max, Maya and Hydraulic Modeling appear in the navigation with no status on that page. The Inventor page documents parameter and property reads plus edits, component placement, iLogic runs and export, one AI client at a time | [Autodesk help][fusion-mcp] · [index][adsk-mcp-index] · [Inventor][adsk-inventor-mcp] |
| WinCC OA (SIMATIC) | SCADA | Repository in the "SIMATIC WinCC OA" GitHub organisation (LICENSE file: MIT, copyright ETM professional control GmbH; the README's License section says ISC). The README warns it "can modify your WinCC OA system configuration and runtime data" (for example `dp_set`, `alarm_set`, `archive_delete`); the `TOOLS` setting limits it to read tools, and its HTTP transport is unencrypted by default | [repo][winccoa-mcp] |
| AVEVA | Industrial data (CONNECT, Historian, PI) | Announced only: the AVEVA World release of 2026-05-20 says "Looking ahead, AVEVA will bring Model Context Protocol (MCP) integrations", with no date or status | [AVEVA release][aveva-mcp] |
| MathWorks MATLAB MCP Server | Engineering computation and simulation | Five tools (list installed toolboxes, static code analysis, run a code string, run a script, run a test file) and two resources (coding and live-script guidelines); needs MATLAB R2021a or later, and from R2023a it can attach to a running session instead of starting one. Running code is not limited to read-only. MathWorks recommends its Agentic Toolkit Installer for Claude Code, GitHub Copilot CLI and Codex. LICENSE.md is a BSD-style MathWorks licence limited to use with MathWorks products, and the README says a server "must not be shared by multiple users" (1,940 stars, v0.16.2 on 2026-11-26, `gh api` 2026-12-09) | [README][matlab-mcp] |
| Ansys (PyAnsys MCP servers) | Simulation (CFD, structural, electronics) | One server per product: the Ansys GitHub organisation has MCP server repositories for Fluent, Mechanical, AEDT, Lumerical, MAPDL, CFX and Geometry, each Apache-2.0 and each naming the shared base [`ansys-common-mcp`][ansys-common-mcp] in its `pyproject.toml` (repository search and `gh api`, 2026-12-09). PyFluent MCP, the most-starred (103 stars), has 20 tools to connect to or launch a Fluent session, explore the settings tree, run or pre-check Python "behind an AST sandbox", and report on setup, mesh and results; per its README, Fluent changes go "only through validated MCP tools". Needs a licensed Fluent installation | [PyFluent MCP README][pyfluent-mcp] |
| dSPACE MCP Hub | Automotive test and virtual validation | The README of the dSPACE MCP Hub repository (16 stars, no LICENSE file and no licence set on GitHub, `gh api` 2026-12-13) references seven product repositories in the `dspace-group` organisation: ControlDesk, VEOS, ConfigurationDesk and Bus Manager (one repository), SystemDesk, ModelDesk, AURELION Manager and Test Automation SDK. dSPACE's page names eight servers, so eight servers in seven repositories. Those repositories are Apache-2.0 (1 to 6 stars each, pushed 2026-11-10 to 2026-12-11). Each server runs locally over `stdio` on the Windows machine with the licensed dSPACE product. dSPACE's page says actions are reviewed and approved before execution and that MCP support is "continuously being expanded"; it gives no GA or preview label | [dSPACE page][dspace-mcp] · [Hub repo][dspace-hub] |
| Vector CANoe MCP Server | Automotive network test | Vector says it is "available now in CANoe 20 SP 2" and is used by CANoe's AI agents (discovery, project, simulation, coding, analysis) with a separate CANoe Documentation MCP Server. The page lists no tools and does not state read or write, hosting or licence terms (read 2026-12-13) | [Vector][vector-canoe-mcp] |
| PTC Codebeamer AI MCP Server | ALM and requirements | Blog of 2026-12-09: "Available as part of the Codebeamer AI offering"; the first capability is deliberately read-only, retrieving items and navigating traceability within existing user permissions. The blog carries no preview label, but PTC's release of 2026-12-01 says Codebeamer "previews" the server, so the status wording differs between the two PTC pages | [PTC blog][codebeamer-mcp] · [PTC NEXT release][ptc-next-release] |
| PTC Onshape FeatureScript MCP Server | CAD (code-driven custom features) | PTC's release of 2026-08-13 says it is "available through its Onshape Labs initiative" and lets coding LLMs such as Claude, ChatGPT and Gemini build, test and debug FeatureScript custom CAD features; access is through the Onshape App Store. It covers FeatureScript only, not Onshape in general, and the release gives no other status label and does not state read or write | [PTC release][onshape-fs-mcp] |
| Siemens Simcenter STAR-CCM+ 2612 | CFD simulation | The 2612 release post (2026-12-02) says users can connect AI agents "through native MCP servers"; agents analyse and summarise the setup and edit the simulation from natural-language instructions. No tools, status label or hosting are given | [Siemens blog][starccm-mcp] |
| Siemens Teamcenter Product Cost Management 2612 | Cost estimation | Post of 2026-11-23 describes "a new MCP server", model-agnostic, with tools to search parts, regions and machines, create parts and BOMs, edit manufacturing-step data, add machines and labour, and retrieve summaries (read and write). The FAQ says a role and permission system is in place. No status label | [Siemens blog][tcpcm-mcp] |
| PTC Arena MCP | PLM and quality (cloud) | Announced only: PTC's NEXT Barcelona release of 2026-12-01 says "Arena MCP" connects Arena data to AI tools including Microsoft Copilot, ChatGPT, Claude and Gemini through read-only access governed by existing user permissions. The release gives no availability date or status, and no separate Arena MCP documentation was found (read 2026-12-13) | [PTC NEXT release][ptc-next-release] |
| Siemens Designcenter MCP | CAD (NX and Solid Edge family) | The Designcenter 2612 post (2026-12-03) says "Designcenter MCP" connects large language models with Designcenter so engineers can create and interrogate designs in natural language, turn reference images into parametric 3D models and automate engineering tasks. No status label, tools list or read and write split (read 2026-12-13). The NX product page shows Claude only in a screenshot's image text and names neither Claude Code nor Anthropic (read 2026-12-13). Siemens' press release of 2026-12-09 says an open MCP architecture lets "supported AI applications and agents" connect through the Designcenter MCP server, alongside domain-scoped engineering agents, and names no client (read 2026-12-14); a Siemens post of 2026-11-24 says MCP connects "the LLM (large language model) of your choice" (read 2026-12-14). Neither page names Claude Code in its text; we did not search the whole Siemens site. A practitioner's LinkedIn post says Siemens' release video shows Claude Code driving NX; we did not find the video, so that is unverified | [Siemens blog][designcenter-mcp] · [NX product page][designcenter-product] · [press release][designcenter-news] · [Designcenter overview post][designcenter-overview] |
| SimScale | Cloud simulation | Official MCP page lists tools in six areas: projects and data, CAD import and prep, setup (CFD, FEA, thermal, EM), meshing, running and monitoring cloud runs, and results and reports. Access statements conflict on that page: the hero says "Talk to us about enterprise access", the FAQ says the server is "available on every plan, like the API". No status label (read 2026-12-13) | [SimScale][simscale-mcp] |
| COMSOL Multiphysics (upcoming) | Multiphysics simulation | Announced only: a blog of 2026-12-02 says the COMSOL MCP Server arrives with the upcoming v2027 release, letting MCP-compatible agents create and modify models, assign materials, define physics and run studies. Not confirmed shipped (read 2026-12-13) | [COMSOL blog][comsol-mcp] |
| Bentley (MicroStation, STAAD, SACS, ProjectWise and others) | Infrastructure engineering and design | The MCP servers page lists servers for STAAD.Pro and STAAD Foundation Advanced, MicroStation, SACS, iTwin IoT, AssetWise ALIM, ProjectWise, PLS-CADD, TOWER and PLS-POLE; most are on request, and only PLS-CADD's is stated read-only. MicroStation's and SACS's are previews; MicroStation's needs MicroStation 2026.2 or later with read, write and create access through the Python API; its FAQ warns that a key-in run over MCP may reach the file system although the Python environment blocks files and internet. A blog of 2026-11-18 says Bentley had planned to ship it with MicroStation 2027 (read 2026-12-27) | [Bentley MCP][bentley-mcp] · [MicroStation blog][bentley-ms-blog] |
| Graphisoft Archicad 30 | BIM authoring | Public MCP server for local desktop AI tools (Claude Desktop, Cursor and others), in the Collaborate and Max plans; the [AI solutions page][archicad-ai] labels it beta. Ten tool groups cover querying, data extraction, inspection, batch property edits, teamwork, keynotes, model health and running menu commands; none lists creating walls or other elements. Every model change needs the user's approval and is one undoable step. Its reach ends at the Archicad API, and processing waits while any modal dialog is open (read 2026-12-27) | [Public MCP][archicad-mcp] · [tools][archicad-mcp-tools] · [limits][archicad-mcp-limits] |
| Allplan 2027 | BIM for engineering and construction | The AI Center page lists one MCP server, Workflow Builder, which gives AI agents "governed access to Allplan tools and projects"; it gives no tool list and no read or write split. A separate entry, Feature Builder, covers writing PythonParts with an AI coding tool (read 2026-12-27) | [Allplan AI Center][allplan-ai] |
| Vectorworks 2027 Update 2 | BIM and design | Public beta for subscription customers, on request. The local server gives an AI application read access to project data plus object creation, object edits and command execution. Release post dated 2026-11-24; supported clients and approval model not stated (read 2026-12-27) | [Vectorworks 2027 Update 2][vectorworks-mcp] |
| SAP MCP Gateway (Integration Suite) | Generic gateway, not an engineering tool | SAP's tutorial calls it the "enterprise control plane for MCP": it governs authentication, authorisation and rate limits for MCP servers built from SAP and non-SAP APIs, integration flows and data sources. The tutorial's example server exposes a write ("Create incident") beside two reads. Productive use needs the Premium or Enhanced edition of SAP Integration Suite; the tutorial gives no GA or beta label (read 2026-12-13) | [SAP tutorial][sap-mcp-gateway] |

**Not confirmed (checked 2026-12-13):** no standalone Siemens Calibre MCP server (Siemens' Fuse EDA agent release of 2026-03-16 mentions MCP-connected tools and Calibre integration but does not say a Calibre server ships) and no MCP mention for Synopsys AgentEngineer (press release of 2026-09-28). Dassault Systèmes and Cadence: no first-party server found by web search and on Dassault's R2026x page and Cadence's AI agents page; absence is not proven.

**CAD, CAE and BIM in depth:** this table covers vendor MCP servers as agent integrations. agentic-cax-gauge, a CAx verification project in this estate, keeps the domain depth: the [CAD vendors' AI features][cax-vendor-ai], [CAD MCP servers][cax-cad-mcp] including community ones, the [BIM landscape][cax-bim] and the [CAE outlook][cax-cae] with solver MCP servers.

## Infrastructure operations (monitoring, infrastructure as code, hosting)

MCP servers for running infrastructure: monitoring, infrastructure as code (IaC), and hosting or
hypervisors. Each was read at the vendor's own page or repository on 2026-12-08. A server counts as the
vendor's own only where the vendor's docs carry it or the repository sits in the vendor's GitHub
organisation; the row says which. Star counts are from the GitHub API. Several of these servers
can change live systems; as with the factory servers above, start from the read-only setting where one exists.

| Vendor and product | Track | Server | Write controls | Source |
|---|---|---|---|---|
| Netdata | Monitoring | Built into the Netdata Agent and Netdata Cloud | Tools and write behaviour: [CC-netdata-mcp-analysis.md][netdata-analysis] | [Netdata docs][netdata-mcp] |
| Grafana | Monitoring | Repository in the Grafana organisation, Apache-2.0, 3,741 stars (read 2026-12-08); runs over stdio, SSE or streamable HTTP | `--disable-write` removes every write tool; admin tools are off by default | [repo][grafana-mcp] |
| Datadog | Monitoring | Hosted remote server in Datadog's docs, which say it "is under significant development". Datadog's `datadog-labs/mcp-server` repository, MIT, 50 stars (read 2026-12-08), describes itself as the "Official Datadog MCP Server" but holds setup docs and examples, not server source | Calls act as the user or a service account; write tools need write permissions such as `monitors_write`, and admins can turn write tools off for the organisation | [Datadog docs][datadog-mcp] |
| Prometheus | Monitoring | Repository in the Prometheus organisation, Apache-2.0, 154 stars (read 2026-12-08); its README does not call it an official project server and points its container images at a maintainer's `ghcr.io/tjhop` namespace. Query, metadata and series tools over stdio or streamable HTTP | TSDB admin tools stay off unless `--dangerous.enable-tsdb-admin-tools` is set | [repo][prometheus-mcp] |
| HashiCorp Terraform | IaC | Repository in the HashiCorp organisation, MPL-2.0, 1,564 stars (read 2026-12-08), documented on HashiCorp's developer site; registry lookups plus HCP Terraform and Terraform Enterprise workspaces, over stdio or streamable HTTP | `ENABLE_TF_OPERATIONS` (default off) enables the "tools that require explicit approval"; in the source (read 2026-12-08) these are project, team and workspace deletion, force-unlock and `action_run`, and `create_run` falls back to a safe variant without it. Other tools, such as workspace create and update or variable deletion, are not gated. The README warns "Do not use the MCP server with untrusted MCP clients or LLMs" | [docs][terraform-mcp-docs] · [repo][terraform-mcp] |
| Pulumi | IaC | Pulumi hosts the server at `https://mcp.ai.pulumi.com/mcp`; registry, stack and policy tools; no source repository found in the Pulumi GitHub organisation | `neo-bridge` acts: it starts a Neo task in Pulumi Cloud and can approve or reject the task's requests. `deploy-to-aws` only returns instructions the agent follows to write Pulumi code | [Pulumi docs][pulumi-mcp] · [tools][pulumi-mcp-tools] |
| Red Hat Ansible Automation Platform | IaC and automation | Red Hat's docs say that "As of the June 3, 2026 release, the MCP server for Red Hat Ansible Automation Platform is generally available and fully supported in Ansible Automation Platform 2.6 and later versions" (read 2026-12-08). Repository in the Ansible organisation, Apache-2.0, 36 stars (read 2026-12-08): an HTTP service that turns the platform's APIs into tools, authenticated with a platform token. That Red Hat's image is built from this repository is not confirmed | `ALLOW_WRITE_OPERATIONS` (default false in Red Hat's configuration reference) enables POST, PUT, PATCH and DELETE operations | [Red Hat docs][aap-mcp-docs] · [configuration][aap-mcp-config] · [repo][aap-mcp] |
| Microsoft Azure (Bicep) | IaC | No Bicep-only server. The Azure MCP Server (`microsoft/mcp`, MIT, 3,922 stars; its server README: "Azure MCP Server 2.0 is now generally available" (read 2026-12-08)) offers `bicepschema`, which looks up Bicep resource schemas. The older `Azure/azure-mcp` repository is archived | A read-only start option blocks write operations; it is off by default | [repo][azure-mcp] · [overview][azure-mcp-docs] · [tools][azure-mcp-tools] |
| OVHcloud | Hosting | Remote server over streamable HTTP with OAuth2, with EU, Canada and US endpoints; the OVHcloud Labs page says it "is generally available since May 1st, 2026" (read 2026-12-08). No source repository linked | The page does not say which tools write | [OVHcloud Labs][ovh-mcp] |
| Hetzner | Hosting | Not found in the `hetznercloud` or `hetzner` GitHub organisations, Hetzner's [docs index][hetzner-docs-index], the [Cloud changelog][hetzner-changelog] or the hetzner.com news and page sitemaps (read 2026-12-08); the docs' own search and the community tutorials site were not readable. The largest Hetzner-only community server, `dkruyt/mcp-hetzner`, MIT, 158 stars (read 2026-12-08), was last pushed on 2025-04-10 | Community server; write tools not checked | [community repo][hetzner-community] |
| Proxmox VE | Hypervisor | Not found in the `proxmox` GitHub organisation, the [git server][proxmox-git] project list, the [roadmap][proxmox-roadmap], Proxmox's press releases (latest 2026-12-02) or the forum's [`mcp` tag][proxmox-forum-mcp], which lists only community projects (read 2026-12-08); forum full-text search and the blog were not checked. The largest community server, `im-xiangda-li/ProxmoxMCP-Plus`, MIT, 686 stars (read 2026-12-08), last pushed 2026-12-08, controls VMs, containers, backups and snapshots | Community server; write tools not checked | [community repo][proxmox-community] |
| VMware by Broadcom (vSphere, VCF) | Hypervisor and private cloud | No vSphere or VCF server found in the `vmware`, `vmware-tanzu`, `vmware-samples` or `broadcom` GitHub organisations (read 2026-12-08). Broadcom's [VCF 9.1 post][vcf91-blog] says VCF Operations has APIs to integrate with Model Context Protocol (MCP) frameworks, which is not a server. A later Broadcom post ([2026-11-23][vcf-fling-blog]) describes an Agentic AI Hub, "Available as a free-to-download Agentic AI Hub Fling on the Broadcom Support Portal", whose agents reach VCF components through NSX, VCF Operations for Networks, Log Insight, Python Sandbox and Script Assistant MCP servers; it asks users to "try these workflows in lab and non-production environments" and states no licence (read 2026-12-08; the portal page was not read). The largest vSphere community server found, `vmware-skills/VMware-AIops`, MIT, 92 stars (read 2026-12-08), last pushed 2026-11-19, says it is not an official VMware or Broadcom product | Community server with VM lifecycle, guest operations and file transfer tools; its Claude Desktop extension offers read-only tools until that setting is changed | [community repo][vmware-community] |

**HashiCorp incident, December 2026.** HashiCorp's security bulletin [HCSEC-2026-64][hcsec-2026-64]
(published 2026-12-07, updated 2026-12-09, read 2026-12-11) doesn't mention MCP, AI or agents.
The bulletin was updated again on 2026-12-15 and 2026-12-17 (read 2026-12-22). The 12-15 update says HCP
Terraform was fully restored, with auto-apply turned off on all runs and workspaces for customers to
re-enable themselves. The 12-17 update says the investigation found no evidence that customer data was
accessed through a compromise of the platform or its cryptographic systems, and that the flagged customer
API tokens were used only within their existing permissions. The points below, written from the
12-09 version, are our reading of what it means for agents that use the Terraform server above:

- **Suspended service (superseded: the 12-15 update says HCP Terraform is restored).** HashiCorp reported unauthorized access within HCP Terraform and suspended
  HCP Terraform services. The server's HCP Terraform workspace tools rely on that service, so they may
  be unavailable until it resumes; the bulletin doesn't say whether the suspension covers the API they
  call. It says self-managed and on-premises products, Terraform included, are not affected. It doesn't
  name Terraform Enterprise, the self-managed edition the server also targets.
- **Release verification.** The bulletin lists the product releases it has verified as authentic
  (Vault, Terraform, Packer, Boundary, Consul and Nomad), plus HashiCorp-maintained Terraform providers
  and Vault plugins. It puts third-party, community and partner providers out of scope. The MCP server
  is not on the list; the bulletin neither clears nor flags it.
- **Upgrades.** HashiCorp advises pinning dependency lock files and, for now, not upgrading Terraform,
  providers or other HashiCorp software automatically. We read that as covering agent or CI workflows
  that run `terraform init -upgrade` or similar unattended.

Hetzner and OVHcloud also sell model inference; that side is covered in
[CC-model-provider-configuration.md][model-providers].

## Productivity / Google Workspace

### Google Workspace MCP (Community, Most Complete)

**Source**: [taylorwilsdon/google_workspace_mcp](https://github.com/taylorwilsdon/google_workspace_mcp) (2026-07-23)

- 12 services: Gmail, Drive, Calendar, Docs, Sheets, Slides, Forms, Chat, Apps Script, Tasks, Contacts, Search
- Remote OAuth 2.1 multi-user support
- 1-click Claude installation
- Can be hosted centrally for an organization

### Google Workspace MCP (Commercial)

**Source**: [workspacemcp.com](https://workspacemcp.com) (2026-07-23)

- 12 services, 100+ tools, full CLI for Claude Code/Codex
- Install via `uvx workspace-mcp`; Claude Desktop uses a `.mcpb` bundle (Anthropic renamed the Desktop Extensions format from `.dxt` to `.mcpb`)

**Note**: These are distinct from the built-in Google connectors in claude.ai (which are read-only). These MCP servers provide **read-write** access.

## Legal / Intellectual Property

### USPTO Patent MCP Server

**Source**: [riemannzeta/patent_mcp_server](https://github.com/riemannzeta/patent_mcp_server) | [PyPI](https://pypi.org/project/patent-mcp-server/) (v1.8.3, released 2026-10-30; checked 2026-11-26)

- 65 tools in total: 42 registered by default, plus 23 legacy tools for shut-down APIs that stay hidden unless `ENABLE_LEGACY_TOOLS=true` (checked 2026-11-26); the README's source count is inconsistent, so none is given here
- Patent Public Search, Prosecution History, PTAB Proceedings, Office Actions (Office Action/Enriched Citation APIs decommissioned early 2026)
- Patent Litigation (74,000+ district court cases, now bulk-download only — the live API was never on the Open Data Portal), Citation Analysis, Patent Family Data (PatentsView API shut down 2026-03-20)
- Auth: `USPTO_API_KEY` env var; the TSDR tools need a separate `TSDR_API_KEY`

### Patent Connector (patent.dev)

**Source**: [patent.dev](https://patent.dev/patent-connector-mcp-server-for-ai-powered-patent-research/) (open beta, 2026-03-26)

- Claude Desktop and ChatGPT Desktop integration
- USPTO and EPO patent databases
- Natural language patent search

## Universal Hubs

### Composio (about 1,900 toolkits)

**Source**: [composio.dev](https://composio.dev) | [composio.dev/toolkits][composio-toolkits] (2026-07-23)

- **Rube** universal MCP server: about 1,900 toolkits/integrations (checked 2026-11-26; site copy: "2,000+ more apps") including Salesforce, Slack, Notion, QuickBooks, Xero, Google Workspace, Microsoft (Outlook, Teams), GitHub, Figma
- Just-in-time tool loading (keeps LLM context window clean)
- Pre-built workflow skills for 78 SaaS apps

```bash
claude mcp add --transport http composio "<YOUR_MCP_URL>" --headers "X-API-Key:YOUR_COMPOSIO_KEY"
```

### Coupler.io

**Source**: [coupler.io/mcp](https://www.coupler.io/mcp/quickbooks) (2026-03-26)

- Hub integrating QuickBooks, Xero, Stripe, Salesforce, HubSpot, Google Sheets, Microsoft Excel
- Conversational financial analysis across multiple data sources

## Adoption Decision

| Need | Best Option | Why |
|------|-------------|-----|
| Payments/billing | Stripe official MCP | First-party, hosted, zero-setup |
| Accounting (global) | Xero official MCP | First-party XeroAPI, full CRUD |
| Accounting (US) | QuickBooks community MCP | Draft-mode writes, P&L/BS reports |
| CRM | HubSpot official (read/write) or Composio Salesforce (CRUD) | Depends on vendor |
| ERP | NetSuite, Dynamics 365 finance and operations or Business Central, all official | Each documents its own MCP server with record reads and writes; Business Central starts read-only |
| Infrastructure operations | The vendor's own server, with writes off where the server has that setting (see [Infrastructure operations](#infrastructure-operations-monitoring-infrastructure-as-code-hosting)) | Monitoring and IaC vendors ship servers; for Hetzner, Proxmox and VMware vSphere only community servers were found |
| Factory software | The vendor's own server, read-only first (see [Manufacturing and industrial](#manufacturing-and-industrial-plm-mes-cmms-plc)) | Coverage is patchy; several servers only answer questions about documents |
| Multi-app | Composio Rube | about 1,900 toolkits, single setup |
| Legal/IP | USPTO patent_mcp_server | 65 tools (42 registered by default) |

## Cross-References

- [CC-connectors-overview.md](CC-connectors-overview.md) — Built-in connectors (Google, M365, GitHub, Slack)
- [CC-office-document-skills.md](CC-office-document-skills.md) — Document generation skills that consume data from these APIs
- [CC-office-worker-workflows.md](../../cc-community/CC-office-worker-workflows.md) — End-to-end workflows combining APIs + document skills

## Sources

| Source | Content |
|---|---|
| [Stripe MCP][stripe] | Official Stripe MCP server |
| [Xero MCP][xero] | Official Xero API MCP server |
| [QuickBooks MCP][qb] | Community QuickBooks integration |
| [HubSpot MCP][hubspot] | Official HubSpot developer MCP |
| [Composio][composio] / [toolkits][composio-toolkits] | Universal hub, about 1,900 toolkits (checked 2026-11-26) |
| [NetSuite MCP][netsuite] / [tools list][netsuite-tools] | Official Oracle NetSuite MCP |
| [USPTO patent MCP][patent] | Patent search, 65 tools (42 registered by default) |
| [Salesforce Hosted MCP GA][sf-ga] | Salesforce's own hosted MCP server, GA April 2026 |
| [Dynamics 365 ERP MCP][d365-mcp] | Tools, client allowlist, prerequisites, retirement of the static server (read 2026-12-05) |
| [Business Central MCP server][bc-mcp] / [update 28.0][bc-28] | Endpoint, read-only default, auth, hosts, general availability in 28.0, planned charges (read 2026-12-27) |
| [Windchill][windchill-mcp] · [Tulip][tulip-mcp-docs] · [Limble][limble-mcp] · [CODESYS][codesys-mcp] · [B&R][br-mcp] · [Infor][infor-mcp] · [Autodesk Fusion][fusion-mcp] · [WinCC OA][winccoa-mcp] · [AVEVA][aveva-mcp] · [MATLAB][matlab-mcp] · [Ansys common][ansys-common-mcp] · [PyFluent MCP][pyfluent-mcp] | Manufacturing MCP servers: tools and read or write as documented (read 2026-12-05; Infor, Autodesk, WinCC OA and AVEVA 2026-12-07; MathWorks and Ansys READMEs, LICENSE files and `gh api` 2026-12-09) |
| [Bentley MCP][bentley-mcp] · [MicroStation blog][bentley-ms-blog] · [Archicad MCP][archicad-mcp] · [Archicad tools][archicad-mcp-tools] · [Archicad limits][archicad-mcp-limits] · [Archicad AI solutions][archicad-ai] · [Allplan AI Center][allplan-ai] · [Vectorworks][vectorworks-mcp] | BIM and infrastructure MCP servers: servers, status, access, limits (read 2026-12-27) |
| agentic-cax-gauge reference docs: [vendor AI][cax-vendor-ai] · [CAD MCP][cax-cad-mcp] · [BIM][cax-bim] · [CAE][cax-cae] | Estate CAx verification project; CAD, CAE and BIM depth lives there, linked not copied (read 2026-12-27) |
| [dSPACE][dspace-mcp] · [Hub][dspace-hub] · [Vector CANoe][vector-canoe-mcp] · [Codebeamer][codebeamer-mcp] · [Onshape FeatureScript][onshape-fs-mcp] · [STAR-CCM+][starccm-mcp] · [Teamcenter PCM][tcpcm-mcp] · [PTC NEXT release][ptc-next-release] · [Designcenter][designcenter-mcp] · [NX product page][designcenter-product] · [Designcenter press release][designcenter-news] · [Designcenter overview post][designcenter-overview] · [SimScale][simscale-mcp] · [COMSOL][comsol-mcp] · [SAP gateway][sap-mcp-gateway] · [Autodesk index][adsk-mcp-index] · [Autodesk Inventor][adsk-inventor-mcp] | Engineering, simulation and gateway MCP servers: status wording and read or write as each vendor page states (read 2026-12-13); dSPACE repositories `gh api` 2026-12-13 |

[stripe]: https://mcp.stripe.com
[xero]: https://github.com/XeroAPI/xero-mcp-server
[qb]: https://github.com/laf-rge/quickbooks-mcp
[hubspot]: https://developers.hubspot.com/mcp
[composio]: https://composio.dev
[composio-toolkits]: https://composio.dev/toolkits
[netsuite]: https://www.netsuite.com/portal/products/artificial-intelligence-ai/mcp-server.shtml
[netsuite-tools]: https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0902023508.html
[patent]: https://github.com/riemannzeta/patent_mcp_server
[sf-ga]: https://developer.salesforce.com/blogs/2026/04/salesforce-hosted-mcp-servers-are-now-generally-available
[sf-agentforce-analysis]: ../../non-cc/agents/salesforce-agentforce-analysis.md
[d365-mcp]: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/copilot-mcp
[bc-mcp]: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/ai/mcp-overview
[bc-28]: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/whatsnew/whatsnew-update-28-0
[windchill-mcp]: https://support.ptc.com/help/windchill/ai_plugin/en/Windchill_Help_Center/document_vault/WCAIAssistAIPluginMCPServer.html
[tulip-mcp-docs]: https://support.tulip.co/docs/set-up-the-tulip-mcp
[tulip-mcp]: https://github.com/tulip/tulip-mcp
[limble-mcp]: https://help.limblecmms.com/en/articles/12902567-limble-mcp-user-setup-guide
[codesys-mcp]: https://content.helpme-codesys.com/en/CODESYS%20Development%20System%20MCP%20Server/_idemcp_start_page.html
[br-mcp]: https://community.br-automation.com/t/news-official-b-r-mcp-sever-was-released/11707
[infor-mcp]: https://www.infor.com/platform/enterprise-ai/claude-connector
[fusion-mcp]: https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm
[winccoa-mcp]: https://github.com/winccoa/winccoa-ae-js-mcpserver
[aveva-mcp]: https://www.aveva.com/en/about/news/press-releases/2026/aveva-announces-new-capabilities-to-embed-ai-across-industrial-organizations-and-data-infrastructure-at-aveva-world-2026/
[matlab-mcp]: https://github.com/matlab/matlab-mcp-server
[ansys-common-mcp]: https://github.com/ansys/pyansys-common-mcp
[pyfluent-mcp]: https://github.com/ansys/pyfluent-mcp
[adsk-mcp-index]: https://help.autodesk.com/view/ADSKMCP/ENU/
[adsk-inventor-mcp]: https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-InventorMcp/files/ADSKMCP_InventorMcp_autodesk_inventor_mcp_html.html
[dspace-mcp]: https://www.dspace.com/en/inc/home/applicationfields/comp/artificial_intelligence/mcp-hub.cfm
[dspace-hub]: https://github.com/dspace-group/dSPACE-MCP-Hub
[vector-canoe-mcp]: https://www.vector.com/en/product/canoe/canoe-ai-features/
[codebeamer-mcp]: https://www.ptc.com/en/blogs/alm/codebeamer-ai-mcp-server
[onshape-fs-mcp]: https://www.ptc.com/en/news/2026/onshape-launches-featurescript-mcp-server
[starccm-mcp]: https://blogs.sw.siemens.com/simcenter/whats-new-simcenter-star-ccm-2612/
[tcpcm-mcp]: https://blogs.sw.siemens.com/teamcenter/whats-new-teamcenter-product-cost-management-2612/
[simscale-mcp]: https://www.simscale.com/technology/mcp/
[comsol-mcp]: https://www.comsol.com/blogs?p=513081
[bentley-mcp]: https://www.bentley.com/en/infrastructure-ai/mcp-servers/
[bentley-ms-blog]: https://www.bentley.com/en/blog/microstation-mcp-ai/
[archicad-mcp]: https://help.graphisoft.com/AC/30/INT/Topics/001_GettingHelp/AI_Assistant/public_mcp_connection.html
[archicad-mcp-tools]: https://help.graphisoft.com/AC/30/INT/Topics/001_GettingHelp/AI_Assistant/SupportedMCPTools.html
[archicad-mcp-limits]: https://help.graphisoft.com/AC/30/INT/Topics/001_GettingHelp/AI_Assistant/LimitationsMCP.html
[archicad-ai]: https://www.graphisoft.com/en-us/plans-and-products/ai-solutions/
[allplan-ai]: https://help.allplan.com/Allplan/2027-0/1033/AICenter/500.htm
[vectorworks-mcp]: https://www.vectorworks.net/en-US/newsroom/2027-update-2
[cax-vendor-ai]: https://github.com/qte77/agentic-cax-gauge/blob/main/docs/reference/vendor-ai.md
[cax-cad-mcp]: https://github.com/qte77/agentic-cax-gauge/blob/main/docs/reference/landscape.md#35-cad-mcp-servers
[cax-bim]: https://github.com/qte77/agentic-cax-gauge/blob/main/docs/reference/landscape-bim.md
[cax-cae]: https://github.com/qte77/agentic-cax-gauge/blob/main/docs/reference/cae.md
[sap-mcp-gateway]: https://developers.sap.com/tutorials/btp-integration-suite-mcp-gateway/
[ptc-next-release]: https://www.ptc.com/en/news/2026/ptc-redefines-plm-with-embedded-ai-across-product-development-and-product-intelligence-at-ptc-next
[designcenter-mcp]: https://blogs.sw.siemens.com/designcenter/designcenter-2612-release-design-without-limits/
[designcenter-product]: https://www.siemens.com/en-us/products/designcenter/nx-cad-software/latest-version/
[designcenter-news]: https://news.siemens.com/en-us/siemens-designcenter-2026-updates/
[designcenter-overview]: https://blogs.sw.siemens.com/designcenter/designcenter-ai-powered-engineering-software-built-for-everyone/
[netdata-analysis]: ../../cc-community/CC-netdata-mcp-analysis.md
[netdata-mcp]: https://learn.netdata.cloud/docs/netdata-ai/mcp
[grafana-mcp]: https://github.com/grafana/mcp-grafana
[datadog-mcp]: https://docs.datadoghq.com/mcp_server/
[prometheus-mcp]: https://github.com/prometheus/prometheus-mcp
[terraform-mcp-docs]: https://developer.hashicorp.com/terraform/docs/tools/mcp-server
[terraform-mcp]: https://github.com/hashicorp/terraform-mcp-server
[hcsec-2026-64]: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-17-2026/78844
[pulumi-mcp]: https://www.pulumi.com/docs/ai/guides/set-up-mcp-server/
[pulumi-mcp-tools]: https://www.pulumi.com/docs/ai/reference/mcp-server-tools/
[aap-mcp]: https://github.com/ansible/aap-mcp-server
[aap-mcp-docs]: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/extend-con_about_ansible_mcp_server
[aap-mcp-config]: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.6/extend-standalone_mcp_server_configuration_reference
[azure-mcp]: https://github.com/microsoft/mcp
[azure-mcp-docs]: https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/overview
[azure-mcp-tools]: https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/tools/
[ovh-mcp]: https://labs.ovhcloud.com/en/mcp-server/
[hetzner-community]: https://github.com/dkruyt/mcp-hetzner
[proxmox-community]: https://github.com/im-xiangda-li/ProxmoxMCP-Plus
[hetzner-docs-index]: https://docs.hetzner.com/llms.txt
[hetzner-changelog]: https://docs.hetzner.cloud/changelog
[proxmox-git]: https://git.proxmox.com/
[proxmox-roadmap]: https://pve.proxmox.com/wiki/Roadmap
[proxmox-forum-mcp]: https://forum.proxmox.com/tags/mcp/
[vcf91-blog]: https://blogs.vmware.com/cloud-foundation/2026/05/05/scale-simplify-and-secure-your-private-cloud-operations-with-vcf-9-1/
[vcf-fling-blog]: https://blogs.vmware.com/cloud-foundation/?p=36529
[vmware-community]: https://github.com/vmware-skills/VMware-AIops
[model-providers]: ../configuration/CC-model-provider-configuration.md
