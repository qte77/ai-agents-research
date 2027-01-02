---
title: GitHub Copilot Cloud Agent Analysis
purpose: Analysis of Copilot on github.com (cloud agent, automations, MCP configuration, custom instructions, automatic code review, responsible-use mitigations) as the cloud counterpart to the Copilot CLI.
created: 2026-10-24
updated: 2027-01-02
status: assess
---

**Details:** Proprietary, GitHub-hosted. Automations launched 2026-06-02 ([changelog][cl-automations]) and
gained API triggers, more tools and credit limits on 2026-10-28 (GitHub Universe '26, per the [changelog entry][cl-auto-1028]; read 2026-12-12);
Copilot code review is generally available, Copilot approvals are public preview (unverified: the code review page, checked 2026-11-26, labels only cross-repository context, passing suggestions to the cloud agent and Max/Adaptive effort as preview)
([code review concepts][cr-concepts]). Every claim below was fetched first-party on 2026-10-24 and
re-checked by an independent falsification pass (19 of 19 confirmed, none wrong); the
[GitHub certifications](#github-certifications) rows were added and fetched first-party on
2026-11-12, and the 2026 Universe additions (automations, connectors, Fusion, the Copilot app and
Agentic Workflows) were fetched on 2026-12-12 and re-checked in two falsification passes. The terminal agent is covered separately in
[github-copilot-cli-analysis.md](github-copilot-cli-analysis.md).

## What It Is

GitHub's docs list four Copilot surfaces on github.com — "Chat", "Agentic experiences", "Code
review" and "Automations" ([Copilot on GitHub][surfaces]). This doc covers the agentic ones: the
**cloud agent**, which works in a GitHub-hosted environment and opens pull requests; **automations**,
which start the cloud agent without a person; and **code review**, which shares the cloud agent's
Model Context Protocol (MCP) configuration.

## Automations

Automations make the cloud agent "run automatically, either on a schedule or in response to an
event in a repository" ([create automations][automations]):

- **Triggers:** the docs page (checked 2026-11-26) describes schedule, repository-event (issue and
  pull request) and API triggers plus a Manual trigger for testing, and does not list schedule
  intervals or a "pull request is synchronized" trigger. A later changelog entry, "Trigger Copilot automations with comments"
  ([2026-08-03][cl-comments]), adds comment triggers, which the docs page's trigger list doesn't
  yet show.
- **Where:** "Automations are not available in public repositories." The launch entry says they are
  "supported in private and internal repositories, with support for public repositories coming
  soon" ([changelog][cl-automations]).
- **Plans:** "GitHub Copilot Pro, GitHub Copilot Pro+, GitHub Copilot Max, … GitHub Copilot Business,
  and GitHub Copilot Enterprise"; Business and Enterprise need the cloud-agent policy enabled by an
  admin ([create automations][automations]). The page carries no preview label.
- **Visibility:** "The Copilot cloud agent sessions started by an automation are visible to others
  with access to the repository. Don't include secrets or other sensitive information in your
  prompt"; the page points to repository secrets instead.

- **Universe '26 additions (2026-10-28, [changelog][cl-auto-1028]; read 2026-12-12):** API triggers
  (REST) so external systems such as Jira, Sentry or PagerDuty can start a run; 24 more GitHub
  triggers across issues, pull requests, discussions and security alerts (for example "Dependabot alert
  created"); run-completion triggers ("Automation run succeeded" / "failed") that chain automations
  (a "Can be triggered by" setting defaults to "Only users", so automation-generated events don't fire
  triggers unless set to "Users and Copilot"); 20 more GitHub tools; tools from custom MCP servers; and
  optional AI-credit limits per run, day, week or month. The entry carries no preview or GA label and
  needs write access to the repository.
- **Docs page, re-read 2026-12-12 ([create automations][automations]):** names schedule, repository
  event and API triggers plus a comment example and a Manual test trigger, and does not mention
  run-completion triggers (changelog and docs differ). It adds three things the changelog entry lacks:
  a per-run credit limit has a minimum of 30 AI credits, and daily, weekly and monthly limits only stop
  new runs; shared automations are visible to everyone with repository access, editable with write
  access, bill the repository owner and act under Copilot's identity; and groups of automations can
  "learn from outcomes and suggest improvements to themselves", with proposals left for review. It
  still says automations are unavailable in public repositories, and it covers cloud runs (VS Code
  1.144 or later for the Agents window). The Copilot app [automations page][app-automations] (read in
  full 2026-12-12) says the app supports local automations, which run from the user's own environment, and cloud
  ones; its credit limits apply to cloud automations only. Shared automations ("rolling out") and
  outcome learning also have their own 2026-10-28 changelog entries ([shared][cl-auto-shared],
  [outcomes][cl-auto-learn]); the outcome-learning entry is cited by its title only, as its text was
  not read.

## MCP servers

Per [configure MCP servers][mcp-config]:

- "The GitHub MCP server and Playwright MCP server are enabled by default, and you can add your own
  servers alongside them."
- Configuration is JSON with an `mcpServers` object, set in the repository's Copilot settings.
- "Only Agents secrets and variables with names prefixed with `COPILOT_MCP_` will be available to
  your MCP configuration."
- "Remote MCP servers that use OAuth for authentication and authorization are not currently
  supported. Only MCP tools are supported. Resources and prompts from the MCP server are not
  currently supported."
- **Connectors (public preview, [announced 2026-10-28][cl-connectors]; read 2026-12-12):** GitHub-verified
  MCP servers (26 services at launch, including Slack, Figma, Notion, Sentry and Linear) that you
  connect once by signing in; GitHub manages the configuration and authentication. The
  [connectors docs][connectors] list the Copilot app, CLI, VS Code, Copilot in the cloud and GitHub
  Mobile as surfaces. They work in cloud sandbox sessions but are "not yet supported" in sessions
  run on GitHub Actions, such as assigning an issue to Copilot. Business and Enterprise need the
  "Editor preview features" policy and, with an MCP allowlist, the connector's URL on it. Later
  entries added eight services on [2026-11-18][cl-conn-1118] (Supabase, Box, Calendly and others) and
  17 on [2026-12-03][cl-conn-1203] (Azure DevOps, Trello, Cypress and others), still public preview.
- "The repository MCP configuration is shared by Copilot cloud agent and Copilot code review."
  Code review only uses read-only tools: it "excludes tools when this [`annotations.readOnlyHint`]
  annotation is missing or set to `false`."

**[github/github-mcp-server][gh-mcp]** — MIT, 34,782★, latest release `v2.3.0` (2026-11-24)
(`gh api`, checked 2026-11-26). Runs remotely at `https://api.githubcopilot.com/mcp/` or locally (Docker image
or stdio binary). A `--read-only` flag skips write tools ("Read-only mode takes priority"), and
toolsets narrow what is exposed. "GitHub Enterprise Server does not support remote server hosting",
so GHES users run it locally. Playwright MCP's own coverage is in
[CC-web-scraping-plugins-analysis.md § Playwright MCP Server](../../cc-native/plugins-ecosystem/CC-web-scraping-plugins-analysis.md#playwright-mcp-server).

The OAuth limitation above still stands on the [configure MCP servers][mcp-config] page (re-read
2026-12-12): "do not currently support remote servers that use OAuth". Connectors are the managed
route around it for the verified services, though not inside Actions-run sessions.

## Copilot Fusion

Copilot Fusion is a model-picker choice that routes and orchestrates models per prompt instead of
fixing one model. It spans surfaces (CLI, IDEs, the Copilot app, cloud), so it is described here once;
the CLI side is in [github-copilot-cli-analysis.md](github-copilot-cli-analysis.md).

- **Status:** generally available per the [changelog][cl-fusion] and the [docs][fusion] (read 2026-12-12).
- **Routing:** per prompt it picks Single (one model), Cascade (a cheaper model drafts and a quality
  check accepts or escalates) or Critique (draft, review, revise) ([changelog][cl-fusion]).
- **Effort tiers by plan ([docs][fusion]):** Standard on every plan including Free; High and Max only
  on Pro+, Max, Business and Enterprise. The changelog says "all Copilot plans" without that split.
- **Billing:** each model used is billed at its own standard rate, with no separate Fusion charge; High
  and Max may use more AI credits than Standard. The [changelog][cl-fusion] gave paid plans a 30%
  discount on model costs ("For a limited time"); the docs dated it "Through December 31, 2026"
  ([archived copy, 2026-12-24][fusion-wb]). The [live docs][fusion] no longer mention it and state only the
  per-model standard rate (read 2027-01-02).
- **Surfaces:** the changelog lists VS Code, the Copilot app, the CLI and JetBrains, with others
  "coming soon"; the docs list more (Visual Studio, github.com and GitHub Mobile), and a
  [2026-11-17 entry][cl-fusion-up] adds github.com and Visual Studio availability, with the production
  mobile apps "coming shortly".
- **Local models:** [2026-10-28 entry][cl-fusion-local] labels it an experimental, opt-in preview; the
  docs label it public preview. MAI Code 1.1 Flash (managed download on Windows only) and Qwen3.8 Flash
  Next (bring your own, through an OpenAI-compatible local server); local models are used only at the
  Standard tier.
- **Benchmark claim (vendor, unverified by me):** the 2026-11-17 entry reports a 71.2% Terminal-Bench
  4.1 resolution rate for Fusion Max, with cost given only relative to other models (read 2026-12-12).

## Copilot app: Projects and security alerts

Both are public preview in the GitHub Copilot app, announced 2026-10-28 ([app release notes][cl-app],
[security extension][cl-security]; read 2026-12-12).

- **Projects:** a workspace for a goal that spans repositories or none, with a Library of reference
  files, an Overview of sessions grouped by Needs input, Open, Working and Done, and an Automations tab
  for recurring tasks ([docs][projects]). Single-repository tasks still start from the repository.
- **Security alerts:** a canvas, installed as the `github-security` plugin, that lists open code
  scanning alerts by severity and offers Explain and Fix. Fix edits only the local working copy and does
  not commit, push or close the alert; Explain and Fix use AI credits ([docs][security-alerts]).
  Only code scanning alerts appear (no Dependabot or secret scanning). It works on github.com and
  Enterprise Cloud with data residency, not Enterprise Server.

## GitHub Agentic Workflows

[GitHub Agentic Workflows][cl-gh-aw] (`gh aw`, from GitHub Next) define repository automation in
Markdown and run as GitHub Actions, with read-only permissions by default and a threat-detection job
before proposed changes apply. Generally available since 2026-10-28 per the changelog (read
2026-12-12), on Free, Team and Enterprise; the default Copilot CLI engine needs a Copilot license, and
other coding agents can be used. It is a separate product from the automations above: automations run
the cloud agent from Copilot settings, Agentic Workflows live in the repository's Actions.

## Repository custom instructions

Per [add repository instructions][repo-instructions], Copilot reads:

- `.github/copilot-instructions.md` (repository-wide);
- `.github/instructions/NAME.instructions.md` files scoped by `applyTo` globs (path-specific);
- "one or more `AGENTS.md` files, stored anywhere within the repository" (nearest wins when nested),
  or "a single `CLAUDE.md` or `GEMINI.md` file stored in the root of the repository".

Repository-wide instructions apply to "all requests made in the context of a repository" and are
enabled for code review by default; "Currently, on GitHub.com, path-specific custom instructions
are only supported for Copilot cloud agent and Copilot code review." When several sets apply,
"Personal instructions take the highest priority. Repository instructions come next, and then
organization instructions are prioritized last", and "all sets of relevant instructions are
provided to Copilot".

For agent-config portability this matters: a repo that already keeps an `AGENTS.md` (or a root
`CLAUDE.md`) for other agents no longer needs a separate Copilot file — see
[multi-agent-onboarding-outlook.md](../../sdlc-lcm/multi-agent-onboarding-outlook.md).

- **Office files (2026-12-09, public preview).** The app can create Word, Excel and PowerPoint files, or
  open one from OneDrive or SharePoint, in a canvas beside the conversation, with real-time
  collaboration. It uses the user's Microsoft account and Microsoft 365 permissions; new files are saved
  in OneDrive, and asking Copilot to create or change files directly needs a Microsoft 365 Copilot
  licence. It is on by default for Copilot for Individuals and off by default for Business and
  Enterprise while in preview ([changelog][cl-office]; read 2026-12-14).

## Automatic code review

- **Setup:** a branch-ruleset rule, "Automatically request Copilot code review", with "Review new
  pushes" and "Review draft pull requests" options ([configure code review][cr-config]).
- **Billing:** for automatic reviews, "AI credits consumption is attributed to the pull request
  author", and reviews also consume GitHub Actions minutes; a manually requested review is
  attributed to the person who requested it. By default, with no administrator billing choice,
  eligible reviews for licensed members bill to the organization that owns the repository;
  selecting "Member" in settings bills members' entitlements instead (checked 2026-11-26) ([code review concepts][cr-concepts]).
- **External licences:** the page (checked 2026-11-26) says owners and admins "can optionally block"
  reviews requested with an external license, without stating a default (a "by default" allowance and a setting named "Only allow Copilot code review to
  be triggered by authorized users" are unverified). An external license is one not provided by the organization that owns the repository; "Automatic reviews
  configured by repository or organization rulesets still run" ([code review concepts][cr-concepts]).

- **Severity filter (2026-12-09, GA on github.com).** A repository setting (Settings, Copilot, Code
  review; needs repository admin) chooses "Show all comments" (the default), "Show medium and high"
  or "Show high only"; available wherever Copilot code review is, including Copilot Pro, Pro+, Max,
  Business and Enterprise ([changelog][cl-severity]; read 2026-12-14).
- **Dependency scans (2026-12-03, public preview).** Copilot can flag, in the pull request that adds
  or updates a package, advisories from the GitHub Advisory Database (low severity not reported) and
  licences outside a built-in allowed set. Both scans are off by default, add to the AI credits a
  review uses, and the licence scan does not use the enterprise's own licence policy
  ([changelog][cl-depscan]; read 2026-12-14).

Other review products are compared in
[code-review-products-landscape.md](../infrastructure/code-review-products-landscape.md).

## Responsible use: stated limits and mitigations

Per [responsible use of agents][responsible]:

- "Copilot cannot push directly to your default branch (for example, `main`)" (unverified: not found on the responsible-use page, checked 2026-11-26, which says the agent can only push to a single branch, the PR branch or a new `copilot/` branch) — work lands in a
  pull request.
- "By default, the cloud agent has a firewall enabled to prevent exfiltration of code or other
  sensitive data."
- For code review, suggested code "may appear to be valid but may not actually be semantically or
  syntactically correct", so a human still reviews suggestions before accepting them.

Per [risks and mitigations][copilot-risks] (read 2026-12-27):

- Commits are authored by Copilot with the developer who assigned the issue or requested the change as co-author, and they are signed, so GitHub shows them as "Verified".
- The agent "cannot mark its pull requests as 'Ready for review' and cannot approve or merge a pull request" (inner quotes changed from the source's double quotes). The person who asked it to open a pull request can't approve that pull request either.
- A pull request it opens under its own app identity needs one more approval where approvals are required. This always applies under branch protection rules; in rulesets it is in public preview and on by default, and administrators can turn it off ([GitHub platform doc](../../sdlc-lcm/github-platform-capabilities-analysis.md#rules-and-enforcement)). A personal automation's actions are attributed to the person who created it, who can't approve its pull requests.

## GitHub certifications

Two GitHub-branded credentials on Microsoft Learn's certification catalog cover the skills this
doc's surfaces exercise — fetched first-party on 2026-11-12, including a check of Microsoft
Learn's catalog API (`/api/catalog/?type=certifications`) to confirm GH-600 actually exists as a
distinct, current credential rather than relying on a secondary source:

- **GH-300 — GitHub Copilot**: "evaluates your skill in using the AI-driven code completion tool
  in various programming languages, certifying your capability to optimize software development
  workflows efficiently" [gh-300-cert] (Intermediate level; page last updated 2026-08-07). Assessed
  skills include "Use GitHub Copilot responsibly", Copilot features across plans, "Understand
  GitHub Copilot data and architecture", prompt engineering, and "Configure privacy, content
  exclusions, and safeguards" [gh-300-cert]. The page flags an ongoing transition: "GitHub is
  transitioning to Microsoft's recertification process... all GitHub certifications that expire
  before the new recertification process is available will be extended by 6 months" [gh-300-cert].
- **GH-600 — GitHub Certified: Agentic AI Developer**: present on Microsoft Learn's certification
  catalog as of 2026-11-12, with its own credential page — this is the agentic-development
  credential named on Microsoft's certification poster, independently confirmed first-party here
  rather than taken on the poster's word. It "demonstrate[s] deep expertise in deploying,
  operating, integrating, and governing AI agents in production SDLC workflows, ensuring
  reliability, safety, and speed with GitHub as the control plane" [gh-600-cert] (Intermediate
  level), assessed across six domains: preparing agent architecture and SDLC processes;
  implementing tool use and environment interaction; managing memory, state, and execution;
  evaluation, error analysis, and tuning; orchestrating multi-agent coordination; and implementing
  guardrails and accountability [gh-600-cert]. Neither the catalog listing nor the credential page
  carries a "(beta)" marker for GH-600 — a real contrast with two other 2026 GitHub/agentic
  credentials that the same catalog listing marks explicitly, verbatim, as beta: "GitHub Certified:
  Agentic AI Business Professional (beta)" and "Microsoft Certified: Agentic DevOps Engineer Expert
  (beta)" [learn-catalog-api] (catalog read 2026-11-12; by 2026-12-29 the AZ-401 exam page title no longer
  carried "(beta)", see the [Microsoft 365 Copilot doc](microsoft-365-copilot-analysis.md)).

Neither certification maps one-to-one onto this doc's own scope (automations, MCP configuration,
code review): GH-300 tests general Copilot usage, GH-600 tests agent-development practice across
the SDLC. Both are listed here because this doc's cloud-agent and code-review surfaces exercise the
skills either one assesses.

## Watch-outs

- **Agent-aimed text in the sources.** GitHub's docs pages, a sample cloud-agent onboarding prompt
  and the MCP server's tool descriptions all contain text addressed to AI agents. It was read as
  data; nothing in it was acted on.
- **Automations run without a person.** A scheduled or event-triggered agent acting on issue or PR
  text is exposed to whatever that text says; combine automations with the read-only and secret
  scoping above.
- **Docs vs changelog drift.** The comment trigger may show the docs page lagging the changelog (unverified: the current page, checked 2026-11-26, describes repository-event triggers generically).

## Sources

| Source | Content |
|---|---|
| [Copilot on GitHub][surfaces] | The four surfaces |
| [Create automations][automations] | Triggers, schedules, plans, public-repo exclusion |
| [Changelog 2026-06-02 — automations][cl-automations] | Launch; private/internal repos only |
| [Changelog 2026-08-03 — comment triggers][cl-comments] | Comment-based triggers |
| [Changelog 2026-10-28 — automations][cl-auto-1028] | API and run-completion triggers, tools, credit limits |
| [Changelog 2026-10-28 — connectors][cl-connectors], [docs][connectors] | Public preview, surfaces, Actions-run gap |
| Changelog connector additions [2026-11-18][cl-conn-1118], [2026-12-03][cl-conn-1203] | Eight and 17 more services |
| Changelog 2026-10-28 — [shared automations][cl-auto-shared], [outcome learning][cl-auto-learn]; [Copilot app automations docs][app-automations] | Separate entries; the outcome-learning entry cited by title only (not read). App docs read in full 2026-12-12: local and cloud automations, credit limits for cloud only |
| [Changelog 2026-10-28 — Fusion][cl-fusion], [docs][fusion], [local models][cl-fusion-local], [2026-11-17][cl-fusion-up] | Routing, tiers, billing, surfaces |
| [Copilot app release notes][cl-app], [security extension][cl-security], [Projects docs][projects], [security alerts docs][security-alerts] | Public-preview app features |
| [Agentic Workflows GA][cl-gh-aw] | GA status, plans, engines |
| [Configure MCP servers][mcp-config] | Default servers, `COPILOT_MCP_` secrets, no OAuth, tools only, shared with code review |
| [github/github-mcp-server][gh-mcp] | Licence, release, remote endpoint, read-only mode, GHES limit |
| [Add repository instructions][repo-instructions] | Instruction files, AGENTS.md/CLAUDE.md/GEMINI.md, precedence |
| [Configure code review][cr-config] | Ruleset rule and options |
| [Code review concepts][cr-concepts] | GA status, billing attribution, external licences |
| [Responsible use of agents][responsible] | Default-branch protection, firewall, limitations |
| [Risks and mitigations][copilot-risks] | Commit authorship and signing, approval limits (read 2026-12-27) |
| `gh api repos/github/github-mcp-server`, 2026-10-24 | Stars, licence, latest release |
| [GH-300 — GitHub Copilot (certification)][gh-300-cert] | Exam scope, level, recertification-transition note |
| [GH-600 — GitHub Certified: Agentic AI Developer (certification)][gh-600-cert] | Exam scope, level, six assessed domains, no beta marker |
| [Microsoft Learn certification catalog API][learn-catalog-api] | Confirms GH-600 exists as a distinct current credential; two sibling credentials explicitly marked "(beta)" for contrast |

[surfaces]: https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/copilot-surfaces/copilot-on-github
[automations]: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/create-automations
[cl-automations]: https://github.blog/changelog/2026-06-02-schedule-and-automate-tasks-with-copilot-cloud-agent/
[cl-comments]: https://github.blog/changelog/2026-08-03-trigger-copilot-automations-with-comments/
[cl-auto-1028]: https://github.blog/changelog/2026-10-28-new-tools-triggers-and-cost-controls-for-copilot-automations/
[cl-connectors]: https://github.blog/changelog/2026-10-28-connect-your-tools-to-copilot-without-all-the-setup/
[cl-conn-1118]: https://github.blog/changelog/2026-11-18-connect-supabase-box-calendly-and-more-to-copilot/
[cl-conn-1203]: https://github.blog/changelog/2026-12-03-connect-azure-devops-trello-cypress-and-more-to-copilot/
[cl-auto-shared]: https://github.blog/changelog/2026-10-28-build-shared-workflows-for-your-team-with-copilot-automations/
[cl-auto-learn]: https://github.blog/changelog/2026-10-28-copilot-automations-now-learn-from-outcomes-and-self-improve/
[app-automations]: https://docs.github.com/en/copilot/how-tos/github-copilot-app/using-automations
[connectors]: https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-connectors
[cl-fusion]: https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion/
[cl-fusion-local]: https://github.blog/changelog/2026-10-28-github-copilot-fusion-now-supports-selection-of-local-models/
[cl-fusion-up]: https://github.blog/changelog/2026-11-17-github-copilot-fusion-updates-more-availability-benchmarks-and-models/
[fusion]: https://docs.github.com/en/copilot/concepts/models/copilot-fusion
[fusion-wb]: https://web.archive.org/web/20261224130328/https://docs.github.com/en/copilot/concepts/models/copilot-fusion
[cl-office]: https://github.blog/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/
[cl-severity]: https://github.blog/changelog/2026-12-09-filter-comments-by-severity-in-copilot-code-review-ga/
[cl-depscan]: https://github.blog/changelog/2026-12-03-copilot-code-review-dependency-scans/
[cl-app]: https://github.blog/changelog/2026-10-28-github-copilot-app-universe-releases/
[cl-security]: https://github.blog/changelog/2026-10-28-security-extension-for-the-github-copilot-app/
[projects]: https://docs.github.com/en/copilot/how-tos/github-copilot-app/working-with-projects
[security-alerts]: https://docs.github.com/en/copilot/how-tos/github-copilot-app/view-and-fix-security-alerts
[cl-gh-aw]: https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available/
[mcp-config]: https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers
[gh-mcp]: https://github.com/github/github-mcp-server
[repo-instructions]: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
[cr-config]: https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review
[cr-concepts]: https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review
[responsible]: https://docs.github.com/en/copilot/responsible-use/agents
[copilot-risks]: https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations
[gh-300-cert]: https://learn.microsoft.com/en-us/credentials/certifications/github-copilot/
[gh-600-cert]: https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-developer/
[learn-catalog-api]: https://learn.microsoft.com/api/catalog/?type=certifications
