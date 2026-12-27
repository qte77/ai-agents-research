---
title: GitHub Platform Capabilities (Actions, Dev Environments, Rules, Org and Enterprise)
purpose: Map of what the GitHub platform itself offers around code hosting for teams and agents, with the plan tier of each feature, from GitHub's own docs.
created: 2026-11-27
updated: 2026-12-27
status: reference
---

**Details:** descriptive map of GitHub features; plan tiers, limits and preview status are from
`docs.github.com`, read 2026-11-27, and change often. Re-check the linked page before relying on a row.

## What It Is

GitHub is the forge most agent tooling in this corpus assumes. This doc maps the platform
features around it, as neutral reference: Actions (CI/CD), dev environments, rules and
enforcement, and organization, business and enterprise controls. Each row names the plan that
unlocks it, because that gate, not the feature name, decides whether a team can use it.

It complements, and does not repeat:

- [CC-github-actions-analysis.md](../cc-native/ci-remote/CC-github-actions-analysis.md): Claude Code's own GitHub Action, setup and runner sizing.
- [github-copilot-cloud-agent-analysis.md](../non-cc/agents/github-copilot-cloud-agent-analysis.md) and [github-copilot-cli-analysis.md](../non-cc/agents/github-copilot-cli-analysis.md): Copilot products.
- [agent-code-analysis-landscape.md § 4](agent-code-analysis-landscape.md#4-ci-forge-integration-verified-first-party): code-scanning and dependency features per forge.
- [code-forge-ci-alternatives-landscape.md](code-forge-ci-alternatives-landscape.md): the forges, CI/CD systems and runner services that compete with or sit next to GitHub.

## Plans at a glance

Plans, per [GitHub's plans][plans] (read 2026-11-27):

| Plan | Notes |
|---|---|
| Free (personal, organization) | Unlimited public and private repositories; private ones with a limited feature set. $12 included monthly compute usage for eligible Actions and cloud sandbox use (read 2026-11-27) |
| Pro (personal) | Adds protected branches, code owners and required reviewers in private repositories; $18 included compute (read 2026-11-27) |
| Team (organization) | Same private-repository tools as Pro plus team reviewers; option to buy Code Security, Secret Protection and Code Quality; $18 included compute (read 2026-11-27) |
| Enterprise | Two deployments: Enterprise Cloud (hosted) and Enterprise Server (self-hosted). Adds SAML SSO, SCIM, internal repositories, GitHub Connect, deployment protection rules for private repositories (read 2026-11-27) |
| Enterprise Cloud only | $300 included compute, 99.9% monthly uptime SLA, enterprise accounts, Enterprise Managed Users, audit log streaming, IP allow list, data residency option (read 2026-11-27) |

## Actions and workflows

| Capability | What it does | Plan or visibility gate (read 2026-11-27) |
|---|---|---|
| [GitHub-hosted runners][hosted] | GitHub-managed VMs (Ubuntu, Windows, macOS); eligible 2-core and 4-core Linux jobs run in a multi-cloud pool on AWS or Azure | Free, Pro and Team use multi-cloud automatically; Enterprise Cloud opts in |
| [Larger runners][larger] | More RAM, CPU and disk, static IPs, Azure private networking, GPU, runner groups, autoscaling | Team and Enterprise Cloud organizations only |
| Custom images | Prebuilt VM images from workflow YAML | Larger runners only |
| [Self-hosted runners][selfhosted] | Machines you run; repository- or organization-level | Actions on self-hosted runners is free ([plans][plans]) |
| [Reusable workflows][reuse] | Called with `jobs.<id>.uses`; up to 10 nesting levels and 50 unique called workflows per file; token permissions can only be reduced down the chain | Private callers can use private and public workflows; public callers only public |
| [Custom actions][custom] | Docker (Linux only), JavaScript or composite actions with an `action.yml` | Sharing publicly needs a public repository |
| [Environments and deployment protection][env] | Required reviewers (up to 6), wait timer (1 to 43,200 minutes), branch and tag restrictions, environment secrets | Required reviewers, wait timers, custom rules: public repositories only on Free, Pro, Team; private needs Enterprise. Environment secrets in private repositories need Pro, Team or Enterprise |
| Custom deployment protection rules | GitHub App-backed gates (up to 6 rules per environment) | Public preview (read 2026-11-27) |
| [OIDC to clouds][oidc] | Per-job short-lived JWT, so workflows get cloud tokens without stored secrets; repository custom properties can be claims | Repositories created after 2026-07-15 use an immutable default `sub` format with owner and repository IDs |
| [Concurrency][conc] | `concurrency` groups; by default one pending run per group, newer pending runs cancel older; queuing is opt-in | No plan gate stated on the page read |
| [Merge queue][mq] | Tests each pull request against the latest base plus queued changes; workflows must also trigger on `merge_group`; cannot be combined with wildcard branch patterns | Public repositories owned by an organization, and private repositories owned by organizations on Enterprise Cloud |
| [Artifact attestations][att] | Signed build provenance (SLSA v1.0 Build Level 2 on their own), verified with `gh attestation verify`; uses Sigstore | Public repositories on Free, Pro, Team; private and internal need Enterprise Cloud |

**Terms of use (read 2026-12-23).** GitHub's additional product terms (effective 2026-08-27) say that,
"regardless of whether an Action is using self-hosted runners", Actions should not be used for cryptomining,
unauthorized access, reselling Actions as a commercial service, remote desktops, or a disproportionate burden on
GitHub's servers (a content delivery network or part of a serverless application are the examples). A sixth
limit applies only to GitHub-hosted runners: "any other activity unrelated to the production, testing,
deployment, or publication of the software project associated with the repository". The same section also
says, with no runner condition, "You may only access and use GitHub Actions to develop and test your
application(s)". So neither runner type opens Actions to work other than software development. Misuse can
lead to stopped jobs, disabled repositories or a suspended account ([terms][actions-terms]). Whether a given agent
workload counts as the repository's software work is a reading of these terms, not something the page decides.

December 2026 changelog entries (read 2026-12-14):

- **`pull_request_target` blocked by default (enforcement began 2026-12-02).** In affected public
  repositories on Free, Team and Enterprise Cloud, workflows on that event are blocked unless a GitHub
  Actions event policy explicitly allows them; private and internal repositories are not affected, and
  an existing policy still applies. The event runs in the base repository's context with access to its
  secrets, which is the risk with fork code ([changelog][cl-prt]).
- **Secret scanning on workflow logs, GA (2026-12-08).** After a run completes, its logs are scanned for
  supported provider patterns and alerts are raised (filter `location:actions-logs`). Alerts do not
  remove the secret from the log, so rotate it. Only runs completed after enabling are scanned; generic,
  custom and AI-detected patterns are excluded; private and internal repositories get at most 10 alerts per secret
  type per workflow ([changelog][cl-logs]).

## Dev environments

- **[Codespaces][cs]:** cloud dev environments in a Docker container on a VM, from 2 cores and 8 GB up to 32 cores and 128 GB (read 2026-11-27); reachable from a browser, VS Code or `gh`.
- **Billing:** two meters, compute time while active and storage while it exists; prebuild creation also uses Actions compute ([billing][csbill]). Included allowance for personal accounts: Free 120 core hours and 15 GB per month, Pro 180 hours and 20 GB; the plans page lists no included allowance for Free organizations (read 2026-11-27, [plans][plans]).
- **Org controls:** spending limits, who pays, restrict machine types, idle timeout, retention period, cap on organization-billed codespaces ([cost management][csorg]). On Team, owners can enable or disable Codespaces for private repositories ([plans][plans]).
- **[Dev containers][dcintro]:** `devcontainer.json` in `.devcontainer/` (or `.devcontainer.json`); several configurations live in subdirectories, and settings are not inherited between files. The properties are defined by the open [Development Containers specification][devcspec] (repository licence CC-BY-4.0, 5,854 stars, read 2026-11-27).
- **[Prebuilds][prebuild]:** a workflow builds the codespace up to `onCreateCommand` and `updateContentCommand` (not `postCreateCommand`) per repository, branch and config file; they cost Actions minutes and storage. Plan gating of prebuilds is not stated on the page read.

Related in this corpus: [CC-sandbox-codespaces-friction.md](../cc-native/sandboxing/CC-sandbox-codespaces-friction.md) (Claude Code sandbox inside Codespaces and dev containers).

## Rules and enforcement

Two systems coexist and layer: all applicable protections apply, and where two define the same rule the most restrictive wins ([about rulesets][rulesets]).

| Mechanism | What it gives | Plan gate (read 2026-11-27) |
|---|---|---|
| [Protected branches][protected] | One rule per branch pattern | Public repositories on Free; private too on Pro, Team, Enterprise Cloud, Enterprise Server |
| [Repository rulesets][rulesets] | Many rulesets per branch or tag; enforcement status (Active, Disabled; Evaluate is documented on the organization-ruleset pages); visible to anyone with read access | Public repositories on Free; public and private on Pro, Team, Enterprise Cloud |
| Push rulesets | Block pushes by file path, path length, extension or size across the whole fork network | Team plan, internal and private repositories |
| [Organization rulesets][orgrules] | One ruleset targets many repositories, selected by name, deployment context or custom properties; Evaluate mode feeds Rule Insights | Team or Enterprise plans: the dedicated page says so, and so does the About rulesets page, though one of its paragraphs names only the Enterprise plan (read 2026-11-27) |
| [Available rules][avail] | Restrict create, update, delete; linear history; required deployments; signed commits; required pull request (approvals, code owner review, stale-review dismissal, merge method, required reviewer teams by file pattern); required status checks (strict or loose); block force pushes; code scanning, code quality and license compliance gates; metadata rules | Per rule; see next rows |
| Preview rules | Secret scanning results must be resolved; code coverage thresholds; extra approval for pull requests Copilot opens without a person attributed, which is on by default for new and existing rulesets ([rules][avail], read 2026-12-27) | Public preview (read 2026-11-27) |
| [Code owners][owners] | `CODEOWNERS` file; admins can require code owner approval | Public repositories on Free; private on Pro, Team, Enterprise |
| [Signed commits][signed] | Rule that only verified signatures can land on a branch | Available through rulesets and branch protection |
| [Custom properties][props] | Structured repository metadata set by organization owners; usable to target rulesets and as OIDC claims | Plan gate not stated on the page read |
| Bypass | A ruleset can list roles, teams or GitHub Apps allowed past it; the organization rulesets page also covers approving bypass requests ([organization rulesets][orgrules]) | Per ruleset |

Required status checks report only if the workflow runs for the event that triggers them; with a merge queue, that includes `merge_group` ([merge queue][mq]). The standalone Actions required workflows feature was retired on 2023-10-18 in favour of rulesets ([changelog, 2023-08-02][rw-move]), and requiring workflows through repository rules became generally available on 2023-10-11 ([changelog][rw-ga]). The current available-rules page lists no workflow rule (read 2026-11-27), so whether that rule still exists in this form is unverified (see Not verified).

**Contributor trust gate (community tool, not a GitHub feature):** [mitchellh/vouch][vouch] (MIT, 5,218
stars, last push 2026-10-11; `gh api` and README read 2026-12-08) requires people to be vouched for
before they take part in the parts of a project it guards, and lets maintainers denounce someone to block
them. The list is one flat file in the repository. A Nushell CLI checks a user (`vouch check` exits 0,
1 or 2 for vouched, denounced or unknown). GitHub Actions check issue and pull request authors when an
item is opened or reopened, let bots and collaborators with write access through, and can close the rest;
the pull request check runs on `pull_request_target`. The README's reason is that AI tools "allow people
to trivially create plausible-looking but extremely low-quality contributions", so the effort of
submitting a change no longer filters anyone. Who may vouch, and what vouching unlocks, is left to each
project.

## Supply chain

GitHub's [supply chain security overview][sc] (read 2026-12-10) groups these features; the gates
are only those that page states. Artifact attestations are in the Actions table above; Dependabot alerts
and the dependency graph are also in the plan table under Org, business and enterprise features.

| Capability | What it does | Gate stated on the page |
|---|---|---|
| [Dependency graph][depgraph] | Lists a repository's upstream dependencies and its public downstream dependents; the other supply-chain features build on it; exports as an SPDX-compatible SBOM | Available for all repositories, not enabled by default |
| [Dependency review][deprev] | Shows which dependencies a pull request adds, removes or updates, with their security impact | Private repositories: the owning organization needs Team or Enterprise Cloud and a GitHub Code Security or Advanced Security licence |
| Dependabot alerts, malware alerts, security updates and version updates | Alerts flag vulnerable dependencies from the GitHub Advisory Database; malware alerts flag malicious packages; security updates raise the minimum fixing version after an alert; version updates follow a schedule set in a configuration file | Alerts are not enabled by default |
| [Package firewall][pkgfw] | Sits between endpoints (coding agents, CI/CD hosts) or internal registries and the upstream registry, and checks metadata requests and downloads against enterprise policy at install time. Controls: known-malware advisories (default on), vulnerability severity threshold (default critical only), attestation downgrades (default on), newly added install scripts (default on), minimum version age of 1 to 365 days (default 1 day) (docs, read 2026-12-12). npm only; Artifactory as a proxy is labelled experimental on the docs page, which the changelog does not mention (read 2026-12-12) | Public preview for Enterprise Cloud; free during the preview and metered at general availability, per the [changelog][pkgfw-cl] (read 2026-12-12) |
| [Reachability analysis for Dependabot alerts][reach] | Gives each analyzed open alert a verdict (Reachable, Potentially reachable, Unreachable or Reachability unavailable), with up to five sample call paths for reachable ones; also in the alerts REST API. JavaScript and TypeScript with npm, pnpm or Yarn lock files; needs GitHub-hosted runners; rescans every 24 hours while alerts are open. The docs advise against dismissing alerts on a verdict alone | Public preview for GitHub Enterprise Cloud, off by default; free during the preview, no billed Actions minutes ([changelog][reach-cl]; docs, read 2026-12-12) |
| [Immutable releases][immut] | Stops a release's assets and Git tag from changing after publication, and generates an attestation for the release | None stated |
| [Dependency submission API][depsub] | Adds dependencies that are resolved at build time to the dependency graph | None stated |

December 2026 changelog entries (read 2026-12-14):

- **Package firewall supports PyPI (2026-12-14, public preview).** Extends the firewall from npm to
  Python packages for GitHub Enterprise Cloud, including data residency, free during the preview; the
  Python package manager is pointed at the enterprise's firewall endpoint ([changelog][cl-pypi]).
- **npm ends direct publishing with bypass-2FA tokens (targeted 2027-02-28).** npm will expire granular
  access tokens that bypass 2FA and can publish directly; alternatives are trusted publishing from CI or
  a bypass-2FA token for staged publishing, where a maintainer approves each release with 2FA. The date
  is a target, not a firm commitment ([changelog][cl-npm2fa]).

The overview defines none of SLSA levels, secret scanning or code scanning; for SLSA and the wider SBOM, VEX and provenance
stack see [software-factory-landscape.md § Release evidence stack](software-factory-landscape.md#release-evidence-stack).

## AI Scan (code scanning)

Context: the October 2026 changelog entries add an agentic scanner next to CodeQL. It is a separate feature set under code scanning; an enterprise "AI Scan" policy must allow it, each organization enables each feature separately, and repository admins can opt out ([docs][aiscan], read 2026-12-12).

| Feature | What it does | Status and gate (read 2026-12-12) |
|---|---|---|
| AI Scan for repositories | Agentic scan of the default branch's latest commit within a fixed time budget, in any language, including ones CodeQL covers; skips what CodeQL already reports; findings join the code scanning alerts and do not close on their own after a fix, so a new scan is needed ([changelog][aiscan-repo]) | Public preview. Write access to code scanning starts a scan; public repositories, or private and internal ones with Code Security or Advanced Security; no Copilot licence needed; consumes Code Security AI credits |
| AI Scan for pull requests | Scans PR changes in languages and frameworks CodeQL lacks (the changelog names PHP, Shell/Bash, Terraform, Dockerfiles, JSP, Blazor); findings carry an "AI" label and may include a suggested autofix. Advisory: does not fail the check or block merges; skips fork and Dependabot PRs ([changelog][aiscan-pr]) | Generally available since 2026-10-15; same licence and AI-credit terms |
| AI Scan for AI applications in PRs | Checks pull requests for risks in AI applications and agents, starting with indirect prompt injection (docs only) | The docs page gives no status for it, and the pull request changelog entry does not mention it (read 2026-12-12) |

## Org, business and enterprise features

| Area | What it is | Gate (read 2026-11-27) |
|---|---|---|
| [Enterprise Managed Users][emu] | Accounts provisioned and authenticated from your identity provider (SAML or OIDC, SCIM); managed accounts cannot create public content or collaborate outside the enterprise | Enterprise Cloud |
| [Managed user restrictions][emurules] | Write access is limited to the enterprise's private and internal repositories plus the account's own private ones; on GitHub.com the rest is read-only, with no forking, starring or watching outside the enterprise. No gists. No Copilot Pro or Free sign-up (access comes through Copilot Business or Enterprise), and no Copilot cloud agent in repositories the managed account owns. Copilot training and data-use terms: [llm-provider-data-use-landscape.md](llm-provider-data-use-landscape.md) | Enterprise Cloud with managed users (read 2026-12-25) |
| [Data residency][residency] | Choose where code and data are stored; the enterprise sits on its own GHE.com subdomain and uses managed users. Regions: Australia, Brazil, EU (including Azure regions in Norway and Switzerland), India, Japan, US | Enterprise Cloud (read 2026-12-25) |
| [Enterprise Cloud trial][ghectrial] | 30 days, up to 50 licences and 3,000 standard runner minutes, no payment method. Excludes Codespaces, Copilot, Sponsors, paid Marketplace apps, GitHub Connect, Git LFS, larger runners, extra Actions minutes and concurrency, and Enterprise Server. Secret Protection and Code Security come with GitHub.com trials only. Without managed users, linking an Azure subscription ends the trial and starts paid use; with managed users, linking one lets the trial go past the 3,000 minutes. The paid plan's 50,000 monthly Actions minutes don't apply during the trial. A trial can hold up to three new organizations or any number of transferred ones. Transfers are not possible with managed users, or for organizations that have free or paid Marketplace apps or belong to another enterprise. An existing organization invited into the trial loses the excluded features listed here until it is removed. A separate Copilot trial is arranged with GitHub's Sales team. If the trial is cancelled or expires, transferred organizations are removed and return to their old plans; on cancellation people lose access to the trial enterprise, on expiry they keep downgraded access. An unconverted trial account is deleted 90 days after the trial ends | Free trial (read 2026-12-27) |
| [Audit log streaming][auditstream] | Streams audit and Git events to a SIEM as compressed JSON; 7-day buffer when paused; at-least-once delivery. Streaming Copilot agent session events is in public preview, for enterprises with EMU on GitHub.com or data residency | Enterprise Cloud; configured by enterprise owners |
| [Enterprise policies][policies] | One place to enforce or delegate organization-level settings; by default none are enforced | Enterprise accounts |
| [Advanced Security products][ghas] | **Secret Protection** (secret scanning, push protection, AI-detected secrets, custom patterns, delegated bypass) and **Code Security** (code scanning, CodeQL CLI, Copilot Autofix, dependency review, security campaigns, Dependabot auto-triage rules) | Purchasable on Team or Enterprise; for private repositories you must buy the product |
| Dependabot alerts, dependency graph | Included in all plans per the same page | All plans |
| [Push protection][pushprot] | Blocks a push that contains a detected secret before it reaches the repository | Part of Secret Protection for private repositories; some secret scanning runs by default on public repositories |
| [Push protection for AI-detected secrets][aipush] | A classifier that reads how a candidate is used in the surrounding code, to block secrets with no predefined format (such as passwords) in pushes, UI commits and file uploads; runs beside the pattern detectors ([changelog][aipush-cl]) | Public preview, off by default; needs Secret Protection or Advanced Security, plus AI-detected secret scanning and push protection enabled on the repository. Consumes AI credits, billed to the organization that owns the repository; post-push AI-detected alerts stay included at no extra charge (read 2026-12-12) |
| AI usage REST API | Since 2026-12-02 the enterprise, organization and user `ai_credit/usage` endpoints return six raw token counts per model (counts generally start with usage on 2026-12-01), without pricing or discounts; no permission change; admins on Business and Enterprise and anyone on individual plans ([changelog][cl-tokens]) | Read 2026-12-14 |
| [Copilot policies][copol] | Enterprise or organization policies set which Copilot features, agents and models users get; enable, disable or "let organizations decide"; apply to users on a Copilot Business or Enterprise licence; least restrictive wins across organizations of one enterprise, most restrictive across enterprises | Copilot Business or Copilot Enterprise; set by enterprise owners ([manage][copent]) |

## Issues and pull requests for agents

| Feature | What it does | Status (read 2026-12-12) |
|---|---|---|
| [Issue artifacts][artdoc] | Named content attached to an issue (Markdown, Markdown implementation plans, links, self-contained HTML) with version history, for agent plans and research. Created on github.com, with `gh issue artifact`, the REST API, the GitHub MCP server or the Copilot app; HTML previews run sandboxed and may send content out, so preview trusted HTML only ([docs][artdoc]) | Generally available 2026-12-10 per the [changelog][artcl] (Free, Team and Enterprise Cloud; Enterprise Server 3.25 and data residency announced for later). The docs page still says public preview and states no plan gate |
| [Stacked pull requests][stack] | A chain of small dependent pull requests, each reviewable alone, merged as a set; created with the `gh stack` CLI extension | Generally available 2026-10-06 on all github.com plans, per the [changelog][stackcl]; the docs index page shows no status |

## Agent surfaces

What an agent can drive without a browser:

| Surface | Notes |
|---|---|
| [REST API][rest] and [GraphQL API][gql] | Endpoints per resource; GraphQL has schema introspection and its own rate limits. Rulesets have REST endpoints ([rules API][rest-rules]); GraphQL support for rulesets was not checked |
| [`gh` CLI][ghcli] | Open source; repositories, issues, pull requests, reviews, merging; `cli/cli` is MIT (read 2026-11-27) |
| [GitHub MCP server][mcp-repo] | Official Model Context Protocol (MCP) server; MIT, 34,797 stars (read 2026-11-27). Remote server hosted by GitHub (reachable at the `api.githubcopilot.com/mcp/` endpoint per the README) with toolset configuration; GitHub Enterprise Server does not support the hosted remote server, the local one is used (README, read 2026-11-27) |
| Copilot cloud agent | See [github-copilot-cloud-agent-analysis.md](../non-cc/agents/github-copilot-cloud-agent-analysis.md) and [github-copilot-cli-analysis.md](../non-cc/agents/github-copilot-cli-analysis.md) |
| Claude Code in Actions | See [CC-github-actions-analysis.md](../cc-native/ci-remote/CC-github-actions-analysis.md) |
| Review products on top of the PR flow | [code-review-products-landscape.md](../non-cc/infrastructure/code-review-products-landscape.md) |

**Acting for a user or as the app (read 2026-12-27).** An agent that is a GitHub App either acts as itself, with an installation token, or for a user, with a user access token:

- **For a user:** the app "can only do things that both you and the app have permission to do", on repositories both can reach. GitHub shows the user together with the app's badge, and audit and security logs list the user as actor with `programmatic_access_type` set to "GitHub App user-to-server token" ([authorizing apps][gh-app-authz]).
- **Revoking:** only the person who authorized the app can revoke that authorization; organization owners can't revoke it for members, only uninstall the app ([revoking][gh-app-revoke]).
- **Token lifetimes:** a user access token expires after 8 hours by default and its refresh token after 6 months; from 2027-01-05, apps newly registered on GitHub.com support only expiring user tokens ([user access tokens][gh-app-uat]). An installation token expires after 1 hour ([installation tokens][gh-app-iat]).

So filtering the audit log on `programmatic_access_type` should separate what an agent did for a person from what the person did by hand (our inference, not tested).

**Our synthesis:** agents run under the same gates as people: required checks, rulesets, environments and OIDC trust all apply to a pull request or deployment an agent opens, which is why this doc is organised by gate.

## Not verified

- **Required workflows:** retired as a standalone feature in 2023 and moved into rulesets (see Rules and enforcement); the current available-rules page lists no workflow rule, so its present form is unverified.
- **Prebuild and custom property plan gating:** the pages read state none.
- **Prices per minute or per seat:** deliberately left out; read the pricing page.
- **Merge queue, attestations for private repositories:** gates are copied from each page's "who can use" box; not tested on an account.

## Sources

| Source | Content |
|---|---|
| [GitHub's plans][plans] | Plan tiers and included allowances |
| [GitHub-hosted runners][hosted], [larger runners][larger], [self-hosted runners][selfhosted] | Runner types and plan gating |
| [Reusable workflows][reuse], [custom actions][custom] | Reuse limits, action types |
| [Deployments and environments][env] | Protection rules and plan gating |
| [OIDC][oidc], [concurrency][conc], [merge queue][mq], [artifact attestations][att] | Actions security and flow control |
| [Terms for additional products, § Actions][actions-terms] | Prohibited uses of Actions, hosted and self-hosted (read 2026-12-23) |
| [Supply chain security][sc], [dependency graph][depgraph], [dependency review][deprev], [immutable releases][immut], [dependency submission API][depsub] | Supply chain features and their stated gates (overview read 2026-12-10) |
| [Codespaces][cs], [billing][csbill], [org cost management][csorg], [prebuilds][prebuild], [dev containers][dcintro], [spec repo][devcspec] | Dev environments |
| [About rulesets][rulesets], [available rules][avail], [organization rulesets][orgrules], [protected branches][protected], [code owners][owners], [signature verification][signed], [custom properties][props] | Rules and enforcement |
| [Enterprise Managed Users][emu], [audit log streaming][auditstream], [enterprise policies][policies], [Advanced Security][ghas], [push protection][pushprot] | Enterprise and security |
| [Managed user abilities and restrictions][emurules], [data residency][residency] | Managed accounts and regions (read 2026-12-25) |
| [Enterprise Cloud trial][ghectrial] | Trial limits (read 2026-12-27) |
| [Changelog: pull_request_target][cl-prt], [workflow-log secret scanning][cl-logs], [PyPI firewall][cl-pypi], [npm 2FA bypass][cl-npm2fa], [AI usage tokens][cl-tokens] | December 2026 entries (read 2026-12-14) |
| [Copilot policies][copol], [enterprise Copilot policies][copent] | Copilot governance |
| [AI Scan][aiscan], [repositories][aiscan-repo], [pull requests][aiscan-pr], [AI push protection][aipush], [changelog][aipush-cl] | AI Scan and AI-detected push protection (read 2026-12-12) |
| [Package firewall][pkgfw], [changelog][pkgfw-cl], [reachability analysis][reach], [changelog][reach-cl] | Supply chain previews (read 2026-12-12) |
| [Issue artifacts][artdoc], [changelog][artcl], [stacked pull requests][stack], [changelog][stackcl] | Issues and pull requests for agents (read 2026-12-12) |
| [REST][rest], [GraphQL][gql], [GitHub CLI][ghcli], [github-mcp-server][mcp-repo] | Agent surfaces |
| [Authorizing GitHub Apps][gh-app-authz], [revoking authorization][gh-app-revoke], [user access tokens][gh-app-uat], [installation tokens][gh-app-iat] | Acting for a user or as the app; token lifetimes (read 2026-12-27) |
| [mitchellh/vouch][vouch] | Community contributor trust gate: vouch list, CLI exit codes, issue and PR check actions, AI-contribution rationale (README read 2026-12-08) |
| [Required workflows move to rules][rw-move], [requiring workflows GA][rw-ga], [repository rules REST API][rest-rules] | Required workflows history; ruleset REST endpoints |

[plans]: https://docs.github.com/en/get-started/learning-about-github/githubs-plans
[hosted]: https://docs.github.com/en/actions/concepts/runners/github-hosted-runners
[larger]: https://docs.github.com/en/actions/concepts/runners/larger-runners
[selfhosted]: https://docs.github.com/en/actions/concepts/runners/self-hosted-runners
[reuse]: https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations
[custom]: https://docs.github.com/en/actions/concepts/workflows-and-actions/custom-actions
[env]: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments
[oidc]: https://docs.github.com/en/actions/concepts/security/openid-connect
[conc]: https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency
[mq]: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue
[att]: https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations
[actions-terms]: https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#actions
[sc]: https://docs.github.com/en/code-security/concepts/supply-chain-security/supply-chain-security
[depgraph]: https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-graph
[deprev]: https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review
[immut]: https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes
[depsub]: https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/use-dependency-submission-api
[cs]: https://docs.github.com/en/codespaces/about-codespaces/what-are-codespaces
[csbill]: https://docs.github.com/en/billing/concepts/product-billing/github-codespaces
[csorg]: https://docs.github.com/en/codespaces/managing-codespaces-for-your-organization/managing-the-cost-of-github-codespaces-in-your-organization
[prebuild]: https://docs.github.com/en/codespaces/prebuilding-your-codespaces/about-github-codespaces-prebuilds
[dcintro]: https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/adding-a-dev-container-configuration/introduction-to-dev-containers
[devcspec]: https://github.com/devcontainers/spec
[vouch]: https://github.com/mitchellh/vouch
[rulesets]: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
[avail]: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
[orgrules]: https://docs.github.com/en/enterprise-cloud@latest/organizations/managing-organization-settings/creating-rulesets-for-repositories-in-your-organization
[protected]: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
[owners]: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
[signed]: https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification
[props]: https://docs.github.com/en/organizations/managing-organization-settings/managing-custom-properties-for-repositories-in-your-organization
[emu]: https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/identity-and-access-management/enterprise-managed-users
[emurules]: https://docs.github.com/en/enterprise-cloud@latest/admin/managing-iam/understanding-iam-for-enterprises/abilities-and-restrictions-of-managed-user-accounts
[residency]: https://docs.github.com/en/enterprise-cloud@latest/admin/data-residency/about-github-enterprise-cloud-with-data-residency
[ghectrial]: https://docs.github.com/en/enterprise-cloud@latest/admin/overview/setting-up-a-trial-of-github-enterprise-cloud
[gh-app-authz]: https://docs.github.com/en/apps/using-github-apps/authorizing-github-apps#about-github-apps-acting-on-your-behalf
[gh-app-revoke]: https://docs.github.com/en/apps/using-github-apps/reviewing-and-revoking-authorization-of-github-apps
[gh-app-uat]: https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
[gh-app-iat]: https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app
[auditstream]: https://docs.github.com/en/enterprise-cloud@latest/admin/monitoring-activity-in-your-enterprise/reviewing-audit-logs-for-your-enterprise/streaming-the-audit-log-for-your-enterprise
[policies]: https://docs.github.com/en/enterprise-cloud@latest/admin/concepts/security-and-compliance/enterprise-policies
[ghas]: https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security
[pushprot]: https://docs.github.com/en/code-security/concepts/secret-security/push-protection
[copol]: https://docs.github.com/en/copilot/concepts/enterprise/policies
[copent]: https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies
[rest]: https://docs.github.com/en/rest/about-the-rest-api/about-the-rest-api
[gql]: https://docs.github.com/en/graphql/overview/about-the-graphql-api
[ghcli]: https://docs.github.com/en/github-cli/github-cli/about-github-cli
[mcp-repo]: https://github.com/github/github-mcp-server
[rw-move]: https://github.blog/changelog/2023-08-02-github-actions-required-workflows-will-move-to-repository-rules/
[rw-ga]: https://github.blog/changelog/2023-10-11-requiring-workflows-with-repository-rules-is-generally-available/
[rest-rules]: https://docs.github.com/en/rest/repos/rules
[aiscan]: https://docs.github.com/en/code-security/concepts/code-scanning/ai-scan
[aiscan-repo]: https://github.blog/changelog/2026-10-28-ai-scan-for-repositories-in-public-preview/
[aiscan-pr]: https://github.blog/changelog/2026-10-15-ai-scan-for-pull-requests-generally-available/
[aipush]: https://docs.github.com/code-security/how-tos/secure-your-secrets/prevent-future-leaks/enable-ai-push-protection
[aipush-cl]: https://github.blog/changelog/2026-10-28-push-protection-beyond-predefined-secret-patterns/
[cl-prt]: https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/
[cl-logs]: https://github.blog/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/
[cl-pypi]: https://github.blog/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/
[cl-npm2fa]: https://github.blog/changelog/2026-12-14-npm-ending-bypass-2fa-direct-publishing-feb-28-2027-whats-next-ga/
[cl-tokens]: https://github.blog/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/
[pkgfw]: https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/protecting-endpoints-with-package-firewall
[pkgfw-cl]: https://github.blog/changelog/2026-10-20-github-package-firewall-in-public-preview/
[reach]: https://docs.github.com/code-security/concepts/supply-chain-security/about-reachability-analysis-for-dependabot-alerts
[reach-cl]: https://github.blog/changelog/2026-10-28-prioritize-dependabot-alerts-with-reachability-analysis/
[artdoc]: https://docs.github.com/issues/tracking-your-work-with-issues/using-issues/using-artifacts-with-issues
[artcl]: https://github.blog/changelog/2026-12-10-issue-artifacts-ga/
[stack]: https://docs.github.com/en/pull-requests/how-tos/stacked-pull-requests
[stackcl]: https://github.blog/changelog/2026-10-06-stacked-pull-requests-generally-available/
