---
title: Microsoft 365 Copilot Agents Analysis — Cowork, Copilot Code, Managed Runtime, Declarative Agents
purpose: First-party read of the agent surfaces in Microsoft 365 Copilot (Cowork, the new Copilot, Managed Runtime, declarative agents, Researcher and Analyst) and the paths for building on them.
created: 2026-12-03
updated: 2026-12-23
status: assess
---

## What It Is

The agent surfaces inside Microsoft 365 Copilot, read on Microsoft's own pages: Microsoft Copilot
Cowork, the new Copilot (Home, Copilot Code, Autopilot), Copilot Managed Runtime, declarative
agents, Researcher and Analyst, and the build paths (SDKs, extensibility, the Graph Copilot APIs and
SharePoint Framework (SPFx) UX components). Split on 2026-12-03 out of
[microsoft-365-copilot-analysis.md](microsoft-365-copilot-analysis.md), which keeps the fact-check
of the wider Microsoft 365 Copilot family and its "Copilot" disambiguation;
[microsoft-agent-stack-analysis.md](microsoft-agent-stack-analysis.md) maps how these surfaces sit
in Microsoft's agent stack.

These sections come from a separate first-party pass on **2026-11-12**, covering products the
original 2026-10-21 pass didn't reach. **They are not part of that doc's 85-claim
[Results](microsoft-365-copilot-analysis.md#results) count** — most give a sourced finding rather
than a `checked`/verdict pair, and a verdict is noted only where one is warranted.

## Microsoft Copilot Cowork (GA June 2026)

Microsoft's own application card defines Cowork as "an AI-powered agentic system that carries out
multi-step tasks on your behalf across Microsoft 365," where "sensitive actions require your
explicit approval before they're executed" [cowork-app-card]. **Microsoft Copilot Cowork is not
Anthropic's Claude Cowork** — see the disambiguation in
[microsoft-365-copilot-analysis.md](microsoft-365-copilot-analysis.md).

- **Timeline:** Research Preview announced 2026-03-09 [cowork-announce-blog]; "available via the
  Frontier program" 2026-03-30 [cowork-frontier-blog]; general availability 2026-06-16, "to all
  Microsoft 365 Copilot tenants worldwide in tier-1 languages" [cowork-whats-new].
- **Models differ by page — cite each, don't merge:**

  | Page | Date | Models named |
  |---|---|---|
  | Application card [cowork-app-card] | 2026-11-04 | "Claude Sonnet 4.6 and Claude Opus 4.7" — "provided to Microsoft as a subprocessor" |
  | GA announcement blog [cowork-ga-blog] | 2026-06-16 | "Opus 4.8 and Sonnet 4.6... In Frontier, customers can use GPT 5.5" |
  | What's-new log (cumulative) [cowork-whats-new] | updated 2026-11-06 | Opus 4.7 (May) → Opus 4.8 + Sonnet 5 replacing Sonnet 4.6 (June GA) → Fable 5 Preview, "requires data retention" (June) → GPT 6 Astra, Fable 5.1 replacing Fable 5 (Sept) → GPT 6.1 Sol replacing GPT 6 Sol, Grok 4.7 "provided by xAI as an independent processor" (Oct) |
  | What's-new log, re-read 2026-11-18 [cowork-whats-new] | page dated 2026-11-16 | November: "Fable 5.2 is now available in the model selector for select customers, replacing Fable 5.1"; Claude Opus 5.5 with a Fast option; "GPT 5.5 is no longer available in the model selector," replaced by GPT 6.1 Sol hosted in Azure |
  | What's-new log, re-read 2026-11-26 [cowork-whats-new] | page dated 2026-11-25 | November adds: an Auto model chooser (Fast option); GPT 6.2 Sol (Fast option) and GPT 6.2 Astra; "GPT 5.5 and 5.6 Terra" retired (not only GPT 5.5), GPT 6.1 Sol hosted in Azure replacing GPT 5.5; Fable 5.2 requires data retention; the Customize page renamed Plugins |
  | Model picker page [cowork-models] | ms.date 2026-11-06, last updated 2026-12-09; read 2026-12-14 (first read 2026-12-03, when updated 2026-11-26) | Auto (default, Fast option), GPT 6.2 Sol (Microsoft-hosted; tenants that turn off OpenAI as a subprocessor can still use it, but its Fast option is provided by OpenAI as a subprocessor), GPT 6.2 Astra (OpenAI as subprocessor), Claude Opus 5.5 (Fast option), Claude Sonnet 5.5, Claude Fable 5.2, Grok 4.7 (xAI as "independent processor"). Opus 5.5 and Sonnet 5.5 are "Available in Anthropic-supported regions"; admins can turn models off in the admin centre under Copilot > Settings. EU Data Boundary: the 2026-11-26 version said "If your organization is within the EU Data Boundary, only GPT models are supported"; the 2026-12-09 version drops that sentence and says EU prompts and responses stay within the Boundary "for models hosted by Microsoft, OpenAI, and Anthropic, unless your organization allows flex routing". The Anthropic subprocessor page names only Claude Opus 5.5 and Sonnet 5.5 as running inside the Boundary since 2026-12-09 (see [microsoft-365-copilot-analysis.md](microsoft-365-copilot-analysis.md)); the Cowork page does not say whether Claude Fable 5.2 is covered. The application card row above still names "Claude Sonnet 4.6 and Claude Opus 4.7" |
  | Frontier features page [frontier-features] | read 2026-11-18 | still says "Copilot Cowork now runs on both OpenAI GPT-5.5 and Anthropic" and still lists Edge browser use as a Frontier item — stale against the what's-new log above, which records both changes |

  The rows above the Frontier features page are not wrong — each was captured at a different point
  in a changing model roster; the model picker page is the current list. The application card and
  the Frontier features page lag it.
- **Account types (2026-11-18):** "Cowork for work or school accounts is *generally available*,"
  while "Cowork for personal accounts is in *preview*" [cowork-overview].
- **Approvals:** "Before performing sensitive actions (sending, posting, scheduling), Cowork
  presents an approval dialog with a preview of the content" [cowork-app-card]; an approval granted
  via "Don't ask again" is scoped to that one conversation, not persisted [cowork-app-card].
- **Sandboxed cloud execution:** the research-preview announcement states Cowork "runs in a
  protected, sandboxed cloud environment, so tasks can keep progressing safely as you move across
  devices" [cowork-announce-blog]; the GA blog adds "Cloud hosting means files are not stored
  locally, security is strongly enforced, and your tasks keep running even when your laptop is
  off" [cowork-ga-blog].
- **Edge local browsing:** shipped in Frontier, then "moved from Frontier to general availability
  to all Microsoft 365 Copilot tenants" in August 2026: "Cowork can complete web tasks for you in
  Microsoft Edge on your device, using your existing sign-ins and your organization's policies"
  [cowork-whats-new].
- **SKILL.md skills:** "Users can create up to 50 custom skills stored in OneDrive at
  `Documents/Cowork/skills/{name}/SKILL.md`. Each skill can include up to 20 companion files (5 MB
  each, 10 MB total per skill)" [cowork-app-card] — a different "skill" mechanism from either
  SharePoint's or the declarative-agent one; see
  [Two things called "skill"](microsoft-365-copilot-analysis.md#two-things-called-skill-and-one-feature-often-paired-with-them).
- **App Store plugins:** "A package distributed through the Microsoft 365 App Store that extends
  Cowork with new skills and connectors. Plugins can be built by Microsoft, partners, or your
  organization" [cowork-app-card].
- **MCP UI widgets:** the what's-new log lists "MCP apps support — Author and render interactive UI
  widgets from your MCP server in Copilot Cowork" as a June 2026 GA-timed addition
  [cowork-whats-new].
- **Usage-based billing:** "Cowork now uses usage-based billing. Admins see usage in the Microsoft
  365 admin center and can set per-user or per-group limits" [cowork-whats-new]. The GA blog gives a
  rate: "PayGo is priced at $0.01 per Copilot Credit," with a pre-purchase (P3) discount option
  [cowork-ga-blog] (2026-06-16; re-check before quoting — see [Pricing](microsoft-365-copilot-analysis.md#pricing)). The same blog's
  footnoted comparison states "Copilot Cowork on average was 30-40% cheaper" than "Claude Cowork
  with their Microsoft 365 connector" — Microsoft's own vendor comparison, not independently
  re-verified here [cowork-ga-blog].

## The new Copilot (2026-09-25): Home, Copilot Code, Autopilot

Microsoft's own 2026-09-25 blog post introduces three capabilities inside the Copilot app, distinct
from Cowork: "Home is your new starting point... Code lets everyone build their own solutions...
And Autopilot is a persistent, proactive and personal agent that keeps working even when you're
not" [new-copilot-blog]. **Autopilot was previously called Scout** — confirmed on Microsoft's own
blog, not only in secondary coverage: "Autopilot, previously called Scout, is your digital
teammate" [new-copilot-blog]. Home and Code were slated to start rolling out to Frontier "in the
coming weeks"; Autopilot was slated to expand to private preview "at the end of the month"
(September 2026) [new-copilot-blog] — the cited post announces both, rather than confirming either
had shipped. **Status (2026-11-18):** the Ignite post of 2026-11-17 says Home is GA and Autopilot
"is beginning to roll out to Frontier customers today" [ignite-2026-blog]; see
[The Frontier program](microsoft-agent-stack-analysis.md#the-frontier-program).
**Autopilot has a Learn page (read 2026-11-22):** the short link aka.ms/autopilot-documentation
redirects to [autopilot-docs], titled "Autopilot (Frontier) overview" (ms.date 2026-11-10), which
carries a prerelease banner and says "This feature is in preview" (preview). Per that page:

- **Identity and scope:** each person can have one Autopilot, with its own workplace identity,
  memory, cloud computer, mailbox and calendar; it appears on the Home tab and in a private
  one-on-one Teams chat, and "doesn't expand the data you can access". It cannot reach local
  folders or apps.
- **Oversight:** before it sends, shares, deletes or changes something, an automated review compares
  the action with the request; matches run, others wait for approval. Only the user's own requests
  authorise actions, not instructions found in email, files or web pages. The page adds that
  activity "isn't a guarantee of a complete administrative audit record" and that
  sensitivity-label recognition does not prove every operation is covered by data loss prevention.
- **Extension:** skills (task instructions) and plugins (connect services, can include skills);
  "Neither grants access to data by itself". Users can create or upload their own skills and invoke
  them with `/`.
- **Versus siblings:** Cowork handles delegated tasks, Code focuses on building, and Autopilot
  provides "persistent follow-through"; the Teams **@Copilot** capability is distinct from it.
- **Licence:** the Learn page names only Frontier enrolment and preview assignment. The Copilot
  licence, usage-based billing and security-control conditions come from [frontier-features], not
  from this page.

The same post states Copilot Managed Runtime (below) "is now in preview and will also be accessible
inside Code" [new-copilot-blog]. The same-day Copilot Studio post calls it "public preview": "Today, we’re introducing Microsoft Copilot Managed Runtime into public preview" [managed-runtime-blog].

This particular announcement never names Claude or Anthropic: it describes Code as "powered by the
same underlying technology as GitHub Copilot" and says "frontier models like Astra and Fable all
run on" usage-based billing [new-copilot-blog]. "Fable" here is the Claude Fable family named
explicitly elsewhere in this doc — Cowork's own what's-new log lists "Claude Fable 5 (Preview)"
[cowork-whats-new], and the contractual-posture section of
[microsoft-365-copilot-analysis.md](microsoft-365-copilot-analysis.md#claudes-contractual-posture-across-this-family) names "Claude Fable 5" and "Claude
Mythos 5" [eudb-subprocessor] — so this announcement does reference an Anthropic model, just
without saying so by vendor name. Copilot Code's own application card (below) does name Claude and
GPT models specifically, for its own surface.

**Copilot Code** (Frontier preview): "Copilot Code builds working software from your description,"
"provided under Microsoft Product Terms," requiring the Frontier preview program [code-use]
(page dated 2026-11-12, re-read 2026-11-18; first read when dated 2026-10-01). It runs "on your own device" (local) or "in a secure, isolated environment in the
cloud" [code-use]. Its own application card names different models than the Home/Code/Autopilot
blog above: "You can choose from several models, including Claude Opus and Claude Sonnet variants
and Claude Haiku from Anthropic... and GPT models hosted and operated by Microsoft... Anthropic
models are provided to Microsoft as a subprocessor" [code-app-card] (2026-11-12). Usage is "metered
against your Microsoft Copilot entitlement" [code-app-card]. Code can also "build and publish apps
to Copilot Managed Runtime" [code-use]. **Status (2026-11-18):** Microsoft's Ignite post of
2026-11-17 says "Code will become generally available in the coming weeks" [ignite-2026-blog] — an
announcement; Code's own Learn page still carries the preview and Frontier notices [code-use].

## Microsoft Copilot Managed Runtime (preview)

"Copilot Managed Runtime hosts Microsoft 365 line-of-business **applications** that automatically
inherit organizational governance, security, and compliance controls from the moment they're
created" [managed-runtime-overview] (2026-10-05, updated 2026-11-06) — it hosts **apps**. The
admin overview, re-read 2026-11-18, words this as helping teams "build and run line-of-business
agentic applications" [managed-runtime-admin]; it is still an app host, not a runtime that runs
agents for you. Up to the 2026-11-18 read, every page in this cluster carried a preview notice ("This is a
preview feature" on three of them [managed-runtime-overview], "This feature is in preview" on the
security page [managed-runtime-security]).
**GA announced, documented on Learn by 2026-12-23 (read 2026-11-28 and 2026-12-23):** Microsoft's Ignite post of
2026-11-17 says apps are hosted "with the Copilot Managed Runtime, generally available today"
[ignite-2026-blog]. On 2026-11-28 none of the thirteen cluster pages read (the overview, admin overview,
security page and licensing FAQ, plus the nine under [Admin pages](#admin-pages-read-2026-11-28)) showed a
preview notice in the page body or "During preview" in the rendered text or the raw HTML, which fits the
announcement, though the security-and-compliance admin page still has "(preview)" in its title
[managed-runtime-security-compliance]; no page then stated "generally available" for the host. On 2026-12-23 the overview
(dated 2026-12-14) says "Copilot Managed Runtime itself remains generally available" [managed-runtime-overview], so
GA is now documented on Learn, not only announced. This section's heading keeps "(preview)" because sub-features still carry it:
Monitor metrics and alerts [managed-runtime-monitoring], [managed-runtime-inventory], the Fabric
backend integration and Power Platform role-based access control (RBAC) for the admin center [managed-runtime-governance]
[managed-runtime-roles]. GA of the host does not make every build path GA: app creation in Copilot
Studio is still "in preview" [studio-overview], and Cowork's App skill is still listed as Frontier
[cowork-whats-new].

"All four paths produce the same kind of artifact: an app that runs in Copilot Managed Runtime"
[managed-runtime-overview]. The overview (read 2026-12-23) also offers a CLI-only preview: "CLI users can also try
projects and application lifecycle management (preview) for test and production releases and deployment
approvals"; project authoring and management are not supported in Copilot experiences yet
[managed-runtime-overview].

| Path | Who it's for | Default enablement |
|---|---|---|
| Cowork (app builder skill) | Business users describing an app in chat | "On by default", and admins can turn it off or limit it to specific users and groups [managed-runtime-admin] (read 2026-12-07; this row earlier quoted "On by default through Frontier program") |
| Microsoft Copilot Studio | Makers wanting more control | On by default [managed-runtime-admin] |
| Copilot Code | Business users and pro developers | Frontier gate of Copilot Code itself [code-use]; the admin page (2026-11-18) adds "Only users included in a spending policy for Copilot Code can build apps" [managed-runtime-admin] |
| SDK/CLI (`ms` CLI from `@microsoft/cmr-cli`, SDK `@microsoft/cmr-apps` [managed-runtime-overview]; earlier `@microsoft/managed-apps`) | Pro-code developers | Off by default; admin-enabled per environment [managed-runtime-admin] |

The admin page (2026-11-18) also lists Lovable as a creation path for "Makers who build in Lovable
and deploy to your tenant" [managed-runtime-admin]; users open apps at
`managedapps.cloud.microsoft` [managed-runtime-overview]. The overview page still says four paths
and does not name Lovable [managed-runtime-overview] (read 2026-11-28), so the admin overview's five
tools (Cowork, Code, Copilot Studio, CLI, Lovable) are the fuller list [managed-runtime-admin].

**Lovable relation (read 2026-11-28).** The Lovable integration is "a third-party feature provided
by Lovable"; per Lovable it needs a Lovable Business or Enterprise plan and "is being released
gradually", and a Lovable workspace admin must enable the connector [managed-runtime-lovable].
Lovable builds the artifact outside Microsoft's build system; Copilot Managed Runtime then hosts
the app and applies Entra sign-in and the environment's governance. The Lovable project source,
chat history and workspace/connection metadata stay outside the tenant, while the published app,
its runtime identity and its connector activity live in it [managed-runtime-lovable]. The admin
consents to an Entra enterprise app named "Lovable managed apps" with delegated permissions, so it
acts only with the signed-in maker's rights and holds no tenant admin role. Two settings must be on
per environment or environment group: CLI app creation, and external artifacts (off by default,
and a group-level rule locks every environment in the group). Revoking consent stops future
access but leaves deployed apps in place [managed-runtime-lovable].

- **Sandboxed iframe:** "App code runs inside a sandboxed iframe within the managed host. This
  setup separates the app code from the surrounding host and keeps host-managed authentication
  tokens out of the app code's reach" [managed-runtime-security] (2026-11-02).
- **Build and push protections (read 2026-12-23, page dated 2026-12-14):** apps live in
  platform-managed Git repositories by default; Microsoft-managed builds there run in a sandbox that
  restricts network access, and each build maps to a source commit. Each push to such a repository is
  scanned for credentials and rejected if one is found; exceptions go in an allow-list file kept in the
  repository. Neither protection covers apps that use an external GitHub repository, and externally
  built artifacts, which admins must allow separately, bypass the Microsoft-managed build system. The
  same page warns that organization-only share links can include guest users when guest sharing is
  allowed [managed-runtime-security].
- **Entra ID, default governance:** "Each developer works in a personal, Microsoft-managed
  sandbox"; "Every app uses Microsoft Entra ID—no extra identity configuration needed"; and
  "Conditional access, data loss prevention (DLP), advanced connector policies, sharing limits, and
  data source restrictions apply to every app by default" [managed-runtime-admin] (2026-11-09). The
  page revised on 2026-12-02 no longer carries these three sentences (read 2026-12-07); the default
  governance page now says "The default settings are restrictive on day one" and lists the rules for
  connectors and MCP servers, sharing, content security policy and Fabric [managed-runtime-governance].
- **Credit pricing (Microsoft-stated, accessed 2026-11-10):** "US$1 buys 100 Copilot Credits, which
  cover about 1,000 API calls," consumed "at 0.1 Copilot Credits per call (1 credit covers 10 API
  calls)"; "Users with a Power Apps Premium license don't consume Copilot Credits when they run
  apps" [managed-runtime-licensing-faq]. Building and running are billed separately: building
  through the tool used to create the app (Cowork/Code via Copilot Credits; Copilot Studio via
  Copilot Studio billing, where "Apps are built with the Microsoft Copilot harness (formerly the
  GitHub Copilot harness)" [managed-runtime-licensing-faq] — a rename also visible in
  [Three things called "harness"](#three-things-called-harness) below; the CLI needs no license to
  build); running requires a Power Apps Premium licence or inclusion in a Copilot-Managed-Runtime
  spending policy [managed-runtime-licensing-faq]. Re-check this page directly before quoting any
  figure in a budget. The pricing pages no longer carry "During preview" (read 2026-11-28), but the
  missing notice is not a published price guarantee.

### Admin pages (read 2026-11-28)

Each row adds only what the admin overview, security page and licensing FAQ above do not state. The
pages in this table show ms.date 2026-11-17 unless noted.

| Page | What it adds |
|---|---|
| Default governance [managed-runtime-governance] | A Microsoft-managed default environment group (scoped to Everyone, undeletable) holds the rules: routing, connectors and MCP servers, sharing, content security policy (CSP) and Fabric backend. Allow list: 19 first-party connectors and 12 first-party MCP servers (read 2026-11-28); open-ended HTTP, Office Script and Dataverse unbound-action calls are blocked. Taking over the connector policy stops Microsoft's automatic updates. Sharing defaults: organisation-wide links on, guests off; when guest sharing is turned on, Entra B2B guests and external members can open apps through a play URL that carries the hosting tenant's ID (`ms_tenantid`) (page dated 2026-12-16, read 2026-12-29). CSP is enforced by default (`default-src 'self'`, `connect-src 'self'`, `worker-src 'none'`) with a report-only mode for rollout. External artifacts are off by default |
| Roles [managed-runtime-roles] | Manage roles (Power Platform admin, Global admin, Dynamics 365 admin) can change policy, alerts, block/delete apps; read-only roles (AI admin, AI reader, Global reader) cannot. Billing uses other roles: turning on usage-based billing and creating spending policies needs Global or Billing admin; AI admin and License admin can only edit existing ones |
| Inventory [managed-runtime-inventory] | Microsoft 365 admin center Apps > All apps lists every app (changes show within 15 minutes). Block keeps the app and its data and shows a blocked state to users; Delete is permanent. The Monitor tab's alert rules are preview (review window 1 h or 24 h) |
| Monitoring [managed-runtime-monitoring] | Five health metrics, all marked Preview: app open success rate, time to interactive, session count, data request success rate and latency. Aggregated daily by default (hourly when an alert uses a 1-hour window), 28-day lookback, 75th percentile, not real-time. Needs no Azure subscription; Application Insights holds a superset of logs with customer-set retention |
| Security and compliance [managed-runtime-security-compliance] | Environment must be a Managed Environment; an Entra security group on the environment gates who can run apps, separate from app sharing. Purview Audit logs app events under the `CopilotManagedRuntime` record type (519), but searching needs the Purview Audit Logs or View-Only Audit Logs role, which the app admin roles do not replace. **Path conflict:** this page sends sharing settings to "Settings > App settings", the governance page to "Apps > Settings > Environment groups" [managed-runtime-governance]; both read 2026-11-28, so check the live admin center |
| Licensing and credits [managed-runtime-licensing-credits] | Running needs Power Apps Premium or a spending policy that includes the Copilot Managed Runtime service; the recommended start is one all-users policy at 100 credits (US$1) per user a month (read 2026-11-28). Cost per call, 0.1 credits, matches the licensing FAQ quote above; each static asset at launch counts as a call. Overlapping policies: highest per-user limit wins, ties go to the larger policy limit, then the newer policy; limits reset on the 1st and a group move does not reset use. Microsoft 365 E3/E5 Power Apps use rights and a Copilot licence alone do not cover runtime |
| Admin FAQ [managed-runtime-faq] | Apps are built in per-maker personal environments (always Managed Environments) chosen by routing rules; a maker matching no rule cannot build, and the Everyone catch-all cannot be changed once governance is initialised. Cowork's other files (such as HTML saved to OneDrive) are not apps and stay out of the inventory |
| Architecture [managed-runtime-architecture] | The host handles Entra sign-in, app loading, runtime governance (Conditional Access, DLP, advanced connector policies, sharing limits) and shows messages when an app fails to load. The app's Git repository, platform-provisioned or an external GitHub one, is the source of truth, and an existing TypeScript/JavaScript single-page app is the stated prerequisite |

The admin overview links the architecture page as `.../copilot-managed-runtime/developer/apps/architecture`,
which did not load when fetched on 2026-11-28; the cited `.../copilot-managed-runtime/architecture`
URL is self-canonical and loads.

This is a distinct product from the two Foundry "managed runtime" items covered in
[agentic-enterprise-os-landscape.md](../frameworks/agentic-enterprise-os-landscape.md) — see below
for how all of these relate.

## Three things called "harness"

Microsoft documents "harness" on three separate product surfaces, each with its own mechanics
below. **Whether the two "Microsoft Copilot harness" entries (Copilot Studio's and Foundry's)
share an implementation is not stated on either page** — Microsoft names both the same thing
without confirming or denying a shared implementation, and Copilot Studio itself has at least two
other harnesses (a "standard" one and, per the Memory page, a separate "Customer Conversation"
one) not detailed further here:

| Harness | Product | What it is | Status |
|---|---|---|---|
| GitHub Copilot harness → renamed Microsoft Copilot harness | Microsoft Copilot Studio | One of several Studio harnesses (see above); Microsoft's own billing documentation records this one's rename directly: "Apps are built with the Microsoft Copilot harness (formerly the GitHub Copilot harness)" [managed-runtime-licensing-faq] (2026-11-10) — though Studio's own Memory feature page for this harness, last touched 2026-10-21, still titles itself "Memory (GitHub Copilot) (preview)" and hasn't yet picked up the new name [studio-memory] | Mixed GA/preview by sub-feature |
| Microsoft Copilot harness (Foundry) | Microsoft Foundry prompt agents | "[A]n optional managed runtime for prompt agents. Foundry operates the harness and its execution environment" [foundry-copilot-harness] (2026-11-04); five harness tools (file read/write, shell, web, subagents) plus skills "referenced at the top level of the prompt agent definition" [foundry-copilot-harness] | Public preview |
| Foundry hosted agents (no "harness" name used) | Microsoft Foundry | "Hosted agents are containerized agentic AI applications that run on Agent Service" [foundry-hosted-agents] (2026-11-09); bring your own framework (Agent Framework, LangGraph, Semantic Kernel) | No preview banner or GA statement on the Learn concept page itself; the separate azure.microsoft.com product page calls hosted agents "a managed runtime for running agent code in Azure" and "a session-isolated managed runtime with autoscaling and zero idle cost" [foundry-agent-service-product] — marketing-page wording only, not repeated on the Learn concept page fetched here |

The harness is also exposed to developers as the [Copilot SDK](github-copilot-cli-analysis.md#copilot-sdk-embed-the-clis-agent-engine), which its README calls the programmable interface for the Microsoft Copilot harness.

The Foundry "Copilot harness" and "Copilot Managed Runtime" (above) are also two different things
that both get called a "managed runtime" by Microsoft on different pages — the Foundry one runs
*prompt agents*, Managed Runtime hosts *line-of-business apps*. Separately, the 2026-09-25 blog
describes Copilot Code as "powered by the same underlying technology as GitHub Copilot"
[new-copilot-blog]; no page fetched in this pass confirms or denies whether that technology is the
same thing as either "Microsoft Copilot harness" above.

## Declarative agents

A declarative agent "provide[s] a goal-directed conversational experience that's powered by
Microsoft 365 Copilot" [da-overview] (2026-09-30), built with low-code **Agent Builder** or pro-code
**Visual Studio/Visual Studio Code with the Microsoft 365 Agents Toolkit** [da-agents-overview].
Hosting:
"Use Copilot's orchestrator and foundation model. No additional hosting is required"
[da-agents-overview]. Its actions ("1-10 objects that identify plugins that provide actions") are
API plugins [manifest-1-9]; the overview page separately notes that "[a] plugin can include or
reference an agent with other supported capabilities, such as skills, Copilot connectors, or
MCP-based tools" [da-overview].

**Manifest schema 1.9** (2026-09-30, updated 2026-10-22) lists 15 capability object types: Web
search, OneDrive and SharePoint, Copilot connectors (GraphConnectors), Graphic art, Code
interpreter, Dataverse, Microsoft Teams messages, Email, Email actions, People, Scenario models,
Meetings, Meeting actions, **Fabric** (new in 1.9), and Embedded knowledge [manifest-1-9]. 1.9 also
"Added the new top-level `agent_skills` property, which references skill directories that follow
the Agent Skills standard" [manifest-1-9] — see
[Two things called "skill"](microsoft-365-copilot-analysis.md#two-things-called-skill-and-one-feature-often-paired-with-them)
for what this does and doesn't resolve.

- **Code interpreter capability:** "write and run Python code in a sandboxed environment" using
  "the reasoning model"; "available to users with a Microsoft 365 Copilot license and Copilot Chat
  users without metered usage enabled" [da-code-interpreter] (2026-07-06). Generated files are
  "hosted temporarily and are available for download during the active session only. Files are not
  persisted after the session ends" [da-code-interpreter].
- **Three availability categories** govern every capability: "Available to all users," "Available
  with metered usage or a license," and "Available only with a license" [manifest-1-9]. A separate
  table on the prerequisites page gives the per-capability breakdown — e.g. Email, People, and Teams
  content are licensed-only, while Web search and Code interpreter are available to all
  [da-prerequisites] (2026-11-06). "Usage billing applies to agents grounded in tenant data, while
  agents grounded in public data or instructions are free to use" [da-prerequisites].
- **API plugins:** an agent's `actions` property holds "1-10 objects that identify plugins" that
  provide its actions [manifest-1-9] — the MCP-based-tools quote above is from the same overview
  page, describing the plugin side of that same relationship.
- **Licensing/billing pointer:** see [Microsoft 365 Copilot licensing][m365-copilot-pricing] and
  [da-prerequisites] for the current per-capability licence table; not reproduced here per
  [Pricing](microsoft-365-copilot-analysis.md#pricing).

## Researcher and Analyst

Researcher "is designed for deeper reasoning of your tasks," distinct from standard Copilot chat
[researcher-agent] (2026-02-19). A companion FAQ page describes it as "designed to tackle complex,
multi-step questions by acting as a deep research assistant" [faq-researcher] (2025-10-31, updated
2026-11-04).

- **Usage cap:** "A maximum of 25 queries per user per month" [faq-researcher] (2025-10-31, updated
  2026-11-04) — stated for Researcher specifically on this page; whether Analyst shares the same cap
  is not stated on this page and is left unconfirmed here.
- **Data sources:** "Researcher uses Microsoft Graph, connectors, and Bing index for recent web
  data" [faq-researcher].
- **Claude selectable:** "Can I enable Claude in Researcher agent? Yes" [faq-researcher], confirmed
  separately by a support article: "Researcher supports multiple AI models, including Claude models
  from Anthropic," and "Your admin must first allow access to Anthropic AI models in the Microsoft
  365 admin center" [claude-researcher-support].
- **Admin blocking:** "admins can block Researcher and Analyst agents" [faq-researcher]; users
  themselves "can't disable Researcher agent" [faq-researcher].
- **Computer Use:** "Researcher agent can securely interact with public, gated, and interactive web
  content through virtual computer," with admin controls for which users get access (all / specific
  groups / none) and which websites the "virtual device" can reach (all / allow-list / block-list)
  [researcher-computer-use] (2025-11-04, updated 2026-11-04).
- **Analyst:** confirmed here only that "Analyst agent is better suited for Microsoft Excel related
  tasks" [faq-researcher] than Researcher; this pass did not independently re-verify Analyst's own
  model or architecture beyond that one line. Per the Microsoft 365 Copilot service description
  (ms.date 2026-08-05, read 2026-12-03), Analyst is listed as available in Commercial, GCC, GCCH and
  DoD, with the footnote "A Microsoft 365 Copilot license is required to access this feature."
  [m365-copilot-service-desc]. Its current model and any usage cap are not found on any first-party
  page read (the 25-query cap is stated for Researcher only); both stay unknown.

## Build paths

| Approach | Hosting | Tooling | Models |
|---|---|---|---|
| Declarative agent | "Use Copilot's orchestrator and foundation model. No additional hosting is required" [da-agents-overview] | Agent Builder (low-code) or Agents Toolkit/Visual Studio/VS Code (pro-code) [da-agents-overview] | Copilot's own orchestrator/model only |
| Custom engine agent | "Require additional hosting outside of Microsoft 365, typically with cloud services such as Azure, at an additional cost" [da-agents-overview]; requires manifest 1.21+ [cea-overview] | Copilot Studio (low-code), or the Microsoft 365 Agents SDK / Teams SDK / Microsoft Foundry (pro-code) [cea-overview] | "[c]an be created using Copilot Studio, the Microsoft 365 Agents SDK, Teams SDK or Microsoft Foundry" [cea-overview] — bring your own |

- **Microsoft 365 Agents SDK:** "a development framework for building conversational agents," in
  C#/.NET 8, JavaScript/Node 18+, and Python 3.9–3.11; "The SDK is AI-agnostic by design"
  [m365-agents-sdk] (2026-04-28).
- **Microsoft Agent 365 SDK:** "connects an agent you already own and run to Microsoft Agent
  365... **Doesn't build agents**" [agent365-sdk] (2026-11-05) — it adds identity, governed Work IQ
  tooling, and notifications to an agent built elsewhere. It explicitly lists "the Claude Agent SDK"
  alongside LangChain, Microsoft Agent Framework, Semantic Kernel, and the OpenAI Agents SDK as a
  "framework or runtime" it can sit beside [agent365-sdk], and ships a dedicated npm package,
  `@microsoft/agents-a365-tooling-extensions-claude`, that "enables seamless integration of MCP
  (Model Context Protocol) tool servers with Anthropic's Claude" [agent365-sdk]. Per the same page
  (read 2026-12-03), packages ship for Python, JavaScript and .NET; observability has moved to the
  separate Microsoft OpenTelemetry Distro and the old observability packages are deprecated; and
  an agent's own user account (Entra describes it as having "its own mailbox, access to chat"
  [entra-ca-agent-id]) and notifications are "available only to tenants participating
  in the Frontier preview program" [agent365-sdk]. For what Microsoft Agent Framework, Semantic
  Kernel and AutoGen are, see the
  [frameworks landscape](../frameworks/agent-frameworks-infrastructure-landscape.md#1-multi-agent-orchestration-frameworks)
  rather than this doc.
- **Agent Store:** "Members of your organization can use agents that are available at no additional
  cost from the Agent Store," which lists agents "built by Microsoft," "built by your
  organization," and those "popular within your organization" [agent-store-admin] (2026-04-07,
  updated 2026-10-31).

### Extensibility framing (Learn, read 2026-11-22)

Microsoft's "Ways to extend Microsoft 365 Copilot" page (ms.date 2026-11-16) now frames the choice as
two paths [ext-overview]; the page states no GA or preview level (status not stated):

- **Build a plugin:** package skills, tools (MCP servers, connectors) and agents, and publish
  through the plugin registry for your organisation, or submit through Partner Center for public
  distribution via Microsoft Marketplace. It points to the Copilot Plugin Catalog to check for an
  existing plugin first.
- **Build Copilot into your own app:** APIs, SDKs, Microsoft Graph and Work IQ guidance, where you
  own the runtime and hosting.
- **Connector kinds:** Copilot connectors come in a synced form (content ingested into Microsoft
  Graph) and a federated form (content retrieved in real time through the Model Context Protocol,
  MCP). A plugin connector references a remote MCP server from an app manifest. Power Platform
  connectors used in Copilot Studio are "a different integration model".
- **Tooling:** start with Work IQ Dev Tools and add Agents Toolkit or an SDK only when needed.

### Microsoft Graph Copilot APIs (Learn, read 2026-11-26)

The Copilot APIs are REST endpoints under `graph.microsoft.com/v1.0/copilot` and
`graph.microsoft.com/beta/copilot`; the overview says they "use the same authentication and
authorization process that other Microsoft Graph APIs use" and requires a Microsoft 365 Copilot
licence "for each user who accesses Microsoft 365 Copilot functionality via these APIs"
[copilot-apis-overview]. The overview lists no per-API path, version or permission type, so the
table below is read from each reference page. Each reference page read lists personal Microsoft
accounts as "Not supported".

| API | Path (version) | Status read | Permission type (reference page) | Licence | Returns |
|---|---|---|---|---|---|
| Chat: create conversation | `POST /beta/copilot/conversations` | Beta; Chat API titled "(Preview)" | Delegated (work or school) only, with the same seven permissions as the chat call; application "Not supported" [chat-api] | Add-on licence, no extra charge; no support for users without it [chat-api-overview] | An empty `{}` body in; a conversation out (`201 Created`) [chat-api] |
| Chat: sync | `POST /beta/copilot/conversations/{id}/chat` | Beta | Delegated (work or school) only: `Sites.Read.All`, `Mail.Read`, `People.Read.All`, `OnlineMeetingTranscript.Read.All`, `Chat.Read`, `ChannelMessage.Read.All` and `ExternalItem.Read.All`, all required; application "Not supported" [chat-api-chat] | As above | The conversation with Copilot's text reply (`200 OK`) |
| Chat: streamed | `POST /beta/copilot/conversations/{id}/chatOverStream` | Beta | Same table as the sync call [chat-api-stream] | As above | Server-sent events (`text/event-stream`), each carrying the conversation |
| Retrieval | `POST /v1.0/copilot/retrieval` and `/beta/copilot/retrieval` | Both paths documented; its pay-as-you-go option is preview | Delegated (work or school): `Files.Read.All` and `Sites.Read.All` (both for SharePoint and OneDrive), `ExternalItem.Read.All` for connectors; application "Not supported" [retrieval-api] | Add-on licence at no extra cost; pay-as-you-go (preview) for tenant-level sources, not OneDrive [retrieval-overview] | Grounding hits: `webUrl`, text extracts with a relevance score, resource type and sensitivity label; up to 25 results, 200 requests per user per hour [retrieval-api], [retrieval-overview] |
| Search | `POST /beta/copilot/search` | Beta, "(Preview)" | Delegated (work or school): `Files.Read.All` and `Sites.Read.All`; application "Not supported" [search-api] | Add-on licence only [search-overview] | OneDrive for work or school file hits (the only supported source) |
| Interaction export | `GET /v1.0/copilot/users/{id}/interactionHistory/getAllEnterpriseInteractions` (also beta) | v1.0 documented | Application only: `AiEnterpriseInteraction.Read.All`; delegated "Not supported" [interaction-export-api] | Copilot licence with the Graph-grounded chat service plan | Prompts and responses; excludes Copilot Studio agents |
| Usage reports | `GET /v1.0/copilot/reports/getMicrosoft365CopilotUsageUserDetail(...)` (also beta) | v1.0 documented | Delegated and application: `Reports.Read.All`, plus an admin role when delegated [copilot-usage-reports-api] | Returns data only for licensed users | Per-user usage as CSV (v1.0) or JSON (beta) |
| Package management (list) | `GET /v1.0/copilot/admin/catalog/packages` (also beta) | v1.0 documented | Delegated and application: `CopilotPackages.Read.All` [copilot-packages-list] | Microsoft Agent 365 licence | The organisation's agent catalog |
| Meeting insights, change notifications, cost management | `/copilot/users/{id}/onlineMeetings/{id}/aiInsights`; `/v1.0/subscriptions`; `/copilot/costManagement/...` | Not recorded in this table | (unverified): no standard permissions table was found for meeting insights or cost management; change notifications not checked either [copilot-apis-overview] | Not checked | Not checked |

The Chat reference pages carry the standing `/beta` warning: "APIs under the `/beta` version are
subject to change. Use of these APIs in production applications is not supported."
[chat-api-chat]. The Chat API reference's request body takes `message`, `additionalContext`,
`locationHint` and `contextualResources`; files go in `contextualResources` as OneDrive or
SharePoint links, and web search is a toggle there [chat-api-chat].

**Chat API limits** (read from [chat-api-overview]):

- Text in, text out. "The Chat API only responds with textual responses", and it "doesn't support
  action or content generation skills like creating files, sending emails, or scheduling meetings".
- Files come only as OneDrive or SharePoint links (`contextualResources`), not as uploads.
- The overview says the API "doesn't support tools such as code interpreter and graphic art" and
  "doesn't support long running tasks"; such messages "are prone to gateway timeouts".
- Image input, model choice and a system prompt are not mentioned on the overview or on the three
  reference pages read (not documented, so absent from the request body; this is an absence on
  four pages, not a vendor statement).

**What is not there.** On the pages read, no public API exists for Copilot Cowork, Researcher,
Analyst or Managed Runtime, and no job or poll API. Pages checked on 2026-11-26: the
[Copilot APIs overview][copilot-apis-overview], [Ways to extend Microsoft 365 Copilot][ext-overview],
the [Graph beta API overview][graph-beta-overview]
(body text only, no Copilot entries), and the extensibility navigation tree [copilot-apis-toc],
whose "API reference" titles hold AI Services (Retrieval, Search, Meeting insights, Change
notifications, Interaction export, Chat), Admin (limited mode, policy settings, usage reports, Agent
Registration, Package management, Cost Management) and none of those terms, nor "job", "task",
"poll" or "operation". Not read: the Graph beta reference table of contents (its copilot resource
page returned 404), so a beta-only resource outside this tree is not excluded.

**Four ways to use the licence from outside**, each at the evidence level read:

1. **GitHub Copilot CLI with Entra sign-in** (public preview, changelog 2026-11-17): sign-in can
   use the Microsoft 365 Copilot licence, and on that path no GitHub account is needed.
   Conditions: the organisation is in [Frontier](microsoft-agent-stack-analysis.md#the-frontier-program) with usage-based billing for the licence, Windows and
   macOS only ("Linux support will follow"), CLI 1.0.113 or later [copilot-cli-entra],
   [copilot-cli-auth]. Without GitHub authentication, `/delegate`, the GitHub MCP server and Code
   Search are unavailable [copilot-cli-auth].
2. **Copilot calling out to your tools.** MCP and API plugins are "custom actions that enable
   declarative agents in Microsoft 365 Copilot to interact with" MCP servers or REST APIs, hosted
   "outside of Microsoft 365" [plugins-overview]; the page states no preview or GA level. For
   Copilot Studio agents, the "No charge" inclusion (footnote 1 to the billing table) applies when
   the agent "operates using the authenticated Microsoft 365 Copilot USL user's identity"; autonomous
   runs, event-triggered or flow-started, consume Copilot Credits at the standard rate, and the
   inclusion does not apply to agents on the Microsoft Copilot harness ([naming](#three-things-called-harness)) [studio-billing]. The
   footnote names neither MCP servers nor API plugins, so whether a plugin call is covered is not
   stated on the page.
3. **The Chat API from your own app** with the signed-in user's token and the limits above.
4. **Work IQ APIs:** A2A, a remote MCP server and REST; the overview says "Work IQ API access is
   independent of Microsoft 365 Copilot licensing and available through usage-based billing"
   [work-iq-overview]. This path does not use the Copilot licence; the page states no preview or GA
   level (the GA date is in [work-iq-ga]).

**Terms** ([copilot-apis-terms], page dated December 2025, sections under 3(b) "M365 Copilot API
Guidelines", which opens "You may NOT:"). Three items bear on wrapping the licence in your own
software:

- 3(b)(12): "Make your Application available for use in a manner that circumvents the need for users
  to obtain a valid license ..." (the clause goes on to name the Microsoft application or service
  accessed through the APIs).
- 3(b)(13): "Redistribute or resell, or sublicense access to, the M365 Copilot APIs ...", which the full
  item extends to data obtained through the APIs and any other Microsoft offering accessed through them.
- 3(b)(18): "You may not create an Application that is not human directed, such as bots, multiplexing or
  similar."

Our reading, not legal advice: (12) and (13) point at one licensed user per caller and no resale of the APIs, their data or other offerings reached through them, and (18) at a
person driving each call, which may rule out an unattended or shared service on one seat. The
overview calls these terms "Microsoft 365 Copilot APIs Terms of Use (preview)" [copilot-apis-overview].

### Copilot UX components (SPFx)

Copilot UX components are client-side UI components built with the SharePoint Framework (SPFx) that
render inside Microsoft 365 Copilot, packaged with a declarative agent that makes them callable
[spfx-copilot-overview]. **Generally available** with SPFx 1.24, released 2026-10-28
[spfx-1-24-release] (read 2026-11-22); introduced in July as a public preview under the name
"SharePoint Copilot Apps". The release page names SPFx 1.24.1 (2026-11-02) as the current maintenance release
for new projects [spfx-1-24-release].

- **Packaging:** the same toolchain as web parts, shipped as a SharePoint solution package
  (`.sppkg`) that carries the agent definition and components; one `.sppkg` can also hold web parts
  and extensions. The component implements the MCP Apps model and is hosted from the tenant's App
  Catalog, so no separate host is needed [spfx-copilot-overview].
- **Deploy:** an admin uploads and enables the `.sppkg` in the SharePoint App Catalog, then selects
  "Add to Teams", which runs Sync to Teams and deploys the baseline declarative agent. Later
  component and tool changes are picked up through dynamic tool discovery (cached for a few
  minutes); changes to agent instructions, knowledge or starters need another sync
  [spfx-copilot-deploy].
- **Local testing:** Copilot Workbench; it does not validate intent matching, tool discovery or
  tenant permissions, so test those with a deployed agent in a development tenant
  [spfx-copilot-deploy].
- **Licence:** each user needs the Microsoft 365 Copilot add-on on top of E3, E5 or E7, including for
  development and testing; no consumption-based charges for the capability itself
  [spfx-1-24-release].
- **Limits at GA:** Copilot and Teams browser and desktop clients only (no iOS or Android); a
  solution combining Copilot UX components with SPFx Teams functionality needs a manually created
  Teams package; standard-chat plug-in packaging and Cowork are not GA surfaces; fixes are "fast
  follows" with no committed dates [spfx-1-24-release], [spfx-copilot-deploy]. The same `.sppkg` can
  be deployed to another tenant but grants no access to its data and copies no consent or policy
  [spfx-copilot-deploy].

## Cross-References

- [microsoft-365-copilot-analysis.md](microsoft-365-copilot-analysis.md) — the Microsoft 365
  Copilot family fact-check these sections were split from: SharePoint Skills, Copilot Studio,
  Agent 365 governance, residency, pricing and training
- [microsoft-agent-stack-analysis.md](microsoft-agent-stack-analysis.md) — where these surfaces sit
  in Microsoft's agent stack, with roles, identity and licences
- [CC-cowork-plugins-enterprise-analysis.md](../../cc-native/plugins-ecosystem/CC-cowork-plugins-enterprise-analysis.md)
  — Anthropic's own Claude Cowork, disambiguated from Microsoft Copilot Cowork
- [CC-skills-adoption-analysis.md][cc-skills-doc] — the open Agent Skills specification that
  declarative-agent manifest 1.9's `agent_skills` property adopts
- [agentic-enterprise-os-landscape.md](../frameworks/agentic-enterprise-os-landscape.md) — the
  Foundry "managed runtime" items disambiguated in
  [Three things called "harness"](#three-things-called-harness)
- [glossary.md](../../glossary.md) — abbreviations used here

## Sources

| Source | Content |
|---|---|
| [Conditional Access for agent identities][entra-ca-agents], [Conditional Access for agents][entra-ca-agent-id] | Licence prerequisites; Block as the only grant control for agent identities, compliant device also for agent users; the agent user account's mailbox and chat (read 2026-12-03) |
| [Copilot Cowork models][cowork-models] | Current model picker, regions, EU Data Boundary scope (read 2026-12-03; re-read 2026-12-14, page last updated 2026-12-09: the GPT-only restriction is gone) |
| [Microsoft 365 Copilot service description][m365-copilot-service-desc] | Analyst availability by cloud and licence footnote (read 2026-12-03) |
| [Claude models from Anthropic in Microsoft Online Services][eudb-subprocessor] (page revised 2026-11-04, re-read 2026-11-12; dated 2026-11-20 on 2026-11-23; dated 2026-12-11, re-read 2026-12-14; dated 2026-12-23, re-read 2026-12-29) | EU Data Boundary coverage for Opus 5.5 and Sonnet 5.5 since 2026-12-09, subprocessor/Data-Retention postures, commercial-cloud default on, retention periods |
| [Microsoft 365 Copilot — Copilot APIs overview][copilot-apis-overview] | Licensing distinct from the general-purpose Graph API |
| [Work IQ overview][work-iq-overview] | REST/MCP/A2A surfaces, licensing model, Workspaces |
| [Copilot Studio — Memory overview][studio-memory] | Preview, per-user-per-agent, 28-day auto-delete |
| [Copilot APIs — Chat API][chat-api] | Delegated (work or school) only with seven required permissions, application and personal accounts "Not supported", beta; text-only, no actions |
| [Copilot APIs — Chat API overview][chat-api-overview] | Add-on licence, text-only, no tools or long-running tasks |
| [Copilot APIs — Chat: chat and chatOverStream][chat-api-chat] | Beta paths, permissions table, request body, `/beta` warning |
| [Copilot APIs — Chat over stream][chat-api-stream] | Same permissions table as the sync call; server-sent events |
| [Copilot APIs — Retrieval API overview][retrieval-overview] | Licence text, pay-as-you-go preview, 25-result and 200-per-hour limits |
| [Copilot APIs — Search API overview][search-overview] | Licence text, OneDrive-only scope |
| [Microsoft Graph — API overview (beta)][graph-beta-overview] | Absence check: no Copilot entries in the body text |
| [Copilot APIs — Retrieval API][retrieval-api] | v1.0 and beta paths, delegated-only permissions, response shape |
| [Copilot APIs — Search API][search-api] | Beta path, OneDrive only, delegated-only |
| [Copilot APIs — Usage reports API][copilot-usage-reports-api] | `Reports.Read.All`, delegated and application |
| [Copilot APIs — List packages][copilot-packages-list] | `CopilotPackages.Read.All`, Agent 365 licence |
| [Copilot APIs — navigation tree (toc.json)][copilot-apis-toc] | Titles of the API reference groups; absence check |
| [Microsoft 365 Copilot APIs terms of use][copilot-apis-terms] | 3(b)(12), (13), (18) |
| [Copilot Studio — Copilot Credits and messages][studio-billing] | Footnote 1: "No charge" only under the licensed user's identity |
| [MCP and API plugins for declarative agents][plugins-overview] | How Copilot calls your MCP server or API |
| [GitHub changelog — Copilot CLI Microsoft Entra sign-in (2026-11-17)][copilot-cli-entra] | Public preview, Microsoft 365 licence path, Windows and macOS |
| [GitHub Docs — Authenticate Copilot CLI][copilot-cli-auth] | Entra prerequisites; features lost without GitHub sign-in |
| [Microsoft Graph — aiInteractionHistory: getAllEnterpriseInteractions][interaction-export-api] | App-only, read-only compliance export |
| [Microsoft 365 Copilot pricing — Enterprise][m365-copilot-pricing] | Pricing pointer only, no figures reproduced |
| [Work IQ general availability][work-iq-ga] | GA date, licensing model, "illustrative"-labelled pricing examples |
| [Copilot Cowork — application card][cowork-app-card] | Models, approvals, custom skills, plugins |
| [Copilot Cowork — what's new][cowork-whats-new] | GA date, model timeline, Edge local browsing, usage-based billing, MCP apps |
| [Copilot Cowork — Research Preview announcement][cowork-announce-blog] | Claude Cowork technology integration, sandboxed cloud execution |
| [Copilot Cowork — now available in Frontier][cowork-frontier-blog] | Frontier availability date |
| [Copilot Cowork — GA announcement][cowork-ga-blog] | GA model list, PayGo credit rate, vendor cost comparison |
| [The new Copilot: Home, Code and Autopilot][new-copilot-blog] | Autopilot/Scout rename, Managed Runtime preview, UBB models |
| [Copilot Studio blog — Copilot Managed Runtime][managed-runtime-blog] | David Blyth, 2026-09-25: Managed Runtime host and SDK "introduced in public preview" |
| [Use Copilot Code (Frontier)][code-use] | Local/cloud execution, Managed Runtime publishing |
| [Copilot Code — application card][code-app-card] | Model list (Claude + GPT), subprocessor posture, entitlement metering |
| [What is Copilot Managed Runtime][managed-runtime-overview] | Four build paths, apps-not-agents framing; "remains generally available" and the CLI-only projects preview (read 2026-12-23) |
| [Copilot Managed Runtime overview for admins][managed-runtime-admin] | Entra ID, default governance, enablement defaults by path |
| [Security and governance in the Managed Runtime][managed-runtime-security] | Sandboxed iframe; build sandbox, push-time secret scanning and share-link scope (read 2026-12-23) |
| [Copilot Managed Runtime licensing FAQ][managed-runtime-licensing-faq] | Credit rate, harness rename, build/run billing split |
| [Set up Copilot Managed Runtime for Lovable][managed-runtime-lovable] | Lovable relation, consent, two environment settings |
| [Copilot Managed Runtime default governance settings][managed-runtime-governance] | Default environment group, allow lists, sharing, CSP |
| [Roles and responsibilities][managed-runtime-roles] | Manage vs read-only roles, billing roles |
| [View and oversee apps across your tenant][managed-runtime-inventory] | All apps inventory, Block vs Delete |
| [Monitor the health of apps][managed-runtime-monitoring] | Preview metrics, aggregation, Application Insights |
| [Manage security and compliance][managed-runtime-security-compliance] | Managed Environment, security group, Purview audit |
| [Manage licensing and Copilot Credits][managed-runtime-licensing-credits] | Run licence rules, baseline policy, overlap rules |
| [Copilot Managed Runtime admin FAQ][managed-runtime-faq] | Personal environments, routing, Cowork files |
| [Copilot Managed Runtime architecture][managed-runtime-architecture] | Host responsibilities, Git source of truth |
| [Use the Microsoft Copilot harness with prompt agents][foundry-copilot-harness] | Foundry harness definition, tools, skills |
| [Hosted agents in Foundry Agent Service][foundry-hosted-agents] | Hosted-agent definition, no "managed runtime" phrase, no stated GA |
| [Microsoft Foundry Agent Service (product page)][foundry-agent-service-product] | Marketing-page "managed runtime" wording for hosted agents |
| [Declarative agents for Microsoft 365 Copilot][da-overview] | Definition, build tools, MCP-based tools |
| [Compare declarative and custom engine agents][da-agents-overview] | Hosting model for both agent types |
| [Declarative agent manifest schema 1.9][manifest-1-9] | 15 capabilities, Fabric, `agent_skills`, availability categories |
| [Code interpreter capability for declarative agents][da-code-interpreter] | Sandboxed Python execution, session-only downloads |
| [Set up your development environment for a Microsoft 365 Copilot plugin][da-prerequisites] | Per-capability licensing table, usage billing scope |
| [Custom engine agents for Microsoft 365][cea-overview] | Custom engine agent definition, manifest 1.21+ |
| [What is Researcher Agent in Microsoft Copilot?][researcher-agent] | Researcher definition |
| [Microsoft Copilot Researcher agent frequently asked questions][faq-researcher] | 25-query cap, data sources, Claude selectability, admin blocking, Analyst |
| [Researcher with Computer Use admin configuration][researcher-computer-use] | Virtual computer, admin scoping, URL allow/block lists |
| [Use Claude with Researcher in Microsoft 365 Copilot][claude-researcher-support] | Claude model support, admin enablement |
| [What is the Microsoft 365 Agents SDK][m365-agents-sdk] | AI-agnostic framework, supported languages |
| [Microsoft Agent 365 SDK overview][agent365-sdk] | "Doesn't build agents", Claude Agent SDK peer listing, Claude tooling package; OpenTelemetry Distro move, Frontier-only mailbox and notifications (read 2026-12-03) |
| [Agents admin guide for Microsoft 365][agent-store-admin] | Agent Store definition |
| [Microsoft Copilot blog — Ignite 2026 (2026-11-17)][ignite-2026-blog] | Announced GA of Copilot Managed Runtime and Home, Copilot Code GA "in the coming weeks," Autopilot rolling out to Frontier |
| [Frontier program][frontier-program], [Frontier features][frontier-features] | Enrolment paths; partial and stale feature index |
| [Autopilot (Frontier) overview][autopilot-docs] (short link aka.ms/autopilot-documentation) | Preview status, identity, oversight, skills and plugins, difference from Cowork and Code |
| [Ways to extend Microsoft 365 Copilot][ext-overview] | Plugin versus build-into-your-app paths, connector kinds, plugin catalog |
| [Copilot UX components overview][spfx-copilot-overview], [develop and deploy][spfx-copilot-deploy], [SPFx 1.24.0 release notes][spfx-1-24-release] | GA date, `.sppkg` packaging, App Catalog deployment, licence, GA limits |
| [Agent Builder][agent-builder], [Agent Builder vs Copilot Studio][agent-builder-vs-studio], [Copilot Studio overview][studio-overview] | Who builds what; snapshot copy; app creation in preview |

[eudb-subprocessor]: https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor
[copilot-apis-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/copilot-apis-overview
[work-iq-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/
[studio-memory]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/memory-overview
[chat-api]: https://learn.microsoft.com/microsoft-365/copilot/extensibility/api/ai-services/chat/copilotroot-post-conversations
[graph-beta-overview]: https://learn.microsoft.com/en-us/graph/api/overview?view=graph-rest-beta
[chat-api-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/chat/overview
[chat-api-chat]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/chat/copilotconversation-chat
[chat-api-stream]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/chat/copilotconversation-chatoverstream
[retrieval-api]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/retrieval/copilotroot-retrieval
[retrieval-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/retrieval/overview
[search-api]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/search/copilotroot-search
[search-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/ai-services/search/overview
[copilot-usage-reports-api]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/reports/copilotreportroot-getmicrosoft365copilotusageuserdetail
[copilot-packages-list]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/copilotpackages-list
[copilot-apis-toc]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/toc.json
[copilot-apis-terms]: https://learn.microsoft.com/en-us/legal/m365-copilot-apis/terms-of-use
[studio-billing]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management
[plugins-overview]: https://learn.microsoft.com/en-us/plugins/overview-plugins
[copilot-cli-entra]: https://github.blog/changelog/2026-11-17-github-copilot-cli-adds-microsoft-entra-sign-in-as-a-preview
[copilot-cli-auth]: https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/authenticate-copilot-cli
[interaction-export-api]: https://learn.microsoft.com/en-us/graph/api/aiinteractionhistory-getallenterpriseinteractions
[m365-copilot-pricing]: https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise
[work-iq-ga]: https://www.microsoft.com/en-us/licensing/news/work-iq-general-availability
[cc-skills-doc]: ../../cc-native/agents-skills/CC-skills-adoption-analysis.md
[cowork-app-card]: https://learn.microsoft.com/en-us/copilot/cowork/responsible-ai/copilot-cowork-application-card
[cowork-whats-new]: https://learn.microsoft.com/en-us/copilot/cowork/whats-new
[cowork-announce-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/03/09/copilot-cowork-a-new-way-of-getting-work-done/
[cowork-frontier-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/03/30/copilot-cowork-now-available-in-frontier/
[cowork-ga-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/06/16/copilot-cowork-is-now-generally-available/
[new-copilot-blog]: https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/
[managed-runtime-blog]: https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-where-you-want-run-with-confidence-now-microsoft-hosts-and-manages-the-code-created-by-copilot/
[code-use]: https://learn.microsoft.com/en-us/copilot/code/use-code
[code-app-card]: https://learn.microsoft.com/en-us/copilot/code/responsible-ai/copilot-code-application-card
[managed-runtime-overview]: https://learn.microsoft.com/en-us/copilot/managed-runtime/overview
[managed-runtime-admin]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/?view=o365-worldwide
[managed-runtime-security]: https://learn.microsoft.com/en-us/copilot/managed-runtime/managed-runtime-security-governance
[managed-runtime-licensing-faq]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-faq?view=o365-worldwide
[managed-runtime-lovable]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/configure-lovable?view=o365-worldwide
[managed-runtime-governance]: https://learn.microsoft.com/en-us/copilot/managed-runtime/admin/apps/governance
[managed-runtime-roles]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/roles-responsibilities?view=o365-worldwide
[managed-runtime-inventory]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/inventory?view=o365-worldwide
[managed-runtime-monitoring]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/visibility-monitoring?view=o365-worldwide
[managed-runtime-security-compliance]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/security-compliance?view=o365-worldwide
[managed-runtime-licensing-credits]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-credits?view=o365-worldwide
[managed-runtime-faq]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/faq-about-apps?view=o365-worldwide
[managed-runtime-architecture]: https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/architecture?view=o365-worldwide
[foundry-copilot-harness]: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness
[foundry-hosted-agents]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents
[foundry-agent-service-product]: https://azure.microsoft.com/en-us/products/ai-foundry/agent-service
[da-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-declarative-agent
[da-agents-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview
[manifest-1-9]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-manifest-1.9
[da-code-interpreter]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/code-interpreter
[da-prerequisites]: https://learn.microsoft.com/en-us/plugins/prerequisites
[cea-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-custom-engine-agent
[researcher-agent]: https://learn.microsoft.com/en-us/copilot/manage/researcher-agent
[faq-researcher]: https://learn.microsoft.com/en-us/copilot/manage/faq-researcher
[researcher-computer-use]: https://learn.microsoft.com/en-us/copilot/manage/researcher-agent-computer-use
[claude-researcher-support]: https://support.microsoft.com/en-us/microsoft-365-copilot/use-claude-with-researcher-in-microsoft-365-copilot
[m365-agents-sdk]: https://learn.microsoft.com/en-us/microsoft-365/agents-sdk/agents-sdk-overview
[agent365-sdk]: https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk
[agent-store-admin]: https://learn.microsoft.com/en-us/microsoft-365/copilot/agent-essentials/m365-agents-admin-guide
[entra-ca-agents]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities
[entra-ca-agent-id]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id
[cowork-models]: https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
[m365-copilot-service-desc]: https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-copilot
[ignite-2026-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
[cowork-overview]: https://learn.microsoft.com/en-us/copilot/cowork/
[frontier-features]: https://www.microsoft.com/en-us/copilot/resources/frontier-features
[frontier-program]: https://www.microsoft.com/en-us/copilot/resources/frontier-program
[autopilot-docs]: https://learn.microsoft.com/en-us/copilot/autopilot/overview
[ext-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview
[spfx-copilot-overview]: https://learn.microsoft.com/en-us/sharepoint/dev/spfx/copilot/overview-copilot-apps
[spfx-copilot-deploy]: https://learn.microsoft.com/en-us/sharepoint/dev/spfx/copilot/development-and-deployment
[spfx-1-24-release]: https://learn.microsoft.com/en-us/sharepoint/dev/spfx/release-1.24.0
[agent-builder]: https://learn.microsoft.com/en-us/plugins/agent-builder
[agent-builder-vs-studio]: https://learn.microsoft.com/en-us/plugins/copilot-studio-experience
[studio-overview]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio
