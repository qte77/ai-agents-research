---
title: CC Cloud Sessions (Claude Code on the Web) Analysis
source: https://code.claude.com/docs/en/claude-code-on-the-web
purpose: Analysis of Claude Code cloud execution for parallel baseline collection, remote task offloading, and CI-like autonomous runs.
created: 2026-03-07
updated: 2026-12-31
status: assess
---

**Details:** Pro, Max, Ultra and Team plans plus Enterprise premium or Chat + Claude Code seats (the "research preview" label is no longer on the docs page, checked 2026-11-26; absence-based).

**Verified**: code.claude.com docs, 2026-09-24

## What Claude Code on the Web Is

Run Claude Code tasks on Anthropic-managed cloud VMs via `claude.ai/code` or the Claude mobile app ([source][cc-cloud]). Each session clones a GitHub repo into an isolated VM, runs a setup script, executes the task, and pushes results to a branch for PR creation. No local machine needed.

### Key Mechanics

- **GitHub not required**: `/web-setup` (syncing your local `gh` CLI token; [not an expiring one](CC-web-auth-setup-analysis.md) since v2.1.349) starts a cloud session without installing the Claude GitHub App — the App is needed only for Auto-fix PR monitoring. Non-GitHub repos aren't a hard blocker either: `claude --cloud` auto-bundles and uploads a local repo (any non-GitHub or GitHub-disconnected git repo) when GitHub access isn't configured (force with `CCR_FORCE_BUNDLE=1`), though a bundled session can't push results back without GitHub auth ([source][cc-cloud])
- **Isolated VMs**: Each session runs in its own Anthropic-managed VM ([source][cc-cloud])
- **Default image**: Pre-installed Python, Node.js, Ruby, PHP, Java, Go, Rust, C++, PostgreSQL 16, Redis 7.0 ([source][cc-cloud])
- **Setup scripts**: Bash scripts run before Claude Code launches (install deps, configure tools) ([source][cc-cloud])
- **Network policy**: Limited by default (the default allowlist plus any listed domains; formerly "Trusted"), configurable to "None" or "Full" ([source][cc-cloud])
- **Self-hosted environments** (public beta, Team/Enterprise, off by default): an Owner can route cloud sessions to infrastructure the org operates instead of Anthropic-managed VMs. A named **environment** groups **runners** — long-lived processes (the self-hosted-CI-runner analogy) that poll Anthropic's control plane, claim queued sessions, clone the repo, and spawn a `claude` child process inside the org's own network. Unavailable for orgs with Zero Data Retention enabled or the HIPAA configuration applied (read 2026-12-29). Model inference uses the Anthropic API by default, but a runner can be configured to send model requests to Amazon Bedrock or Google Cloud's Agent Platform (the self-hosted pages read name only these two; the auto-mode steps say not to set a gateway address, `ANTHROPIC_BASE_URL`, on the runner because the runner overwrites it, though the update notes mention sessions that use an LLM gateway ([deploy][cc-sh-deploy])); session content still reaches `api.anthropic.com` in the event stream either way, and on a runner configured that way server-managed settings and organization policies from claude.ai do not reach sessions. Per the docs, repository checkouts, build artifacts, secrets and files a session creates or modifies stay on the org's own hosts, while the conversation, including tool results, goes to Anthropic. claude.ai connector tools are called from Anthropic's infrastructure, and behind an Agent Proxy (below) Anthropic also receives data that can include secrets sessions send, such as cookies, API keys in headers and query-string tokens (read 2026-12-29) ([source][cc-self-hosted], [deploy][cc-sh-deploy])
- **Diff view**: Review changes inline before creating PR, iterate with comments ([source][cc-cloud])
- **Session sharing**: Team visibility (Enterprise/Teams) or Public (Max/Pro) ([source][cc-cloud])

### Self-hosted environments: setup and runner reference

Read 2026-12-11 on the [quickstart][cc-sh-quick] and the [reference][cc-sh-ref], re-read with the configuration
and deploy pages 2026-12-29; the bullet above holds the
availability and data-flow facts, so only setup and operating details follow. Both pages carry the same
public-beta note (Team and Enterprise).

- **Prerequisites:** an Owner switches on self-hosted environments on the cloud environments admin page, the
  GitHub connector is on, and each developer has connected GitHub. The runner host is Linux or macOS (host or
  container); Windows is not supported as a runner host. It needs outbound HTTPS to `api.anthropic.com`,
  `claude.ai` and the git host, a synced clock, git 2.24 or later, and Claude Code v2.1.224 or later (the
  `self-hosted-runner` subcommand). Claude Tag sessions need v2.1.229 or later plus `python3`. The runner
  clones the repository's `https://` URL.
- **Setup:** `claude self-hosted-runner setup` is a guided path (Owner sign-in, writes a cheat sheet), or create
  the environment by hand and start `claude self-hosted-runner` with the environment secret file and a base
  directory. The secret is shown once and expires 365 days after creation; rotate it by creating a second
  secret and then revoking the first. The older pool-secret flag and variable still work with a deprecation
  notice.
- **Lifecycle:** without more setup a runner exits after one session. For production, the runner is deployed
  under the operator's own orchestrator, such as Kubernetes, which restarts it on exit ([quickstart][cc-sh-quick], [overview][cc-self-hosted]).
  Separately, the `self-hosted-runner orchestrator` subcommand boots on-demand runners: it polls Anthropic for
  spawn requests, one per queued session with no runner available, and runs your `spawn-runner` hook for each
  ([configuration][cc-sh-config]); with `--min-idle` it also starts standby runners ([reference][cc-sh-ref]).
  When the runner holding a session stops reporting, deregisters or is deleted, the next spawn request carries
  the reason `runner_lost` (orchestrator 2.1.318 or later; read 2026-12-29) ([configuration][cc-sh-config]). A follow-up message goes to a running session with
  `claude -p "msg" --cloud <session-id>`.
- **Runner flags worth knowing:** `--capacity` (concurrent sessions, default 1), `--kill-session-after-min`
  and `--release-idle-session-min` (session limits), `--lock-to-account`, `--retire-at`, and
  `--health-port` (default 8080, serving `/healthz` and `/metrics`). `--confine-repo-settings`
  (`warn` by default, or `enforce` or `off`) guards against repository-committed settings that reach outside
  the workspace or override sandbox and hook settings. `--server-auto-mode-lists` (v2.1.295+) defaults to
  `no-allow`. `--trust-workspace` is on by default. `--use-anthropic-git-proxy` needs capacity 1, git 2.32
  or later and v2.1.267 or later. Most flags have a corresponding environment variable, with durations in
  milliseconds there (read 2026-12-29).
- **Not available:** the reference lists source-control-connector flags and says they are not available, so
  they are left unset. The GitHub Enterprise Server page states the consequence for that host type: hosted
  pre-session flows cannot reach a server routable only internally ([note][gha-ghes]).
- **Self-hosted Agent Proxy (beta, 2026-12-18):** a Linux program in the org's network that sits between self-hosted sessions and the services they call and adds the credentials. It needs Claude Tag and is for eligible Team and Enterprise orgs with self-hosted runners ([changelog][agent-proxy-log]). Without network rules that limit runners to the proxy, sessions can still reach other hosts directly. It is not available with HIPAA, customer-managed encryption key or FERPA settings, and zero data retention, BAA and CMEK agreements don't cover it. Git over SSH, GitHub's GraphQL API, gRPC and WebSockets to non-Anthropic hosts don't work through it ([docs][agent-proxy]). By default the checks send full query strings and header values to Anthropic, including cookies and API keys in headers other than `Authorization`; for now they carry neither request nor response bodies. Relayed GitHub traffic (`--use-anthropic-git-proxy`) goes to Anthropic whole, body included, minus `Authorization`, `Proxy-Authorization` and stripped headers, and Anthropic also receives GitHub's response ([data page][agent-proxy-data], all read 2026-12-29).
- **Who can dispatch:** any member of the Anthropic organization can dispatch a session to any of its
  environments; there is no per-environment access control. If an Owner routes Claude Tag channels to an
  environment, anyone the Claude Tag access setting admits can start channel sessions there, by default anyone
  in the connected Slack workspace, with or without a Claude account. Treat each runner host as open to code
  execution by all of them; `--lock-to-account` limits whose sessions a host runs, not who can dispatch
  ([deploy][cc-sh-deploy], read 2026-12-29).
- **Egress control is the operator's job:** the docs call for default-deny outbound traffic at your own network
  boundary on every environment and say the product can't verify or enforce it. The default pre-approved tools
  include `Bash`, so shell egress runs without a prompt ([deploy][cc-sh-deploy], read 2026-12-29).
- **Ultrareview:** Claude Code refuses to start ultrareview while the **Allow self-hosted environments**
  setting is on ([overview][cc-self-hosted], read 2026-12-29).
- **Default models on runners:** 2.1.354 (2026-12-21) changed the default Opus and Sonnet on self-hosted
  runners; without access or quota, sessions can fail, hang or switch model. The entries say to set both
  `ANTHROPIC_DEFAULT_OPUS_MODEL` and `ANTHROPIC_DEFAULT_SONNET_MODEL`, and that the two don't cover a session
  sent `claude-opus-5-6` by name: add that model to the gateway, or set `fallbackModel` to `claude-opus-5-5`
  ([changelog][cc-changelog]; date from the [docs changelog][cc-changelog-docs],
  read 2026-12-29).
- **Monitoring:** `/healthz` returns 200 whenever the process is alive, so the reference points alerting at
  the last-poll-age value instead. Prometheus metrics carry the `claude_code_self_hosted_runner_*` and
  `claude_code_self_hosted_orchestrator_*` prefixes; for autoscaling the reference names the orchestrator's
  pending-sessions gauge and warns that KEDA needs `ignoreNullValues: "false"` for it. Session child
  processes send operational telemetry unless disabled, and Datadog export is an opt-in
  (`CLAUDE_CODE_BYOC_ENABLE_DATADOG=1`).
- **Managed MCP on a runner:** a `managed-mcp.json` on the runner host suppresses claude.ai connectors for
  that host's sessions; see [MCP access control][mcp-fleet].

### Starting Sessions

```bash
# From terminal — creates new cloud session
claude --cloud "Fix the authentication bug in src/auth/login.ts"

# Parallel tasks
claude --cloud "Fix flaky test in auth.spec.ts"
claude --cloud "Update API documentation"
claude --cloud "Refactor logger to structured output"

# Monitor
/tasks
```

**Note**: The flag was renamed from `--remote` to `--cloud`; `--remote` still works as a deprecated alias ([source][cc-cloud]).

### Terminal-to-Web-to-Terminal Flow

| Direction | Method | Details |
| --------- | ------ | ------- |
| Terminal -> Web | `claude --cloud "prompt"` | Creates new cloud session; runs independently |
| Web -> Terminal | `claude --teleport`, or `/teleport` (`/tp`) in a running session | `claude --teleport` fetches the branch and loads the conversation; `/teleport` loads only the conversation ([details](#teleport-continuing-a-cloud-session-locally)) |
| Plan -> Execute | `claude --permission-mode plan` then `claude --cloud "Execute plan"` | Plan locally (read-only), execute remotely |

**Teleport requirements**: Clean git state, correct repository (not fork), branch pushed to remote, same Claude.ai account ([source][cc-cloud]).

The [platforms and integrations page][cc-platforms] compares the surfaces a session can run on (read 2026-12-31).

### Teleport: continuing a cloud session locally

From the teleport section of the [cloud sessions page][cc-cloud] (read 2026-12-31):

- **Ways in:** `claude --teleport` opens a session picker and `claude --teleport <session-id>` resumes one
  session. Inside a CLI session, `/teleport` or `/tp` opens the same picker but loads only the conversation;
  to get the session's branch too, run `claude --teleport`. On claude.ai/code, the session
  menu's **Open in > Terminal (copy command)** copies the command. Typing `/teleport` inside a cloud session
  replies with that session's command. `--resume` reads this machine's local history and doesn't list cloud
  sessions.
- **Sign-in:** a claude.ai subscription sign-in is required. With an API key or Console account, run
  `claude auth login`. Third-party providers aren't supported.
- **SSH host aliases:** if Claude Code can't parse the remote into a hostname (such as
  `git@work:owner/repo.git`), it asks you to confirm, and accepts the checkout when owner and repository name
  match the session's.
- **Branch fetch (`claude --teleport`):** the fetch never prompts. If git or ssh would ask for a password, key passphrase or new-host
  confirmation, it fails, and the checkout then works only if the local clone already has the branch. For the
  SSH cases, load the key into `ssh-agent` and run `git fetch` once by hand.
- **`was not checked out`:** stop any commands Claude is still running in your checkout, then run the git
  commands it prints in your own terminal.
- **History:** the terminal gets its own copy. Messages that compaction summarized in the cloud session aren't
  copied, and Claude continues from the summary; the originals stay readable on claude.ai and the mobile app.
  New local work doesn't appear in the cloud session.

The section doesn't say what happens for a session that has no repository.

### Find high-value work with `/big-bets`

Documented on the [cloud sessions page][cc-cloud] (read 2026-12-29); the command row says it needs
Claude Code v2.1.354 or later and is rolling out gradually ([commands][cc-commands]).

- **What it does:** ranks large jobs, such as a new feature or a cost fix, by what they could make or save.
  Claude researches the repository or an idea in a cloud session, from sources such as the code, issues,
  git history and the web, shows an estimate of what each job is worth, and you choose which jobs it works on.
- **Running it:** `/big-bets`, optionally followed by a goal (`/big-bets cut our cloud bill`), at the
  Claude Code prompt or in a new cloud session. It requires access to auto mode, and the session starts in
  auto mode. A dialog says whether the run uploads the repository; the docs say most runs finish within an
  hour. Bills, usage data and named connectors can be added in the session.
- **Results:** posted in the cloud session; reply with a job's number to have Claude do it, or click
  **Start** in the linked artifact where artifacts are available.
- **Availability:** public beta on Max, Ultra and Team Premium seats; not on Pro or Enterprise
  ([feature availability][cc-feature-avail], read 2026-12-29). The docs disagree on Enterprise: one of
  the error messages listed on the [errors page][cc-errors] reads "needs a Max, Ultra, or Enterprise
  plan, or a Premium Team seat" (read 2026-12-29). Unavailable under the HIPAA configuration;
  on Team an Owner turns on the **Big bets** toggle. It needs feature-flag fetching, so it is off in
  sessions that set `CLAUDE_CODE_DISABLE_FEATURE_FLAGS`, `DISABLE_TELEMETRY`, `DO_NOT_TRACK` or
  `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, and on third-party providers ([env vars][cc-env-vars],
  read 2026-12-29).
- **Self-hosted conflict:** while **Allow self-hosted environments** is on, a run that needs to upload the
  repository stops with `Your organization doesn't allow this upload`; pushing to github.com with the Claude
  GitHub App installed avoids the upload.
- **Observed in the CLI, not in the docs** (2.1.358, 2026-12-29): the confirmation dialog reads
  "Run /big-bets in the cloud? (beta)", says the run takes about an hour, uploads the repository and that
  Claude works on its own and may use connected tools. In a repository with no commits on the current branch
  it warns that Claude won't see the files; after starting it suggests attaching bills and usage data.
- **Model hint, observed in the CLI, not in the docs** (2026-12-31): the dialog now also says "/big-bets
  works best on Opus 5.6". Neither the cloud sessions page, the [commands][cc-commands] page nor the
  GitHub CHANGELOG (newest entry 2.1.358) names a model for `/big-bets` (all read 2026-12-31). A
  recommendation does not say which model the run itself uses.
- **Error messages:** the errors page lists messages for a missing auto mode, an ineligible plan, seat or
  account, a run that couldn't start, seems to have stopped or ended without a results link, and the
  self-hosted upload stop; all point back to the cloud sessions page ([errors][cc-errors]).
- **When it shipped:** the commands page gives v2.1.354 as the minimum version; the docs changelog dates
  2.1.354 to 2026-12-21, but neither the docs changelog nor the GitHub CHANGELOG mentions `/big-bets`
  in any version (full copies of both searched, 2026-12-29). It is also absent from the docs
  [What's new][cc-whats-new] digests, whose newest entry is week 37, and from the post titles and summaries
  on the [claude.com changelog][claude-changelog], whose newest post is dated 2026-12-22 (both read
  2026-12-29). Social posts and in-app notices were not checked. Third-party trackers place an earlier
  feature flag in the binary; that is unverified and not used here.
- **Not documented:** which model the run uses and what it costs (searched the whole docs site and the
  Opus 5.6 announcement, 2026-12-29; cloud sessions and commands pages re-read 2026-12-31).

### Environment Configuration

```bash
# Setup script (runs before Claude Code launches)
#!/bin/bash
apt update && apt install -y gh
npm install
pip install -r requirements.txt
```

- **Setup scripts**: Run only when no cached environment snapshot exists — the first session in an environment, after editing the setup script or allowed network hosts, or after the cache expires, roughly two days (never on resume). The snapshot is kept only if the script finishes in roughly five minutes. After a non-zero exit the session fails to start, or starts without whatever did not install ([source][cc-cloud-env], read 2026-12-18)
- **SessionStart hooks**: Run on every session start (local + cloud). Use `CLAUDE_CODE_REMOTE` env var to scope ([source][cc-hooks])
- **Environment variables**: Configured in UI as `.env` format key-value pairs ([source][cc-cloud]). Anyone who uses the environment can read them and the setup script, so keep secrets out of both ([source][cc-cloud-env])
- **Network secrets**: a key stored outside the VM. Anthropic's agent proxy adds it to requests for the hosts you list, so Claude can use an API without seeing the key. Pro, Max, Ultra, Team and Enterprise plans, Anthropic-hosted environments only, and not with customer-managed encryption keys. The proxy never adds it to requests to GitHub, the Anthropic API or the public package registries ([source][cc-cloud-env], read 2026-12-18)
- **What comes along**: in a session with one repository, the repository's hooks and its `deny` and `ask` rules apply; its `allow` rules don't in an Anthropic-hosted environment, and nothing from your own `~/.claude/` does. Cloud threads in a project load neither hooks nor permission rules ([source][cc-cloud-env]; [Projects](../configuration/CC-cli-reference.md#projects))
- **`/remote-env`**: Selects the default remote environment for cloud sessions started with `--cloud` (or `--remote`); add, edit, and archive environments — including their setup scripts, network policy, and environment variables — from the web interface, not via this command. Was undocumented in CC 2.1.87; documented on the [Claude Code on the web page][cc-cloud], not the commands reference

### Network Access Levels

| Level | Behavior |
| ----- | -------- |
| Limited (default) | The default allowlist (while "Allow package managers" is checked; GitHub, npm, PyPI, Docker, cloud providers, etc.) plus any domains you list; formerly "Trusted", and saved "Trusted"/"Custom" environments open as Limited (Full if the list had a bare `*`) |
| None | No outbound network access through the session's network; the Anthropic API, the GitHub proxy, enabled MCP connectors and the hosts listed on network secrets stay reachable |
| Full | Any domain |

For private code, Anthropic's [best-practices post][cc-rethink] (2026-12-16) advises Limited with "Allow package managers" switched off.

Connections from cloud sessions to servers that support only DSA or the original Diffie-Hellman key exchange are deprecated and end on or after 2027-01-04; such servers need updating by then ([changelog][cc-changelog] 2.1.353, read 2026-12-19).

### Security Model

- **GitHub proxy**: Scoped credentials; the proxy rejects branch deletions and non-branch pushes such as tags, and does not limit which branches a push can update ([source][cc-cloud])
- **HTTP/HTTPS proxy**: All outbound traffic through security proxy (rate limiting, content filtering) ([source][cc-cloud])
- **Credential isolation**: Git credentials and signing keys never inside sandbox ([source][cc-cloud])

### Pricing

Shares rate limits with all Claude/Claude Code usage. Parallel tasks consume proportionally more ([source][cc-cloud]).

## Applicability to Common Workflows

| Workflow | Fit | Rationale |
| -------- | --- | --------- |
| Parallel CC baseline collection | Strong | `claude --cloud` can run N tasks simultaneously on cloud VMs; no local resource contention |
| Autonomous development loop execution | Moderate | Could run `claude --cloud "Execute next iteration"` but loses local state files and user-local Model Context Protocol (MCP) servers |
| CI/CD integration (PR review) | Strong | Kick off cloud session for automated review; results appear as PR |
| Interactive development | Weak | Latency to clone + setup; better to use local CC or Remote Control |
| Workflows requiring local toolchains | Weak | Custom toolchains (LaTeX, pandoc, etc.) need complex setup scripts to replicate in cloud |

### Decision Rule

**Use cloud sessions for parallel, independent tasks that only need GitHub repo access. Use local CC (+ Remote Control) for workflows requiring local MCP servers, state files, or custom toolchains.** See [CC-remote-control-analysis.md](CC-remote-control-analysis.md#remote-control-vs-claude-code-on-the-web) for detailed comparison.

### Potential Integration

```makefile
# Example (NOT implemented — YAGNI until measured need)
CC_REMOTE_TASKS ?=
cc_run_cloud:
    @for task in $(CC_REMOTE_TASKS); do \
        claude --cloud "$$task"; \
    done
    @echo "Monitor with: /tasks"
```

**Recommendation**: Worth exploring for baseline collection where local resources are constrained. Key blockers for deeper adoption:

1. **GitHub connection recommended, not required** — non-GitHub repos work via local-bundle fallback, but can't push results back without GitHub auth
2. **User-local MCP servers only** — MCP servers added via `claude mcp add` (local user config) are unavailable in cloud; servers declared in the repo's committed `.mcp.json` are part of the clone and remain available
3. **No persistent state** — `~/.claude/teams/` and local state files not available
4. **Setup script complexity** — Would need to install project deps and configure env in a setup script
5. **Research preview label removed** — the docs page no longer carries it (checked 2026-11-26); pricing and availability may still change

Revisit when:

1. Cloud sessions support custom Docker images or snapshots — partially addressed by [self-hosted environments](#key-mechanics) (public beta): a self-hosted runner image can pre-install custom toolchains, but that's a separate opt-in infrastructure commitment, not a snapshot feature of Anthropic-hosted sessions
2. MCP server forwarding becomes available
3. Baseline collection needs more parallelism than a local machine can provide

## Scored on the Agent Substrate Rubric

Claude Code on the Web, scored 2026-10-02 against the [agent substrate rubric][rubric] from the current [Claude Code on the Web][cc-cloud] and [Self-Hosted Environments][cc-self-hosted] docs, re-fetched this date (not from this doc's own prose, which predates both). This fills a long-running coverage gap plan 0009 named: no rubric row existed for cloud sessions.

`subject: long-running`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [cc-cloud][cc-cloud] (a session can be set to Team or Public visibility so other people open it, leave inline diff comments that reach Claude, and review it — but "recipients see the latest state when they open the link, but their view doesn't update in real time," and a self-hosted runner "serves one owner at a time," so there is no concurrent multi-writer session) | yes [cc-self-hosted][cc-self-hosted] (a self-hosted environment runs sessions on a fleet of runners across hosts the org operates, with an optional autoscaling orchestrator that starts runners as sessions queue as sessions queue; Anthropic-hosted sessions likewise each get an isolated VM, with several running in parallel) | partial [cc-self-hosted][cc-self-hosted] (a self-hosted org "build[s] and maintain[s] the runner image" sessions run on — a pinned, reproducible build the org controls — but the default Anthropic-managed image's own version isn't exposed to the user, and the cached setup-script snapshot expires after roughly two days, [cc-cloud-env][cc-cloud-env], read 2026-12-29) | yes [cc-cloud][cc-cloud] (network-access level, environment variables, and the setup script are all swappable per environment with no session rewrite; self-hosted adds lifecycle hooks, on-demand runners, and per-session credential wrapper scripts) | partial [cc-cloud][cc-cloud] (a session's code changes push to a `claude/`-prefixed branch and are reviewed as a diff against git — versioned — but the environment's own configuration, such as env vars and the setup script, is UI state, not a git-tracked file) | partial [cc-cloud][cc-cloud] (the diff view computes per-file diffs "from raw git blob content," and Auto-fix "explains what was done in the session" for each PR event — but the one audit trail is the session transcript itself, not a structured log citing which instruction produced which change) |

No stale prose was found elsewhere in this doc against the current docs (GitHub-optional cloud sessions, `--cloud`/`--remote` aliasing, network access levels, self-hosted beta status, and the security/isolation claims all still match).

## See Also

For canonical CLI flag definitions (`--cloud` (formerly `--remote`), `--teleport`, `--permission-mode`), see [CC-cli-reference.md](../configuration/CC-cli-reference.md).

For authentication setup (GitHub connection, API keys, headless usage), see [CC-web-auth-setup-analysis.md](CC-web-auth-setup-analysis.md).

For external sandbox platforms (OpenSandbox, E2B, Sprites.dev) that provide
alternative cloud execution environments with different tradeoffs (self-hosted,
ephemeral vs stateful, checkpoint/restore), see
[CC-sandbox-platforms-landscape.md](../sandboxing/CC-sandbox-platforms-landscape.md).

## References

- [CC Cloud Sessions docs][cc-cloud]
- [CC platforms and integrations docs][cc-platforms] (read 2026-12-31)
- [CC Cloud Environments docs][cc-cloud-env] (setup scripts, network secrets, what carries over; read 2026-12-18)
- [Rethinking Claude Code best practices][cc-rethink] (Anthropic, 2026-12-16)
- [CC Self-Hosted Environments docs][cc-self-hosted] — plus the [quickstart][cc-sh-quick] and [reference][cc-sh-ref] (read 2026-12-11, re-read 2026-12-29)
- [CC Self-Hosted deploy docs][cc-sh-deploy] (dispatch access, egress, connector calls; read 2026-12-29)
- [CC Self-Hosted configuration docs][cc-sh-config] (on-demand runners; read 2026-12-29)
- [CC changelog][cc-changelog] (2.1.354 default models on runners; read 2026-12-29)
- [CC changelog on the docs site][cc-changelog-docs] (release dates; read 2026-12-29)
- [CC cloud sessions docs][cc-cloud], [commands][cc-commands] and the [CC changelog][cc-changelog] (no model named for `/big-bets`; read 2026-12-31)
- [CC What's new digests][cc-whats-new] and the [claude.com changelog][claude-changelog] (titles and summaries; no `/big-bets` entry; read 2026-12-29)
- [CC Remote Control docs][cc-rc]
- [CC Hooks docs][cc-hooks]
- [CC Settings docs][cc-settings]
- [Agent Substrate Rubric][rubric]

[cc-cloud]: https://code.claude.com/docs/en/claude-code-on-the-web
[cc-cloud-env]: https://code.claude.com/docs/en/cloud-environments
[cc-commands]: https://code.claude.com/docs/en/commands
[cc-platforms]: https://code.claude.com/docs/en/platforms
[cc-errors]: https://code.claude.com/docs/en/errors
[cc-feature-avail]: https://code.claude.com/docs/en/feature-availability#availability-by-subscription-plan
[cc-env-vars]: https://code.claude.com/docs/en/env-vars#features-that-need-feature-flag-fetching
[cc-rethink]: https://claude.dev/blog/rethinking-claude-code-best-practices/
[cc-self-hosted]: https://code.claude.com/docs/en/self-hosted-environments
[cc-sh-quick]: https://code.claude.com/docs/en/self-hosted-environments-quickstart
[cc-sh-ref]: https://code.claude.com/docs/en/self-hosted-environments-reference
[cc-sh-deploy]: https://code.claude.com/docs/en/self-hosted-environments-deploy
[cc-sh-config]: https://code.claude.com/docs/en/self-hosted-environments-configuration
[cc-changelog-docs]: https://code.claude.com/docs/en/changelog
[cc-whats-new]: https://code.claude.com/docs/en/whats-new
[claude-changelog]: https://claude.com/changelog
[gha-ghes]: CC-github-actions-analysis.md#github-enterprise-server
[mcp-fleet]: ../configuration/CC-managed-settings-fleet-analysis.md#mcp-access-control
[cc-rc]: https://code.claude.com/docs/en/remote-control
[cc-hooks]: https://code.claude.com/docs/en/hooks
[cc-settings]: https://code.claude.com/docs/en/settings
[rubric]: ../../sdlc-lcm/agent-substrate-rubric.md
[cc-changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[agent-proxy-log]: https://claude.com/changelog/proxy-for-self-hosted-claude-code
[agent-proxy]: https://code.claude.com/docs/en/self-hosted-agent-proxy
[agent-proxy-data]: https://code.claude.com/docs/en/self-hosted-agent-proxy-data
