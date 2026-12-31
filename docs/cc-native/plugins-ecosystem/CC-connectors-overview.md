---
title: Claude Connectors — MCP-Based Integrations
purpose: Analysis of Claude's connector ecosystem, capabilities, limitations, and platform availability.
created: 2026-03-19
updated: 2026-12-31
status: assess
---

## Claude Connectors Overview

Connectors extend Claude via [MCP (Model Context Protocol)][mcp] — an open standard by Anthropic for AI-to-external-service interaction. They provide tool access (search, read, act) and UI rendering (charts, maps, forms via MCP Apps).

CC version requirements: >=2.1.46 (MCP bridge), >=2.1.63 (opt-out env var), 2.1.71 (OAuth fixes).

## Prebuilt Connectors

| Connector | Read | Write | Plan | Status (unverified) |
|-----------|------|-------|------|--------|
| Google Drive | Docs, Sheets, Slides, PDF, Office, OpenDocument, PNG/JPEG (about 10 MB export cap on Google files) | Creates new files | Pro+ (unverified) | Beta |
| Gmail | Search & read threads | No (can't send/draft) | Pro+ | Beta |
| Google Calendar | Schedule, attendees, conflicts | No (can't create/modify/delete) | Pro+ | Beta |
| GitHub | File names, file contents, branch content | No | All plans | GA |
| Slack | Searches channels, direct messages, files (Claude app must be installed in Slack first) | No (search only; inferred, writes not stated) | Team/Enterprise | Beta |
| Microsoft 365 | SharePoint, OneDrive, Outlook, Teams | Yes (OneDrive/SharePoint files, Outlook mail, drafts and calendar events, Teams messages; admin-controlled) | All plans (work/school accounts need Entra Global Administrator consent; Team/Enterprise: work/school only) | GA |

**Key pattern**: Gmail, Google Calendar and GitHub are **read-only** — Claude can search and answer questions but cannot create, modify, or delete content there. Drive can create new files, and Microsoft 365 has write actions.

## Custom Connector Types

| Type | Hosting | Distribution | Use case |
|------|---------|-------------|----------|
| Remote MCP servers | Cloud | URL | Custom APIs, cloud tools |
| MCP Apps | Cloud | URL | Interactive UI (charts, maps, forms) |
| MCP Bundles (MCPB) | Local | Desktop package | Desktop tools with dependencies. Directory listings deprecated (read 2026-12-31, [publishing](#publishing-to-the-directory)) |
| Self-serve local MCP | Local | npm/PyPI (plugins) | Developer tools, CLI integrations |

## Platform Availability

| Platform | Remote MCP | Local MCP | MCP Apps | Plugins | claude.ai Connectors |
|----------|-----------|-----------|----------|---------|---------------------|
| Claude.ai | Yes | No | Yes | No | Native |
| Claude Desktop | Yes | Yes | Yes | Yes | Yes |
| Claude Mobile | Yes | No | No | No | Yes |
| Claude Code | Yes | Yes (plugins) | No | Yes | Yes (since v2.1.46) |
| Claude Cowork | Yes | Yes | Yes | Yes | Yes |

### File transfers through connectors (read 2026-12-29)

**Now generally available:** the [changelog entry][files-ga-log] (2026-12-18, read 2026-12-29) marks file transfers GA on the web, Claude Desktop, iOS, Android and Claude Code, except Claude Code on the web. It is on for Pro, Max and Ultra; Free works in chats only and is still rolling out; Team and Enterprise stay off until an owner turns it on. The Help Center article, re-read the same day, no longer calls the feature beta; it lists Claude Code on the web for saving only, in beta.

Claude can send a file to a connected app and save a file that the app offers
([file transfers][file-transfers]):

- **Plans:** Pro, Max and Ultra; on Free in chats only, and not on every account yet. On Team and Enterprise both
  directions are off until an Owner or Primary Owner turns on uploads, downloads or both under
  Organization settings > Connectors. Organizations that can't use it include those using HIPAA settings, zero data retention,
  customer-managed encryption keys, Access Transparency, a default workspace that
  keeps data outside the US, or a FERPA setup, and Claude for Teachers accounts. On Team and
  Enterprise, using it in chats also needs Chat and Cowork unified (Organization settings > Capabilities). With the Compliance API
  on (Enterprise), sent and saved files are usually recorded in its activity feed.
- **Surfaces:** chats in the new Claude experience on the web, Claude Desktop, iOS and Android; Claude
  Code in the terminal and in VS Code; the Code tab in Claude Desktop (paid plans); and Claude Code on
  the web (saving only, beta). Not in Incognito chats, the new version of projects (beta), most cloud
  scheduled tasks, or Claude Code sessions started with Remote Control; saving is unavailable in some
  chats linked to a computer.
- **Apps:** only directory connectors whose developer added file support. Custom connectors and MCP
  servers you add yourself don't work.
- **Approval:** Claude asks before the first file it sends to each app, even in Auto mode or with the
  tool set to Always allow. Before the first file it saves from each app it usually asks; after that,
  saving follows the permission set for that connector tool.
- **Claude Code:** on your computer, saved files go to a connector-downloads folder under `~/.claude/projects` and are
  deleted after 30 days by default; plan mode saves nothing. Claude Code refuses most files named like
  credentials, such as `.env` or `.pem`, unless you attached them yourself, and asks before sending a
  file from outside the working folders unless permissions are bypassed. It needs a Claude account
  sign-in (not an API key or a cloud provider), and setting `DISABLE_TELEMETRY`, `DO_NOT_TRACK` or
  `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` turns file transfers off.
- **Limits:** Claude Code on your computer sends files up to 500 MB each, eight at a time; chats send
  up to 10 files and 500 MB in total, with attachments up to 400 MB each.
  Saved files can be up to 500 MB each, 10 at a time. An app can set lower limits.
- **Data path:** files pass through Anthropic's servers, which keep a temporary encrypted copy of
  sent files, plus a temporary copy of some images and videos for safety scanning that is typically
  deleted within two weeks. The article warns that a file from an app can contain text written to mislead Claude.

### Remote MCP tool images on the Messages API (beta)

This is the API's MCP connector, not a claude.ai connector. Since a [changelog entry][mcp-images-log] dated 2026-12-18, an image that a remote MCP server's tool returns reaches Claude as an image instead of a text line. It needs the beta header `mcp-client-2026-11-21`, sent as the only MCP beta header; the [MCP connector page][mcp-connector-api] says combining it with another `mcp-client` header returns a 400, and lists cases where images are left out, among them when the tool errors, on Mythos Preview and Claude 4.7 or earlier, and on Microsoft Foundry on Azure. Some code examples on that page still send the older `mcp-client-2025-11-20` header (both read 2026-12-29).

### Artifacts installed as desktop apps (beta)

Anthropic's [changelog entry][artifact-app-log] (dated 2026-11-24) and [help article][artifact-app-help] (both read 2026-12-04) say an artifact can be installed from Claude Desktop as an app with its own icon and window, through "Install as app". It is a beta, rolling out on Mac and Windows only, not Linux, web or mobile (help article); it needs Claude for Mac or Windows 6.28899.0 or later, and an app opens only while online and signed in. Installed apps can ask for permissions (notifications, shortcuts, floating windows, menu bar or tray items, full computer access), each approved per app version. Artifacts made from templates, legacy artifacts and Claude Cowork live artifacts cannot be installed. The help article lists Free through Enterprise plans; Team has it on by default, Enterprise keeps it off until an Owner enables it under Organization settings > Artifacts, and HIPAA-ready organizations cannot use it. Installed apps are not covered by zero data retention. This is a claude.ai and Desktop feature, not a connector or Claude Code feature, and we did not test it.

### Claude Code MCP Bridge (v2.1.46+)

Since [v2.1.46 (Feb 18, 2026)][cc-changelog], Claude Code automatically surfaces MCP servers configured in claude.ai — including Gmail, Google Drive, and Google Calendar connectors.

**Setup** ([source][cc-mcp-docs]):

1. **Configure in claude.ai**: Go to [claude.ai/settings/connectors](https://claude.ai/settings/connectors) and add Google connectors. Authenticate with your Google account. (Team/Enterprise: admin must enable first.)
2. **Connectors auto-appear in CC**: Start Claude Code and run `/mcp` — claude.ai servers show up with indicators marking their origin. No extra CLI setup needed.
3. **Use naturally**: Ask Claude directly — "search my Gmail for emails about the deploy failure", "what meetings do I have tomorrow", "find the architecture doc in Drive". Gmail, Calendar and GitHub are read-only; Claude searches and answers there but cannot send, create, or modify anything.

**Opt out**: `ENABLE_CLAUDEAI_MCP_SERVERS=false claude` (added in [v2.1.63, Feb 28, 2026][cc-changelog])

**v2.1.71 fixes** (March 7, 2026):

- Fixed startup UI freeze when many connectors refresh OAuth tokens simultaneously
- Fixed connectors failing to reconnect after OAuth token refresh
- Fixed startup notification noise for unauthenticated org connectors
- Removed notification spam for every org-configured connector

## Google Connectors Detail

### Google Drive

- **Supported**: Google Docs, Sheets and Slides, PDF, Word/Excel/PowerPoint, OpenDocument and PNG/JPEG files; can create new files in Drive (checked 2026-11-26)
- **Not supported**: comments and suggested edits
- **Size cap**: about 10 MB applies to Google's export of Docs/Sheets/Slides for files picked into a chat or project; over the cap Claude gets only the name and details. Picked files convert to Markdown (Docs, no images), CSV (Sheets, all tabs) and plain text (Slides)
- **Access**: Permission-mirrored — only docs the user can view
- **Setup**: + then "Add from Google Drive" in chat; in a private project, knowledge section → "Add files" → Google Drive
- **Workaround**: Convert `.docx` to Google Docs via File → Save as Google Docs
- **Reconnect**: on the connector's page under claude.ai/customize/connectors/yours (Reconnect, Disconnect, Remove)

### Gmail

- **Can do**: Search emails, analyze threads, provide citations linking to source
- **Cannot do**: Create, send, or modify emails; view embedded images
- **Access**: Mirrors existing Gmail permissions (specific OAuth scopes undocumented; unverified)

### Google Calendar

- **Can do**: Query schedule, meeting details, attendees, conflict detection, pattern analysis; citations link to original events
- **Cannot do**: Create, modify, or delete events; send invitations
- **Access**: Only calendars accessible to the authenticated user

### Common Google Connector Properties

- **Auth**: Direct Google account authentication (no API keys)
- **Admin**: Team/Enterprise requires Owner or Primary Owner to enable integrations
- **Data handling**: Retrieved data stored on Anthropic servers with security protections; retention tied to chat (delete chat = delete data); models not trained on integration data (unverified)
- **Access pattern**: Data retrieved only on explicit user request, minimal information fetched

## Applicability to Coding Agent Workflows

| Aspect | Fit | Rationale |
|--------|-----|-----------|
| Code execution | No | Connectors are for data access, not compute |
| Research input | Yes | Drive/Gmail feed docs and threads into CC context via MCP bridge |
| Task automation | Low | Gmail, Calendar and GitHub are read-only; Drive and Microsoft 365 can write |
| CI/CD integration | No | Use GitHub Actions or Claude Code directly |
| Multi-repo orchestration | No | Connectors don't provide repo-level operations |
| Enterprise admin | Yes | Connectors + plugins provisioning via admin controls |

**Bottom line**: Since v2.1.46, all claude.ai connectors work in Claude Code via the MCP bridge. Gmail, Calendar, GitHub and Slack connectors are read-only (search/answer only; Slack write capability is not stated, search-only is inferred); Drive can create new files and Microsoft 365 has the broadest write actions (OneDrive/SharePoint files, mail, calendar events, Teams messages), admin-controlled for work/school accounts.

## Discovery

- Full docs index: `https://claude.com/docs/llms.txt`
- Connectors Directory: third-party integrations across Claude products; see [§ Public Connectors Directory](#public-connectors-directory)

### Public Connectors Directory

Observed 2026-11-25 on the [public directory page][dir] (a JavaScript-rendered page, read with a headless browser; a plain fetch returns nothing). Evidence level: observed on the vendor's page; the counts move, so treat them as a snapshot.

- **Counts (2026-11-25)**: "Show all 1224" connectors and "Show all 544" plugins. A fetch of the same page on 2026-11-24 showed 1,218 and 542. Only the first screen of cards (34 distinct connector links) was read in full; the other connectors sit behind the "Show all" links and were not enumerated.
- **Layout**: sections for Top connectors, Top plugins, Trending connectors (9) and New connectors (7), then a filter bar.
- **Filters**: 17 categories (Commerce & shopping, Communication, Consumer health, Creative, Data & analytics, Developer tools, Education, Financial services, Health & life sciences, Legal, Media & entertainment, Nonprofit, Other, Productivity, Sales & marketing, Travel, Healthcare); three types (Web, Desktop extension, Interactive); five sorts (Recommended, Most popular, Trending, Newest, A-Z).
- **"Anthropic verified" badge**: every card and detail page read on 2026-11-25 (34 listed connectors, and 12 detail pages: the ten in the table below plus Firecrawl and Checkatrade) carries the checkmark with the tooltip "Anthropic verified". Anthropic's own [verification page][verif] defines the labels: a Verified connector had its tools tested for quality and compatibility and met the Software Directory Policy at review time; Anthropic says this is not a security audit or a guarantee, and the developer can change the tools afterwards. The other label is Community (screened, not reviewed in depth). New submissions are listed as Community by default, and Anthropic's automated assessment may escalate popular ones to Verified review; there is no separate application ([submission guide][submit]). No Community card was visible in the portion read, so the share of Verified entries across all 1,224 is unknown.
- **Surfaces**: the detail pages do not state which Claude surfaces (web, desktop, Claude Code) a connector supports; only the Type filter hints at it. Claude Code reaches claude.ai connectors through the [MCP bridge](#claude-code-mcp-bridge-v2146).

Each entry's detail page shows its categories, maker, whether sign-in is required, the month added, the remote MCP URL and the tool list. Selected entries, each read at its own directory page on 2026-11-25 (all show the Anthropic verified badge). "Added" is the month the page shows; seven of the ten show November 2025, which may mark when the current listing began rather than when the connector first shipped:

| Entry | What it connects | Added | Sign-in |
|---|---|---|---|
| [Canva][c-canva] | Search, create, import and export designs | Nov 2025 | Required |
| [Box][c-box] | Search, Q&A and metadata extraction over Box files | Nov 2025 | Required |
| [monday.com][c-monday] | Boards, items and workflows; also CRM use | Nov 2025 | Required |
| [Notion][c-notion] | Search and edit pages and databases; skills and memory in Notion | Nov 2025 | Required |
| [Asana][c-asana] | Tasks, projects, portfolios and goals | Nov 2025 | Required |
| [Atlassian MCP][c-atlassian] | Jira, Confluence, Loom, Bitbucket under existing permissions; admin controls delete tools | Nov 2025 | Required |
| [Figma][c-figma] | Design context to code; diagrams in FigJam | Nov 2025 | Required |
| [Shopify][c-shopify] | Store building, products, orders, inventory, analytics | Apr 2026 | Not required |
| [ElevenLabs][c-elevenlabs] | Create and manage ElevenAgents voice agents | Jul 2026 | Required |
| [Zoho CRM][c-zohocrm] | Leads, deals, contacts; regional MCP URLs | Sep 2026 | Required |

- **PandaDoc (read 2026-11-27)**: document creation, e-signature sending and tracking. The [directory page][c-pandadoc] shows "Anthropic verified", sign-in required, added May 2026, remote MCP URL `https://mcp.pandadoc.com/v1/mcp` and 11 tools (create, create from Markdown, update, send, status get and change, details, summary, content, list, search). PandaDoc's [help article][pandadoc-help] and [developer guide][pandadoc-dev] document OAuth sign-in (Allow access, then Authorize), install from Customize > Connectors, and `claude mcp add pandadoc --transport http <url>` for Claude Code. Two caveats from those pages: accounts on `app.pandadoc.eu` must add a custom connector with `https://mcp.pandadoc.eu/v1/mcp`, because the directory listing reaches only the global server (each server returns only its own region's documents); and the help article says the connector is included in all PandaDoc plans at no extra cost "for a limited time", with usage limits possible later. Neither page states a Claude plan requirement (the help article mentions Claude plans only for egress-allowlist settings); a PandaDoc [community post][pandadoc-post] (a lead, not evidence) says building an artifact on the connector needs a Claude plan with connected artifacts and Create and edit files enabled. We did not test the connector.
- **Business and CRM entries**: monday.com and Zoho CRM are not covered in [CC-business-api-integrations.md](CC-business-api-integrations.md) (its [CRM section](CC-business-api-integrations.md#crm) covers HubSpot and Salesforce); that doc owns the business-API comparison and this table does not repeat it.
- **Entries in other docs**: Firecrawl's directory connector (Verified, added July 2026, read 2026-11-25) is analysed in [CC-web-scraping-plugins-analysis.md § Hosted Connector Route](CC-web-scraping-plugins-analysis.md#hosted-connector-route-chatgpt-and-claude); Checkatrade's (Verified, added July 2026, sign-in not required, read 2026-11-25) in [evaluation-data-resources-landscape.md](../../sdlc-lcm/evaluation-data-resources-landscape.md#3-datasets). Submission requirements are in [agent-identity-auth-landscape.md](../../sdlc-lcm/agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable).

### Publishing to the directory

From [Publish to the directory][publish] (read 2026-12-31). The directory is one of three distribution routes,
compared in [CC-plugin-packaging-research.md § Organization management, publishing and marketplaces](CC-plugin-packaging-research.md#organization-management-publishing-and-marketplaces);
this section covers only the directory.

- **Where:** the developer portal at `claude.ai/directory/manage`, **Submit new**, then **Plugin bundle** (a
  plugin folder in a GitHub repository, which must be public before the listing goes live) or **MCP
  connector** (one remote server's URL, no repository needed). A remote MCP server is submitted as a
  connector even when a bundled plugin already references it.
- **Who:** Pro, Max, Ultra, Team and Enterprise plans; Free accounts can't submit. On Team and Enterprise an
  Owner submits; on Enterprise an Owner can also grant the **Directory** permission through a custom role.
- **Review:** every plugin bundle version gets automated validation and a security scan. Connector
  submissions are scanned for policy compliance, then the submitter publishes the approved listing. The
  Community default, escalation to Verified review and the label definitions are under
  [§ Public Connectors Directory](#public-connectors-directory).
- **Verified organizations:** separate from a listing's label, an organization can request Verified status
  (paid plan and proven domain; a person at Anthropic decides).
- **Desktop extensions:** listings are deprecated and the directory no longer accepts local servers packaged
  as MCPB; a local server is distributed through the directory inside a plugin bundle.
- **Earlier Console submissions:** existing listings stay, but the Console plugin form is no longer
  supported. Withdraw and resubmit through the portal, or, where there is no Withdraw button, ask Anthropic
  by e-mail (address on the page) to move it. Until then the portal can refuse the same repository and folder.

### MCP Apps

From [Get started with MCP Apps][mcp-apps] (read 2026-12-31): an MCP App is interactive UI that an MCP server
renders inside a Claude conversation, built with the [MCP Apps SDK][ext-apps].

- **Build:** register tools and resources with `registerAppTool()` and `registerAppResource()`, and call
  `App.connect()` without a transport argument so the SDK detects the host.
- **Sandbox domain:** for Claude, `ui.domain` is the first 32 hex characters of the SHA-256 of the server
  URL, followed by `.claudemcpcontent.com`.
- **Requirements:** app tools, entry points and embedded websites need a remote server. In a directory
  connector, entry points and embedded websites also need a Verified listing. The side panel, app tools,
  entry points and embedded websites (in custom connectors) aren't available in every organization.
- **Authoring help in Claude Code:** `/plugin marketplace add modelcontextprotocol/ext-apps`, then
  `/plugin install mcp-apps@mcp-apps`, installs the MCP Apps skills plugin for building apps.

## DeepLearning.AI course: MCP: Build Rich-Context AI Apps with Anthropic

DeepLearning.AI's short course *MCP: Build Rich-Context AI Apps with Anthropic* is listed as
intermediate level, 1h58m, with 11 video lessons, 6 code examples and a graded quiz (as listed on
2026-12-12; the page shows "Updated Aug 13, 2026"). It is created in partnership with Anthropic and
taught by Elie Schoppik, Head of Technical Education at Anthropic. We read the course page through a
Wayback Machine capture we made on 2026-12-12 ([capture][dlai-mcp-capture]); the lessons were not
read. The page:

- argues that writing a custom integration for every use case has split AI development, and presents
  MCP (developed by Anthropic, per the page) as the common way for an application to reach outside
  tools, data and prompts; an application can hold several MCP clients, each paired with one server,
  and a server runs either as a local subprocess or as a remote process;
- builds one running example: a chatbot with tools for searching academic papers is made
  MCP-compatible, gets its own server (built with FastMCP and tested in MCP Inspector, offering tools,
  resources and prompt templates) and a client to reach it;
- connects the chatbot to two of the reference servers from Anthropic's MCP team (filesystem, and
  fetch, which returns web pages as markdown), sets up Claude Desktop to use the same servers, and
  deploys the server remotely;
- also covers MCP's roadmap, including multi-agent setups, a registry, server
  discovery and auth;
- says it helps to know Python and the basics of LLM prompting and application development.

Our reading: an introduction to MCP's client-server plumbing, not to the connectors this doc lists;
the page doesn't say how far the code goes beyond one chatbot.

## References

- [Connectors overview][overview]
- [Google Drive connector][drive]
- [Gmail connector][gmail]
- [Google Calendar connector][calendar]
- [GitHub connector][github]
- [Slack connector][slack]
- [Microsoft 365 connector][ms365]
- [Send files to connected apps and save files from them][file-transfers] (Help Center, read 2026-12-11)
- [CC MCP docs][cc-mcp-docs]
- [MCP specification][mcp]
- [Connectors directory][dir], [connector verification][verif], [submission guide][submit]
- [Publish to the directory][publish] (read 2026-12-31)
- [Get started with MCP Apps][mcp-apps], [MCP Apps SDK][ext-apps] (read 2026-12-31; the SDK link opens its API reference home page)
- Artifacts as apps: [changelog][artifact-app-log], [help article][artifact-app-help]
- PandaDoc: [directory page][c-pandadoc], [help article][pandadoc-help], [developer guide][pandadoc-dev]
- [Cowork plugins & enterprise analysis](CC-cowork-plugins-enterprise-analysis.md)
- [DeepLearning.AI MCP course page, Wayback capture][dlai-mcp-capture] (captured and read 2026-12-12; summarised, not quoted; the site's terms allow personal, non-commercial use only)

[dlai-mcp-capture]: https://web.archive.org/web/20261212163047/https://www.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic

[overview]: https://claude.com/docs/connectors/overview
[drive]: https://claude.com/docs/connectors/google/drive
[gmail]: https://claude.com/docs/connectors/google/gmail
[calendar]: https://claude.com/docs/connectors/google/calendar
[github]: https://claude.com/docs/connectors/github/index
[slack]: https://claude.com/docs/connectors/slack/index
[ms365]: https://claude.com/docs/connectors/microsoft/365
[file-transfers]: https://support.claude.com/en/articles/18534325-send-files-to-connected-apps-and-save-files-from-them
[mcp]: https://modelcontextprotocol.io
[dir]: https://claude.com/marketplace/connectors-plugins
[verif]: https://claude.com/docs/connectors/verification
[submit]: https://claude.com/docs/connectors/building/submission
[publish]: https://claude.com/docs/directory/publish
[mcp-apps]: https://claude.com/docs/connectors/building/mcp-apps/getting-started
[ext-apps]: https://apps.extensions.modelcontextprotocol.io/api/index.html
[c-canva]: https://claude.com/marketplace/connectors/canva
[c-box]: https://claude.com/marketplace/connectors/box
[c-monday]: https://claude.com/marketplace/connectors/monday
[c-notion]: https://claude.com/marketplace/connectors/notion
[c-asana]: https://claude.com/marketplace/connectors/asana
[c-atlassian]: https://claude.com/marketplace/connectors/atlassian
[c-figma]: https://claude.com/marketplace/connectors/figma
[c-shopify]: https://claude.com/marketplace/connectors/shopify
[c-elevenlabs]: https://claude.com/marketplace/connectors/elevenlabs
[c-zohocrm]: https://claude.com/marketplace/connectors/zohocrm
[c-pandadoc]: https://claude.com/marketplace/connectors/pandadoc
[pandadoc-help]: https://support.pandadoc.com/en/articles/15206200-pandadoc-claude-connector
[pandadoc-dev]: https://developers.pandadoc.com/docs/getting-started-with-mcp
[pandadoc-post]: https://community.pandadoc.com/inspiration-33/turn-claude-into-your-pandadoc-workspace-3173
[artifact-app-log]: https://claude.com/changelog/install-claude-artifacts-as-apps
[artifact-app-help]: https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app
[cc-changelog]: https://code.claude.com/docs/en/changelog
[cc-mcp-docs]: https://code.claude.com/docs/en/mcp
[files-ga-log]: https://claude.com/changelog/files-now-work-with-connectors
[mcp-images-log]: https://claude.com/changelog/mcp-tool-images-on-the-messages-api
[mcp-connector-api]: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector
