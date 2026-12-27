---
title: Agent Identity, Authentication & Personhood Landscape
purpose: Survey of how agents get identity and authorization, and how human-vs-agent is proven — the "who may act, and how is it proven" layer, distinct from CC-local runtime permissions.
created: 2026-07-08
updated: 2026-12-27
status: assess
---

The **identity / authorization / personhood** layer for agents: *who is allowed to act, on whose
authority, and how is human-vs-agent proven.* This is a different axis from two things already in the
corpus — **CC-local runtime permissions** (allow/deny/ask + OS sandbox, see
[../cc-native/sandboxing/CC-permissions-bypass-analysis.md](../cc-native/sandboxing/CC-permissions-bypass-analysis.md)
and [CC-sandboxing-analysis.md](../cc-native/sandboxing/CC-sandboxing-analysis.md)) and **CC's own
product auth** ([../cc-native/ci-remote/CC-web-auth-setup-analysis.md](../cc-native/ci-remote/CC-web-auth-setup-analysis.md))
— which answer "how does *Claude Code itself* authenticate," whereas this doc is "how do *agents in
general* get identity/authorization, and how is human-vs-agent distinguished."

It joins the security cluster: [agentic-ai-vulnerability-landscape.md](agentic-ai-vulnerability-landscape.md)
(vuln scoring/discovery), [ai-security-governance-analysis.md](ai-security-governance-analysis.md)
(governance frameworks), [mas-security-framework.md](mas-security-framework.md) (MAESTRO). It is also
the substrate under [../non-cc/protocols/agentic-payments-landscape.md](../non-cc/protocols/agentic-payments-landscape.md)
— x402 needs a payer identity; AP2's Mandates *are* the "authorize on behalf of a human" instance of
this topic.

Three axes structure the space (most 2026 systems combine them):

## 1. Authenticate the agent (agent as a first-class principal)

The agent has its own identity, independent of any human.

- **SPIFFE / SPIRE** — workload identity: SPIRE issues short-lived, auto-rotating **SVIDs** (X.509 or
  JWT) asserting "this workload, this context, this identity," independent of any OAuth session.
  Increasingly proposed as the substrate under agentic systems. [spiffe.io][spiffe].
- **Microsoft Entra Agent ID** (GA April 2026: Entra's what's-new page, April 2026 entry: "The Microsoft Entra Agent ID platform is now generally available." [whats-new][entra-whats-new], read 2026-12-03) — an agent identity is a "specialized identity construct built specifically for the unique requirements of AI agents", created from an agent identity blueprint; the page keeps it distinct from application identities, which it says are "typically represented as service principals" [agent identities][entra-agent-identities]
  in Entra ID (a genuine non-human identity that may also be "authorized to impersonate" a user);
  agents built in Azure AI Foundry / Copilot Studio auto-register. [learn.microsoft.com][entra].
  Foundry's current docs describe it as a specialised Entra identity type with a parent
  "blueprint" per agent; roles and tool authentication are in
  [microsoft-agent-stack-analysis.md § Roles, identity and licences](../non-cc/agents/microsoft-agent-stack-analysis.md#roles-identity-and-licences) (read 2026-11-20).
  Community checks of how a tenant configures agent identities and Copilot Studio agents (Maester) are in
  [microsoft-agent-stack-analysis.md § Checking agent configuration in a tenant](../non-cc/agents/microsoft-agent-stack-analysis.md#checking-agent-configuration-in-a-tenant-community-tools-2026-12-07).
- **ERC-8004 "Trustless Agents"** (Draft EIP) — on-chain Identity / Reputation / Validation registries
  (ERC-721 identity handle → off-chain agent registration JSON) for cross-org agent discovery/trust
  without pre-existing trust. Contracts deployed, EIP still Draft. [eips.ethereum.org][erc8004].
- **Agent Mesh** (`google/agentmesh`, formerly `google/sam`; Apache-2.0, 1,469★, created 2026-04-21,
  `gh api` 2026-11-26) — a private network for agents giving each node a verifiable identity, built on
  two stated principles: "Nothing is reachable by default" (a node exposes no services until
  configured, and policy grants are by service name rather than network address) and
  "Identity comes from your identity provider" (a node enrolls via an OIDC or bootstrap
  token; `agentmesh-control-plane` turns that into a short-lived, offline-verifiable credential
  bound to the node's key). `agentmesh-node` runs beside the agent for enrollment + local
  exposure, `agentmesh-router` relays nodes that cannot connect directly (NAT traversal), and
  `agentmesh-one` bundles control plane, router and web console for single-machine setups.
  Pre-1.0 per its own README, which also says it is not an officially supported Google product.
- **Cloud agent identities** — AWS AgentCore Identity (inbound JWT from any OIDC IdP, outbound OAuth
  credential vault; IAM Credential Broker, in preview, vaults outbound credentials for other AWS compute) and Google Cloud's Agent Identity (per-agent principal, GA 2026-04-22) are covered
  per cloud in [aws-agent-stack-analysis.md § Identity and IdP integration](../non-cc/agents/aws-agent-stack-analysis.md#identity-and-idp-integration)
  and [google-cloud-agent-stack-analysis.md § Identity and IdP integration](../non-cc/agents/google-cloud-agent-stack-analysis.md#identity-and-idp-integration).
  All six clouds side by side: [cloud-agent-platforms-landscape.md](../non-cc/infrastructure/cloud-agent-platforms-landscape.md).

## 2. Authorize the agent on behalf of a human (delegated, scoped, auditable)

- **MCP Authorization (OAuth 2.1)** — Model Context Protocol (MCP) servers act as OAuth 2.1 **resource servers** validating
  tokens from an external authorization server; MUST implement RFC 9728 (Protected Resource Metadata),
  PKCE mandatory. Delegated human authority, not a durable agent identity. [modelcontextprotocol.io][mcp-authz].
  Current revision (2026-07-28, re-checked 2026-10-24): "Authorization is **OPTIONAL** for MCP
  implementations"; clients "**MUST** implement Resource Indicators for OAuth 2.0 as defined in RFC
  8707", and servers "**MUST NOT** accept or transit any other tokens" — tokens are bound to the one
  server they were issued for. "Dynamic Client Registration is deprecated and retained for backwards
  compatibility" in favour of Client ID Metadata Documents. Anthropic's connector directory adds its
  own bar: "use OAuth 2.0 for authenticated services", and every tool carries a `title` and a
  `readOnlyHint` or `destructiveHint` ([submission requirements][claude-connector-submission]).
- **GitHub Apps acting for a user** — a user access token limits the app to what both the user and the app may do, and audit logs name the user with the app's token type; see the [GitHub platform doc](github-platform-capabilities-analysis.md#agent-surfaces) (read 2026-12-27).
- **Okta Cross-App Access (XAA) / Auth for GenAI** — an OAuth/OIDC extension using the IETF
  "Identity Assertion Authorization Grant" (ID-JAG); an enterprise IdP mediates agent-to-app and
  app-to-app connections, replacing long-lived API keys with real-time, revocable delegation + audit.
  [okta.com][xaa].
- **Google AP2 Mandates** — AP2's core primitive is the **Mandate**, a W3C Verifiable Credential;
  Intent → Cart → Payment Mandate chain, ECDSA/P-256-signed (unverified: the repo's docs/overview.md uses "Checkout Mandate" and "Payment Mandate" and does not mention these terms), cryptographically proving a purchase was
  human-authorized. A trust/authorization layer feeding [agentic payments](../non-cc/protocols/agentic-payments-landscape.md).
  [AP2 repo][ap2].

- **auth.md (WorkOS) — agent-initiated sign-up** — an open protocol (MIT-licensed repo `workos/auth.md`, created 2026-05-20, changelog at v0.6.0 dated 2026-06-10; not an IETF standard) in which a service hosts a Markdown file, typically at `/auth.md`, telling agents how to register on a user's behalf. Its `service_auth` path has the agent submit the user's email, after which the service confirms the human out of band with a claim ceremony that borrows its shape from RFC 8628 device authorization (link plus user code), and then issues the agent its own credentials; where an agent provider supports ID-JAG assertions (the grant Okta XAA above builds on), the service can accept those instead ([repo][authmd-repo], [site][authmd-site]; read 2026-12-13). Fly.io documents adopting it (changelog dated 2026-11-23): the agent registers with the user's email, the human confirms and enters a code, and the agent gets its own Fly.io and Sprites credentials that last 24 hours and renew for up to 30 days, scoped to the personal organization without member or billing changes; confirming creates an account if none exists ([Fly.io changelog][authmd-fly], [fly.io/auth.md][authmd-fly-file]; read 2026-12-13). The Fly.io blog gives only the 24-hour figure ([blog][fly-door]). Evidence level: spec and vendor adoption documented; other adopters not checked.

  WorkOS pairs the protocol with a hosted product, **Agent Auth** (AuthKit): an *agent blueprint* sets what an agent may do (who may invoke it, which permissions and connectors, how long access lasts), an *agent instance* is a blueprint made anonymous or bound to an organization or user, and an *agent session* is the revocable unit that issues refresh and short-lived access tokens. For a user-delegated agent the effective permissions are the overlap of the user's and the blueprint's. Availability (read 2026-12-16): the changelog (2026-09-02) calls Agent Auth early access and the docs banner says the same of agentauth.com, on request; the docs' table marks only Agent Blueprints (the harness-tools flow, for first-party agents) early access, and the auth.md free-form-chat flow (third-party agents) and the MCP connector flow generally available. The changelog says sessions can be revoked instantly, which is a vendor claim. The Agent Auth docs page does not describe audit logging; WorkOS's other docs were not searched for it ([docs][workos-agent-auth], [changelog][workos-agent-auth-cl]). Concept: the template is the permission ceiling and the session is the unit you revoke. Trajectory: the sign-up protocol (May to June 2026) came first, the identity product followed in September 2026; direction beyond that is unknown.

**Design lens: authorization when agents fan out.** A practitioner post by Johnny Watson (LinkedIn, 2026-11-10; opinion, no product named) argues that gateway-style governance (policy proxies, MCP gateways) assumes linear chains. Once a step fans out into parallel branches that act (update records, send messages, move money), every branch waits on one central service. The post names four costs: shared fate when that service slows or fails, bursts that size it for everyone's peak, tail latency at the join, and organisation or cloud boundaries with no shared gateway. Its example: if 1 in 100 governed calls times out, a run with 100 of them hits at least one 63% of the time (1 − 0.99¹⁰⁰ ≈ 0.63, which checks out). The proposed inversion: define policy centrally, let bounded authority travel with each branch and be verified locally at the consequential boundary, send evidence back off the critical path, and keep a central stop. It also names the costs this incurs: revocation within a bounded window, global limits such as a spend cap split across branches, and staged policy rollouts ([post][watson-fanout]). This is an argument, not a measured result; it fits the token-binding direction of the specs above (MCP's per-server tokens, Okta XAA's revocable delegation, AP2's signed mandates), which make authority portable and checkable at the edge.

## 3. Personhood & the bot-vs-authorized-agent distinction

As agents pass CAPTCHAs, sites need a stronger signal than behavioral heuristics.

- **World ID / World (Worldcoin)** — one-time in-person **Orb** (iris) enrollment yields a reusable,
  ZK "proof of human" (no biometric template revealed on reuse); ~40M signed up; "Orb Mini" targeted
  2026 (both unverified: not on the cited page). Explicitly framed against the agent era eroding anti-bot defenses. [world.org][worldid].
- **Humanity Protocol** — palm-vein biometric → "Proof-of-Trust"; zkProofer on-chain verification, no
  central raw-biometric storage; Mastercard partnership (palm-vein and Mastercard unverified: not on the linked homepage). ⚠️ Per Biometric Update (Feb 2026) it has
  pivoted *messaging* away from "proof-of-personhood" while keeping the tech — a moving target.
  [docs.humanity.org][humanity].
- **Cloudflare Web Bot Auth / signed agents** — built on **HTTP Message Signatures** (RFC 9421, a
  Proposed Standard, Feb 2024); the key-directory and architecture documents are IETF Internet-Drafts: an operator publishes a public key at a well-known URL
  (e.g. `anthropic.com/.well-known/http-message-signatures-directory` (unverified: the cited Cloudflare post gives no path)); requests are signed per-origin
  and verified server-side — cryptographic proof of *which* bot, replacing spoofable UA/IP. AWS WAF
  added support Nov 2025 (unverified: not in the cited post); OpenAI signs Operator requests this way. [blog.cloudflare.com][webbotauth]. Crawler-side detail and a dated vendor table: [web-scraping-extraction-landscape.md § Agent Identity and Vendor Handling](../non-cc/infrastructure/web-scraping-extraction-landscape.md#agent-identity-and-vendor-handling); publisher side: [ai-crawlers-discoverability-landscape.md](../non-cc/infrastructure/ai-crawlers-discoverability-landscape.md).
- **Visa Trusted Agent Protocol (TAP)** — Visa's version of the same idea for commerce: introduced
  2025-10-14 and "available today in the Visa Developer Center and GitHub" (press release), built on "cryptographic
  standards (RFC9421)" (per the overview page; the press release only says it builds on the HTTP Message Signature standard) so merchants can tell legitimate agents from bots
  ([announcement][visa-tap-release] · [overview][visa-tap-overview] · sample
  [visa/trusted-agent-protocol][visa-tap-repo]). Identity, not payment — the payment side is in
  [agentic-payments-landscape.md § Card networks](../non-cc/protocols/agentic-payments-landscape.md#card-networks-visa-and-mastercard).
- **Pay-or-authenticate (pay-per-crawl)** — repurposes HTTP 402: a crawler should identify itself with Web Bot Auth signature headers and either **pay** or receive a 402 with pricing — a literal fusion of the identity and payment axes.
  [blog.cloudflare.com][paypercrawl].

## One-time / just-in-time permissions

- **Zero Standing Privileges / JIT access** — no standing privileged credentials; access (and, for
  agents, sometimes the identity itself) is provisioned at task start, scoped, and auto-revoked at
  completion. [beyondtrust.com][jit].
- **Human-in-the-loop approval gates** — HumanLayer's approval-gate SDK (12-Factor Agents "Factor 7"; no PyPI release since 2025-06)
  is already cited in [mas-design-principles.md](mas-design-principles.md).
- **Claude Code's permission model** (local reference anchor, *not* an instance of the above) —
  per-tool-call allow / ask / deny, evaluated deny → ask → allow, managed via `/permissions` and
  `.claude/settings.json`. A single-vendor, local, pre-configured rule-gate — no external IdP, no token
  exchange, no cross-org delegation. [code.claude.com][cc-perms].

## Credential hygiene and detection for non-human identities

Section 1 covers how an agent gets a good identity; this section covers the evidence that long-lived
machine credentials are what attackers take, and what a defender can watch for. NHI = non-human
identity (service accounts, API tokens, keys). Attack evidence is in
[agentic-ai-vulnerability-landscape.md § ARTEX seen in the wild](agentic-ai-vulnerability-landscape.md#artex-seen-in-the-wild).

- **Secrets in MCP configs (vendor report, public-GitHub scope).** GitGuardian's State of Secrets
  Sprawl 2026 blog post (published 2026-03-17) says it found 24,008 unique secrets in MCP-related
  configuration files "across public GitHub", of which 2,117 were valid, which it puts at 8.8% of
  MCP-related findings (read 2026-12-14). It attributes part of this to popular MCP setup guides that
  put API keys directly in config files, command-line arguments or connection strings. We read the blog
  post, not the full report, so GitGuardian's methodology for these counts is unchecked. Same post:
  28.65 million new hardcoded secrets in public GitHub commits in 2025 (up 34%), internal repositories
  about six times more likely than public ones to hold hardcoded secrets, and above 64% of credentials
  valid in 2022 still valid when retested in January 2026.
- **Government guidance: short-lived, task-scoped.** The FBI's Public Service Announcement
  [I-120526-PSA][fbi-psa] (2026-12-05) says adversaries bypass malware to hijack non-human identities,
  service accounts and API tokens, and recommends replacing permanent, open-ended machine credentials
  with "short-lived tokens with tight, task-specific permissions". It also says any internal system
  that reads untrusted external input must be "architecturally barred from initiating payments,
  modifying records, or changing system settings without human validation", which ties this doc to
  [agentic-payments-landscape.md](../non-cc/protocols/agentic-payments-landscape.md).
- **Incident lessons (victim report).** Bitrise's [ARTEX incident report][bitrise] (v1.7, 2026-11-19)
  reports a dormant test account (created 2018, unused since 2022, no two-factor authentication) as the entry point, and
  a 2022 organization-wide infrastructure key that reached 502 cloud projects. Its recommendations
  include restricting and alerting on reads of infrastructure-state and key-material objects by
  anything other than the pipeline identity, preferring short-lived workload identity over long-lived
  keys in state and CI secrets, and turning on read audit logging for secret managers.
- **Detection content (maturity: new, single vendor).** ThreatDefence's
  [agentic-attack-detections][td] repository (MIT, created 2026-11-20, 2,096 stars, commit
  `093444b`, read 2026-12-14) is Sentinel-first detection content for agent attack frameworks; it does
  not claim production use. Pieces relevant to NHI abuse:
  - A [Sigma correlation][td-kv] flags one application identity reading 20 or more secret versions in an hour (status experimental);
    its description cites a stolen deployment credential that read over a hundred versions in 25 minutes.
  - A [Sentinel analytics rule][td-3t] fires when three or more different alert rules and three or more
    ATT&CK tactics hit one host, account or address within 15 minutes; it reads `SecurityAlert`, so it
    needs no framework name, but it can only be as good as the tactics tagged on the rules feeding it.
    The repo's fixtures expect no alert when the same three alerts spread over two hours.
  - Optional [decoy credentials][td-decoys], for example an AWS IAM user whose policy denies everything,
    so any call made with the key, even the identity check key scanners use, is a signal.
  - Gap, still open: [issue 97][td-97] (opened 2026-12-09) says nothing in the repo reads
    model-invocation logs, so misuse of an organization's own model access (LLMjacking) is not covered.

*Trajectory:* guidance is converging on three controls for machine credentials: no standing
credentials (short-lived, task-scoped), no unaudited reads of the stores that hold them, and decoys or
behavior-chain rules that fire on use rather than on a known indicator. Related terms: just-in-time
access (below), SPIFFE short-lived identities (section 1).

## Takeaways

- **Two questions, often conflated:** *authenticate the agent* (SPIFFE, Entra Agent ID, ERC-8004) vs
  *authorize it for a human* (MCP-OAuth, XAA, AP2 Mandates). Pick the axis a given standard actually
  addresses before comparing.
- **Personhood is now infrastructure, not research:** World ID's scale + Cloudflare's Sept-15-2026
  default bot policy (unverified: no source cited) give the human-vs-agent line real commercial/legal weight.
- **Identity underpins payments:** AP2 Mandates and x402 payer identities make this doc a prerequisite
  read for [../non-cc/protocols/agentic-payments-landscape.md](../non-cc/protocols/agentic-payments-landscape.md).
- **Assess:** standards are early and fragmented (OAuth-vs-workload-identity-vs-onchain), several EIPs
  Draft, one vendor already rebranding. Track MCP-OAuth, Entra Agent ID, and Web Bot Auth adoption.

## Not included

Entries removed under the [pruning rule](../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| Privado ID "Know Your Agent" | Fails criterion 1 (not publicly available): the vendor's own post (2026-01-21) says KYA is "currently available under private access" to selected customers and partners, with its SDK by request; one named adopter (Billions), vendor-stated. Reassess: public availability | 2026-11-22 | <https://www.privado.id/blog/privado-know-your-agent> |

## Sources

| Source | Content |
|---|---|
| [Johnny Watson, "Your agents can fan out. Can their authority?" (LinkedIn, 2026-11-10)][watson-fanout] | Opinion: governance for parallel agent branches; costs of central gateways |
| [SPIFFE/SPIRE][spiffe] | Workload identity (SVIDs) |
| [Microsoft Entra Agent ID][entra] | Agent identity platform overview |
| [Entra what's new][entra-whats-new] | Agent ID platform GA, April 2026 entry (read 2026-12-03) |
| [What are agent identities][entra-agent-identities] | Agent identity as a specialised construct from blueprints, distinct from service principals (ms.date 2026-11-05, read 2026-12-03) |
| [ERC-8004][erc8004] | On-chain trustless-agent identity/reputation (Draft) |
| [Agent Mesh][sam] (`google/agentmesh`) | P2P agent-network identity/discovery; 1,469★, Apache-2.0, `gh api` 2026-11-26 |
| [MCP Authorization][mcp-authz] | OAuth 2.1 resource-server model |
| [Okta Cross-App Access][xaa] | ID-JAG delegated agent authorization |
| [Google AP2 spec][ap2] | Mandate (W3C VC) authorization chain |
| [World ID][worldid] · [Humanity Protocol][humanity] | Proof-of-personhood credentials |
| [Cloudflare Web Bot Auth][webbotauth] · [pay-per-crawl][paypercrawl] | Signed agents; 402+auth fusion |
| [Visa TAP release][visa-tap-release] · [overview][visa-tap-overview] · [repo][visa-tap-repo] | Visa's RFC 9421 signed-agent protocol (verified 2026-10-22) |
| [Claude connector submission][claude-connector-submission] | Directory OAuth and tool-annotation requirements (checked 2026-10-24) |
| [WorkOS Agent Auth docs][workos-agent-auth] · [changelog][workos-agent-auth-cl] | Agent blueprints, instances, revocable sessions; early access per the changelog, split by flow in the docs (read 2026-12-16) |
| [auth.md repo][authmd-repo] · [site][authmd-site] | WorkOS agent-registration protocol: MIT, v0.6.0 changelog (read 2026-12-13) |
| [Fly.io auth.md changelog][authmd-fly] · [fly.io/auth.md][authmd-fly-file] · [blog][fly-door] | Fly.io adoption: flow, credential lifetime, scope (read 2026-12-13) |
| [GitGuardian State of Secrets Sprawl 2026][gg] | MCP-config secret counts, scope as GitGuardian words it (blog post, read 2026-12-14) |
| [FBI PSA I-120526-PSA][fbi-psa] | NHI hijack and short-lived-token guidance (read 2026-12-14) |
| [Bitrise ARTEX incident report][bitrise] | Victim account: dormant account, long-lived keys, state-as-vault lesson (read 2026-12-14) |
| [ThreatDefence agentic-attack-detections][td] · [Key Vault rule][td-kv] · [three-tactics rule][td-3t] · [decoys][td-decoys] · [issue 97][td-97] | Detection content, pinned to commit `093444b` (read 2026-12-14) |
| [JIT / ZSP][jit] · [CC permissions][cc-perms] | Ephemeral perms; CC local rule-gate anchor |

[spiffe]: https://spiffe.io/docs/latest/spire-about/spire-concepts/
[entra]: https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id
[entra-whats-new]: https://learn.microsoft.com/en-us/entra/fundamentals/whats-new
[entra-agent-identities]: https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities
[erc8004]: https://eips.ethereum.org/EIPS/eip-8004
[sam]: https://github.com/google/agentmesh
[mcp-authz]: https://modelcontextprotocol.io/specification/latest/basic/authorization
[visa-tap-release]: https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.21716.html
[visa-tap-overview]: https://developer.visa.com/capabilities/trusted-agent-protocol/overview
[visa-tap-repo]: https://github.com/visa/trusted-agent-protocol
[claude-connector-submission]: https://claude.com/docs/connectors/building/submission
[xaa]: https://developer.okta.com/blog/2025/09/03/cross-app-access
[ap2]: https://github.com/google-agentic-commerce/AP2
[worldid]: https://world.org/world-id
[humanity]: https://www.humanity.org/
[webbotauth]: https://blog.cloudflare.com/web-bot-auth/
[paypercrawl]: https://blog.cloudflare.com/introducing-pay-per-crawl/
[authmd-repo]: https://github.com/workos/auth.md
[authmd-site]: https://workos.com/auth-md
[workos-agent-auth]: https://workos.com/docs/agent-auth
[workos-agent-auth-cl]: https://workos.com/changelog/agent-auth
[authmd-fly]: https://fly.io/changelog/agent-accounts-auth-md/
[authmd-fly-file]: https://fly.io/auth.md
[fly-door]: https://fly.io/blog/holding-the-door-for-agents/
[gg]: https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/
[fbi-psa]: https://www.ic3.gov/PSA/2026/PSA261205
[bitrise]: https://bitrise.io/artex-incident-report
[td]: https://github.com/ThreatDefence/agentic-attack-detections/tree/093444bd19d47a5a67033aa00006c108be46ece2
[td-kv]: https://github.com/ThreatDefence/agentic-attack-detections/blob/093444bd19d47a5a67033aa00006c108be46ece2/general/sigma/correlations/azure_keyvault_secret_harvest.yml
[td-3t]: https://github.com/ThreatDefence/agentic-attack-detections/blob/093444bd19d47a5a67033aa00006c108be46ece2/behaviors/sentinel/analytics/three-attack-tactics-on-one-entity-in-15-minutes.yaml
[td-decoys]: https://github.com/ThreatDefence/agentic-attack-detections/blob/093444bd19d47a5a67033aa00006c108be46ece2/decoys/README.md
[td-97]: https://github.com/ThreatDefence/agentic-attack-detections/issues/97
[jit]: https://www.beyondtrust.com/resources/glossary/just-in-time-access
[cc-perms]: https://code.claude.com/docs/en/permissions
[watson-fanout]: https://www.linkedin.com/posts/johnny-watson-39890a8_your-agents-can-fan-out-can-their-authority-share-7525809949105459200-nHK8/
