---
title: Microsoft MXC (Execution Containers) Analysis
source: https://github.com/microsoft/mxc
purpose: Analysis of Microsoft's MXC, a cross-platform, policy-driven sandbox SDK for running agent-generated code and tools, with a Windows-native process container.
created: 2026-11-09
updated: 2026-12-21
status: assess
---

**Details:** MIT; v1.0.0 GA 2026-10-07, latest v1.3.0 (2026-12-19; see [Releases since GA](#releases-since-ga)); 3,274★ (read
2026-12-19). Also runs on or integrates with: `windows`, `linux`, `macos`.

## What It Is

MXC is Microsoft's containment layer for AI agents. Its README calls it the "Microsoft eXecution Container (MXC)", "a **sandboxed code execution system** for running untrusted code (model output, plugins, and tools) on Windows, Linux, and macOS". The [Windows Developer blog post][blog] of 2026-10-07 names it "Microsoft Execution Containers (MXC), now generally available". It ships as SDKs (Rust `mxc-sdk`, .NET `Microsoft.Mxc.Sdk`, Node `@microsoft/mxc-sdk`) and an executor, `wxc-exec.exe`, that an agent host embeds; it is not an agent and has no Model Context Protocol (MCP) server.

For this corpus its main interest is Windows: Claude Code's own sandbox has no native Windows support (see [CC-sandboxing-analysis.md](../../cc-native/sandboxing/CC-sandboxing-analysis.md)), and MXC is a first-party Windows process sandbox aimed at agents.

## How It Works

**Backends.** One request format, several containment backends ([README][repo]):

| Platform | Default backend | Other backends |
|---|---|---|
| Windows 11 x64 / ARM64 | `processcontainer` (AppContainer-based) | `windows_sandbox`\*, `wslc`, `microvm`\*, `hyperlight`\*, `isolation_session` |
| Linux x64 / ARM64 | `bubblewrap` | `lxc`, `hyperlight` |
| macOS (ARM64 / x64) | `seatbelt` | — |

\* experimental. The README says "MicroVM is currently available on Windows x64 only"; the blog's table lists MicroVM for "Windows 11 and Linux, experimental". The two disagree; the README is the more specific source. On Windows the process container's network policy is enforced with WFP filters ([networking docs][mxc-networking]), and each backend has a minimum Windows 11 build ([OS-version support][mxc-os]).

**Policy.** A versioned JSON request whose 1.0.0 contract is "Published, immutable, current stable contract" ([policy 1.0.0][mxc-policy]). It is "a closed JSON object": unknown fields are rejected. It covers the process (command, working directory, environment, timeout), filesystem (read-write, read-only and denied path lists), network (egress and ingress, both defaulting to `"deny"`, plus host loopback), UI (clipboard, display) and lifecycle.

**Modes.** The blog describes three: **Enforcement** ("Run the workload with its production policy"), **Learning** (blocks and records ungranted access, to check the policy grants only what's needed) and **Permissive** ("Observe agent activity without enforcing policy"). The repo's audit mode, `wxc-exec.exe --audit policy.json`, records accesses to help write a policy; the README warns it "turns off all sandbox security for the workload being analyzed. Never use it to run untrusted code."

**Management.** "Intune policy will soon be available to manage MXC process containers used by MXC-integrated agents on Windows 11" (blog; announced, not shipped). Windows 365 support for MXC is GA per the blog; the repo's own Windows 365 for Agents backend is still experimental (see [Caveats](#caveats)).

### Releases since GA

From the [release notes][mxc-releases] (read 2026-12-19). Most development features are reached through the Dev APIs, not the stable contract.

| Release | Development or experimental | Changes to existing behavior |
|---|---|---|
| v1.1.0 (2026-11-15) | MicroVM (NVX, Windows x64) and Windows 365 for Agents backends, Dev JSON APIs, Seatbelt Learning Mode | The Windows process container no longer falls back to a filesystem broker or host-permission changes: a host or policy it can't support is rejected before launch. Bubblewrap gets an always-on seccomp filter for socket families and `io_uring` |
| v1.2.0 (2026-12-05) | Policy preparation: when the Windows process container refuses a policy, MXC proposes a corrected request that never grants more access than the original, and the caller decides whether to retry | Linux hardening: Bubblewrap workloads lose all capabilities, can't create user namespaces and don't inherit the host environment; LXC containers no longer run privileged. Saved Learning Mode trace files are deleted after 7 days |
| v1.3.0 (2026-12-19) | Listing visible Windows services from a process container; Windows 365 pool discovery (approved tenants only); a new IsolationSession implementation behind a build feature and two flags, with the old one still the default | Stricter native-library loading: on Windows the default-loader fallback no longer searches `PATH` or the working directory. Node passes process-container terminal (PTY) requests outside the command line, so their contents stay out of process logs |

## Agent Support (announced by Microsoft)

The blog says agents and frameworks "already support MXC, including GitHub Copilot, OpenClaw, OpenAI Codex", Replit, LM Studio and Unsloth AI, and that "Many others will be releasing support for MXC: Anthropic Claude Code", along with Box, Egnyte, Heidi Health, Hermes Agent, Manus, Perplexity, Raycast and Simular. Neither the README nor the docs name any agent. **Claude Code support is a Microsoft announcement only**; re-checked 2026-11-12 against the blog post (unchanged — Claude Code is still listed only among those who "will be releasing support," not among those confirmed already supporting it) and against the full text of Claude Code's own sandboxing documentation, which describes macOS/Linux/WSL2 support and contains no mention of MXC or a native-Windows sandbox; still no Anthropic-side source found. NVIDIA, per the blog, "has integrated OpenShell into MXC", adding its own file, inference, network and credential controls (see [nvidia-openshell-analysis.md](nvidia-openshell-analysis.md)).

## Caveats

- **Telemetry.** Per the README (checked 2026-12-19), eligible Windows builds send Required diagnostic data for all supported request contracts (`0.9.0-alpha`, `1.0.0` and `1.1.0-alpha`) (four events: execution start and end, categorized failures, process exits). Per the README these "need no user consent or per-request opt-in, and administrative policy does not block them". Consent-management APIs remain but do not enable or disable Required collection; local debug builds are not routed to Microsoft, while release builds built from source are routed unless the component path variable is set empty; telemetry is a no-op on non-Windows platforms.
- **Experimental backends.** Windows Sandbox, MicroVM and Hyperlight are marked experimental; the GA claim covers the stable contract and default backends. The README's table does not list the Windows 365 for Agents backend; the v1.3.0 notes require an approved tenant and an experimental opt-in for it. Microsoft's managed Windows 365 for Agents service (check-out Cloud PC pools, an MCP server GA since June 2026) is covered in [Computer-using agents](../agents/microsoft-agent-stack-analysis.md#computer-using-agents); no Microsoft page read links it to this backend. The README does not mark `isolation_session` as experimental, but the v1.3.0 notes say both of its implementations "currently use Windows Preview APIs".
- **Containment strength varies by backend.** A process container (AppContainer, Seatbelt, Bubblewrap) is a weaker boundary than a VM; the blog positions MicroVM for "Higher-risk workloads that benefit from a hardware-backed virtualized boundary."

## Adoption Decision

**Assess.** Shipped, MIT, cross-platform, with a deny-by-default policy and a learning mode for writing policies. It matters for Claude Code on Windows if Anthropic ships the support Microsoft announced; until then, Claude Code's documented options on Windows remain WSL2-based. Watch: Anthropic confirmation, Intune management.

## Cross-References

- [nvidia-openshell-analysis.md](nvidia-openshell-analysis.md): NVIDIA's policy runtime, which the blog says is integrated into MXC.
- [CC-sandboxing-analysis.md](../../cc-native/sandboxing/CC-sandboxing-analysis.md): Claude Code's own sandbox (Seatbelt, bubblewrap; no native Windows).
- [microsoft-agent-stack-analysis.md § What each name is](../agents/microsoft-agent-stack-analysis.md#what-each-name-is): where MXC sits next to Microsoft's agent stack (Agent 365, Copilot Studio, Foundry, Project Opal's Windows 365 for Agents Cloud PC), with an [overview diagram](../agents/microsoft-agent-stack-analysis.md#overview-diagram-2026-12-03).

## Sources

| Source | Content |
|---|---|
| [Windows Developer blog, 2026-10-07][blog] | GA announcement, backend table, Enforcement/Learning/Permissive modes, agent support lists, OpenShell integration, Intune plan, Windows 365 GA |
| [microsoft/mxc README][repo] | Name, backends per platform, experimental flags, audit-mode warning, telemetry; `gh api` (MIT, 3,274★), checked 2026-12-19 |
| [microsoft/mxc releases][mxc-releases] | Release dates (v1.0.0 2026-10-07, v1.0.1 2026-10-17, v1.1.0 2026-11-15, v1.2.0 2026-12-05, v1.3.0 2026-12-19); notes of v1.1.0, v1.2.0 and v1.3.0, read 2026-12-19 |
| [Containment policy 1.0.0][mxc-policy] | Stable contract status, closed JSON request, network deny defaults |
| [Process-container networking][mxc-networking] | WFP-based network enforcement on Windows |
| [OS-version support][mxc-os] | Minimum Windows 11 builds per backend |
| [Claude Code — Sandboxing][code-sandboxing] | Confirms no native-Windows sandbox and no mention of MXC, re-checked 2026-11-12 |

[blog]: https://blogs.windows.com/windowsdeveloper/2026/10/07/microsoft-execution-containers-policy-driven-containment-for-ai-agents/
[repo]: https://github.com/microsoft/mxc
[mxc-releases]: https://github.com/microsoft/mxc/releases
[mxc-policy]: https://github.com/microsoft/mxc/blob/main/docs/containment-policy/1.0.0/policy.md
[mxc-networking]: https://github.com/microsoft/mxc/blob/main/docs/backends/process-container/networking.md
[mxc-os]: https://github.com/microsoft/mxc/blob/main/docs/backends/process-container/os-version-support.md
[code-sandboxing]: https://code.claude.com/docs/en/sandboxing
