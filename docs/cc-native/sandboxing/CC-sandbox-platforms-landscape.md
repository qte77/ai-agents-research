---
title: CC Sandbox Platforms Landscape
source: https://github.com/opensandbox-group/OpenSandbox
purpose: Comparison of external sandbox platforms for AI agent code execution — self-hosted and cloud options that complement or replace CC's built-in sandboxing.
created: 2026-03-08
updated: 2026-12-27
status: research
---

## Problem Statement

CC's built-in sandboxing (bubblewrap/Seatbelt) enforces filesystem and network
isolation on the local machine. This is sufficient for single-developer, local-first
workflows. But when AI agent workloads need cloud execution, multi-tenant isolation,
persistent state, or stronger security boundaries (gVisor, Firecracker microVMs),
external sandbox platforms fill the gap.

This document compares platforms for running AI-generated code in isolated
environments — from self-hosted open-source to managed cloud services.

## Platform Comparison

| Aspect | CC Built-in | `sandbox-runtime` | OpenSandbox (Alibaba) | E2B | Sprites.dev (fly.io) | Daytona |
| ------ | ----------- | ------------------ | --------------------- | --- | -------------------- | ------- |
| **Type** | Local (OS-level) | Local (npm package) | Self-hosted (Docker/K8s) | Cloud SaaS | Cloud SaaS | Cloud / self-hosted |
| **Isolation** | bubblewrap (Linux), Seatbelt (macOS) | Same as CC built-in | gVisor, Kata, Firecracker | Firecracker microVM | Firecracker microVM | Container (optional enhanced) |
| **Cold start** | N/A (local process) | N/A | <800ms | ~150ms (unverified) | 1-2s (cold), <1s (warm) | Fast (container) |
| **State** | N/A | N/A | Ephemeral | Up to 24h per run on Pro (1h on Hobby); pause/resume preserves full state | Persistent + checkpoint/restore ("about a second" per fly.io; restore time not stated) | Stateful |
| **Storage** | Local filesystem | Local filesystem | Container volumes | Ephemeral per session | 100GB persistent NVMe; Sprites 2.0: durable disk up to 1 TB plus up to 100 GB of scratch disk reset on each cold start | Persistent |
| **SDKs** | N/A (settings config) | npm CLI | Python, JS/TS, Java/Kotlin, C#/.NET, Go | Python, JS/TS | REST API | Python, JS/TS |
| **CC integration** | Native | npm package | Documented | Via SDK | Via API | Via SDK |
| **License** | Proprietary (CC) | Open source | Apache 2.0 | Open source (core) | Proprietary | Closed source (legacy OSS repo archived) |
| **Pricing** | Free (with CC) | Free | Free (self-hosted) | Per-second (BYOC available, unverified) | $0.0385/CPU-hr, $0.021875/GB-hr; warm and cold Sprites not billed for compute (checked 2026-11-26); Free plan with 3 Sprites and $5 of usage a month (read 2026-12-13) | Usage-based |
| **GPU support** | N/A | N/A | Via K8s | No | No (CPU-only; use Fly Machines for GPU) | Yes |

### Agent Substrate (Google, CNCF Sandbox)

Not to be confused with this corpus's [Agent Substrate Rubric](../../sdlc-lcm/agent-substrate-rubric.md), which scores memory, context and harness artifacts.

Not a column above because its model differs (stateful "actors" on Kubernetes, not per-session sandboxes). [agent-substrate/substrate][substrate-gh]: Apache-2.0 (repo licence field), 9,218★, v1.1.0 on 2026-12-15 (`gh api`, read 2026-12-22). The v1.1.0 notes list IPv6 actor networking, more egress options (RFC 8693 token exchange, client-certificate injection, custom CA bundles), newer Kata and gVisor defaults with the older gVisor configs disabled for security fixes, and a worker egress NetworkPolicy that is a breaking change on upgrade (release notes, read 2026-12-22). The [Google Open Source blog][substrate-blog] (2026-11-05) says Google Cloud is donating Agent Substrate and gVisor to the CNCF in Sandbox status. The vote passed on 2026-09-28 ([CNCF section](../../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#9-cncf-hosted-projects-and-programs-for-agents), read 2026-12-16).

- **Isolation (README, documented).** Every actor runs in a gVisor (`runsc`) or Cloud Hypervisor microVM sandbox; plain Linux containers are not supported. Default-deny networking, a per-actor SPIFFE X.509 identity, and an egress gateway that injects credentials so the sandbox holds none; the gateway is replaceable with your own policy engine (read 2026-12-04).
- **Statefulness.** Many stateful actors are multiplexed onto a pool of warm workers, and idle actors are snapshotted (README, read 2026-12-04).
- **Hosts** Claude Code, Codex, ADK, LangChain and sandboxed MCP servers per the README; [kagent](../../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md) runs on it.
- **Vendor performance claims, not independently reproduced:** "10x higher density than standard containers" and 10x-30x oversubscription (README, read 2026-12-04).

## Platform Details

### CC Built-in Sandboxing

Already analyzed in [CC-sandboxing-analysis.md](CC-sandboxing-analysis.md). OS-level
enforcement via bubblewrap (Linux/WSL2) or Seatbelt (macOS). Zero-cost, zero-setup
on macOS; requires `apt install bubblewrap socat` on Linux. Sufficient for
local-first workflows.

The standalone `@anthropic-ai/sandbox-runtime` npm package extends this
outside CC (e.g., for Model Context Protocol (MCP) servers). Same isolation primitives, different
entry point.

### OpenSandbox (Alibaba)

Open-sourced March 2026 under Apache 2.0. ~17.9k GitHub stars (checked 2026-11-26); the repo now lives under the `opensandbox-group` org (the old `alibaba/OpenSandbox` URL redirects), and the Alibaba attribution comes from the March 2026 announcement
([source][opensandbox-gh]).

**Architecture** — four-layer modular stack ([source][opensandbox-gh]):

1. **SDKs Layer** — Python, JS/TS, Java/Kotlin, C#/.NET, Go clients
2. **Specs Layer** — Sandbox Protocol defining lifecycle + execution APIs
3. **Runtime Layer** — Docker (local/small) or Kubernetes (distributed)
4. **Sandbox Instances** — FastAPI lifecycle server + Go execution daemon (`execd`)
   with Jupyter kernels for stateful code execution

**Security model** — `runc` containers by default, with stronger OCI runtimes as an option on Docker
and Kubernetes (read 2026-12-27, [secure-container guide][opensandbox-secure]):

- **gVisor** (`runsc`) — intercepts syscalls at kernel boundary (stronger than containers,
  lighter than VMs)
- **Kata Containers** — lightweight VMs for hardware-level isolation, on QEMU, Cloud Hypervisor or
  Firecracker
- **Fast Sandbox** — a separate Kubernetes backend with native Firecracker microVMs (same hypervisor as
  E2B/Sprites)

**Documented integrations**: Claude Code, Gemini CLI, OpenAI Codex, LangGraph,
Google ADK, Playwright, VNC desktop environments ([source][opensandbox-gh]).

**Roadmap**: Connection pooling, persistent volumes, local lightweight variant,
K8s Helm charts ([source][opensandbox-gh]).

**When to use**: Self-hosted sandbox infrastructure with no vendor lock-in. Strong
fit when you need Kubernetes-scale agent execution, multiple SDK languages, or
gVisor-level isolation without paying per-minute cloud fees.

### E2B

Cloud-managed Firecracker microVMs for ephemeral AI code execution
([source][e2b]).

**Key characteristics**:

- ~150ms cold starts — fastest in class (unverified; no cold-start figure on the sandbox docs page)
- Session-scoped by default — designed for per-run execution; a sandbox can be paused and resumed, which preserves its full state indefinitely (checked 2026-11-26)
- Sandboxes run up to 24 hours on Pro and 1 hour on Hobby
- Custom templates define starting environment (packages, config, files)
- BYOC (Bring Your Own Cloud) on AWS for enterprise/VPC requirements (unverified)
- Python and JS/TS SDKs

**Lifecycle**: `Sandbox.create()` → `sandbox.commands.run()` → sandbox auto-destroys
([source][e2b-docs]).

**Limitation**: Rate limits can constrain high-parallelism workloads. No persistent
state between sessions — every run starts fresh (or from a template).

**When to use**: Quick, disposable code execution where you need fast cold starts
and don't need state persistence. Good for evaluation pipelines where each run is
independent.

### Sprites.dev (fly.io)

Stateful sandbox environments with checkpoint/restore, launched January 2026
([source][sprites], [source][sprites-simon]).

**Key differentiator** — statefulness. Unlike E2B's ephemeral model, Sprites
maintain full filesystem state between executions:

- 100GB persistent NVMe-backed storage (object storage with NVMe read-through cache); up to 1 TB on Sprites 2.0
- Checkpoints snapshot the whole filesystem "in about a second" per fly.io (checked 2026-11-26); the earlier ~300ms restore figure is unverified
- Idle hibernation with automatic wake-up (no charges when idle)
- Pre-installed packages, services, and policies survive checkpoints

**Sprites 2.0** (generally available 2026-12-15, read 2026-12-27) rebuilt the platform on a new
orchestrator and new storage: a Sprite is no longer tied to one server, and its disk follows it to
wherever it starts ([changelog][sprites2-ga], [blog][sprites2-blog]). Organizations that already use Sprites
keep creating Sprites 1 until an admin turns Sprites 2 on in settings; new ones start on Sprites 2
([docs][sprites2-docs]). Additions:

- Forking: checkpoint a configured Sprite and fork any number of independent Sprites from it
- Named TCP services that other Sprites reach through a service grant matched by label; a Sprite wakes
  on an incoming connection
- A Fly connector that reaches Fly Machines and Managed Postgres at their private addresses, scoped
  down to a single app or database
- SSH access (`ssh <org>@sprites.dev`) with SCP, SFTP, rsync and Git; scheduled runs (Automations,
  written like cron jobs); full systemd, with Docker installable through apt; Sprites from a custom image
- Guardrails: outbound rules by host, path and HTTP method, enforced on the host outside the VM, with
  blocked attempts logged; a per-Sprite spend limit (`fly sprites spend-limit set`) that stops the Sprite

While a Sprite runs, Fly bills the CPU it uses and, up to 16 GB, the memory it actually uses; larger
Sprites are billed for the memory they reserve ([changelog][sprites2-ga]).

**Pricing**: $0.0385/CPU-hour, $0.021875/GB-hour memory, hot storage $0.000683/GB-hour
(awake) and cold storage $0.000027/GB-hour. The page's 4-hour Claude Code example costs
$0.23; warm and cold Sprites are not billed for compute, and storage used is billed
(checked 2026-11-26) ([source][sprites]).

**Free plan and connectors** (Fly.io pricing page and changelog dated 2026-11-23, read 2026-12-13): the Free plan includes USD 5 of usage a month and up to 3 Machines and 3 Sprites, one user, community support, and requires a card ([pricing][sprites-pricing], [changelog][sprites-free]); the pricing page also offers USD 1 of starter credit without a card until a card is added. Once usage reaches USD 5 in a month, the org moves to Pay As You Go rather than shutting off ([changelog][sprites-free]). On 2026-12-16 Pay As You Go was renamed Developer with rates and limits unchanged, and a Team plan was added at USD 250 a month with USD 150 of usage credit, up to 2,500 Machines and 2,500 Sprites, and standard support ([changelog][fly-team]; read 2026-12-27). An org with no card can instead run on agent-bought credit under the Agent Plan ([changelog][fly-agent-plan]; see the payments example linked below). Sprites connectors give a Sprite access to external APIs through the Sprites API gateway, with the provider credentials kept outside the Sprite; availability varies by organization during rollout ([ecosystem][sprites-eco]). An agent can run `sprite-env connectors find <name>` to learn whether a connector is connected, restricted, available (with a setup link for the human) or none before it asks for a credential ([changelog][sprites-find]). Connectors added in December include Google apps for a single user's account ([changelog][sprites-google]) and Statsig ([changelog][sprites-xmas]) (read 2026-12-27). The Link connector lets an agent pay with a card the human approves in Link (described in [agentic-payments-landscape.md § Example: Fly.io credit top-up](../../non-cc/protocols/agentic-payments-landscape.md#example-flyio-credit-top-up-mpp-over-402-approved-in-link)); for it the gateway forwards only the routes for requesting and collecting a payment ([changelog][sprites-link]).

**AI agent integration**: `/.sprite/llm.txt` teaches Claude how Sprites works
(port opening, checkpoints). Pre-installed skills for self-management
([source][sprites]).

**Limitations**: CPU-only (GPUs require Fly Machines with Docker); fly.io infrastructure only
([source][sprites-medium]). The single VM size described there predates Sprites 2.0, whose docs list a
default of 8 CPUs, 8 GB and 100 GB of disk, a maximum of 16 vCPUs and 32 GB, and a durable root disk of
up to 1 TB. At launch Sprites 2.0
runs only in Virginia (iad) and is not yet covered by Fly's SOC 2 report or EU data processing terms, and
a Sprite above 16 GB can stop but cannot suspend its memory ([docs][sprites2-docs]; read 2026-12-27).

**When to use**: Long-running agent sessions that need warm environments between
runs (node_modules, databases, tool configs). The checkpoint/restore model avoids
E2B's "rebuild everything each session" overhead.

### Daytona

Pivoted to AI code execution in 2026. Container-based with optional enhanced
isolation. Moved its production codebase to closed source as of 2026-06-11,
citing AI-assisted vulnerability discovery risk; the original open-source repo
stays public but is archived (last push 2026-07-24, checked 2026-11-26), receiving no further updates or releases
([source][daytona], [source][daytona-closed]).

Less relevant for CC-specific workflows but included for completeness in the
landscape.

### Blaxel

Cloud platform offering isolated microVMs for AI agent code execution that "boot in
milliseconds and resume in ~25ms" ([source][blaxel]).

**Key characteristics**:

- One dedicated microVM per agent; root filesystem in memory, wiped on destroy
  ([source][blaxel])
- Auto-suspends when idle, resumes in ~25ms, with "$0 compute costs on standby"
  ([source][blaxel-pricing])
- Persistent state via a distributed filesystem ("Agent Drive") and block-storage
  volumes, held for as long as needed ([source][blaxel])
- Outbound firewalling, static IPs, proxy routing, model gateways ([source][blaxel])
- TypeScript, Python, and Go SDKs ([source][blaxel-docs])

**Pricing**: free tier of $200 credit and 10 concurrent sandboxes; usage-based beyond
that at $0.0000115/GB RAM-second active compute, $0.20/GB-month snapshot storage,
$0.045/GB-month image storage; paid tiers raise the sandbox limit to 100,000+
([source][blaxel-pricing]). License and open-source status are not stated on the
public site.

**When to use**: Bursty or long-idle agent workloads that need fast resume without
standby cost — between E2B's ephemeral model and Sprites' always-warm persistence.

### forkd (now sandstorm)

Renamed to `deeplethe/sandstorm`. The current release is v0.6.0 (2026-11-01), whose README makes gVisor the default backend, with Firecracker chosen node by node, and reports 126ms for 1 clone, 1.7s for 100 clones and a 30ms snapshot (checked 2026-11-26). The details below are v0.5.3-only: they were verified on 2026-09-24, before the rename, and the source
link points at the v0.5.3 tag they match.

Firecracker microVM sandbox runtime built for AI agent fan-out: spawning many
isolated children from one warmed parent snapshot via copy-on-write memory sharing
([source][forkd]).

**Key characteristics** (per the repository README and GitHub metadata, verified
2026-09-24):

- README reports forking 100 microVMs in ~101ms from a warm parent, versus 759ms
  for a raw Firecracker cold boot — self-reported benchmark ([source][forkd])
- BRANCH capability pauses a running sandbox and resumes a snapshot in ~150ms; v0.4
  adds a live BRANCH with a sub-50ms pause window ([source][forkd])
- v0.5 diff-snapshot chains stack layered snapshots (e.g. numpy, pandas, scikit-learn)
  without duplicating base images ([source][forkd])
- Per-child KVM isolation, network namespaces, cgroup memory limits; REST API plus
  Python/TypeScript SDKs ([source][forkd])
- Apache-2.0, Rust, ~5.6k stars (checked 2026-11-26) ([source][forkd])

**Maturity** (v0.5.3-only; the v0.6.0 README has no Alpha wording): Alpha. README states core functionality is "in place and exercised by
25 unit + integration tests" but on-disk formats and API shapes may change before
1.0; multi-node scheduling and third-party security audits are gaps
([source][forkd]).

**When to use**: High-parallelism agent fan-out from a common warm base — maps to
this repo's Fork-Join Parallelism pattern; see
[CC-agentic-harness-patterns-analysis.md](../agents-skills/CC-agentic-harness-patterns-analysis.md#8-fork-join-parallelism).

### Pydantic Monty

A different category from the platforms above: a sandboxed Python interpreter written in Rust
for code a model writes, not a container or microVM ([README][monty-gh]). Open-source Monty
is MIT-licensed (LICENSE file; 9,241 stars; v1.7.0, 2026-11-24; `gh api`, read 2026-12-04) and
installs as a Python, JavaScript/TypeScript or Rust package. The same sandbox is also offered
as a paid server behind a gRPC stream ("Commercial Support").

**Key characteristics** (README, read 2026-12-04):

- Runs a subset of Python 3.14 ([limitations][monty-docs]); the sandbox has no filesystem,
  environment variables or network, and reaches the host only through functions and mounts the
  caller passes in.
- Start-up: the README says a new sandbox takes under 1 ms from a running pool (about 2 ms
  for Commercial Support), against about 1,500 ms for a sandbox service. Vendor-reported
  figures; not independently reproduced.
- Pydantic AI uses it to run Code Mode (model writes code that calls tools).

**When to use**: Short model-written scripts that only call host-provided functions, where
container or microVM start-up dominates. It is not a substitute for the platforms above when
the agent needs a full OS, arbitrary packages or a shell; its isolation claim comes from the
vendor's README, not an independent audit.

## Ephemeral vs Stateful: The Core Tradeoff

| Model | Platforms | Pros | Cons |
| ----- | --------- | ---- | ---- |
| **Ephemeral** | E2B, OpenSandbox | Clean slate every run; no state leakage; simple mental model | Rebuild cost (packages, config) per session; no cross-session memory |
| **Stateful** | Sprites, Daytona | Warm environments; fast resume; lower per-session cost | State management complexity; potential for drift; storage costs |
| **Local** | CC built-in, sandbox-runtime | Zero network latency; full local config; no cloud cost | Single machine; no cloud scale; no multi-tenant isolation |

## Decision Rule

```text
Need cloud execution?
├── No → CC built-in sandboxing (free, sufficient for local-first)
└── Yes
    ├── Need self-hosted / no vendor lock-in?
    │   └── OpenSandbox (Apache 2.0, Docker/K8s, gVisor)
    ├── Need fast ephemeral runs (eval pipelines, one-shot code)?
    │   └── E2B (150ms cold start, session-scoped)
    ├── Need persistent state between sessions (dev environments)?
    │   └── Sprites.dev (checkpoint/restore, idle billing)
    └── Need GPU?
        └── Fly Machines (Docker) or Modal (autoscaling)
```

## Defending Code Reference Harness: gVisor Pattern

**Source**: [anthropics/defending-code-reference-harness][dcrh] — [agent-sandbox.md][dcrh-sandbox]

The `bin/vp-sandboxed` pattern: each pipeline agent (`claude -p` process) runs inside a dedicated gVisor container alongside the target binary, on a `vp-internal` Docker network with no internet access. A sidecar proxy forwards traffic only to `api.anthropic.com:443` (overridable via `VP_EGRESS_ALLOW`). The wrapper refuses to execute unless gVisor and the proxy are verified active, preventing accidental unsandboxed runs.

This is a first-party Anthropic reference for applying gVisor to CC-driven security pipelines — distinct from the general-purpose platforms above. See [CC-agentic-harness-patterns-analysis.md](../agents-skills/CC-agentic-harness-patterns-analysis.md#security-domain-application-defending-code-reference-harness) for the full pipeline context.

[dcrh]: https://github.com/anthropics/defending-code-reference-harness
[dcrh-sandbox]: https://github.com/anthropics/defending-code-reference-harness/blob/main/docs/agent-sandbox.md

## Relationship to CC Sandboxing

CC's built-in sandboxing and these platforms solve **different problems**:

- **CC sandboxing** = enforcement layer (what can an agent do on your machine?)
- **External platforms** = execution layer (where does the agent run?)

They compose: you can run CC locally with bubblewrap sandboxing, or run CC
inside an OpenSandbox/E2B/Sprites environment that provides its own
isolation. The external
platform's isolation is additive — it doesn't replace CC's permission model.

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter).

| Name | Reason | Date | Link |
| ---- | ------ | ---- | ---- |
| Maritime | Criterion 3: no named independent users, funding or independent measurement at the vendor's own pages; timings are self-reported (checked 2026-11-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://maritime.sh> |
| Ephemora Cell | Criterion 3: no stated users, stars or measured result; one PyPI maintainer (latest release 1.1.0, 2026-10-05) and the cited source repository returns 404 (`gh api` 2026-11-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://pypi.org/project/ephemora-cell/> |

## References

- [Agent Substrate (GitHub)][substrate-gh]
- [Google Open Source blog: sandboxing untrusted AI agents][substrate-blog]
- [Blaxel][blaxel]
- [Blaxel pricing][blaxel-pricing]
- [sandstorm, formerly forkd (GitHub)][forkd]
- [OpenSandbox GitHub][opensandbox-gh]
- OpenSandbox announcement (MarkTechPost): `https://www.marktechpost.com/2026/03/03/alibaba-releases-opensandbox-to-provide-software-developers-with-a-unified-secure-and-scalable-api-for-autonomous-ai-agent-execution/` (live address, not linked because it returned
  HTTP 526 on 2026-12-27) · [archived copy of 2026-03-09][opensandbox-marktechpost]; release by Alibaba
  and Apache 2.0 license only
- [OpenSandbox secure-container guide][opensandbox-secure]
- [E2B][e2b]
- [E2B docs][e2b-docs]
- [E2B GitHub][e2b-gh]
- [Sprites.dev][sprites]
- [Sprites 2.0 GA (changelog)][sprites2-ga]
- [Sprites 2.0 docs][sprites2-docs]
- [Simon Willison on Sprites][sprites-simon]
- [Sprites deep dive (Medium)][sprites-medium]
- [Daytona][daytona]
- [Daytona: going closed source][daytona-closed]
- [CC Sandboxing docs][cc-sandbox]
- [Sandbox runtime (open source)][sandbox-runtime]
- [Pydantic Monty (GitHub)][monty-gh]
- [Pydantic Monty docs: Python subset][monty-docs]
- [AI sandbox landscape (Northflank)][northflank]
- [AI sandbox landscape (Koyeb)][koyeb]

[blaxel]: https://blaxel.ai
[blaxel-pricing]: https://blaxel.ai/pricing
[blaxel-docs]: https://docs.blaxel.ai/Overview
[forkd]: https://github.com/deeplethe/sandstorm/tree/v0.5.3
[opensandbox-gh]: https://github.com/opensandbox-group/OpenSandbox
[opensandbox-marktechpost]: https://web.archive.org/web/20260309103919/https://www.marktechpost.com/2026/03/03/alibaba-releases-opensandbox-to-provide-software-developers-with-a-unified-secure-and-scalable-api-for-autonomous-ai-agent-execution/
[opensandbox-secure]: https://github.com/opensandbox-group/OpenSandbox/blob/main/docs/guides/secure-container.md
[e2b]: https://e2b.dev
[e2b-docs]: https://docs.e2b.dev/docs/sandbox
[e2b-gh]: https://github.com/e2b-dev/E2B
[sprites]: https://fly.io/sprites
[sprites-pricing]: https://fly.io/pricing/
[sprites-free]: https://fly.io/changelog/introducing-the-free-plan/
[sprites-eco]: https://fly.io/sprites/ecosystem/
[sprites-link]: https://fly.io/changelog/link-agent-wallet/
[sprites2-ga]: https://fly.io/changelog/sprites-2-0-is-generally-available/
[sprites2-blog]: https://fly.io/blog/sprites-2/
[sprites2-docs]: https://docs.fly.io/sprites/sprites-2/overview
[sprites-find]: https://fly.io/changelog/your-agents-can-now-find-connectors-more-easily/
[sprites-google]: https://fly.io/changelog/use-your-google-apps-from-sprites-plus-10-other-connectors/
[sprites-xmas]: https://fly.io/changelog/all-i-want-is-connectors-for-christmas/
[fly-team]: https://fly.io/changelog/new-team-plan-and-pay-as-you-go-is-now-developer/
[fly-agent-plan]: https://fly.io/changelog/introducing-the-agent-plan/
[sprites-simon]: https://simonwillison.net/2026/Jan/9/sprites-dev/
[sprites-medium]: https://lewoudar.medium.com/lets-talk-about-fly-io-sprites-aka-stateful-sandboxes-509796942fdd
[daytona]: https://www.daytona.io
[daytona-closed]: https://www.daytona.io/dotfiles/updates/daytona-is-going-closed-source
[cc-sandbox]: https://code.claude.com/docs/en/sandboxing
[sandbox-runtime]: https://github.com/anthropics/sandbox-runtime
[monty-gh]: https://github.com/pydantic/monty
[monty-docs]: https://pydantic.dev/docs/monty/limitations/
[northflank]: https://northflank.com/blog/best-sandboxes-for-coding-agents
[koyeb]: https://www.koyeb.com/blog/top-sandbox-code-execution-platforms-for-ai-code-execution-2026
[substrate-gh]: https://github.com/agent-substrate/substrate
[substrate-blog]: https://opensource.googleblog.com/2026/11/sandboxing-untrusted-ai-agents-at-scale.html
