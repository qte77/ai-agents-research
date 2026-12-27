---
title: Process Mining Landscape
purpose: Vendor-neutral map of process-mining platforms, open-source libraries and standards, how AI agents reach them, and process mining applied to agents' own traces.
created: 2026-12-27
updated: 2026-12-27
status: research
---

## What It Is

Process mining analyzes event logs, records of which activity happened, when, and for which case. Its three classic tasks are discovery (derive a process model from a log), conformance checking (compare a log with a model) and enhancement (enrich a model with data such as durations). Object-centric variants relate one event to several objects, for example an order and its invoices.

AI agents meet the field in three ways: as clients of a process-mining platform, as the analyst doing the mining, and as the process being mined.

## Commercial platforms: agent access

Agent access means a Model Context Protocol (MCP) server, an agent skill or an application programming interface (API). The stage is the one the cited page states, read 2026-12-27; "documented" means the page names none.

| Vendor | Agent access | Stage |
|---|---|---|
| Celonis | [Agent Tools (MCP) Asset][celonis-mcp]: MCP and OpenAPI tool calling for data search, key performance indicators (KPIs), process insights, actions and write-back, with OAuth 2.0 | Documented. A [Process Intelligence MCP Server][celonis-2025] was announced 2025-11-04 |
| Celonis | [Enterprise AI Platform][celonis-2026]: Context Model and Apollo; Process IQ with Microsoft | Context Model and Apollo announced as generally available (2026-12-02); Process IQ announced |
| SAP Signavio | [MCP Server][signavio-oct]: the beta focuses on read-only access to the Process Manager modelling repository (models, dictionary, relationships) | Beta in Lab Space |
| SAP Signavio | [Agent-led process mining exposed via MCP, and a Process Data Modeling Agent][signavio-oct] | Beta program; agent in beta |
| ServiceNow | [Process Intelligence MCP Server][sn-brazil] for querying results from assistants such as Claude or ChatGPT | Announced; general availability targeted for November 2026, shipment not confirmed |
| UiPath | [`uipath-process-mining` skill][uipath-sep] for coding agents: event log to published process app, with variant, rework and bottleneck analysis ([skills repository][uipath-skills], Apache-2.0) | [Public preview][uipath-sep] since 2026-09-16 |
| IBM | [IBM Process Mining MCP server][ibm-mcp], listed with access to processes and Data Analyst features | Documented |
| ARIS | [ARIS Process Context for Enterprise AI][aris]: processes, roles, systems, rules, risks and controls over MCP; includes object-centric process mining | Announced 2026-10-20 as available from 2026-10-26 (wire-release mirror) |
| Salesforce (Apromore) | Salesforce [completed its acquisition of Apromore][sf-apromore] on 2025-11-03. The [Apromore site][apromore] lists task mining, a copilot and agentic automation | Agent protocol access not determined |

Microsoft: see [Process mining and its MCP server][ms-pm].

## Open source

Stars and last push from the GitHub API, licenses from each repository's license file (read 2026-12-27).

| Project | What it is | License | Stars | Last push |
|---|---|---|---|---|
| [PM4Py][pm4py] | Python process-mining library | AGPL-3.0 | 1,109 | 2026-12-25 |
| [ProMoAI][promoai] | Natural language to process models, plus log-analysis agents | AGPL-3.0 | 81 | 2026-11-13 |
| [bupaR][bupar] | Core R package of a business process analysis suite | MIT | 62 | 2025-11-28 |
| [ocpa][ocpa] | Object-centric process analysis in Python | GPL-3.0 | 50 | 2025-05-23 |
| [rust4pm][rust4pm] | Rust process-mining library with Python bindings | Apache-2.0 or MIT | 44 | 2026-12-23 |
| [pm4js-core][pm4js] | JavaScript process-mining library | BSD-3-Clause | 40 | 2026-08-18 |

[ProM][prom], a plug-in based process mining workbench (version 6.16, read 2026-12-27), states a GNU General Public License (GPL) core, with plug-ins typically under the Lesser GPL.

The copyleft licenses above matter when a library is embedded in a product or service.

## Standards

| Standard | Status (read 2026-12-27) |
|---|---|
| [IEEE 1849-2023][ieee-xes], eXtensible Event Stream (XES) | Active Institute of Electrical and Electronics Engineers (IEEE) standard, published 2023-09-08, supersedes the 2016 edition |
| [Object-Centric Event Log (OCEL) 2.0][ocel] | Published format maintained at RWTH Aachen University |
| [Object-Centric Event Data (OCED)][oced] | Intended XES successor from the IEEE Task Force on Process Mining. White paper 2024; the standard is still being developed |

## LLM agents doing process mining

Large Language Model (LLM) agents can write and run the analysis code. Several platform features above do this (agent-led mining, coding-agent skills). In research, [PMAx][pmax] splits the work between an agent that writes analysis code, run locally, and an agent that interprets the results.

**PMAx data caveat** (arXiv 2603.15351 v1, a preprint submitted to a tool-demonstration track):

- The paper calls the architecture "privacy-preserving". Its introduction says it extracts "only lightweight structural metadata" and that "only a static “snapshot” of the data in form of present columns with their corresponding type is provided". Its architecture section says the abstraction includes "column names, data types, and attribute samples" and relies on data minimization.
- In the published demo run, [request file 001][pmax-req] contains the full list of activity names and up to ten sample values for each of 19 columns, including case, offer, event and resource identifiers, amounts, credit scores and timestamps. The demo log is the public Business Process Intelligence (BPI) Challenge 2017 loan dataset.
- Separately, in ProMoAI at commit `c78dea2e` (the repository the paper links), [the log abstraction][promoai-state] sends all activity names and up to three sample values per column. A [helper for result tables][promoai-utils] returns tables of fewer than 50 rows in full.

So the introduction's "only lightweight structural metadata" does not describe what these files show. Before pointing such a tool at sensitive logs, inspect the prompts it actually sends.

## Mining the agents' own behavior

An agent run leaves a trace of model calls, tool calls and handoffs. Treating it as an event log lets discovery and conformance checking show loops, variants and deviations from the intended process.

**Offered by vendors** (read 2026-12-27):

| Vendor | What the source says | Stage |
|---|---|---|
| ServiceNow | Its [product page][sn-product] says it mines system audit and AI agent execution logs; a [release post][sn-aus] covers looping, slow agents, handoffs and drift | Stated as available: since Zurich Patch 5, per the post |
| SAP | [Agent mining][sap-sapphire] in SAP AI Agent Hub, measuring path completion, conformance and activity coverage. A [reference architecture][sap-arch] describes OpenTelemetry traces turned into an event log, as the planned model for next-generation agents, which it says is not yet generally available | Announced with general availability planned for Q3 2026. The [product page][signavio-agents] and [Q3 highlights][sap-q3] use the present tense, but none of these pages states that it is generally available |
| Celonis | [Agent Mining with Microsoft Agent 365 reasoning traces][celonis-a365] | Integration opened in private preview on 2026-05-01; current stage not checked |
| Celonis (partner) | [Celonis Agent Miner by Bloomfilter][bloomfilter], across business processes, including software development | Launch announced by the partner, 2025-11-04 |

**Research and open source:**

- [Agent Behavior Mining][abm] (SAP and Umeå University, accepted at the Business Process Management (BPM) 2026 conference): an XES-compatible data model for agent events, aligned with OpenTelemetry generative-AI conventions, tried on 371 traces from a workshop multi-agent system. [Code][abm-code] is Apache-2.0; a [demo paper][abm-demo] runs it in SAP Signavio Process Intelligence.
- [Agentic AI process observability][ibm-obs] (IBM Research, workshop paper, 2025): process and causal discovery on agent trajectories to find behavioral variability.
- [AgenticHarvest][harvest] (IBM, [announced 2026-11-30][harvest-news]): a tool gateway that records each agent tool call as an OCEL 2.0 event, mines the processes and checks that an agent followed them. Apache-2.0, 10 stars (read 2026-12-27), so early.
- [AgentLTL][agentltl] (preprint): temporal-logic compliance checks on tool-call traces, adapting process conformance checking.
- [TraceCompiler][tracecompiler] (preprint): mines clusters of agent traces and compiles them into mostly deterministic workflows.

**Assessment:** the direction is real. ServiceNow states it as available; SAP and Celonis have announced or previewed it; the research is recent and tested at small scale or in preprints.

## Trajectory

- 2025-05: IBM Research preprint applies process discovery to [agent trajectories][ibm-obs].
- 2025-11-03: Salesforce [completes the Apromore acquisition][sf-apromore].
- 2025-11-04: Celonis announces an [MCP server][celonis-2025]; Bloomfilter announces its [Agent Miner app][bloomfilter].
- 2026-05-01: Celonis and Microsoft open the [Agent 365 integration][celonis-a365] in private preview.
- 2026-06: [Agent Behavior Mining][abm] paper.
- 2026-09-16: UiPath's [coding-agent skill][uipath-sep] enters public preview.
- 2026-10-20: ARIS announces [Process Context for Enterprise AI][aris].
- 2026-11-30: IBM announces [AgenticHarvest][harvest-news].
- 2026-12-02: Celonis announces its [Enterprise AI Platform][celonis-2026].

## Related

- [Agent observability methods][kb-obs] and [Claude Code monitoring and telemetry][kb-cc-otel]: where agent traces come from.
- [Workflow frameworks landscape][kb-workflows]: defining the intended process an agent should follow.
- [Agentic enterprise OS landscape][kb-eos]: the enterprise platforms several of these vendors belong to.
- [March 2026 paper digest][kb-rxiv]: the PMAx abstract summary; read it with the caveat above.

## Sources

| Source | Content |
|---|---|
| [Celonis MCP asset][celonis-mcp], [2025 release][celonis-2025], [2026 release][celonis-2026] | Agent access and platform announcements |
| [Celonis and Agent 365][celonis-a365], [Bloomfilter release][bloomfilter] | Celonis agent mining |
| [Signavio October 2026 update][signavio-oct], [agent page][signavio-agents] | Betas and agent mining wording |
| [SAP Sapphire guide][sap-sapphire], [architecture][sap-arch], [Q3 highlights][sap-q3] | SAP agent mining stage |
| [ServiceNow product page][sn-product], [Australia post][sn-aus], [Brazil post][sn-brazil] | Agentic-workflow mining and MCP server |
| [UiPath release notes][uipath-sep], [user guide][uipath-guide], [skills][uipath-skills] | UiPath skill |
| [IBM MCP repository][ibm-mcp], [AgenticHarvest][harvest], [announcement][harvest-news] | IBM |
| [ARIS release][aris], [Salesforce story][sf-apromore], [Apromore][apromore] | ARIS and Apromore |
| [PM4Py][pm4py], [ProMoAI][promoai], [bupaR][bupar], [ocpa][ocpa], [rust4pm][rust4pm], [pm4js][pm4js], [ProM][prom] | Open source |
| [IEEE 1849][ieee-xes], [OCEL][ocel], [OCED][oced] | Standards |
| [PMAx][pmax], [request file][pmax-req], [state.py][promoai-state], [utils.py][promoai-utils] | PMAx caveat |
| [Agent Behavior Mining][abm], [code][abm-code], [demo][abm-demo], [IBM observability][ibm-obs], [AgentLTL][agentltl], [TraceCompiler][tracecompiler] | Agent-trace research |

[celonis-mcp]: https://developer.celonis.com/mcp-server-asset/overview
[celonis-2025]: https://www.celonis.com/news/press/celonis-unveils-platform-innovations-to-power-the-ai-driven-composable-enterprise
[celonis-2026]: https://www.celonis.com/news/press/celonis-unveils-enterprise-ai-platform-for-reinventing-business-operations
[celonis-a365]: https://www.celonis.com/news/article/scaling-the-agentic-enterprise-with-microsoft-agent-365-and-celonis
[bloomfilter]: https://www.celonis.com/news/press/bloomfilter-unveils-agent-miner-app-to-observe-govern-agents
[signavio-oct]: https://www.signavio.com/post/october-2026-product-release-update/
[signavio-agents]: https://www.signavio.com/highlights/ai-agent-excellence/
[sap-sapphire]: https://www.sap.com/topics/events/sapphire/innovation-news-guide-2026
[sap-arch]: https://architecture.learning.sap.com/docs/ref-arch/3c8d50
[sap-q3]: https://news.sap.com/2026/10/ai-release-highlights-q3-2026/
[sn-product]: https://www.servicenow.com/products/process-mining.html
[sn-aus]: https://www.servicenow.com/community/process-mining-blog/what-s-new-for-process-and-task-mining-in-the-australia-release/ba-p/3508013
[sn-brazil]: https://www.servicenow.com/community/process-mining-blog/what-s-new-for-process-intelligence-in-the-brazil-release/ba-p/3601833
[uipath-sep]: https://docs.uipath.com/process-mining/automation-cloud/latest/release-notes/september-2026
[uipath-guide]: https://docs.uipath.com/coding-agents/standalone/latest/user-guide/process-mining
[uipath-skills]: https://github.com/UiPath/skills
[ibm-mcp]: https://github.com/IBM/mcp
[aris]: https://via.tt.se/pressmeddelande/4606327/aris-launches-process-context-for-enterprise-ai-reinforcing-position-as-the-essential-platform-for-ai-ecosystem?publisherId=259167&lang=en
[sf-apromore]: https://www.salesforce.com/news/stories/salesforce-signs-definitive-agreement-to-acquire-apromore/
[apromore]: https://apromore.com/
[ms-pm]: ../agents/microsoft-agent-stack-analysis.md#process-mining-and-its-mcp-server-read-2026-12-27
[pm4py]: https://github.com/process-intelligence-solutions/pm4py
[promoai]: https://github.com/fit-process-mining/ProMoAI
[bupar]: https://github.com/bupaverse/bupaR
[ocpa]: https://github.com/ocpm/ocpa
[rust4pm]: https://github.com/aarkue/rust4pm
[pm4js]: https://github.com/pm4js/pm4js-core
[prom]: https://promtools.org/
[ieee-xes]: https://standards.ieee.org/ieee/1849/10907/
[ocel]: https://www.ocel-standard.org/
[oced]: https://www.tf-pm.org/resources/oced-standard
[pmax]: https://arxiv.org/abs/2603.15351v1
[pmax-req]: https://github.com/fit-process-mining/PMAx-evaluation/blob/b5e4835de7d1ef801adbae77cf57097ba47f5fb1/llm_requests/001_openai_gpt_5_4_request.txt
[promoai-state]: https://github.com/fit-process-mining/ProMoAI/blob/c78dea2e36d5d9f0d3caa20597b4ff4517a7b2c1/promoai/agents/state.py#L113-L137
[promoai-utils]: https://github.com/fit-process-mining/ProMoAI/blob/c78dea2e36d5d9f0d3caa20597b4ff4517a7b2c1/promoai/agents/utils.py#L46-L51
[abm]: https://arxiv.org/abs/2606.20669
[abm-code]: https://github.com/A-rebmann/ABM
[abm-demo]: https://ceur-ws.org/Vol-4274/paper-39.pdf
[ibm-obs]: https://arxiv.org/abs/2505.20127
[harvest]: https://github.com/IBM/agenticharvest
[harvest-news]: https://www.ibm.com/new/announcements/agenticharvest-process-discovery-for-the-ai-agent-era
[agentltl]: https://arxiv.org/abs/2607.02599
[tracecompiler]: https://arxiv.org/abs/2608.02680
[kb-obs]: ../protocols/agent-observability-methods-analysis.md
[kb-cc-otel]: ../../cc-native/configuration/CC-monitoring-telemetry-analysis.md
[kb-workflows]: workflow-frameworks-landscape.md
[kb-eos]: agentic-enterprise-os-landscape.md
[kb-rxiv]: ../../research/rxiv-agentic-papers/2026-03.md
