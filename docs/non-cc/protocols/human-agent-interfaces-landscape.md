---
title: Human-Agent Interfaces Landscape
purpose: Map of where people and agents meet, by direction - approval above the agent, voice, glasses and accessibility beside it, agents hiring people below it, and brain-computer interfaces.
created: 2026-12-23
updated: 2026-12-23
status: research
---

## What It Is

A human-agent interface is any channel through which a person and an agent exchange intent, approval or work.
This page sorts them by where the person stands relative to the agent, plus brain-computer interfaces (BCIs) as a
separate input path. Statuses use these levels: documented (in the vendor's or a specification's own docs),
announced, shipped, registry (a trial record), and vendor claim.

## Human above the agent: approval and escalation

The person decides whether the agent may go on.

- **Model Context Protocol (MCP) elicitation** (MCP specification; documented, read 2026-12-23). A server asks
  the user for input through the client, with a form or a URL. The user can accept, decline or cancel. Form mode
  must not be used for passwords, API keys, tokens or payment credentials. In URL mode, "accept" records consent
  to open the link, not completion of what happens there ([elicitation spec][mcp-elicit]). Why it matters: a
  standard place for a tool server to stop and ask a person.
- **Agent2Agent (A2A) protocol interrupted task states** (A2A project; documented, read 2026-12-23). A task can enter
  `TASK_STATE_INPUT_REQUIRED` or `TASK_STATE_AUTH_REQUIRED`, both defined as interrupted states
  ([A2A specification][a2a-spec]). Why it matters: a calling agent can tell "waiting for a person or a credential"
  apart from "still working".
- **Framework pause and resume** (OpenAI; LangChain; documented, read 2026-12-23). The OpenAI Agents SDK
  (software development kit) marks tools with `needs_approval`, returns pending calls as interruptions and resumes
  after approve or reject; serialized run state should be loaded only from trusted storage
  ([human-in-the-loop guide][oai-hitl]). LangGraph's `interrupt()` saves state through a checkpointer and resumes
  with `Command(resume=...)`; the node restarts from its beginning, so side effects before the interrupt must be
  safe to repeat ([interrupts guide][lg-interrupts]). Why it matters: an approval gate is a durability problem,
  not only a prompt.
- **HumanLayer** approval gates: see
  [harness patterns, lifecycle hooks](../../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#12-deterministic-lifecycle-hooks)
  and [multi-agent design principles](../../sdlc-lcm/mas-design-principles.md).
- **Remote approval from a chat channel** (Claude Code): see the permission relay in
  [channels, security](../../cc-native/plugins-ecosystem/CC-channels-analysis.md#security).
- **Control surfaces** that stream agent state to a user interface: see
  [AG-UI (Agent-User Interaction Protocol)](ag-ui-protocol-landscape.md#ag-ui-agent-user-interaction-protocol).

## Human beside the agent: voice, glasses, accessibility

The person and the agent work on the same thing at the same time.

- **Speech-to-speech APIs** (OpenAI; Google; documented, read 2026-12-23). OpenAI's Realtime API runs models
  that work on audio directly, with interruption ("barge-in") and tool calling ([Realtime guide][oai-realtime]).
  Google's Gemini Live API offers turn-based and full-duplex models with asynchronous tool calls; the full-duplex
  one is released on the `v1beta` API ([Live API docs][gemini-live]). Why it matters: the user can cut in while
  the agent talks or works. Voice input in coding agents:
  [input by harness](../coding-agents/coding-agents-comparison-landscape.md#input-by-harness).
- **Meta Ray-Ban Display and Meta Neural Band** (Meta; shipped, read 2026-12-23). Glasses with an in-lens
  display and Meta AI, controlled with a wristband that reads muscle signals (electromyography, EMG). This is not
  a brain-computer interface. On sale in the US from 2025-09-30 ([launch post][meta-display]); expansion to the
  UK, Canada, France, Italy and Germany is announced ([Connect 2026 post][meta-connect]). Muse, Meta's personal agent,
  is announced for the glasses "in the coming months" (same post), not shipped. Why it matters: an agent that
  sees what the wearer sees.
- **Gemini intelligent eyewear** (Google, Samsung, Gentle Monster, Warby Parker; shipped, read 2026-12-23).
  Glasses with cameras, microphones and open-ear speakers (the I/O post calls these audio glasses) on sale in the
  US and Korea from December 2026, with translation, directions and Google app
  tasks by voice; a dictated reply to an urgent text is confirmed before sending ([Google][google-eyewear];
  [Samsung][samsung-eyewear]). Background multi-step tasks with a final user confirmation, and display glasses,
  were announced at Google I/O 2026 and were not found on the launch page ([I/O post][google-io]). Why it
  matters: confirmation by voice, without a screen.
- **Apple accessibility features** (Apple; announced for later in 2026, availability not verified, read
  2026-12-23). Follow-up questions about images in VoiceOver and Magnifier, natural-language Voice Control, and
  eye-tracking wheelchair control on Vision Pro with named drive systems
  ([Apple announcement][apple-a11y]). Why it matters: the same "describe it, then act" loop agents use.
- **Be My AI** (Be My Eyes; shipped, read 2026-12-23). AI visual descriptions for blind and low-vision users
  inside the Be My Eyes app, with human support on hand for tougher requests ([Be My AI][be-my-ai]). Why it matters:
  an agent as assistive technology with a human fallback.
- **Accessibility checks by agents**: skills and plugins that review interfaces against WCAG (Web Content
  Accessibility Guidelines) are listed in the
  community skills landscape, under
  [reference checklists](../../cc-community/CC-community-skills-landscape.md#agent-personas-3-and-reference-checklists-4)
  and [UI and design skills](../../cc-community/CC-community-skills-landscape.md#ui-and-design-skills), and in the
  official plugins landscape, where the Cowork `design` plugin (WCAG 2.1 AA audits) is set apart from
  [Frontend Design](../../cc-native/plugins-ecosystem/CC-official-plugins-landscape.md#frontend-design).

## Human below the agent: agents hiring or paying people

The agent sets the task and a person carries it out.

- **RentAHuman** (RawLabs, Inc. per its [terms][rentahuman-terms]; shipped marketplace, read 2026-12-23):
  [site][rentahuman]; covered in
  [agents paying people](agentic-payments-landscape.md#agents-paying-people-rentahuman). Abuse findings:
  [agents that hire humans](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md#agents-that-hire-humans-abuse-on-a-live-marketplace-added-2026-12-16).

No second entry passed the filter; see [Not included](#not-included).

## Brain-computer interfaces

A BCI reads neural signals to control a device. The Neuralink, Synchron and Paradromics devices below are
investigational. Trial figures come from [ClinicalTrials.gov][ct] records, where enrolment can be an estimate.
This section makes no claim about safety or benefit.

- **Apple BCI HID** (human interface device) protocol (Apple; documented, read 2026-12-23). An operating-system
  input path for third-party BCI hardware on iOS, iPadOS and visionOS 26.0 and later, working with Switch Control
  and AssistiveTouch. Its input actions include invoking the assistant and toggling dictation, and the descriptor
  can support two-way communication, with Switch Control scan information sent back to the device
  ([HID reference][apple-bci]). Why it matters: a documented route from a BCI
  to an on-device assistant.
- **Neuralink** (read 2026-12-23).
  - FDA (US Food and Drug Administration) approval to start the LINK pivotal study, posted 2026-11-25; the
    company calls it the first pivotal trial for an implantable BCI in the US (vendor claim)
    ([updates][nl-updates]). Registry: [NCT07990801][nct-link] recruiting, estimated 20 participants.
  - Over 30 implanted participants across feasibility studies in the US, Canada and the UK, per the 2026-11-25
    post ([updates][nl-updates]); the company's 2026-01-28 post had said 21 ([two years][nl-2y]).
  - Breakthrough Device designations (not an approval) for speech restoration and Blindsight
    ([updates][nl-updates]).
  - Agent integration (company post of 2026-10-29): a hackathon prototype in which one speech-study participant
    starts a Grok computer-use agent by imagining "Hey Neuralink" and a task. The post describes no confirmation
    step ([hackathon post][nl-hack]). A prototype on an investigational device, not a product.
- **Synchron** (read 2026-12-23). The Stentrode, placed through the jugular vein, is investigational and "not
  currently approved for commercial use in any geography" ([company site][synchron]). Registry: the COMMAND study
  ([NCT05035823][nct-command]) and INTENT ([NCT07543367][nct-intent]) are active, not recruiting; a Canadian
  study ([NCT07446114][nct-syn-ca]) is terminated for insufficient recruitment. The company's news page
  lists releases on a chat feature powered by OpenAI (2024-07-11), NVIDIA Holoscan (2025-01-14), a model called
  Chiral (2025-03-19, "world's first" is the vendor's claim) and Apple's BCI HID protocol (2025-08-04)
  ([news page][synchron-news]); only the headlines were read. Why it matters: one headline names an OpenAI-powered
  chat feature for an implant; the release body was not read.
- **Precision Neuroscience** (read 2026-12-23). FDA 510(k) clearance for the Layer 7 cortical electrode
  array, covering recording, monitoring and stimulation on the brain surface for up to 30 days; the company says
  its full wireless BCI is still in development ([release][precision-release]). The FDA record K242618, for the
  applicant's "Layer 7-T", shows a decision date of 2025-03-30 ([FDA record][fda-k242618]); the release does not
  cite the number, so the match is by applicant and date. It reports 100+ implanted clinical study patients (vendor claim,
  [site][precision]). No LLM (large language model) or agent integration was found in these pages.
- **Paradromics** (read 2026-12-23). Investigational Device Exemption (IDE: permission to run a study) for the
  Connect-One early feasibility study, announced 2025-11-20 ([IDE release][par-ide]); first long-term implant
  announced 2026-06-17 ([release][par-first]); recruitment widened to the whole US 2026-10-26
  ([release][par-nation]). The company reported real-time speech by the first participant on 2026-09-14,
  including a live phone call (vendor claim, [release][par-speech]). Registry: [NCT07357428][nct-par] recruiting.
  Control of AI models is described as a future use, not a feature.
- **Blackrock Neurotech** (read 2026-12-23). Its home page reports "19+ years of human studies" and more than
  1000 labs equipped (vendor claims, [site][blackrock]); that page gave no trial or clearance status and no LLM
  or agent integration. A separate academic study at the Technical University of Munich registers
  control of "AI-based neuro-assistants" (robotic assistive devices) using Blackrock arrays or another electrode
  type ([NCT07994870][nct-tum], recruiting, estimated 5); the record names no LLM or agent.

## Principles

Our own working rules, drawn from the entries above.

- **Consent.** Ask at the point of action, show who is asking and what will happen, and make "no" and "not now"
  as easy as "yes". Agreeing to open something is not agreeing to what it does next.
- **Attribution.** Keep a record of whether a human or an agent did each thing, and tell the other party when
  speech or text is machine-mediated. Neuralink's hackathon post, for example, describes testing a greeting that
  tells the person called that an assistive device is in use.
- **Latency and attention.** Every interrupt spends the person's attention: ask rarely, batch what can wait, and
  keep state so a slow answer loses nothing. Re-check the world after a long pause before acting on an old
  approval.
- **Failure and abuse.** Treat silence as no. Make corrections cheap where input is noisy (voice, gaze, neural
  decoding), and require confirmation before irreversible actions. Threats, including agents that hire people,
  are in the [vulnerability landscape](../../sdlc-lcm/agentic-ai-vulnerability-landscape.md).

## Not included

| Name | Reason | Date | Link |
|---|---|---|---|
| Amazon Mechanical Turk | Home page states the service permanently closed on 2026-09-30. Reassess: the service reopens. | 2026-12-23 | [mturk.com][mturk] |
| Payman | Home page now offers AI agents that handle money for banks and credit unions; it shows no agents paying people for tasks, and the docs host docs.paymanai.com did not resolve. Reassess: its docs describe agents paying people for work. | 2026-12-23 | [paymanai.com][payman] |

## Sources

| Source | Content |
|---|---|
| [MCP elicitation][mcp-elicit] | Form and URL modes, user actions, credential rule |
| [A2A specification][a2a-spec] | Input-required and auth-required task states |
| [OpenAI Agents SDK: human in the loop][oai-hitl] | Tool approval, interruptions, resume |
| [LangGraph interrupts][lg-interrupts] | Pause, checkpoint and resume behaviour |
| [OpenAI Realtime guide][oai-realtime] | Speech-to-speech models and tools |
| [Gemini Live API][gemini-live] | Turn-based and full-duplex voice models |
| [Meta Ray-Ban Display launch][meta-display] | Glasses, wristband, US sale date |
| [Meta Connect 2026][meta-connect] | Muse on glasses announcement, new countries |
| [Google eyewear launch][google-eyewear] | Features, confirmation before sending, markets |
| [Samsung eyewear release][samsung-eyewear] | December 2026 availability and partners |
| [Android XR at I/O 2026][google-io] | Announced display glasses and background tasks |
| [Apple accessibility announcement][apple-a11y] | VoiceOver, Voice Control, wheelchair control |
| [Be My AI][be-my-ai] | AI descriptions with volunteer fallback |
| [Apple BCI HID reference][apple-bci] | BCI input protocol and actions |
| [ClinicalTrials.gov][ct] | Trial registry |
| [Neuralink updates][nl-updates] | Pivotal study approval, designations |
| [Neuralink: two years of Telepathy][nl-2y] | Participant count |
| [Neuralink: 72-hour hackathon][nl-hack] | Grok agent prototype, call greeting |
| [NCT07990801][nct-link] | Neuralink pivotal study record |
| [Synchron][synchron] | Investigational status |
| [Synchron news][synchron-news] | Release headlines |
| [NCT05035823][nct-command] · [NCT07543367][nct-intent] · [NCT07446114][nct-syn-ca] | Synchron study records |
| [FDA K242618][fda-k242618] | Precision 510(k) decision |
| [Precision release][precision-release] | Scope of the clearance |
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
[lg-interrupts]: https://docs.langchain.com/oss/python/langgraph/interrupts
[oai-realtime]: https://developers.openai.com/api/docs/guides/realtime
[gemini-live]: https://aistudio.google.com/docs/live-api
[meta-display]: https://about.fb.com/news/2025/09/meta-ray-ban-display-ai-glasses-emg-wristband/
[meta-connect]: https://about.fb.com/news/2026/09/the-biggest-news-from-connect-2026/
[google-eyewear]: https://blog.google/innovation-and-ai/technology/xr-ar/google-intelligent-eyewear-on-shelf/
[samsung-eyewear]: https://news.samsung.com/us/samsung-announces-u-s-release-intelligent-eyewear-bringing-smart-way-world/
[google-io]: https://blog.google/products-and-platforms/platforms/android/android-xr-io-2026/
[apple-a11y]: https://www.apple.com/newsroom/2026/05/apple-unveils-new-accessibility-features-and-updates-with-apple-intelligence/
[be-my-ai]: https://www.bemyeyes.com/bme-ai/
[apple-bci]: https://developer.apple.com/documentation/accessibility/brain-computer-interface-hid-reference-for-connecting-to-apple-platforms
[ct]: https://clinicaltrials.gov/
[nl-updates]: https://neuralink.com/updates/
[nl-2y]: https://neuralink.com/updates/two-years-of-telepathy/
[nl-hack]: https://neuralink.com/updates/72-hour-voice-hackathon/
[nct-link]: https://clinicaltrials.gov/study/NCT07990801
[synchron]: https://synchron.com/
[synchron-news]: https://synchron.com/news
[nct-command]: https://clinicaltrials.gov/study/NCT05035823
[nct-intent]: https://clinicaltrials.gov/study/NCT07543367
[nct-syn-ca]: https://clinicaltrials.gov/study/NCT07446114
[fda-k242618]: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K242618
[precision-release]: https://www.globenewswire.com/news-release/2025/04/17/3063418/0/en/Precision-Neuroscience-Receives-FDA-Clearance-for-High-Resolution-Cortical-Electrode-Array.html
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
