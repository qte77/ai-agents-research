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

Vendor catalogues add two kinds outside these tables: lab-assessed credentials, earned by solving tasks in a live
environment (Microsoft Applied Skills, AWS microcredentials; Google's Professional Agentic Architect adds a lab
part to its exam), and free course badges (Databricks). Both are listed
under [Vendor credential catalogs](#vendor-credential-catalogs).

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
| NVIDIA NCP-AAI (Agentic AI, Professional) | "Coming soon" on the page; 60-70 questions, 120 minutes, $200 | Architecting, developing, deploying and governing multi-agent solutions: reasoning, planning, memory, evaluation, human-in-the-loop, guardrails | Agent architecture and design 15%; Agent development 15%; Evaluation and tuning 13%; Deployment and scaling 13%; Cognition, planning and memory 10%; Knowledge integration 10%; NVIDIA platform 7%; Run, monitor, maintain 5%; Safety, ethics, compliance 5%; Human-AI interaction 5% (the listed weights sum to 98%) |
| Databricks Context Engineer Associate | Proctored; available; 45 questions, 90 minutes, $200, valid 2 years | Context for agent systems: system prompts, retrieval, memory, tool integration through protocols such as MCP, compaction and trimming, multi-agent and long-horizon context, governance | Not on the page (in the exam guide, unread) |
| Databricks Generative AI Engineer Associate | Proctored; available | RAG and LLM chains; the page text has no agent mention | Design 14%; Data preparation 14%; Application development 30%; Assembling and deploying 22%; Governance 8%; Evaluation and monitoring 12% |
| AWS Certified AI Business Strategist (AIB-C01) | Beta exam (read 2026-12-08): Pearson VUE test centre or online; 85 questions; $50 during the beta, $100 after; pass mark 700 of 1,000; an Early Adopter badge for passing by 2027-02-15. Duration conflicts: 170 minutes on the [certification page][aws-aibs], 130 minutes in the [exam guide][aws-aibs-guide]. Validity not stated | For business roles (product, programme, sales, consulting, analysts); no coding needed, and the page says the exam "does not assess AWS services knowledge". The guide names Amazon Bedrock Guardrails and Knowledge Bases but no agent topic (its domain sub-pages were not read) | AI fundamentals and literacy 24%; AI strategy and business value 28%; AI governance and responsible AI 24%; business readiness and transformation 24% |
| Google Cloud Generative AI Leader | Proctored exam, available (read 2026-12-08): online or test centre; 50-60 questions, 90 minutes, $99, valid 3 years; no prerequisites | For any role, "with or without hands-on technical experience". Its [exam guide][gcp-gail-guide] lists agents as a layer of the gen AI landscape and asks candidates to "Define the purpose and types of tooling for gen AI agents", including how agents use tools (extensions, functions, data stores, plugins); no MCP, multi-agent or guardrail topic | Fundamentals of gen AI ~30%; Google Cloud's gen AI offerings ~35%; techniques to improve model output ~20%; business strategies ~15% |
| Google Cloud Professional Agentic Architect | Two parts (read 2026-12-29): a proctored multiple-choice exam, online or onsite (50-60 questions, 2 hours, $200, English and Japanese), then, after a pass, hands-on labs in Google Skills; valid 1 year; no prerequisites; 3+ years building and running cloud solutions, including 1+ years building agentic solutions on Google Cloud, recommended ([exam page][gcp-paa]). Google's [renewal table][gcp-renew] renews it by the standard exam only (adds 1 year); renewal by continuing education is "Not Yet Available" | For practitioners who design and run autonomous agentic workflows in Google Cloud | Not read (exam guide unread) |
| Salesforce Certified Agentforce Specialist | Exam; the credential page states no format, date or price, and the exam listing it links (code AI-201 in its address) renders only with JavaScript and was not read (read 2026-12-08) | For people "responsible for managing and optimizing Agentforce", Salesforce's agent platform, with "deep understanding of both Salesforce platform configuration and Agentforce capabilities" | None read |
| Anthropic Claude Certified Architect: Foundations (CCAR-F) | Partner-only proctored exam; available to partners from 2026-03-12. Delivered by [Pearson VUE][pearson-anthropic] at a test centre or online (OnVUE); $125 on Anthropic's [partner certifications page][anthropic-partner-certs] (read 2026-12-21) | Aimed at solution architects who design and build agent systems with Claude | None published |
| Anthropic Developer: Foundations (CCDV-F), Associate: Foundations (CCAO-F), Architect: Professional (CCAR-P) | Partner-only proctored; marked "New" in the 2026-07-23 article. Pearson VUE delivery; $125, $99 and $175. The Associate exam "Does not count toward Claude Partner Network tier eligibility"; [Pearson VUE][pearson-anthropic] says the Developer and Architect exams count toward it (both read 2026-12-21) | Developer track includes the Claude API, tool use and agent development; Professional covers integration architecture, governance and evaluation | None published |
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
| Microsoft | [Credentials browser][ms-browse] | Certifications, exams and Applied Skills; Applied Skills are awarded on performance in a lab ([FAQ][ms-as-faq]) | Yes: credential type and subject. [AI certifications and Applied Skills][ms-browse-ai] gave 26 results, including the retired Applied Skill "Create an AI agent" ([page][ms-as-agent]) | Applied Skills and fundamentals certifications do not expire; role-based and specialty certifications are valid one year and renewed before they expire ([policy][ms-expiry]) |
| AWS | [Certification][aws-certs], [microcredentials][aws-mc] | Certifications from Foundational (including AI Practitioner) to Professional and Specialty; microcredentials assessed in a live AWS environment. Two agentic ones were added on 2026-09-29, AWS Securing Agent Identities Demonstrated and AWS Databases for Agentic AI Demonstrated, free on Skill Builder, beside AWS Agentic AI Demonstrated ([blog][aws-mc-blog]) | None seen | 3 years on the [ML Engineer page][aws-mla]; microcredential validity not found on the pages read (the microcredentials catalogue did not render without sign-in) |
| Google Cloud | [Certification][gcp-certs] | Certifications, including Professional Agentic Architect (row above) | None seen | 1, 2 or 3 years by certification ([renewal table][gcp-renew]) |
| NVIDIA | [Certification][nv-certs] | Associate and professional exams, including NCP-AAI (row above) | None seen | 2 years, then the exam is retaken |
| Databricks | [Certification][db-certs] | Proctored exams and a free Databricks Fundamentals badge | None seen | 2 years; recertify by passing the current exam version |
| Snowflake | [Certifications][snow-certs] | SnowPro exams, including the Specialty series (Gen AI, AI Governance & Security, and Native Apps, retiring 2027-01-31) | None seen | 2 years ([policies][snow-pol]) |
| Oracle | [Certification guidelines][ora-guide] | Policy page; the catalogue was not read | Not checked | OCI certifications 24 months, Oracle Cloud Applications certifications 18 months |
| IBM | [watsonx Generative AI Engineer - Associate][ibm-wx] | The credential page exists; its exam details did not render | Not checked | Not found |
| OVHcloud | [Certifications][ovh-certs] | E-learning certification courses at Associate level; two are on AI: "AI Solutions: Learn, train, launch" and "AI Endpoints: Plug, play, create" | None seen | Not stated on the page read |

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
| 2027-01-13 | Last day to take AWS ML Engineer Associate's current exam, MLA-C01 | [AWS][aws-mla] |
| 2027-01-26 | Snowflake SnowPro Specialty: AI Governance & Security live exam launches | [Snowflake][snow-certs] |
| 2027-02-15 | Last day to pass AWS AIB-C01 for its Early Adopter badge | [AWS][aws-aibs] |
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
   (AB-620, AI-500, GH-600) are covered in their own docs (see [Cross-references](#cross-references)).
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

Read first-party but dropped: ISC2 (the AI security certification page returned 403), the Google Professional
Machine Learning Engineer page (its text had no agent content), the GIAC GAIPS detail page (not readable; the GAIPT row
above rests on the catalogue text only). The AWS AI Business Strategist, Google Generative AI Leader, KAIA and CKIE
credentials, left out on a first read on 2026-12-08, were re-read the same day and are now rows above with their status.
Oracle's OCI Generative AI Professional (1Z0-1127-25) page timed out on three tries on 2026-12-08; search snippets suggest an
agent-related domain, but they are not a page read, so it stays out. Reassess: the issuer page readable. Not assessed: EC-Council and PMI-CPMAI (issuer pages returned 403 on 2026-12-08), IBM (its training page loaded on 2026-12-08 but listed no AI or agentic certification; on 2026-12-29 a watsonx Generative AI Engineer certification page exists, but its exam details did not render) and Snowflake (its certification page loaded on 2026-12-08 and lists SnowPro Specialty Gen AI, AI Governance & Security and Advanced MLOps Engineer, but their agent content was not read; on 2026-12-29 the catalogue dates the AI Governance & Security live exam to 2027-01-26). Reassess each when its issuer page is readable and names agent content. The GIAC and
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
