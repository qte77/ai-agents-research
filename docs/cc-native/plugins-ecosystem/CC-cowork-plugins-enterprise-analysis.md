---
title: CC Cowork, Plugins & Enterprise Analysis
source: https://claude.com/blog/cowork-plugins-across-enterprise
purpose: Analysis of Claude's Cowork enterprise platform, plugin architecture, and connector ecosystem for potential relevance to projects using Claude Code.
created: 2026-03-07
updated: 2026-12-18
status: hold
---

**Details:** Rolling out across paid plans (not labelled generally available; checked 2026-11-26); "computer use" screen-interaction: the support article uses no research-preview label for Pro, Max and Ultra (an absence on the current page) and calls it beta on Team and Enterprise, where it works in the unified experience and in Claude Code (read 2026-12-18; see [computer-use landscape](../../non-cc/agents/computer-use-agents-landscape.md)); Plugin architecture in active rollout

> **Disambiguation.** This doc covers Anthropic's own **Cowork**. **Microsoft Copilot Cowork** is a
> different, Microsoft-branded product that Microsoft says it "integrated the technology behind
> Claude Cowork into Microsoft 365 Copilot" — a separate product with its own model list,
> billing, and GA date (June 2026), not Anthropic's Cowork. See
> [microsoft-365-copilot-agents-analysis.md § Microsoft Copilot Cowork][ms-cowork] for the first-party
> fact-check.

## What Cowork & Plugins Are

**Cowork** is Claude's agentic application for knowledge work — available via web, desktop and mobile (Windows arm64, ChromeOS and a mobile beta are unverified), where users give Claude access to local files and tools, set a task, and step away ([source][cowork-product]). Operates with more agency than Claude Chat: users describe outcomes and cadence, Claude takes action and reports progress ([source][cowork-product]). Available on Pro, Max, Ultra, Team and Enterprise plans, rolling out to Pro, Max and Ultra with more plans to follow; per the page, Claude is designed to work only within what you choose, deleting anything needs approval, and plan-approval permissions can be enabled ([source][cowork-product]).

**Dispatch** enables one continuous conversation with Claude across phone and desktop — start a Cowork task from mobile, continue on desktop, or vice versa. Bridges the gap between mobile Claude app and desktop Cowork for non-coding tasks. As of 2026-11-26 it is in limited beta on some Pro, Max and Ultra plans, not available to new users (existing users keep it), and needs the desktop app (macOS, Windows x64, Linux) plus the mobile app ([support article](https://support.claude.com/en/articles/13947068-assign-tasks-to-claude-from-anywhere-in-cowork)).

**Plugins** are portable file-system bundles that transform into specialized agents, deployable across Cowork ([source][cowork-blog]) and Claude Agent SDK applications, which load local plugins ([source][sdk-plugins]).

### Core Components

#### Plugin Architecture

- Plugins are "simple, portable file systems that you own" ([source][cowork-blog])
- Transform into specialized agents for distinct job functions ([source][sdk-plugins])
- Cross-platform: work in Cowork ([source][cowork-blog]) and Claude Agent SDK applications (the SDK page documents local plugins only and does not mention Cowork) ([source][sdk-plugins])
- Slash commands launch structured forms for workflow execution ([source][cowork-blog])
- Private GitHub repos as plugin sources (beta) ([source][cowork-blog])
- Organization-specific marketplaces for plugin distribution ([source][cowork-blog])

#### Admin Customization Controls

- Unified "Customize" menu: plugins, skills, connectors ([source][cowork-blog])
- Starter templates or custom-built configurations ([source][cowork-blog])
- Claude-guided questionnaires for tailor-made solutions ([source][cowork-blog])
- Per-user provisioning and auto-installation ([source][cowork-blog])
- OpenTelemetry support for usage tracking, cost monitoring, tool activity audits ([source][cowork-blog]); detail under [OpenTelemetry monitoring](#opentelemetry-monitoring)

#### Enterprise Connectors

Google Workspace (Calendar, Drive, Gmail), Docusign, Apollo, Clay, Outreach, Similarweb, MSCI, LegalZoom, FactSet, WordPress, Harvey.

#### Connector permission model (documented, read 2026-11-29)

- **Tool access modes load connectors, they do not grant permission.** Three per-conversation settings
  (Auto, the default; Always available; On demand) decide when connector tool definitions enter the
  context. The article recommends a mode per situation: Always available for fewer than 10 connectors
  that are all used often, or for one connector that must work every time; Auto for 10–30 tools with
  mixed use; On demand or Auto for 30+ tools or several connectors; On demand when conversations hit
  length limits. Its description of On demand also names libraries of 10 or more connectors
  (re-checked 2026-12-11; [tool access][tool-access]). Permissions are separate (below).
- **Write-tool approvals (Team and Enterprise).** An owner setting for "Always allow" on connector
  tools is off by default; while off, write-capable tools need approval per task, and read-only tools
  skip it only if the connector annotates them as read-only, which most custom connectors do not
  ([Cowork admin article][cw-admin]). On Enterprise the most restrictive layer wins over role grants.
- **Remote MCP connectors** connect from Anthropic's cloud, not the user's machine, in every client
  including Cowork and Desktop, so the server must be publicly reachable on port 443 or allowlist
  Anthropic's IP ranges. Only owners (or an Enterprise custom role with library access) add them to
  Team and Enterprise; authentication is OAuth, optionally with a fixed header credential that every
  user of the connector then shares ([remote MCP][remote-mcp]).
- **Auto-connect (organization-managed auth).** On Team and Enterprise plans, admins authorize a connector
  once per organization, either through the identity provider (IdP-managed, which needs SSO on Claude and the
  connector) or with Claude-issued auto-connect (no identity provider needed), scoped by role; Claude checks
  organization membership only, not SSO or MFA ([auto-connect][auto-connect], read 2026-12-11; the
  2026-11-29 reading labelled the IdP path generally available and the Claude-issued path beta, and the
  current article gives neither label).

#### Microsoft 365 connector security model (documented, read 2026-11-29)

A delegated-permission proxy: users reach only what they already can, content is fetched per query and
not cached, and a Microsoft Entra Global Administrator must consent once. Team and Enterprise add an
owner-enable step first. Admins can narrow it by revoking individual Graph permissions in Entra (for
example `Mail.Read` blocks Outlook). Conditional Access group and MFA policies work; location and
network restrictions do not, because requests come from Anthropic's IPs. It does not evaluate Purview
data loss prevention ([M365 security guide][m365-sec]). Sensitivity-label blocking is available on Enterprise
plans, but not to organizations with HIPAA enabled, FERPA or zero-data-retention terms, hybrid deployments or
government and national clouds ([label blocking][m365-labels], read 2026-12-11; an earlier reading called it beta).

#### Pre-Built Plugin Templates

- **Engineering**: Standup summaries, incident response
- **HR**: Offer letters, onboarding, reviews
- **Design**: Critique frameworks, accessibility audits
- **Operations**: Process documentation, vendor evaluation
- **Financial Analysis**: Market research, modeling
- **Investment Banking**: Deal workflows
- **Equity Research**: Transcript parsing
- **Private Equity**: Diligence and scoring
- **Wealth Management**: Portfolio analysis
- **Brand Voice**: By Tribe AI

#### Multi-App Orchestration

Claude coordinates tasks across Excel and PowerPoint — running analyses in one app and converting results into presentations in the other, passing context between applications automatically. ([source][cowork-blog])

### Availability

- UX updates: All Cowork users
- Admin controls (branding, provisioning, MCP controls): Team and Enterprise
- Excel/PowerPoint cross-app: Research preview, paid plans, Mac and Windows ([source][cowork-blog])

## Safety, Admin Controls and Monitoring (Help Center, read 2026-11-29)

### Safety and approval model

Per the [safety article][cw-safe], Cowork tasks run in an isolated cloud environment that cannot reach
the user's network, but isolation limits where code runs, not what Claude can read or do through granted
access. The article frames prompt injection as needing two conditions together: Claude reads content
outside the trust boundary and can take harmful actions. Listed layers: reinforcement-learning training,
content classifiers, action screening in "Automatically approve" mode (connector tools set to "Always
allow" are not screened unless marked destructive), deletion prompts, and per-app permission for
computer use. "Skip all approvals" runs with no checks. Computer use has no sandbox, and you
approve apps, not single actions. The article says a system scans for prompt injection during computer use; only
in "Automatically approve" mode does an automated check also review actions before they run
([computer use][cw-cu], read 2026-12-18).
It also warns that scheduled tasks run unattended in the cloud, so it advises low-risk tasks first.

### Admin controls and data handling

From the [Team and Enterprise article][cw-admin]:

- **Toggles.** Cowork is on by default and off by default in HIPAA organizations; "Run Cowork in the
  cloud" is a separate toggle (on by default on Team, off on Enterprise, where a custom role must also
  grant it); the built-in browser, "Automatically approve" mode and connector "Always allow" have their
  own settings.
- **Local history.** Local sessions keep conversation history on the user's computer, outside standard
  retention and not centrally deletable; Enterprise admins can retrieve it through the Compliance API,
  and deletion endpoints for local sessions are not yet available.
- **Compliance API** captures Cowork sessions from Claude, Desktop and Mobile.
- **HIPAA.** The business associate agreement covers Cowork sessions in Desktop only after the HIPAA
  configuration is applied to local mode, and cloud sessions are then unavailable.
- **EDR sensor.** Admins can run an endpoint detection and response sensor inside the local-session VM
  (beta on macOS and Windows; not for cloud sessions).

### OpenTelemetry monitoring

Per the [OpenTelemetry article][cw-otel]: Team and Enterprise, covering cloud and local sessions (Desktop
version minimums are stated there). Events cover prompts, tool and MCP calls, file access, skill and
plugin use, approval decisions and API requests, linked by a `prompt.id`. Admins set an OTLP endpoint
(HTTP/JSON or HTTP/protobuf) with auth headers under Organization settings. Prompt text and tool inputs
are metadata-only unless the `otlpContentCapture` device policy enables them, and it does not apply to
cloud-run scheduled tasks or web and mobile sessions. User emails and connected folder paths are always
included. The article treats the Compliance API as a separate audit trail that can run alongside it.

### Unified chat and Cowork, scheduled tasks

The [unified experience][unified] merges chat and Cowork into one conversation; it is rolling out on
Pro, Max and Ultra and, on Team and Enterprise, only where the "Chat and Cowork unified" setting is on (read 2026-11-29). Its
permission setting is Auto (rolling out as default on Pro, Max, Ultra, Team) or Manual (Enterprise
default). [Scheduled tasks][sched] are on all paid plans, run in the cloud when the computer is off,
and each run is its own Cowork session; a task tied to a local folder needs the computer awake.

## Applicability

| Aspect | Fit | Rationale |
| ------ | --- | --------- |
| Plugin architecture for agent bundles | Moderate | Plugins as portable agent bundles can package a project's agents for distribution across teams |
| OTel support for usage tracking | Strong | Aligns with Phoenix/OTel observability strategies (see [CC-agent-teams-orchestration.md](../agents-skills/CC-agent-teams-orchestration.md#tracing--observability)) |
| Connector ecosystem | Conditional | Relevant only if a project integrates with Google Workspace, Docusign, or other supported services |
| Pre-built templates | Weak | Templates target business workflows; technical/research projects typically need custom agents |
| Multi-app orchestration (Excel/PowerPoint) | Conditional | Only relevant if a project's workflows span Excel/PowerPoint |
| Organization marketplace | Moderate | Valuable for distributing skills and agents to a broader team |

### Plugin Architecture vs Repo-Local Skills

Current Skills architecture is documented in [CC-skills-adoption-analysis.md](../agents-skills/CC-skills-adoption-analysis.md). Key differences: Plugins are cross-platform (Cowork + Agent SDK) with org marketplace distribution and admin provisioning; Skills are repo-local with auto-discovery. Plugins add structured form UI and OTel integration that Skills lack.

### Decision Rule

**Cowork/Plugins are enterprise deployment features. Developer-local CC usage (headless autonomous loops, interactive dev) gains no benefit. No adoption action is needed until capabilities need to be distributed to a broader team.**

### Potential Future Integration

If the framework or tooling becomes a team-wide tool:

1. **Package agents as a plugin** — portable bundle for distribution across team members
2. **Use OTel support** for centralized cost/usage tracking across members running CC workflows
3. **Create org marketplace** for skill and agent distribution

**Recommendation**: Do not integrate unless there is team distribution need. Cowork/Plugins target enterprise deployment and team-wide AI customization. The existing repo-local Skills architecture (`.claude/skills/`) already provides the modular capability pattern for individual developer use. Revisit if:

1. Agents or skills need distribution to non-developer stakeholders
2. Plugin API stabilizes and supports programmatic creation

## First-Party Financial Services Agent Collection

**Source**: [anthropics/financial-services][fin-svc]

Anthropic's reference collection of production-ready financial services agents and plugins. Distinct from the generic pre-built templates in the Cowork plugin templates above — this is a standalone repo with agent cookbooks, vertical plugins, and Model Context Protocol (MCP) data connectors.

**10 named agents** (as Cowork plugins in `plugins/agent-plugins/<slug>` and as Managed Agent templates in `managed-agent-cookbooks/`; checked 2026-11-26):

| Category | Agents |
|----------|--------|
| Coverage & Advisory | Pitch Agent, Meeting Prep Agent |
| Research & Modeling | Market Researcher, Earnings Reviewer, Model Builder |
| Fund Admin & Finance Ops | Valuation Reviewer, GL Reconciler, Month-End Closer, Statement Auditor |
| Operations & Onboarding | KYC Screener |

**6 vertical plugins** (in `plugins/vertical-plugins/`, checked 2026-11-26): financial-analysis (core), investment-banking, equity-research, private-equity, fund-admin, operations. The earlier wealth-management directory is gone.
**2 partner-built plugins** (in `plugins/partner-built/`): LSEG, S&P Global.

**12 MCP data connectors**: Daloopa, Morningstar, S&P Global, FactSet, Moody's, MT Newswires, Aiera, LSEG, PitchBook, Chronograph, Egnyte, Box.

**Deployment options**:

- Claude Code CLI: `claude plugin marketplace add anthropics/financial-services`
- Managed Agents API: `scripts/deploy-managed-agent.sh [agent-slug]` (deploys via `/v1/agents`)
- Cowork: upload plugin zips or add marketplace URL
- Microsoft 365: `claude-for-msft-365-install` provisions against Vertex AI, Bedrock, or internal LLM gateways for Excel, PowerPoint, Word, and Outlook

[fin-svc]: https://github.com/anthropics/financial-services

## Vertical Cowork Plugins (Advisor & Nonprofit Audiences)

Two further first-party Cowork plugins, distinct from the generic templates and the institutional
financial-services collection above:

**Claude for Financial Advisors** — a Cowork plugin for individual registered investment advisers,
originally published 2026-09-14 and updated with more connectors by 2026-10-27. Nine connectors ship
bundled with the plugin (BlackRock, Charles Schwab, Addepar, Envestnet, iCapital, Orion, Wealthbox,
Wealth.com, Zocks); advisors choose which to connect during guided setup in Cowork. Eight workflow
skills: advisor onboarding, alternative-investments brief, compliance and AI policy, estate and tax
brief, portfolio rebalance review, post-meeting notes and follow-up, pre-meeting prep, and prospect
intake. The page recommends an Enterprise plan for the audit logs RIAs need for recordkeeping
([source][fa-blog]).

**Claude for Nonprofits plugin** — announced 2026-10-26, built with a ~30-organization Design Partner
Circle spanning small regional teams to international groups. Installed automatically, at no additional
cost, for nonprofits already on Team or Enterprise plans. Three skill areas: extending a team (marketing,
hiring, board/leadership support), setting up Claude responsibly (mapping where an organization keeps
its records, checking a task against its AI policy), and funding the mission (finding funders/grants,
evaluating RFPs, drafting proposals and reports, donor relationship upkeep). This plugin is distinct from
the original Claude for Nonprofits *program* (discounted Claude access plus the Blackbaud/Candid/Benevity
connectors, launched 2025-12-02): the 2026-10-26 announcement's own text does not mention Cowork, unlike
the Financial Advisors plugin above, which is explicitly installed from "the plugin browser" inside
Cowork ([source][np-blog]).

## Open Feature Requests

- [x] **Dispatch for CLI** ([#36011][dispatch-cli], 2026-03-19) — Linux users want Cowork dispatch in CC CLI (mobile→terminal). Currently dispatch is Cowork desktop↔phone only. Alternative: Remote Control (`claude rc`) covers steering from mobile, but lacks dispatch's continuous conversation handoff. **Closed 2026-04-17** (stale-bot, `NOT_PLANNED`) — not implemented, closed for inactivity

[dispatch-cli]: https://github.com/anthropics/claude-code/issues/36011

## See Also

- [CC-channels-analysis.md](CC-channels-analysis.md) — push events from Telegram/Discord/iMessage into CC sessions
- [CC-chrome-extension-analysis.md](CC-chrome-extension-analysis.md) — browser automation in Cowork workflows
- [microsoft-365-copilot-agents-analysis.md § Microsoft Copilot Cowork][ms-cowork] — the disambiguated,
  Microsoft-branded "Cowork" that is not this product

## References

- [Cowork product page][cowork-product]
- [Cowork & Plugins announcement][cowork-blog]
- [Claude for Financial Advisors][fa-blog]
- [Expanding Claude for Nonprofits][np-blog]
- [Use Cowork safely][cw-safe] · [Cowork on Team and Enterprise][cw-admin] · [Cowork OpenTelemetry][cw-otel]
- [Manage Claude's tool access][tool-access] · [Custom connectors via remote MCP][remote-mcp] · [Auto-connect apps][auto-connect]
- [Microsoft 365 connector security guide][m365-sec] · [Sensitivity-label blocking][m365-labels] · [Cowork and chat are one Claude][unified] · [Scheduled tasks][sched] · [Computer use in Cowork][cw-cu]
- [CC Skills docs][cc-skills]
- [Agent SDK Plugins docs][sdk-plugins]
- [Agent SDK Skills docs][sdk-skills]

[cowork-product]: https://claude.com/product/cowork
[cowork-blog]: https://claude.com/blog/cowork-plugins-across-enterprise
[fa-blog]: https://claude.com/blog/claude-for-financial-advisors
[np-blog]: https://claude.com/blog/expanding-claude-for-nonprofits
[cw-safe]: https://support.claude.com/en/articles/13364135-use-claude-cowork-safely
[cw-admin]: https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans
[cw-otel]: https://support.claude.com/en/articles/14477985-monitor-claude-cowork-activity-with-opentelemetry
[tool-access]: https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access
[remote-mcp]: https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp
[auto-connect]: https://support.claude.com/en/articles/15537633-auto-connect-your-organization-s-apps-to-claude
[m365-sec]: https://support.claude.com/en/articles/12684923-microsoft-365-connector-security-guide
[m365-labels]: https://support.claude.com/en/articles/18549037-block-files-and-email-from-claude-by-sensitivity-label
[unified]: https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude
[sched]: https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
[cw-cu]: https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork
[cc-skills]: https://code.claude.com/docs/en/skills
[sdk-plugins]: https://code.claude.com/docs/en/agent-sdk/plugins
[sdk-skills]: https://code.claude.com/docs/en/agent-sdk/skills
[ms-cowork]: ../../non-cc/agents/microsoft-365-copilot-agents-analysis.md#microsoft-copilot-cowork-ga-june-2026
