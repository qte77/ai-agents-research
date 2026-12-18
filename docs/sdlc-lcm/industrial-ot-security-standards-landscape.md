---
title: Industrial and OT Security Standards for AI Agents
purpose: What IEC 62443 and adjacent industrial security standards, guidance and controls ask for, and how their ideas map to agents placed near plant systems.
created: 2026-12-18
updated: 2026-12-18
status: reference
---

**Details:** IEC 62443 and its neighbours, read from public pages on 2026-12-18. The paid standards were not read, so this doc names their concepts and never their clause or requirement numbers. Not legal, safety or certification advice.

## What It Is

Operational technology (OT) is the hardware and software that measures or moves physical things: programmable logic controllers (PLCs), operator screens, safety systems. [NIST SP 800-82][sp80082] describes it as systems that interact with the physical environment, with performance, reliability and safety needs that office IT does not have.

IEC 62443 is the main standard series for securing it. This doc covers it here for two reasons:

- **Agents are arriving in plants.** Vendors ship Model Context Protocol (MCP) servers and engineering agents for PLCs and plant software (see [vendor servers][mfg-mcp] and [below](#agents-in-plants-evidence-and-products)).
- **The ideas transfer (our reading).** OT security plans for a component that fails or is taken over, and keeps the plant safe anyway. That is a good starting point for an agent too.

**Short answer:**

- We found no official IEC or ISA document that applies 62443 to AI agents. We searched the web on 2026-12-18 and read ISA's series page and an archived IEC topic page. OWASP publishes [its own mapping](#mapping-to-agent-controls).
- The closest official text is government guidance: joint principles for AI in OT (December 2025) and for agentic AI in general (2026). Both are [summarised below](#government-guidance-on-ai-in-ot).
- That guidance advises strongly against language models making safety decisions, and advises limiting active control by AI without a human in the loop.

## IEC 62443 in brief

The series covers industrial automation and control systems (IACS). IEC technical committee 65 develops it with ISA's committee ISA99. IEC treats it as a horizontal standard: sector standards for OT should build on it ([Wikipedia][wiki]). An archived [IEC topic page][iec-term] lists uses beyond factories, such as critical infrastructure, health and transport.

| Part | Subject | Edition |
|---|---|---|
| 1-1, 1-5 | Concepts and models; rules for security profiles | Technical specifications, 2009 and 2023 |
| [2-1][iec-21] | Security programme of the asset owner | Ed. 2.0, 2024 |
| 2-3, 2-4 | Patch management (technical report); requirements for service providers | 2015; Ed. 2.0, 2023 |
| 3-1 | Security technologies (technical report) | 2009 |
| 3-2 | Risk assessment, zones and conduits, target security levels | 2020 |
| [3-3][iec-33] | System requirements and security levels | Ed. 1.0, 2013 |
| 4-1 | Secure product development lifecycle | 2018 |
| 4-2 | Technical requirements for components | 2019 |
| 6-1 | Evaluation method for part 2-4 | Technical specification, 2024 |

Editions are from [Wikipedia][wiki]; 2-1 and 3-3 were checked in the IEC store. Wikipedia also lists work on 1-6 (industrial internet of things), 2-2 (security protection) and 6-2 (evaluation method for 4-2).

Ideas used in the rest of this doc (from [Wikipedia][wiki] unless linked otherwise):

- **Roles.** Asset owner, product supplier and service provider each have their own duties.
- **Zones and conduits.** A zone groups assets with the same security needs. A conduit groups the communication between zones. Gateways between zones deny by default, can cut a zone off completely ("island mode"), and let nothing through when they fail.
- **Security levels (SL).** They describe the attacker to withstand: SL 1 accidental misuse, SL 2 intentional misuse with simple means, SL 3 sophisticated means, moderate resources and automation knowledge, SL 4 sophisticated means with extensive resources and high motivation. SL 0 asks for nothing. Levels apply per technical requirement, so "an SL 3 product" is not a valid general label.
- **Maturity levels.** Processes are rated separately: initial, managed, defined, improving.
- **Compensating measures.** Control systems can run for more than twenty years, so [part 2-1][iec-21] lets the owner cover what old equipment cannot do with other measures.

**Certification:** [ISASecure][isasecure] certifies development processes (4-1), components (4-2) and systems (3-3) through accredited bodies. IECEE, the IEC's conformity scheme, also certifies to parts of the series ([archived IEC page][iec-term]). These schemes certify products and processes. For credentials held by people, see the [certifications landscape][certs].

**ISA and AI tools:** [ISA's series page][isa] says ISA prohibits using its standards and intellectual property in AI tools. Check the terms before giving a 62443 document to an agent, even a copy you paid for. We opened none for this doc.

## Mapping to agent controls

This table is **our reading**, not a published crosswalk and not a compliance statement. The middle column uses the sources above and MITRE's [mitigations for industrial systems][attack-mit] (the M numbers). "Harness" means the [software around the model][harness].

| Idea in OT security | What it asks for | For an agent | Where this corpus covers it |
|---|---|---|---|
| Zones and conduits; network segmentation (M0930), allowlists (M0807) | Split the network, deny by default, allow named connections | Run the agent in its own zone and allow only listed outgoing connections. Export data to it instead of letting it reach in | [Sandbox limits][sb-limits], [sandbox platforms][sb-platforms] |
| Target security level | Set protection per zone from a risk assessment | Derive the agent's allowed actions from the zone it touches, not from how capable the model is | Partly: [guardrail layers][vuln-layers] covers where limits can sit, not zones |
| Least privilege; authorization enforcement (M0800) | Only the rights a role needs | Read-only by default; short-lived rights for one task | [Authorize the agent][id-authz], [just-in-time rights][id-jit] |
| Software process and device authentication (M0813) | Devices and software prove who they are | Give the agent its own identity, separate from users and machines, also in logs | [Authenticate the agent][id-authn] |
| Validate program inputs (M0818) | Check that values are inside the operating range | Put a fixed check between the agent's proposal and the controller. The model does not approve its own writes | [Execution brokers][seb-arch], [approval reuse attack][vuln-loop] |
| Safety instrumented systems (M0812), watchdog timers (M0815) | An extra protection layer; quick detection of an unresponsive system | Safety functions work without the agent, and the agent cannot change them | Not covered for industrial systems |
| Fail closed, island mode, redundancy (M0811) | Keep the plant safe when a part fails | Be able to disconnect the agent and carry on manually or with classic automation. Practise it | Named as a [gap][gaps]: no doc owns containment and recovery |
| Secure development lifecycle (part 4-1) | Security work in every product phase | The supplier of the agent, its harness and its MCP servers shows how they are built, tested and patched | [Agent security lifecycle][lifecycle] |
| Roles | Every duty has an owner | Say who answers for the model, the harness, the connectors and the plant. A managed agent provider would hold two roles, supplier and service provider | Not covered |

What does not transfer well:

- **Security levels rate resistance to attackers.** They say nothing about an agent that is wrong without being attacked. That belongs to functional safety (protection against faults and errors) and to evaluation.
- **Testing once is not enough.** As we read them, most controls above assume that a component behaves the same way each time. The joint guidance asks for continued validation and for watching model drift.

**OWASP's mapping:** the OWASP GenAI Security Project publishes a [crosswalk][crosswalk] that maps its top ten risks for agentic applications to ISA/IEC 62443. It is OWASP's work, not ISA's or IEC's. Its README says that most mapped controls outside one OWASP standard have not been reviewed yet (read 2026-12-18). The mapping cites 62443 requirement numbers, which we neither checked nor copied.

## Government guidance on AI in OT

### Principles for AI in OT (3 December 2025)

Written by CISA, the NSA's AI Security Center, the FBI and agencies from Australia, Canada, Germany, the Netherlands, New Zealand and the UK ([CISA page][cisa-ot], [Canadian page][ccc-ot]). CISA's page now says "Super Intelligence" where the 2025 document says "Artificial Intelligence". That page gives no reason, but CISA's [agentic AI page][cisa-agentic] explains the term with US Executive Order 14434. The subject is the same. The four principles: understand AI, consider its use in OT, set up governance and assurance, and build in oversight and failsafe practices.

Points that matter most for agents:

- **Language models and safety decisions.** The text says AI such as LLMs "almost certainly should not be used to make safety decisions for OT environments".
- **Placement.** In the Purdue model of plant levels, predictive models usually sit in the operational levels (0 to 3). LLMs usually sit in the business levels (4 and 5), possibly working on data exported from OT.
- **Direction of data.** Prefer designs that push data out of OT, or pass it through an intermediary (broker), over lasting inbound access. Use one-way transfer and audited staging buffers toward business networks.
- **Active control.** Limit control by AI without a human in the loop.
- **Testing.** Use test infrastructure and simulated environments before production.
- **Operation.** Define safe operating bounds, detect drift, log AI decisions under an identity that differs from users and machines, and add AI to incident-response plans.
- **People.** Relying on AI can erode the manual skills that staff need when it fails.

### Careful adoption of agentic AI services (May 2026, revised 11 December 2026)

[Joint guidance][cisa-agentic] for agentic AI in general, not only OT. It points to the OT principles above.

- Use agents for low-risk, non-sensitive tasks, and never give them broad or unrestricted access.
- Enforce approval limits in the harness or the infrastructure, not through the model's judgement alone. Prefer deterministic rules for security-critical actions.
- Make each agent a distinct principal with its own keys or certificates and short-lived credentials for one task.
- Start with tight limits on autonomy, connectors and egress. Loosen them only when operating evidence supports it.
- Plan the fallback: revoke credentials, disable connectors, shut tools down, return to a known-good policy.
- The December revision defines the harness and treats a managed service provider as a security-critical dependency.

## Adjacent standards and rules

Only pages read on 2026-12-18 are listed.

| Document | Type | Relevance | Status |
|---|---|---|---|
| [NIST SP 800-82 Rev. 3][sp80082] | US guide to OT security | Typical topologies, threats and countermeasures | Final, September 2023. [Rev. 4 draft][sp80082r4] of 2026-09-21 aligns with Cybersecurity Framework 2.0 and adds zero-trust guidance; comments closed 2026-11-30 |
| [NIST control overlays][cosis] (COSIS, Control Overlays for Super Intelligence Systems; until October 2026 COSAiS, for Securing AI Systems) | Selections of NIST's general security controls (SP 800-53), adapted to AI | Use cases include single-agent and multi-agent systems | Drafts IR 8605 and 8605A (predictive systems) of 2026-12-11, comments until 2027-02-12; generative and agentic volumes planned for 2027 |
| [NIST IR 8596][ir8596] (Cyber AI Profile) | Profile of the Cybersecurity Framework | Links AI risks to a framework many operators already use | Preliminary draft, 2025-12-16 |
| [NIST agent standards initiative][caisi] | Programme | Includes research on agent authentication and identity | Running |
| [ETSI EN 304 223][etsi-en] | European standard: security baseline for AI | 13 principles over five lifecycle phases. Permissions of the AI system on other systems only as needed, human responsibility, logging of system and user actions | V2.1.1, December 2025; guide in [TR 104 128][etsi-tr] |
| [IEC TR 63069][iec-63069] | Technical report | How to apply functional safety (IEC 61508) and IEC 62443 together | Ed. 1.0, 2019 |
| [IEC 62351][iec-62351] | Standard series | Communication security in power systems | Collection dated 2026; parts have their own dates |
| [BSI TR-03183][bsi] | German technical guideline | Early guide to the Cyber Resilience Act: general requirements, software bill of materials (SBOM), vulnerability reports | Not binding; to be replaced by European standards |
| [EU Machinery Regulation 2023/1230][machinery] | EU law | Covers cyber-safety of safety control systems and compliance-relevant software | Applies from 2027-01-20; guide due in 2027 |
| [NIS2 Directive][nis2] | EU law | Security duties for operators in 18 critical sectors | Transposition was due 2024-10-17; changes proposed 2026-01-20 |
| [MITRE ATT&CK for ICS][attack-ics] | Knowledge base | Attack techniques and mitigations for industrial systems; use it for threat models | Maintained |

Named for orientation; the documents were not read and nothing here relies on them: NERC CIP (power grid, North America), ISO/SAE 21434 (road vehicles), IEC 81001-5-1 (health software), ISO/IEC 27019 (energy utilities), and ISO/IEC work on AI in functional safety (TR 5469, TS 22440) and on AI security (27090).

### Cyber Resilience Act and IEC 62443

The [release evidence section][sf-evidence] owns the dates of the EU Cyber Resilience Act (CRA). The open question here is whether following 62443 will show conformity. The sources differ in emphasis:

- The [European Commission][ec-cra-std] asked for 41 supporting standards. In November 2026 it extended the deadline for all product-specific and some general ones by three months. CEN and CENELEC [published the first two][cen-cra], EN 40000-1-1 and EN 40000-1-2, in 2026. Neither page mentions 62443.
- [Wikipedia][wiki] reports that the standards bodies accepted the request in April 2025 and that a CENELEC group is adapting EN IEC 62443 for the CRA, with 2026 amendments to parts 4-1 and 4-2.
- A [secondary status report][cvdportal] of 3 December 2026 says parts 4-1 and 4-2 are **not** expected to be cited in the EU's Official Journal, so they would give no presumption of conformity (the legal assumption that a product following a cited standard meets the law). It expects that only from the separate EN 50770 series for OT products, with 62443 as technical basis.

We did not find the Commission or CEN-CENELEC confirming either account. Our advice: do not present a 62443 certificate as proof of CRA conformity until the Official Journal cites it.

## Agents in plants: evidence and products

**Research** (arXiv abstracts read; results are the authors'):

- [PLCBench][plcbench] (August 2026) let agents from five LLM families attack four commercial PLCs, each with four workloads. 75 of 240 runs (31.3%) reached and held the physical objective. 98 runs stopped before they read a valid value from the PLC. 62 runs changed a value that affects the process but did not hold the effect. These groups add up to 235; the abstract does not describe the other five. Reaching a PLC is therefore not the same as controlling the process, but nearly a third of the runs did.
- [Assistant at two gas power plants][powerplant] (November 2026): fixed execution plans instead of an LLM that calls tools used 20 times fewer tokens and cut median latency to a third on 40 questions. The LLM was left with explaining results and, as a fallback, recognising what was asked.
- [Agents for security documentation][oscal] (July 2026): an MCP-based pipeline turned system descriptions into NIST's OSCAL format for a synthetic water utility and found 90% of the expected vulnerabilities. The remaining mistakes came mostly from the first step, reading the assets out of the description. The authors say this makes them quick to review by hand.
- [SpecPLC][specplc] (December 2026): safety rules generated with the PLC hardware in mind found 21% more program-and-PLC bug pairs than an existing tool given the same hardware profiles, on 14 emulated PLC configurations.

**Products** (vendor statements, not tested):

- [Beckhoff TwinCAT CoAgent][beckhoff] connects as an MCP client to servers for PLC code, I/O and operator screens. It supports local models for plants without internet access. Beckhoff says engineers approve every result. A version for running plants is announced.
- [Siemens Eigen Engineering Agent][eigen] writes PLC code and scripts for operator screens in TIA Portal, Siemens' engineering software. Siemens reports more than 100 companies using it.
- More vendor servers, with their read and write limits, are in the [manufacturing table][mfg-mcp].

Both products work in engineering, before code reaches a controller. The joint guidance is most cautious about the next step, agents that act on a running plant.

## A starting checklist

Our synthesis of the sources above, for a first agent near OT:

1. Choose a read-only task on exported data, outside the control network.
2. Write down the zone, the connections and the owner of each part: model, harness, connectors, plant.
3. Keep safety functions independent of the agent.
4. If the agent may propose changes, check them with fixed rules and have an engineer approve them. Test in a simulation first.
5. Give the agent its own identity and short-lived rights. Log each tool call.
6. Practise running without the agent, including cutting its access.

## Gaps and Trajectory

The points below are our inference, except for the dates.

- **No agent profile for 62443 from ISA or IEC found.** Government guidance, NIST overlays and OWASP's mapping came first. The agentic overlay planned for 2027 is the document to watch.
- **From advice to wording that can be checked.** ETSI's standard and the NIST overlays state AI security as requirements or controls. That should make audits easier, also for suppliers of agents.
- **Engineering first, operation next.** Beckhoff's announced version for operations is an early sign, from a small number of vendor pages.
- **Dates ahead:** 2027-01-20 (Machinery Regulation applies), 2027-02-12 (NIST comments close), 2027 (agentic overlay, Machinery guide); for the CRA see the [release evidence section][sf-evidence].

## Cross-References

- [Agent security across the lifecycle][lifecycle]: stages, recurring practices and corpus gaps
- [AI security and governance][gov-xmap]: how the general AI frameworks relate
- [Vendor MCP servers for manufacturing][mfg-mcp]: products and their access limits
- [Security hub][hub]: all security pointers

## Sources

All read on 2026-12-18. Two of the pages this doc started from could not be read live, because `iec.ch` answered our requests with HTTP 403. The IEC topic page was read from an archived copy of 2026-01-27. IEC's blog post "Understanding IEC 62443" could not be read, live or archived, so nothing here relies on it. The joint guidance was read as PDF on the NSA's file server, which blocks link checkers; the CISA pages are linked instead.

| Source | Content |
|---|---|
| [Wikipedia: IEC 62443][wiki] (secondary) | Parts, roles, levels, zones, CRA section |
| [ISA: ISA/IEC 62443 series][isa] | Series overview, notice on AI tools |
| [IEC topic page][iec-term] (archived; the live address is `iec.ch/taxonomy/term/778`) | Fields of use, certification |
| [IEC 62443-2-1][iec-21] · [IEC 62443-3-3][iec-33] · [IEC TR 63069][iec-63069] · [IEC 62351][iec-62351] | Store abstracts only |
| [ISASecure][isasecure] | Certification schemes |
| [CISA: AI in OT][cisa-ot] · [Canadian Centre for Cyber Security][ccc-ot] · [CISA: agentic AI services][cisa-agentic] | Joint guidance |
| [NIST SP 800-82 Rev. 3][sp80082] · [Rev. 4 draft][sp80082r4] · [control overlays][cosis] · [IR 8596][ir8596] · [agent standards initiative][caisi] | Abstracts and project pages |
| [ETSI EN 304 223][etsi-en] · [ETSI TR 104 128][etsi-tr] · [ETSI announcement][etsi-press] | AI security baseline |
| [MITRE ATT&CK for ICS][attack-ics] · [mitigations][attack-mit] | Techniques, mitigation numbers |
| [Commission: CRA standards][ec-cra-std] · [CEN-CENELEC news][cen-cra] · [CVD Portal][cvdportal] (secondary) | CRA and standards |
| [Commission: machinery][machinery] · [Commission: NIS2][nis2] · [BSI TR-03183][bsi] | EU and German rules |
| [PLCBench][plcbench] · [power-plant assistant][powerplant] · [OSCAL pipeline][oscal] · [SpecPLC][specplc] | Abstracts |
| [Beckhoff][beckhoff] · [Siemens][eigen] | Vendor claims |
| [OWASP GenAI Crosswalk][crosswalk] | OWASP's mapping, not checked; OWASP's [GenAI site][owasp-genai] links to the organisation that hosts it |

[attack-ics]: https://attack.mitre.org/matrices/ics/
[attack-mit]: https://attack.mitre.org/mitigations/ics/
[beckhoff]: https://www.beckhoff.com/en-us/company/press/open-model-independent-ai-assistance-for-automation-programming-and-controls-engineering-2026-06.html
[bsi]: https://www.bsi.bund.de/EN/Themen/Unternehmen-und-Organisationen/Standards-und-Zertifizierung/Technische-Richtlinien/TR-nach-Thema-sortiert/tr03183/TR-03183_node.html
[caisi]: https://www.nist.gov/caisi/ai-agent-standards-initiative
[ccc-ot]: https://www.cyber.gc.ca/en/news-events/joint-guidance-principles-secure-integration-artificial-intelligence-operational-technology
[cen-cra]: https://www.cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-11-19-cra-standards-en-40000-1-1-and-en-40000-1-2/
[certs]: ai-certifications-landscape.md#scope-three-kinds-of-credential
[cisa-agentic]: https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services
[cisa-ot]: https://www.cisa.gov/resources-tools/resources/principles-secure-integration-artificial-intelligence-operational-technology
[cosis]: https://csrc.nist.gov/projects/cosais
[crosswalk]: https://github.com/GenAI-Security-Project/crosswalk/blob/main/agentic-top10/Agentic_ISA62443.md
[cvdportal]: https://cvdportal.com/news/cen-cenelec-vertical-cra-standards-status-3-december-2026
[ec-cra-std]: https://digital-strategy.ec.europa.eu/en/policies/cra-standardisation
[eigen]: https://www.siemens.com/en-us/company/insights/industrial-ai-changes-automation-engineers-work/
[etsi-en]: https://www.etsi.org/deliver/etsi_en/304200_304299/304223/02.01.01_60/en_304223v020101p.pdf
[etsi-press]: https://www.etsi.org/newsroom/press-releases/2627-etsi-releases-world-leading-standard-for-securing-ai
[etsi-tr]: https://www.etsi.org/deliver/etsi_tr/104100_104199/104128/01.01.01_60/tr_104128v010101p.pdf
[gaps]: agent-security-lifecycle-landscape.md#gaps
[gov-xmap]: ai-security-governance-analysis.md#cross-framework-mapping
[harness]: agentic-engineering-disciplines-landscape.md#framework-harness-runtime-and-builder
[hub]: ../_topics/security.md#topic-hub-security
[id-authn]: agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal
[id-authz]: agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable
[id-jit]: agent-identity-auth-landscape.md#one-time--just-in-time-permissions
[iec-21]: https://webstore.iec.ch/en/publication/62883
[iec-33]: https://webstore.iec.ch/en/publication/7033
[iec-62351]: https://webstore.iec.ch/en/publication/6912
[iec-63069]: https://webstore.iec.ch/en/publication/31421
[iec-term]: https://web.archive.org/web/20260127032208/https://iec.ch/taxonomy/term/778
[ir8596]: https://csrc.nist.gov/pubs/ir/8596/iprd
[isa]: https://www.isa.org/standards/isa-62443-series-of-standards
[isasecure]: https://isasecure.org/certification
[lifecycle]: agent-security-lifecycle-landscape.md#the-stage-spine
[machinery]: https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en
[mfg-mcp]: ../cc-native/plugins-ecosystem/CC-business-api-integrations.md#manufacturing-and-industrial-plm-mes-cmms-plc
[nis2]: https://digital-strategy.ec.europa.eu/en/policies/nis2-directive
[oscal]: https://arxiv.org/abs/2607.08288
[owasp-genai]: https://genai.owasp.org/
[plcbench]: https://arxiv.org/abs/2608.26882
[powerplant]: https://arxiv.org/abs/2611.20398
[sb-limits]: ../cc-native/sandboxing/CC-sandboxing-analysis.md#known-limitations
[sb-platforms]: ../cc-native/sandboxing/CC-sandbox-platforms-landscape.md#platform-comparison
[seb-arch]: sovereign-execution-brokers-analysis.md#architecture-proposal--admission--execution
[sf-evidence]: software-factory-landscape.md#release-evidence-stack
[sp80082]: https://csrc.nist.gov/pubs/sp/800/82/r3/final
[sp80082r4]: https://csrc.nist.gov/pubs/sp/800/82/r4/ipd
[specplc]: https://arxiv.org/abs/2612.09115
[vuln-layers]: agentic-ai-vulnerability-landscape.md#guardrail-layers-a-comparison
[vuln-loop]: agentic-ai-vulnerability-landscape.md#loopjacking--approval-granted-for-one-operation-used-for-another
[wiki]: https://en.wikipedia.org/wiki/IEC_62443
