---
title: Microsoft 365 Copilot Analysis — SharePoint Skills, Copilot Studio, Work IQ, Agent 365
purpose: First-party fact-check and practitioner how-to for the Microsoft 365 Copilot ecosystem, from SharePoint Skills and Copilot Studio to Agent 365, Cowork and Researcher.
created: 2026-10-21
updated: 2026-12-03
validated_links_on: 2026-11-22
status: assess
---

**Details:** Covers four separately versioned products from the original 2026-10-21 pass — Copilot
in SharePoint, Microsoft Copilot Studio, Work IQ, and Microsoft Agent 365 — plus six more added in a
2026-11-12 pass: Copilot Cowork, the new Copilot (Home/Copilot Code/Autopilot), Copilot Managed
Runtime, declarative agents, Researcher/Analyst, and the build-path SDKs — each at its own GA/preview
stage; no single version string applies to "Microsoft 365 Copilot" as a whole. A separate
[Training and certification](#training-and-certification) section, added the same day, covers the
agent-relevant Microsoft credentials. The 2026-11-18 extension adds the three Frontier programs,
a "What each name is" disambiguation table, and a Licences subsection (under Pricing). See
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
> see [Microsoft Copilot Cowork](#microsoft-copilot-cowork-ga-june-2026) below.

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
- Anthropic's models are excluded from the EU Data Boundary outright, and disabled by default for
  customers within the EU Data Boundary and in the UK; Claude's own hosting on Microsoft Foundry
  has no EU-region deployment type either — a gap on both sides of this integration, stated here
  without favoring either vendor. A 2026-11-05 Microsoft blog post announces an end-of-2026 change
  that would move Claude processing into the Boundary for EU/EFTA tenants, but it has not shipped
  as of this update. On 2026-12-09 the EU/EFTA/UK setting changes: tenants that never chose an
  option get Claude enabled for all users. See
  [Residency](#residency-anthropic-excluded-from-the-eu-data-boundary-claude-on-foundry-has-no-eu-data-zone-either).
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

As of **2026-10-21** for the original 85-claim pass below; six further products were checked
directly against vendor pages in a later pass on **2026-11-12** (see
[Microsoft Copilot Cowork](#microsoft-copilot-cowork-ga-june-2026) onward). Covers: Copilot in
SharePoint (Skills, structured document generation), Microsoft Copilot Studio (model selection,
knowledge sources, tools, MCP, agent flows), Work IQ, Microsoft Agent 365 (registry, governance,
licensing, APIs), the EU Data Boundary/Flex Routing/Multi-Geo residency story, Microsoft Foundry
facts that intersect with this family (structured outputs, workflow retirement, publishing an agent
into Copilot), and adjacent SharePoint/Power Automate automation mechanics (Rules, Quick Steps,
triggers, approvals, connectors). Also covers Claude's contractual posture and an encryption
trade-off (Customer Key vs. Double Key Encryption) where they intersect with this family, eight
recurring operational/automation scenarios assessed against the same vendor documentation, a
numbers-free pointer to each surface's current pricing page, and — from the 2026-11-12 pass —
Microsoft Copilot Cowork, the new Copilot (Home/Copilot Code/Autopilot), Copilot Managed Runtime,
declarative agents' extensibility surface, Researcher and Analyst, and the Microsoft 365/Agent 365
SDKs and Agent Store. The 2026-11-18 pass adds the
[Microsoft agent stack](#microsoft-agent-stack-2026-11-18): computer-using agents (incl. Project
Opal), the Frontier program, Agent Builder, Foundry Agent Service and the Microsoft IQ grounding
layers.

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
   [Microsoft Copilot Cowork](#microsoft-copilot-cowork-ga-june-2026) below): up to 50
   user-authored skills at `Documents/Cowork/skills/{name}/SKILL.md` [cowork-app-card].
5. **Microsoft Foundry's Copilot harness skills** — versioned Foundry resources attached to a
   prompt agent's definition, unrelated to Microsoft 365 Copilot entirely (see
   [Microsoft Copilot Managed Runtime](#microsoft-copilot-managed-runtime-preview) below)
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
[Declarative agents](#declarative-agents) below for the full manifest 1.9 capability list.

### Governance: Agent 365 covers agents, not SharePoint skills

- Microsoft Agent 365 reached general availability for the commercial segment on a per-user basis
  on 2026-05-01 ([agent365-overview]; the GA blog of that day: "General availability starts today
  for Agent 365." [agent365-ga-blog]; roadmap feed [RM558448][rm-agent365] gives only "May
  CY2026") and now provides one registry and one set of lifecycle actions (approve, block, delete,
  pin, reassign owner) across Copilot Studio agents, Foundry agents, Agent Builder agents,
  SharePoint-type declarative agents, Agents Toolkit agents, and synced third-party agents. The
  same blog prices it: "available in Microsoft 365 E7 or standalone at USD15 per user per month"
  (read 2026-12-03) [agent365-ga-blog].
- **Claude Code discovery was announced, not shipped, at GA.** The GA blog says local agents are
  discovered through Defender and Intune "starting with OpenClaw and expanding soon to other widely
  used agents like GitHub Copilot CLI and Claude Code" [agent365-ga-blog]: on 2026-05-01 Claude
  Code was not covered. Current status not re-checked.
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
  either vendor page says skills are excluded.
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

### Residency: Anthropic excluded from the EU Data Boundary; Claude-on-Foundry has no EU Data Zone either

- Anthropic models deployed in Microsoft 365 Copilot, Researcher, Copilot Studio, Power Platform,
  and Copilot in Microsoft 365 apps "are currently excluded from the EU Data Boundary," and
  "Customers within the EU Data Boundary and customers in the UK have Claude models disabled by
  default" [eudb-subprocessor] — two separate facts, not one: the exclusion itself is outright, not
  a default that can be toggled from inside the boundary; the disablement is the separate,
  opt-in-able default for in-scope customers.
- Flex Routing — the feature that can send a request outside a tenant's home region — is on by
  default for eligible tenants created after 2026-03-25; for eligible tenants that existed on or
  before that date, Microsoft's own page encourages administrators to check the setting directly
  rather than assume a default one way or the other [flex-routing]. Multi-Geo tenants are outside
  the EU Data Boundary's scope entirely, even when their primary region is listed as being in the
  EU or EFTA [flex-routing].
- **A change to this exclusion is announced but not yet shipped.** A 2026-11-05 Microsoft Copilot
  blog post states that "by the end of 2026, organizations in the European Union (EU) and
  the European Free Trade Association (EFTA)" will gain a setting — "disabled by default in the EU
  and EFTA" — that admins can turn on tenant-wide or for selected users and groups; once enabled,
  "processing for these models will move into the EU Data Boundary automatically," and
  organizations already using Claude under the existing opt-in "won't need to take any action" when
  it ships. The post names Chat, Copilot in Microsoft 365 apps, Copilot Cowork, and Copilot Code as
  the experiences Claude already powers; it does not name Researcher or Copilot Studio
  [eudb-euboundary-blog]. As of this post, Claude models remain excluded from the Boundary today —
  this is a stated roadmap item with no shipped date beyond "end of 2026," not a current-state
  change to the exclusion described above.
- Copilot Studio's own per-agent model dropdown lets a maker add external models from Anthropic,
  xAI, or Mistral; in the product's regional-availability table, Anthropic's rows are tagged "GA
  (cross-geo)" in the Europe column while some other vendors' rows read plain "GA" in the same
  column [copilot-model-select].
- Turning external models on takes two switches, not one: admins must "Turn on external models in
  Power Platform admin center for the environment or the environment group" **and** "Allow access
  to each external model provider in the Microsoft 365 admin center" [copilot-model-select].
- Government clouds: "As of July 22, 2026, a new setting is available in the Microsoft 365 admin
  center that allows non-federal customers in Government Community Cloud (GCC) to use Claude
  models"; Claude models "aren't available for federal customers in GCC or for any customers in
  GCC High and Department of Defense (DoD) environments" [eudb-subprocessor]. "They're also not
  available in other sovereign clouds."
- Separately, Microsoft introduced a Microsoft 365 admin center setting on 2026-04-03 letting
  EU/EFTA/UK tenant administrators enable Anthropic as the default model for Copilot in Microsoft
  365 apps — an opt-in setting, off by default, with no preview label on the page documenting it
  [eudb-subprocessor]. The setting's own page qualifies that: it "is enabled by default for tenants
  in the EU, EFTA, and UK that were created after March 25, 2026"; older tenants are asked to check
  theirs [eudb-apps-setting].
- **That default changes on 2026-12-09** (Microsoft Learn, page dated 2026-11-20, read 2026-11-23)
  [eudb-apps-setting]. The "All users for Microsoft 365 apps only" option goes away, and the
  remaining options become "All users", "No users" and "Specific users and groups". Tenants that
  chose the removed option, **or made no selection**, move to "All users", so Claude models
  become enabled for them; "No users" and the other selections are kept, under the shorter names. Microsoft says the
  change simplifies the controls "as part of Claude models from Anthropic coming into the EU Data
  Boundary starting in December 2026", and recommends that admins check the Anthropic subprocessor
  setting before that date. Until then, Claude processing in Excel, PowerPoint and Word "occurs
  outside of the EU Data Boundary".
- Outside those regions the default is the opposite: "Microsoft enables Claude models on by default
  for most customers in commercial cloud (excluding EU/EFTA and UK)." EU, EFTA and UK
  organizations that "previously opted in to use Claude models under Anthropic's separate
  commercial terms and data processing agreement" now "need to opt in again"; the toggle starts
  **Off**. The page (revised 2026-11-20) gives no date or reason for the re-opt-in
  [eudb-subprocessor].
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
   M365-side page documents that "to enable this change, Anthropic has onboarded as a Microsoft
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
   safety classification scores for up to seven years" [eudb-subprocessor]. The page names Claude
   Fable 5 and Claude Mythos 5 as examples of these Data Retention models. The page does not itself name which of
   Anthropic's own terms then governs this variant. Copilot Cowork's own what's-new log gives a
   concrete, dated instance of this variant in practice: the preview "Claude Fable 5" model is "off
   by default; an admin turns it on in the Microsoft 365 admin center under Copilot settings," and
   "Fable 5 requires data retention, so your prompts and responses for that model are retained by
   the model provider, and Cowork shows a banner while it's selected" [cowork-whats-new]
   (2026-06-16 entry).

A direct Anthropic API relationship — outside this Microsoft-integrated family entirely — is a
fourth, separate path with its own terms and is not covered by any of the three above.

**Which posture applies is per model, not per vendor.** The same page says "for certain
organizations, Fable 5.1 is available with Anthropic acting as a subprocessor", with no retention of
customer content, while "Anthropic models with Data Retention (such as Fable 5.0)" are "off by
default for all scenarios" [eudb-subprocessor]. Check the posture of the exact model in use, not
"Claude" in general.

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

The six subsections below (through [Build paths](#build-paths)) come from a separate, later
first-party pass on **2026-11-12**, covering products the original 2026-10-21 pass didn't reach.
**They are not part of the 85-claim Results count above** — most give a sourced finding rather
than a `checked`/verdict pair, and a verdict is noted only where one is warranted.

### Microsoft Copilot Cowork (GA June 2026)

Microsoft's own application card defines Cowork as "an AI-powered agentic system that carries out
multi-step tasks on your behalf across Microsoft 365," where "sensitive actions require your
explicit approval before they're executed" [cowork-app-card]. **Microsoft Copilot Cowork is not
Anthropic's Claude Cowork** — see the disambiguation above.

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
  | Model picker page [cowork-models] | ms.date 2026-11-06, updated 2026-11-26; read 2026-12-03 | Auto (default, Fast option), GPT 6.2 Sol (Microsoft-hosted), GPT 6.2 Astra (OpenAI as subprocessor), Claude Opus 5.5 (Fast option), Claude Sonnet 5.5, Claude Fable 5.2, Grok 4.7 (xAI as "independent processor"). Claude is "Available in Anthropic-supported regions"; admins can turn models off in the admin centre under Copilot > Settings; "If your organization is within the EU Data Boundary, only GPT models are supported." The application card row above still names "Claude Sonnet 4.6 and Claude Opus 4.7" |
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
  [Two things called "skill"](#two-things-called-skill-and-one-feature-often-paired-with-them).
- **App Store plugins:** "A package distributed through the Microsoft 365 App Store that extends
  Cowork with new skills and connectors. Plugins can be built by Microsoft, partners, or your
  organization" [cowork-app-card].
- **MCP UI widgets:** the what's-new log lists "MCP apps support — Author and render interactive UI
  widgets from your MCP server in Copilot Cowork" as a June 2026 GA-timed addition
  [cowork-whats-new].
- **Usage-based billing:** "Cowork now uses usage-based billing. Admins see usage in the Microsoft
  365 admin center and can set per-user or per-group limits" [cowork-whats-new]. The GA blog gives a
  rate: "PayGo is priced at $0.01 per Copilot Credit," with a pre-purchase (P3) discount option
  [cowork-ga-blog] (2026-06-16; re-check before quoting — see [Pricing](#pricing)). The same blog's
  footnoted comparison states "Copilot Cowork on average was 30-40% cheaper" than "Claude Cowork
  with their Microsoft 365 connector" — Microsoft's own vendor comparison, not independently
  re-verified here [cowork-ga-blog].

### The new Copilot (2026-09-25): Home, Copilot Code, Autopilot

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
[The Frontier program](#the-frontier-program).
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
[cowork-whats-new], and the EU Data Boundary section above names "Claude Fable 5" and "Claude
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

### Microsoft Copilot Managed Runtime (preview)

"Copilot Managed Runtime hosts Microsoft 365 line-of-business **applications** that automatically
inherit organizational governance, security, and compliance controls from the moment they're
created" [managed-runtime-overview] (2026-10-05, updated 2026-11-06) — it hosts **apps**. The
admin overview, re-read 2026-11-18, words this as helping teams "build and run line-of-business
agentic applications" [managed-runtime-admin]; it is still an app host, not a runtime that runs
agents for you. Up to the 2026-11-18 read, every page in this cluster carried a preview notice ("This is a
preview feature" on three of them [managed-runtime-overview], "This feature is in preview" on the
security page [managed-runtime-security]).
**GA announced; the Learn notices are gone (read 2026-11-28):** Microsoft's Ignite post of
2026-11-17 says apps are hosted "with the Copilot Managed Runtime, generally available today"
[ignite-2026-blog]. On 2026-11-28 none of the thirteen cluster pages read (the overview, admin overview,
security page and licensing FAQ, plus the nine under [Admin pages](#admin-pages-read-2026-11-28)) showed a
preview notice in the page body or "During preview" in the rendered text or the raw HTML, which fits the
announcement, though the security-and-compliance admin page still has "(preview)" in its title
[managed-runtime-security-compliance]; no page states "generally available" for the host, so GA stays announced, not
documented. This section's heading keeps "(preview)" because sub-features still carry it:
Monitor metrics and alerts [managed-runtime-monitoring], [managed-runtime-inventory], the Fabric
backend integration and Power Platform role-based access control (RBAC) for the admin center [managed-runtime-governance]
[managed-runtime-roles]. GA of the host does not make every build path GA: app creation in Copilot
Studio is still "in preview" [studio-overview], and Cowork's App skill is still listed as Frontier
[cowork-whats-new].

"All four paths produce the same kind of artifact: an app that runs in Copilot Managed Runtime"
[managed-runtime-overview]:

| Path | Who it's for | Default enablement |
|---|---|---|
| Cowork (app builder skill) | Business users describing an app in chat | Requires Frontier; "On by default through Frontier program" once onboarded, otherwise unavailable [managed-runtime-admin] |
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
- **Entra ID, default governance:** "Each developer works in a personal, Microsoft-managed
  sandbox"; "Every app uses Microsoft Entra ID—no extra identity configuration needed"; and
  "Conditional access, data loss prevention (DLP), advanced connector policies, sharing limits, and
  data source restrictions apply to every app by default" [managed-runtime-admin] (2026-11-09).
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

#### Admin pages (read 2026-11-28)

Each row adds only what the admin overview, security page and licensing FAQ above do not state. The
pages in this table show ms.date 2026-11-17 unless noted.

| Page | What it adds |
|---|---|
| Default governance [managed-runtime-governance] | A Microsoft-managed default environment group (scoped to Everyone, undeletable) holds the rules: routing, connectors and MCP servers, sharing, content security policy (CSP) and Fabric backend. Allow list: 19 first-party connectors and 12 first-party MCP servers (read 2026-11-28); open-ended HTTP, Office Script and Dataverse unbound-action calls are blocked. Taking over the connector policy stops Microsoft's automatic updates. Sharing defaults: organisation-wide links on, guests off, and guests cannot open apps even when on (a stated known issue). CSP is enforced by default (`default-src 'self'`, `connect-src 'self'`, `worker-src 'none'`) with a report-only mode for rollout. External artifacts are off by default |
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

### Three things called "harness"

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

### Declarative agents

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
[Two things called "skill"](#two-things-called-skill-and-one-feature-often-paired-with-them) above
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
  [Pricing](#pricing).

### Researcher and Analyst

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

### Build paths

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

#### Extensibility framing (Learn, read 2026-11-22)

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

#### Microsoft Graph Copilot APIs (Learn, read 2026-11-26)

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
   Conditions: the organisation is in [Frontier](#the-frontier-program) with usage-based billing for the licence, Windows and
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

#### Copilot UX components (SPFx)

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

### Microsoft agent stack (2026-11-18)

Where Microsoft's agent products sit relative to each other, checked at Microsoft's own pages on
2026-11-18. Statuses move fast here: the Ignite post of 2026-11-17 announced several GAs that the
Learn pages did not yet show, so each status below names its page.

#### What each name is

The names below are often used as if they were one stack. They are different kinds of thing; the
sections after this table hold the detail.

| Name | What kind of thing | Who uses it | Where it runs / how it is bought | Relation to the others | Source |
|---|---|---|---|---|---|
| Frontier | An early-access program for pre-GA features, not a product or platform. It has three separate enrolment paths (see [The Frontier program](#the-frontier-program)) | Admins enrol a tenant; individual subscribers opt in themselves | A switch in the Microsoft 365 admin center or the Office web apps; no price of its own | Other products ship features through it (Cowork, Copilot Code, Agent 365) | [frontier-admin], [frontier-individuals] |
| Microsoft Foundry (Foundry Agent Service) | An Azure developer platform for models, agents and tools; Agent Service hosts prompt and hosted agents | Developers | An Azure resource, billed by Azure ([price basis](#foundry-as-an-agent-platform)) | Agents can publish into Copilot and Teams; Work IQ and Fabric IQ are listed platform tools for hosted agents, and Foundry IQ knowledge bases connect to its agents | [foundry-overview], [foundry-agents] |
| Copilot Studio | A low-code studio for building and managing agents and workflows | Makers and business developers | A standalone web app; billing depends on the harness you pick (the Microsoft Copilot harness and the standard harness have separate billing pages) | Makes agents that Agent 365 can list; Agent Builder is its lighter sibling ([comparison](#agent-builder-copilot-studio-and-declarative-agents)) | [studio-overview] |
| Agent 365 | An admin-side registry and governance layer (Microsoft's overview page calls it "the observability platform for AI"), not an agent builder | IT, security and compliance admins | Microsoft 365 admin center; licensed per user, "works best when using Microsoft E5" per the overview; bought inside Microsoft 365 E7 or standalone at USD15 per user per month [agent365-ga-blog] | Lists agents built in Studio, Foundry, Agent Builder and elsewhere ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)) | [agent365-overview] |
| Work IQ | A grounding layer over Microsoft 365 work data, reached over Agent-to-Agent Protocol (A2A), MCP or REST | Agent builders (any of the platforms above) | Billed in Copilot Credits | One of the four Microsoft IQ layers | [work-iq-overview], [microsoft-iq] |
| Fabric IQ / Foundry IQ | Grounding layers: business entities over OneLake data (Fabric IQ, preview); permission-aware knowledge bases (Foundry IQ, mixed GA/preview) | Data teams / agent builders | Inside Fabric and Foundry respectively | Siblings of Work IQ under Microsoft IQ ([table](#grounding-layers)) | [fabric-iq], [foundry-iq] |
| Dataverse | A data store for business applications (Power Platform and Dynamics 365 data) | App makers | Part of the Power Platform; its own licensing not checked. As agent knowledge it works for Copilot Chat users only with usage-based billing or a Copilot licence ([Licences](#licences-2026-11-18)) | Data an agent can be given access to, not an agent layer by its own page | [dataverse-intro] |
| Microsoft Fabric | An analytics platform around OneLake | Data engineers and analysts | A SaaS platform; the data agent needs a paid F2-or-higher capacity [fabric-data-agent] | Fabric IQ is a workload inside it; the Fabric data agent sits on it | [fabric-overview], [fabric-data-agent] |
| Microsoft Graph | An API: one endpoint, `graph.microsoft.com`, to Microsoft 365 and Entra data | Developers | Called with authorised access; licensing not checked | Not an agent product; the overview page does not say how Work IQ or Agent 365 use it | [graph-overview] |
| MXC (Microsoft Execution Containers) | A sandbox SDK and executor for running agent-generated code, tools and plugins on Windows, Linux and macOS; not an agent | Developers of agent hosts | Open source (MIT) on GitHub; Intune management of its Windows process containers is announced, not shipped | Adjacent containment layer: no Microsoft page this corpus read ties it to Agent 365. Its v1.1.0 (2026-11-15) adds a Windows 365 for Agents backend (listed with the experimental backends in the MXC analysis, whose launch-blog note calls Windows 365 support GA), the Cloud PC type that [Project Opal](#computer-using-agents) runs in | [microsoft-mxc-analysis.md](../infrastructure/microsoft-mxc-analysis.md) |

Copilotforce (Salesforce's plugin inside Microsoft 365 Copilot and Teams, announced 2026-11-17) is
covered in [salesforce-agentforce-analysis.md](salesforce-agentforce-analysis.md#copilotforce-salesforce-inside-microsoft-copilot-announced-2026-11-17).

#### How the products depend on each other (2026-12-03)

A summary of facts stated elsewhere in this doc, with the section that holds the detail and the
source. Rows marked with a read date add a fact from that page.

| Product | Requires | Gives / affects |
|---|---|---|
| Microsoft 365 Copilot | An add-on licence on an eligible base (E3, E5, F1, F3, Business plans); included in E7 ([Licences](#licences-2026-11-18)) | Full Copilot Chat and agent experiences, grounding on SharePoint and Graph data; SharePoint skills, Copilot Search and Analyst come with it ([Timeline](#timeline), [Researcher and Analyst](#researcher-and-analyst)) |
| Copilot Chat | Nothing extra: "available to all Microsoft 365 users" | Agents grounded on instructions or the web; organisational data needs Copilot Credits or the Copilot licence ([Licences](#licences-2026-11-18)); Copilot Search is not included ([Timeline](#timeline)) |
| Agent 365 | Microsoft 365 E7, or standalone at USD15 per user per month; the overview says it "works best when using Microsoft E5" ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)) | Registry, lifecycle actions and observability for agents; gates the BYO MCP registry, the Package Management API and Conditional Access for agents |
| Microsoft 365 E7 | A suite licence; no prerequisite stated | E5 plus Microsoft Copilot, the Entra Suite and Agent 365; the gate for Agent 365 Frontier ([Licences](#licences-2026-11-18)) |
| Entra Agent ID | Entra ID as the identity provider; Conditional Access for agents needs E7, or Agent 365 plus at least Entra ID P1 or Microsoft 365 E3 ([Roles, identity and licences](#roles-identity-and-licences)) | An agent identity per Foundry agent (from a parent blueprint); Copilot Studio agents get one too, with the creator as sponsor (per [entra-agent-identities], read 2026-12-03); Conditional Access can only block agent identities, while agent users (preview) can also be allowed from a compliant device |
| Copilot Studio | Available to all Microsoft 365 users; grounding on organisational data needs billing or a licence; whether authoring needs the Copilot licence is unsettled ([Licences](#licences-2026-11-18)) | Agents that Agent 365 lists and that get Entra agent identities; a supported client of the BYO MCP registry |
| Foundry | An Azure subscription, no seat; Foundry User to build ([Roles, identity and licences](#roles-identity-and-licences)) | Prompt, voice and hosted agents with Entra agent identities; publishes to Teams, Microsoft Copilot and the Entra Agent Registry; agents listed by Agent 365 ([Foundry](#foundry-as-an-agent-platform)) |
| Frontier | Per program: admin enrolment (Business), the subscription (individuals), or at least one E7 licence and a global admin (Agent 365) ([Frontier](#the-frontier-program)) | Pre-GA features; for Agent 365, 25 "Microsoft 365 Frontier for AI Teammates" licences, the SDK's agent user accounts and notifications, and third-party agent observability |
| Work IQ | Copilot Credits; independent of Microsoft 365 Copilot licensing ([Licences](#licences-2026-11-18)) | Grounding on Microsoft 365 work data over A2A, MCP or REST for agents on any of the platforms above ([Grounding layers](#grounding-layers)) |
| Copilot Credits | An Azure subscription and a billing policy; not supported in GCC or GCCH ([Licences](#licences-2026-11-18)) | Pays for Work IQ, agents used without a Copilot licence, and Cowork and Managed Runtime usage; newly released services are auto-enrolled into the default policy ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)) |

**Agent 365 end to end.**

- **What it is:** an admin-side registry and governance layer, "the observability platform for
  AI", not an agent builder; GA for the commercial segment on 2026-05-01
  ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)).
- **How a tenant gets it:** inside Microsoft 365 E7, or standalone at USD15 per user per month
  [agent365-ga-blog]; or, before buying, through Agent 365 Frontier: a tenant with at least one E7
  licence, where a global admin accepts the terms and gets 25 Frontier licences
  ([Frontier](#the-frontier-program)). At GA, agents need no licence of their own: "All agents managed or
  owned by a licensed user, regardless of type, are covered", per [frontier-agent365] (read
  2026-12-03).
- **How admins reach it:** Microsoft 365 admin center > Agents > All agents > Registry. The
  registry shows risk signals from Defender, Entra and Purview, and its prerequisite is "Your
  tenant must have an E7 or A365 license", per [a365-registry] (read 2026-12-03).
- **How developers reach it:** the Agent 365 SDK "connects an agent you already own and run" and
  "Doesn't build agents"; it lists the Claude Agent SDK among the frameworks it sits beside
  ([Build paths](#build-paths)). Remote tool servers go through the BYO MCP registry (preview),
  where Claude Code is a supported client ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)).
- **How third-party platforms reach it:** connected platforms sync agents from Bedrock, Vertex AI,
  Agentforce, Databricks Genie, Claude Managed Agents (preview), Oracle and Snowflake, read-only
  and by manual sync only. Discovery of local agents such as Claude Code through Defender and
  Intune was announced at GA as coming, not shipped on 2026-05-01
  ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)).
- **What it does:** one registry and one set of lifecycle actions (approve, block, delete, pin,
  reassign owner) across agent types; observability, with observability data kept 30 days; a
  cost view in Copilot Credits by user, group, agent and service, per [agent365-overview] (read
  2026-12-03).
- **What it affects:** every agent owned or managed by a licensed user. Copilot Studio agents get
  an Entra agent identity with the creator as sponsor (per [entra-agent-identities], read
  2026-12-03); Conditional Access for agents needs E7, or Agent 365 plus at least Entra ID P1 or
  Microsoft 365 E3, and can only block agent identities; agent users (preview) can also be allowed
  from a compliant device ([Roles, identity and licences](#roles-identity-and-licences)). Its observability
  honours EU Data Boundary commitments, without Advanced Data Residency ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)).
  It does not cover SharePoint skills, which have no registry entry or Entra identity
  ([Governance](#governance-agent-365-covers-agents-not-sharepoint-skills)).

#### Microsoft agent estate (2026-12-03)

Agent offerings across Microsoft's product lines and the control plane they share, drawn from
[What each name is](#what-each-name-is), [Foundry](#foundry-as-an-agent-platform),
[Studio and Agent Builder](#agent-builder-copilot-studio-and-declarative-agents),
[Grounding layers](#grounding-layers), [Computer-using agents](#computer-using-agents),
[Roles, identity and licences](#roles-identity-and-licences) and
[Governance](#governance-agent-365-covers-agents-not-sharepoint-skills). GitHub Copilot is covered in
[github-copilot-cloud-agent-analysis.md](github-copilot-cloud-agent-analysis.md) and
[github-copilot-cli-analysis.md](github-copilot-cli-analysis.md), MXC in
[microsoft-mxc-analysis.md](../infrastructure/microsoft-mxc-analysis.md). Agent 365 is a
registry across these lines, not a builder; a line is marked "listed" only where this doc says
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

#### Overview diagram (2026-12-03)

This zooms into the Microsoft 365 slice of the estate above: a picture of the tables above, scoped
to licences, use, build and govern inside Microsoft 365 (Agent 365 is its govern box); each box points to facts held in the sections it names
([Licences](#licences-2026-11-18), [Governance](#governance-agent-365-covers-agents-not-sharepoint-skills),
[Build paths](#build-paths), [The Frontier program](#the-frontier-program)). MXC sits outside the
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
  Copilot Cowork (own model picker; EU Data Boundary = GPT models only)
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

#### Computer-using agents

Microsoft ships four ways for an agent to drive a screen, plus Cowork's local Edge browsing
(above):

| Product | What it drives | Where it runs | Status | Controls |
|---|---|---|---|---|
| Copilot Studio computer use [studio-computer-use] | "websites and desktop apps," by selecting buttons and menus and entering text | A Windows machine you set up, or a hosted browser [studio-computer-use-standalone] | Tool documented without a preview notice; the standalone tool is preview and "rolling out across supported regions" [studio-computer-use-standalone] | Allow-list (which "only prevents the model from taking actions" on unlisted sites, it doesn't stop it opening them), enforced HTTPS, human supervision by email, stored credentials [studio-computer-use] |
| Foundry computer use tool [foundry-computer-use] | "desktop and browser applications," from screenshots | Your own sandbox: the model proposes an action and your code executes it | The `computer-use-preview` model; access needs registration and is granted "based on eligibility criteria" | Pending safety checks need user approval; Microsoft warns of "significant security and privacy risks, including prompt injection attacks" |
| Project Opal [opal-support] | A browser only: "The agent operates within a Microsoft Edge browser" [opal-admin] | "a secure, Entra-joined, and Intune-enrolled Windows 365 for Agents Cloud PC" [opal-admin] | Frontier: "only available to users in the Frontier early access program with a Microsoft Copilot subscription" [opal-support] | Admin enablement and setup portal; up to three jobs at once; the user can take over the Cloud PC [opal-support] |
| Researcher's Computer Use | Public, gated and interactive web content through a "virtual computer" | Microsoft-hosted | Admin setting (see [Researcher and Analyst](#researcher-and-analyst)) | User and website scoping [researcher-computer-use] |

- **Copilot Studio models and price:** the model list names OpenAI's Computer-Using Agent, GPT-6
  Sol and Claude Sonnet 4.5 as GA, with Claude Sonnet 4.6 and Claude Opus 4.6 experimental; "Each
  step consumes 5 Copilot Credits, or 15 Copilot Credits when using a premium model"
  [studio-computer-use]. It needs agents with generative orchestration on. A shared agent that uses
  the maker's credentials lets "anyone using it" act "with the original author's access on the
  configured machine" [studio-computer-use].
- **Opal open questions:** neither Opal page names the model. Microsoft's pages disagree on the
  default website policy: the admin page says "Opal now allows access to all websites by default"
  [opal-admin], while the support page describes an admin blocklist [opal-support]. (Editorial
  note: Microsoft's Project Opal is unrelated to Google Labs' Opal mini-app builder. It is also unrelated to
  Microsoft Research's [OPAL][msr-opal], a project established in 2016 on a programming language and
  environment for natural-language intelligent assistants; the two share only the name.)

#### The Frontier program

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
| Autopilot | Business | Preview, with a Learn page ([autopilot-docs], read 2026-11-22; see [The new Copilot](#the-new-copilot-2026-09-25-home-copilot-code-autopilot)). Rolling out progressively from 2026-11-17 to Frontier customers with a Copilot licence, usage-based billing and the required security controls, per [frontier-features] (a page that lags elsewhere) and [ignite-2026-blog] |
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

#### Agent Builder, Copilot Studio and declarative agents

- **Declarative agents are the artifact.** A declarative agent is defined "by configuration" —
  identity, knowledge, capabilities, distribution [da-overview]; see
  [Declarative agents](#declarative-agents).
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

#### Foundry as an agent platform

Foundry Agent Service is "a managed platform for building, deploying, and scaling AI agents," with
three agent types — prompt agents, voice-based prompt agents and hosted agents [foundry-agents].
Workflow agents are not among the listed types (the preview workflow designer is retiring, see
[foundry-workflow]).

- **Hosted agents** bring their own code: "Agent Framework, LangGraph, the OpenAI Agents SDK, the
  Anthropic Agent SDK, or your own code," each with its own Entra identity [foundry-agents] (identity layer:
  [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md)); see
  also [Three things called "harness"](#three-things-called-harness).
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
- **Decision models:** Foundry also hosts Microsoft-Decision-1, covered in
  [system-1-decision-models-landscape.md](../reference/system-1-decision-models-landscape.md#microsoft-decision-1-microsoft-foundry).

#### Roles, identity and licences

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
- **IdP:** Entra ID is the identity provider for all of this; no other IdP is documented on the pages
  read.
- **Licences, who needs one:** Foundry needs no seat (Azure consumption, see the
  [price basis](#foundry-as-an-agent-platform); Claude is billed via Azure Marketplace
  [claude-foundry]); for Copilot Studio, Microsoft 365 Copilot and Agent 365 see the
  [Licences](#licences-2026-11-18) table rather than a second list here.

##### At a glance: Microsoft

| Dimension | Foundry Agent Service | Copilot Studio / Microsoft 365 Copilot |
|---|---|---|
| Runtime | Prompt, voice and hosted (container) agents [foundry-agents] | Studio-hosted agents; Managed Runtime for apps ([above](#microsoft-copilot-managed-runtime-preview)) |
| Claude availability | Yes, Azure-hosted or Anthropic-hosted; Anthropic-hosted is Global Standard only, and US Data Zone Standard applies only to Azure-hosted [claude-foundry] | Claude models are offered in Copilot; EU Data Boundary excludes Anthropic ([Residency](#residency-anthropic-excluded-from-the-eu-data-boundary-claude-on-foundry-has-no-eu-data-zone-either)) |
| MCP / A2A | MCP servers as tools; A2A v1.0 generally available, v0.3 in preview [foundry-agents] | Work IQ over A2A, MCP, REST ([work-iq-overview]); BYO MCP servers are preview ([byo-mcp]) |
| Memory | Memory is a listed Foundry tool [foundry-agents] | Not checked in this pass (see [Three things called "harness"](#three-things-called-harness)) |
| Agent identity and IdP | Entra agent identity per agent; Entra ID | Entra; [Agent 365 registry](../frameworks/agentic-enterprise-os-landscape.md#agent-registries-compared) |
| Least-privilege roles | Foundry Agent Consumer (invoke), Foundry User (build) | Maker and invoke roles not checked; the tenant-admin roles are in [Licences](#licences-2026-11-18) |
| Licences | Azure consumption; no seat | Per-user Copilot or usage-based billing; Agent 365 per user |
| Regions | Claude: no EU Data Zone (see Residency) | EU Data Boundary excludes Anthropic |
| Release status | Foundry Learn pages read 2026-11-20 (no status label recorded); Entra agent identity status in [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal) | See [Timeline](#timeline) |

#### Grounding layers

"Microsoft IQ is a unified intelligence layer for enterprise AI" with four parts [microsoft-iq]:

| Layer | Grounds on | Status (2026-11-18) |
|---|---|---|
| Work IQ | Microsoft 365 work data plus "business and workflow data from Dynamics 365 and Power Platform"; reached over A2A, a remote MCP server or REST, billed in Copilot Credits [work-iq-overview] | API GA since 2026-06-16 [work-iq-ga] |
| Fabric IQ | Business entities over OneLake data, through an ontology and Power BI semantic models: "Fabric IQ provides context on business entities and data" [fabric-iq] | Preview ("IQ (preview) workload," "ontology (preview)") |
| Foundry IQ | Permission-aware knowledge bases over Blob Storage, SharePoint, OneLake and the web; "Azure AI Search is now Foundry IQ" [foundry-iq] | Mixed: "Some Foundry IQ features are now generally available, while others remain in preview" |
| Web IQ | Web data, per the hub page only [microsoft-iq] | Not checked further |

- **Dataverse:** its own intro page does not call it a data layer for agents [dataverse-intro];
  agents reach it as a declarative-agent knowledge source (see
  [Declarative agents](#declarative-agents)) and Managed Runtime apps use it as a data source
  [managed-runtime-licensing-faq].
- **Microsoft Fabric** is the analytics platform around OneLake, "the centralized, logical data lake
  for Fabric" [fabric-overview]. Its **data agent** "is a generally available feature" — read-only,
  up to five data sources, a paid F2-or-higher capacity, answers capped at 25 rows by 25 columns
  [fabric-data-agent] — though Fabric's overview files it under the preview Fabric IQ workload.
- **Azure Service Fabric is unrelated:** "a distributed systems platform" for "microservices and
  containers" [service-fabric], not part of the agent or data stack.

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
| 2026-04-03 (passed) | Microsoft 365 admin center setting introduced, letting EU/EFTA/UK tenant administrators enable Anthropic as the default model for Copilot in Microsoft 365 apps | GA setting (opt-in, off by default, no preview label; on by default for tenants created after 2026-03-25 per [eudb-apps-setting]) | [eudb-subprocessor] |
| May CY2026 (passed) | Legacy Graph beta agent-registry API begins being replaced by the Agent 365-branded registry API | superseded | [agent-registry-beta] |
| October CY2026, per roadmap feed (month passed; re-checked 2026-11-12, the feed still reads "GA date: October CY2026" and still carries both the "General Availability" and "Preview" tags, unchanged since 2026-11-09, so GA is not confirmed) | Structured document generation reaches GA | roadmap-stated GA; 3 automation-connector actions still preview | [RM545896][rm-docgen] |
| 2026-07-22 (passed) | Microsoft 365 admin center setting lets non-federal GCC customers use Anthropic models (not GCC federal, GCC High or DoD) | GA setting | [eudb-subprocessor] |
| 2026-10-15 (passed; re-read 2026-11-30 — the availability table no longer lists GPT-5.4 Reasoning but still lists GPT-5.3 Chat as preview) | Copilot Studio retires GPT-5.3 Chat and GPT-5.4 Reasoning (replacement "GPT Chat Latest"; extension available) | GPT-5.4 Reasoning gone from the availability table; GPT-5.3 Chat completion unconfirmed on the page | [copilot-model-select] |
| 2026-10-31 (passed; re-read 2026-11-12, 2026-11-17 and 2026-11-30. The Learn page was revised after this date (its content metadata reads 2026-11-24, up from 2026-10-23), yet its regional-availability table still shows GPT-5.5 Chat as GA and its scheduled-retirement table still shows the 2026-10-31 date with no extension, so the page still does not confirm whether the retirement took effect) | Copilot Studio retires GPT-5.5 Chat — no extension available | scheduled, completion unconfirmed on the page | [copilot-model-select] |
| 2026-11-12 (passed; re-read 2026-11-17 and 2026-11-30 — the page revised on 2026-11-24 still lists GPT-4.1 and GPT-5 Chat as GA and GPT-5 Auto and GPT-5 Reasoning as preview in its availability table, and has no past-tense retirement statement) | Copilot Studio retires GPT-4.1, GPT-4.1 Mini, GPT-5 Chat, GPT-5 Auto and GPT-5 Reasoning (extension available); FedRAMP tenants and regions where cross-geo movement is restricted keep GPT-4.1 and GPT-5 | scheduled, completion unconfirmed on the page | [copilot-model-select] |
| 2026-11-01 (passed; re-read 2026-11-12 — 11 days after the stated date — and the Learn page still says existing settings "continue to be honored until November 1, 2026" in future tense, so the retirement remains unconfirmed there) | Preview-era PowerShell opt-in parameters for Copilot in SharePoint stop being honored | retiring | [sp-get-started] |
| 2026-12-01 (upcoming) | Microsoft Foundry's visual workflow designer and in-portal execution retire; YAML-defined workflows keep running as hosted agents under Microsoft Agent Framework | preview feature, partial retirement | [foundry-workflow] |
| 2026-12-09 (upcoming; page dated 2026-11-20) | EU/EFTA/UK Anthropic subprocessor setting simplified: the "Microsoft 365 apps only" option is removed, and tenants on it or with no selection move to "All users" (Claude enabled); "No users" is unchanged | announced setting change, admin check recommended | [eudb-apps-setting] |
| end of 2026 (announced 2026-11-05; Learn now says "starting in December 2026") | EU/EFTA tenants gain a (default-off) setting to move Claude processing into the EU Data Boundary automatically; existing opted-in users need take no further action | announced, not shipped | [eudb-euboundary-blog] |
| ongoing, per roadmap feed | A unified "Workflows" app for Teams + SharePoint automation menus | GA per roadmap feed | [RM491632][rm-workflows-app] |
| 2026-03-09 (passed) | Copilot Cowork Research Preview announced; "integrated the technology behind Claude Cowork into Microsoft 365 Copilot" | Research Preview | [cowork-announce-blog] |
| 2026-03-30 (passed) | Copilot Cowork "available via the Frontier program" | Frontier | [cowork-frontier-blog] |
| 2026-06-16 (passed) | Copilot Cowork reaches GA "to all Microsoft 365 Copilot tenants worldwide in tier-1 languages" | GA | [cowork-whats-new] |
| August 2026 (passed) | Cowork local Edge browsing moves from Frontier to general availability | GA | [cowork-whats-new] |
| 2026-09-25 (passed) | Blog: "the new Copilot" — Home, Copilot Code, Autopilot (Autopilot "previously called Scout"); Copilot Managed Runtime enters preview (this post says "now in preview"; the same-day Copilot Studio post by David Blyth calls it "public preview" [managed-runtime-blog]) | announced / preview | [new-copilot-blog] |
| 2026-09-30 (passed) | Declarative agent manifest schema 1.9 adds top-level `agent_skills` (SKILL.md, Agent Skills standard, max 8) and the `Fabric` capability | documented schema addition, no preview marker | [manifest-1-9] |
| 2026-10-01 (passed) | Copilot Code documented as Frontier preview (page's own `ms.date`, not a stated entry date); application card names Claude Opus/Sonnet/Haiku plus Microsoft-hosted GPT models | Frontier preview | [code-use], [code-app-card] |
| 2026-10-05 (passed) | Microsoft Copilot Managed Runtime documented in preview (Learn: "This is a preview feature") | preview | [managed-runtime-overview] |
| 2026-11-17 (passed) | Ignite blog: Copilot Managed Runtime "generally available today," Home GA, Copilot Code GA "in the coming weeks," Autopilot rolling out to Frontier, Workspaces in Frontier; Learn pages still showed preview notices on 2026-11-18 (gone from the page bodies by 2026-11-28) | announcement | [ignite-2026-blog] |
| 2026-03-09 (passed) | Microsoft 365 E7 "Frontier Suite" announced on the Microsoft 365 blog: "Microsoft 365 E7 will be available for purchase on May 1 at a retail price of $99 per user per month"; the Learn comparison page documents what it includes | announced | [e7-m365-blog], [m365-licence-compare] |
| 2026-05-01 (passed) | Microsoft 365 E7 purchase date announced in March ("available for purchase on May 1"); no Microsoft post confirming E7 availability on the day was read. Agent 365 GA on this date is the first row of this table | announced purchase date | [e7-m365-blog], [agent365-overview] |
| 2026-11-17 (passed) | Business Frontier admin page updated; the unified release preferences experience (Settings > Org settings > Release preferences) rolls out gradually from mid-November 2026 | documented, rolling out | [frontier-admin] |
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
| 6. CLI/API steering instead of each user's own Copilot session | Partly documented | Copilot Studio's "Execute Agent" / "Execute Agent and wait" connector actions are callable from any Power Automate flow (GA) [copilot-studio-connector] | The Chat API is delegated (a signed-in user is required), preview, and cannot take actions (no file creation, no email, no calendar entries) [chat-api] (endpoint detail in [Microsoft Graph Copilot APIs](#microsoft-graph-copilot-apis-learn-read-2026-11-26)); the Interaction Export API is app-only but is a read-only compliance export, and explicitly excludes Copilot Studio agent interactions [interaction-export-api] |
| 7. A quick-action shortcut or rule triggers an agent | Partly documented, only indirectly | The only documented path is two-step: a quick-action shortcut starts a Power Automate flow, and that flow calls "Execute Agent" / "Execute Agent and wait" as its own action [copilot-studio-connector]; alternatively, a Copilot Studio event trigger placed directly on the agent itself | Whether a SharePoint rule (beyond its notification function) can also start a flow or agent was not checked in this pass; a direct, one-step call from a shortcut straight into an agent is not documented |
| 8. Scheduled Copilot runs | Documented, via two separate mechanisms | Scheduled prompts for Copilot Chat/Teams/Outlook — no preview marker on the support page, capped at 10 scheduled prompts [scheduled-prompts]; a Copilot Studio Recurrence trigger for agents with generative orchestration switched on, authenticated currently using only the agent author's own credentials, not each end user's [studio-triggers] | A third, more capable "Workflows" agent exists for natural-language automation with its own recurrence/event triggers, but it is Frontier early access, not generally available [workflows-agent-start] |

## Pricing

This doc deliberately does not quote Microsoft 365 Copilot, Copilot Studio, Microsoft Agent 365,
Work IQ, Power Automate, Azure OpenAI/Foundry, or Claude list prices, with the dated exceptions
below. See [Licences](#licences-2026-11-18) for what each licence includes. Prices change faster than a
research doc's own review cycle, and a stale number quoted here would be worse than a pointer to
the vendor's own current page — with one dated exception: the Copilot Cowork and Copilot Managed
Runtime credit rates quoted in
[Microsoft Copilot Cowork](#microsoft-copilot-cowork-ga-june-2026) and
[Microsoft Copilot Managed Runtime](#microsoft-copilot-managed-runtime-preview) above are each tied
to one vendor page and one access date (2026-06-16 and 2026-11-10 respectively); re-check those
pages directly before relying on either figure, exactly as for every other price on this list.
The [Microsoft agent stack](#microsoft-agent-stack-2026-11-18) section adds two more figures on the
same terms, both accessed 2026-11-18: Copilot Studio computer use's credits per step and Foundry
Agent Service's price basis. The Licences subsection quotes three more, all read 2026-12-03: Microsoft 365 E7 at a "retail
price of $99 per user per month" from the Microsoft 365 blog of 2026-03-09 [e7-m365-blog];
Agent 365 "standalone at USD15 per user per month" from the Agent 365 GA blog of 2026-05-01
[agent365-ga-blog]; and E7 (No Teams) at $90.45 from the Agent 365 product page [agent365-pricing].
None states a region; the first two are announcement prices, so check the pricing page. As of **2026-10-21** for the original pass, consult the vendor's own pricing page directly for each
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

### Licences (2026-11-18)

What a tenant needs, from Microsoft's pages as of 2026-11-18. Microsoft's licence pages call the
product "Microsoft Copilot"; this doc keeps "Microsoft 365 Copilot". Both Learn pages warn that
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

- **Copilot UX components (SPFx):** need the Copilot add-on on top of E3, E5 or E7, also for development and testing; see [Copilot UX components](#copilot-ux-components-spfx).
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
  feature-matrix site by Aaron Dinnage (page dated August 2026, read 2026-11-18; it does not say
  whether it is Microsoft-affiliated). [MSPortals.io][msportals] is a community-run index of
  Microsoft admin and other portals (974 listed on 2026-11-18; no operator named, corrections via
  its GitHub repository). Neither was used for any fact above; every licence statement rests on a
  Microsoft page.

## Training and certification

**As of 2026-11-12.** The table below covers the Microsoft 365/Azure/Foundry credentials most
relevant to building, administering, or leading adoption of agents in this family — fetched
directly from each credential's own Microsoft Learn page, not from Microsoft's PDF certification
poster. The poster (`aka.ms/traincertposter` / `aka.ms/CertificationsPoster`) lags Learn and disagrees with it
on at least one status (see the AI-500 row below) and still shows retired exam codes (PL-200,
AZ-500) that Learn's own retirement page confirms are gone — it is cited here only as a discovery
aid, never as a status source.

| Exam / credential | What it covers | Level / role | Status (as of 2026-11-12) | Microsoft Learn |
|---|---|---|---|---|
| **AB-900** — Copilot and Agent Administration Fundamentals | Support, secure, and protect an AI-enabled Microsoft 365 environment; basic admin tasks for Copilot and agents | Beginner / Administrator | GA; page last updated 2026-10-14 | [Credential page][ab-900] |
| **AB-620** — AI Agent Builder Associate | Build, extend, and integrate custom agents in Copilot Studio — multi-agent solutions, MCP, Agent2Agent (A2A), computer-using agents, enterprise knowledge sources | Intermediate (Associate) / App Maker, Developer | GA; re-read 2026-12-03, the exam note now says "This exam is in the process of being updated to the Microsoft Copilot harness (formerly known as the GitHub Copilot harness). It should be updated by December 18." and the credential page says "The English language version of this certification will be updated on December 18, 2026." [ab-620] | [Credential page][ab-620] |
| **AB-100** — Agentic AI Business Solutions Architect Expert | Architect agentic-first, multi-agent business solutions across Dynamics 365, Power Platform, Copilot Studio, and Microsoft Foundry; requires the AB-100 exam plus one prerequisite Associate certification (the listed options include AB-620, AB-410, AI-103, and AI-300) | Expert / Solution Architect | GA; the 2026-11-16 update has happened: "The English language version of this certification was updated on November 16, 2026." (read 2026-12-03). **Page disagreement:** the exam page [ab-100-exam] still lists retired PL-200 and MB-280 among the prerequisite options; the credential page [ab-100] omits both | [Credential page][ab-100] |
| **AB-730** — AI Business Professional | Use generative-AI productivity tools (Microsoft 365 Copilot, Copilot Cowork, pre-built agents, Work IQ) to drive business outcomes without coding | Beginner / Administrator, Business User | GA; page last updated 2026-10-20 | [Credential page][ab-730] |
| **AB-731** — AI Transformation Leader | Recognize AI-transformation opportunities and lead AI adoption using Microsoft 365 Copilot and Foundry Tools, without coding | Beginner / Business Leader | GA; page last updated 2026-07-22 | [Credential page][ab-731] |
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
- **AZ-401** — Agentic DevOps Engineer Expert, in beta: the [exam page][az-401-exam] title carries
  "(beta)" (exam page updated 2026-10-20, read 2026-12-03).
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
| Model choice, residency & contract | Copilot Studio supports external models from Anthropic, xAI, and Mistral; Anthropic models are excluded from the EU Data Boundary outright and off by default for in-scope customers; Claude's own Foundry hosting has no EU Data Zone deployment type; Claude's contractual posture differs by path (Foundry vs. standard M365 subprocessor vs. opt-in Data Retention models) |
| Licensing model | Mixed by design across surfaces — a seat-based Copilot licence, usage-based credits, and a free gated tier each apply to different parts of the family, not one rule; see [Licences](#licences-2026-11-18) for E3, E5, the E7 Frontier Suite, Business plans and billing, and [The Frontier program](#the-frontier-program) for the three Frontier gates (admin enrolment, individual opt-in, and Agent 365 Frontier, which needs one E7 licence); current prices are on the vendor pages ([Pricing](#pricing)), with dated E7 and Agent 365 exceptions |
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
side (Anthropic excluded from the EU Data Boundary outright, and off by default for in-scope
customers) and the Anthropic side (no EU Data Zone on Foundry) — plan around both, not just one. Customer Key and Double Key Encryption have opposite effects on Copilot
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
- Track the announced end-of-2026 EU Data Boundary change for Claude models (2026-11-05 blog post,
  no shipped date yet) and re-check whether it has actually gone live before treating the
  Residency section's "excluded today" framing as still current past 2026-12-31.

## Cross-References

- [github-copilot-cli-analysis.md](github-copilot-cli-analysis.md) — the disambiguation pattern
  this doc follows for its own "Copilot" name collision
- [agentic-enterprise-os-landscape.md](../frameworks/agentic-enterprise-os-landscape.md) — the
  Tier-1 Copilot Studio landscape row this doc extends with model-choice, BYO-MCP, residency, and
  governance detail; also covers the two Microsoft Foundry "managed runtime" items disambiguated
  from Microsoft 365's own Copilot Managed Runtime in
  [Three things called "harness"](#three-things-called-harness) above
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
  [overview diagram](#overview-diagram-2026-12-03)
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
| [Copilot in SharePoint — Skills][sp-skills] | Mechanics, categories, built-in skills, governance, Agent Assets path |
| [Copilot in SharePoint — Get started][sp-get-started] | GA date, PowerShell retirement date, settings panel, "Workflow" terminology |
| [Copilot in SharePoint — Structured document generation][sp-doc-gen] | Template format, preview-labelled automation actions |
| [Microsoft Agent 365 — Overview][agent365-overview] | GA date, registry scope, per-user licensing model |
| [Agent 365 GA blog (2026-05-01)][agent365-ga-blog] | GA statement, E7 or standalone USD15 price, local-agent discovery plan naming Claude Code (read 2026-12-03) |
| [Agent 365 observability: data handling, residency, compliance][a365-data-residency] | EUDB commitment, default-geography storage, no Advanced Data Residency, 30-day retention (read 2026-12-03) |
| [Agent 365 connected platforms][a365-connected-platforms], [Anthropic Claude connector][a365-connected-claude], [Third-party agent observability][a365-third-party-obs] | Seven synced platforms, read-only, manual sync, key-based credentials; Claude connector preview; third-party observability a Frontier preview (read 2026-12-03) |
| [Agent 365 registry overview][a365-registry] | Admin path, Defender/Entra/Purview risk signals, E7-or-A365 prerequisite (read 2026-12-03) |
| [What are agent identities (Entra)][entra-agent-identities] | Copilot Studio agents get an agent identity with the creator as sponsor (read 2026-12-03) |
| [Conditional Access for agent identities][entra-ca-agents], [Conditional Access for agents][entra-ca-agent-id] | Licence prerequisites; Block as the only grant control for agent identities, compliant device also for agent users; the agent user account's mailbox and chat (read 2026-12-03) |
| [Copilot Cowork models][cowork-models] | Current model picker, regions, EU Data Boundary restriction to GPT models (read 2026-12-03) |
| [Copilot Search FAQ][copilot-search-faq] | "limited to the Microsoft Copilot app", licence inclusion, not in Copilot Chat (read 2026-12-03) |
| [SharePoint and OneDrive at Ignite 2026][sp-ignite-2026], [Get started with Copilot in OneDrive][onedrive-copilot-support] | Copilot in OneDrive and SharePoint GA statements; support page still says rolling out (read 2026-12-03) |
| [Microsoft 365 Copilot service description][m365-copilot-service-desc] | Analyst availability by cloud and licence footnote (read 2026-12-03) |
| [Microsoft 365 admin — Manage BYO MCP servers][byo-mcp] | Preview status, supported/excluded client surfaces |
| [Microsoft 365 Copilot — Package Management API overview][package-api] | GA-shaped reads vs. preview writes, licence requirement |
| [Microsoft Graph — agentRegistry (beta) resource][agent-registry-beta] | Legacy API replacement notice |
| [Microsoft Graph — UTCM/TCM authentication setup][utcm-setup] | Public preview, service-principal (app-only) authentication |
| [Claude models from Anthropic in Microsoft Online Services][eudb-subprocessor] (page revised 2026-11-04, re-read 2026-11-12; dated 2026-11-20 on 2026-11-23, adds a pointer to the 2026-12-09 change) | Anthropic EU Data Boundary exclusion, subprocessor/Data-Retention postures, EU/EFTA/UK admin setting and re-opt-in, commercial-cloud default on, retention periods |
| [Enable Claude models only for Copilot experiences in Microsoft 365 apps][eudb-apps-setting] (page dated 2026-11-20, read 2026-11-23) | The 2026-12-09 setting change for EU/EFTA/UK tenants (options, what no selection becomes) and "coming into the EU Data Boundary starting in December 2026" |
| [Microsoft Copilot blog — Bringing Claude models in Microsoft Copilot into the EU Data Boundary (2026-11-05)][eudb-euboundary-blog] | Announced, not-yet-shipped end-of-2026 change moving Claude processing into the EU Data Boundary for EU/EFTA tenants |
| [Microsoft 365 Copilot — Flex routing][flex-routing] | Default-on cutover date, older-tenant guidance, Multi-Geo scope |
| [Claude in Microsoft Foundry][claude-foundry] | Deployment types, absence of an EU-region type |
| [Claude in Microsoft Foundry — Data, privacy, and security][claude-foundry-privacy] | Processor role, hosting-option processing-location split |
| [Microsoft Foundry — Publish an agent to Copilot][foundry-publish-copilot] | Residency-boundary shift on publish |
| [Microsoft Foundry — Workflows (preview)][foundry-workflow] | December 2026 retirement, YAML continuity, JSON Schema output format per agent step |
| [Microsoft Agent Framework — Structured outputs][agent-framework-structured-outputs] | Refutes a "no structured output support" claim |
| [Microsoft 365 Copilot — Usage-based billing credits setup][credits-setup] | No default numeric spending limit |
| [Microsoft 365 Copilot — Usage-based billing overview][credits-overview] | Auto-enrollment of new services; distinct pay-as-you-go product |
| [Microsoft Copilot Studio — Bring your own model for prompts][byom-prompts] | GPT-5 family excluded |
| [Microsoft Copilot Studio — Select agent model][copilot-model-select] | Anthropic/xAI/Mistral support, cross-geo tagging |
| [Microsoft 365 Copilot — Copilot APIs overview][copilot-apis-overview] | Licensing distinct from the general-purpose Graph API |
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
| [Microsoft Agent 365][agent365-pricing] | Pricing pointer; E7 (No Teams) $90.45 figure only (read 2026-12-03) |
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
| [Copilot Cowork — GA announcement][cowork-ga-blog] | GA model list, PayGo credit rate, vendor cost comparison |
| [The new Copilot: Home, Code and Autopilot][new-copilot-blog] | Autopilot/Scout rename, Managed Runtime preview, UBB models |
| [Copilot Studio blog — Copilot Managed Runtime][managed-runtime-blog] | David Blyth, 2026-09-25: Managed Runtime host and SDK "introduced in public preview" |
| [Use Copilot Code (Frontier)][code-use] | Local/cloud execution, Managed Runtime publishing |
| [Copilot Code — application card][code-app-card] | Model list (Claude + GPT), subprocessor posture, entitlement metering |
| [What is Copilot Managed Runtime][managed-runtime-overview] | Four build paths, apps-not-agents framing |
| [Copilot Managed Runtime overview for admins][managed-runtime-admin] | Entra ID, default governance, enablement defaults by path |
| [Security and governance in the Managed Runtime][managed-runtime-security] | Sandboxed iframe |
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
| [AB-900 — Copilot and Agent Administration Fundamentals][ab-900] | GA, level, last-updated date, overview |
| [AB-620 — AI Agent Builder Associate][ab-620] | GA, level, Microsoft Copilot harness update note and December 18, 2026 credential update (verbatim, read 2026-12-03) |
| [AB-100 — Agentic AI Business Solutions Architect Expert][ab-100] | Expert level, prerequisite list, November 16 2026 update done (verbatim, read 2026-12-03) |
| [AB-100 exam page][ab-100-exam] | Prerequisite options still listing retired PL-200 and MB-280 (read 2026-12-03) |
| [AZ-401 exam page][az-401-exam] | Agentic DevOps Engineer Expert exam, beta (updated 2026-10-20, read 2026-12-03) |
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
| [Copilot Studio — Computer use][studio-computer-use], [standalone tool][studio-computer-use-standalone] | Computer-use scope, models, credits per step, controls; standalone tool preview |
| [Foundry — Computer use tool][foundry-computer-use] | `computer-use-preview`, gated access, client-side execution |
| [Project Opal — support][opal-support], [admin settings][opal-admin] | Frontier gate, Edge-only Cloud PC agent, default website access |
| [Microsoft Research OPAL][msr-opal] | Unrelated 2016 NL-assistant programming project; name collision only (checked 2026-11-18) |
| [Frontier program][frontier-program], [Frontier features][frontier-features] | Enrolment paths; partial and stale feature index |
| [Autopilot (Frontier) overview][autopilot-docs] (short link aka.ms/autopilot-documentation) | Preview status, identity, oversight, skills and plugins, difference from Cowork and Code |
| [Ways to extend Microsoft 365 Copilot][ext-overview] | Plugin versus build-into-your-app paths, connector kinds, plugin catalog |
| [Copilot UX components overview][spfx-copilot-overview], [develop and deploy][spfx-copilot-deploy], [SPFx 1.24.0 release notes][spfx-1-24-release] | GA date, `.sppkg` packaging, App Catalog deployment, licence, GA limits |
| [Frontier admin guide][frontier-admin], [Frontier for individuals][frontier-individuals], [Agent 365 Frontier][frontier-agent365], [What is Frontier][frontier-what-is], [App Builder (Frontier)][frontier-app-builder] | Three programs: roles, toggles, licences, terms, regions, named items (2026-11-18) |
| [Compare E3, E5, E7][m365-licence-compare], [Copilot licence options][copilot-licence-options], [E7 announcement (Microsoft 365 blog)][e7-m365-blog], [Agent 365 agent settings][a365-agent-settings], [M365 Maps][m365maps], [MSPortals.io][msportals] | Licences subsection; the last two are third-party navigation aids |
| [Microsoft Foundry overview][foundry-overview], [Agent 365 overview][agent365-overview], [Microsoft Graph overview][graph-overview] | Kind-of-thing characterisations in the disambiguation table |
| [Agent Builder][agent-builder], [Agent Builder vs Copilot Studio][agent-builder-vs-studio], [Copilot Studio overview][studio-overview] | Who builds what; snapshot copy; app creation in preview |
| [Foundry Agent Service overview][foundry-agents], [pricing][foundry-agent-pricing] | Agent types, tools, publishing; price basis |
| [Microsoft IQ][microsoft-iq], [Fabric IQ][fabric-iq], [Foundry IQ][foundry-iq] | Grounding layers and their status |
| [Dataverse][dataverse-intro], [Fabric overview][fabric-overview], [Fabric data agent][fabric-data-agent], [Service Fabric][service-fabric] | Data layer facts; data-agent limits; Service Fabric disambiguation |
| [Foundry RBAC][foundry-rbac] | Role names (current and previous), build/invoke/admin split, quota role (2026-11-20) |
| [Foundry agent identity][foundry-agent-identity] | Entra agent identity, blueprint, tool-call authentication, least-privilege guidance (2026-11-20) |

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
[foundry-publish-copilot]: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot
[foundry-workflow]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow
[agent-framework-structured-outputs]: https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs
[credits-setup]: https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-copilot-credits-setup
[credits-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-overview-copilot-credits
[byom-prompts]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/bring-your-own-model-prompts
[copilot-model-select]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-select-agent-model
[copilot-apis-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/copilot-apis-overview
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
[cowork-ga-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/06/16/copilot-cowork-is-now-generally-available/
[new-copilot-blog]: https://blogs.microsoft.com/blog/2026/09/25/introducing-the-new-copilot-with-home-code-and-autopilot/
[managed-runtime-blog]: https://www.microsoft.com/en-us/copilot/blog/copilot-studio/build-where-you-want-run-with-confidence-now-microsoft-hosts-and-manages-the-code-created-by-copilot/
[code-use]: https://learn.microsoft.com/en-us/copilot/code/use-code
[code-app-card]: https://learn.microsoft.com/en-us/copilot/code/responsible-ai/copilot-code-application-card
[managed-runtime-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/overview?view=o365-worldwide
[managed-runtime-admin]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/?view=o365-worldwide
[managed-runtime-security]: https://learn.microsoft.com/en-us/microsoft-365/copilot-managed-runtime/managed-runtime-security-governance?view=o365-worldwide
[managed-runtime-licensing-faq]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-faq?view=o365-worldwide
[managed-runtime-lovable]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/configure-lovable?view=o365-worldwide
[managed-runtime-governance]: https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/governance?view=o365-worldwide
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
[ab-900]: https://learn.microsoft.com/en-us/credentials/certifications/copilot-and-agent-administration-fundamentals/
[ab-620]: https://learn.microsoft.com/en-us/credentials/certifications/ai-agent-builder-associate/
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
[entra-ca-agents]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities
[entra-ca-agent-id]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id
[a365-third-party-obs]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability
[a365-registry]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview
[entra-agent-identities]: https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities
[cowork-models]: https://learn.microsoft.com/en-us/copilot/cowork/cowork-models
[copilot-search-faq]: https://learn.microsoft.com/en-us/copilot/manage/copilot-search-faq
[sp-ignite-2026]: https://techcommunity.microsoft.com/blog/spblog/sharepoint-and-onedrive-at-microsoft-ignite-2026-putting-ai-powered-content-to-w/4535416
[onedrive-copilot-support]: https://support.microsoft.com/en-us/onedrive/get-started-with-copilot-in-onedrive
[m365-copilot-service-desc]: https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-copilot
[ab-100-exam]: https://learn.microsoft.com/en-us/credentials/certifications/exams/ab-100/
[az-401-exam]: https://learn.microsoft.com/en-us/credentials/certifications/exams/az-401/
[apl-copilot-studio-agent]: https://learn.microsoft.com/en-us/credentials/applied-skills/build-an-agent-in-microsoft-copilot-studio/
[ab-650]: https://learn.microsoft.com/en-us/credentials/certifications/ai-services-administrator-associate/
[ai-business-creds-blog]: https://aka.ms/AIBusinessCredentialsBlog
[ai-102-cert]: https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-engineer/
[pl-200-cert]: https://learn.microsoft.com/en-us/credentials/certifications/power-platform-functional-consultant-associate/
[az-500-cert]: https://learn.microsoft.com/en-us/credentials/certifications/azure-security-engineer/
[cert-poster-pdf]: https://arch-center.azureedge.net/Credentials/Certification-Poster_en-us.pdf
[ignite-2026-blog]: https://www.microsoft.com/en-us/copilot/blog/2026/11/17/copilot-at-microsoft-ignite-expanding-whats-possible-with-intelligence-built-for-work/
[cowork-overview]: https://learn.microsoft.com/en-us/copilot/cowork/
[frontier-features]: https://www.microsoft.com/en-us/copilot/resources/frontier-features
[frontier-program]: https://www.microsoft.com/en-us/copilot/resources/frontier-program
[autopilot-docs]: https://learn.microsoft.com/en-us/copilot/autopilot/overview
[ext-overview]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview
[spfx-copilot-overview]: https://learn.microsoft.com/en-us/sharepoint/dev/spfx/copilot/overview-copilot-apps
[spfx-copilot-deploy]: https://learn.microsoft.com/en-us/sharepoint/dev/spfx/copilot/development-and-deployment
[spfx-1-24-release]: https://learn.microsoft.com/en-us/sharepoint/dev/spfx/release-1.24.0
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
[studio-computer-use]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use
[studio-computer-use-standalone]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use-standalone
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
