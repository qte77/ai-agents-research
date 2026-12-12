# Topic Hub: Dev Platforms

Code forges, CI/CD, runners, dev environments and repository rules across the corpus: GitHub's own
platform, its alternatives, and how coding agents plug into them. Pointers only; see
[the hub index](README.md).

| Doc / section | What it covers | Bucket |
|---|---|---|
| [github-platform-capabilities-analysis.md](../sdlc-lcm/github-platform-capabilities-analysis.md) | GitHub's own platform by plan tier: Actions and runners, Codespaces and dev containers, rulesets and branch protection, org and enterprise features, agent surfaces, AI Scan, issues and pull requests for agents | sdlc-lcm |
| [code-forge-ci-alternatives-landscape.md](../sdlc-lcm/code-forge-ci-alternatives-landscape.md) | Alternatives: code forges (GitLab, Bitbucket, Azure DevOps, Gitea, Forgejo, SourceHut, Gerrit and more), CI/CD systems, faster GitHub Actions runner services; Codeberg and SourceHut rules on agent-written code | sdlc-lcm |
| [code-forge-ci-alternatives-landscape.md § Capability map across forges](../sdlc-lcm/code-forge-ci-alternatives-landscape.md#capability-map-across-forges) | One table: CI, runners, merge queues, protection, code owners, scanning, packages, SSO, audit log, MCP and vendor agents across GitHub, GitLab, Codeberg/Forgejo, Gitea, Bitbucket and Azure DevOps | sdlc-lcm |
| [agent-code-analysis-landscape.md § 4](../sdlc-lcm/agent-code-analysis-landscape.md#4-ci-forge-integration-verified-first-party) | Static and dynamic code analysis wired into CI on GitHub, GitLab and other forges | sdlc-lcm |
| [oss-alm-landscape.md](../sdlc-lcm/oss-alm-landscape.md) | Open-source ALM tools, GitLab CE among them, as a possible later phase | sdlc-lcm |
| [CC-github-actions-analysis.md](../cc-native/ci-remote/CC-github-actions-analysis.md) | Claude Code in GitHub Actions: the action, the GitHub App, setup, limits and cost | cc-native |
| [CC-github-actions-analysis.md § Claude Ship](../cc-native/ci-remote/CC-github-actions-analysis.md#claude-ship-code-review-claude-approvals-and-pr-steward-read-2026-12-11) | Anthropic's hosted pull-request agents: managed Code Review, Claude Approvals (policy-driven approvals) and PR Steward, plus the `/ship` and `/steward` CLI commands | cc-native |
| [CC-github-actions-analysis.md § Code Review: availability, check-run states and GitHub Enterprise Server](../cc-native/ci-remote/CC-github-actions-analysis.md#code-review-availability-check-run-states-and-github-enterprise-server) | Managed Code Review: plan and compliance limits, check-run states and retriggers, and what works on GitHub Enterprise Server | cc-native |
| [CC-cloud-sessions-analysis.md § Self-hosted environments: setup and runner reference](../cc-native/ci-remote/CC-cloud-sessions-analysis.md#self-hosted-environments-setup-and-runner-reference) | Running cloud sessions on your own Linux or macOS runners: secrets and rotation, flags, orchestrator and metrics | cc-native |
| [CC-sandbox-codespaces-friction.md](../cc-native/sandboxing/CC-sandbox-codespaces-friction.md) | Claude Code's sandbox inside Codespaces and dev containers: friction points and mitigations | cc-native |
| [github-copilot-cloud-agent-analysis.md](../non-cc/agents/github-copilot-cloud-agent-analysis.md) | Copilot on github.com: cloud agent, automations, connectors, Fusion, the Copilot app, Agentic Workflows, MCP configuration, automatic code review | non-cc |
| [github-copilot-cli-analysis.md](../non-cc/agents/github-copilot-cli-analysis.md) | Copilot CLI, the terminal agent sharing the cloud agent's harness, and the Copilot SDK | non-cc |
| [code-review-products-landscape.md](../non-cc/infrastructure/code-review-products-landscape.md) | Standalone PR-review products that work across GitHub and GitLab | non-cc |
| [aws-agent-stack-analysis.md § Local test harness: AWS Emulator](../non-cc/agents/aws-agent-stack-analysis.md#local-test-harness-aws-emulator) | AWS Emulator: a local emulator of AWS services for tests, maintained by agents and closed to pull requests; not for production or security testing | non-cc |
| [CC-cli-reference.md § Surfaces](../cc-native/configuration/CC-cli-reference.md#surfaces) | Claude Desktop on Linux (beta; Ubuntu and Debian packages) and Claude Code Desktop in WSL 2: requirements and what each lacks | cc-native |

Related hubs: [management.md](management.md), [long-running.md](long-running.md), [security.md](security.md).
