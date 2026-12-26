---
title: CC GitHub Actions — claude-code-action & Claude GitHub App
source: https://code.claude.com/docs/en/github-actions
purpose: Evaluate Claude Code GitHub Actions for PR automation, code review, issue triage, and scheduled workflows — setup, capabilities, limitations, and cost.
created: 2026-03-12
updated: 2026-12-26
status: research
---

## What It Is

Claude Code GitHub Actions (`anthropics/claude-code-action@v1`) brings AI-powered automation to GitHub workflows. Mention `@claude` in any PR or issue, and Claude analyzes code, creates PRs, implements features, and fixes bugs — following the repo's `CLAUDE.md` standards ([source][cc-gha-docs]).

Built on the [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview). Without `--model` the action uses the Claude Code default model (the page no longer states a Sonnet default); its examples use `--model claude-opus-5-5` and `--model claude-sonnet-5` ([source][cc-gha-docs]).

The **Claude GitHub App** ([github.com/apps/claude][claude-app]) is the companion app that provides the GitHub integration layer — handling permissions, webhooks, and token management. Publisher: Anthropic (`@anthropics`); built on the publicly available Claude Agent SDK and provided as a third-party GitHub App governed by separate terms beyond GitHub's ([setup.md][gha-setup]). The full permission surface is documented in [GitHub App Permission Surface](#github-app-permission-surface) below.

## GitHub App Permission Surface

`gh api /apps/claude` (live, checked 2026-11-26) returns 15 permission scopes (10 on the 2026-05-18 read); the vendor docs table also lists 15 rows, with `vulnerability_alerts` shown as "Dependabot alerts":

| Scope | Access | Notable |
|---|---|---|
| `actions` | write | — |
| `administration` | read | — |
| `checks` | write | — |
| `contents` | write | modify any repo file |
| `discussions` | write | — |
| `issues` | write | — |
| `members` | read | — |
| `merge_queues` | read | — |
| `metadata` | read | — |
| `pull_requests` | write | — |
| `repository_creation` | write | — |
| `repository_hooks` | write | manage webhooks |
| `statuses` | read | — |
| `vulnerability_alerts` | read | — |
| `workflows` | write | modify GHA workflows themselves |

Not a vulnerability — by design for `claude-code-action`'s code-write flows. The implication for downstream design: any caller using `apps/claude` as a `GH_TOKEN` source grants all 15 scopes to the App, even if the workflow only posts comments. Per-repo permissions can be restricted at App installation time, but the App's *available* surface remains the full set.

The App identity (`claude[bot]`) is honest only because `claude-code-action` is Claude-only across every auth path (see [Auth Path Constraints](#auth-path-constraints)). Reusing the App for an arbitrary multi-LLM workflow breaks that identity guarantee.

## Setup

### Quick Setup

```bash
# Inside Claude Code terminal
/install-github-app
```

Requires repository admin. Quick setup (`/install-github-app`) works with the Claude API or a Claude subscription, on github.com repos only; Bedrock, Google Cloud's Agent Platform (Vertex) and Foundry use the manual path in the cloud-providers page ([source][cc-gha-docs]).

### Interactive Setup Flow

`/install-github-app` is an interactive wizard with three panels (observed in `claude-code` 2.1.x — UI surfaces verified against [`claude-code-action` setup.md][gha-setup] and [`examples/`][gha-examples]):

#### 1. Pre-flight warnings

Detects environment issues before proceeding. Most common: `gh` CLI not authenticated. The wizard displays a warnings panel listing the issues and lets you continue (Enter) or abort (Ctrl+C). Recovery options:

- `gh auth login` — interactive GitHub login
- Set environment variables (`GITHUB_TOKEN`)
- Bail out and follow the [manual setup guide][gha-setup]

#### 2. API key chooser

Two authentication paths, gated by repository secret name ([setup.md][gha-setup]):

| Choice | Secret name | Source |
|---|---|---|
| **Long-lived OAuth token** | `CLAUDE_CODE_OAUTH_TOKEN` | Pro, Max, Ultra, Team or Enterprise subscription via `claude setup-token` |
| **Anthropic API key** | `ANTHROPIC_API_KEY` | Console-issued, value starts `sk-ant-` |

The OAuth path lets Pro/Max subscribers run the action without a separate API key — the workflow consumes subscription quota. API key remains the path for org accounts and Bedrock/Vertex routing.

#### 3. Workflow selector

Checkbox list of workflow templates to install into `.github/workflows/`:

| Template | What it does |
|---|---|
| **@Claude Code** | Tag `@claude` in issues and PR comments to trigger interactive responses |
| **Claude Code Review** | Automated review on every new PR (no mention required); a workflow in your repo, not the [managed Code Review product](#managed-code-review-separate-from-the-action) (see also [Claude Ship](#claude-ship-code-review-claude-approvals-and-pr-steward-read-2026-12-11)) |

More templates (issue triage, CI fixes, scheduled reports) at [`claude-code-action/examples/`][gha-examples] — install manually after the wizard.

### Manual Setup

1. Install the [Claude GitHub App][claude-app] to your repository
2. Add `ANTHROPIC_API_KEY` **or** `CLAUDE_CODE_OAUTH_TOKEN` to repository secrets ([setup.md][gha-setup])
3. Copy the [example workflow](https://github.com/anthropics/claude-code-action/blob/main/examples/claude.yml) into `.github/workflows/`

Test by tagging `@claude` in an issue or PR comment ([source][cc-gha-docs]).

### Custom GitHub App (Bedrock/Vertex)

For AWS Bedrock or Google Vertex AI routing, the wizard does not apply — install your own GitHub App. The [setup.md][gha-setup] documents two approaches:

- **App manifest** (recommended) — download `create-app.html`, click "Create App", GitHub auto-configures permissions
- **Manual** — create app at `github.com/settings/apps`, generate `.pem` private key, add `APP_ID` + `APP_PRIVATE_KEY` to secrets

Required permissions (Repository): **Contents** Read & Write, **Issues** Read & Write, **Pull requests** Read & Write ([setup.md][gha-setup]).

## Capabilities

### Interactive Mode — `@claude` Mentions

Responds to `@claude` in issue comments, PR comments, and PR review comments:

```text
@claude implement this feature based on the issue description
@claude fix the TypeError in the user dashboard component
@claude how should I implement user authentication for this endpoint?
```

### Automation Mode — Prompt-Driven

Runs immediately with a configured prompt, no mention required:

```yaml
- uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
    prompt: "Review this pull request for code quality, correctness, and security."
    claude_args: "--max-turns 5"
```

### Scheduled Workflows

Cron-triggered automation for reports, audits, or maintenance:

```yaml
name: Daily Report
on:
  schedule:
    - cron: "0 9 * * *"
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: "Generate a summary of yesterday's commits and open issues"
          claude_args: "--model claude-opus-5-5 --allowedTools mcp__github__list_commits,mcp__github__list_issues"
```

([source][cc-gha-docs])

### Security Review: `/security-review` and Its GitHub Action

The Help Center (read 2026-12-11) describes two ways to run Claude's security review: the
`/security-review` command for an on-demand check in a session, and a GitHub Action that reviews each
new pull request, filters likely false positives and posts inline comments. It lists Pro, Max and
Ultra plans and pay-as-you-go Console accounts ([automated security reviews][hc-security-review]).
The Action is [anthropics/claude-code-security-review][security-review-action] (MIT; its latest commit
on `main` is dated 2026-02-11). Its README, read 2026-12-11:

- needs a `claude-api-key` input enabled for both the Claude API and Claude Code;
- defaults `claude-model` to `claude-opus-4-1-20250805`, which the [model deprecations page][deprecations] lists as
  retired on 2026-08-05; setting the model input yourself is our suggestion, not the README's;
- takes `exclude-directories` (a comma-separated list) plus `false-positive-filtering-instructions`
  and `custom-security-scan-instructions` (each a path to a text file), and outputs `findings-count` and
  `results-file`;
- states that the Action is not hardened against prompt injection and should review only trusted
  PRs, and recommends requiring approval before workflows run for external contributors.

To change the command itself, the README says to copy its `security-review.md` into the project's
`.claude/commands/` and edit it. See also
[Code Review](#managed-code-review-separate-from-the-action).

## Workflow Patterns from Community

### PR Description Generation

Pipe `git diff` to Claude for structured descriptions ([source][dev-to-pr]):

```bash
git diff main...HEAD | claude -p "Write a PR description for these changes..."
```

### Pre-PR Self-Review

Request senior-level analysis before opening a PR — focuses on correctness, security, performance, missing tests, and style violations ([source][dev-to-pr]).

### GHA Auto-Review on PR Open

Trigger review on `pull_request: [opened, synchronize]`, generate diff, run review via Claude, post results as PR comment ([source][dev-to-pr]).

### Merge Conflict Resolution

Provide Claude with both conflict sides plus context about intent, and it resolves the conflict ([source][dev-to-pr]).

### Release Notes Generation

Aggregate merged PR titles/descriptions, filter for user-facing changes, group by Features / Bug Fixes / Breaking Changes ([source][dev-to-pr]).

## Configuration Reference

### Action Parameters (v1)

| Parameter | Description | Required |
|---|---|---|
| `prompt` | Instructions for Claude (text or skill name) | No* |
| `claude_args` | CLI arguments passed through | No |
| `anthropic_api_key` | Claude API key | Yes** |
| `github_token` | GitHub token for API access | No |
| `trigger_phrase` | Custom trigger (default: `@claude`) | No |
| `use_bedrock` | Use AWS Bedrock | No |
| `use_vertex` | Use Google Cloud's Agent Platform (formerly Vertex AI) | No |
| `use_foundry` | Use Microsoft Foundry | No |
| `claude_code_oauth_token` | Subscription OAuth token | No |
| `plugins`, `plugin_marketplaces`, `settings` | Plugins to load, their marketplaces, and settings JSON | No |

\*Optional — when omitted for comments, responds to trigger phrase
\*\*Required for direct API unless `claude_code_oauth_token` or workload identity federation is used; not for Bedrock/Vertex/Foundry

([source][cc-gha-docs])

### Common `claude_args`

See [CC-cli-reference.md](../configuration/CC-cli-reference.md) for canonical flag definitions. Common flags used in GHA workflows:

```yaml
claude_args: "--max-turns 5 --model claude-sonnet-5 --mcp-config /path/to/config.json"
```

### Migration from Beta to v1

| Beta Input | v1 Input |
|---|---|
| `mode` | *(Removed — auto-detected)* |
| `direct_prompt` | `prompt` |
| `custom_instructions` | `claude_args: --append-system-prompt` |
| `max_turns` | `claude_args: --max-turns` |
| `model` | `claude_args: --model` |
| `allowed_tools` | `claude_args: --allowedTools` (unverified: not on the current upgrade section, see the action's migration guide) |
| `claude_env` | `settings` JSON format (unverified: not on the current upgrade section, see the action's migration guide) |

([source][cc-gha-docs])

## Auth Path Constraints

`anthropics/claude-code-action`'s `action.yml` defined 5 auth inputs when last read at `@main`; the vendor docs now also list workload-identity-federation inputs (`anthropic_federation_rule_id`, `anthropic_organization_id`, `anthropic_service_account_id`, `anthropic_workspace_id`), so the count is stale and the current `action.yml` was not re-read (unverified). All paths route to Claude — there is no model-shopping capability.

| Input | Auths to | Model | Env var |
|---|---|---|---|
| `anthropic_api_key` | Anthropic API | Claude | — |
| `claude_code_oauth_token` | Anthropic OAuth | Claude | — |
| `use_bedrock: true` | AWS Bedrock | Claude (served via Bedrock) | `CLAUDE_CODE_USE_BEDROCK=1` |
| `use_vertex: true` | GCP Vertex AI | Claude (served via Vertex) | `CLAUDE_CODE_USE_VERTEX=1` |
| `use_foundry: true` | Microsoft Foundry | Claude (served via Foundry) | `CLAUDE_CODE_USE_FOUNDRY=1` |

**Common misreading**: `use_bedrock: true` does *not* enable "any model from Bedrock." Bedrock, Vertex, and Foundry are billing/hosting layers; model selection is constrained to Claude variants the hyperscaler ships. Default model IDs per first-party docs:

- **Bedrock**: primary default Opus 5.5 (`us.anthropic.claude-opus-5-5`, v2.1.280+); the earlier Sonnet 4.5 ID (`us.anthropic.claude-sonnet-4-5-20250929-v1:0`) is the small/fast default ([source][cc-bedrock])
- **Vertex**: primary default Opus 5.5 (`claude-opus-5-5`); `claude-sonnet-4-5@20250929` is the small/fast default ([source][cc-vertex])
- **Foundry**: the `opus` alias resolves to Opus 4.6 by default; docs pin examples are `claude-opus-4-8`, `claude-sonnet-5`, `claude-haiku-4-5` ([source][cc-foundry])

The Mantle endpoint (Bedrock-served Claude via Anthropic-native API shape) reaches the same conclusion via a different transport — still Claude.

## Enterprise: AWS Bedrock & Google Vertex AI

Bedrock, Google Cloud's Agent Platform and Foundry use OIDC authentication (no static credentials). A custom GitHub App is optional: choose the official Claude GitHub App, a custom app (3 permissions) or `GITHUB_TOKEN` (which does not trigger CI) ([source][cc-gha-docs]).

### AWS Bedrock

- Enable Bedrock + request Claude model access
- Configure GitHub OIDC Identity Provider in AWS
- Create IAM role with the scoped invocation policy from the Bedrock IAM configuration (`bedrock:InvokeModel`, `InvokeModelWithResponseStream`, `ListInferenceProfiles`, `GetInferenceProfile` plus two `aws-marketplace` actions), trust limited to the repo
- Model ID format includes region prefix: `us.anthropic.claude-sonnet-4-6`

### Google Vertex AI

- Enable Vertex AI API (Google Cloud's Agent Platform, formerly Vertex AI) + IAM Credentials API + STS API
- Create Workload Identity Federation pool with GitHub OIDC provider
- Create service account with `Vertex AI User` role
- Project ID auto-retrieved from auth step

### Vendor-reported incident: stolen accounts pushing a CI secret stealer (2026-11)

**Vendor-reported by a security vendor, one source, not independently confirmed.** Aikido's
[wfx-loot post][aikido-wfx] (published 2026-11-12, updated 2026-11-24; read 2026-12-04) describes a campaign that began 2026-11-10 using
stolen GitHub credentials. Why it matters here: the workflow runner holds the secrets and cloud
identity a Claude workflow uses (API keys, OIDC-minted cloud access), so a write token on a repo is
enough to reach them.

- **Mechanism (concept level, per Aikido).** For each repository a stolen token could write to, the
  actor opened a probe pull request to test write access, then added a payload either to an existing
  workflow file, as an npm install hook, or as a short-lived throwaway workflow; the change was
  reverted within about a minute and the run logs deleted. The payload collects CI secrets and
  credential files, tries to escalate into cloud accounts, forges passing status checks and adds
  persistent cloud trust, then exfiltrates over HTTP. The post does not say how the credentials were
  first obtained.
- **Scale (verbatim from the post):** "4,837 compromised accounts opened probe pull requests in
  61,764 repositories"; "at least 1,835 repositories ran the payload and have had credentials
  exfiltrated". The post later says "at least 1,806 repositories", so the post is internally
  inconsistent (1,806 vs 1,835), and it says the figure "may understate impact".
- **Attribution:** Aikido names it "wfx-loot" and assesses it as distinct from the October GhostActions
  wave despite shared compromised accounts.
- **GitHub response:** the post does not mention one. None found as of 2026-12-04 in two searches
  restricted to github.blog (blog and changelog). Absence of a hit is not proof of no statement.

## Known Limitations

### PR Creation Not Fully Automatic

Claude Code Action was reported not to call GitHub's PR creation API directly, instead generating a "Create PR" link that users click ([source][gh-discussion-578]); unverified as of 2026-11-26, since the vendor docs now say quick setup lets Claude "create PRs and push changes". This is a significant gap for fully autonomous issue-to-PR workflows.

### CLAUDE.md Is the Primary Control Surface

All project-specific behavior (review criteria, coding standards, patterns) is driven by `CLAUDE.md` at repo root. There's no per-workflow instruction file — `CLAUDE.md` + `prompt` parameter is the full configuration surface ([source][cc-gha-docs]).

### Cost Considerations

**GitHub Actions costs**: Runs on GitHub-hosted runners, consuming Actions minutes ([source][cc-gha-docs]).

**API costs**: Token usage varies by task complexity and codebase size. Cost optimization tips ([source][cc-gha-docs]):

- Use specific `@claude` commands to reduce unnecessary API calls
- Configure `--max-turns` to prevent excessive iterations
- Set workflow-level timeouts to avoid runaway jobs
- Use GitHub concurrency controls to limit parallel runs

### Runner Sizing & Pricing

Standard runners (`ubuntu-latest`) are 2-core/7 GB RAM. For large repos or complex Claude tasks, **larger runners** provide up to 96 cores and proportionally more RAM/disk. Requires GitHub Team or Enterprise Cloud plan ([source][gh-larger-runners]).

| Runner | Cores | Per-min (Linux x64) | Notes |
|---|---|---|---|
| Standard | 2 | $0.006 | Included minutes on private repos |
| Larger 4-core | 4 | $0.012 | Per-minute; included-value eligibility unverified |
| Larger 16-core | 16 | $0.042 | Good balance for CC agent workloads |
| Larger 64-core | 64 | $0.162 | Heavy parallel / large codebase |
| GPU (4-core; T4 unverified) | 4 | $0.052 | ML workloads only |
| arm64 2-core | 2 | $0.005 | Cheapest option |

([source][gh-runner-pricing])

**Key billing facts**: Minutes rounded up to nearest whole minute. Larger runners are *not* free for public repos; for Team and Enterprise Cloud accounts, eligible larger-runner usage can draw from included value (eligibility not defined on the pricing page, checked 2026-11-26). No extra cost for static IPs on larger runners ([source][gh-runner-pricing]).

**Selecting a larger runner** — use the runner label directly in `runs-on` ([source][gh-larger-runner-jobs]):

```yaml
jobs:
  claude:
    runs-on: ubuntu-24.04-16core  # larger runner label
    steps:
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
```

Or target a runner group:

```yaml
runs-on:
  group: my-runner-group
  labels: ubuntu-24.04-16core
```

**CC-specific guidance**: Claude Code is primarily I/O-bound (API calls to Anthropic), not CPU-bound. Standard 2-core runners are sufficient for most `@claude` workflows. Consider larger runners only when: (1) the repo checkout + dependency install is slow, (2) Claude invokes heavy build/test commands via Bash, or (3) you need static IPs for network-restricted environments.

## Managed Code Review (separate from the action)

Anthropic also runs **Code Review** as a hosted service, which is a different product from the
workflow templates above: no workflow file or API key lives in your repository, and Anthropic's
infrastructure runs the review. It does need the Claude GitHub App with read and write access to
contents, issues and pull requests. Review depth levels are compared in the
[official plugins landscape](../plugins-ecosystem/CC-official-plugins-landscape.md). The Help Center describes it as available on Team and Enterprise plans,
not for organizations with zero data retention (ZDR), and billed through usage credits separately from
the plan's included usage ([setup article][hc-code-review], read 2026-11-29).

| Aspect | Documented behavior (read 2026-11-29) |
|---|---|
| Setup | An Owner or Primary Owner enables it under Organization settings > Claude Code (the vendor's docs of 2026-12-11 name the page Organization settings > Claude Ship, see [Claude Ship](#claude-ship-code-review-claude-approvals-and-pr-steward-read-2026-12-11), and name only an Owner of the Claude organization), installs the Claude GitHub App (read and write on contents, issues and pull requests; the 2026-12-11 setup page says only that the set is broader than a review uses) and picks repositories |
| Triggers | Per repository: once after PR creation, after every push, or manual (`@claude review` as a top-level PR comment at its start, by a user with owner, member or collaborator access, on an open non-draft PR). The first manual comment also opts that PR into later push-triggered reviews (changed: the vendor's docs read 2026-12-11 say a July 2026 update stopped this, and `@claude review always` now subscribes a PR; comment commands also run on drafts and need write, maintain or admin permission on the repository) |
| How it reviews | Several agents analyze the diff in parallel, a verification step filters false positives, findings are deduplicated and ranked, then posted as inline comments |
| Severities | Normal (fix before merge), Nit, Pre-existing (bug not introduced by the PR). The docs read 2026-12-11 label the first one Important |
| Stated cost and time | "20 minutes on average"; "averages $15–25", scaling with PR size and complexity; every-push triggers multiply the cost per push. The costs page read 2026-12-11 states no flat per-review price and no dollar average (cost scales with review level, change size and push count). The [product page][cr-product] read 2026-12-24 gives a different time, "Most reviews finish in 6 to 10 minutes"; the docs page behind the 20-minute figure was not re-read, so both stay dated |
| Guidance files | `CLAUDE.md` files (new violations flagged as nits) and a `REVIEW.md` at the repository root for review-only rules; both are additive to the default correctness checks |
| Controls | A monthly spend cap for the Code Review service under Organization settings > Usage; an analytics dashboard (PRs reviewed, weekly cost, auto-resolved comments); not grantable through a custom role |
| Authority | Reviews don't approve or block a PR |

Evidence level: documented by the vendor; the cost and duration figures are the vendor's averages, not
measured here. Choosing between the two: the action is code you version and tune (prompts, models,
`--max-turns`); the managed product trades that control for no workflow maintenance and per-review
billing. The local `/code-review` plugin is in [CC-official-plugins-landscape.md][official-code-review].

### Claude Ship: Code Review, Claude Approvals and PR Steward (read 2026-12-11)

The vendor groups the managed Code Review with two newer GitHub pull-request agents under the name
Claude Ship ([overview][cs-ship], read 2026-12-11). All three run through Claude GitHub Apps rather than in your own
workflow runners, unlike the action above (PR Steward can also run in a self-hosted environment, see
[PR Steward](#pr-steward)), and all three are documented, not tested here. The [product page][ship-product] (read 2026-12-24) calls Claude Ship as a whole beta ("Claude Ship is available in beta to Claude Team and Enterprise plans"), while the docs page says Code Review is generally available; on the product page only PR Steward and Approvals carry a Beta label.

| Agent | What it does on a pull request | Status (read 2026-12-11) | Turned on by |
|---|---|---|---|
| Code Review | Reads the change with surrounding code, posts inline findings ranked by severity | Generally available | An Owner, under Organization settings > Claude Ship |
| PR Steward | Pushes commits for failing checks, merge conflicts and review feedback | Public beta | An Owner, per organization and then per repository |
| Claude Approvals | A check that reports who still has to approve, following a policy file in the repository | Public beta | Merging a policy file into the default branch (an Owner can block this organization-wide) |

- **Plans:** Team and Enterprise only. None of the agents is available with Zero Data Retention, the HIPAA
  configuration or customer-managed encryption keys; Approvals has further limits for FERPA and Access
  Transparency settings ([overview][cs-ship], [Approvals][cs-approvals]).
- **Billing:** each agent bills tokens through the organization's usage credits, separately from plan usage,
  and keeps billing if usage credits are turned off in the settings ([overview][cs-ship]). The vendor
  documents spend limits per service under Organization settings > Usage; PR Steward has none until one
  is set ([PR Steward setup][cs-steward-setup]).
- **Existing Code Review users:** once a policy file is on the default branch, automatic reviews normally
  stop on pull requests unless a matching rule names the `claude/code_review` classifier
  ([overview][cs-ship]).
- **Observation, not verification:** the vendor warns that the agents may miss bugs and vulnerabilities
  ([overview][cs-ship]).

### Claude Approvals

Approvals adds a check named Claude Approvals to evaluated pull requests and posts a comment with its
reasons. Where a policy allows it, Claude can post an approving review: as `claude[bot]` in github.com
repositories, or as `claude-approvals[bot]` on pull requests that `claude[bot]` opened, which needs a second
GitHub App ([Approvals][cs-approvals], [pull requests][cs-appr-pr]). Installing needs the Claude GitHub App
linked to the Claude organization, repository admin to require the check, and usage credits
([setup][cs-appr-setup]).

**Policy file.** `.claude/approvals.yml` (or `.yaml`) at the repository root, read from the default branch
only. A change to the file in an open pull request is checked for errors but none of its rules apply
until it merges ([policy reference][cs-appr-policy]). Key fields: `version`, `mode` (`observe` or
`enforce`, enforce being the default), and a `rules` list; each rule has `purpose`, `paths`, and a
`verdict` holding `claude` (`approves`, `comments` or `blocks`) and `seats` (people required, 0 to 16).
Optional keys include `if`, `override`, `advisory`, `reuse`, `findings` and `nested`. The strictest verdict
across matching rules wins. A minimal policy, in our own words:

```yaml
version: 1
mode: observe          # report only; delete the line to enforce
rules:
  - purpose: "Every change needs two people; Claude only comments"
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]   # keeps automatic Code Reviews running
```

**Branch protection and rulesets.** The check blocks a merge only where it is made a required check in
GitHub, and not in observe mode, where it ends neutral and GitHub counts that as passing
([setup][cs-appr-setup], [pull requests][cs-appr-pr]). The vendor advises setting the required check's source
to the Claude app, because allowing any source lets another app report a check with the same name
([setup][cs-appr-setup]). Files that no rule covers can also pass as neutral. GitHub can count Claude's
approving review toward its own required-approvals rule, so the vendor suggests requiring no more than
one approval in GitHub and expressing the rest as `seats` ([GitHub rules][cs-appr-gh]).

**Custom classifiers.** `claude/code_review` (answers `pass` or `fail`) and `claude/diff` (`trivial`,
`same_intent`, `different`) ship with Approvals. A custom classifier is a folder
`.claude/classifiers/<name>/def.yml` holding a model, a prompt and typed outputs, referenced as
`repo/<name>`; its run is a Claude Code cloud session with read-only GitHub access, billed per run, with a
default cap of 10 US dollars and 600 seconds per run (documented maxima: 10 dollars, 3,600 seconds)
([classifiers][cs-appr-class]).

**Governance angle: what a policy edit can let merge without review (documented).** The vendor lists these
paths to a merge with no human review: the check left optional, or the policy in observe mode; `seats: 0`,
or `seats: 1` which the author can fill; a `from` list that admits bots or machine users; `claude: approves`
rules; a `reuse` key that keeps approvals after a push; uncovered files; open pull requests still holding
a neutral observe-mode check after enforcement starts; GitHub auto-merge or a merge queue (the queue's own
commits are stamped as passed, not evaluated); and classifier answers that a pull request's text can steer
([GitHub rules][cs-appr-gh], [Approvals][cs-approvals]). Policy files, `.claude/classifiers/`, `REVIEW.md`
and `CODEOWNERS` are built-in protected files that normally need one person with write access, but that
person can be the author. Anyone who can merge to the default branch can change the policy, and anyone who
can push to the organization's `claude-config` repository can set organization rules or bypass repository
rules with `nested: bypass` ([GitHub rules][cs-appr-gh], [policy reference][cs-appr-policy]). The vendor's
countermeasure is an unconditional rule requiring one person who is not an author, with `nested: inherit`.
Billing is also policy-driven: naming `claude/code_review` or a custom classifier starts billed runs, in
observe mode too ([setup][cs-appr-setup]).

### PR Steward

**What it does.** It works on pull requests in a cloud session and pushes commits to fix failing checks
(when the cause is in code the pull request touches), merge conflicts, a person's small review requests and
Code Review's Important findings. It replies without pushing on large or design-level requests. It skips
drafts (unless configured), forks, and pull requests opened by bots or by people without write access
([PR Steward][cs-steward]). It marks pull requests with labels `claude-pr-steward-watching` and
`claude-pr-steward-is-working`, and commits as `Claude <noreply@anthropic.com>`
([pull requests][cs-steward-pr]). Per-repository start modes are Off, On, On (including drafts) and Manual
(`@claude steward`); up to 256 repositories ([setup][cs-steward-setup]). Repository instructions come from
`.claude/skills/steward/SKILL.md` on the default branch ([pull requests][cs-steward-pr]).

**Identity and reach.** On github.com it acts as the Claude GitHub App (as an organization-created app on
GitHub Enterprise Server). A session starts with the pull request's own repository, which it reads and
writes, and can fetch public repositories. App permissions are read and write on contents, pull requests
and issues, plus read on checks and statuses and write on Actions where granted; where granted, write on
workflows lets it push workflow-file changes. The app token stays outside the session sandbox and requests
go through Anthropic's service ([security][cs-steward-sec]).

**Approval and merge limits.** The vendor says Steward is designed not to approve or merge. In an
Anthropic-hosted environment the service refuses approving, changing branch protection, rulesets or
statuses, writing check runs, deleting branches and pushing tags. It leaves merging, auto-merge,
force-pushing, pushing to other branches and dismissing reviews to GitHub's branch rules, guarded only by
permission rules plus a model-judged auto-mode check that the vendor says a differently written command
can pass. The vendor's advice is to require reviews in rulesets and keep the Claude app off the bypass
list. In a self-hosted environment these limits are not described, and a session can use any GitHub
credential it can read ([security][cs-steward-sec], [setup][cs-steward-setup]).

**Caps.** A monthly organization limit, set in usage settings, and a per-repository spend cap (a US-dollar
figure the owner sets; spend can pass it before stopping) ([setup][cs-steward-setup]).

### /ship and /steward in a CLI session

Both are commands in Claude Code, run from a terminal in a local clone. `/ship` can commit uncommitted
changes, push, open a pull request and run a local `/code-review`; `/steward` skips those steps and starts a
watch on an open pull request of your own. A watch runs in your session for up to seven days: it pushes
fixes, merges the base branch, re-runs failed checks and answers review comments, using your `gh` and `git`
sign-ins, so its actions appear under your name. Claude Code blocks merging, approving, auto-merge and
force-push commands while Claude acts unprompted, but the vendor warns the watch can still merge where your
branch rules let you merge alone. Requirements include Claude Code v2.1.330 or later (the documented
minimum), GitHub CLI 2.63 or later and git 2.38 or later. Usage counts against your own plan.
Organizations can switch both off through `skillOverrides` or an environment variable in managed settings
([command page][cs-ship-cmd]). Relationship to the hosted agents: the vendor calls `/steward` separate from
PR Steward, and a pull request carrying a PR Steward label ends a local watch ([command page][cs-ship-cmd]).
Both read the same `.claude/skills/steward/SKILL.md` ([pull requests][cs-steward-pr]).

### Auto-fix: a cloud session that watches one pull request

Documented on the [cloud sessions page][cs-autofix] (read 2026-12-18). It needs the Claude GitHub App on the repository; installing the app enables the feature there.

- **Turning it on:** the **Auto-fix** toggle of a pull request made in a cloud session, `/autofix-pr` on the pull request's branch (needs
  `gh`; starts a cloud session and takes an optional instruction such as "only fix lint errors"), the mobile app, or a pull
  request URL pasted into a session.
- **What it does:** on a failed check or a review comment Claude pushes the fix when it is clear and asks when a comment is
  ambiguous or touches the architecture. GitHub sends no event when the base branch moves and causes a conflict, so ask for a rebase.
- **Watch out:** replies appear under your own username, marked as from Claude Code, and can set off automation that listens
  for comments, such as Atlantis or Terraform Cloud. The page suggests leaving auto-fix off where a comment can deploy.
- **With PR Steward:** the toggle is unavailable in a repository where PR Steward works on your pull requests.

### Code Review: where the newer pages differ from the table above

Read 2026-12-11 on [setup][cs-cr-setup], [costs][cs-cr-costs], [customization][cs-cr-custom] and
[pull requests][cs-cr-pr]; the table above is from 2026-11-29 sources, and its Setup and Triggers rows carry
the settings-page and comment-command changes.

- **Review levels:** Quick, Standard (default) and Deep, set per organization or repository.
- **Triggers:** a newly added repository starts at after-every-push, the costliest option, and automatic
  reviews skip drafts and forks. The comment-command changes are in the Triggers row above.
- **Severities:** Important, Nit and Pre-existing.
- **Cost:** no flat per-review price is stated; cost scales with level, change size and number of pushes,
  and a monthly spend limit for the Claude Code Review service is set under Usage. None exists until one is
  set, except that, where Code Review was not already on, a Claude Approvals policy's first billed review
  sets one ([Approvals setup][cs-appr-setup]).
- **`REVIEW.md`** (extends the Guidance files row above): read from the base or default branch, never from the pull request's own changes. With an
  unprotected default branch only the root file is read; the files it includes and subdirectory files need
  a protected default branch (or a ruleset-protected base branch). It can include up to eight files and has
  a 150,000-byte total limit. Review result is also readable by script from the check run.

### Code Review: availability, check-run states and GitHub Enterprise Server

Read 2026-12-11 on the [overview][cs-cr], [troubleshooting][cs-cr-trouble] and the
[GitHub Enterprise Server page][cs-ghes]. The local `/code-review` command is covered in
[the plugins landscape][official-code-review], not here.

- **Where it runs:** on Anthropic infrastructure, never in a self-hosted environment, with read-only
  repository access (it does not build or run code). It needs a Claude organization on a Team or Enterprise
  plan even when inference goes through Bedrock, Agent Platform or Foundry. Code hosts are GitHub, including
  GitHub Enterprise Server and GitHub Enterprise Cloud with data residency (`ghe.com`).
- **Not available with:** the exclusions in the Plans bullet above; this page adds that customer-managed
  encryption keys are not yet available and that Code Review is not covered by the Business Associate
  Agreement.
- **Output:** inline comments, a summary and a check run named Claude Code Review. By itself it neither
  approves nor blocks.
- **Check-run states** ([troubleshooting][cs-cr-trouble]): the title tells queued, in progress, no issues
  found, skipped (no new changes), not repeated (earlier findings still open), failed, timed out, not run (no
  policy rule uses it) or declined. A skipped review from budget shows a "Code review skipped" notice with
  three causes: the monthly cap, no extra usage available, or a balance too low to start. `@claude review`
  retriggers (it also works on drafts and fork pull requests), as does Re-run on a pull request not from a
  fork. If no check run appears, look under Organization settings > Claude Ship; an unlisted repository
  needs the GitHub App installed.
- **Setup deltas** ([setup][cs-cr-setup]): "Show tips on pull requests" comments are on by default, and
  covering a whole GitHub organization requires a monthly spend limit and github.com.

#### GitHub Enterprise Server

The page says support is available for Team and Enterprise plans and gives no server version numbers.

- **Supported:** cloud sessions, Code Review, Claude Security (the managed product at claude.ai/security, public beta for Enterprise), teleport, plugin
  marketplaces and GitHub Actions (manual setup, since `/install-github-app` is github.com only).
  **Not supported:** contribution metrics and the GitHub Model Context Protocol (MCP) server.
- **Admin setup:** under Organization settings > Git providers, by a guided GitHub App manifest or manually
  with a webhook URL; it takes a display name (20 characters at most), and a CA certificate and read-replica
  hostnames are optional. The App's permission table includes merge queues and the `merge_group` event;
  omit both if the server lacks them.
- **Network:** the server must be reachable from Anthropic's outbound IP addresses for hosted sessions and
  pre-session flows. The source-control connector is unavailable, so a host routable only internally cannot be
  reached by those flows (see the [self-hosted runner note][cloud-sh-gha]).
- **Marketplaces:** use a full git URL, because `owner/repo` always means github.com; `strictKnownMarketplaces`
  accepts a `hostPattern` source.

## Fit Assessment

**Adopt for `@claude` interactive use.** The mention-based workflow is low-friction — install app, add secret, copy workflow, start mentioning. Ideal for PR feedback, issue triage, and ad-hoc code questions.

**Evaluate for automated PR review.** The prompt-driven mode on `pull_request: [opened, synchronize]` enables auto-review, but the review workflow posts inline comments per finding or one summary comment (from v2.1.229; earlier only in the run log), skips drafts, closed, trivial or automated PRs and PRs already commented on, and uses the `code-review` plugin; the vendor also documents a first-party Code Review product that needs no workflow. Compare with the [Code Review plugin](../plugins-ecosystem/CC-official-plugins-landscape.md#code-review) for structured multi-agent scoring.

**Defer for fully autonomous issue-to-PR.** PR creation is manual (button click). Until the action calls the PR creation API directly, fully unattended issue→branch→PR pipelines require wrapper scripts.

**Monitor scheduled workflows.** Cron-triggered prompts (daily reports, audits) are powerful but cost-unconstrained — set `--max-turns` and workflow `timeout-minutes` aggressively.

## Issue Lifecycle Automation Landscape

The CC GHA interactive mode supports `@claude` in issue comments, but the broader issue lifecycle — duplicate detection, triage, feasibility analysis, solution suggestion — is not covered by any single solution.

### Solution Comparison

| Solution | Autonomous Issue→PR | Duplicate Detection | Auto-Triage | Feasibility / Solution Suggestion | OSS | Cost |
|---|---|---|---|---|---|---|
| [Claude Code Action][cc-action-repo] | Yes (`@claude` mention) | Via prompt | Via prompt | Via prompt | MIT | Pay-per-token |
| [GitHub Copilot Coding Agent][copilot-agent] | Yes (assign issue) | No | No | Plans before coding | No | Copilot plan: $0 for verified students, $10-100/mo, or $19-39/seat/mo; AI credits (read 2026-12-26)¹ |
| [OpenAI Codex Action][codex-action] | Yes (event triggers) | No | Via triggers | Yes | Yes | Pay-per-token |
| [Sweep AI][sweep-repo] | Yes (label-triggered) | Basic | Label-based | Plans changes | Yes | Free-$480/mo |
| [SWE-agent][swe-agent-repo] | Yes (wrappable) | No | No | Diagnoses + patches | MIT | Free (BYOK) |
| [CodeRabbit][coderabbit] | No (PR review only) | No | No | Inline suggestions | Partial | Free-$24/dev/mo |
| [Greptile][greptile] | No (PR review only) | No | No | Codebase-aware review | No | $30/dev/mo |
| [Devin][devin] | Yes (full autonomous) | No | Basic | Full agent | No | $20/mo + ACUs |
| [AI Issue Resolver][axiotree] | Yes (label-triggered) | No | Label-triggered | Generates PRs | MIT | Free (BYOK) |

¹ GitHub's [plans docs][copilot-plans] contradict themselves on Copilot Free: a note says Copilot in the cloud is available on all plans including Free, while the same page's table and the [pricing page][copilot-pricing] show Free as not included and Student (free for verified students) as included. Paid individual plans run from Pro ($10/month) to Max ($100/month); Business and Enterprise are $19 and $39 per seat per month.

**CLI vs cloud-agent surfaces.** The *GitHub Copilot Coding Agent* and *Devin* rows above are the autonomous **cloud** products (assign work, it opens a PR). They are distinct from the same brands' interactive **terminal/IDE** agents — [GitHub Copilot CLI][copilot-cli] (same agentic harness, run locally), VS Code Copilot Chat, and Devin CLI — which are tracked in the [non-CC coding-agent landscape](../../non-cc/README.md#coding-agents--ides), not as CI-native issue→PR automations.

### Gap Analysis

Four capabilities most solutions miss when applied to issue lifecycle:

1. **Fuzzy duplicate detection** — search existing open+closed issues, score similarity, flag duplicates before human review
2. **Automated triage with scoring** — urgency/relevance scoring against repo scope (README, CLAUDE.md), not just label assignment
3. **Feasibility analysis** — scan codebase for affected files, estimate implementation complexity, flag architectural concerns
4. **Implementation suggestion** — propose approach with specific file references, not just "fix the bug"

No solution in the landscape provides all four as a single GHA-native action. Claude Code Action comes closest via prompt engineering on `issues: [opened]` triggers, but requires per-repo prompt tuning and has no built-in duplicate detection.

### qte77/gha-issue-triage

A Python composite GHA addressing all four gaps lives at [qte77/gha-issue-triage][gha-issue-triage]. Uses `gh` CLI for GitHub API access, `difflib.SequenceMatcher` for fuzzy matching, and an OpenAI-compatible endpoint or the Anthropic API for LLM analysis (read 2026-12-23). Its default model ID still points at GitHub Models, which GitHub retired on 2026-07-30: the playground, catalog, inference API and bring-your-own-key were switched off for all customers, with Microsoft Foundry and Copilot named as the alternatives ([changelog][gh-models-retired]). Follows the [gha-biorxiv-stats-action][gha-biorxiv] pattern (composite action, `uv`, pytest TDD).

## Cross-References

- CLI flag definitions (`--max-turns`, `--model`, `--mcp-config`, `--allowedTools`, `--append-system-prompt`) — [CC-cli-reference.md](../configuration/CC-cli-reference.md)
- Version pinning and self-hosted runners for GHA — [CC-version-pinning-resilience.md](CC-version-pinning-resilience.md#github-actions)
- Official plugins (Code Review, Security Guidance) — [CC-official-plugins-landscape.md](../plugins-ecosystem/CC-official-plugins-landscape.md)
- Bash tool behavior inside GHA — [CC-bash-mode-analysis.md](../configuration/CC-bash-mode-analysis.md)
- Cloud sessions as alternative execution — [CC-cloud-sessions-analysis.md](CC-cloud-sessions-analysis.md)
- Authentication and API key setup — [CC-web-auth-setup-analysis.md](CC-web-auth-setup-analysis.md)

## References

- [claude-code-action `action.yml`](https://github.com/anthropics/claude-code-action/blob/main/action.yml)
- [Claude Ship overview][cs-ship], [Claude Approvals][cs-approvals] with its [setup][cs-appr-setup], [policy file][cs-appr-policy], [classifiers][cs-appr-class], [GitHub rules][cs-appr-gh] and [pull-request pages][cs-appr-pr] — vendor docs, read 2026-12-11
- [PR Steward][cs-steward] with its [setup][cs-steward-setup], [security][cs-steward-sec] and [pull-request pages][cs-steward-pr], and the [`/ship` and `/steward` commands][cs-ship-cmd] — vendor docs, read 2026-12-11
- Code Review [setup][cs-cr-setup], [costs][cs-cr-costs], [customization][cs-cr-custom] and [pull-request][cs-cr-pr] pages — vendor docs, read 2026-12-11
- Code Review [overview][cs-cr], [troubleshooting][cs-cr-trouble] and [GitHub Enterprise Server][cs-ghes] pages — vendor docs, read 2026-12-11
- [Aikido wfx-loot post][aikido-wfx] — vendor-reported credential-theft campaign (2026-11-12, updated 2026-11-24)

[cs-ship]: https://code.claude.com/docs/en/claude-ship
[cr-product]: https://claude.com/product/code-review
[ship-product]: https://claude.com/product/claude-ship
[cs-approvals]: https://code.claude.com/docs/en/approvals
[cs-appr-setup]: https://code.claude.com/docs/en/approvals-setup
[cs-appr-policy]: https://code.claude.com/docs/en/approvals-policy
[cs-appr-class]: https://code.claude.com/docs/en/approvals-classifiers
[cs-appr-gh]: https://code.claude.com/docs/en/approvals-github-rules
[cs-appr-pr]: https://code.claude.com/docs/en/approvals-pull-requests
[cs-steward]: https://code.claude.com/docs/en/pr-steward
[cs-steward-setup]: https://code.claude.com/docs/en/pr-steward-setup
[cs-steward-sec]: https://code.claude.com/docs/en/pr-steward-security
[cs-steward-pr]: https://code.claude.com/docs/en/pr-steward-pull-requests
[cs-ship-cmd]: https://code.claude.com/docs/en/ship-command
[cs-autofix]: https://code.claude.com/docs/en/claude-code-on-the-web#auto-fix-pull-requests
[cs-cr]: https://code.claude.com/docs/en/code-review
[cs-cr-trouble]: https://code.claude.com/docs/en/code-review-troubleshooting
[cs-ghes]: https://code.claude.com/docs/en/github-enterprise-server
[cloud-sh-gha]: CC-cloud-sessions-analysis.md#self-hosted-environments-setup-and-runner-reference
[cs-cr-setup]: https://code.claude.com/docs/en/code-review-setup
[cs-cr-costs]: https://code.claude.com/docs/en/code-review-costs
[cs-cr-custom]: https://code.claude.com/docs/en/code-review-customize
[cs-cr-pr]: https://code.claude.com/docs/en/code-review-pull-requests
[cc-gha-docs]: https://code.claude.com/docs/en/github-actions
[aikido-wfx]: https://www.aikido.dev/blog/compromised-github-accounts-push-ci-secret-stealer-to-tens-of-thousands-of-repositories
[hc-code-review]: https://support.claude.com/en/articles/14233555-set-up-code-review-for-claude-code
[official-code-review]: ../plugins-ecosystem/CC-official-plugins-landscape.md#code-review
[claude-app]: https://github.com/apps/claude
[cc-bedrock]: https://code.claude.com/docs/en/amazon-bedrock
[cc-vertex]: https://code.claude.com/docs/en/google-vertex-ai
[cc-foundry]: https://code.claude.com/docs/en/microsoft-foundry
[gh-discussion-578]: https://github.com/anthropics/claude-code-action/discussions/578
[hc-security-review]: https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code
[security-review-action]: https://github.com/anthropics/claude-code-security-review
[dev-to-pr]: https://dev.to/myougatheaxo/automate-your-entire-pr-workflow-with-claude-code-description-review-tests-1i41
[gh-larger-runners]: https://docs.github.com/en/actions/concepts/runners/larger-runners
[gh-runner-pricing]: https://docs.github.com/en/billing/reference/actions-runner-pricing
[gh-larger-runner-jobs]: https://docs.github.com/en/actions/how-tos/manage-runners/larger-runners/use-larger-runners
[cc-action-repo]: https://github.com/anthropics/claude-code-action
[gha-setup]: https://github.com/anthropics/claude-code-action/blob/main/docs/setup.md
[gha-examples]: https://github.com/anthropics/claude-code-action/blob/main/examples/
[copilot-agent]: https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent
[copilot-plans]: https://docs.github.com/en/copilot/get-started/plans
[copilot-pricing]: https://github.com/features/copilot/plans
[copilot-cli]: https://github.com/github/copilot-cli
[codex-action]: https://github.com/openai/codex-action
[sweep-repo]: https://github.com/sweepai/sweep
[swe-agent-repo]: https://github.com/SWE-agent/SWE-agent
[coderabbit]: https://www.coderabbit.ai/
[greptile]: https://www.greptile.com
[devin]: https://devin.ai
[axiotree]: https://github.com/marketplace/actions/ai-issue-resolver-ai-generated-pr-updates
[gha-issue-triage]: https://github.com/qte77/gha-issue-triage
[gh-models-retired]: https://github.blog/changelog/2026-07-30-github-models-is-now-retired/
[gha-biorxiv]: https://github.com/qte77/gha-biorxiv-stats-action
[deprecations]: https://platform.claude.com/docs/en/about-claude/model-deprecations
