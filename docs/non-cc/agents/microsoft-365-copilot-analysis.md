---
title: Microsoft 365 Copilot Analysis — SharePoint Skills, Copilot Studio, Work IQ, Agent 365
purpose: First-party fact-check and practitioner how-to for the Microsoft 365 Copilot ecosystem, from SharePoint Skills and Copilot Studio to Agent 365, Cowork and Researcher.
created: 2026-10-21
updated: 2026-12-29
status: assess
---

**Details:** Covers four separately versioned products from the original 2026-10-21 pass — Copilot
in SharePoint, Microsoft Copilot Studio, Work IQ, and Microsoft Agent 365 — each at its own
GA/preview stage; no single version string applies to "Microsoft 365 Copilot" as a whole. A separate
[Training and certification](#training-and-certification) section, added 2026-11-12, covers the
agent-relevant Microsoft credentials. The later passes have their own docs since 2026-12-03: the six
products from the 2026-11-12 pass (Copilot Cowork, the new Copilot (Home/Copilot Code/Autopilot),
Copilot Managed Runtime, declarative agents, Researcher/Analyst, and the build-path SDKs) are in
[microsoft-365-copilot-agents-analysis.md](microsoft-365-copilot-agents-analysis.md), and the
2026-11-18 Microsoft agent stack (the three Frontier programs, the "What each name is" table and the
Licences table) is in [microsoft-agent-stack-analysis.md](microsoft-agent-stack-analysis.md). See
[Timeline](#timeline) below.

> **Disambiguation.** "Microsoft 365 Copilot" (this doc) is a third, unrelated "Copilot" brand —
> not GitHub Copilot CLI and not the GitHub Copilot coding agent, which are disambiguated from
> each other in [github-copilot-cli-analysis.md](github-copilot-cli-analysis.md) and in the
> Backlog status section of [../README.md](../README.md). Inside the Microsoft 365 Copilot family
> itself, this doc also treats **Copilot in SharePoint**, **Microsoft Copilot Studio**, **Work
> IQ**, **Microsoft Agent 365**, **Copilot Cowork**, **Copilot Code**, and **Autopilot** as
> separate products on separate timelines — not one undifferentiated "Copilot." **Microsoft
> Copilot Cowork is also not Anthropic's Claude Cowork**: Microsoft's own announcement states it
> "integrated the technology behind Claude Cowork into Microsoft 365 Copilot" [cowork-announce-blog],
> but ships Cowork as its own separately branded, separately governed, separately priced product —
> see [Microsoft Copilot Cowork](microsoft-365-copilot-agents-analysis.md#microsoft-copilot-cowork-ga-june-2026).

## TL;DR

- Most claims tested held up under a first-party challenge pass: of 85 Microsoft
  365 Copilot-ecosystem claims tested against vendor documentation, 47 were fully supported and
  24 were partly right (true core, wrong or unconfirmed detail). Only 3 were flatly wrong, and 11
  could not be settled either way — absent from the pages checked, or sourced only to non-vendor
  coverage. See [Results](#results).
- "Skills" names at least two different shipped things — Copilot-in-SharePoint Skills and custom
  skills in declarative agents — plus a third, unrelated document-generation feature often cited
  alongside them. Conflating any two of the three produces wrong claims. See
  [Two things called "skill"](#two-things-called-skill-and-one-feature-often-paired-with-them).
- Microsoft Agent 365 is the emerging single governance control plane for agents, but SharePoint's
  own Skills documentation never mentions it — no registry entry, no lifecycle action, governed
  only by ordinary file permissions. See
  [Governance](#governance-agent-365-covers-agents-not-sharepoint-skills).
- Since 2026-12-09 only Claude Opus 5.5 and Sonnet 5.5 can run inside the EU Data Boundary, and
  only when an admin picks "Models hosted within the EU"; other Claude models stay outside it, and
  tenants that enabled Claude earlier start on "within and outside the EU". Claude's own hosting on
  Microsoft Foundry has no EU-region deployment type — gaps on both sides of this integration,
  stated here without favoring either vendor. The same day the "apps only" option was retired, and
  tenants that never chose an option now have Claude enabled for all users. See
  [Residency](#residency-only-two-claude-models-in-the-eu-data-boundary-claude-on-foundry-has-no-eu-data-zone-either).
- Claude's contractual relationship to this family is not one thing: three different postures
  apply depending on path (Microsoft Foundry, standard Microsoft 365 Copilot subprocessor models,
  or opt-in "Data Retention" models), and two Microsoft encryption options point in opposite
  directions for Copilot access. See
  [Claude's contractual posture](#claudes-contractual-posture-across-this-family) and
  [Encryption](#encryption-customer-key-vs-double-key-encryption).
- Publishing an agent out of Microsoft Foundry into Microsoft 365 Copilot's chat surface moves
  that agent's data under the receiving surface's own compliance terms, not Foundry's. See
  [Outside-in control](#outside-in-control-publishing-moves-the-compliance-boundary).

## Scope

As of **2026-10-21** for the original 85-claim pass below. Covers: Copilot in
SharePoint (Skills, structured document generation), Microsoft Copilot Studio (model selection,
knowledge sources, tools, MCP, agent flows), Work IQ, Microsoft Agent 365 (registry, governance,
licensing, APIs), the EU Data Boundary/Flex Routing/Multi-Geo residency story, Microsoft Foundry
facts that intersect with this family (structured outputs, workflow retirement, publishing an agent
into Copilot), and adjacent SharePoint/Power Automate automation mechanics (Rules, Quick Steps,
triggers, approvals, connectors). Also covers Claude's contractual posture and an encryption
trade-off (Customer Key vs. Double Key Encryption) where they intersect with this family, eight
recurring operational/automation scenarios assessed against the same vendor documentation, a
numbers-free pointer to each surface's current pricing page. The 2026-11-12 pass (Microsoft Copilot
Cowork, the new Copilot, Copilot Managed Runtime, declarative agents, Researcher and Analyst, and the
Microsoft 365/Agent 365 SDKs and Agent Store) is in
[microsoft-365-copilot-agents-analysis.md](microsoft-365-copilot-agents-analysis.md); the 2026-11-18
pass (computer-using agents incl. Project Opal, the Frontier program, Agent Builder, Foundry Agent
Service and the Microsoft IQ grounding layers) is in
[microsoft-agent-stack-analysis.md](microsoft-agent-stack-analysis.md).

**Explicitly out of scope here:** the open Agent Skills specification itself and coding-agent
comparisons (Claude Code, Codex CLI) — see [CC-skills-adoption-analysis.md][cc-skills-doc].

## Method

Claims entering this pass came from unverified secondary input — a product description and a
practitioner how-to guide covering hands-on setup and governance steps. Neither is treated as a
source: each statement in them is an unverified **claim**, not evidence. Each claim was run through a
challenge pass: fetch the vendor's own current documentation directly, quote the load-bearing
sentence verbatim with the page's own displayed date, and assign two independent labels.

**Bucket** — how the check went:

- `checked` — a vendor page was fetched and the claim judged against it
- `checked-absent` — the exact wording was actively searched for on a vendor page and not found
  there; this is **absence, not refutation**
- `secondary-only` — no first-party vendor confirmation exists at all; any corroboration is
  non-vendor (community, consultancy, or administrative-mirror) coverage
- `not-checked` — no attempt was made, usually because the claim was low-novelty or an
  in-session-only observation
- `blocked` — a cited resource was inaccessible to the research session (unused in this subset)

**Verdict** — whether the claim held up: `refuted`, `partly`, `unverifiable`, or `supported`.

A small adversarial second read corrected three rows. The underlying vendor quotes were never in
dispute — only which direction of the claim they had been tested against — so all three are
presented below in their confirmed, positive framing: Copilot Studio's bring-your-own-model
feature explicitly excludes the GPT-5 family (see [Timeline](#timeline)); publishing a
Foundry-hosted agent into Microsoft 365 Copilot moves its data under Microsoft 365's own
compliance terms (see [Outside-in control](#outside-in-control-publishing-moves-the-compliance-boundary));
and Microsoft Foundry documents a dedicated non-generative decision model (covered in
[system-1-decision-models-landscape.md § Microsoft-Decision-1](../reference/system-1-decision-models-landscape.md#microsoft-decision-1-microsoft-foundry),
not repeated here). A second, later adversarial pass on this same evidence base tightened a
further set of rows toward the vendor's exact wording — most visibly the Agent 365/SharePoint
Skills non-coverage framing, the Flex Routing default-on cutover, and the Package Management
API's licence-and-preview split, all reflected in the sections below — without changing any
verdict or bucket.

## Results

This fact-check pass covered **85 claims specific to the Microsoft 365 Copilot ecosystem**. Claims
about the open Agent Skills specification and coding-agent parity from the same input are covered
in [CC-skills-adoption-analysis.md][cc-skills-doc] instead.

**The 85 Microsoft 365 Copilot-ecosystem claims below, by verdict and bucket:**

| Verdict | checked | not-checked | checked-absent | secondary-only | **Total** |
|---|---|---|---|---|---|
| refuted | 3 | — | — | — | **3** |
| partly | 24 | — | — | — | **24** |
| supported | 47 | — | — | — | **47** |
| unverifiable | — | 2 | 6 | 3 | **11** |
| **Total** | **74** | **2** | **6** | **3** | **85** |

The three in-scope claims that were flatly wrong: a claim that Microsoft's Agent Framework SDK and
Foundry portal don't support structured, schema-constrained outputs is wrong — the SDK supports it
via a `ResponseFormat` property [agent-framework-structured-outputs], and the Foundry workflow designer
lets an agent step return output in a **JSON Schema** text format [foundry-workflow]; a claim that two distinct Microsoft 365 billing
products (Copilot Credits and a separate pay-as-you-go product) share the same spending-cap
behavior is also wrong — they are two different features on two different documentation pages
[credits-overview]; and a tenant-configuration-monitoring capability for Entra (sometimes called
UTCM/TCM) does have first-party documentation (see [Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)
for why that one is also a case study in "not found" versus "refuted").

## Key Findings

### Skills boundary: what Copilot-in-SharePoint Skills can and cannot do

- Skills "can't connect to external systems or execute custom code. A skill can only perform
  actions the user already has permission to do and doesn't expand access or introduce new
  capabilities beyond what Copilot in SharePoint provides" [sp-skills] — confirmed for both
  personal and site skills.
- A skill is either auto-selected by a matching request, or invoked explicitly by name
  [sp-skills].
- Personal skills are available to their owner across SharePoint sites; site skills are scoped to
  their one associated site; neither type is automatically tenant-wide [sp-skills].
- The vendor's September 2026 product blog confirms reuse — "Create a personal skill once and use
  it across all your SharePoint sites." — and an evaluation step: "You can see whether a change
  actually improves quality before you share the skill more broadly." [sp-whats-new-2026-09]. How a
  personal skill is shared is not documented.
- A community catalog of ready-made skill folders exists ([pnp/sharepoint-skills][pnp-skills],
  MIT, PnP community; the repository calls itself "not official Microsoft documentation"). The GA
  announcement lists a "SharePoint skills library" among its resources, but its link target could
  not be read, so whether the two are the same is **unconfirmed** [sp-ga-2026-09-25].
- Skills run on a model Microsoft chooses: "Copilot in SharePoint currently runs on a
  Microsoft-managed reasoning model from OpenAI. Microsoft selects and manages the model, and the
  specific model might change over time" — and "You don't need to configure a model to use Copilot
  in SharePoint" [sp-get-started]. Unlike Copilot Studio, there is no model choice here, so none of
  the Claude/residency detail below applies to SharePoint Skills themselves.
- The documented skills panel has three categories — personal, site, and built-in. The word
  "enterprise" does not appear anywhere on the canonical documentation page, re-checked on two
  separate fetches: a fourth "enterprise" category sometimes claimed is not documented.
- Built-in lifecycle skills help with "creating, checking, and improving skills," and the vendor
  names exactly one of them explicitly ("Create skill"); no fixed public roster confirms literal
  identifiers like `init` beyond that [sp-skills]. Re-checked 2026-12-03: the page still names only
  "Create skill" and points to the chat command instead: "To view the built-in skills currently
  available, enter `/skills` in the Copilot in SharePoint chat" [sp-skills].
- **Owner-tenant observation, not documentation (2026-10-20).** In one owner tenant, the Agent
  Assets library UI showed a `Plans/` folder, a `Skills/` folder and a `SHAREPOINT.md` file. In the
  same session Copilot's chat answer listed built-in skills named `check-skills`, `init`,
  `sharepoint-automation` and `improve-skill`; that list is model output, not a Microsoft
  statement. None of these names, the `Plans/` folder or `SHAREPOINT.md` was found on the Learn
  pages read 2026-12-03. The UI observation is one tenant on one day; it does not upgrade the
  `secondary-only` planning-artifact or context-file items under
  [What We Did Not Check](#what-we-did-not-check).
- Governance is standard SharePoint file governance only: permissions, retention, sensitivity
  labels, and auditing apply to skill files the same way they apply to any other library content.
  Site owners get a settings panel, and there is no tenant-level admin switch for skills (the page says there are "no separate admin controls to turn skills on or off"), but site owners can enable or disable individual site skills under Settings > Site skills (checked 2026-11-26)
  [sp-skills] [sp-get-started].
- The vendor's documented display name and conceptual path both use a space — the "Agent Assets"
  library, at `/Agent Assets/Skills/<skill-name>/SKILL.md`. The literal browser/REST URL segment
  for that library is **not documented anywhere** on the vendor's page. Confirm the real
  addressable segment against a live tenant before hard-coding either the spaced or unspaced
  form — this is undocumented, not confirmed either way.
- A site skill in this mechanism is a Markdown `SKILL.md` in a per-skill folder; the page also mentions replacing a skill's "package" and a Versions tab, but documents no
  `scripts/`-style package directories (checked 2026-11-26). That is a real contrast with the open Agent Skills specification's optional
  `scripts/`/`references/`/`assets/` package directories (covered separately in
  [CC-skills-adoption-analysis.md][cc-skills-doc]) — Microsoft's own skill documentation is simply
  silent on any such structure for this specific feature, not inconsistent with it.

### Two things called "skill" (and one feature often paired with them)

Microsoft ships at least two separate things called a "skill" inside this family, plus a third
feature that regularly gets cited alongside them but is not a skill at all:

1. **Copilot in SharePoint Skills** — personal and site skills, written as a markdown file under
   a site's Agent Assets library. The Copilot in SharePoint product's own general availability
   rollout begins 2026-09-30 [sp-get-started]; a separate per-item roadmap feed for this same
   Skills capability specifically states GA May CY2026 [rm-sp-custom-skills] — two separately
   documented milestones, neither presented here as derived from or superseding the other. The GA
   announcement (2026-09-25) adds the licence position: "Included with your Microsoft 365 Copilot
   license: The everyday work capabilities customers have been using throughout preview remain
   included", naming "building reusable skills your teams can share" among them
   [sp-ga-2026-09-25]. This is the mechanism covered above.
2. **Custom skills in declarative agents** — a separately named feature for agents built with
   Agent Builder, Agents Toolkit, or Copilot Studio-style declarative agents. As of this pass, the
   only material describing a general-availability rollout by a specific date is a non-vendor
   mirror of an internal messaging post. No vendor documentation page and no vendor roadmap-feed
   entry names this specific feature-and-date combination, and — well past the claimed completion
   window — there is still no first-party confirmation it actually finished rolling out. Treat any
   "custom skills in declarative agents is GA" claim as **unconfirmed** until a vendor page says so
   directly.
3. **Structured document generation** — not a "skill," but a Word-template-to-form-to-document
   renderer that gets cited alongside Skills in capability claims about the product. A claim that
   "Copilot in SharePoint has no saved workflow mechanism and no document-template renderer" is
   wrong on both counts: Skills turns a repeatable workflow into a reusable saved asset, and
   Structured document generation renders completed documents from `.docx` templates and submitted
   form values. Only its three automation-connector actions (form submitted, get form metadata,
   generate document from form) are preview-labelled — the feature itself is not
   [sp-doc-gen].
4. **Cowork custom skills** — a `SKILL.md`-based mechanism inside Microsoft Copilot Cowork, a
   different Microsoft 365 Copilot surface entirely (see
   [Microsoft Copilot Cowork](microsoft-365-copilot-agents-analysis.md#microsoft-copilot-cowork-ga-june-2026)): up to 50
   user-authored skills at `Documents/Cowork/skills/{name}/SKILL.md` [cowork-app-card].
5. **Microsoft Foundry's Copilot harness skills** — versioned Foundry resources attached to a
   prompt agent's definition, unrelated to Microsoft 365 Copilot entirely (see
   [Microsoft Copilot Managed Runtime](microsoft-365-copilot-agents-analysis.md#microsoft-copilot-managed-runtime-preview))
   [foundry-copilot-harness].

Five different things now carry the word "skill" across the Microsoft Copilot family as of this
pass. None of the five is interchangeable with another; each is covered in its own section of this
doc, and only items 1 and 2 above share any naming-conflation risk with each other.

**Update (2026-11-12).** The *mechanism* behind item 2 is now vendor-documented, separately from
the GA-by-date claim above, which remains unconfirmed. Declarative agent manifest schema 1.9
(2026-09-30, updated 2026-10-22) adds a top-level `agent_skills` property — "[a] list of objects that
reference skill directories containing a `SKILL.md` file," capped at eight entries — and states
that "Agent Skills follow the Agent Skills standard, which provides a standardized way to define
and package capabilities that agents can use" [manifest-1-9]. That is the open specification
covered in [CC-skills-adoption-analysis.md][cc-skills-doc], not a Microsoft-only format; SharePoint
Skills' own documentation (item 1 above) is silent on that standard, a further point of difference
between items 1 and 2, not similarity. The manifest page gives the `agent_skills` element no preview
marker — unlike the manifest's own Worker agent object, several sections earlier on the same page,
explicitly flagged "This capability is in preview" [manifest-1-9] — a pattern consistent with, but
not itself a stated claim of, general availability. **This resolves what the mechanism is; it does
not resolve the GA-by-date claim**, which still has no vendor page naming both the specific feature
and a specific completion date. See
[Declarative agents](microsoft-365-copilot-agents-analysis.md#declarative-agents) for the full manifest 1.9 capability list.

### Governance: Agent 365 covers agents, not SharePoint skills

- Microsoft Agent 365 reached general availability for the commercial segment on a per-user basis
  on 2026-05-01 ([agent365-overview]; the GA blog of that day: "General availability starts today
  for Agent 365." [agent365-ga-blog]; roadmap feed [RM558448][rm-agent365] gives only "May
  CY2026") and now provides one registry and one set of lifecycle actions (approve, block, delete,
  pin, reassign owner) across Copilot Studio agents, Foundry agents, Agent Builder agents,
  SharePoint-type declarative agents, Agents Toolkit agents, and synced third-party agents. The
  same blog prices it: "available in Microsoft 365 E7 or standalone at USD15 per user per month"
  (read 2026-12-03) [agent365-ga-blog].
- **Claude Code discovery: announced at GA, now listed.** The GA blog said local agents are
  discovered through Defender and Intune "starting with OpenClaw and expanding soon to other widely
  used agents like GitHub Copilot CLI and Claude Code" [agent365-ga-blog]. Current status, with
  Defender's other Agent 365 integrations: [Agent 365 end to end](microsoft-agent-stack-analysis.md#how-the-products-depend-on-each-other-2026-12-03).
- **Connected platforms (registry sync):** per the connected-platforms page (ms.date 2026-11-05,
  read 2026-12-03), the registry can sync agents from Amazon Bedrock, Google Vertex AI, Salesforce
  Agentforce, Databricks Genie, Anthropic Claude Managed Agents, Oracle GenAI Agents and Snowflake
  Cortex. Connections are read-only, sync is manual only, and credentials are key-based only
  [a365-connected-platforms]. The Claude Managed Agents connector "is a preview feature", per its
  own page (ms.date 2026-09-28, read 2026-12-03) [a365-connected-claude]; the Anthropic side is in
  [CC-managed-agents-analysis.md](../../cc-native/agents-skills/CC-managed-agents-analysis.md). Observability is listed
  as "Coming soon" for Oracle and Snowflake, and a note on the page says Databricks Genie
  observability "is available through the Frontier program"; registry sync carries no Frontier
  note [a365-connected-platforms]. Third-party agent observability as a whole (Bedrock, Vertex AI,
  Claude Managed Agents, Agentforce and Genie) is a Frontier preview feature, per its own page
  (ms.date 2026-09-28, read 2026-12-03) [a365-third-party-obs].
- **SharePoint's own Skills documentation never mentions Agent 365, Entra Agent ID, or any
  centralized registry.** It states plainly: "There are no separate admin controls to turn skills
  on or off" [sp-skills] — no Agent 365 registry entry, no Entra identity, no block/approve
  action; governance is limited to ordinary SharePoint file permissions. **This is the Skills
  page's own documented silence on Agent 365, not a stated exclusion by either page** — the
  governs-agents-not-skills framing above describes what is and isn't covered, not a claim that
  either vendor page says skills are excluded. The Agent 365 Tools page lists skills as a tool
  type but does not mention SharePoint skills ([Agent 365 end to end](microsoft-agent-stack-analysis.md#how-the-products-depend-on-each-other-2026-12-03)).
- The bring-your-own remote-tool-server registry — the mechanism that *does* unify Copilot
  Studio's MCP story — is itself preview, gated behind the Agent 365 licence, and **explicitly**
  excludes Azure AI Foundry and Microsoft 365 Declarative Agents as supported client surfaces
  during preview (this one is a stated exclusion, unlike the SharePoint Skills non-coverage
  above). Copilot Studio, Visual Studio Code, Claude Code, and GitHub Copilot CLI are the
  supported clients [byo-mcp].
- A narrower, related surface — the Package Management API for listing, updating, blocking,
  unblocking, and reassigning installed apps/agents — has unlabelled (GA-shaped) read operations
  (list/get) and explicitly preview-labelled write operations (update, block, unblock, reassign),
  and requires the Agent 365 licence for **every** operation, including the reads [package-api]
  (roadmap feed [RM502875][rm-package-api]).
- The legacy beta Microsoft Graph agent-registry API documented no licence requirement of its
  own; starting May 2026 it is being replaced by the Agent-365-branded registry API, which does
  require the licence — a real narrowing of who can reach programmatic agent inventory without it
  [agent-registry-beta].
- A separate Entra tenant-configuration-monitoring capability (sometimes called UTCM/TCM) does
  have first-party documentation and public-preview service-principal (app-only) authentication —
  contrary to an earlier internal pass of this same research effort concluding no such page
  existed. A direct example of "not found" meaning "we didn't look hard enough yet," not "doesn't
  exist" [utcm-setup].
- Administrators must explicitly choose, at usage-based billing policy setup, between "don't
  limit monthly spending" and "limit monthly spending" — no default *numeric* spending limit
  exists on the activation page itself, only a preconfigured default billing *method*
  [credits-setup]. Separately, newly released consumptive services are auto-enrolled into that
  default policy unless an administrator changes it [credits-overview] — a silent-by-default
  exposure worth tracking alongside the registry gaps above.
- **Residency for Agent 365 observability is documented (read 2026-12-03).** An earlier pass of
  this doc said no Agent 365 page stated it; that was wrong. The Learn page "Data handling, data
  residency, and compliance in Agent 365 observability" (ms.date 2026-10-20) says "Agent 365
  honors EU Data Boundary (EUDB) commitments." Observability content is stored in the tenant's
  default geography; some service-generated data may be replicated to the EU (for EU tenants) or
  the US; Advanced Data Residency is not supported; observability data is kept for 30 days
  [a365-data-residency]. The page covers observability data; it is not a residency statement for
  every Agent 365 feature.

### Lockdown limits: what an admin cannot switch off

- **Copilot Studio authoring is not blockable by group alone.** The "Copilot Studio authors"
  setting "is designed to grant access to users in the specified security group in a
  pay-as-you-go licensing scenario. It doesn't automatically revoke access from other users." A
  block needs all three conditions, the third being "The user doesn't have a Microsoft 365 Copilot
  license." [studio-authors-access] — so Microsoft 365 Copilot licensees keep authoring access.
- **Default environment:** "All licensed users have the environment maker role", with security
  described as "Limited control" [pp-environments].
- **Agent Builder:** the admin center's agent settings page lists seven settings; none of them
  restricts *creating* agents, and "Sharing control only applies to agents built with Microsoft
  Copilot Agent Builder" [agent-settings]. No creation switch was found — not found, not refuted.
- **Agent Assets library:** "created and managed by the product and can't be deleted" [sp-skills];
  restricting who edits it is ordinary SharePoint permission work.

### Tracking changes: which channels have a feed

| Channel | RSS | iCal | Documented alternatives | Source |
|---|---|---|---|---|
| Message center | not documented | not documented | e-mail digest ("a weekly digest of services you select"), one-way Planner sync, Graph `serviceAnnouncement` (JSON) | [message-center], [mc-planner-sync], [service-comms-api] |
| Service health | not documented | not documented | per-tenant e-mail notifications, Graph service communications API (JSON) | [service-health], [service-comms-api] |
| Microsoft 365 Roadmap | **yes** — full-roadmap RSS 2.0 feed, plus per-item feeds (`RoadmapFeatureRSS/<id>`) | not documented | — | [roadmap-rss] |

"Not documented" means no mention in the vendor's pages for that channel, checked 2026-10-22; it
does not prove absence. The vendor's product blog (Tech Community) blocks automated page fetches
but serves the same posts through its board RSS feed.

### Residency: only two Claude models in the EU Data Boundary; Claude-on-Foundry has no EU Data Zone either

- **Since 2026-12-09, two Claude models can run inside the EU Data Boundary** (page dated
  2026-12-23, read 2026-12-29): "As of December 9, 2026, eligible EU Data Boundary customers can
  use Claude Opus 5.5 and Claude Sonnet 5.5 models from Anthropic with processing within the EU
  Data Boundary," and "Other Claude models aren't yet covered by the EU Data Boundary processing
  commitment" [eudb-subprocessor]. Admins pick one of two settings. With "Models hosted within the
  EU", users see only those two models, but inference "may occur outside the EU Data Boundary
  during times of peak demand if flex routing is enabled"; keeping all processing inside the
  Boundary also means turning flex routing off. With "Models hosted within and outside the EU",
  every Claude model is available and processing may leave the Boundary. Tenants that enabled
  Claude before 2026-12-09 start on "within and outside the EU" [eudb-subprocessor]. The same page
  also says Claude models "are excluded from in-country processing commitments when applicable."
- Before that date the same page said Claude models in Microsoft 365 Copilot, Researcher, Copilot
  Studio, Power Platform and Copilot in Microsoft 365 apps "are currently excluded from the EU Data
  Boundary," and that EU Data Boundary and UK customers had them disabled by default (read
  2026-11-23). Neither sentence is on the 2026-12-14 read.
- Flex Routing — the feature that can send a request outside a tenant's home region — is on by
  default for eligible tenants created after 2026-03-25; for eligible tenants that existed on or
  before that date, Microsoft's own page encourages administrators to check the setting directly
  rather than assume a default one way or the other [flex-routing]. Multi-Geo tenants are outside
  the EU Data Boundary's scope entirely, even when their primary region is listed as being in the
  EU or EFTA [flex-routing].
- **The shipped change is narrower than the announcement.** A 2026-11-05 Microsoft Copilot blog
  post said that "by the end of 2026, organizations in the European Union (EU) and the European
  Free Trade Association (EFTA)" would gain a setting, "disabled by default in the EU and EFTA",
  after which "processing for these models will move into the EU Data Boundary automatically", and
  that organizations already using Claude "won't need to take any action" [eudb-euboundary-blog].
  The Learn page that describes the shipped setting limits the Boundary to Opus 5.5 and Sonnet 5.5,
  and puts tenants that enabled Claude earlier on "within and outside the EU" [eudb-subprocessor].
  It does not say processing moves automatically. The post names Chat, Copilot in Microsoft 365
  apps, Copilot Cowork and Copilot Code as the experiences Claude powers; it does not name
  Researcher or Copilot Studio.
- Copilot Studio's own per-agent model dropdown lets a maker add external models from Anthropic,
  xAI, or Mistral; in the product's regional-availability table, Anthropic's rows are tagged "GA
  (cross-geo)" in the Europe column while some other vendors' rows read plain "GA" in the same
  column [copilot-model-select].
- Turning external models on takes two switches, not one: admins must "Turn on external models in
  Power Platform admin center for the environment or the environment group" **and** "Allow access
  to each external model provider in the Microsoft 365 admin center" [copilot-model-select].
- Government clouds: "As of July 22, 2026, a setting is available in the Microsoft 365 admin
  center that allows non-federal customers in Government Community Cloud (GCC) to use Claude
  models"; Claude models "aren't available for federal customers in GCC or for any customers in
  GCC High and Department of Defense (DoD) environments" [eudb-subprocessor]. "They're also not
  available in other sovereign clouds."
- **The apps-only option is retired.** "On December 9, 2026, we retired the All users for
  Microsoft 365 apps only option" (page dated 2026-12-11, read 2026-12-14) [eudb-apps-setting].
  Tenants on that option, and tenants that "hadn't previously made any selection", are now set to
  "All users", so Claude is enabled for them; any other selection, including "No users", is kept.
  The remaining options are "All users", "No users" and "Specific users and groups". Tenants were
  told by a Message center post of 2026-11-09. Earlier reads (2026-11-23) of the two pages
  described this as an EU, EFTA and UK setting introduced on 2026-04-03, on by default for tenants
  created after 2026-03-25; the 2026-12-14 reads no longer carry those dates.
- Defaults: "Microsoft enables Claude models on by default for most customers in commercial cloud"
  [eudb-subprocessor]. The 2026-11-23 read added "(excluding EU/EFTA and UK)" and asked EU, EFTA
  and UK organizations to opt in again; the 2026-12-14 read has neither, and does not say on its own
  whether those regions are now on by default.
- **Stated here as plainly as the Microsoft-side gaps above:** Claude's own hosting on Microsoft
  Foundry has the same shape of limitation. Claude is available only in a **Global Standard** or a
  **US Data Zone Standard** deployment type on Foundry — no EU-region deployment type is listed
  for either hosting option [claude-foundry]. That is a real gap, not a Microsoft-only story. It
  does not by itself mean Claude cannot be deployed at all from an EU-based resource using a
  globally routed deployment option, but there is no EU-region-pinned deployment type to point to
  today.

### Claude's contractual posture across this family

Depending on which path a workload actually uses, Anthropic's contractual role toward Microsoft
documents three different shapes within this family. The summary below states only what each
vendor's own page documents or commits to — it is not legal advice, and a DPIA or vendor-risk
assessment should confirm the path actually in use per workload before relying on any of it:

1. **Claude via Microsoft Foundry** (either the Hosted-on-Azure or the Hosted-on-Anthropic-
   Infrastructure deployment option) — Microsoft documents that "for both hosting options,
   Anthropic is the seller and operator of Claude models in Microsoft Foundry and acts as an
   independent data processor for prompts and outputs associated with Claude models," with
   Microsoft's own Data Protection Addendum governing only billing/marketplace data, not prompts
   or outputs [claude-foundry-privacy]. The two hosting options also diverge on processing
   location: Hosted-on-Azure keeps processing on Azure infrastructure in the selected Azure
   geography; for Hosted-on-Anthropic-Infrastructure, "data might be processed outside of Azure
   including outside of your selected Azure region" [claude-foundry-privacy].
2. **Claude via Microsoft 365 Copilot, standard subprocessor models** — the same family's
   M365-side page documents that "to enable this, Anthropic has onboarded as a Microsoft
   subprocessor," with the Microsoft Product Terms and Data Protection Addendum applying "unless
   models are labeled 'Anthropic models with Data Retention'" [eudb-subprocessor]. Two of this
   family's own product application cards independently confirm the same posture for their own
   surface: Copilot Cowork's states "These models are provided to Microsoft as a subprocessor"
   [cowork-app-card] (2026-11-04), and Copilot Code's states "Anthropic models are provided to
   Microsoft as a subprocessor" [code-app-card] (2026-10-01).
3. **Claude via Microsoft 365 Copilot, opt-in "Data Retention" models** — the same page's "unless
   models are labeled 'Anthropic models with Data Retention'" clause excludes this separately
   opted-in variant from the Microsoft Product Terms and Data Protection Addendum that otherwise
   apply to posture 2, and separately documents that Anthropic, not Microsoft, "stores most inputs
   and outputs for up to 30 days before deleting them"; if Anthropic's trust-and-safety classifiers
   flag a potential Usage Policy violation, content may be kept "for up to two years and trust and
   safety classification scores for up to seven years" [eudb-subprocessor]. The page (updated
   2026-12-23) names Claude Fable 5, Claude Mythos 5 and Opus 5.6 as examples of these Data Retention
   models, which it groups as "Covered Models" (formerly Fable-class models), for internal use only. For
   "certain organizations" it says Fable models and Opus 5.6 run with Anthropic as a subprocessor under the
   Microsoft Product Terms and DPA (posture 2), with no opt-in beyond the Anthropic subprocessor setting;
   organisations not eligible for that can opt in to them through this setting [eudb-subprocessor].
   For that opt-in the page says Anthropic acts as "an independent processor", and use is subject
   to acceptance of Anthropic's Commercial Terms of Service and Data Processing Addendum (read
   2026-12-29). Copilot Cowork's own what's-new log gives a
   concrete, dated instance of this variant in practice: the preview "Claude Fable 5" model is "off
   by default; an admin turns it on in the Microsoft 365 admin center under Copilot settings," and
   "Fable 5 requires data retention, so your prompts and responses for that model are retained by
   the model provider, and Cowork shows a banner while it's selected" [cowork-whats-new]
   (2026-06-16 entry).

A direct Anthropic API relationship — outside this Microsoft-integrated family entirely — is a
fourth, separate path with its own terms and is not covered by any of the three above.

**Which posture applies is per model and per organisation, not per vendor.** The same page says "for
certain organizations, Fable models and Opus 5.6 are available with Anthropic acting as a subprocessor",
where "Anthropic doesn't retain customer content (including prompts and responses)", while "Anthropic
models with Data Retention" are "off by default for all scenarios" [eudb-subprocessor]. The same model can
therefore sit in posture 2 or 3 depending on the organisation's eligibility. Check the posture of the exact
model in use, not "Claude" in general.

### Microsoft 365 Copilot's own terms

What Microsoft's documents say about Copilot itself, read 2026-12-27. This describes the documents and is
not legal advice.

- **Governing documents.** Microsoft's enterprise data protection page says organisational use of Microsoft
  Copilot and Copilot Chat "is covered by the terms of the Microsoft Products and Services Data Protection
  Addendum (DPA) and Microsoft Product Terms, with Microsoft acting as a data processor", and that "The use of
  the term EDP isn't meant to limit the benefits offered under the DPA and Product Terms"
  ([enterprise data protection][m365-edp], updated 2026-12-09). The Learn pages now say "Microsoft Copilot";
  the Product Terms keep a section titled "Microsoft 365 Copilot and Microsoft 365 Copilot Chat"
  ([Product Terms: Microsoft 365][pt-m365]). One exception to the DPA and Product Terms coverage is the
  opt-in "Anthropic models with Data Retention" (posture 3 above), which the subprocessor page excludes from
  both [eudb-subprocessor].
- **Training.** The privacy page says "Prompts, responses, and data accessed through Microsoft Graph aren't
  used to train foundation LLMs, including those used by Microsoft Copilot" ([privacy][m365-priv], updated
  2026-12-09). The contract text, in the universal license terms of the Product Terms, says Microsoft
  Generative AI Services "will not use Customer Data to train any generative AI foundation model, except
  pursuant to Customer’s documented instructions" ([universal license terms][pt-universal]). Web search
  queries are a separate case: the same terms say the DPA does not apply to Bing used as a connected service,
  while the Microsoft 365 section adds its own terms for query data sent to Bing from Entra ID-authenticated
  use of Copilot, including "Query Data is not used to train generative AI foundation models"
  ([Product Terms: Microsoft 365][pt-m365]).
- **Customer Copyright Commitment.** The universal license terms apply Microsoft's obligation, under the
  customer's volume licensing agreement, to defend against third-party intellectual property claims, and lift
  the customer's matching obligation, for claims based on the Output Content of a "Covered Product". Five
  conditions apply: the customer did not disable, evade, disrupt or interfere with the product's content
  filters, metaprompt restrictions or other safety systems; does not modify, use or distribute the output in a
  way it knows, or should know, is likely to infringe or misappropriate a third party's rights; had sufficient
  rights to its input; the claim is not about trademark or related rights; and, for products with configurable
  safety systems, the published required mitigations were in place ([universal license terms][pt-universal]).
  The glossary defines a Covered Product as "any Azure OpenAI model in Microsoft Foundry Models or any Copilot
  (excluding free Previews)" that is available for a fee through Microsoft volume licensing or used with a
  paid Online Service subscription ([glossary][pt-glossary]). Besides Azure OpenAI, the mitigations page
  names Microsoft Copilot Studio and GitHub Copilot as the only configurable services and does not name
  Microsoft 365 Copilot ([required mitigations][ccc-mitigations]; its metadata says updated
  2026-07-13, while its text mentions 2026-12-21).
- **Not checked.** The Product Terms pages offer an effective-date selector (newest entry 2026-12-15); the
  text read was not tied to a specific entry. Customer volume licensing
  agreements were not read. Whether the commitment covers output from the Claude models in postures 2 and 3
  above was not researched.

### Encryption: Customer Key vs. Double Key Encryption

Microsoft documents two encryption mechanisms with opposite effects on Copilot access, worth
flagging explicitly before relying on either as a blanket policy:

- **Customer Key** (a customer-controlled root key, bring-your-own-key) can be configured, via a
  multi-workload Data Encryption Policy, to cover "Microsoft 365 Copilot interactions" among the
  workloads it lists [customer-key] — Copilot keeps working for content protected this way.
- **Double Key Encryption (DKE)** has the opposite effect: Microsoft states that DKE-encrypted
  data "isn't accessible at rest to Microsoft 365 services including Copilot," and that "you
  can't use Copilot in apps while you're using DKE encrypted data" [dke] — Copilot is unavailable
  for content protected this way, both at rest and (in current Office versions) in use.

Treat this as a deliberate, documented trade-off to plan around when DKE is in use alongside
Copilot — not an oversight to flag during a security review.

### Outside-in control: publishing moves the compliance boundary

Publishing an agent out of Microsoft Foundry and into Microsoft 365 Copilot's Copilot and Teams
chat surface does not keep that agent's data inside the originating platform's own terms.
Microsoft's own publish-to-Copilot documentation states that once published, "those services
process and store certain data associated with publishing and using the agent," and that data "is
subject to the terms, compliance commitments, data residency commitments, and data handling
practices applicable to Microsoft 365 and Teams" [foundry-publish-copilot] — the destination
surface's terms, not the originating hosting platform's own residency commitments. Anyone planning
to publish a Foundry-hosted (or similarly hosted) agent into Microsoft 365 Copilot or Teams should
treat that step as a residency-boundary decision in its own right, not a routine deployment
action.

### Timeline

Dated items worth watching, with the vendor's own per-item roadmap feed where one exists (pattern:
`microsoft.com/microsoft-365/RoadmapFeatureRSS/<id>`) in preference to a general roadmap search
page or a third-party mirror. First-party sources only — no secondary-source items are included in
this table (see [What We Did Not Check](#what-we-did-not-check) for the unverified "custom skills
in declarative agents GA" claim, which stays out of this table for exactly that reason):

| When | Item | Status | Source |
|---|---|---|---|
| 2026-05-01 (passed) | Microsoft Agent 365 reaches GA: "General availability starts today for Agent 365." (GA blog); the roadmap feed gives only "May CY2026" | GA | [agent365-ga-blog], [RM558448][rm-agent365] |
| 2026-06-16 (passed) | Work IQ API reaches general availability; billed exclusively through Copilot Credits, with no separate Work IQ API subscription, SKU, or per-user licence | GA | [work-iq-ga] |
| 2026-09-02 (passed) | Product blog: personal skills reusable across all SharePoint sites; evaluate a change before sharing a skill | blog announcement | [sp-whats-new-2026-09] |
| 2026-09-25 (passed) | GA announcement: skills included with the Microsoft 365 Copilot licence; "Copilot Search is coming to SharePoint and OneDrive." with status "Rolling out to Frontier Public." **Dated conflict:** the Learn Copilot Search FAQ (ms.date 2025-12-15, updated 2026-11-04, read 2026-12-03) still says "Microsoft Copilot Search is limited to the Microsoft Copilot app." Both stand as written; neither later blog read names a GA for Search in SharePoint or OneDrive. The FAQ also says Search is "available to users with an eligible Microsoft Copilot license at no extra cost" and "Microsoft Copilot Search is not included with Microsoft Copilot Chat." | announcement vs Learn FAQ | [sp-ga-2026-09-25], [copilot-search-faq] |
| 2026-09-30 (passed) | Copilot in SharePoint GA rollout begins | GA, rolling out | [sp-get-started] |
| 2026-09-30 (passed) | "Copilot in OneDrive becomes generally available September 30." (blog of 2026-09-25). **Dated conflict, not resolved:** the Ignite recap of 2026-11-17 says "Copilot in OneDrive is now generally available" (no day given) and "Copilot in SharePoint became generally available in October." [sp-ignite-2026]; the OneDrive support page still says the feature is rolling out (no date shown, read 2026-12-03) [onedrive-copilot-support]. Separately, the Learn SharePoint get-started page (updated 2026-11-20) still says "Copilot in SharePoint is currently in public preview." about SharePoint, not OneDrive [sp-get-started] | GA per blogs; support page says rolling out | [sp-ga-2026-09-25], [sp-ignite-2026], [onedrive-copilot-support] |
| 2026-10-01 (passed) | Product blog: quick access to skills; example of "a custom skill that defines company-specific terms such as 'PII.'" | blog announcement | [sp-whats-new-2026-10] |
| March → April CY2026 (passed, per roadmap feed) | Package Management API preview → GA | mixed — list/get read GA-shaped, 4 mutation operations (update/block/unblock/reassign) still preview | [RM502875][rm-package-api] |
| April → May CY2026 (per roadmap feed) | Roadmap feed for Copilot in SharePoint's custom-skills capability — the same Skills mechanism as the 2026-09-30 GA row above — states preview beginning April CY2026 and GA May CY2026, tagged "Launched"/"General Availability"; the same feed entry still also carries a "Preview" category tag. This is the feed's own tracked milestone for the Skills capability specifically — a separate data point from the product-wide 2026-09-30 rollout above, sourced from a different page; neither date supersedes the other here | GA per roadmap feed (feed also tags Preview) | [RM559800][rm-sp-custom-skills] |
| 2026-04-03 (passed; as read 2026-11-23, the date is no longer on either page as of 2026-12-14) | Microsoft 365 admin center setting introduced, letting EU/EFTA/UK tenant administrators enable Anthropic as the default model for Copilot in Microsoft 365 apps; its "apps only" option was retired on 2026-12-09 | GA setting, later retired | [eudb-subprocessor] |
| May CY2026 (passed) | Legacy Graph beta agent-registry API begins being replaced by the Agent 365-branded registry API | superseded | [agent-registry-beta] |
| October CY2026, per roadmap feed (month passed; re-checked 2026-11-12, the feed still reads "GA date: October CY2026" and still carries both the "General Availability" and "Preview" tags, unchanged since 2026-11-09, so GA is not confirmed) | Structured document generation reaches GA | roadmap-stated GA; 3 automation-connector actions still preview | [RM545896][rm-docgen] |
| 2026-07-22 (passed) | Microsoft 365 admin center setting lets non-federal GCC customers use Anthropic models (not GCC federal, GCC High or DoD) | GA setting | [eudb-subprocessor] |
| 2026-10-15 (passed; re-read 2026-11-30 and 2026-12-07 — the availability table no longer lists GPT-5.4 Reasoning but still lists GPT-5.3 Chat as preview; the page is now dated 2026-12-03; these points still held on 2026-12-23, when the page was dated 2026-12-15) | Copilot Studio retires GPT-5.3 Chat and GPT-5.4 Reasoning (replacement "GPT Chat Latest"; extension available) | GPT-5.4 Reasoning gone from the availability table; GPT-5.3 Chat completion unconfirmed on the page | [copilot-model-select] |
| 2026-10-31 (passed; re-read 2026-11-12, 2026-11-17, 2026-11-30 and 2026-12-07. The Learn page was revised after this date (its content metadata read 2026-11-24, up from 2026-10-23, and reads 2026-12-03 on 2026-12-07), yet its regional-availability table still shows GPT-5.5 Chat as GA and its scheduled-retirement table still shows the 2026-10-31 date with no extension, so the page still does not confirm whether the retirement took effect; these points still held on 2026-12-23, when the page was dated 2026-12-15) | Copilot Studio retires GPT-5.5 Chat — no extension available | scheduled, completion unconfirmed on the page | [copilot-model-select] |
| 2026-11-12 (passed; re-read 2026-11-17 and 2026-11-30 — the page revised on 2026-11-24 still listed GPT-4.1 and GPT-5 Chat as GA and had no past-tense retirement statement; re-read 2026-12-07 — the page revised 2026-12-03 now says "GPT 4.1 & GPT-5 Chat retired on November 12, 2026", keeps them in EU/EFTA environments with cross-region data movement off until November 30, 2026 (the page's note says access "can't be extended beyond this date" because of EU AI Act requirements, while its retirement table marks an extension as available for those rows) and in FedRAMP environments until further notice, while its availability table still lists GPT-4.1 and GPT-5 Chat as GA and GPT-5 Auto and GPT-5 Reasoning as preview; these points still held on 2026-12-23, when the page was dated 2026-12-15) | Copilot Studio retires GPT-4.1, GPT-4.1 Mini, GPT-5 Chat, GPT-5 Auto and GPT-5 Reasoning (extension available); FedRAMP tenants and regions where cross-geo movement is restricted keep GPT-4.1 and GPT-5 | GPT-4.1 and GPT-5 Chat retirement stated in past tense; completion for the other three unconfirmed on the page | [copilot-model-select] |
| 2026-12-23 and 2027-01-15 (first date reached, completion unconfirmed on the page; read 2026-12-07; re-read 2026-12-23, when the page, dated 2026-12-15, still listed GPT Chat Latest (Oct 2026) as GA and both dates in its retirement table) | Copilot Studio retires "GPT Chat Latest (Oct 2026)" on 2026-12-23 (no extension; replacement "GPT Chat Latest (Nov 2026)", now the default) and Claude Sonnet 4.6 on 2027-01-15 (extension available; replacement "GPT-6 Luna Think deeper") | scheduled in the page's retirement table | [copilot-model-select] |
| 2026-11-01 (passed; re-read 2026-11-12 — 11 days after the stated date — and the Learn page still says existing settings "continue to be honored until November 1, 2026" in future tense, so the retirement remains unconfirmed there) | Preview-era PowerShell opt-in parameters for Copilot in SharePoint stop being honored | retiring | [sp-get-started] |
| 2026-12-01 (date passed; re-read 2026-12-07 and 2026-12-14, when the page was still dated 2026-07-31, 2026-12-23, when it was dated 2026-12-17, and 2026-12-29, still dated 2026-12-17 — the page still says "Microsoft Foundry is retiring workflows on December 1, 2026" in present tense and "After December 1, 2026" for the effect, so completion is unconfirmed on the page; as read 2026-12-23, its troubleshooting section lists "410 Gone with the error code workflow_retired" for when "Workflow authoring and execution are retired for your subscription", which suggests a per-subscription rollout (inference, not stated)) | Microsoft Foundry's visual workflow designer and in-portal execution retire; YAML-defined workflows keep running as hosted agents under Microsoft Agent Framework | preview feature, partial retirement | [foundry-workflow] |
| 2026-12-09 (passed; page dated 2026-12-11, read 2026-12-14, past tense) | Anthropic subprocessor setting simplified: the "All users for Microsoft 365 apps only" option is retired, and tenants on it or with no selection move to "All users" (Claude enabled); "No users" and other selections are kept | shipped | [eudb-apps-setting] |
| 2026-12-09 (passed; announced 2026-11-05 for "end of 2026"; Learn page dated 2026-12-11, read 2026-12-14; dated 2026-12-23, re-read 2026-12-29) | Claude Opus 5.5 and Sonnet 5.5 can run inside the EU Data Boundary when an admin selects "Models hosted within the EU"; other Claude models are not covered; tenants that enabled Claude earlier start on "within and outside the EU" | shipped, narrower than announced | [eudb-subprocessor], [eudb-euboundary-blog] |
| ongoing, per roadmap feed | A unified "Workflows" app for Teams + SharePoint automation menus | GA per roadmap feed | [RM491632][rm-workflows-app] |
| 2026-03-09 (passed) | Copilot Cowork Research Preview announced; "integrated the technology behind Claude Cowork into Microsoft 365 Copilot" | Research Preview | [cowork-announce-blog] |
| 2026-03-30 (passed) | Copilot Cowork "available via the Frontier program" | Frontier | [cowork-frontier-blog] |
| 2026-06-16 (passed) | Copilot Cowork reaches GA "to all Microsoft 365 Copilot tenants worldwide in tier-1 languages" | GA | [cowork-whats-new] |
| August 2026 (passed) | Cowork local Edge browsing moves from Frontier to general availability | GA | [cowork-whats-new] |
| 2026-09-25 (passed) | Blog: "the new Copilot" — Home, Copilot Code, Autopilot (Autopilot "previously called Scout"); Copilot Managed Runtime enters preview (this post says "now in preview"; the same-day Copilot Studio post by David Blyth calls it "public preview" [managed-runtime-blog]) | announced / preview | [new-copilot-blog] |
| 2026-09-30 (passed) | Declarative agent manifest schema 1.9 adds top-level `agent_skills` (SKILL.md, Agent Skills standard, max 8) and the `Fabric` capability | documented schema addition, no preview marker | [manifest-1-9] |
| 2026-10-01 (passed) | Copilot Code documented as Frontier preview (page's own `ms.date`, not a stated entry date); application card names Claude Opus/Sonnet/Haiku plus Microsoft-hosted GPT models | Frontier preview | [code-use], [code-app-card] |
| 2026-10-05 (passed) | Microsoft Copilot Managed Runtime documented in preview (Learn: "This is a preview feature") | preview | [managed-runtime-overview] |
| 2026-11-17 (passed) | Ignite blog: Copilot Managed Runtime "generally available today," Home GA, Copilot Code GA "in the coming weeks," Autopilot rolling out to Frontier, Workspaces in Frontier; Learn pages still showed preview notices on 2026-11-18 (gone from the page bodies by 2026-11-28; on 2026-12-23 the overview, dated 2026-12-14, says the runtime "remains generally available" [managed-runtime-overview]) | announcement, documented on Learn by 2026-12-23 | [ignite-2026-blog] |
| 2026-03-09 (passed) | Microsoft 365 E7 "Frontier Suite" announced on the Microsoft 365 blog: "Microsoft 365 E7 will be available for purchase on May 1 at a retail price of $99 per user per month"; the Learn comparison page documents what it includes | announced | [e7-m365-blog], [m365-licence-compare] |
| 2026-05-01 (passed) | Microsoft 365 E7 purchase date announced in March ("available for purchase on May 1"); no Microsoft post confirming E7 availability on the day was read. Agent 365 GA on this date is the first row of this table | announced purchase date | [e7-m365-blog], [agent365-overview] |
| 2026-11-17 (passed) | Business Frontier admin page updated; the unified release preferences experience (Settings > Org settings > Release preferences) rolls out gradually from mid-November 2026 | documented, rolling out | [frontier-admin] |
| 2026-12-03 (page update) | Learn page "Frontier Tuning overview (Frontier)" (page updated 2026-12-03; formerly Copilot Tuning, URL path `copilot-tuning-overview`) describes tuning environments that produce tuned models, skills and a runtime harness for Microsoft 365 agents; it is in private preview for Frontier-program customers, free during the preview, and the page says preview features "might not reach general availability" (read 2026-12-08) | private preview | [frontier-tuning] |
| January 2027 (upcoming) | Targeted release retires; users already enrolled in Frontier stay enrolled | scheduled | [frontier-admin] |
| — | Copilot Studio's bring-your-own-model feature for prompt-tool nodes explicitly excludes the GPT-5 family and later models | current, no preview label found | [byom-prompts] |

## Guardrails for SharePoint and Microsoft 365 agent skills

Our recommendations, not Microsoft's, for anyone writing a SharePoint skill or a Copilot Studio
agent that answers questions about Microsoft 365 features (licensing, availability, limits). They
come from the failure modes this pass kept running into, and can be written into the skill's own
instructions:

- **Silence is not a "no."** If the docs the agent searched don't mention a feature or limit, it
  should say "not documented in the pages checked", never "not supported". Only a page that states
  the opposite justifies a "no".
- **Say how sure, and why.** Pair every answer with how it was checked — found on a Microsoft page,
  searched and not found, only in community or partner content, or not checked — so a reader can
  tell "nobody looked" from "looked and found nothing".
- **Don't stretch a quote.** A sentence about one product, plan or region doesn't prove the same
  for the whole family. State the narrower scope the source supports.
- **A product description is a claim.** Text from another assistant, a how-to or marketing copy is
  input to check against Microsoft's documentation, not evidence by itself.
- **Dates come from the roadmap item itself.** For preview, GA or retirement dates, use the
  per-item Microsoft 365 Roadmap feed (`microsoft.com/microsoft-365/RoadmapFeatureRSS/<id>`) or the
  product's own Learn page, not a mirror site or search snippet — they can disagree, and the
  vendor's item is what it commits to.

## Operational Scenarios

Separate from the 85-claim challenge pass above, an additional first-party research pass (same
2026-10-21 fetch date) assessed eight recurring operational and automation scenarios against
current vendor documentation: scheduled/event-driven execution, triggering an agent from a
workflow or quick-action shortcut, steering from outside via CLI/API/REST, a daily tenant-wide
sweep, recursive/multi-agent patterns, memory shared across agents or sessions, tracing/tracking,
and a summary feasibility table. **These scenario ratings are not part of the 85-claim verdict ×
bucket counts above** — they use a separate three-value documented / partly documented / not
documented scale, distinct from the verdict × bucket labels the Results section counts, because
they answer a different, scenario-shaped set of questions rather than checking a specific claim
against a specific vendor sentence.

| Scenario | Feasibility | Documented path | Caveat |
|---|---|---|---|
| 1. Daily tenant sweep (unattended, app-only) | Partly documented | Microsoft Graph Change Notifications + Delta Query, app-only confirmed for SharePoint/OneDrive [change-notifications] [delta-query]; agent inventory via the Package Management API (Agent 365 licence required; update/block/unblock/reassign remain preview, see [Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)) [package-api] | SharePoint Advanced Management's data-access-governance reports are admin-center UI only, with no documented REST/PowerShell retrieval for unattended use; Copilot Studio agent interactions are explicitly excluded from the Interaction Export API below |
| 2. A thin CLI-based workflow steering M365 via MCP/API | Partly documented | Claude Code documents OAuth 2.0 support for remote MCP servers over HTTP [code-mcp]; a tenant's own BYO MCP server registration is the documented path to a tenant-registered MCP server [byo-mcp] | No first-party page names Claude Code (or any other specific client) as a consumer of the Microsoft-hosted Work IQ MCP endpoint; that endpoint's own actions are user-bound, not app-only [mcp-work-iq] |
| 3. Recursive / multi-agent patterns | Partly documented | Copilot Studio documents Child Agents (embedded, no separate authentication) and Connected Agents (independently published, referenced by a main agent), plus A2A connections including to Work IQ [add-other-agents] [agent-to-agent] [work-iq-overview] | A reuse rule is documented (an agent already acting as a main agent with its own Connected Agents cannot also serve as a Connected Agent elsewhere); no numeric depth or hop limit is documented, only a qualitative latency warning |
| 4. Shared memory across agents/sessions | Not documented as a finished feature; partly documented as a building block | Work IQ Workspaces (SharePoint-Embedded-backed storage within the tenant boundary) is the closest documented building block for shared state across a long-running workflow [work-iq-overview] | Personal Copilot memory and Copilot Studio's own agent memory are both preview and explicitly siloed per user (and per agent, for Studio) — neither is a shared or global memory; Copilot Studio memory auto-deletes after 28 days of inactivity [copilot-memory] [studio-memory] |
| 5. Tracing and tracking across the tenant | Documented, as a mix of GA and preview pieces | Microsoft Purview Audit logs every Copilot/agent interaction automatically under dedicated record types (GA for Microsoft's own apps) [audit-copilot]; the Office 365 Management Activity API can export that audit data, including Copilot interaction records, to an external HTTPS endpoint (GA) [mgmt-activity-api] | Copilot Studio's own OpenTelemetry-format agent telemetry to Application Insights is preview, excludes declarative agents, and has no documented export beyond Azure [agent-telemetry]; Defender XDR's AI-agent detection on Agent 365 telemetry is a separate, public-preview capability [defender-agent-detection] |
| 6. CLI/API steering instead of each user's own Copilot session | Partly documented | Copilot Studio's "Execute Agent" / "Execute Agent and wait" connector actions are callable from any Power Automate flow (GA) [copilot-studio-connector] | The Chat API is delegated (a signed-in user is required), preview, and cannot take actions (no file creation, no email, no calendar entries) [chat-api] (endpoint detail in [Microsoft Graph Copilot APIs](microsoft-365-copilot-agents-analysis.md#microsoft-graph-copilot-apis-learn-read-2026-11-26)); the Interaction Export API is app-only but is a read-only compliance export, and explicitly excludes Copilot Studio agent interactions [interaction-export-api] |
| 7. A quick-action shortcut or rule triggers an agent | Partly documented, only indirectly | The only documented path is two-step: a quick-action shortcut starts a Power Automate flow, and that flow calls "Execute Agent" / "Execute Agent and wait" as its own action [copilot-studio-connector]; alternatively, a Copilot Studio event trigger placed directly on the agent itself | Whether a SharePoint rule (beyond its notification function) can also start a flow or agent was not checked in this pass; a direct, one-step call from a shortcut straight into an agent is not documented |
| 8. Scheduled Copilot runs | Documented, via two separate mechanisms | Scheduled prompts for Copilot Chat/Teams/Outlook — no preview marker on the support page, capped at 10 scheduled prompts [scheduled-prompts]; a Copilot Studio Recurrence trigger for agents with generative orchestration switched on, authenticated currently using only the agent author's own credentials, not each end user's [studio-triggers] | A third, more capable "Workflows" agent exists for natural-language automation with its own recurrence/event triggers, but it is Frontier early access, not generally available [workflows-agent-start] |

## Pricing

This doc deliberately does not quote Microsoft 365 Copilot, Copilot Studio, Microsoft Agent 365,
Work IQ, Power Automate, Azure OpenAI/Foundry, or Claude list prices, with the dated exceptions
below. See [Licences](microsoft-agent-stack-analysis.md#licences-2026-11-18) for what each licence includes. Prices change faster than a
research doc's own review cycle, and a stale number quoted here would be worse than a pointer to
the vendor's own current page — with one dated exception: the Copilot Cowork and Copilot Managed
Runtime credit rates quoted in
[Microsoft Copilot Cowork](microsoft-365-copilot-agents-analysis.md#microsoft-copilot-cowork-ga-june-2026) and
[Microsoft Copilot Managed Runtime](microsoft-365-copilot-agents-analysis.md#microsoft-copilot-managed-runtime-preview) are each tied
to one vendor page and one access date (2026-06-16 and 2026-11-10 respectively); re-check those
pages directly before relying on either figure, exactly as for every other price on this list.
The [Microsoft agent stack](microsoft-agent-stack-analysis.md) doc adds two more figures on the
same terms, both accessed 2026-11-18: Copilot Studio computer use's credits per step and Foundry
Agent Service's price basis. Its [Licences](microsoft-agent-stack-analysis.md#licences-2026-11-18) table quotes three more (Microsoft 365 E7, Agent 365 standalone, and E7 without
Teams), all read 2026-12-03. As of **2026-10-21** for the original pass, consult the vendor's own pricing page directly for each
surface:

- [Microsoft 365 Copilot pricing (Enterprise)][m365-copilot-pricing]
- [Microsoft 365 Copilot pricing (Copilot Studio)][copilot-studio-pricing]
- [Microsoft Agent 365][agent365-pricing]
- [Work IQ general availability and licensing][work-iq-ga] — billed exclusively through Copilot
  Credits, with no separate Work IQ API subscription, SKU, or per-user licence; Microsoft's own
  worked examples on this page are explicitly labelled "illustrative," and the page states that
  prices "will vary based on the complexity of the scenario" — treat any specific number quoted
  anywhere else as a snapshot, not a rate card.
- [Power Automate pricing][power-automate-pricing]
- [Claude pricing][claude-pricing] — Claude via Microsoft Foundry is billed in consumption units;
  check both Anthropic's and Microsoft's current pages for how each surface's pricing is
  presented before relying on either — this doc did not independently verify which page(s) show
  the Foundry consumption-unit rate.
- [Copilot Cowork — what's new][cowork-whats-new] — usage-based billing and model changes over
  time; not a rate card.
- [Copilot Managed Runtime licensing FAQ][managed-runtime-licensing-faq] — the credit-rate
  figures quoted above, accessed 2026-11-10.
- [Use Copilot Code (Frontier)][code-use] — Frontier/Microsoft-Product-Terms preview; no separate
  price page was checked for Copilot Code itself.

Re-check all of the above directly before using any number for a budget or a contract — apart from
the dated exceptions named in the preface, none of them are reproduced here.

## Training and certification

**As of 2026-11-12.** The table below covers the Microsoft 365/Azure/Foundry credentials most
relevant to building, administering, or leading adoption of agents in this family — fetched
directly from each credential's own Microsoft Learn page, not from Microsoft's PDF certification
poster. The poster (`aka.ms/traincertposter` / `aka.ms/CertificationsPoster`) lags Learn and disagrees with it
on at least one status (see the AI-500 row below) and still shows retired exam codes (PL-200,
AZ-500) that Learn's own retirement page confirms are gone — it is cited here only as a discovery
aid, never as a status source. Skill areas and weights from the study guides are in
[AI certifications, exam study guides][cert-guides].

| Exam / credential | What it covers | Level / role | Status (as of 2026-11-12) | Microsoft Learn |
|---|---|---|---|---|
| **AB-900** — Copilot and Agent Administration Fundamentals | Support, secure, and protect an AI-enabled Microsoft 365 environment; basic admin tasks for Copilot and agents | Beginner / Administrator | GA; page last updated 2026-10-14 | [Credential page][ab-900] |
| **AB-620** — AI Agent Builder Associate | Build, extend, and integrate custom agents in Copilot Studio — multi-agent solutions, MCP, Agent2Agent (A2A), computer-using agents, enterprise knowledge sources | Intermediate (Associate) / App Maker, Developer | GA; updated on December 18, 2026. On 2026-12-03 an exam note said the exam was being updated to the Microsoft Copilot harness by December 18, and the credential page said "The English language version of this certification will be updated on December 18, 2026." Re-read 2026-12-23: the credential page shows "Last Updated" 12/18/2026 and no longer carries that notice [ab-620], and the study guide lists "Skills measured as of December 18, 2026"; its change log marks "Create and monitor agent flows in Copilot Studio" as a major change to "Create and configure workflows", changes "Add tools to agents" to "Extend agents by using tools and enterprise data", removes "Configure topics", "Connect to enterprise knowledge sources" and "Integrate agents with Azure", and adds "Create and manage skills" and "Configure agent identity, instructions, and behavior" [ab-620-guide]. Neither page names a harness now | [Credential page][ab-620] |
| **AB-100** — Agentic AI Business Solutions Architect Expert | Architect agentic-first, multi-agent business solutions across Dynamics 365, Power Platform, Copilot Studio, and Microsoft Foundry; requires the AB-100 exam plus one prerequisite Associate certification (the listed options include AB-620, AB-410, AI-103, and AI-300) | Expert / Solution Architect | GA; the 2026-11-16 update has happened: "The English language version of this certification was updated on November 16, 2026." (read 2026-12-03). A further set of objectives takes effect on January 11, 2027, per the study guide [ab-100-guide] (read 2026-12-29). **Page disagreement:** the exam page [ab-100-exam] still lists retired PL-200 and MB-280 among the prerequisite options; the credential page [ab-100] omits both | [Credential page][ab-100] |
| **AB-730** — AI Business Professional | Use generative-AI productivity tools (Microsoft 365 Copilot, Copilot Cowork, pre-built agents, Work IQ) to drive business outcomes without coding | Beginner / Administrator, Business User | GA; page last updated 2026-10-20. New skills measured take effect on January 11, 2027, per the study guide [ab-730-guide] (read 2026-12-29) | [Credential page][ab-730] |
| **AB-731** — AI Transformation Leader | Recognize AI-transformation opportunities and lead AI adoption using Microsoft 365 Copilot and Foundry Tools, without coding | Beginner / Business Leader | GA; page last updated 2026-07-22. New skills measured take effect on January 11, 2027, per the study guide [ab-731-guide] (read 2026-12-29) | [Credential page][ab-731] |
| **AI-103** — Azure AI Apps and Agents Developer Associate | Design, develop, and deploy Azure AI and agentic solutions in Python using Microsoft Foundry — generative AI/agentic solutions, computer vision, text analysis, information extraction | Intermediate (Associate) / AI Engineer, Developer | GA | [Credential page][ai-103] |
| **AI-500** — Multi-Agent AI Solutions Expert | Design, build, and optimize scalable, production-ready multi-agent AI systems; orchestration via Microsoft Agent Framework, Model Context Protocol, RAG, and LangGraph; requires the AI-103 (Azure AI Apps and Agents Developer Associate) credential as a prerequisite (RAG = Retrieval-Augmented Generation) | Expert / AI Engineer, Solution Architect, Developer | GA per Learn's own credential page, which carries no "(beta)" marker. The certification poster PDF labels the same credential "(Beta)" instead — a poster/Learn disagreement resolved here in Learn's favor, per the note above. Re-read 2026-12-03: still no beta marker on the credential or exam page (both updated 2026-09-29), and the only prerequisite is AI-103; the poster was not re-checked | [Credential page][ai-500] |
| **SC-500** — Cloud and AI Security Engineer Associate | Design, implement, and manage end-to-end security controls across Azure, hybrid, and AI-enabled environments, including securing AI solutions | Intermediate (Associate) / Security Engineer | GA; re-read 2026-12-03 (page updated 2026-11-24), the earlier "not currently available" note is gone: "A new Practice Assessment experience is available on AI Skills Navigator that more closely aligns with the exam experience." | [Credential page][sc-500] |

**2026 retirements, checked against Learn directly.** Learn's own
[credential-retirement page][cred-retirement] (updated 2026-11-30, read 2026-12-03) confirms three
exact retirement dates. **No Learn credential page for any of the six certifications below names
the other as a replacement or successor.** The pairings are named first-party elsewhere, though:
the retirement warnings on the Learn pages link to Microsoft Community Hub posts that do name them
(read 2026-12-03). AI-102 → AI-103 and AZ-500 → SC-500 are named in "The AI job boom is here. Are
you ready to showcase your skills?" (posted 2026-03-03, updated 2026-05-28), linked from the
[AI-102][ai-102-cert] and [AZ-500][az-500-cert] pages. PL-200 → AB-410 is named in "The AI job
boom continues: Build the skills that move business forward" (2026-03-31), linked from the PL-200
page [ai-business-creds-blog] (in the post's retirement table, per a research read on 2026-12-03; not re-quoted). The per-certification notes below record what the Learn pages
themselves say:

- **AI-102** (Microsoft Certified: Azure AI Engineer Associate) retired **June 30, 2026**
  [cred-retirement]; its own page adds only "This certification and the renewal assessment are
  retired" [ai-102-cert], naming no successor. AI-103's own page likewise names no predecessor.
  The successor is named only in the linked Community Hub post (above).
- **PL-200** (Microsoft Certified: Power Platform Functional Consultant Associate) retired
  **August 31, 2026** [cred-retirement] [pl-200-cert]. AB-410 (Microsoft Certified: Intelligent
  Applications Builder Associate) is listed only as one of several Associate-level prerequisite
  options on AB-100's page [ab-100] — neither its own page nor PL-200's names the other as a
  replacement; the successor is named only in the linked Community Hub post (above).
- **AZ-500** (Microsoft Certified: Azure Security Engineer Associate) retired **August 31, 2026**
  [cred-retirement] [az-500-cert]; SC-500's own page names no predecessor either; the successor is
  named only in the linked Community Hub post (above).

Separately, three Microsoft Applied Skills scenarios in this same agent-building space retired on
dates Learn's own page confirms: "Create agents in Microsoft Copilot Studio" on **July 8, 2026**,
"Extend Microsoft 365 Copilot with declarative agents by using Visual Studio Code" on
**April 15, 2026**, and "Create agentic workflows by using Microsoft Foundry" on **July 17, 2026**
(the last one read 2026-12-03, listed on the credential-retirement page only) [cred-retirement] —
all narrower, scenario-based credentials rather than the certification exams in the table above.

**Further agent-related credentials on Learn (read 2026-12-03).** The dates below are page-update
dates from Learn, not launch dates; when each credential was announced is not stated.

- **AB-650** — Microsoft 365 and AI Services Administrator Associate: configure, manage, secure and
  govern Microsoft 365 tenants, workloads and AI services, including Microsoft 365 Copilot and
  agents. Intermediate; page updated 2026-11-13; "The Practice Assessment for this exam is not
  currently available" [ab-650].
- **AZ-401** — Designing and Implementing Microsoft Agentic DevOps Solutions, the exam for Agentic
  DevOps Engineer Expert: the [exam page][az-401-exam] title no longer carries "(beta)", though the page
  still says the Practice Assessment is not yet available (page updated 2026-12-28, read 2026-12-29).
- **Applied Skill "Build an agent in Microsoft Copilot Studio"** — its learning content and
  assessment were "significantly updated as of November 13, 2026" ([Applied Skill page][apl-copilot-studio-agent], read 2026-12-03). It is a different page from the retired "Create agents in
  Microsoft Copilot Studio".
- **No Agent 365 credential** was found in the Learn catalog's certification and Applied Skills
  titles and summaries; the last part of the certifications catalog was not read, so this is an
  absence in what was read, not a confirmed gap.

## What We Did Not Check

Separate from `checked` results, two further buckets record what this pass could not settle:

**`checked-absent`** (actively searched for on a vendor page; specific wording not found —
absence, not refutation):

- A document-library automation trigger specifically for an approval-status change (only a
  general item/metadata-modified trigger exists; approval status is an action, not a trigger).
- A predefined-action shortcut's internal action name for starting a cloud flow, and whether a
  flow can in turn trigger that same shortcut.
- A system-managed subfolder holding a document library's default-view definition (every source
  describing this names the product's classic, pre-modern experience, not the current one).
- Whether a standard list/library automation rule is scoped to the whole library or can target a
  subfolder — the vendor's own page for this capability never states its scope either way.
- An automation action purpose-built for logging a result or an error at the end of a workflow.
- Whether a named workflow-automation agent feature saves and versions its own definitions and
  which document-template formats it supports (the vendor confirms the feature exists, in a
  limited early-access program, but states nothing about either question).

**`secondary-only`** (no first-party vendor confirmation at all; any corroboration is non-vendor
coverage):

- A persisted planning artifact saved at a specific document-library path, and a specifically
  named feature for scheduling such plans. A `Plans/` folder seen in one owner tenant (2026-10-20)
  is a UI observation, not vendor documentation, and does not change this.
- Custom skills in declarative agents reaching GA by a specific date (see
  [Two things called "skill"](#two-things-called-skill-and-one-feature-often-paired-with-them)).
  This is a different feature from the Copilot-in-SharePoint custom-skills roadmap entry in the
  [Timeline](#timeline) above — that entry is about the same mechanism already covered as GA in
  this doc, not about this declarative-agent feature. The underlying *mechanism* (manifest 1.9's
  `agent_skills` property) is now vendor-documented as of the 2026-11-12 update in
  [Two things called "skill"](#two-things-called-skill-and-one-feature-often-paired-with-them) —
  only the GA-by-date claim itself stays in this bucket.
- A custom, user-authored context file automatically loaded as agent context by a built-in
  initialization skill — described only in non-vendor blogs. A `SHAREPOINT.md` file seen in one
  owner tenant (2026-10-20, see [Skills boundary](#skills-boundary-what-copilot-in-sharepoint-skills-can-and-cannot-do)) does not change this: it
  is a UI observation, not vendor documentation.

**`not-checked`** (no attempt made, usually low-novelty or in-session-only):

- Microsoft agent stack (2026-11-18): the model behind Project Opal (neither Opal page names one);
  Opal's default website policy (the admin and support pages disagree); Web IQ beyond its hub
  entry; the eligibility criteria and regions for Foundry's `computer-use-preview`; and any
  Dataverse page calling it a data layer for agents (its intro page doesn't). The ISO
  27001/27002/27018 statement is now read on the en-us admin page [frontier-admin] (earlier only in
  a Dutch-locale copy of the program page).
- Licences (2026-11-18): Dataverse and Microsoft Graph licensing; the region of the E7 "$99 per
  user per month" retail price and the Agent 365 USD15 standalone price (both from Microsoft
  announcement blogs, re-checked 2026-12-03; no pricing page with a region was read); and which
  admin role manages the Agent 365 agent settings (the agent-settings page names none).
- Whether deploying a skill automatically creates an associated automation flow, connector, or
  application (directionally consistent with the confirmed "skills can't connect to external
  systems" boundary above, but not independently targeted against a vendor page).

## Adoption Decision

| Dimension | Assessment |
|---|---|
| Use case | Deciding whether and how to build on or alongside Microsoft 365 Copilot's skills, Copilot Studio agents, Work IQ, and Agent 365 governance — not a single tool pick |
| Skills extensibility | Copilot-in-SharePoint Skills: GA, but no admin on/off switch and no governance-registry entry; cannot call external systems or run custom code |
| Agent governance | Agent 365: GA control plane for agents and BYO tool servers; SharePoint Skills are not represented in it at all (documented silence, not a stated exclusion), and the BYO MCP registry explicitly excludes Foundry/declarative-agent tool consumption during preview |
| Model choice, residency & contract | Copilot Studio supports external models from Anthropic, xAI, and Mistral; only Claude Opus 5.5 and Sonnet 5.5 are covered by the EU Data Boundary (since 2026-12-09, admin-selected); Claude's own Foundry hosting has no EU Data Zone deployment type; Claude's contractual posture differs by path (Foundry vs. standard M365 subprocessor vs. opt-in Data Retention models) |
| Licensing model | Mixed by design across surfaces — a seat-based Copilot licence, usage-based credits, and a free gated tier each apply to different parts of the family, not one rule; see [Licences](microsoft-agent-stack-analysis.md#licences-2026-11-18) for E3, E5, the E7 Frontier Suite, Business plans and billing, and [The Frontier program](microsoft-agent-stack-analysis.md#the-frontier-program) for the three Frontier gates (admin enrolment, individual opt-in, and Agent 365 Frontier, which needs one E7 licence); current prices are on the vendor pages ([Pricing](#pricing)), with dated E7 and Agent 365 exceptions |
| Maturity | Mixed: core Skills, Agent 365, and Work IQ are GA; several adjacent automation hooks (document-generation connectors, Package Management API mutations, the BYO MCP registry) remain preview |

**Strengths:** The core SharePoint Skills and Agent 365 mechanics documented here are confirmed,
quote-backed, and dated — most of what the inputs got right, they got right.
Agent 365 is a real, working attempt at a single cross-product governance surface for agents.

**Risks:** Skills and the declarative-agent "custom skills" feature share a name but not a
mechanism — any plan, diagram, or automation that treats them as one thing will misfire (the
declarative-agent mechanism, confirmed 2026-11-12, explicitly cites the open Agent Skills standard;
SharePoint Skills' own documentation makes no such claim — a further point of difference, not
similarity). SharePoint
Skills themselves have no governance registry entry, so an organization relying on Agent 365 as its
single control plane will not see them there. The EU residency story has gaps on both the Microsoft
side (only two Claude models covered by the EU Data Boundary, and only when an admin selects
it) and the Anthropic side (no EU Data Zone on Foundry) — plan around both, not just one. Customer Key and Double Key Encryption have opposite effects on Copilot
access — confirm which one actually protects a given workload before assuming either. Several
cited pages carry dates that have passed or will soon (2026-10-31, 2026-11-01, 2026-11-12,
2026-12-01); the drift monitor now flags an entry once its `due` date passes, so each one gets
re-checked even when Microsoft leaves the page unchanged.

## Action Items

- Re-run this challenge pass on a cadence — a drift job is tracked in #705 — since several
  cited pages carry near-term dates that will go stale quickly.
- Before building against SharePoint Skills, confirm the live tenant's Agent Assets library URL
  segment directly; Microsoft's documented display name and conceptual path both use a space, but
  the real addressable segment is undocumented — don't assume either spelling.
- Treat "custom skills in declarative agents" and "Copilot in SharePoint Skills" as two different
  features in any comparison, diagram, or automation; they share a name, not a mechanism.
- Before assuming any externally hosted model has an EU Data Zone on Microsoft Foundry, confirm
  current region support directly — Claude did not have one as of this pass, and that can change
  independently of anything Microsoft documents.
- Treat any plan to publish a Foundry-hosted agent into Microsoft 365 Copilot or Teams as a
  residency-boundary decision, not a routine deployment step.
- Before relying on Customer Key or Double Key Encryption as a blanket encryption policy for
  content Copilot needs to read, confirm which one actually protects each workload — they have
  opposite, documented effects on Copilot's ability to access that content.
- Track which Claude models the EU Data Boundary covers (Opus 5.5 and Sonnet 5.5 as of
  2026-12-14) and whether the page starts stating the EU, EFTA and UK default; re-read the
  Residency section against the page when it is re-dated.

## Cross-References

- [microsoft-365-copilot-agents-analysis.md](microsoft-365-copilot-agents-analysis.md) — the
  2026-11-12 pass on Cowork, the new Copilot, Managed Runtime, declarative agents, Researcher and
  Analyst and the build paths, split out of this doc on 2026-12-03
- [microsoft-agent-stack-analysis.md](microsoft-agent-stack-analysis.md) — the 2026-11-18 Microsoft
  agent stack with roles, identity and licences, split out of this doc on 2026-12-03
- [glossary.md](../../glossary.md) — abbreviations used here (A2A and others)
- [github-copilot-cli-analysis.md](github-copilot-cli-analysis.md) — the disambiguation pattern
  this doc follows for its own "Copilot" name collision
- [agentic-enterprise-os-landscape.md](../frameworks/agentic-enterprise-os-landscape.md) — the
  Tier-1 Copilot Studio landscape row this doc extends with model-choice, BYO-MCP, residency, and
  governance detail; also covers the two Microsoft Foundry "managed runtime" items disambiguated
  from Microsoft 365's own Copilot Managed Runtime in
  [Three things called "harness"](microsoft-365-copilot-agents-analysis.md#three-things-called-harness)
- [CC-skills-adoption-analysis.md][cc-skills-doc] — the open Agent Skills specification that
  SharePoint's SKILL.md-style skills resemble, and that declarative-agent manifest 1.9's
  `agent_skills` property explicitly adopts
- [CC-cowork-plugins-enterprise-analysis.md](../../cc-native/plugins-ecosystem/CC-cowork-plugins-enterprise-analysis.md)
  — Anthropic's own Claude Cowork, disambiguated from Microsoft Copilot Cowork above
- [system-1-decision-models-landscape.md § Microsoft-Decision-1](../reference/system-1-decision-models-landscape.md#microsoft-decision-1-microsoft-foundry)
  — Foundry's decision model, covered there
- [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md) — Entra Agent
  ID, the identity layer under Agent 365 and Copilot Studio agents
- [microsoft-mxc-analysis.md](../infrastructure/microsoft-mxc-analysis.md) — Microsoft's sandbox
  SDK for agent-generated code (MXC), adjacent to this stack; shown in the
  [overview diagram](microsoft-agent-stack-analysis.md#overview-diagram-2026-12-03)
- [CC-memory-system-analysis.md](../../cc-native/context-memory/CC-memory-system-analysis.md) —
  compares Copilot Studio memory (28-day auto-delete) with Claude Code's memory model
- [salesforce-agentforce-analysis.md § Copilotforce](salesforce-agentforce-analysis.md#copilotforce-salesforce-inside-microsoft-copilot-announced-2026-11-17) —
  Salesforce's plugin inside Microsoft 365 Copilot and Teams (announced 2026-11-17)
- [salesforce-agentforce-analysis.md](salesforce-agentforce-analysis.md) — the comparable
  first-party fact-check for Salesforce Agentforce 360; both this doc's Claude-on-Foundry/subprocessor
  postures and that doc's Claude-via-Amazon-Bedrock trust boundary place Claude behind a
  vendor-operated boundary with a different contractual shape, and both apply the same
  "documented silence is not a stated exclusion" caveat to a residency question (the EU Data
  Boundary here, the Hyperforce EU Operating Zone there)

## Sources

| Source | Content |
|---|---|
| [Frontier Tuning overview][frontier-tuning] | Private-preview status, "might not reach general availability" wording, what a tuning environment produces |
| [Copilot in SharePoint — Skills][sp-skills] | Mechanics, categories, built-in skills, governance, Agent Assets path |
| [Copilot in SharePoint — Get started][sp-get-started] | GA date, PowerShell retirement date, settings panel, "Workflow" terminology |
| [Copilot in SharePoint — Structured document generation][sp-doc-gen] | Template format, preview-labelled automation actions |
| [Microsoft Agent 365 — Overview][agent365-overview] | GA date, registry scope, per-user licensing model |
| [Agent 365 GA blog (2026-05-01)][agent365-ga-blog] | GA statement, E7 or standalone USD15 price, local-agent discovery plan naming Claude Code (read 2026-12-03) |
| [Agent 365 observability: data handling, residency, compliance][a365-data-residency] | EUDB commitment, default-geography storage, no Advanced Data Residency, 30-day retention (read 2026-12-03) |
| [Agent 365 connected platforms][a365-connected-platforms], [Anthropic Claude connector][a365-connected-claude], [Third-party agent observability][a365-third-party-obs] | Seven synced platforms, read-only, manual sync, key-based credentials; Claude connector preview; third-party observability a Frontier preview (read 2026-12-03) |
| [Copilot Search FAQ][copilot-search-faq] | "limited to the Microsoft Copilot app", licence inclusion, not in Copilot Chat (read 2026-12-03) |
| [SharePoint and OneDrive at Ignite 2026][sp-ignite-2026], [Get started with Copilot in OneDrive][onedrive-copilot-support] | Copilot in OneDrive and SharePoint GA statements; support page still says rolling out (read 2026-12-03) |
| [Microsoft 365 admin — Manage BYO MCP servers][byo-mcp] | Preview status, supported/excluded client surfaces |
| [Microsoft 365 Copilot — Package Management API overview][package-api] | GA-shaped reads vs. preview writes, licence requirement |
| [Microsoft Graph — agentRegistry (beta) resource][agent-registry-beta] | Legacy API replacement notice |
| [Microsoft Graph — UTCM/TCM authentication setup][utcm-setup] | Public preview, service-principal (app-only) authentication |
| [Claude models from Anthropic in Microsoft Online Services][eudb-subprocessor] (page revised 2026-11-04, re-read 2026-11-12; dated 2026-11-20 on 2026-11-23; dated 2026-12-11, re-read 2026-12-14; dated 2026-12-23, read 2026-12-27, re-read 2026-12-29) | EU Data Boundary coverage for Opus 5.5 and Sonnet 5.5 since 2026-12-09 and the within-EU model setting, subprocessor/Data-Retention postures, commercial-cloud default on, government clouds, retention periods |
| [The "All users for Microsoft 365 apps only" option for Claude models is now retired][eudb-apps-setting] (page dated 2026-11-20, read 2026-11-23; retitled and dated 2026-12-11, read 2026-12-14) | The 2026-12-09 retirement of the apps-only option (options, what no selection becomes) |
| [Microsoft Copilot blog — Bringing Claude models in Microsoft Copilot into the EU Data Boundary (2026-11-05)][eudb-euboundary-blog] | The end-of-2026 announcement that preceded the 2026-12-09 change |
| [Microsoft 365 Copilot — Flex routing][flex-routing] | Default-on cutover date, older-tenant guidance, Multi-Geo scope |
| [Claude in Microsoft Foundry][claude-foundry] | Deployment types, absence of an EU-region type |
| [Claude in Microsoft Foundry — Data, privacy, and security][claude-foundry-privacy] | Processor role, hosting-option processing-location split |
| [Enterprise data protection][m365-edp], [Microsoft Copilot privacy][m365-priv], Product Terms: [universal license terms][pt-universal], [glossary][pt-glossary], [Microsoft 365][pt-m365]; [Customer Copyright Commitment required mitigations][ccc-mitigations] | Copilot's governing documents, training commitment, Customer Copyright Commitment and Covered Product definition (read 2026-12-27) |
| [Microsoft Foundry — Publish an agent to Copilot][foundry-publish-copilot] | Residency-boundary shift on publish |
| [Microsoft Foundry — Workflows (preview)][foundry-workflow] | December 2026 retirement, YAML continuity, JSON Schema output format per agent step |
| [Microsoft Agent Framework — Structured outputs][agent-framework-structured-outputs] | Refutes a "no structured output support" claim |
| [Microsoft 365 Copilot — Usage-based billing credits setup][credits-setup] | No default numeric spending limit |
| [Microsoft 365 Copilot — Usage-based billing overview][credits-overview] | Auto-enrollment of new services; distinct pay-as-you-go product |
| [Microsoft Copilot Studio — Bring your own model for prompts][byom-prompts] | GPT-5 family excluded |
| [Microsoft Copilot Studio — Select agent model][copilot-model-select] | Anthropic/xAI/Mistral support, cross-geo tagging |
| [Microsoft Purview — Customer Key overview][customer-key] | Customer Key coverage including Copilot interactions |
| [Microsoft Purview — Double Key Encryption][dke] | DKE blocks Copilot access, at rest and in use |
| [Work IQ overview][work-iq-overview] | REST/MCP/A2A surfaces, licensing model, Workspaces |
| [Microsoft Graph — Change notifications overview][change-notifications] | App-only tenant-sweep mechanism (push) |
| [Microsoft Graph — Delta query overview][delta-query] | App-only tenant-sweep mechanism (pull) |
| [Work IQ API — MCP overview][mcp-work-iq] | User-bound MCP access, no named client product |
| [Claude Code — Model Context Protocol (MCP)][code-mcp] | OAuth 2.0 remote-MCP client support, managed configuration |
| [Copilot Studio — Authoring: add other agents][add-other-agents] | Child/Connected agent reuse rule, no depth limit |
| [Copilot Studio — Add an Agent2Agent agent][agent-to-agent] | A2A protocol connections |
| [Copilot personalization and memory][copilot-memory] | Preview, per-user, siloed, no audit log |
| [Copilot Studio — Memory overview][studio-memory] | Preview, per-user-per-agent, 28-day auto-delete |
| [Microsoft Purview — Audit for Copilot][audit-copilot] | GA audit logging of Copilot/agent interactions |
| [Office 365 Management Activity API reference][mgmt-activity-api] | SIEM export path for audit data |
| [Copilot Studio — Advanced environment-level agent telemetry][agent-telemetry] | Preview OpenTelemetry export, excludes declarative agents |
| [Defender XDR — AI agent detection and protection][defender-agent-detection] | Public-preview Agent 365 telemetry detection |
| [Microsoft Copilot Studio connector (Power Platform)][copilot-studio-connector] | "Execute Agent" / "Execute Agent and wait" actions |
| [Copilot APIs — Chat API][chat-api] | Delegated (work or school) only with seven required permissions, application and personal accounts "Not supported", beta; text-only, no actions |
| [Microsoft Graph — aiInteractionHistory: getAllEnterpriseInteractions][interaction-export-api] | App-only, read-only compliance export |
| [Schedule your most used Copilot prompts][scheduled-prompts] | Scheduled prompts, capped at 10, no preview marker |
| [Copilot Studio — Authoring triggers][studio-triggers] | Recurrence/event triggers, author-credential auth |
| [Get started with Workflows in Microsoft 365 Copilot][workflows-agent-start] | Frontier early access, not GA |
| [Roadmap feed 491632][rm-workflows-app] | Unified Workflows app (Teams + SharePoint) |
| [Roadmap feed 502875][rm-package-api] | Package Management API preview/GA timing |
| [Roadmap feed 545896][rm-docgen] | Structured document generation GA timing |
| [Roadmap feed 558448][rm-agent365] | Agent 365 GA timing |
| [Roadmap feed 559800][rm-sp-custom-skills] | Copilot in SharePoint custom-skills preview/GA timing |
| [Microsoft 365 Copilot pricing — Enterprise][m365-copilot-pricing] | Pricing pointer only, no figures reproduced |
| [Microsoft 365 Copilot pricing — Copilot Studio][copilot-studio-pricing] | Pricing pointer only, no figures reproduced |
| [Microsoft Agent 365][agent365-pricing] | Pricing pointer (read 2026-12-03) |
| [Work IQ general availability][work-iq-ga] | GA date, licensing model, "illustrative"-labelled pricing examples |
| [Power Automate pricing][power-automate-pricing] | Pricing pointer only, no figures reproduced |
| [Claude pricing][claude-pricing] | Pricing pointer only, no figures reproduced |
| [SharePoint blog — "SharePoint AI innovations hit GA…" (2026-09-25)][sp-ga-2026-09-25] | Skills licence inclusion, OneDrive GA date, Frontier rollout; text read via the blog's RSS feed |
| [SharePoint blog — What's new, September 2026][sp-whats-new-2026-09] | Personal-skill reuse across sites, evaluate before sharing |
| [SharePoint blog — What's new, October 2026][sp-whats-new-2026-10] | Quick access to skills, company-terms skill example |
| [Copilot Studio — Authors access (troubleshoot)][studio-authors-access] | Authors setting does not revoke access; three conditions for a block |
| [Microsoft 365 admin — Agent settings][agent-settings] | Seven agent settings, sharing control scope |
| [Power Platform — Environments overview][pp-environments] | Default environment: every licensed user is a maker |
| [Microsoft 365 admin — Message center][message-center] | E-mail digest options |
| [Microsoft Graph — Service communications API][service-comms-api] | Programmatic (JSON) access to Message center and Service health |
| [Track message center tasks in Planner][mc-planner-sync] | Message center → Planner one-way sync |
| [View service health][service-health] | Service health notification channels |
| [Microsoft 365 Roadmap RSS feed][roadmap-rss] | Full-roadmap RSS 2.0 feed |
| [pnp/sharepoint-skills][pnp-skills] (secondary — prior art, not evidence) | "Skills for Copilot in SharePoint": MIT community catalog in the [PnP][pnp-home] org (Microsoft 365 & Power Platform community); says it is "not official Microsoft documentation". SKILL.md samples and Agent Assets path conventions |
| [Copilot Cowork — application card][cowork-app-card] | Models, approvals, custom skills, plugins |
| [Copilot Cowork — what's new][cowork-whats-new] | GA date, model timeline, Edge local browsing, usage-based billing, MCP apps |
| [Copilot Cowork — Research Preview announcement][cowork-announce-blog] | Claude Cowork technology integration, sandboxed cloud execution |
| [Copilot Cowork — now available in Frontier][cowork-frontier-blog] | Frontier availability date |
| [The new Copilot: Home, Code and Autopilot][new-copilot-blog] | Autopilot/Scout rename, Managed Runtime preview, UBB models |
| [Copilot Studio blog — Copilot Managed Runtime][managed-runtime-blog] | David Blyth, 2026-09-25: Managed Runtime host and SDK "introduced in public preview" |
| [Use Copilot Code (Frontier)][code-use] | Local/cloud execution, Managed Runtime publishing |
| [Copilot Code — application card][code-app-card] | Model list (Claude + GPT), subprocessor posture, entitlement metering |
| [What is Copilot Managed Runtime][managed-runtime-overview] | Four build paths, apps-not-agents framing |
| [Copilot Managed Runtime licensing FAQ][managed-runtime-licensing-faq] | Credit rate, harness rename, build/run billing split |
| [Use the Microsoft Copilot harness with prompt agents][foundry-copilot-harness] | Foundry harness definition, tools, skills |
| [Declarative agent manifest schema 1.9][manifest-1-9] | 15 capabilities, Fabric, `agent_skills`, availability categories |
| [AB-900 — Copilot and Agent Administration Fundamentals][ab-900] | GA, level, last-updated date, overview |
| [AB-620 — AI Agent Builder Associate][ab-620] | GA, level, Microsoft Copilot harness update note (read 2026-12-03) and December 18, 2026 credential update (verbatim, read 2026-12-03); "Last Updated" 12/18/2026 with the notice gone (read 2026-12-23) |
| [Exam AB-620 study guide][ab-620-guide] | "Skills measured as of December 18, 2026" and the change log against the earlier objectives (read 2026-12-23) |
| [AB-100 — Agentic AI Business Solutions Architect Expert][ab-100] | Expert level, prerequisite list, November 16 2026 update done (verbatim, read 2026-12-03) |
| [Exam AB-100 study guide][ab-100-guide] | "Skills measured as of January 11, 2027" (read 2026-12-29) |
| [AB-100 exam page][ab-100-exam] | Prerequisite options still listing retired PL-200 and MB-280 (read 2026-12-03) |
| [AZ-401 exam page][az-401-exam] | Agentic DevOps Engineer Expert exam, title without "(beta)" (updated 2026-12-28, read 2026-12-29) |
| [Applied Skill: Build an agent in Microsoft Copilot Studio][apl-copilot-studio-agent] | Content "significantly updated as of November 13, 2026" (read 2026-12-03) |
| [AB-730 — AI Business Professional][ab-730] | Beginner level, last-updated date, overview |
| [AB-731 — AI Transformation Leader][ab-731] | Beginner level, last-updated date, overview |
| [AI-103 — Azure AI Apps and Agents Developer Associate][ai-103] | Associate level, last-updated date, overview |
| [AI-500 — Multi-Agent AI Solutions Expert][ai-500] | Expert level, AI-103 prerequisite, no "(beta)" marker (contra poster), page updated 2026-09-29 |
| [SC-500 — Cloud and AI Security Engineer Associate][sc-500] | Associate level, last-updated date, practice assessment now available (read 2026-12-03) |
| [AB-650 — Microsoft 365 and AI Services Administrator Associate][ab-650] | Scope, level, page-update date, no practice assessment (read 2026-12-03) |
| [Credential retirement — Microsoft Learn][cred-retirement] | Authoritative retirement dates for AI-102, PL-200, AZ-500, and three Applied Skills scenarios; no successor named for any |
| [Community Hub — "The AI job boom continues"][ai-business-creds-blog] | PL-200 → AB-410 successor named; linked from the PL-200 Learn page (read 2026-12-03) |
| [Azure AI Engineer Associate (retired)][ai-102-cert] | AI-102 retirement notice, no successor named |
| [Power Platform Functional Consultant Associate (retired)][pl-200-cert] | PL-200 retirement date, no successor named |
| [Azure Security Engineer Associate (retired)][az-500-cert] | AZ-500 retirement date, no successor named |
| [Certification poster (PDF)][cert-poster-pdf] | Discovery aid only — not cited for any status in the table above; still shows retired codes (PL-200, AZ-500) and labels AI-500 "(Beta)", contradicted by Learn |
| [Microsoft Copilot blog — Ignite 2026 (2026-11-17)][ignite-2026-blog] | Announced GA of Copilot Managed Runtime and Home, Copilot Code GA "in the coming weeks," Autopilot rolling out to Frontier |
| [Frontier admin guide][frontier-admin], [Frontier for individuals][frontier-individuals], [Agent 365 Frontier][frontier-agent365], [What is Frontier][frontier-what-is], [App Builder (Frontier)][frontier-app-builder] | Three programs: roles, toggles, licences, terms, regions, named items (2026-11-18) |
| [Compare E3, E5, E7][m365-licence-compare], [Copilot licence options][copilot-licence-options], [E7 announcement (Microsoft 365 blog)][e7-m365-blog], [Agent 365 agent settings][a365-agent-settings], [M365 Maps][m365maps], [MSPortals.io][msportals] | Licences subsection; the last two are third-party navigation aids |
| [Microsoft Foundry overview][foundry-overview], [Agent 365 overview][agent365-overview], [Microsoft Graph overview][graph-overview] | Kind-of-thing characterisations in the disambiguation table |

[sp-skills]: https://learn.microsoft.com/en-us/sharepoint/copilot-in-sharepoint-skills
[sp-get-started]: https://learn.microsoft.com/en-us/sharepoint/copilot-in-sharepoint-get-started
[sp-doc-gen]: https://learn.microsoft.com/en-us/sharepoint/copilot-in-sharepoint-structured-document-generation
[agent365-overview]: https://learn.microsoft.com/en-us/microsoft-agent-365/overview
[byo-mcp]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server
[package-api]: https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/admin-settings/package/overview
[agent-registry-beta]: https://learn.microsoft.com/en-us/graph/api/resources/agentregistry
[utcm-setup]: https://learn.microsoft.com/en-us/graph/utcm-authentication-setup
[eudb-subprocessor]: https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor
[eudb-apps-setting]: https://learn.microsoft.com/en-us/copilot/implement/copilot-anthropic-apps
[eudb-euboundary-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/11/05/bringing-claude-models-in-microsoft-copilot-into-the-eu-data-boundary/
[flex-routing]: https://learn.microsoft.com/en-us/microsoft-365/copilot/copilot-flex-routing
[claude-foundry]: https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry
[code-mcp]: https://code.claude.com/docs/en/mcp
[claude-foundry-privacy]: https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/claude-models/data-privacy
[m365-edp]: https://learn.microsoft.com/en-us/copilot/plan/enterprise-data-protection
[m365-priv]: https://learn.microsoft.com/en-us/copilot/plan/microsoft-365-copilot-privacy
[pt-universal]: https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all
[pt-glossary]: https://www.microsoft.com/licensing/terms/product/Glossary/all
[pt-m365]: https://www.microsoft.com/licensing/terms/product/Microsoft365/all
[ccc-mitigations]: https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/customer-copyright-commitment
[foundry-publish-copilot]: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot
[foundry-workflow]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow
[agent-framework-structured-outputs]: https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs
[credits-setup]: https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-copilot-credits-setup
[credits-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-overview-copilot-credits
[byom-prompts]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/bring-your-own-model-prompts
[copilot-model-select]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-select-agent-model
[customer-key]: https://learn.microsoft.com/en-us/purview/customer-key-overview
[dke]: https://learn.microsoft.com/en-us/purview/double-key-encryption
[work-iq-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/
[change-notifications]: https://learn.microsoft.com/en-us/graph/change-notifications-overview
[delta-query]: https://learn.microsoft.com/en-us/graph/delta-query-overview
[mcp-work-iq]: https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/work-iq/mcp/overview
[add-other-agents]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents
[agent-to-agent]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-agent-to-agent
[copilot-memory]: https://learn.microsoft.com/en-us/microsoft-365/copilot/copilot-personalization-memory
[studio-memory]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/memory-overview
[audit-copilot]: https://learn.microsoft.com/en-us/purview/audit-copilot
[mgmt-activity-api]: https://learn.microsoft.com/en-us/office/office-365-management-api/office-365-management-activity-api-reference
[agent-telemetry]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-environment-level-agent-telemetry
[defender-agent-detection]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection
[copilot-studio-connector]: https://learn.microsoft.com/en-gb/connectors/microsoftcopilotstudio
[chat-api]: https://learn.microsoft.com/microsoft-365/copilot/extensibility/api/ai-services/chat/copilotroot-post-conversations
[interaction-export-api]: https://learn.microsoft.com/en-us/graph/api/aiinteractionhistory-getallenterpriseinteractions
[scheduled-prompts]: https://support.microsoft.com/en-us/topic/schedule-your-most-used-copilot-prompts-29dfd5fb-211a-4515-88a6-730b8074e489
[studio-triggers]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about
[workflows-agent-start]: https://support.microsoft.com/topic/get-started-with-workflows-in-microsoft-365-copilot-8c6aba25-db31-443d-8319-bc79747b280a
[rm-workflows-app]: https://www.microsoft.com/microsoft-365/RoadmapFeatureRSS/491632
[rm-docgen]: https://www.microsoft.com/microsoft-365/RoadmapFeatureRSS/545896
[rm-agent365]: https://www.microsoft.com/microsoft-365/RoadmapFeatureRSS/558448
[rm-package-api]: https://www.microsoft.com/microsoft-365/RoadmapFeatureRSS/502875
[rm-sp-custom-skills]: https://www.microsoft.com/microsoft-365/RoadmapFeatureRSS/559800
[m365-copilot-pricing]: https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/enterprise
[copilot-studio-pricing]: https://www.microsoft.com/en-us/microsoft-365-copilot/pricing/copilot-studio
[agent365-pricing]: https://www.microsoft.com/en-us/microsoft-agent-365
[work-iq-ga]: https://www.microsoft.com/en-us/licensing/news/work-iq-general-availability
[power-automate-pricing]: https://www.microsoft.com/en-us/power-platform/products/power-automate/pricing
[claude-pricing]: https://platform.claude.com/docs/en/about-claude/pricing
[pnp-skills]: https://github.com/pnp/sharepoint-skills
[sp-ga-2026-09-25]: https://techcommunity.microsoft.com/blog/spblog/sharepoint-ai-innovations-hit-ga-powering-new-copilot-app-and-agents/4555724
[sp-whats-new-2026-09]: https://techcommunity.microsoft.com/t5/microsoft-sharepoint-blog/what-s-new-in-copilot-in-sharepoint-september-2026/ba-p/4535422
[sp-whats-new-2026-10]: https://techcommunity.microsoft.com/t5/microsoft-sharepoint-blog/what-s-new-in-copilot-in-sharepoint-october-2026/ba-p/4535423
[studio-authors-access]: https://learn.microsoft.com/en-us/troubleshoot/power-platform/copilot-studio/licensing/authors-access
[agent-settings]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-settings
[mc-planner-sync]: https://learn.microsoft.com/en-us/office365/planner/track-message-center-tasks-planner
[message-center]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center
[service-comms-api]: https://learn.microsoft.com/en-us/graph/api/resources/service-communications-api-overview
[pp-environments]: https://learn.microsoft.com/en-us/power-platform/admin/environments-overview
[service-health]: https://learn.microsoft.com/en-us/microsoft-365/enterprise/view-service-health
[roadmap-rss]: https://www.microsoft.com/releasecommunications/api/v2/m365/rss
[pnp-home]: https://pnp.github.io/
[cc-skills-doc]: ../../cc-native/agents-skills/CC-skills-adoption-analysis.md
[cowork-app-card]: https://learn.microsoft.com/en-us/copilot/cowork/responsible-ai/copilot-cowork-application-card
[cowork-whats-new]: https://learn.microsoft.com/en-us/copilot/cowork/whats-new
[cowork-announce-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/03/09/copilot-cowork-a-new-way-of-getting-work-done/
[cowork-frontier-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/03/30/copilot-cowork-now-available-in-frontier/
[new-copilot-blog]: https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/
[managed-runtime-blog]: https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-where-you-want-run-with-confidence-now-microsoft-hosts-and-manages-the-code-created-by-copilot/
[code-use]: https://learn.microsoft.com/en-us/copilot/code/use-code
[code-app-card]: https://learn.microsoft.com/en-us/copilot/code/responsible-ai/copilot-code-application-card
[managed-runtime-overview]: https://learn.microsoft.com/en-us/copilot/managed-runtime/overview
[managed-runtime-licensing-faq]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-faq?view=o365-worldwide
[foundry-copilot-harness]: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness
[manifest-1-9]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-manifest-1.9
[ab-900]: https://learn.microsoft.com/en-us/credentials/certifications/copilot-and-agent-administration-fundamentals/
[ab-620]: https://learn.microsoft.com/en-us/credentials/certifications/ai-agent-builder-associate/
[ab-620-guide]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-620
[ab-100]: https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-solutions-architect/
[ab-730]: https://learn.microsoft.com/en-us/credentials/certifications/ai-business-professional/
[ab-731]: https://learn.microsoft.com/en-us/credentials/certifications/ai-transformation-leader/
[ai-103]: https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/
[ai-500]: https://learn.microsoft.com/en-us/credentials/certifications/multi-agent-ai-solutions-expert/
[sc-500]: https://learn.microsoft.com/en-us/credentials/certifications/cloud-and-ai-security-engineer-associate/
[cred-retirement]: https://learn.microsoft.com/en-us/credentials/support/credential-retirement
[agent365-ga-blog]: https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/
[a365-data-residency]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance
[a365-connected-platforms]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms
[a365-connected-claude]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-anthropic-claude
[a365-third-party-obs]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability
[copilot-search-faq]: https://learn.microsoft.com/en-us/copilot/manage/copilot-search-faq
[sp-ignite-2026]: https://techcommunity.microsoft.com/blog/spblog/sharepoint-and-onedrive-at-microsoft-ignite-2026-putting-ai-powered-content-to-w/4535416
[onedrive-copilot-support]: https://support.microsoft.com/en-us/onedrive/get-started-with-copilot-in-onedrive
[ab-100-exam]: https://learn.microsoft.com/en-us/credentials/certifications/exams/ab-100/
[az-401-exam]: https://learn.microsoft.com/en-us/credentials/certifications/exams/az-401/
[ab-100-guide]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100
[ab-730-guide]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-730
[ab-731-guide]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-731
[cert-guides]: ../../sdlc-lcm/ai-certifications-landscape.md#exam-study-guides-skills-measured
[apl-copilot-studio-agent]: https://learn.microsoft.com/en-us/credentials/applied-skills/build-an-agent-in-microsoft-copilot-studio/
[ab-650]: https://learn.microsoft.com/en-us/credentials/certifications/ai-services-administrator-associate/
[ai-business-creds-blog]: https://aka.ms/AIBusinessCredentialsBlog
[ai-102-cert]: https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-engineer/
[pl-200-cert]: https://learn.microsoft.com/en-us/credentials/certifications/power-platform-functional-consultant-associate/
[az-500-cert]: https://learn.microsoft.com/en-us/credentials/certifications/azure-security-engineer/
[cert-poster-pdf]: https://arch-center.azureedge.net/Credentials/Certification-Poster_en-us.pdf
[ignite-2026-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
[frontier-admin]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier?view=o365-worldwide
[frontier-individuals]: https://www.microsoft.com/en-us/copilot/resources/frontier-individuals
[frontier-agent365]: https://learn.microsoft.com/en-us/microsoft-agent-365/frontier
[frontier-what-is]: https://support.microsoft.com/en-us/microsoft-365-copilot/what-is-frontier
[m365-licence-compare]: https://learn.microsoft.com/en-us/copilot/plan/compare-copilot-e3-e5-e7
[copilot-licence-options]: https://learn.microsoft.com/en-us/copilot/plan/copilot-license-options
[e7-m365-blog]: https://www.microsoft.com/en-us/microsoft-365/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents/
[a365-agent-settings]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings
[m365maps]: https://m365maps.com/
[msportals]: https://msportals.io/
[frontier-app-builder]: https://support.microsoft.com/en-us/microsoft-365-copilot/build-apps-with-microsoft-365-copilot-frontier
[foundry-overview]: https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
[graph-overview]: https://learn.microsoft.com/en-us/graph/overview
[frontier-tuning]: https://learn.microsoft.com/microsoft-365/copilot/copilot-tuning-overview
