---
title: AI and Agent Certifications Landscape
purpose: What certification bodies and platform vendors now test about AI agents, by credential, domain weights and dated launches, with a labelled inference on where the market is heading.
created: 2026-11-29
updated: 2026-12-29
status: reference
---

**Details:** descriptive survey of credential content, not an endorsement of any exam. Every status, date,
weight and price was read at its first-party page on 2026-11-29 (marked once per table header; rows added later carry
their own read date); coverage is partial (see
[Not included](#not-included)).

## What It Is

A comparison of what AI and agent credentials examine, so a reader can see which agent topics (tool use, MCP,
multi-agent design, guardrails, identity, observability) have become testable. The corpus scope is AI agents
and Claude Code, so the frame is "what certification bodies and platform vendors now test about agents", not a
buyer's guide.

## Scope: three kinds of credential

| Kind | Meaning | Examples here |
|---|---|---|
| Proctored exam | Supervised, identity-checked, scored against a pass mark | AIP-C01, MCPA, the Databricks exams |
| Course or completion certificate | Earned by finishing a course and passing its assessment; not a supervised exam | CompTIA AI Agent Essentials, OpenAI Academy, Hugging Face Agents Course |
| Partner-only credential | A proctored exam open only to members of a vendor's partner programme | Claude Certified Architect and siblings |

Vendor catalogues add two kinds outside the three above: lab-assessed credentials, earned by solving tasks in a live
environment (Microsoft Applied Skills, AWS microcredentials; Google's Professional Agentic Architect adds a lab
part to its exam), and free course badges (Databricks). Both are listed
under [Vendor credential catalogs](#vendor-credential-catalogs); Microsoft Applied Skills also have their own table below.

For the broader security-certification chart see Paul Jerimy's [Security Certification Roadmap][jerimy-site]
(repo [PaulJerimy/SecCertRoadmapHTML][jerimy-repo], licence CC BY-SA 4.0 per its LICENSE.txt, last push
2024-08-20, read 2026-11-29); its page lists 481 certifications as of July 2024, none AI-specific (the
nearest is GIAC GMLE). Nothing is copied from it.
A community fork, [N1ckw1ck/CybersecCerts-Mapping][n1ck-repo] (CC BY-SA 4.0, 2 stars), updates the chart
for 2026: its changelog reaches v2.0.6 on 2026-10-26 and its chart file lists 478 certifications. Its AI
entries are GIAC Machine Learning Engineer and Mile2 C)AICSO; the chart file has no SecAI+, AIGP or AAISM
entry (read 2026-11-29).
The same author's [IT Career Roadmap][jerimy-it-png] is a single image dated "Updated October 2019"
(titled 2020): job titles on eight tracks plus a clerical strip, from early to extended career, against Glassdoor salary
averages, meant to be read with CompTIA's certification roadmap. Its analytics roles are data analyst, data
scientist, data engineer and business intelligence, beside database roles; it has no AI, machine-learning or agent role.
The chart calls itself anecdotal ("Created by a random system admin for fun based on anecdotal observation").
Its [page][jerimy-it-page] states no licence, so it is linked, not copied (read 2026-11-29).

## Neutral and governance bodies

| Credential (code) | Kind and status (read 2026-11-29) | Agent-related content | Domain weights |
|---|---|---|---|
| CompTIA SecAI+ (CY0-001) | Exam (delivery not stated on the page); launched 2026-02-17 | No agent topic named. Closest: defending AI-driven threats and "Integrate GRC into AI projects" | Basic AI concepts 17%, Securing AI systems 40%, AI-assisted security 24%, AI governance, risk and compliance 19% |
| CompTIA AgentOps+ (AG0-001) | Announced; "Coming Q2 2027", no beta mentioned; a draft objectives preview is linked | Aimed at experienced DevOps, cloud and IT-operations staff (3-4 years in role, 6-12 months of AI/ML exposure). Deploying and running agents in production: single and multi-agent design, MCP servers and OpenAPI tools, retrieval-augmented generation (RAG), policy as code and emergency stop, agent identity and secrets, OpenTelemetry tracing, CI/CD with evaluation gates, incident response | Architecture, deployment and configuration 30%, Governance, security and compliance 22%, Observability, performance and cost 23%, Agent operations 25% |
| CompTIA AI Agent Essentials | Course with a CompCert assessment (not a proctored exam); no launch date on the page | Agent workflows, autonomy and tool use, memory, least-privilege tool access, human review, testing and monitoring; aimed at non-technical and lightly technical roles | None published |
| IAPP AIGP | Exam (delivery not stated on the page); Body of Knowledge v2.1 effective 2026-02-02 (approved 2025-09-09) | Scope names generative and agentic AI; Domain IV lists agentic architectures among deployment options to weigh | Published as question ranges: I 16-20, II 19-23, III 21-25, IV 21-25 (domains: foundations; laws and frameworks; governing development; governing deployment and use) |
| ISACA AAIA, AAISM, AAIR | Add-ons that require an existing credential (AAISM: active CISM or CISSP; AAIA: active CISA or a qualified designation; AAIR also accepts proven IT-risk or advisory experience); available; the AAISM content outline updates on 2027-05-18 | No page mentions agents or LLMs | None on pages. Domains only, e.g. AAISM: governance and programme management, AI technologies and controls, AI risk management |
| ISACA AAIG | Beta; application period closed, beta in progress | Same: no agent wording | None on page |
| GIAC GASAE | Exam, hands-on (CyberLive); exam version from 2026-04-10 has a 70% pass mark | Applies LLMs, RAG and "agentic AI" to detection and response; objectives include characteristics of agentic AI | None on page; 82 questions, 3 hours |
| GIAC GAIPT | Presale per the GIAC catalogue; affiliated course SEC536 on penetration-testing AI systems; page not readable | Offensive testing of AI systems (catalogue text only) | None read |
| Linux Foundation MCPA | Proctored; available, $250, 90 minutes, valid 2 years; no launch date on page | The Model Context Protocol itself: clients, servers, tools, resources, interaction lifecycle, trust boundaries and consent | MCP fundamentals 16%, Architecture and components 14%, Interactions and execution 26%, Security and governance 24%, Use cases and ecosystem 20% |
| Linux Foundation Secure AI Associate (SAIA) | Proctored online; purchasable since 2026-11-24, scheduling opens end of December 2026; $250, 90 minutes, valid 2 years (read 2026-12-08) | Domain "Secure AI Application, RAG, and Agent Design" includes "Agentic, Tool, and Function-Calling Security"; its resources list OWASP MAESTRO for multi-agent threat modelling | Foundations and threat modelling 16%; Monitoring, incident response and governance 20%; Secure AI application, RAG and agent design 20%; Data and dataset governance 14%; MLOps, deployment and supply chain 16%; Model development and evaluation 14% |
| CNCF Kubernetes AI Associate (KAIA) | Announced, not launched: "Coming soon" on CNCF's certification page; CNCF's 2026-11-10 announcement plans two further certifications in 2027. Format, price and audience not published (read 2026-12-08) | None named on the pages read | None published |
| CNCF CKIE (inference engineer) | Announced, not launched, as KAIA. CNCF's announcements expand CKIE as "Certified Kubernetes Inference Engineer", its certification page as "Certified Kubestronaut Inference Engineer"; no Linux Foundation training page found (read 2026-12-08) | None named on the pages read | None published |
| CSA TAISE | Exam with training (proctoring not stated on the page); launched 2025-10 per CSA's own draft document; 60 questions, 120 minutes, 80% pass | Base AI safety curriculum of ten modules; the page's one agent mention is a module heading on securing the agentic control plane | Equal weight per module (6 questions each) |
| CSA TAISE Agentic | Draft body of knowledge dated 2026-03-27; not a launched exam | Seven agent domains: architecture and security fundamentals, threat landscape, identity and access for agents, risk assessment, secure development and deployment, compliance and assurance, governance. Expects base TAISE | None in the draft read |

## Platform vendors

| Credential (code) | Kind and status (read 2026-11-29) | Agent-related content | Domain weights |
|---|---|---|---|
| AWS Certified Generative AI Developer, Professional (AIP-C01) | Proctored ([certification page][aws-cert]: Pearson VUE test centre or online); current exam guide; no launch date on the page | Task 2.1 "Implement agentic AI solutions and tool integrations": multi-agent systems with Strands Agents and AWS Agent Squad, MCP for agent-tool interaction, stopping conditions, circuit breakers, human review via Step Functions. Model training is explicitly out of scope | FM integration, data and compliance 31%; Implementation and integration 26%; Safety, security and governance 20%; Operational efficiency 12%; Testing and troubleshooting 11% |
| Microsoft Azure AI Apps and Agents Developer Associate (AI-103) | Exam; current, skills measured as of 2026-04-16; no beta label on the credential page | Agents on Microsoft Foundry: retrieval, function calling, memory, multi-agent orchestration, approval flows, oversight modes and tool-access controls, tracing and evaluation | Plan and manage 25-30%; GenAI and agentic solutions 30-35%; vision 10-15%; text analysis 10-15%; information extraction 10-15% |
| NVIDIA NCP-AAI (Agentic AI, Professional) | "Coming soon" on the page; 60-70 questions, 120 minutes, $200 | Architecting, developing, deploying and governing multi-agent solutions: reasoning, planning, memory, evaluation, human-in-the-loop, guardrails | Agent architecture and design 15%; Agent development 15%; Evaluation and tuning 13%; Deployment and scaling 13%; Cognition, planning and memory 10%; Knowledge integration 10%; NVIDIA platform 7%; Run, monitor, maintain 7%; Safety, ethics, compliance 5%; Human-AI interaction 5% (page read 2026-12-29; its study guide differs, see [Exam study guides](#exam-study-guides-skills-measured)) |
| Databricks Context Engineer Associate | Proctored; available; 45 questions, 90 minutes, $200, valid 2 years | Context for agent systems: system prompts, retrieval, memory, tool integration through protocols such as MCP, compaction and trimming, multi-agent and long-horizon context, governance | In the exam guide, see [Exam study guides](#exam-study-guides-skills-measured) |
| Databricks Generative AI Engineer Associate | Proctored; available | RAG and LLM chains; the page text has no agent mention; the exam guide does, see [Exam study guides](#exam-study-guides-skills-measured) | Design 14%; Data preparation 14%; Application development 30%; Assembling and deploying 22%; Governance 8%; Evaluation and monitoring 12% |
| AWS Certified AI Business Strategist (AIB-C01) | Beta exam (read 2026-12-08): Pearson VUE test centre or online; 85 questions; $50 during the beta, $100 after; pass mark 700 of 1,000; an Early Adopter badge for passing by 2027-02-15. Duration conflicts: 170 minutes on the [certification page][aws-aibs], 130 minutes in the [exam guide][aws-aibs-guide]. Validity not stated | For business roles (product, programme, sales, consulting, analysts); no coding needed, and the page says the exam "does not assess AWS services knowledge". The guide names Amazon Bedrock Guardrails and Knowledge Bases; its first domain page adds an agent skill (see [Exam study guides](#exam-study-guides-skills-measured)) | AI fundamentals and literacy 24%; AI strategy and business value 28%; AI governance and responsible AI 24%; business readiness and transformation 24% |
| Google Cloud Generative AI Leader | Proctored exam, available (read 2026-12-08): online or test centre; 50-60 questions, 90 minutes, $99, valid 3 years; no prerequisites | For any role, "with or without hands-on technical experience". Its [exam guide][gcp-gail-guide] lists agents as a layer of the gen AI landscape and asks candidates to "Define the purpose and types of tooling for gen AI agents", including how agents use tools (extensions, functions, data stores, plugins); no MCP, multi-agent or guardrail topic | Fundamentals of gen AI ~30%; Google Cloud's gen AI offerings ~35%; techniques to improve model output ~20%; business strategies ~15% |
| Google Cloud Professional Agentic Architect | Two parts (read 2026-12-29): a proctored multiple-choice exam, online or onsite (50-60 questions, 2 hours, $200, English and Japanese), then, after a pass, hands-on labs in Google Skills; valid 1 year; no prerequisites; 3+ years building and running cloud solutions, including 1+ years building agentic solutions on Google Cloud, recommended ([exam page][gcp-paa]). Google's [renewal table][gcp-renew] renews it by the standard exam only (adds 1 year); renewal by continuing education is "Not Yet Available" | For practitioners who design and run autonomous agentic workflows in Google Cloud | In the exam guide, see [Exam study guides](#exam-study-guides-skills-measured) |
| Salesforce Certified Agentforce Specialist | Exam; the credential page states no format, date or price (read 2026-12-08); format and weights are in the exam guide, see [Exam study guides](#exam-study-guides-skills-measured) | For people "responsible for managing and optimizing Agentforce", Salesforce's agent platform, with "deep understanding of both Salesforce platform configuration and Agentforce capabilities" | See [Exam study guides](#exam-study-guides-skills-measured) |
| Anthropic Claude Certified Architect: Foundations (CCAR-F) | Partner-only proctored exam; available to partners from 2026-03-12. Delivered by [Pearson VUE][pearson-anthropic] at a test centre or online (OnVUE); $125 on Anthropic's [partner certifications page][anthropic-partner-certs] (read 2026-12-21) | Aimed at solution architects who design and build agent systems with Claude | In the exam guide, see [Exam study guides](#exam-study-guides-skills-measured) |
| Anthropic Developer: Foundations (CCDV-F), Associate: Foundations (CCAO-F), Architect: Professional (CCAR-P) | Partner-only proctored; marked "New" in the 2026-07-23 article. Pearson VUE delivery; $125, $99 and $175. The Associate exam "Does not count toward Claude Partner Network tier eligibility"; [Pearson VUE][pearson-anthropic] says the Developer and Architect exams count toward it (both read 2026-12-21) | Developer track includes the Claude API, tool use and agent development; Professional covers integration architecture, governance and evaluation | In the exam guides, see [Exam study guides](#exam-study-guides-skills-measured) |
| Anthropic Claude Certified Developer: Professional (CCDV-P) | Listed as a fifth exam on [Pearson VUE's Anthropic page][pearson-anthropic] (page dated 2026-12-10). Anthropic's partner certifications page listed only the four exams above, with no price for this one (both read 2026-12-21) | Not stated on the pages read | None published |
| OpenAI Academy courses | Course badges and certificates of completion, which OpenAI states "are not certifications" | Courses include Agents and Workflows and Design and Build Agentic Systems | None; 80% pass on each course assessment |
| Claude Academy courses (Anthropic) | Free courses ("Free courses on Claude and AI, from Anthropic.", [home][claude-academy]); the catalogue counts 314 resources across courses, tutorials and use cases ([all][claude-academy-all], read 2026-12-24). Of 32 courses, 22 are labelled "Completion badge": 19 on the [course list][claude-academy-courses] and 3 more AI Fluency courses on their own pages. Five, including Introduction to subagents and Introduction to agent skills, state "No completion badge". The other 5 list a course quiz, and the course list shows no badge label for them (static HTML; three of their pages have a "Conclusion and badge" module); the [FAQ][claude-academy-faq] says badges are earned by passing a course's quizzes and "Courses with no quiz don't award a completion badge", so up to 27 may award one (our inference). A badge is not an exam: the FAQ keeps the paid, proctored certification exams separate (all read 2026-12-29) | Agent-related titles include Introduction to subagents, Building effective human-agent teams (beta), Introduction to agent skills, Build an MCP server, Introduction to evals and Claude Code in action (home page and [Build with Claude][claude-academy-build] collection) | None stated |
| OpenAI Certifications | Announced 2025-12-09 as a path from the AI Foundations course toward a fuller credential; the Certified app is invite-only for ChatGPT Enterprise and Edu workspaces | No agent topic stated for the credential itself | None published |
| Hugging Face Agents Course certificates | Course certificates, not proctored | The Unit 1 certificate needs the unit completed and 80% on its final quiz | None |

Anthropic also publishes two partner directories on claude.com (read 2026-12-24): the [service partners][claude-svc-partners] marketplace ("Bring in certified experts to roll Claude out across your entire organization.") lists 437 partners, and [Powered by Claude][claude-powered], "A curated list of businesses that use Claude", lists 66 partners.

[Claude Frontier Academy][claude-frontier] is a separate programme from Claude Academy, which its page lists under other ways to learn as "Open to everyone". It is nomination only. Its first programme, the Frontier Deployed Engineer (FDE) Residency, is in early access: a 4-day intensive (badge: Claude Resident Engineer), then 12 weeks leading a deployment and a final practical for the Claude Frontier Deployed Engineer badge. "Anthropic expects to award the first in early 2027". The page states an aim of 10,000 such engineers by the end of 2027 and a $100M initial investment (read 2026-12-29).

## Vendor credential catalogs

Where each vendor lists its current credentials, so a reader can check status without this doc. Lists change
often; follow the link rather than trusting a count here (all read 2026-12-29).

| Vendor | Where to browse | What it lists | Filter in the address | Validity |
|---|---|---|---|---|
| Microsoft | [Credentials browser][ms-browse] | Certifications, exams and Applied Skills; Applied Skills are awarded on performance in a lab ([FAQ][ms-as-faq]). The [Credentials FAQ & Help][ms-cred-overview] page indexes help for two credential types, certifications (exams) and Applied Skills (assessment labs); lab results usually take minutes, up to 24 hours ([process][ms-as-process]) | Yes: credential type and subject. [AI certifications and Applied Skills][ms-browse-ai] gave 26 results, including the retired Applied Skill "Create an AI agent" ([page][ms-as-agent]) | Applied Skills and fundamentals certifications do not expire; role-based and specialty certifications are valid one year and renewed before they expire, otherwise all required exams are passed again. A retired credential with no expiry date stays in the active transcript for two years after retirement ([policy][ms-expiry]) |
| AWS | [Certification][aws-certs], [microcredentials][aws-mc] | Certifications from Foundational (including AI Practitioner) to Professional and Specialty; microcredentials assessed in a live AWS environment. Two agentic ones were added on 2026-09-29, AWS Securing Agent Identities Demonstrated and AWS Databases for Agentic AI Demonstrated, free on Skill Builder, beside AWS Agentic AI Demonstrated ([blog][aws-mc-blog]) | None seen | 3 years on the [ML Engineer page][aws-mla]; microcredential validity not found on the pages read (the microcredentials catalogue did not render without sign-in) |
| Google Cloud | [Certification][gcp-certs] | Certifications, including Professional Agentic Architect (row above) | None seen | 1, 2 or 3 years by certification ([renewal table][gcp-renew]) |
| NVIDIA | [Certification][nv-certs] | Associate and professional exams, including NCP-AAI (row above) | None seen | 2 years, then the exam is retaken |
| Databricks | [Certification][db-certs] | Proctored exams and a free Databricks Fundamentals badge | None seen | 2 years; recertify by passing the current exam version |
| Snowflake | [Certifications][snow-certs] | SnowPro exams, including the Specialty series (Gen AI, AI Governance & Security, and Native Apps, retiring 2027-01-31) | None seen | 2 years ([policies][snow-pol]) |
| Oracle | [Certification guidelines][ora-guide] | Policy page; the catalogue was not read | Not checked | OCI certifications 24 months, Oracle Cloud Applications certifications 18 months |
| IBM | [watsonx Generative AI Engineer - Associate][ibm-wx] | The credential page exists; its exam details did not render | Not checked | Not found |
| OVHcloud | [Certifications][ovh-certs] | E-learning certification courses at Associate level; two are on AI: "AI Solutions: Learn, train, launch" and "AI Endpoints: Plug, play, create" | None seen | Not stated on the page read |

## Exam study guides: skills measured

First-party study and exam guides for AI and agent exams, read 2026-12-29 (rows that say "See Platform vendors" rest on that table's sources and dates); topics are our summary. "As of" is the date the guide itself gives. MCP, A2A and RAG are in the [glossary](../glossary.md). Third-party study guides are out of scope.

| Exam (code) | Study guide (skills measured as of) | Domains and weights | Agent topics |
|---|---|---|---|
| Azure AI Fundamentals (AI-901) | [Study guide][sg-ai-901], as of 2026-04-15 | Concepts 40-45%; implementing with Foundry 55-60% | Building a single agent in Foundry |
| Azure AI Apps and Agents Developer (AI-103) | [Study guide][ms-ai103], as of 2026-04-16 | See [Platform vendors](#platform-vendors) | Multi-agent orchestration, function calling, memory, evaluators, oversight modes; no MCP seen |
| Developing AI Cloud Solutions on Azure (AI-200) | [Study guide][sg-ai-200], no date shown | Containers 20-25%; AI data management 25-30%; connect and consume 20-25%; secure and monitor 20-25% | None found |
| Operationalizing Machine Learning and Generative AI Solutions (AI-300) | [Study guide][sg-ai-300], no date shown | ML operations infrastructure 15-20%; ML model lifecycle 25-30%; generative AI operations infrastructure 20-25%; generative AI quality and observability 10-15%; optimization 10-15% | Evaluating and monitoring generative AI apps and agents, safety evaluations |
| Designing and Implementing Multi-Agent AI Solutions (AI-500) | [Study guide][sg-ai-500], no date shown | Architect 15-20%; develop 30-35%; evaluate, optimize, monitor 20-25%; secure, govern, deploy 20-25% | MCP servers and clients, A2A, orchestration patterns, human approval, guardrails, agent memory, per-agent identity. Rest: [Microsoft 365 doc][ms-certs] |
| Agentic AI Business Solutions Architect (AB-100) | [Study guide][sg-ab-100], as of 2027-01-11 (takes effect then) | Plan 35-40%; design 30-35%; deploy 20-25% | A2A, MCP, multi-agent, computer use, agent testing and monitoring, governance. Rest: [Microsoft 365 doc][ms-certs] |
| Accelerating Sales Pipelines with AI in Dynamics 365 (AB-210) | [Study guide][sg-ab-210], as of 2026-12-18 | Five areas, weighted 15-20%, 25-30%, 15-20%, 15-20% and 15-20% | Sales Qualification, Opportunity and Research agents (the Close agent was dropped on 2026-12-18) |
| Transforming Contact Center Experiences with AI in Dynamics 365 (AB-250) | [Study guide][sg-ab-250], as of 2026-12-18 | Deploy 15-20%; channels 30-35%; agents and AI capabilities 10-15%; work distribution 10-15%; representative experience 15-20%; analytics 10-15% | Autonomous and self-service agents, evaluations, simulation |
| Implementing AI-Powered Supply Chain Operations with Dynamics 365 (AB-330) | [Study guide][sg-ab-330], no date shown | Design to retire 5-10%; forecast to plan 1-5%; inventory to deliver 20-25%; order to cash 20-25%; plan to produce 1-5%; source to pay 30-35% | None found, despite the title |
| Building Intelligent Applications (AB-410) | [Study guide][sg-ab-410], as of 2026-12-18 | Foundation 25-30%; apps 25-30%; business logic and automation 40-45% | Agents in apps, choosing built-in agents, Copilot Studio agent from a canvas app |
| Designing and Building Integrated AI Solutions in Copilot Studio (AB-620) | [Study guide][sg-ab-620], as of 2026-12-18 | Plan and configure 50-55%; integrate and extend 20-25%; test and manage 25-30% | MCP, A2A, multi-agent, computer-using agents, agent evaluation. Rest: [Microsoft 365 doc][ms-certs] |
| Administering Microsoft 365 and AI Services (AB-650) | [Study guide][sg-ab-650], no date shown | Tenants and workloads 20-25%; govern and secure 40-45%; AI services 35-40% | Agent 365, agent registry, Entra Agent ID, conditional access for agents, monitoring |
| AI Business Professional (AB-730) | [Study guide][sg-ab-730], as of 2027-01-11 (takes effect then) | Generative AI fundamentals 25-30%; prompts and chats 20-25%; business content 20-25%; agents 20-25% | Prebuilt against custom agents, human review |
| AI Transformation Leader (AB-731) | [Study guide][sg-ab-731], as of 2027-01-11 (takes effect then) | Business value 35-40%; Microsoft AI apps and services 35-40%; adoption strategy 20-25% | AI governance principles |
| Microsoft 365 Copilot and Agent Administration Fundamentals (AB-900) | [Study guide][sg-ab-900], as of 2026-10-14 | Microsoft 365 core 30-35%; data protection and governance 35-40%; Copilot and agent administration 25-30% | Agent access, approval, lifecycle monitoring |
| Designing and Implementing Microsoft Agentic DevOps Solutions (AZ-401) | [Study guide][sg-az-401], no date shown | Processes and communications 15-20%; source control 10-15%; pipelines 35-40%; security and compliance 15-20%; instrumentation 15-20% | Requirements and restrictions for agentic development, MCP servers, branch policies for Copilot, GitHub Agentic Workflows, Azure SRE Agent |
| Building AI Applications with Azure Cosmos DB (DP-420) | [Study guide][sg-dp-420], as of 2026-10-06 | Design and develop 40-45%; secure, optimize, deploy 30-35%; AI and analytics 20-25% | Agent memory stores, conversation state, semantic memory, Agent Kit, RAG |
| Developing AI-Enabled Database Solutions (DP-800) | [Study guide][sg-dp-800], as of 2027-01-14 (takes effect then) | Design and develop 35-40%; secure, optimize, deploy 35-40%; AI capabilities 25-30% | MCP tools and endpoints and their security, Copilot instruction files, RAG |
| Implementing End-to-End Security Controls for Cloud and AI Workloads (SC-500) | [Study guide][sg-sc-500], no date shown | Identity and governance 20-25%; storage, databases, network 25-30%; compute 20-25%; posture 20-25% | Within compute: real-time protection for Copilot Studio agents, Entra Agent ID, AI gateway, Foundry agent guardrails |
| GitHub Copilot (GH-300) | [Study guide][sg-gh-300], as of 2026-08-07 | Responsible use 15-20%; features 25-30%; data and architecture 10-15%; prompts and context 10-15%; productivity 10-15%; privacy and exclusions 10-15% | Agent mode, MCP, sub-agents, agent sessions. See [GitHub certifications][gh-certs] |
| Developing in Agentic AI Systems (GH-600) | [Study guide][sg-gh-600], no date shown | Architecture and lifecycle 15-20%; tool use and environment 20-25%; memory, state, execution 10-15%; evaluation and tuning 15-20%; multi-agent 15-20%; guardrails and accountability 10-15% | MCP servers, registries and allow lists, human approval, autonomy levels. See [GitHub certifications][gh-certs] |
| Enhancing Operational Efficiency with Agentic AI, [beta credential][ms-gh700] (GH-700) | [Study guide][sg-gh-700], no date shown | GitHub platform 20-25%; Copilot productivity 20-25%; agentic workflows and automations 25-30%; human in the loop 20-25% | MCP, skills, guardrails, agentic workflow files, self-critique loops |
| AWS AI Practitioner (AIF-C01) | [Exam guide][aws-aif], no date | AI and ML fundamentals 20%; generative AI fundamentals 24%; foundation model applications 28%; responsible AI 14%; security, compliance, governance 14% | Domains [2][aws-aif-d2] and [3][aws-aif-d3]: multi-agent patterns, MCP, memory, tool use, Strands Agents, Bedrock AgentCore, agent evaluation (domains 4 and 5 not checked) |
| AWS Generative AI Developer, Professional (AIP-C01) | [Exam guide][aws-guide] | See [Platform vendors](#platform-vendors) | See the same row |
| AWS AI Business Strategist (AIB-C01) | [Exam guide][aws-aibs-guide] | See [Platform vendors](#platform-vendors) | [Domain 1][aws-aib-d1]: telling agents from other AI, autonomy, tool use, agent-to-agent communication, orchestration (other domain pages not read) |
| AWS Machine Learning Engineer, Associate (MLA-C02) | [Exam guide][aws-mla-guide], no date | Data preparation 28%; model development 24%; deployment and orchestration 24%; operations, monitoring, security 24% | Domains [3][aws-mla-d3] and [4][aws-mla-d4]: deploying agents and their communication protocols, agent state, agent pipelines and versions, agent monitoring |
| Google Generative AI Leader | [Exam guide][gcp-gail-guide] | See [Platform vendors](#platform-vendors) | See the same row |
| Google Professional Agentic Architect | [Exam guide][gcp-paa-guide], no date seen | Low-code agents ~13%; coding agents ~17%; custom agents ~33%; evaluation and deployment ~22%; security and governance ~15% | MCP, A2A, multi-agent handoffs, Agent Development Kit, golden datasets, agent identity, gateway and registry, Model Armor, skills, hooks, subagents |
| Google Professional Machine Learning Engineer | [Exam guide][gcp-mle-guide] (version 3.1 in the file name) | Low-code AI ~13%; data and model collaboration ~14%; prototypes to models ~18%; serving ~20%; pipelines ~22%; monitoring ~13% | Only Vertex AI Agent Builder |
| NVIDIA Agentic AI, Professional (NCP-AAI), "Coming soon" | [Study guide][nv-aai-guide], no date | Same ten areas as [Platform vendors](#platform-vendors), but the guide gives deployment and scaling 5% where the page gives 13%, so the guide's weights sum to 92% | Agent-to-agent protocols, multi-agent orchestration; MCP only in a reading-list title |
| NVIDIA Generative AI LLMs, Associate (NCA-GENL) | No study guide on the [exam page][nv-genl-a] | Page: core ML and AI 30%; software development 24%; experimentation 22%; data analysis 14%; trustworthy AI 10% | None |
| NVIDIA Generative AI LLMs, Professional (NCP-GENL), "Coming soon" on the [exam page][nv-genl-p] | [Study guide][nv-genl-p-guide], no date | Page: optimization 17%; prompts 13%; fine-tuning 13%; GPU 14%; data preparation 9%; deployment 9%; evaluation 7%; monitoring 7%; architecture 6%; safety 5% | Benchmarking deployed agents |
| NVIDIA Generative AI Multimodal, Associate (NCA-GENM) | No study guide seen on the [exam page][nv-genm] | Page: experimentation 25%; core ML and AI 20%; multimodal data 15%; software development 15%; data analysis 10%; performance optimization 10%; trustworthy AI 5% | None among exam topics |
| Databricks Context Engineer Associate | [Exam guide][db-ctx-guide], as of 2026-07-29 | Foundations 16%; system prompts 9%; retrieval and Genie 20%; memory 18%; tool design and MCP 13%; compression and compaction 11%; multi-agent and long-horizon 13% | MCP progressive disclosure, packaging Agent Skills |
| Databricks Generative AI Engineer Associate | [Exam guide][db-genai-guide], as of 2026-03-18 | See [Platform vendors](#platform-vendors) | MCP servers, multi-agent supervisor in Agent Bricks, MLflow agent evaluation, AI Gateway |
| Snowflake SnowPro Specialty Gen AI (GES-C03; exam from 2027-01-20) | Guide not read (behind a form); [exam page][snow-c03] and [transition FAQ][snow-faq] | No weights read. Four domains: evaluating Cortex AI, building applications and pipelines, agentic workflows, governance and cost. 55 questions, 90 minutes. The current GES-C02 retires 2027-02-28 | Cortex Agents, multi-agent orchestration, MCP connectors, guardrails, observability evaluations |
| Salesforce Agentforce Specialist | [Exam guide][sf-guide], Spring '26 release | Prompt engineering 20%; Data 360 fundamentals 20%; AI agents 35%; testing and deployment 10%; governance and observability 10%; multi-agent orchestration 5%. 60 questions, 105 minutes, pass 72%, USD 200 | MCP and A2A, agent testing and analytics |
| Claude Certified Architect, Foundations (CCAR-F) | [Guide v1.0][ant-ccar-f], July 2026 | Agentic architecture 27%; tool design and MCP 18%; Claude Code 20%; prompts and structured output 20%; context and reliability 15% | Claude Agent SDK, multi-agent orchestration, hooks, Agent Skills, MCP interfaces. A newer [v1.1 file][ant-ccar-f11] (effective November 2026), found by search and not linked from the partner page, keeps these weights |
| Claude Certified Developer, Foundations (CCDV-F) | [Guide v1.0][ant-ccdv-f], July 2026 | Agents and workflows 14.7%; applications and integration 33.1%; Claude Code 3.1%; evaluation and debugging 2.6%; model selection 16.8%; prompts and context 11.0%; security and safety 8.1%; tools and MCP 10.6% | Agent architecture, construction and patterns |
| Claude Certified Associate, Foundations (CCAO-F) | [Guide v1.0][ant-ccao-f], July 2026 | Prompting 14%; output evaluation 21%; product and model selection 12%; workflow integration 16%; configuration and knowledge 12%; governance and risk 15%; troubleshooting 10% | Excludes developers who design agentic systems |
| Claude Certified Architect, Professional (CCAR-P) | [Guide v1.0][ant-ccar-p], July 2026 | Solution design 17%; models, prompts, context 13%; integration 19%; evaluation 16%; governance and safety 14%; stakeholders 14%; developer productivity 7% | Multi-agent design, MCP against API, CLI and agent-to-agent. A newer [v1.1 file][ant-ccar-p11] (effective 2026-12-07), not linked from the partner page, gives 18/13/21/17/16/7/8% in the same order |

Microsoft Applied Skills publish no weights; each page lists what its lab evaluates (the linked per-skill study guides were not read). The knowledge mining with Azure AI Search and [Create an AI agent][ms-as-agent] skills are marked retired.

| Applied Skill | Evaluated in the lab |
|---|---|
| [MCP tools with Foundry agents][apl-mcp] | Deploy a model, create an agent, connect it to an MCP server, monitor agent and tool use |
| [Agent in Copilot Studio (updated 2026-11-13)][apl-studio] | Create the agent; configure generative AI and knowledge, skills, an agentic workflow and tools; publish |
| [Agent with integrated tools][apl-tools] | Build agents with the Foundry SDK, configure built-in tools, create a custom tool |
| [Get started developing agents in Foundry][apl-start] | Deploy a model, create an agent, test it |
| [Autonomous agent capabilities][apl-auto] | Agent with knowledge, agent flows as tools, event triggers, error handling and human interaction |
| [Generative AI chat app with the Foundry SDK][apl-chat] | Deploy a model, build the app, keep chat history |
| [Secure AI solutions in the cloud][apl-secure] | AI service security in Defender for Cloud, model guardrails, Foundry environment settings |
| [AI solutions on Azure Database for PostgreSQL][apl-pg] | Set up the database, embeddings, semantic search, RAG, language analysis |
| [Reports with AI research agents][apl-research] | Draft, refine and finalize a report with the Researcher agent |
| [Business workflows with AI chat][apl-flows] | Microsoft 365 Copilot for web tasks, Word, PowerPoint, Outlook, Excel |
| [Protect information in Microsoft 365 Copilot][apl-purview] | Copilot audit logs, access limits by sensitivity labels, a data loss prevention policy |
| [AI-assisted development with GitHub Copilot][apl-accel] | Explain, document, build, test, refactor and debug code |
| [Resolve GitHub issues with Copilot][apl-issues] | Create, investigate, resolve with agent mode, close |
| [GitHub secret scanning with Copilot][apl-secrets] | Configure scanning, fix alerts with Copilot, close them |

**What the guides share on agents (our reading).** MCP is named well beyond Microsoft's agent builder exams: AZ-401, GH-600, AWS AIF-C01, Google's Professional Agentic Architect, Databricks, Salesforce, Anthropic and Snowflake's next exam. Evaluating or monitoring agents, and keeping a human or a guardrail in control, recur across vendors, and agent topics now reach administrator, database, security and business exams. Depth varies widely: from one line (Google's Machine Learning Engineer) to most of the blueprint (Google's Professional Agentic Architect, AB-620, AI-500).

## Practice-test vendors

Third-party vendors sell practice tests for these exams; they issue no vendor credential. One is listed as an
example of how far AI exams have reached the prep market, not as a recommendation.

[MeasureUp][mu-ai] groups 28 AI practice tests by platform on one page, and its footer says its "practice tests and badges
are distinct from vendor-issued credentials". Its own badge, on Credly, needs a score of 90% or more twice in a row on the
same practice test in its Certification Mode. Its [full catalogue][mu-all] lists 537 items across all vendors (all read 2026-12-21). Which vendor
exams the AI tests map to:

| Platform (tests) | Vendor exams or tracks, by code | Status at the vendor (read 2026-12-21) |
|---|---|---|
| Claude (4) | CCAO-F, CCDV-F, CCAR-F, CCAR-P | Partner-only exams, rows above. No practice test for CCDV-P |
| Microsoft (8) | AI-901, AI-103, AI-300, AB-900, AB-730, AB-731, AB-100, GH-300 | Microsoft certifications. AI-103 is a row above; the AB exams are in the [Microsoft 365 Copilot doc][ms-certs], GH-300 in the [GitHub certifications][gh-certs] section. [AI-901][ms-ai901] (Azure AI Fundamentals, page updated 2026-11-21) and [AI-300][ms-ai300] (Machine Learning Operations Engineer Associate, page updated 2026-11-24) are on Microsoft Learn |
| OpenAI (10) | Practice tests for the "OpenAI Partner Network learning tracks" (consulting, ChatGPT, Codex, API and cybersecurity). MeasureUp says these tracks have no exam codes; labels such as OAI-101 and CYB-301 on its page are its own | Not found on the one OpenAI page read: its [Partner Network announcement][openai-partner-network] (2026-06-14) names three partner tiers, a goal of "300,000 certified consultants by the end of 2026" and planned specializations such as Codex, cybersecurity and agents, but no track names or codes. MeasureUp says these tests do not lead to an OpenAI credential directly |
| Gemini Enterprise (6) | Practice tests for Google's Gemini Enterprise learning paths; a seventh (Professional Agentic Architect, Beta) is "Coming next" | Not found on the one Google page read: the Gemini Enterprise agents page MeasureUp links names no learning path or exam. Google now publishes the Professional Agentic Architect exam itself, with format and fee (row in Platform vendors, read 2026-12-29) |

## Learning resources around the Claude credentials (not credentials)

These are Anthropic's learning resources, listed beside the Claude Academy row above as learning
material rather than credentials (read 2026-12-24, except where a later date is given).

- **Claude Academy.** [Generally available since 2026-08-20][claude-academy-ga]; courses ran on a separate course site before. Five course pages are marked "retiring soon", and the [FAQ][claude-academy-faq] gives no retirement date: [Building with the Claude API][academy-c-api], [Claude with Amazon Bedrock][academy-c-bedrock], [Claude on Google Cloud][academy-c-gcp], [Introduction to Model Context Protocol][academy-c-mcp] and [Model Context Protocol: Advanced topics][academy-c-mcp-adv]. The [Academy connector][claude-academy-mcp] is a public, read-only MCP server at `https://academy.claude.com/mcp` that needs no account: it searches and reads English courses, tutorials and use cases. For Team and Enterprise plans, the [Help Center][claude-in-academy] states that the Claude in Academy setting (using Claude while learning) turns on by default from 2026-12-10 for organizations that had not chosen. It is not available with a HIPAA-ready configuration or when Claude runs through the organization's own cloud provider, and it stays off until an owner turns it on for customer-managed encryption keys (CMEK) and K-12 FERPA protections (all read 2026-12-29).
- **Cookbook.** The [Claude Cookbook][claude-cookbook] publishes "practical guides and code examples
  for building with Claude" from the [anthropics/claude-cookbooks][claude-cookbooks-repo] repository
  (MIT licence, 56,991 stars, read 2026-12-29; last push 2026-12-22). Its newest recipes are agent patterns, for example
  code review on Claude Managed Agents (December 2026) and on the Claude Agent SDK (November 2026).
- **Webinars.** Registration is by form, and two of the three are on demand. The
  [agent security webinar][webinar-secure-agents] (live 2027-01-20) covers three layers: the model and
  its safeguards, the controls you run, and monitoring. The page lists sandboxes, egress allowlists,
  single-purpose agent identities, tiering code by risk with narrow independent review agents, and
  sending every agent action to a SIEM.
  The [November 2026 roadmap review][webinar-rearview] looks back at what shipped and what each change means for admins and
  users.
  The [Microsoft Foundry session][webinar-foundry] covers lowering Claude cost in Foundry (model
  choice, effort, prompt caching, shorter instructions) and where the Claude apps Gateway adds per-user
  identity and spend caps; Microsoft processes that registration.
- **Community.** The [community page][claude-community] counts 33 countries and 67 cities. Its events
  are hosted by Claude Community Ambassadors and listed on a [Luma calendar][claude-community-luma],
  which says they are "supported by Anthropic". It also names an Ambassador programme, a Campus programme for students, a
  Discord server and the r/ClaudeAI subreddit.

## Dated timeline (first-party dates only)

| Date | Event | Source |
|---|---|---|
| 2025-10 | CSA TAISE formally launched (introduced 2025-04) | [CSA draft][csa-agentic] |
| 2025-12-09 | OpenAI announces its first Certifications courses | [OpenAI][openai-certs] |
| 2026-02-02 | IAPP AIGP Body of Knowledge v2.1 in effect | [IAPP][iapp-bok] |
| 2026-02-17 | CompTIA SecAI+ launches | [CompTIA][secai] |
| 2026-03-12 | Claude Partner Network launched with an initial $100 million commitment for 2026, membership free of charge; Claude Certified Architect: Foundations available to partners | [Anthropic][anthropic-network] |
| 2026-03-27 | CSA TAISE Agentic body of knowledge draft | [CSA draft][csa-agentic] |
| 2026-04-10 | GIAC GASAE exam version with 70% pass mark | [GIAC][gasae] |
| 2026-04-16 | Microsoft AI-103 skills-measured version | [Microsoft][ms-ai103] |
| 2026-07-23 | Anthropic adds three role-based certifications | [Anthropic][anthropic-four] |
| 2026-08-20 | Claude Academy generally available | [Claude changelog][claude-academy-ga] |
| 2026-09-01 | Registration opens for AWS ML Engineer Associate's updated exam, ME1-C02 | [AWS][aws-mla] |
| 2026-09-29 | AWS adds two agentic AI microcredentials | [AWS blog][aws-mc-blog] |
| 2026-11-10 | CNCF announces KAIA and CKIE as planned for 2027 | [CNCF][cncf-2027] |
| 2026-11-24 | Linux Foundation SAIA can be purchased; scheduling opens end of December 2026 | [Linux Foundation][saia] |
| 2026-12-10 | Claude in Academy on by default for Team and Enterprise organizations that had not chosen, with exceptions (date as announced) | [Help Center][claude-in-academy] |
| 2027-01-11 | Microsoft AB-100, AB-730 and AB-731 skills-measured updates take effect | Study guides [AB-100][sg-ab-100], [AB-730][sg-ab-730], [AB-731][sg-ab-731] |
| 2027-01-13 | Last day to take AWS ML Engineer Associate's current exam, MLA-C01 | [AWS][aws-mla] |
| 2027-01-14 | Microsoft DP-800 skills-measured update takes effect | [Study guide][sg-dp-800] |
| 2027-01-20 | Snowflake GES-C03 (SnowPro Specialty Gen AI) exam available | [Snowflake][snow-c03] |
| 2027-01-26 | Snowflake SnowPro Specialty: AI Governance & Security live exam launches | [Snowflake][snow-certs] |
| 2027-02-15 | Last day to pass AWS AIB-C01 for its Early Adopter badge | [AWS][aws-aibs] |
| 2027-02-28 | Snowflake GES-C02 retires | [Snowflake FAQ][snow-faq] |
| 2027-05-18 | ISACA AAISM content outline update takes effect | [ISACA][aaism] |
| 2027 Q2 | CompTIA AgentOps+ planned | [CompTIA][agentops] |

The other AWS credentials and the NVIDIA, Databricks, ISACA and LF ones publish no launch date on the pages read, so they are absent here.

## Trajectory (our inference, not stated by any source)

1. **Agents are entering exam blueprints, mostly as one domain inside a broader exam.** AI-103 puts 30-35%
   on generative and agentic solutions; AIP-C01 carries a dedicated agent task; AIGP names agentic
   architectures once (Neutral table: AIGP; Vendor table: AI-103, AIP-C01).
2. **Agent-only blueprints are still announced, "coming soon" or draft.** AgentOps+ (Q2 2027), NCP-AAI
   and TAISE Agentic all lack a live exam on the pages read (Neutral: AgentOps+, TAISE Agentic; Vendor:
   NCP-AAI). Of the agent-specific credentials in these tables, the Anthropic ones, MCPA, Databricks
   Context Engineer and Google's Professional Agentic Architect are readable as live exams, and the Anthropic ones are partner-only. Microsoft's and GitHub's agent exams
   (AB-620, AI-500, GH-600) have study-guide rows above; details are in their own docs (see [Cross-references](#cross-references)).
3. **The same operational themes recur across vendors and bodies**: guardrails or human approval
   (AgentOps+, AI-103, AIP-C01, NCP-AAI), limits on tool access (AI Agent
   Essentials, AI-103) and tracing or evaluation (AgentOps+, AI-103, NCP-AAI). This is a
   convergence on topics, not on a shared standard.
4. **MCP is now an examinable object** in a neutral exam (MCPA, whose whole blueprint is MCP), a cloud
   professional exam (AIP-C01), a data-platform exam (Databricks Context Engineer) and a planned operations
   exam (AgentOps+). The pages read for AI-103 and NCP-AAI did not mention it.
5. **Security and governance bodies treat AI as an add-on.** ISACA's AI credentials build on an existing
   designation or proven experience, and none names an agent topic; SecAI+ puts 40% on securing AI systems without naming agents
   (Neutral: ISACA rows, SecAI+). Dedicated agent-security domains appear only in CSA's draft and CompTIA's planned exam; GASAE, AIP-C01,
   AI-103 and SAIA cover agents inside broader blueprints (SAIA puts agent and tool-calling security in a 20% domain shared with RAG).
6. **An entry tier sits beside the builder tier**: course-based agent literacy (AI Agent Essentials, OpenAI
   Academy) next to proctored builder exams.
7. **The prep market follows the exams.** A practice-test vendor now packages AI exams from four platforms on one
   page, including partner-only Claude exams and partner tracks that are not public exams
   ([Practice-test vendors](#practice-test-vendors)). We treat a new platform appearing in such catalogues, and the
   phrase "AI practice test", as a lagging signal of exam demand, not as evidence of what an exam tests.

Limits: coverage is a sample of well-known credentials, launch dates are missing for several, and a topic
missing from a page is not proof it is absent from the exam.

## Cross-references

- CompTIA's adjacent credentials (DataAI, SecurityX, CloudNetX) and its series placement:
  [Skills and certifications][disciplines-certs].
- Microsoft's agent credentials (AI-103 in context, AB-620, AB-100, AI-500): [Microsoft 365 Copilot,
  training and certification][ms-certs]. GitHub's GH-600: [GitHub certifications][gh-certs].
- Frameworks these exams cite for agent threats and controls (MAESTRO, MITRE ATLAS, NIST AI RMF):
  [AI security and governance, MAESTRO][ai-sec-maestro] and [MCP ecosystem security][ai-sec-mcp].
- Agent identity, the subject of CSA's draft Domain 3 and AgentOps+ identity objectives:
  [Authenticate the agent][identity-auth].
- Prompt injection and guardrail layers, which offensive and defensive credentials test:
  [Prompt injection: attacks and defenses][prompt-injection].

## Not included

Read first-party but dropped: ISC2 (the AI security certification page returned 403), the GIAC GAIPS detail page (not readable; the GAIPT row
above rests on the catalogue text only). The AWS AI Business Strategist, Google Generative AI Leader, KAIA and CKIE
credentials, left out on a first read on 2026-12-08, were re-read the same day and are now rows above with their status.
Oracle's OCI Generative AI Professional (1Z0-1127-25) page timed out on three tries on 2026-12-08; search snippets suggest an
agent-related domain, but they are not a page read, so it stays out. Reassess: the issuer page readable. Not assessed: EC-Council and PMI-CPMAI (issuer pages returned 403 on 2026-12-08), IBM (its training page loaded on 2026-12-08 but listed no AI or agentic certification; on 2026-12-29 a watsonx Generative AI Engineer certification page exists, but its exam details did not render) and Snowflake's AI Governance & Security and Advanced MLOps Engineer exams (listed on 2026-12-08, agent content not read; on 2026-12-29 the catalogue dates the AI Governance & Security live exam to 2027-01-26). Reassess each when its issuer page is readable and names agent content. The GIAC and
Linux Foundation catalogues were read in part only.

Tracking changes: of the issuers here, only Microsoft documents a machine-readable catalogue, the
[Learn Catalog API][learn-catalog-doc], which needs no authentication and lists certifications and exams. Its page says the
endpoint is "planned for deprecation", with support through June 2026, yet it still returned certifications on 2026-12-08, and on 2026-12-29 it also returned Applied Skills
(`type=appliedSkills`). The Microsoft credentials browser takes its filters in the address
([Vendor credential catalogs](#vendor-credential-catalogs)).
The community site [msfthub.com][msfthub] ([mscerts/hub][mscerts-hub], MIT, pushed 2026-12-08) keeps Microsoft exam
retirements and betas as JSON files in its repository; it is a discovery aid, not a status source. No feed or API was found
on the AWS, Google Cloud, Linux Foundation and CNCF certification pages read.

## Sources

| Source | Content |
|---|---|
| [Credentials FAQ & Help][ms-cred-overview], [Applied Skills process][ms-as-process] | Credential types and lab result timing (read 2026-12-29) |
| Microsoft Learn and GitHub study guides [AI-200][sg-ai-200], [AI-300][sg-ai-300], [AI-500][sg-ai-500], [AI-901][sg-ai-901], [AB-100][sg-ab-100], [AB-210][sg-ab-210], [AB-250][sg-ab-250], [AB-330][sg-ab-330], [AB-410][sg-ab-410], [AB-620][sg-ab-620], [AB-650][sg-ab-650], [AB-730][sg-ab-730], [AB-731][sg-ab-731], [AB-900][sg-ab-900], [AZ-401][sg-az-401], [DP-420][sg-dp-420], [DP-800][sg-dp-800], [SC-500][sg-sc-500], [GH-300][sg-gh-300], [GH-600][sg-gh-600], [GH-700][sg-gh-700]; [GH-700 credential][ms-gh700] | Skill areas, weights, dates (read 2026-12-29) |
| Applied Skill pages: [MCP tools with Foundry agents][apl-mcp], [Agent in Copilot Studio (updated 2026-11-13)][apl-studio], [Agent with integrated tools][apl-tools], [Get started developing agents in Foundry][apl-start], [Autonomous agent capabilities][apl-auto], [Generative AI chat app with the Foundry SDK][apl-chat], [Secure AI solutions in the cloud][apl-secure], [AI solutions on Azure Database for PostgreSQL][apl-pg], [Reports with AI research agents][apl-research], [Business workflows with AI chat][apl-flows], [Protect information in Microsoft 365 Copilot][apl-purview], [AI-assisted development with GitHub Copilot][apl-accel], [Resolve GitHub issues with Copilot][apl-issues], [GitHub secret scanning with Copilot][apl-secrets] | Evaluated tasks and retirement notices (read 2026-12-29) |
| AWS [AIF-C01][aws-aif] ([domain 2][aws-aif-d2], [domain 3][aws-aif-d3]), [MLA-C02][aws-mla-guide] ([domain 3][aws-mla-d3], [domain 4][aws-mla-d4]), [AIB-C01 domain 1][aws-aib-d1] | Weights and agent skills (read 2026-12-29) |
| Google [Agentic Architect][gcp-paa-guide] and [ML Engineer][gcp-mle-guide] exam guides | Weights and topics (read 2026-12-29) |
| NVIDIA [NCP-AAI guide][nv-aai-guide], [NCP-GENL guide][nv-genl-p-guide], exam pages [NCA-GENL][nv-genl-a], [NCP-GENL][nv-genl-p], [NCA-GENM][nv-genm] | Weights (read 2026-12-29) |
| Databricks [Context Engineer][db-ctx-guide] and [Generative AI Engineer][db-genai-guide] exam guides | Weights and topics (read 2026-12-29) |
| Snowflake [GES-C03 exam page][snow-c03], [transition FAQ][snow-faq] | Domains, dates, format (read 2026-12-29) |
| [Salesforce exam guide][sf-guide] | Outline, weights, format (read 2026-12-29) |
| Anthropic exam guides: [CCAR-F][ant-ccar-f], [CCDV-F][ant-ccdv-f], [CCAO-F][ant-ccao-f], [CCAR-P][ant-ccar-p] (v1.0, linked from the partner page); [CCAR-F][ant-ccar-f11], [CCAR-P][ant-ccar-p11] (v1.1) | Weights and topics (read 2026-12-29) |
| [CompTIA SecAI+][secai] | Launch date, domains and weights |
| [CompTIA AgentOps+][agentops] | Planned launch, domains and weights, objectives |
| [CompTIA AI Agent Essentials][agent-essentials] | Course and CompCert assessment content |
| [IAPP AIGP Body of Knowledge][iapp-bok] | v2.1 dates, question ranges, agentic scope |
| [ISACA AAIA][aaia], [AAISM][aaism], [AAIR][aair], [AAIG][aaig] | Status, prerequisites, domains |
| [GIAC GASAE][gasae], [GIAC catalogue][giac-cat] | Exam format, pass-mark date, presale status |
| [Linux Foundation MCPA][mcpa] | Domains, price, duration, validity |
| [Linux Foundation SAIA][saia] | Domains and weights, price, purchase and scheduling dates (read 2026-12-08) |
| [Salesforce Agentforce Specialist][sf-afs] | Credential description (read 2026-12-08) |
| [AWS AI Business Strategist][aws-aibs] and [exam guide][aws-aibs-guide], [Google Generative AI Leader][gcp-gail] and [exam guide][gcp-gail-guide], [CNCF certifications][cncf-certs], [CNCF announcement][cncf-2027] | Status, format, domains and agent content of the four credentials re-read on 2026-12-08 |
| [Learn Catalog API][learn-catalog-doc], [msfthub.com][msfthub], [mscerts/hub][mscerts-hub] | Catalogue access and deprecation note; community tracker and its licence (read 2026-12-08) |
| [Microsoft credentials browser][ms-browse] and [AI filter][ms-browse-ai], [Applied Skills FAQ][ms-as-faq], [expiration policy][ms-expiry], [retired Applied Skill][ms-as-agent] | Filters, result count, lab assessment, validity, retirement note (read 2026-12-29) |
| [AWS certification][aws-certs], [ML Engineer Associate][aws-mla], [microcredentials blog][aws-mc-blog] | Certification levels, exam change dates, validity, agentic microcredentials (read 2026-12-29); the [microcredentials catalogue][aws-mc], linked from the certification page, did not render and was not read |
| [Google Cloud certification][gcp-certs], [Professional Agentic Architect][gcp-paa], [renewal table][gcp-renew] | Exam format, fee, validity and renewal (read 2026-12-29) |
| [NVIDIA certification][nv-certs], [Databricks certification][db-certs], [Snowflake certifications][snow-certs] and [policies][snow-pol], [Oracle guidelines][ora-guide], [IBM watsonx GenAI Engineer][ibm-wx], [OVHcloud certifications][ovh-certs] | Catalogue contents, validity and launch dates (read 2026-12-29) |
| [CSA TAISE][taise], [TAISE Agentic draft][csa-agentic] | Base exam format, draft domains, launch history |
| [AWS AIP-C01 exam guide][aws-guide], [domain 2][aws-d2], [certification page][aws-cert] | Domains, agent tasks, out-of-scope list; test delivery |
| [Microsoft AI-103 study guide][ms-ai103], [credential page][ms-cred] | Skills measured and weights |
| [NVIDIA NCP-AAI][nvidia-aai] | Status and blueprint |
| [Databricks Context Engineer][db-ctx], [GenAI Engineer][db-genai] | Content and weights |
| [Anthropic certifications article][anthropic-four], [Partner Network][anthropic-network] | Programme, roles, partner-only access, dates |
| [Service partners][claude-svc-partners], [Powered by Claude][claude-powered] | Partner counts and the certified-experts line (read 2026-12-24) |
| [Anthropic partner certifications][anthropic-partner-certs], [Pearson VUE: Anthropic][pearson-anthropic] | Exam codes, prices, tier eligibility, delivery, CCDV-P listing (read 2026-12-21) |
| [MeasureUp AI practice tests][mu-ai], [all products][mu-all] | Third-party practice tests: counts per platform, exam codes covered, badge rule, catalogue size (read 2026-12-21) |
| [Microsoft AI-901][ms-ai901], [AI-300][ms-ai300], [OpenAI Partner Network][openai-partner-network] | Credential names and page dates; partner tiers and planned specializations (read 2026-12-21) |
| [OpenAI Academy courses][openai-academy], [Certifications launch][openai-certs], [Certified app][openai-app] | Badge status, announcement, app access |
| [Claude Academy home][claude-academy], [catalogue][claude-academy-all], [Build with Claude][claude-academy-build] | Free-course statement, resource count and course titles (read 2026-12-24) |
| [Claude Academy course list][claude-academy-courses], [FAQ][claude-academy-faq], [GA changelog][claude-academy-ga], [connector help][claude-academy-mcp], [Claude in Academy][claude-in-academy] | Badge labels and rule, exam separation, retiring courses, GA date, MCP server, default-on setting (read 2026-12-29) |
| Course pages: [Claude API][academy-c-api], [Bedrock][academy-c-bedrock], [Google Cloud][academy-c-gcp], [MCP][academy-c-mcp], [MCP advanced][academy-c-mcp-adv] | "Retiring soon" marks (read 2026-12-29) |
| [Claude Frontier Academy][claude-frontier] | Nomination rule, residency stages, badge timing, stated aims (read 2026-12-29) |
| [Claude Cookbook][claude-cookbook], [repo][claude-cookbooks-repo], [agent security webinar][webinar-secure-agents], [roadmap review][webinar-rearview], [Foundry webinar][webinar-foundry], [community][claude-community], [Luma calendar][claude-community-luma] | Cookbook description and recipes, licence and stars; webinar dates, formats and topics; community counts and programmes (read 2026-12-24; stars 2026-12-29) |
| [Hugging Face Agents Course][hf-cert] | Certificate criteria |
| [Security Certification Roadmap][jerimy-site], [repo][jerimy-repo] | Broader security-cert chart, licence and last push |
| [IT Career Roadmap page][jerimy-it-page], [image][jerimy-it-png] | General IT career chart (2020 edition, October 2019; anecdotal by its own note): tracks, salary axis, no AI roles |
| [N1ckw1ck/CybersecCerts-Mapping][n1ck-repo] | 2026 community fork of the chart: licence, changelog version, AI entries |

[secai]: https://www.comptia.org/en-us/certifications/secai/
[agentops]: https://www.comptia.org/en-us/certifications/agentops/
[agent-essentials]: https://www.comptia.org/en-us/certifications/ai-agent-essentials/
[iapp-bok]: https://iapp.org/certify/body-of-knowledge-aigp
[aaia]: https://www.isaca.org/credentialing/aaia
[aaism]: https://www.isaca.org/credentialing/aaism
[aair]: https://www.isaca.org/credentialing/aair
[aaig]: https://www.isaca.org/credentialing/aaig
[gasae]: https://www.giac.org/certifications/ai-security-automation-engineer-gasae/
[giac-cat]: https://www.giac.org/certifications/
[mcpa]: https://training.linuxfoundation.org/certification/model-context-protocol-associate-mcpa/
[saia]: https://training.linuxfoundation.org/certification/secure-ai-associate-saia/
[sf-afs]: https://trailhead.salesforce.com/credentials/agentforcespecialist
[aws-aibs]: https://aws.amazon.com/certification/certified-ai-business-strategist/
[gcp-gail]: https://cloud.google.com/learn/certification/generative-ai-leader
[cncf-certs]: https://www.cncf.io/training/certification/
[cncf-2027]: https://www.cncf.io/announcements/2026/11/10/cncf-launches-certified-kubernetes-network-engineer-certification-ckne-to-advance-production-ready-networking-skills-for-ai-era/
[aws-aibs-guide]: https://docs.aws.amazon.com/aws-certification/latest/ai-business-strategist-01/ai-business-strategist-01.html
[gcp-gail-guide]: https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf
[learn-catalog-doc]: https://learn.microsoft.com/training/support/catalog-api
[msfthub]: https://msfthub.com/
[mscerts-hub]: https://github.com/mscerts/hub
[taise]: https://cloudsecurityalliance.org/education/taise
[csa-agentic]: https://labs.cloudsecurityalliance.org/agentic/agentic-taise-body-of-knowledge-v1/
[aws-guide]: https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01.html
[aws-d2]: https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01-domain2.html
[disciplines-certs]: agentic-engineering-disciplines-landscape.md#skills-and-certifications
[aws-cert]: https://aws.amazon.com/certification/certified-generative-ai-developer-professional/
[aws-certs]: https://aws.amazon.com/certification/
[aws-mla]: https://aws.amazon.com/certification/certified-machine-learning-engineer-associate/
[aws-mc]: https://skillbuilder.aws/category/type/microcredentials
[aws-mc-blog]: https://aws.amazon.com/blogs/training-and-certification/prove-your-agentic-ai-skills-two-new-microcredentials-now-available/
[ms-browse]: https://learn.microsoft.com/en-us/credentials/browse/
[ms-browse-ai]: https://learn.microsoft.com/en-us/credentials/browse/?credential_types=applied%20skills%2Ccertification&subjects=artificial-intelligence
[ms-as-faq]: https://learn.microsoft.com/en-us/credentials/support/applied-skills-faq
[ms-expiry]: https://learn.microsoft.com/en-us/credentials/support/credential-expiration-policy
[ms-as-agent]: https://learn.microsoft.com/en-us/credentials/applied-skills/create-an-ai-agent/
[gcp-certs]: https://cloud.google.com/learn/certification
[gcp-paa]: https://cloud.google.com/learn/certification/agentic-architect
[gcp-renew]: https://support.google.com/cloud-certification/answer/9907853?hl=en
[nv-certs]: https://www.nvidia.com/en-us/learn/certification/
[db-certs]: https://www.databricks.com/learn/training/certification
[snow-certs]: https://learn.snowflake.com/en/certifications/
[snow-pol]: https://learn.snowflake.com/en/pages/snowpro-policies/
[ora-guide]: https://www.oracle.com/education/certification/guidelines/
[ibm-wx]: https://www.ibm.com/training/certification/ibm-certified-watsonx-generative-ai-engineer-associate-C9007000
[ovh-certs]: https://www.ovhcloud.com/en/certifications/
[ms-certs]: ../non-cc/agents/microsoft-365-copilot-analysis.md#training-and-certification
[gh-certs]: ../non-cc/agents/github-copilot-cloud-agent-analysis.md#github-certifications
[ms-ai103]: https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-103
[ms-cred]: https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-apps-and-agents-developer-associate/
[nvidia-aai]: https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/
[db-ctx]: https://www.databricks.com/learn/certification/context-engineer-associate
[db-genai]: https://www.databricks.com/learn/certification/genai-engineer-associate
[anthropic-four]: https://claude.com/resources/articles/four-role-based-claude-certifications
[anthropic-network]: https://www.anthropic.com/news/claude-partner-network
[claude-svc-partners]: https://claude.com/marketplace/service-partners
[claude-powered]: https://claude.com/partners/powered-by-claude
[anthropic-partner-certs]: https://anthropic-partners.skilljar.com/page/partner-certifications
[pearson-anthropic]: https://www.pearsonvue.com/us/en/anthropic.html
[mu-ai]: https://www.measureup.com/ai-practice-tests
[mu-all]: https://www.measureup.com/all-products.html
[ms-ai901]: https://learn.microsoft.com/en-us/credentials/certifications/azure-ai-fundamentals/
[ms-ai300]: https://learn.microsoft.com/en-us/credentials/certifications/operationalizing-machine-learning-and-generative-ai-solutions/
[openai-partner-network]: https://openai.com/index/introducing-openai-partner-network/
[openai-academy]: https://help.openai.com/en/articles/20001270-openai-academy-courses
[claude-academy]: https://academy.claude.com/
[claude-academy-all]: https://academy.claude.com/all
[claude-academy-build]: https://academy.claude.com/collections/build-with-claude
[claude-academy-courses]: https://academy.claude.com/courses
[claude-academy-faq]: https://academy.claude.com/help/faq
[claude-academy-mcp]: https://academy.claude.com/help/mcp
[claude-academy-ga]: https://claude.com/changelog/claude-academy
[claude-in-academy]: https://support.claude.com/en/articles/18692342-manage-claude-in-academy-for-your-organization
[academy-c-api]: https://academy.claude.com/courses/building-with-the-claude-api
[academy-c-bedrock]: https://academy.claude.com/courses/claude-with-amazon-bedrock
[academy-c-gcp]: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai
[academy-c-mcp]: https://academy.claude.com/courses/introduction-to-model-context-protocol
[academy-c-mcp-adv]: https://academy.claude.com/courses/model-context-protocol-advanced-topics
[claude-frontier]: https://claude.com/programs/frontier-academy
[claude-cookbook]: https://platform.claude.com/cookbook/
[claude-cookbooks-repo]: https://github.com/anthropics/claude-cookbooks
[webinar-secure-agents]: https://claude.com/resources/webinars/how-anthropic-secures-its-agents
[webinar-rearview]: https://claude.com/resources/webinars/claude-rearview-roadmap-review-november-2026
[webinar-foundry]: https://claude.com/resources/webinars/claude-in-microsoft-foundry-control-the-cost-prove-the-value
[claude-community]: https://claude.com/community
[claude-community-luma]: https://luma.com/claudecommunity
[openai-certs]: https://openai.com/index/openai-certificate-courses/
[openai-app]: https://help.openai.com/en/articles/20001151-openai-certified-app
[hf-cert]: https://huggingface.co/learn/agents-course/en/unit1/get-your-certificate
[jerimy-site]: https://pauljerimy.com
[jerimy-repo]: https://github.com/PaulJerimy/SecCertRoadmapHTML
[jerimy-it-page]: https://pauljerimy.com/it-career-roadmap/
[jerimy-it-png]: https://pauljerimy.com/wp-content/uploads/2020/10/IT_CareerPaths2020HighRes.png
[n1ck-repo]: https://github.com/N1ckw1ck/CybersecCerts-Mapping
[ai-sec-maestro]: ai-security-governance-analysis.md#1-maestro-cloud-security-alliance
[ai-sec-mcp]: ai-security-governance-analysis.md#mcp-ecosystem-security
[identity-auth]: agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal
[prompt-injection]: agentic-ai-vulnerability-landscape.md#prompt-injection-attacks-and-defenses
[sg-ai-200]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-200
[sg-ai-300]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-300
[sg-ai-500]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-500
[sg-ai-901]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901
[sg-ab-100]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100
[sg-ab-210]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-210
[sg-ab-250]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-250
[sg-ab-330]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-330
[sg-ab-410]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-410
[sg-ab-620]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-620
[sg-ab-650]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-650
[sg-ab-730]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-730
[sg-ab-731]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-731
[sg-ab-900]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-900
[sg-az-401]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-401
[sg-dp-420]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-420
[sg-dp-800]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-800
[sg-sc-500]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-500
[sg-gh-300]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-300
[sg-gh-600]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-600
[sg-gh-700]: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-700
[apl-mcp]: https://learn.microsoft.com/en-us/credentials/applied-skills/integrate-model-context-protocol-tools-with-agents-in-microsoft-foundry/
[apl-studio]: https://learn.microsoft.com/en-us/credentials/applied-skills/build-an-agent-in-microsoft-copilot-studio/
[apl-tools]: https://learn.microsoft.com/en-us/credentials/applied-skills/develop-an-agent-with-integrated-tools/
[apl-start]: https://learn.microsoft.com/en-us/credentials/applied-skills/get-started-developing-agents-in-microsoft-foundry/
[apl-auto]: https://learn.microsoft.com/en-us/credentials/applied-skills/enhance-agents-with-autonomous-capabilities/
[apl-chat]: https://learn.microsoft.com/en-us/credentials/applied-skills/build-a-generative-ai-chat-app/
[apl-secure]: https://learn.microsoft.com/en-us/credentials/applied-skills/secure-ai-solutions-in-the-cloud/
[apl-pg]: https://learn.microsoft.com/en-us/credentials/applied-skills/build-ai-powered-solutions-by-using-microsoft-azure-database-for-postgresql/
[apl-research]: https://learn.microsoft.com/en-us/credentials/applied-skills/generate-reports-with-ai-research-agents/
[apl-flows]: https://learn.microsoft.com/en-us/credentials/applied-skills/streamline-business-workflows-with-ai-chat/
[apl-purview]: https://learn.microsoft.com/en-us/credentials/applied-skills/protect-information-in-microsoft-365-copilot-by-using-microsoft-purview/
[apl-accel]: https://learn.microsoft.com/en-us/credentials/applied-skills/accelerate-app-development-by-using-github-copilot/
[apl-issues]: https://learn.microsoft.com/en-us/credentials/applied-skills/resolve-github-issues-by-using-github-copilot/
[apl-secrets]: https://learn.microsoft.com/en-us/credentials/applied-skills/manage-github-secret-scanning-by-using-github-copilot/
[ms-cred-overview]: https://learn.microsoft.com/en-us/credentials/support/cred-overview
[ms-as-process]: https://learn.microsoft.com/en-us/credentials/support/appliedskills-process-overview
[ms-gh700]: https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-professional/
[aws-aif]: https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html
[aws-aif-d2]: https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain2.html
[aws-aif-d3]: https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01-domain3.html
[aws-mla-guide]: https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html
[aws-mla-d3]: https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain3.html
[aws-mla-d4]: https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain4.html
[aws-aib-d1]: https://docs.aws.amazon.com/aws-certification/latest/ai-business-strategist-01/ai-business-strategist-01-domain1.html
[gcp-paa-guide]: https://services.google.com/fh/files/misc/professional_agentic_architect_exam_guide_english.pdf
[gcp-mle-guide]: https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english_3.1_final.pdf
[nv-aai-guide]: https://dam-cdn.nvd.orangelogic.com/AssetLink/64tei188l3tt132l265u1ipjoexdl1p5.pdf
[nv-genl-p-guide]: https://dam-cdn.nvd.orangelogic.com/AssetLink/a38r3688v26wf6u414c64805b8i6awa3.pdf
[nv-genl-a]: https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-associate/
[nv-genl-p]: https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-professional/
[nv-genm]: https://www.nvidia.com/en-us/learn/certification/generative-ai-multimodal-associate/
[db-ctx-guide]: https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Context-Engineer-Associate-Exam-Guide-August-2026.pdf
[db-genai-guide]: https://www.databricks.com/sites/default/files/2026-10/databricks-certified-gen-ai-associate-exam-guide-august-2026.pdf
[snow-c03]: https://learn.snowflake.com/en/certifications/snowpro-GenAI-C03/
[snow-faq]: https://publish-p93462-e887935.adobeaemcloud.com/content/dam/GenAIGES-C03FAQS.pdf
[sf-guide]: https://help.salesforce.com/s/articleView?id=005298924&type=1
[ant-ccao-f]: https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542847%2FClaude+Certified+Associate+%E2%80%93+Foundations+Exam+Guide.pdf
[ant-ccdv-f]: https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf
[ant-ccar-f]: https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542750%2FClaude+Certified+Architect+%E2%80%93+Foundations+Exam+Guide.pdf
[ant-ccar-p]: https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542810%2FClaude+Certified+Architect+%E2%80%93+Professional+Exam+Guide.pdf
[ant-ccar-f11]: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf
[ant-ccar-p11]: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf
