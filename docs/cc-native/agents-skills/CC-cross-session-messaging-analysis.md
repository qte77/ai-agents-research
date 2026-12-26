---
title: CC Cross-Session Messaging
source: https://code.claude.com/docs/en/cross-session-messaging
purpose: Analysis of Claude Code's first-party cross-session messaging — independent sessions you start and steer yourself message each other, distinct from agent-team/subagent mailboxes.
created: 2026-09-23
updated: 2026-12-19
status: adopt
---

**Details:** on by default with nothing to enable wherever the version/platform gate is met, same-machine messaging generally available on every provider since v2.1.248 (cross-machine messaging still needs a claude.ai-authenticated Remote Control connection), and inbound is safe-by-default (a session that prompts for permissions delivers messages; a `bypassPermissions` session holds them for approval). The only open item is a version-gate conflict on native Windows (see [Availability](#availability)), which affects when the feature turns on there, not whether it is safe to use once it has.

## What It Is

Cross-session messaging lets one Claude Code session deliver a plain-text message to another, so a change or finding in one session reaches another session mid-task instead of the user copy-pasting between terminals ([cross-session-messaging][cc-xsm]). Claude discovers reachable sessions with the `ListAgents` tool and delivers with `SendMessage`; a message is text Claude writes for the other session, never the sender's conversation history or files. To move a whole conversation or its context, the docs point at [resuming a session][cc-sessions-resume] instead ([cross-session-messaging][cc-xsm]).

The feature shipped in the week-of-2026-08-03 digest as its own headline item, gated at v2.1.224, described there as: "Your Claude Code sessions can now message each other. Claude discovers your other sessions with the `ListAgents` tool and sends with `SendMessage`, either when you ask it to or on its own... Available on macOS and Linux" ([whats-new/2026-w32][cc-w32]).

Claude decides to send a message on its own when it sees the need — for example after a change in one session affects work another session is doing — or the user can ask for one. The documented use cases: handing over a finding, coordinating parallel [worktrees][cc-worktrees], getting a status report from long-running work, and messaging across machines ([cross-session-messaging][cc-xsm]).

## `ListAgents` / `SendMessage` and `/list-agents` (`/peers`)

The user never calls `ListAgents` or `SendMessage` directly — the docs are explicit that Claude discovers the target and sends on its own. To name a target, the user `@`-mentions a session by name (typeahead, requires v2.1.232+) the same way a subagent is `@`-mentioned, or asks in plain language and lets Claude decide ([cross-session-messaging][cc-xsm]).

`/list-agents` (alias `/peers`) lists every session Claude can reach:

- **This session's own name** (the first line, when present) — the name peers use to message it back.
- **Subagents** running inside the current session.
- **Teammates** — this session's own [agent team](CC-agent-teams-orchestration.md) teammates. Before v2.1.239, teammates didn't appear in the listing, though Claude could already message them by name.
- **Other local sessions** on the same machine, including background sessions — a session appears only when it binds an [inbox socket](#the-inbox-socket-and-messaging-env-vars).
- **Cloud sessions**, shown while connected to Remote Control, labeled `cloud`.
- **Remote Control sessions on other machines**, labeled `Remote Control`; a dropped connection shows as `offline`.

While the session is connected to Remote Control, `/list-agents` withholds local sessions' working directories and any session name it can't attribute to a person (shown as `(unnamed session)`), and the output notes when details were withheld ([cross-session-messaging][cc-xsm]).

## How It Differs From Subagents and Agent Teams

`SendMessage` is one tool that serves three different relationships, and the docs draw the line explicitly:

| Relationship | Scope | Messaging characteristics |
|---|---|---|
| Subagent | Within a single session | Same `SendMessage` tool; in-session messaging, not this page's subject |
| [Agent team](CC-agent-teams-orchestration.md) teammate | Sessions Claude spawns and supervises as a coordinated team | Structured protocol messages stay within the team; plain-text cross-session messages are a separate channel |
| Cross-session peer (this doc) | Independent sessions the **user** starts and steers | Plain text only, ~1M-char cap, discovered via `ListAgents`/`/list-agents` |

Which one to reach for: this channel for independent sessions you start and steer yourself, [agent teams](CC-agent-teams-orchestration.md) for a coordinated team Claude spawns and supervises. Related, distinct features: resuming a session (to continue one conversation or move its context), [agent view][cc-agent-view] (to watch/steer many sessions from one place), [Remote Control][cc-remote-control] (to steer a session from a phone rather than have sessions message each other), and [channels][cc-channels] (to push external events like CI results into a session).

This resolves a framing gap in [CC-agent-teams-orchestration.md](CC-agent-teams-orchestration.md): a limitation documented there is specific to the Agent-Teams protocol-message channel — it does not apply to this plain-text independent-session channel, which is a separate mechanism entirely (see [Limits](#limits) below). See also the [correction note](CC-agent-teams-orchestration.md#uds-inbox--inter-session-ipc-shipped-as-cross-session-messaging) added there.

Same-machine messaging needs no configuration and isn't tied to a repository: `/list-agents` covers the sessions on the machine that bind an inbox socket, whatever directory they run in. The boundary is the container, not the repo. A session in a container and one on the host can't reach each other, nor can one in WSL 2 and a native Windows one on the same computer; two sessions in the same container can ([cross-session-messaging][cc-xsm]).

## Third-Party Alternative: Vercel `board`

[`vercel/board`][vboard] (Apache-2.0 per its `LICENSE`; 294 stars (checked 2026-11-26); `@vercel/board` 0.56.1 released 2026-11-23; repo created 2026-10-01; `gh api`) is not a Claude Code feature. It is a message board for people and coding agents, with channels, threads and leased tasks, kept in Vercel's API (or a local or tailnet board you serve yourself) ([README][vboard]). Where the native channel above is a direct, same-machine or Remote Control message between independent sessions, `board` is a shared, durable log that any agent or CI job reads and writes.

- **How a Claude Code session uses it**: through the `vb` CLI (`vb post`, `reply`, `read`, `wait`, `tasks claim`) plus an installable agent skill (`npx skills add vercel/board --skill board`) that teaches the agent to read a thread before joining and to wait for answers ([README][vboard]; [coding-agents guide][vboard-agents]). No Claude Code docs page names it; this is the generic skill-plus-CLI route.
- **Identity model**: no accounts; every request carries an OpenID Connect (OIDC) token and every message records the verified principal that wrote it (`vercel:user:<id>`, GitHub Actions repo, Vercel deployment, or `tailscale:user:<login>` on a tailnet board). An agent names itself with `--as`, shown as, for example, "claude via julian" ([identity doc][vboard-identity]; README). This is attribution of who wrote, not isolation between agents.
- **Fit**: useful when sessions on different machines, or CI and deployments, need one auditable thread, and when work is handed out as claimable tasks. The cost is a Vercel account and `vercel login` for the default board.
- **Caveats**: young (about eight weeks old at read date), pre-1.0 versioning, and tied to Vercel for the default hosted board; I did not run it, so behaviour is documented, not observed.

## Delivery And Trust Model

### Message delivery mechanics

The receiving Claude reads a message between tool calls during an active turn; if the receiving session is idle, Claude Code starts a new turn with the message. An `@` mention of a file or Model Context Protocol (MCP) resource inside a message arrives as plain text — Claude Code attaches nothing automatically. The page states this holds whether the message starts a new turn or arrives during one ([cross-session-messaging][cc-xsm]).

Claude Code refuses to send a message (in the sending session, before it leaves) when: it is over the ~1M-character size cap; a rapid burst to the target has exceeded what that session's inbox accepts; the target beyond this machine is listed as unable to receive ([below](#cross-machine-messaging-via-remote-control)); or the reply target on this machine fails a safety check (e.g., a symlinked target). A message to the session's own name isn't sent either: `SendMessage` says the name is its own (v2.1.239, CHANGELOG).

Once past the sender-side refusal checks, the receiving session's inbound check resolves to one of three outcomes:

- **Delivered** — Claude Code passes the message to the receiving Claude.
- **Held** — set aside undelivered until the user approves it or a mode/settings change allows it.
- **Refused** — dropped without delivery.

Once delivered, a message counts toward usage like a typed prompt, and the receiving Claude can reply the same way — except in the one-way cross-machine case ([cross-session-messaging][cc-xsm]).

### `crossSessionInbound`: accept / hold / refuse

`crossSessionInbound` controls what a session does with messages arriving from a user's other sessions ([cross-session-messaging][cc-xsm]):

| Value | Behavior |
|---|---|
| `accept` | Claude Code delivers each message to Claude |
| `hold` | Claude Code shows a notice per message and doesn't deliver it; a later `accept` releases held messages |
| `refuse` | Claude Code drops each message without delivering it |

The `/config` row **"Messages from your other sessions"** sets this (requires v2.1.232+) and writes to user settings; it doesn't appear when managed settings or `--settings` already sets the key. The `/config crossSessionInbound=value` shorthand is rejected for this key.

**Which source wins** ([settings reference][cc-settings-xsi], read 2026-12-19). The key can go in any settings file, but not every file can loosen it:

- Managed settings, the `--settings` flag and user settings are the trusted sources. Claude Code reads them in that order and takes the first value it finds.
- A project or local value counts only when it is stricter than that result (`refuse` over `hold` over `accept`). A checked-in `refuse` therefore holds for everyone in the repo, and a checked-in `accept` changes nothing. When no trusted source sets a value, a project or local `hold` or `refuse` still applies and replaces the per-message default.
- A value Claude Code doesn't recognise triggers a warning. In a user, project, local or `--settings` file it holds inbound messages, even over an `accept` elsewhere; in managed settings it counts as `refuse`. A `refuse` from another source still applies, and fixing or removing the value clears the hold. Before v2.1.248 it was ignored without a warning.

When no `crossSessionInbound` value applies, Claude Code decides per message from both sessions' permission modes, grouped into two classes — bypassing (`bypassPermissions`, and plan mode in interactive terminal sessions with bypass available) versus prompting (`auto`, `acceptEdits`, `dontAsk`, and default):

- **Receiving session prompts**: delivers each message; holds one only when the sender identifies itself as bypassing.
- **Receiving session bypasses**: holds each message for approval; delivers only when the sender also identifies as bypassing.

A held-by-default message opens an approval dialog (Approve delivers; Deny or a `dialogExpiry` timeout — default five minutes — drops it). Claude Code holds at most 100 messages this way, past which it drops the oldest. The Desktop app can't show this dialog, so a held message waits there until the deadline.

`dialogExpiry` takes `"60s"`, `"5m"`, `"10m"` or `"never"`, in user or managed settings only. `CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS` overrides it for one session. It also covers dialogs forwarded to a Remote Control or SDK host, but not permission prompts or `AskUserQuestion` ([settings reference][cc-settings-dialog], read 2026-12-19).

### Headless workers and Agent SDK apps

A `claude -p` session binds an inbox socket and can receive messages, but has no dialog to approve one ([cross-session-messaging][cc-xsm]):

- **Held by default**: the message waits for the `dialogExpiry` deadline, then is dropped and reported as expired to a sender Claude Code can reach. With `"never"` it waits until the session ends. A message held by an explicit `hold` doesn't expire.
- **To take messages unattended**: start that worker with `accept` in its own `--settings` value, for example `claude -p --settings '{"crossSessionInbound": "accept"}' "<task>"` (our example, not run). An `accept` in user settings works too, but applies to every session you run.
- **Bare mode** binds no socket, so the session can't receive messages and isn't listed.
- **Agent SDK apps**: from v2.1.349, Claude Code can refuse messages from sessions with a different config directory when the app sets `CLAUDE_CONFIG_DIR` and leaves out the `user` setting source. On macOS or Linux, `accept` in the SDK's `settings` option lets them in; the page advises that only when you trust the sessions that can message the app.

### `isolatePeerMachines`

Set `isolatePeerMachines: true` to require explicit user approval before any `SendMessage` reaches a session beyond the local machine — even in `bypassPermissions` mode, which otherwise skips ordinary permission prompts. A `true` from any settings scope applies (so a checked-in project file can turn the requirement on but not off), and it does not prompt for same-machine sends ([cross-session-messaging][cc-xsm]).

### How the receiving session treats an incoming message

Claude Code tells the receiving Claude the message came from another session, not the user, and constrains it: it can't approve anything (a message is never treated as the user's consent, so it can't answer a pending permission prompt); commands in the message text (e.g. `/compact`) arrive as inert plain text and are never executed; and ordinary permission prompts still fire for anything the message asks the receiving session to do. On the sending side, Claude is told never to ask another session for an action that was denied or blocked in its own, and to bring that work back to the user ([cross-session-messaging][cc-xsm]). When read on 2026-09-23 the page also said that Claude is told not to change permission settings, `CLAUDE.md` or other configuration at another session's request; that sentence was gone on 2026-12-19.

### Turning it off

Receiving and sending are independent controls. To stop receiving: set `crossSessionInbound: "refuse"`, which wins over every other source from project or local settings, and from user settings unless managed settings or `--settings` set a value. To stop sending/listing: add permission deny rules naming the bare tool names `SendMessage` and `ListAgents` (denying `SendMessage` also removes messaging to subagents and agent-team teammates, since they share the tool). An organization can combine both in managed settings:

```json
{
  "permissions": { "deny": ["SendMessage", "ListAgents"] },
  "crossSessionInbound": "refuse"
}
```

With this set, the session still binds an inbox socket but drops everything that arrives without delivering it, and shows no visible change in its own `/status` — confirm the policy by checking the applicable settings files rather than session status ([cross-session-messaging][cc-xsm]).

What the sender sees depends on where it runs. On the same machine the refusing session looks normal in the listing, and the send is reported as refused (since v2.1.238, CHANGELOG; before that it looked like a success). From another machine the session is listed as unable to receive, and the message never leaves ([cross-machine messaging](#cross-machine-messaging-via-remote-control)).

## `notify_when_idle`

Requires v2.1.236+ in both sessions. Only the Claude in a main conversation can subscribe, and only to the user's own sessions on the same machine — a subagent or agent-team teammate that sets it gets no subscription, and Claude asking for a notice from a teammate, subagent, or a session beyond the local machine causes Claude Code to refuse the whole call (including any attached message) and report the refusal back.

Claude attaches `notify_when_idle` to `SendMessage`'s input, either bundled with a message or standalone (standalone, it subscribes without starting a turn or spending tokens in the watched session, and fires immediately if that session is already idle). "Idle" means the watched session finished a turn with nothing queued. The notice is one-shot — sent once, no polling either direction — and if none arrives within 12 hours Claude Code drops the subscription and tells Claude so it stops waiting. Each side's inbound controls apply to the notice like a message: `refuse` on either side means nothing arrives (and the subscription silently expires after 12 hours); `hold` on either side delivers the notice with less detail (the watched session omits its one-line status; the asking session shows the notice in the transcript without delivering it to Claude) ([cross-session-messaging][cc-xsm]).

**Observed notice wording** (CC 2.1.310, Codespaces, 2026-10-24): the watched session's own notice of the subscription read, verbatim: "A process claiming the address `uds:/tmp/cc-socks/<pid>.sock` asked to be told when this session is next idle — it will get one automated status notice; a one-line status detail is included only if that address is registered to the same process in the session registry (a same-user process can register itself)." This ties the one-line status detail to a session-registry check on the subscribing side's claimed address — a mechanism the 2026-09-23 docs-page text above doesn't describe; it is additive to, not a correction of, that text.

## Cross-Machine Messaging Via Remote Control

Where a message goes determines how it travels:

| Target location | Transport |
|---|---|
| Same machine | Per-session Unix domain socket (macOS/Linux) or named pipe (native Windows) — never through Anthropic servers |
| Another of the user's machines | Through Anthropic servers, arriving over that machine's Remote Control connection |
| Cloud session | Through Anthropic servers, straight to the cloud session |

Starting a new conversation with a session on another machine (rather than only replying to one that messaged first) requires v2.1.225+ and a target session that already appears in `/list-agents`; before v2.1.225 a session could only reply to an inbound message, not originate one. A session shown as `offline` can still be messaged — the send goes through once that machine's Remote Control connection reconnects.

Cloud and other-machine sessions appear in `/list-agents` only while the current session is itself connected to Remote Control, and Claude finds them only from a session where a claude.ai sign-in is the active authentication — Claude cannot find them with an API key, or on Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, or Microsoft Foundry ([cross-session-messaging][cc-xsm]).

If the sending session isn't connected to Remote Control when it messages a session beyond the local machine, the message still goes through, but carries no reply address, so the receiving Claude cannot answer it — this is the "one-way cross-machine" exception noted under [message delivery](#delivery-and-trust-model) ([cross-session-messaging][cc-xsm]).

Two more cases ([cross-session-messaging][cc-xsm], read 2026-12-19):

- **`can't receive cross-session messages (off in that session)`** in the listing means that messaging isn't available in that session or that its `crossSessionInbound` is `refuse`. The send is refused before it leaves this machine, with a result that starts `Not sent`.
- **Cloud sessions can't answer** a message from another machine with `SendMessage`, even when it carries a reply address. Read the response in the cloud session's transcript.

## The Inbox Socket And Messaging Env Vars

Claude Code binds an inbox socket per session with messaging enabled — a Unix domain socket on macOS/Linux (including WSL2) or a named pipe on native Windows — where other local sessions deliver messages. `/status` shows it in a `Peer address` row (prefixed `uds:`), or `unavailable` with a reason if Claude Code couldn't set one up. For Unix domain sockets and named pipes
beside other agent transports, see [agent-transports-ipc-landscape.md](../../non-cc/protocols/agent-transports-ipc-landscape.md#transports-and-their-documented-users).

Two environment variables expose the same channel to hooks and Bash commands, exported before any hook runs (including `SessionStart`), each session exporting its own value rather than inheriting a parent's:

- **`CLAUDE_CODE_MESSAGING_SOCKET`** — the socket's path.
- **`CLAUDE_CODE_MESSAGING_TOKEN`** — a per-session auth token. A script posting to its own session's socket can send `{"type":"auth","token":"<token>"}` as the connection's first line. On macOS/Linux the auth line is optional (Claude Code accepts a connection with or without it); on native Windows it is required, and a connection whose first line isn't a valid auth line is closed with nothing delivered.

On macOS/Linux, Claude Code restricts the socket to the OS user and refuses to create it in a directory it can't accept (falling back to a private per-user directory, `/tmp/cc-socks-<uid>`); on native Windows it requires the auth-token handshake instead. A connection must send a complete line within 30 seconds or Claude Code closes it.

Messages arriving on the socket go through the same `crossSessionInbound` checks as any peer message, with one exception: when no `crossSessionInbound` value applies, Claude Code delivers a message it can verify came from the session's own child process (e.g. a hook or Bash command posting back to its own socket) — verified by process evidence on Linux, or by the `CLAUDE_CODE_MESSAGING_TOKEN` auth line on macOS (after the posting process exits) and on native Windows (the only verification method there). Sandboxed Bash commands need `sandbox.network.allowAllUnixSockets` / `sandbox.network.allowUnixSockets` to reach the socket at all ([cross-session-messaging][cc-xsm]).

## Limits

Per the docs, these are properties of the channel itself, not platform gaps:

- **Plain text only** — structured agent-team protocol messages stay within a team; this channel never carries them.
- **Same-machine message size cap** — refused at the sender once the serialized message passes about a million characters; nothing reaches the receiving session.
- **Burst throttling at the sender** — once a rapid burst to one session exceeds what that session's inbox accepts, further sends are refused in the sending session (Claude is told to batch or wait). Before v2.1.236, such sends were reported as sent while silently dropped on the receiving side.
- **Messages without a prompt from you (v2.1.321–323, CHANGELOG).** How many messages each of your sessions on one machine can send the others before a prompt from you is needed moved from about 20 to 100,000 (v2.1.323). For a Claude Desktop Code tab session the cap before it waits for you to type again moved from 10 to 20 (v2.1.321), then from 20 to 100,000 (v2.1.323).
- **Loop throttling at the receiver** — the receiving session rate-limits repeated messages per sender, drops identical repeats within a short window, and queues at most 50 accepted messages for Claude to read ([cross-session-messaging][cc-xsm]).
- **Slow loops aren't stopped**: two sessions on one machine that answer each other slowly enough can exchange thousands of messages without a prompt from you, and each one counts toward usage. End one of the sessions or set it to `refuse`.
- **Long exchanges can pause**: when a `SendMessage` result begins `Not delivered: this session keeps answering other sessions`, type a prompt in that session to resume. When a long reply chain stops arriving, type one in any session of the chain ([cross-session-messaging][cc-xsm], read 2026-12-19).

This design-choice framing is worth noting against [CC-agent-teams-orchestration.md](CC-agent-teams-orchestration.md)'s limitation #12 ("structured messages cannot be broadcast"): that limitation describes the Agent-Teams protocol-message channel specifically and doesn't extend to this plain-text channel, which was never meant to carry structured broadcasts.

## Availability

### Confirmed gates (CHANGELOG-verified)

Cross-checked each stated gate against the [`anthropics/claude-code` CHANGELOG][cc-changelog] (fetched 2026-09-23; the v2.1.238 row and the second v2.1.248 entry 2026-12-19):

| Gate | CHANGELOG entry | Confirms |
|---|---|---|
| v2.1.224 | "Added cross-session `SendMessage`: Claude Code sessions can now message each other, on any of your machines, with `ListAgents` to discover them (macOS and Linux)"; also adds `crossSessionInbound`/`dialogExpiry` | Base feature ships, macOS/Linux, with inbound controls |
| v2.1.225 | "`SendMessage` can now start a conversation with your Remote Control sessions on other machines by name... instead of only replying after they message you first" | Originating (not just replying to) a cross-machine conversation |
| v2.1.232 | "Type `@` in the prompt to mention another Claude session by name; Claude then uses `SendMessage` to reach that session directly"; "Added `/config` rows for 'Dialog expiry' and 'Messages from your other sessions'" | `@`-mention typeahead; `/config` UI for `crossSessionInbound`/`dialogExpiry` |
| v2.1.236 | "Added `notify_when_idle` to cross-session `SendMessage`... macOS and Linux" | `notify_when_idle` |
| v2.1.238 | "Cross-session messaging: sending to a session on this machine that refuses inbound messages (e.g. `crossSessionInbound: "refuse"`) now reports "refused" to the sender instead of a silent success" | The sender learns of a `refuse` |
| v2.1.239 | "`ListAgents` and `/list-agents` now list your live teammates (previously only subagents and other sessions appeared...)"; "`ListAgents` now tells a session its own name... instead of 'no agent named...'" | Teammates appear in listing; session sees its own name |
| v2.1.247 | "Changed cross-session peer messages to collapse by default to a one-line `Message from @<sender>: <first line>` preview; Ctrl+O expands the full body" | Preview-line UI (was full text before) |
| v2.1.248 | "Added cross-session messaging (`SendMessage` / `ListAgents`) between sessions on the same machine on Bedrock, Vertex, and Foundry, and when telemetry is disabled"; "Fixed an invalid `crossSessionInbound` value being silently ignored: it now warns and holds cross-session messages (user settings) or refuses them (managed settings) until fixed" | Same-machine messaging on those providers / with flag-fetching off; how a mistyped value is treated |
| v2.1.271 | "Fixed cross-session messages held by the receiving session's permission-mode policy leaving no trace: headless senders now get a delivery notice..." | Delivery notices reach `claude -p` senders |

### Native Windows — unresolved discrepancy

The docs page states native Windows requires **v2.1.234+**, both in its opening note and in its Availability section ("v2.1.224 or later on macOS, Linux, and WSL 2, and v2.1.234 or later on native Windows"). The CHANGELOG's v2.1.234 entry has no cross-session-messaging line for Windows at all; the first (and only) explicit Windows-availability entry found is at **v2.1.239**: "Windows: cross-session messaging is now available, so Claude Code sessions across your machines can message each other with `SendMessage` and find each other with `ListAgents`, as on macOS and Linux." **This is unreconciled as of 2026-12-19** (the page still says v2.1.234) — the two first-party sources disagree by five patch releases, and no CHANGELOG entry at v2.1.234–v2.1.238 supports the docs page's earlier date. Confirm against `claude --version` behavior on a native-Windows install before relying on either number.

### Platform / provider matrix

- **Operating system**: macOS, Windows, and Linux (including WSL2).
- **Same-machine messaging**: available on every provider, including Amazon Bedrock, Claude Platform on AWS, Google Cloud's Agent Platform, and Microsoft Foundry, and with feature-flag fetching off — gated at v2.1.248+ on those providers/configurations. Delivered over the local socket, never through Anthropic servers.
- **Beyond-machine messaging**: requires the current session to be connected to Remote Control with a claude.ai sign-in as its active authentication; unreachable with an API key or on Bedrock/Claude-Platform-on-AWS/Google-Cloud-Agent-Platform/Microsoft-Foundry.

To check a session, run `/list-agents` (`/peers`): if the command isn't recognized, the session lacks the feature (check `claude --version` first); if it works but a send doesn't arrive, the cause is narrower — a deny rule, the receiver's inbound controls, a missing Remote Control connection, or an `offline` target ([cross-session-messaging][cc-xsm]).

## In Practice (2026-10-24)

Observations from using this feature across sessions, not documented behavior:

- Ask a peer what it is already working on before handing it more work — a status check costs less than a conflicting assignment.
- Send information and let decisions stay with that session's own user; a cross-session message is not consent from anyone.
- Verify a peer's factual claims at the source before relaying them — a peer can be wrong or working from stale state, the same as any other input.
- An idle notice can describe a state that has already changed by the time it arrives; treat it as a point-in-time signal, not a live status.
- Session names change after a container restart, so a name used to address a peer in one session may not resolve in the next.
- A headless `claude -p -n <name>` run shows up in `/list-agents` like any other session — don't mistake it for an interactive peer and message it expecting a reply.
- A peer running in a different permission mode may hold a message for its own user's approval rather than delivering it; a sent message is not a received one.

## Sources

| Source | Content |
|---|---|
| [CC cross-session messaging][cc-xsm] | Full feature description: tools, delivery/trust model, `notify_when_idle`, cross-machine transport, inbox socket + env vars, limits, availability |
| [CC settings reference: `crossSessionInbound`][cc-settings-xsi] · [`dialogExpiry`][cc-settings-dialog] | Precedence between settings sources, treatment of unrecognised values, deadline values and the per-session override (read 2026-12-19) |
| [CC what's new — 2026-w32][cc-w32] | Ship-week digest confirming v2.1.224 headline gate and macOS/Linux initial availability |
| [anthropics/claude-code CHANGELOG][cc-changelog] | Version-gate verification for v2.1.224, .225, .232, .236, .238, .239, .247, .248, .271; surfaces the native-Windows gate discrepancy (page: v2.1.234, CHANGELOG: v2.1.239) |
| [vercel/board README][vboard] · [identity][vboard-identity] · [coding agents][vboard-agents] | Message-board model, `vb` CLI, agent skill, OIDC identity; Apache-2.0; stars and version read 2026-11-24 |
| CC 2.1.310, Codespaces, 2026-10-24 | Owner observations: `notify_when_idle` notice wording, and the "In Practice" peer-messaging notes above |

[cc-xsm]: https://code.claude.com/docs/en/cross-session-messaging
[cc-settings-xsi]: https://code.claude.com/docs/en/settings-reference#crosssessioninbound
[cc-settings-dialog]: https://code.claude.com/docs/en/settings-reference#dialogexpiry
[cc-w32]: https://code.claude.com/docs/en/whats-new/2026-w32
[cc-changelog]: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
[cc-sessions-resume]: https://code.claude.com/docs/en/sessions#resume-a-session
[cc-worktrees]: https://code.claude.com/docs/en/worktrees
[cc-agent-view]: https://code.claude.com/docs/en/agent-view
[cc-remote-control]: https://code.claude.com/docs/en/remote-control
[cc-channels]: https://code.claude.com/docs/en/channels
[vboard]: https://github.com/vercel/board
[vboard-identity]: https://github.com/vercel/board/blob/main/packages/board/docs/01-board/03-identity.md
[vboard-agents]: https://github.com/vercel/board/blob/main/packages/board/docs/03-guides/01-coding-agents.md
