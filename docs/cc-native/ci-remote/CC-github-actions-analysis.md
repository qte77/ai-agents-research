---
title: CC GitHub Actions — claude-code-action & Claude GitHub App
source: https://code.claude.com/docs/en/github-actions
purpose: Evaluate Claude Code GitHub Actions for PR automation, code review, issue triage, and scheduled workflows — setup, capabilities, limitations, and cost.
created: 2026-03-12
updated: 2026-12-04
validated_links_on: 2026-06-22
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
| **Claude Code Review** | Automated review on every new PR (no mention required); a workflow in your repo, not the [managed Code Review product](#managed-code-review-separate-from-the-action) |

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
| Setup | An Owner or Primary Owner enables it under Organization settings > Claude Code, installs the Claude GitHub App (read and write on contents, issues and pull requests) and picks repositories |
| Triggers | Per repository: once after PR creation, after every push, or manual (`@claude review` as a top-level PR comment at its start, by a user with owner, member or collaborator access, on an open non-draft PR). The first manual comment also opts that PR into later push-triggered reviews |
| How it reviews | Several agents analyze the diff in parallel, a verification step filters false positives, findings are deduplicated and ranked, then posted as inline comments |
| Severities | Normal (fix before merge), Nit, Pre-existing (bug not introduced by the PR) |
| Stated cost and time | "20 minutes on average"; "averages $15–25", scaling with PR size and complexity; every-push triggers multiply the cost per push |
| Guidance files | `CLAUDE.md` files (new violations flagged as nits) and a `REVIEW.md` at the repository root for review-only rules; both are additive to the default correctness checks |
| Controls | A monthly spend cap for the Code Review service under Organization settings > Usage; an analytics dashboard (PRs reviewed, weekly cost, auto-resolved comments); not grantable through a custom role |
| Authority | Reviews don't approve or block a PR |

Evidence level: documented by the vendor; the cost and duration figures are the vendor's averages, not
measured here. Choosing between the two: the action is code you version and tune (prompts, models,
`--max-turns`); the managed product trades that control for no workflow maintenance and per-review
billing. The local `/code-review` plugin is in [CC-official-plugins-landscape.md][official-code-review].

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
| [GitHub Copilot Coding Agent][copilot-agent] | Yes (assign issue) | No | No | Plans before coding | No | $10-39/mo |
| [OpenAI Codex Action][codex-action] | Yes (event triggers) | No | Via triggers | Yes | Yes | Pay-per-token |
| [Sweep AI][sweep-repo] | Yes (label-triggered) | Basic | Label-based | Plans changes | Yes | Free-$480/mo |
| [SWE-agent][swe-agent-repo] | Yes (wrappable) | No | No | Diagnoses + patches | MIT | Free (BYOK) |
| [CodeRabbit][coderabbit] | No (PR review only) | No | No | Inline suggestions | Partial | Free-$24/dev/mo |
| [Greptile][greptile] | No (PR review only) | No | No | Codebase-aware review | No | $30/dev/mo |
| [Devin][devin] | Yes (full autonomous) | No | Basic | Full agent | No | $20/mo + ACUs |
| [AI Issue Resolver][axiotree] | Yes (label-triggered) | No | Label-triggered | Generates PRs | MIT | Free (BYOK) |

**CLI vs cloud-agent surfaces.** The *GitHub Copilot Coding Agent* and *Devin* rows above are the autonomous **cloud** products (assign work, it opens a PR). They are distinct from the same brands' interactive **terminal/IDE** agents — [GitHub Copilot CLI][copilot-cli] (same agentic harness, run locally), VS Code Copilot Chat, and Devin CLI — which are tracked in the [non-CC coding-agent landscape](../../non-cc/README.md#coding-agents--ides), not as CI-native issue→PR automations.

### Gap Analysis

Four capabilities most solutions miss when applied to issue lifecycle:

1. **Fuzzy duplicate detection** — search existing open+closed issues, score similarity, flag duplicates before human review
2. **Automated triage with scoring** — urgency/relevance scoring against repo scope (README, CLAUDE.md), not just label assignment
3. **Feasibility analysis** — scan codebase for affected files, estimate implementation complexity, flag architectural concerns
4. **Implementation suggestion** — propose approach with specific file references, not just "fix the bug"

No solution in the landscape provides all four as a single GHA-native action. Claude Code Action comes closest via prompt engineering on `issues: [opened]` triggers, but requires per-repo prompt tuning and has no built-in duplicate detection.

### qte77/gha-issue-triage

A Python composite GHA addressing all four gaps is planned at [qte77/gha-issue-triage][gha-issue-triage]. Uses `gh` CLI for GitHub API access, `difflib.SequenceMatcher` for fuzzy matching, and GitHub Models API (default) or Anthropic API for LLM analysis. Follows the [gha-biorxiv-stats-action][gha-biorxiv] pattern (composite action, `uv`, pytest TDD).

## Cross-References

- CLI flag definitions (`--max-turns`, `--model`, `--mcp-config`, `--allowedTools`, `--append-system-prompt`) — [CC-cli-reference.md](../configuration/CC-cli-reference.md)
- Version pinning and self-hosted runners for GHA — [CC-version-pinning-resilience.md](CC-version-pinning-resilience.md#github-actions)
- Official plugins (Code Review, Security Guidance) — [CC-official-plugins-landscape.md](../plugins-ecosystem/CC-official-plugins-landscape.md)
- Bash tool behavior inside GHA — [CC-bash-mode-analysis.md](../configuration/CC-bash-mode-analysis.md)
- Cloud sessions as alternative execution — [CC-cloud-sessions-analysis.md](CC-cloud-sessions-analysis.md)
- Authentication and API key setup — [CC-web-auth-setup-analysis.md](CC-web-auth-setup-analysis.md)

## References

- [claude-code-action `action.yml`](https://github.com/anthropics/claude-code-action/blob/main/action.yml)
- [Aikido wfx-loot post][aikido-wfx] — vendor-reported credential-theft campaign (2026-11-12, updated 2026-11-24)

[cc-gha-docs]: https://code.claude.com/docs/en/github-actions
[aikido-wfx]: https://www.aikido.dev/blog/compromised-github-accounts-push-ci-secret-stealer-to-tens-of-thousands-of-repositories
[hc-code-review]: https://support.claude.com/en/articles/14233555-set-up-code-review-for-claude-code
[official-code-review]: ../plugins-ecosystem/CC-official-plugins-landscape.md#code-review
[claude-app]: https://github.com/apps/claude
[cc-bedrock]: https://code.claude.com/docs/en/amazon-bedrock
[cc-vertex]: https://code.claude.com/docs/en/google-vertex-ai
[cc-foundry]: https://code.claude.com/docs/en/microsoft-foundry
[gh-discussion-578]: https://github.com/anthropics/claude-code-action/discussions/578
[dev-to-pr]: https://dev.to/myougatheaxo/automate-your-entire-pr-workflow-with-claude-code-description-review-tests-1i41
[gh-larger-runners]: https://docs.github.com/en/actions/concepts/runners/larger-runners
[gh-runner-pricing]: https://docs.github.com/en/billing/reference/actions-runner-pricing
[gh-larger-runner-jobs]: https://docs.github.com/en/actions/how-tos/manage-runners/larger-runners/use-larger-runners
[cc-action-repo]: https://github.com/anthropics/claude-code-action
[gha-setup]: https://github.com/anthropics/claude-code-action/blob/main/docs/setup.md
[gha-examples]: https://github.com/anthropics/claude-code-action/blob/main/examples/
[copilot-agent]: https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent
[copilot-cli]: https://github.com/github/copilot-cli
[codex-action]: https://github.com/openai/codex-action
[sweep-repo]: https://github.com/sweepai/sweep
[swe-agent-repo]: https://github.com/SWE-agent/SWE-agent
[coderabbit]: https://www.coderabbit.ai/
[greptile]: https://www.greptile.com
[devin]: https://devin.ai
[axiotree]: https://github.com/marketplace/actions/ai-issue-resolver-ai-generated-pr-updates
[gha-issue-triage]: https://github.com/qte77/gha-issue-triage
[gha-biorxiv]: https://github.com/qte77/gha-biorxiv-stats-action
