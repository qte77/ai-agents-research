---
title: CC Managed Settings and Fleet Policy
source: https://code.claude.com/docs/en/managed-settings
purpose: "How an organization distributes Claude Code policy to a fleet of machines and cloud sessions: delivery channels, precedence, fail-closed startup, managed-only keys, and checking a policy is in force."
created: 2026-11-20
updated: 2026-12-16
status: assess
---

**Details:** Available.

## What It Is

Claude Code reads policy from a **managed tier** that sits above user, project and local settings
(precedence in [CC-env-vars-reference.md § Configuration Methods][env-precedence]). This doc covers how that
tier reaches a fleet. What each managed key enforces is documented where the key lives: permission
locks in [CC-permissions-bypass-analysis.md][perm-bypass], managed hooks and the built-in guard in
[CC-mods-function-hooks-analysis.md][mods], managed CLAUDE.md in
[CC-memory-system-analysis.md][memory]. The first-party "decide what to enforce" checklist is on
[Set up Claude Code for your organization][cc-admin-setup]. All facts below are documented, read
2026-11-20.

## Four delivery channels

| Channel | Delivered through | When Claude Code reads it |
|---|---|---|
| Server-managed | claude.ai admin console, or a self-hosted Claude apps gateway | Fetched at startup, polled hourly |
| MDM / OS policy | macOS configuration profile (`com.anthropic.claudecode`) or Windows `HKLM\SOFTWARE\Policies\ClaudeCode` | Startup, then checked every 30 minutes |
| File | `managed-settings.json` plus optional `managed-settings.d/*.json` drop-ins in a system directory (`/etc/claude-code/` on Linux and WSL) | Startup, reloaded when a file changes |
| HKCU registry (Windows, WSL) | `HKCU\SOFTWARE\Policies\ClaudeCode` | Startup, then every 30 minutes; used only when no admin document is present above it and no host-supplied parent settings supply a restrictive key |

Source: [Deploy managed settings][cc-managed]. Anthropic ships starter MDM templates (Jamf, Iru,
Intune, Group Policy) in the [claude-code examples][cc-mdm-examples].

**Reach.** Terminal, IDE extensions, the desktop Code tab and Agent SDK sessions read every channel;
SDK sessions load managed settings even when `settingSources` excludes user and project files.
Sessions in Anthropic-hosted cloud environments can't see a device's MDM profile or file, so their
policy must come from server-managed settings; a self-hosted environment also reads the managed file in
its runner image. Cowork sessions never fetch server-managed settings: on the user's machine they read
the device's MDM policy and managed file, while remote Cowork VMs have no device policy. Claude Tag
sessions don't receive server-managed settings either, but in a self-hosted environment they read the
runner image's file ([Where and when a policy applies][cc-managed-where]).

## Ranking and combining

Rank, highest first: remote (server or gateway), MDM/OS, file, HKCU. The HKCU value is user-writable,
so it doesn't count as an admin source.

- **Default `managedSourcesBehavior: "first-wins"`**: the highest-ranked source that delivers at least
  one policy key wins and the others are ignored, not merged. A short list of keys is still read from
  every admin source ([Keys read from every admin source][cc-managed-every]).
- **`"merge"`** (v2.1.242+): every admin source applies; the higher source wins per key, lists union,
  and locks take the strictest value.
- **Drop-ins** inside the file channel always merge: `managed-settings.json` first, then
  `managed-settings.d/*.json` alphabetically, so teams can own separate files (`10-telemetry.json`,
  `20-security.json`).
- **`policyHelper`**: an executable named by the MDM or file source that computes the policy at
  startup; its output then becomes the only managed settings for the session.

## Server-managed specifics

From [Configure server-managed settings][cc-server-managed]:

- **Plans and roles**: Claude for Teams or Enterprise; Owner or Primary Owner edits; machines need
  network access to `api.anthropic.com`.
- **Group configurations (Enterprise only)**: one configuration per group, ranked; a member of several
  groups gets only the highest-ranked one; an "Everyone else" catch-all covers the rest. Configurations
  don't merge with each other or with the organization-wide one, so each must carry every setting.
  Not yet available with HIPAA enabled. On a Team plan one configuration applies to everyone.
- **Startup and failure**: on a sign-in at startup, Claude Code waits up to five seconds for the fetch.
  If a fetch fails, it falls back to the cached copy from the last successful fetch until that expires,
  then starts without server policy and warns. `forceRemoteSettingsRefresh: true` makes startup fail
  closed: the CLI exits instead of running without a freshly fetched policy.
- **Limits**: `managed-mcp.json` can't be distributed this way (use `allowedMcpServers` /
  `deniedMcpServers`, or `managedMcpServers` from v2.1.259); OS-only keys such as `policyHelper` and
  `wslInheritsWindowsSettings` are not honored from the server.

**Choosing.** Anthropic's own guidance: endpoint-managed settings give stronger guarantees on
MDM-enrolled devices, because the OS protects the file from the user; server-managed settings suit
organizations without MDM and are the only channel that reaches Anthropic-hosted cloud sessions, so
an MDM fleet whose developers also run cloud sessions configures server-managed settings as well.

## Managed-only keys and invalid values

Some keys are read **only** from a managed source; in user or project files they do nothing. Most are
locks that make Claude Code honor only the managed value of an ordinary key, for example
`allowManagedPermissionRulesOnly`, `allowManagedHooksOnly` and `allowManagedMcpServersOnly`. The full
list is the managed-only table on [Deploy managed settings][cc-managed-only] plus the Scope column of
the settings reference. An unreadable value on a single-value restrictive key, such as
`disableAutoMode`, **fails closed** (it reads as the restrictive value until fixed), and a managed file
that isn't valid JSON stops Claude Code from starting.

**Added in v2.1.347 (read 2026-12-16):** `inferenceIdpOidc`, together with `ANTHROPIC_BASE_URL`, lets people sign in to your LLM
gateway with their company accounts. It is read only from a source on the machine (`managed-settings.json`, the macOS plist or
the Windows HKLM registry), not from server-managed settings, and is ignored when a cloud provider such as Bedrock is
selected ([settings](https://code.claude.com/docs/en/settings-reference#inferenceidpoidc)). Also in v2.1.347 (breaking), TLS refuses a root or
intermediate certificate that isn't marked as a certificate authority or is limited to another use. Reissue such
certificates and remove the old copies; a company proxy's are worth checking before you update. `disableDirectMcpSkills` set to `false` turns on
skills from MCP servers for sessions on a cloud provider, though not in `claude -p`
([MCP docs](https://code.claude.com/docs/en/mcp#mcp-skills-on-cloud-providers), [changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)).

## MCP access control

Read 2026-12-11 on the [managed MCP page][cc-managed-mcp]. Model Context Protocol (MCP) policy is a choice
among patterns; the page's table maps each to its keys:

| Goal | Mechanism |
|---|---|
| No MCP at all | `managed-mcp.json` holding an empty map |
| A fixed set, nothing else | `managed-mcp.json` with the servers |
| Servers the admin supplies | `managedMcpServers` (v2.1.259+): remote HTTP or SSE only, `https` required, no `command`, `env` or `${VAR}` |
| An approved catalog | `allowedMcpServers` with `allowManagedMcpServersOnly: true` |
| Plugin servers only | `strictPluginOnlyCustomization` including `mcp` |
| Softer or no limits | a soft allowlist, a denylist only, or nothing |

- **`managed-mcp.json`:** a file in the OS managed-settings directory (Linux and WSL `/etc/claude-code/`;
  the macOS and Windows paths are on the page). It cannot come through server-managed settings. It takes
  exclusive control: servers from `.mcp.json`, `~/.claude.json`, plugins and `--mcp-config` stop loading, and
  with the file present `--mcp-config` makes a workstation session exit with an error (cloud sessions skip
  those servers with a stderr warning).
- **What survives exclusive control:** `managedMcpServers`, in-process SDK servers, mod-added tools, Claude in
  Chrome (only with `allowClaudeInChromeWithManagedMcp`, v2.1.282+), and `claude-code-remote` on a
  self-hosted runner (v2.1.301+). `allowAllClaudeAiMcps: true`, read only from admin tiers, loads claude.ai
  connectors alongside the file; a `managed-mcp.json` on a cloud-session host, such as a
  [self-hosted runner][cloud-sh], suppresses that session's connectors regardless.
- **Allow and deny matching:** entries match on `serverUrl` (wildcards, port rules), `serverCommand` (exact
  array; `env` is not compared) or `serverName`. The page says the name is "not a security control", so use
  URL or command matching for enforcement. The denylist wins over the allowlist. Allowlisted names are
  letters, digits, hyphens and underscores only. `${VAR}` expansion runs against a pinned environment
  (v2.1.219+).
- **Skips the allowlist:** `managedMcpServers`, `managed-mcp.json` entries without `${VAR}` outside `env`,
  IDE servers, Chrome, the Claude Tag Slack tools and `claude-code-remote`.
- **Upgrade caveat:** before users move off v2.1.304 or earlier, `managed-mcp.json` servers that
  `allowedMcpServers` blocked begin loading (from v2.1.259 for servers without expansion, from v2.1.305 for
  env-only expansion). The page's fix is adding them to `deniedMcpServers` first.
- **Separate lock:** `allowManagedMcpServersOnly` is distinct from `allowManagedPermissionRulesOnly`. Claude
  Desktop has its own scope key, `desktopMcpServersListScope` (Claude Desktop v5.1231.0+). Usage monitoring
  relies on `OTEL_LOG_TOOL_DETAILS=1`.

## Checking that a policy is in force

- `/status` → the `Setting sources` line names the selected managed source (`remote`, `plist`, `HKLM`,
  `file`, `drop-ins`, `HKCU`, `helper`, or a `…, merged` list); `Skipped sources` (v2.1.242+) names the
  ones it found but didn't use.
- `claude doctor` lists dropped entries and, from v2.1.248, a `Managed settings (remote)` line with the
  fetch outcome.

## Server-side policy: inference hooks (Enterprise)

Managed settings are enforced on the device. **Inference hooks** enforce policy inside Anthropic's
infrastructure instead, so they apply per organization rather than per device (but not to usage
through Amazon Bedrock or Google Cloud; see the limits below). They are unrelated to Claude
Code's own [hooks][mods] despite the name. Per the Help Center, they are "generally available to Enterprise plans"
and cover Claude, Claude Code, Cowork and the other Enterprise products; only Owners and Primary Owners
turn them on ([overview][hc-inference-hooks], read 2026-11-29). The platform docs ([Inference hooks][pd-inference-hooks],
read 2026-11-29) add the mechanics:

- **Flow**: before inference, Anthropic POSTs the conversation transcript to an HTTPS "AI security
  server" the organization or its vendor runs, signed per the Standard Webhooks spec, and waits for an
  `allow` or `deny` verdict. Two events: `prompt`, and `tool_call` (only with "Validate tool calls" on).
  A denied request never reaches the model.
- **Failure handling**: the verdict timeout defaults to 5 seconds; on timeout or error the
  organization's failure-handling setting either blocks the request or lets it through uninspected.
  Sustained failures trip a circuit breaker that applies that setting to every request until the
  server recovers.
- **Rollout**: shadow mode (observe verdicts without blocking), a rollout percentage, and role
  exclusions.
- **Limits stated by the docs**: allow or deny only (no prompt rewriting or redaction); attachments
  arrive as metadata plus extracted text, never raw bytes, so image-only content isn't inspected; system
  prompts aren't sent; some claude.ai-internal tool calls and voice-mode calls can be missing; not
  available on Amazon Bedrock or Google Cloud, or for Claude Platform (API) organizations.
- **Versus the Compliance API**: hooks act inline before inference; the [Compliance API][web-auth-compliance]
  retrieves activity after the fact.

Typical uses are data loss prevention, real-time transcript archival and custom policy engines. The
managed-settings channels above remain the way to lock Claude Code's local behavior.

## Identity and roles (Team and Enterprise)

Who an organization's managed policy applies to is set in the claude.ai admin console, outside the
settings channels. Documented, read 2026-11-29:

- **Custom roles (Enterprise)**: assigned to groups, and only members whose role is set to "Custom" are
  governed by them. A role grants capabilities (chat, Claude Code, cloud sessions, fast mode, dynamic
  workflows and others), eight admin-permission areas at No access, Can view or Can manage, connector
  permissions (always allow, needs approval, blocked) and model access with optional effort caps.
  Changes can take up to 15 minutes ([custom roles][hc-custom-roles]).
- **Precedence**: across the four levels (platform override, organization toggle, role, the member's
  own setting) the most restrictive wins, so an organization-level off switch can't be overridden by a
  role. Across a member's several roles the result is the union: one role can't remove what another grants.
- **Provisioning**: invite-only is the default; just-in-time (JIT) provisioning is on Team and
  Enterprise and never removes members; SCIM directory sync is Enterprise only and provisions and
  deprovisions from the identity provider (IdP). Group mappings set role and seat tier, and custom-role
  groups sync from the IdP only under SCIM ([JIT and SCIM setup][hc-provisioning]). A sync shows a preview of
  adds and removals first ([how SCIM sync works][hc-scim-sync]).

The managed `disableWorkflows` key and the matching role capability are covered in
[CC-dynamic-workflows-analysis.md § Disabling][workflows-disable]. The Help Center states that when
both a managed setting and a role restrict workflows for a user, the more restrictive applies
([Claude Code FAQ][hc-cc-faq], read 2026-11-29).

## Usage analytics and contribution metrics

Owners and Primary Owners on Team, plus Admins on Enterprise, see **Analytics > Claude Code** with a
Usage tab (lines accepted, suggestion accept rate, activity trends, per-user totals with CSV export,
daily refresh) and a Value tab (estimated productivity lift, cost per commit, annual value, with
adjustable inputs). Contribution metrics are labelled a public beta (read 2026-11-29): they correlate
Claude Code sessions with GitHub pull requests and commits through the Claude GitHub App, need GitHub
Cloud, and are unavailable to Console users and to organizations with zero data retention (ZDR). Claude Code
2.0.28 is the first version that reports ([usage analytics][hc-analytics]). Programmatic access and telemetry
export are in [CC-monitoring-telemetry-analysis.md][telemetry-cost]; the Analytics permission area for custom roles is
view-only.

## Fleet scope: what this doesn't give you

Managed settings distribute **policy**, not an inventory. The pages read for this doc describe no
org-level registry of the agents or subagents a fleet runs. Organizations see agent activity through
telemetry instead: `agent_id` on events and the `agent.name` attribution on cost metrics (see
[CC-monitoring-telemetry-analysis.md § Cost attribution][telemetry-cost]). `claude agents` opens
[agent view][cc-agent-view] (research preview), which manages background sessions on one machine;
admins can turn it off with `disableAgentView`. Agent lifecycle beyond a session lives elsewhere:
agents deployed through the Claude Managed Agents API (`/v1/agents`,
[CC-managed-agents-analysis.md](../agents-skills/CC-managed-agents-analysis.md),
[CC-cowork-plugins-enterprise-analysis.md][cowork-enterprise]), subagents shipped and versioned
inside plugins from managed marketplaces ([CC-mods-function-hooks-analysis.md][mods]), and agent
identity in [agent-identity-auth-landscape.md][agent-identity]. For how Claude Code compares with the enterprise agent registries (AWS, Google,
Microsoft, Salesforce, MCP Registry; MCP = Model Context Protocol), see
[agentic-enterprise-os-landscape.md § Agent registries compared][registries].

## Cross-References

- [CC-env-vars-reference.md][env-precedence] — settings precedence and env vars that can be set in the managed `env` block
- [CC-permissions-bypass-analysis.md][perm-bypass] — `disableBypassPermissionsMode`, `disableAutoMode` and other permission locks
- [CC-mods-function-hooks-analysis.md][mods] — managed hooks, marketplaces and the built-in guard
- [CC-monitoring-telemetry-analysis.md][telemetry-cost] — per-user and per-agent cost attribution
- [agentic-enterprise-os-landscape.md § Agent registries compared][registries] — agent registries across vendors

## Sources

| Source | Content |
|---|---|
| [Deploy managed settings][cc-managed] | Delivery channels, ranking, `managedSourcesBehavior`, drop-ins, `policyHelper`, `/status` and `claude doctor`, fail-closed keys, managed-only keys (read 2026-11-20) |
| [Managed MCP][cc-managed-mcp] | Policy patterns, `managed-mcp.json`, `managedMcpServers`, allow and deny matching, upgrade caveat (read 2026-12-11) |
| [Configure server-managed settings][cc-server-managed] | Plans and roles, group configurations, fetch and cache behavior, `forceRemoteSettingsRefresh`, limits (read 2026-11-20) |
| [Set up Claude Code for your organization][cc-admin-setup] | Admin checklist: what to enforce, usage visibility, verification (read 2026-11-20) |
| [Agent view][cc-agent-view] | `claude agents`, research preview, local background sessions, `disableAgentView` (read 2026-11-20) |
| [Inference hooks overview][hc-inference-hooks] | Help Center: Enterprise availability, Owner-only enablement, scope across products (read 2026-11-29) |
| [Inference hooks (platform docs)][pd-inference-hooks] | Events, verdicts, timeout, failure handling, rollout modes, limits (read 2026-11-29) |
| [Manage custom roles on Enterprise plans][hc-custom-roles] | Capabilities, admin permissions, precedence, additive roles (read 2026-11-29) |
| [Set up JIT or SCIM provisioning][hc-provisioning] | Provisioning modes, plan availability, group mappings (read 2026-11-29) |
| [How SCIM sync works][hc-scim-sync] | Sync triggers and preview (read 2026-11-29) |
| [Claude Code usage analytics][hc-analytics] | Usage and Value tabs, contribution metrics beta, requirements (read 2026-11-29) |
| [Claude Code FAQ][hc-cc-faq] | Dynamic-workflows controls and precedence (read 2026-11-29) |
| [anthropics/claude-code MDM examples][cc-mdm-examples] | Starter templates for Jamf, Iru, Intune and Group Policy |

[cc-managed]: https://code.claude.com/docs/en/managed-settings
[cc-managed-mcp]: https://code.claude.com/docs/en/managed-mcp
[cloud-sh]: ../ci-remote/CC-cloud-sessions-analysis.md#self-hosted-environments-setup-and-runner-reference
[cc-managed-where]: https://code.claude.com/docs/en/managed-settings#where-and-when-a-policy-applies
[cc-managed-every]: https://code.claude.com/docs/en/managed-settings#keys-read-from-every-admin-source
[cc-managed-only]: https://code.claude.com/docs/en/managed-settings#keys-only-a-managed-source-can-set
[cc-server-managed]: https://code.claude.com/docs/en/server-managed-settings
[cc-admin-setup]: https://code.claude.com/docs/en/admin-setup
[cc-agent-view]: https://code.claude.com/docs/en/agent-view
[cowork-enterprise]: ../plugins-ecosystem/CC-cowork-plugins-enterprise-analysis.md
[agent-identity]: ../../sdlc-lcm/agent-identity-auth-landscape.md
[cc-mdm-examples]: https://github.com/anthropics/claude-code/tree/main/examples/mdm
[hc-inference-hooks]: https://support.claude.com/en/articles/16059458-inference-hooks-overview
[pd-inference-hooks]: https://platform.claude.com/docs/en/manage-claude/inference-hooks
[hc-custom-roles]: https://support.claude.com/en/articles/13930452-manage-custom-roles-on-enterprise-plans
[hc-provisioning]: https://support.claude.com/en/articles/13133195-set-up-jit-or-scim-provisioning
[hc-scim-sync]: https://support.claude.com/en/articles/14499648-how-scim-sync-works-for-enterprise-organizations
[hc-analytics]: https://support.claude.com/en/articles/12157520-claude-code-usage-analytics
[hc-cc-faq]: https://support.claude.com/en/articles/12386420-claude-code-faq
[web-auth-compliance]: ../ci-remote/CC-web-auth-setup-analysis.md#compliance-api
[workflows-disable]: ../agents-skills/CC-dynamic-workflows-analysis.md#disabling
[env-precedence]: CC-env-vars-reference.md#configuration-methods
[perm-bypass]: ../sandboxing/CC-permissions-bypass-analysis.md
[mods]: ../plugins-ecosystem/CC-mods-function-hooks-analysis.md
[memory]: ../context-memory/CC-memory-system-analysis.md
[telemetry-cost]: CC-monitoring-telemetry-analysis.md#cost-attribution
[registries]: ../../non-cc/frameworks/agentic-enterprise-os-landscape.md#agent-registries-compared
