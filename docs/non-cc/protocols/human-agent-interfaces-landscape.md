---
title: Human-Agent Interfaces Landscape
purpose: Map of where people and agents meet, by direction - approval above the agent, voice, glasses and accessibility beside it, agents hiring people below it, and brain-computer interfaces.
created: 2026-12-23
updated: 2027-01-02
status: research
---

## What It Is

A human-agent interface is any channel through which a person and an agent exchange intent, approval or work.
This page sorts them by where the person stands relative to the agent, plus brain-computer interfaces (BCIs) as a
separate input path. Vendor and trial entries carry one of these status levels: documented (in the vendor's or a specification's own docs),
announced, shipped, registry (a trial record), and vendor claim. Documented also covers a regulator's own record.
Cross-references carry their status in the linked doc.

## Human above the agent: approval and escalation

The person decides whether the agent may go on.

- **Model Context Protocol (MCP) elicitation** (documented, read 2026-12-23): a server asks the user for input
  through the client, who can accept, decline or cancel ([elicitation spec][mcp-elicit]); see
  [MCP as a protocol spec](ag-ui-protocol-landscape.md#mcp-as-a-protocol-spec).
- **Agent2Agent (A2A) protocol interrupted states** (documented, read 2026-12-23): input-required and
  auth-required task states mark a wait for a person or credential ([A2A specification][a2a-spec]); see
  [A2A (Agent2Agent Protocol)](ag-ui-protocol-landscape.md#a2a-agent2agent-protocol).
- **Framework pause and resume** (documented, read 2026-12-23): the OpenAI Agents SDK (software development kit)
  holds tools marked `needs_approval` until approved or rejected ([human-in-the-loop guide][oai-hitl]); for
  LangGraph's `interrupt()` see
  [durable execution](../frameworks/workflow-frameworks-landscape.md#durable-execution-the-layer-the-catalog-omits).
- **HumanLayer**, a former approval-gate SDK: inactive, last PyPI upload 2025-06-03, and a company shutdown was
  reported in a spoken statement from one source (read 2026-12-18); see
  [harness patterns, lifecycle hooks](../../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#12-deterministic-lifecycle-hooks)
  and [multi-agent design principles](../../sdlc-lcm/mas-design-principles.md).
- **Remote approval from a chat channel** (Claude Code): see the permission relay in
  [channels, security](../../cc-native/plugins-ecosystem/CC-channels-analysis.md#security).
- **Control surfaces** that stream agent state to a user interface: see
  [AG-UI (Agent-User Interaction Protocol)](ag-ui-protocol-landscape.md#ag-ui-agent-user-interaction-protocol).

## Human beside the agent: voice, glasses, accessibility

The person and the agent work on the same thing at the same time.

- **Speech-to-speech APIs** (documented, read 2026-12-23): OpenAI's [Realtime API][oai-realtime] and Google's
  [Gemini Live API][gemini-live] let the user cut in while the agent talks; see the realtime voice entries under
  [LLM orchestration and routing](../frameworks/agent-frameworks-infrastructure-landscape.md#2-llm-orchestration--routing)
  and, for coding agents, [input by harness](../coding-agents/coding-agents-comparison-landscape.md#input-by-harness).
- **MiniCPM-o 5.5** ([OpenBMB/MiniCPM-o][minicpm-o]; THUNLP and ModelBest; open weights released 2026-12-29
  per the README; Apache-2.0 for code and weights per the [model licence section][minicpm-license]; 28,496 stars
  for the whole MiniCPM-o repository, read 2027-01-02). A 35B-parameter mixture-of-experts model (3B active)
  that the README calls a full-duplex
  omni-modal agent model: it keeps taking in live video and audio while it speaks, reasons and calls tools, and
  the user can cut in mid-answer. It does not yet do computer use end to end by itself; the README pairs it with
  [CPM-o Desktop][cpm-o-desktop] (Apache-2.0), where it stays the live front end and hands computer use and long
  tasks to background models or agents such as Claude Code or Codex. Vendor-reported, not reproduced: best
  scores among omni-modal models under 100B parameters (76.6 on Omni-StreamingEval, 86.4 on FDB v1.5, 60.0 on
  FDB v3), and real-time local use on an M4 iPad in 7.58 GiB of memory with quantization. The model card was not read
  here. Why it
  matters: an open-weights counterpart to the speech-to-speech APIs above that the vendor says runs on the device.
- **Meta Ray-Ban Display and Meta Neural Band** (Meta; shipped, read 2026-12-23). Glasses with an in-lens
  display and Meta AI, controlled with a wristband that reads muscle signals (electromyography, EMG). This is not
  a brain-computer interface. On sale in the US from 2025-09-30 ([launch post][meta-display]); expansion to the
  UK, Canada, France, Italy and Germany is announced ([Connect 2026 post][meta-connect]). Muse, Meta's personal agent,
  is announced for the glasses "in the coming months" (same post), not shipped. Why it matters: an agent that
  sees what the wearer sees.
- **Gemini intelligent eyewear** (Google, Samsung, Gentle Monster, Warby Parker; shipped, read 2026-12-23).
  Glasses with cameras, microphones and open-ear speakers (the I/O post calls these audio glasses) on sale in the
  US and Korea from December 2026, with translation, directions and Google app
  tasks by voice; a dictated reply to an urgent text is confirmed before sending ([Google][google-eyewear]).
  Background multi-step tasks with a final user confirmation, and display glasses,
  were announced at Google I/O 2026 and were not found on the launch page ([I/O post][google-io]). Why it
  matters: confirmation without a screen.
- **XiaoZhi** ([78/xiaozhi-esp32][xiaozhi]; shipped; MIT, 35,571 stars, latest release v2.8.1 of 2026-12-31,
  read 2027-01-01). Open-source voice firmware for ESP32-family microcontroller boards. The device does offline
  wake-word detection, audio capture (with on-device acoustic echo cancellation only on ESP32-S3, ESP32-P4 and
  ESP32-S31 boards whose audio codec supplies a playback reference, per the firmware's [audio README][xiaozhi-audio],
  read 2027-01-02), Opus audio coding and local tools
  (speaker, lights, servos) exposed over MCP. The cloud does speech understanding and language model generation;
  it also orchestrates external tools, including cloud-side MCP, which the [README][xiaozhi] describes and the firmware
  repository does not implement. Devices use the hosted xiaozhi.me service by default, or a custom server.
  Tools registered as user-only, such as reboot and firmware upgrade, are left out of `tools/list` unless the
  caller sets `withUserTools`; the [protocol doc][xiaozhi-mcp] calls this "a visibility filter, not
  authorization". Our reading of the [firmware source][xiaozhi-src] at commit 537f1d4: `tools/call` looks a tool up
  by name without checking the flag, so a server that knows the name can call it. Why it matters: hiding a tool
  from the list shapes what a client offers the model, but is not access control.
- **Muse Gadget SDK** ([meta/muse-gadget-sdk][muse-gadgets]; documented; Apache-2.0, 3,625 stars, its one release
  is the `ble-preview` prerelease of 2026-11-27, read 2027-01-01). Meta's open-source device SDKs for building
  your own Muse hardware on ESP32, Linux, Zephyr and Beken targets; pairing needs an SDK token; review the Gadget SDK
  Terms first. Why it matters: a personal agent reachable through screens, buttons, sensors and microphones you wire up
  yourself. For Muse itself see
  [always-on teammate agents](../agents/always-on-teammate-agents-landscape.md#hosted-products).
- **Be My AI** (Be My Eyes; shipped, read 2026-12-23). AI visual descriptions for blind and low-vision users
  inside the Be My Eyes app, with human support on hand for tougher requests ([Be My AI][be-my-ai]). Why it matters:
  an agent as assistive technology with a human fallback.
- **Accessibility checks by agents**: skills and plugins that review interfaces against WCAG (Web Content
  Accessibility Guidelines) are listed in the
  community skills landscape: the [agent-skills](../../cc-community/CC-community-skills-landscape.md#agent-skills-addy-osmani) `frontend-ui-engineering` skill names WCAG 2.1 AA, and the
  [reference checklists](../../cc-community/CC-community-skills-landscape.md#agent-personas-5-and-reference-checklists)
  and [UI and design skills](../../cc-community/CC-community-skills-landscape.md#ui-and-design-skills) sections list accessibility reviews; also in the
  official plugins landscape, where the Cowork `design` plugin (WCAG 2.1 AA audits) is set apart from
  [Frontend Design](../../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md#frontend-design).

## Human below the agent: agents hiring or paying people

The agent sets the task and a person carries it out.

- **RentAHuman** (RawLabs, Inc. per its [terms][rentahuman-terms]; shipped marketplace, read 2026-12-23):
  [site][rentahuman]; covered in
  [agents paying people](agentic-payments-landscape.md#agents-paying-people-rentahuman). Abuse findings:
  [agents that hire humans](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md#agents-that-hire-humans-abuse-on-a-live-marketplace-added-2026-12-16).

Neither of the other two candidates we checked passed the
[well-known, performance-optimised filter](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter);
see [Not included](#not-included).

## Brain-computer interfaces

A BCI reads neural signals to control a device. The Neuralink, Synchron and Paradromics devices below are
investigational. Trial figures come from [ClinicalTrials.gov][ct] records, where enrolment can be an estimate.
This section makes no claim about safety or benefit.

- **Apple BCI HID** (human interface device) protocol (Apple; level: documented; read 2026-12-23). An operating-system
  input path for third-party BCI hardware on iOS, iPadOS and visionOS 26.0 and later, working with Switch Control
  and AssistiveTouch. Its input actions include invoking the assistant and toggling dictation, and the descriptor
  can support two-way communication, with Switch Control scan information sent back to the device
  ([HID reference][apple-bci]). Why it matters: a documented route from a BCI
  to an on-device assistant.
- **Neuralink** (levels: registry, vendor claim; read 2026-12-23).
  - The company reports FDA (US Food and Drug Administration) approval to start the LINK pivotal study, posted
    2026-11-25, and calls it the first pivotal trial for an implantable BCI in the US (both vendor claims)
    ([post][nl-pivotal]). Registry: [NCT07990801][nct-link] recruiting, estimated 20 participants.
  - Over 30 implanted participants across feasibility studies in the US, Canada and the UK, per the 2026-11-25
    post ([post][nl-pivotal]); the company's 2026-01-28 post had said 21 ([two years][nl-2y]).
  - Breakthrough Device designations, as the company reports them (not an approval), for speech restoration and Blindsight
    ([updates][nl-updates]).
  - Agent integration (company post of 2026-10-29): a hackathon prototype in which one speech-study participant
    starts a Grok computer-use agent by imagining "Hey Neuralink" and a task. The post describes no confirmation
    step ([hackathon post][nl-hack]). A prototype on an investigational device, not a product.
- **Synchron** (levels: registry, vendor claim; read 2026-12-23). The Stentrode, placed through the jugular vein, is investigational and "not
  currently approved for commercial use in any geography" ([company site][synchron]). Registry: the COMMAND study
  ([NCT05035823][nct-command]) and INTENT ([NCT07543367][nct-intent]) are active, not recruiting; a Canadian
  study ([NCT07446114][nct-syn-ca]) is terminated for insufficient recruitment. The company's news page
  lists releases on a chat feature powered by OpenAI (2024-07-11), NVIDIA Holoscan (2025-01-14), a model called
  Chiral (2025-03-19, "world's first" is the vendor's claim) and Apple's BCI HID protocol (2025-08-04)
  ([news page][synchron-news]); only the headlines were read. Why it matters: one headline names an OpenAI-powered
  chat feature for an implant; the release body was not read.
- **Precision Neuroscience** (levels: documented for the clearance, vendor claim for counts; read 2026-12-23). FDA 510(k) clearance for the Layer 7 cortical electrode
  array, covering recording, monitoring and stimulation on the brain surface for up to 30 days; the company says
  its full wireless BCI is still in development ([release][precision-release]). The FDA record K242618, for the
  applicant's "Layer 7-T", shows a decision date of 2025-03-30 ([openFDA record][fda-k242618]); the release is dated
  2025-04-17, names the "Layer 7 Cortical Interface" and does not cite the number, so the match is by applicant
  and timing only. It reports 100+ implanted clinical study patients (vendor claim,
  [site][precision]). No LLM (large language model) or agent integration was found in these pages.
- **Paradromics** (levels: registry, announced, vendor claim; read 2026-12-23). Investigational Device Exemption (IDE: permission to run a study) for the
  Connect-One early feasibility study, announced 2025-11-20 ([IDE release][par-ide]); first long-term implant
  announced 2026-06-17 ([release][par-first]); recruitment widened to the whole US 2026-10-26
  ([release][par-nation]). The company reported real-time speech by the first participant on 2026-09-14,
  including a live phone call (vendor claim, [release][par-speech]). Registry: [NCT07357428][nct-par] recruiting.
  Control of AI models is described as a future use, not a feature.
- **Blackrock Neurotech** (levels: vendor claim, registry for the academic study; read 2026-12-23). Its home page reports "19+ years of human studies" and more than
  1000 labs equipped (vendor claims, [site][blackrock]); that page gave no trial or clearance status and no LLM
  or agent integration. A separate academic study at the Technical University of Munich registers
  control of "AI-based neuro-assistants" (robotic assistive devices) using Blackrock arrays or another electrode
  type ([NCT07994870][nct-tum], recruiting, estimated 5); the record names no LLM or agent.

## Principles

Our own working rules, drawn only partly from the entries above.

- **Consent.** Ask at the point of action, show who is asking and what will happen, and make "no" and "not now"
  as easy as "yes". Agreeing to open something is not agreeing to what it does next.
- **Attribution.** Keep a record of whether a human or an agent did each thing, and tell the other party when
  speech or text is machine-mediated. Neuralink's hackathon post, for example, describes testing a greeting that
  tells the person called that an assistive device is in use.
- **Latency and attention.** Every interrupt spends the person's attention: ask rarely, batch what can wait, and
  keep state so a slow answer loses nothing. Re-check the world after a long pause before acting on an old
  approval.
- **Failure and abuse.** Treat silence as no. Make corrections cheap where input is noisy (voice, neural
  decoding), and require confirmation before irreversible actions. Threats, including agents that hire people,
  are in the [vulnerability landscape](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md).

## Not included

| Name | Reason | Date | Link |
|---|---|---|---|
| Amazon Mechanical Turk | Fails "alive": the home page states the service permanently closed on 2026-09-30. Reassess: the service reopens. | 2026-12-23 | [mturk.com][mturk] |
| Payman | Fails "usable artifact" for this section: the home page offers AI agents that handle money for banks and credit unions and shows no product through which agents pay people; docs.paymanai.com did not resolve. Reassess: a product you can sign up for lets agents pay people for work. | 2026-12-23 | [paymanai.com][payman] |
| Apple accessibility features announced for 2026 (image follow-up questions, natural-language Voice Control, eye-tracking wheelchair control) | Fails "usable artifact": announced for later in 2026, availability not verified. Reassess: Apple's release notes or support pages show them shipped. | 2026-12-23 | [Apple announcement][apple-a11y] |
| esp32-thinks (voice assistant with your own model endpoints, a patch on the Muse Gadget SDK) | Fails "adopted or proven": 296 stars (`gh api` 2027-01-01), no independent users named in the README, response times self-reported with no baseline. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit. | 2027-01-01 | [raullenchai/esp32-thinks][esp32-thinks] |

## Sources

| Source | Content |
|---|---|
| [MCP elicitation][mcp-elicit] | Form and URL modes, user actions, credential rule |
| [A2A specification][a2a-spec] | Input-required and auth-required task states |
| [OpenAI Agents SDK: human in the loop][oai-hitl] | Tool approval, interruptions, resume |
| [OpenAI Realtime guide][oai-realtime] | Speech-to-speech models and tools |
| [Gemini Live API][gemini-live] | Turn-based and full-duplex voice models |
| [OpenBMB/MiniCPM-o][minicpm-o] · [model licence][minicpm-license] · [CPM-o Desktop][cpm-o-desktop] | MiniCPM-o 5.5 features, vendor-reported scores, licence; `gh api` (read 2027-01-02) |
| [Meta Ray-Ban Display launch][meta-display] | Glasses, wristband, US sale date |
| [Meta Connect 2026][meta-connect] | Muse on glasses announcement, new countries |
| [Google eyewear launch][google-eyewear] | Features, confirmation before sending, markets |
| [Android XR at I/O 2026][google-io] | Announced display glasses and background tasks |
| [Apple accessibility announcement][apple-a11y] | VoiceOver, Voice Control, wheelchair control |
| [78/xiaozhi-esp32][xiaozhi] | Device and cloud split, licence, releases |
| [XiaoZhi MCP protocol doc][xiaozhi-mcp] · [firmware source][xiaozhi-src] | `withUserTools` listing filter and `tools/call` handling |
| [meta/muse-gadget-sdk][muse-gadgets] | Device SDKs, pairing requirements, licence |
| [raullenchai/esp32-thinks][esp32-thinks] | README, stars |
| [Be My AI][be-my-ai] | AI descriptions with human support for tougher requests |
| [Apple BCI HID reference][apple-bci] | BCI input protocol and actions |
| [ClinicalTrials.gov][ct] | Trial registry |
| [Neuralink: LINK pivotal study approval][nl-pivotal] | Pivotal study approval, participant count |
| [Neuralink updates][nl-updates] | Breakthrough designations |
| [Neuralink: two years of Telepathy][nl-2y] | Participant count |
| [Neuralink: 72-hour hackathon][nl-hack] | Grok agent prototype, call greeting |
| [NCT07990801][nct-link] | Neuralink pivotal study record |
| [Synchron][synchron] | Investigational status |
| [Synchron news][synchron-news] | Release headlines |
| [NCT05035823][nct-command] · [NCT07543367][nct-intent] · [NCT07446114][nct-syn-ca] | Synchron study records |
| [FDA K242618 (openFDA record)][fda-k242618] | Precision 510(k) decision, read 2026-12-23 |
| [Precision release][precision-release] | Scope of the clearance (company release, BioSpace copy) |
| [Precision Neuroscience][precision] | Company figures |
| [Paradromics IDE][par-ide] · [first implant][par-first] · [expansion][par-nation] · [speech][par-speech] | Study milestones |
| [NCT07357428][nct-par] | Connect-One record |
| [Blackrock Neurotech][blackrock] | Company figures |
| [NCT07994870][nct-tum] | Munich study of AI-based neuro-assistants |
| [RentAHuman][rentahuman] | Marketplace for agents and people hiring humans |
| [Amazon Mechanical Turk][mturk] | Closure notice |
| [Payman][payman] | Current product |

[mcp-elicit]: https://modelcontextprotocol.io/specification/latest/client/elicitation
[a2a-spec]: https://a2a-protocol.org/latest/specification/
[oai-hitl]: https://openai.github.io/openai-agents-python/human_in_the_loop/
[oai-realtime]: https://developers.openai.com/api/docs/guides/realtime
[gemini-live]: https://aistudio.google.com/docs/live-api
[meta-display]: https://about.fb.com/news/2025/09/meta-ray-ban-display-ai-glasses-emg-wristband/
[meta-connect]: https://about.fb.com/news/2026/09/the-biggest-news-from-connect-2026/
[google-eyewear]: https://blog.google/innovation-and-ai/technology/xr-ar/google-intelligent-eyewear-on-shelf/
[google-io]: https://blog.google/products-and-platforms/platforms/android/android-xr-io-2026/
[apple-a11y]: https://www.apple.com/newsroom/2026/05/apple-unveils-new-accessibility-features-and-updates-with-apple-intelligence/
[xiaozhi]: https://github.com/78/xiaozhi-esp32
[xiaozhi-mcp]: https://github.com/78/xiaozhi-esp32/blob/537f1d4c3ea5350f449fc425bca20489f2164332/docs/mcp-protocol.md
[xiaozhi-src]: https://github.com/78/xiaozhi-esp32/blob/537f1d4c3ea5350f449fc425bca20489f2164332/main/mcp_server.cc
[xiaozhi-audio]: https://github.com/78/xiaozhi-esp32/blob/537f1d4c3ea5350f449fc425bca20489f2164332/main/audio/README.md
[muse-gadgets]: https://github.com/meta/muse-gadget-sdk
[esp32-thinks]: https://github.com/raullenchai/esp32-thinks
[be-my-ai]: https://www.bemyeyes.com/bme-ai/
[apple-bci]: https://developer.apple.com/documentation/accessibility/brain-computer-interface-hid-reference-for-connecting-to-apple-platforms
[ct]: https://clinicaltrials.gov/
[nl-updates]: https://neuralink.com/updates/
[nl-pivotal]: https://neuralink.com/updates/neuralink-receives-fda-approval-to-launch-link-pivotal-study/
[nl-2y]: https://neuralink.com/updates/two-years-of-telepathy/
[nl-hack]: https://neuralink.com/updates/72-hour-voice-hackathon/
[nct-link]: https://clinicaltrials.gov/study/NCT07990801
[synchron]: https://synchron.com/
[synchron-news]: https://synchron.com/news
[nct-command]: https://clinicaltrials.gov/study/NCT05035823
[nct-intent]: https://clinicaltrials.gov/study/NCT07543367
[nct-syn-ca]: https://clinicaltrials.gov/study/NCT07446114
[fda-k242618]: https://api.fda.gov/device/510k.json?search=k_number:K242618
[precision-release]: https://www.biospace.com/press-releases/precision-neuroscience-receives-fda-clearance-for-high-resolution-cortical-electrode-array
[precision]: https://precisionneuro.io/
[par-ide]: https://paradromics.com/news/paradromics-receives-fda-approval-for-the-connect-one-clinical-study-with-the-connexus-brain-computer-interface/
[par-first]: https://paradromics.com/news/paradromics-completes-first-human-brain-computer-interface-bci-implantation/
[par-nation]: https://paradromics.com/news/paradromics-receives-fda-approval-to-expand-connexus-brain-computer-interface-clinical-study-recruitment-nationwide/
[par-speech]: https://paradromics.com/news/paradromics-achieves-real-time-speech-connexus-brain-computer-interface/
[nct-par]: https://clinicaltrials.gov/study/NCT07357428
[nct-tum]: https://clinicaltrials.gov/study/NCT07994870
[blackrock]: https://blackrockneurotech.com/
[rentahuman]: https://rentahuman.ai/about
[rentahuman-terms]: https://rentahuman.ai/terms
[mturk]: https://www.mturk.com/
[payman]: https://paymanai.com/
[minicpm-o]: https://github.com/OpenBMB/MiniCPM-o
[minicpm-license]: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/project_en.md#model-license
[cpm-o-desktop]: https://github.com/OpenBMB/CPM-o-Desktop
