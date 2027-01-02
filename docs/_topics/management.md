# Topic Hub: Agent Management

Running many agents: fleet policy, registries and inventory, cost attribution, identity, licences
and lifecycle. Pointers only; see [the hub index](README.md).

## Claude Code fleets

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-managed-settings-fleet-analysis.md § Four delivery channels](../cc-native/configuration/CC-managed-settings-fleet-analysis.md#four-delivery-channels) | How the managed settings tier reaches a fleet | cc-native |
| [CC-managed-settings-fleet-analysis.md § Ranking and combining](../cc-native/configuration/CC-managed-settings-fleet-analysis.md#ranking-and-combining) | Which managed source wins, and how sources combine | cc-native |
| [CC-managed-settings-fleet-analysis.md § Checking that a policy is in force](../cc-native/configuration/CC-managed-settings-fleet-analysis.md#checking-that-a-policy-is-in-force) | Confirming a policy is applied | cc-native |
| [CC-managed-settings-fleet-analysis.md § Fleet scope: what this doesn't give you](../cc-native/configuration/CC-managed-settings-fleet-analysis.md#fleet-scope-what-this-doesnt-give-you) | Policy, not inventory: no org-level agent registry; telemetry instead | cc-native |
| [CC-managed-settings-fleet-analysis.md § MCP access control](../cc-native/configuration/CC-managed-settings-fleet-analysis.md#mcp-access-control) | Managed MCP: an exclusive server set or allow and deny lists, what survives exclusive control, and an upgrade caveat | cc-native |
| [CC-permissions-bypass-analysis.md § Disabling Organization-Wide](../cc-native/sandboxing/CC-permissions-bypass-analysis.md#disabling-organization-wide) | Turning off permission bypass for an organization | cc-native |
| [CC-mods-function-hooks-analysis.md § Governance](../cc-native/plugins-ecosystem/CC-mods-function-hooks-analysis.md#governance) | Built-in guard mod that protects what an organization manages | cc-native |
| [CC-memory-system-analysis.md § Organization-Wide Managed CLAUDE.md](../cc-native/context-memory/CC-memory-system-analysis.md#organization-wide-managed-claudemd) | Organization-wide managed CLAUDE.md | cc-native |
| [CC-skills-adoption-analysis.md § Organization-Level Skill Provisioning (Claude Team and Enterprise)](../cc-native/agents-skills/CC-skills-adoption-analysis.md#organization-level-skill-provisioning-claude-team-and-enterprise) | Provisioning skills for Team and Enterprise | cc-native |
| [CC-multi-account-switching-landscape.md](../cc-community/CC-multi-account-switching-landscape.md) | Running several Claude Code subscription accounts via `CLAUDE_CONFIG_DIR` and tools built on it | cc-community |
| [CC-cli-reference.md § Corporate launcher](../cc-native/configuration/CC-cli-reference.md#corporate-launcher) | `CLAUDE_CODE_PROCESS_WRAPPER` and its setting: an organization's launcher that wraps each Claude Code process, the exec contract it must meet and the processes it does not cover | cc-native |

## Cost attribution

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-monitoring-telemetry-analysis.md § Cost attribution](../cc-native/configuration/CC-monitoring-telemetry-analysis.md#cost-attribution) | Team and cost-centre tags, per-subagent spend from `agent_id`, per-user options by billing path | cc-native |
| [CC-web-auth-setup-analysis.md § Monitoring Org Spend — Usage and Cost Admin API](../cc-native/ci-remote/CC-web-auth-setup-analysis.md#monitoring-org-spend--usage-and-cost-admin-api) | Org-wide spend by key and workspace | cc-native |

## Registries and inventory

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agentic-enterprise-os-landscape.md § Microsoft 365 alternatives and their AI assistants](../non-cc/frameworks/agentic-enterprise-os-landscape.md#microsoft-365-alternatives-and-their-ai-assistants) | AI features in Nextcloud, OpenCloud and ownCloud, and an overlap matrix against Microsoft 365 and Copilot (Google Workspace, Zoho, Proton, Infomaniak kSuite, openDesk, La Suite): mail, office, files, chat, assistant and where its models run, agent access, self-host, entry price (read 2026-12-07) | non-cc |
| [agentic-enterprise-os-landscape.md § Agent registries compared](../non-cc/frameworks/agentic-enterprise-os-landscape.md#agent-registries-compared) | A2A agent cards, MCP Registry, AWS, Google Cloud, Agent 365, Agentforce, ServiceNow AI Control Tower, IBM watsonx.governance, Workday: versions, ownership, retirement | non-cc |
| [microsoft-365-copilot-analysis.md § Governance: Agent 365 covers agents, not SharePoint skills](../non-cc/agents/microsoft-365-copilot-analysis.md#governance-agent-365-covers-agents-not-sharepoint-skills) | What Agent 365 governs and what it doesn't | non-cc |
| [microsoft-agent-stack-analysis.md](../non-cc/agents/microsoft-agent-stack-analysis.md) | Frontier, Foundry, Copilot Studio, Agent 365 and the other names | non-cc |
| [microsoft-agent-stack-analysis.md § Design guidance](../non-cc/agents/microsoft-agent-stack-analysis.md#design-guidance-what-an-agent-may-propose-versus-what-policy-allows-read-2026-12-16) | Autonomy kept apart from authority, a gateway as the only route, and an orchestration ladder | non-cc |
| [microsoft-agent-stack-analysis.md § Process mining and its MCP server](../non-cc/agents/microsoft-agent-stack-analysis.md#process-mining-and-its-mcp-server-read-2026-12-27) | Power Automate process and task mining: data sources, Copilot limits, the Process Mining MCP server, licences | non-cc |
| [process-mining-landscape.md](../non-cc/frameworks/process-mining-landscape.md) | Process-mining platforms, agent access over MCP and skills, open-source libraries, standards, the PMAx data caveat | non-cc |
| [salesforce-agentforce-analysis.md § Agentforce Registry and MuleSoft Agent Fabric](../non-cc/agents/salesforce-agentforce-analysis.md#agentforce-registry-and-mulesoft-agent-fabric) | Agentforce Registry and MuleSoft Agent Fabric | non-cc |
| [zed-analysis.md § External agents and the ACP Registry](../non-cc/coding-agents/zed-analysis.md#external-agents-and-the-acp-registry) | Installing external agents from the ACP Registry | non-cc |

## Cloud agent stacks

| Doc / section | What it covers | Bucket |
|---|---|---|
| [cloud-agent-platforms-landscape.md](../non-cc/infrastructure/cloud-agent-platforms-landscape.md) | Six cloud agent stacks compared in one dated table (no prices) | non-cc |
| [cloud-landing-zones-landscape.md](../non-cc/infrastructure/cloud-landing-zones-landscape.md) | Landing zones as the IaC base under cloud agent platforms: ALZ/AVM, Control Tower, AFT, LZA, Google example foundation, Azure AI Landing Zones, Azure Copilot Deployment agent | non-cc |
| [aws-agent-stack-analysis.md](../non-cc/agents/aws-agent-stack-analysis.md) | AWS: AgentCore, Bedrock Agents, Amazon Quick; IAM roles, identity, licences | non-cc |
| [google-cloud-agent-stack-analysis.md](../non-cc/agents/google-cloud-agent-stack-analysis.md) | Google Cloud: Agent Platform, ADK, Gemini Enterprise; roles, identity, licences | non-cc |
| [microsoft-agent-stack-analysis.md § Roles, identity and licences](../non-cc/agents/microsoft-agent-stack-analysis.md#roles-identity-and-licences) | Azure/Foundry: RBAC roles, managed identity, Entra agent identity, licences | non-cc |
| [microsoft-agent-stack-analysis.md § Checking agent configuration in a tenant](../non-cc/agents/microsoft-agent-stack-analysis.md#checking-agent-configuration-in-a-tenant-community-tools-2026-12-07) | Maester's Copilot Studio and agent-identity checks; Microsoft365DSC tenant configuration as code | non-cc |
| [oracle-cloud-agent-stack-analysis.md](../non-cc/agents/oracle-cloud-agent-stack-analysis.md) | Oracle: OCI Generative AI Agents, Fusion AI Agent Studio; IAM, licences | non-cc |
| [ibm-agent-stack-analysis.md](../non-cc/agents/ibm-agent-stack-analysis.md) | IBM: watsonx Orchestrate and ADK; connections, MAU plans | non-cc |
| [ibm-agent-stack-analysis.md § IBM Bob](../non-cc/agents/ibm-agent-stack-analysis.md#ibm-bob-coding-agent) | IBM Bob, IBM's coding and SDLC agent: surfaces, models, list prices and GA dates (SaaS and self-hosted) | non-cc |
| [alibaba-cloud-agent-stack-analysis.md](../non-cc/agents/alibaba-cloud-agent-stack-analysis.md) | Alibaba Cloud: Model Studio, AgentRun, Agent Identity; RAM policies, licences | non-cc |

## Work classification

| Doc / section | What it covers | Bucket |
|---|---|---|
| [goal-tracking-attribution-landscape.md § Core vs context](../sdlc-lcm/goal-tracking-attribution-landscape.md#core-vs-context-classifying-work-moore) | Moore's core/context × mission-critical grid applied to issues, PRs, milestones, agent runs and time spent; related models | sdlc-lcm |
| [agentic-engineering-disciplines-landscape.md § Vendor interview study: Anthropic, "Working with AI"](../sdlc-lcm/agentic-engineering-disciplines-landscape.md#vendor-interview-study-anthropic-working-with-ai) | Anthropic's interview study of companies using AI: where value came from, staffing effects, bottlenecks and the limits the study states; Claude customer stories as vendor case material | sdlc-lcm |
| [agentic-engineering-disciplines-landscape.md § Delivery metrics for agentic work](../sdlc-lcm/agentic-engineering-disciplines-landscape.md#delivery-metrics-for-agentic-work) | Whether DORA, DX and GitHub metrics were updated for agent work: five DORA metrics kept, experiment frequency, agent hourly rate, counts of pull requests authored by Copilot cloud agent | sdlc-lcm |

## Identity, licences and lifecycle

| Doc / section | What it covers | Bucket |
|---|---|---|
| [agent-identity-auth-landscape.md § 1. Authenticate the agent (agent as a first-class principal)](../sdlc-lcm/agent-identity-auth-landscape.md#1-authenticate-the-agent-agent-as-a-first-class-principal) | The agent as a first-class principal | sdlc-lcm |
| [agent-identity-auth-landscape.md § 2. Authorize the agent on behalf of a human (delegated, scoped, auditable)](../sdlc-lcm/agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable) | Delegated, scoped, auditable authorization; WorkOS Agent Auth blueprints | sdlc-lcm |
| [salesforce-agentforce-analysis.md § Licences and roles for Agentforce agents](../non-cc/agents/salesforce-agentforce-analysis.md#licences-and-roles-for-agentforce-agents) | Licences and roles for Agentforce agents | non-cc |
| [salesforce-agentforce-analysis.md § Best Practices: Agent Development Lifecycle](../non-cc/agents/salesforce-agentforce-analysis.md#best-practices-agent-development-lifecycle) | Agent development lifecycle practices | non-cc |
| [agentic-sdlc-patterns.md § 1. ADLC (Agentic Development Lifecycle)](../sdlc-lcm/agentic-sdlc-patterns.md#1-adlc-agentic-development-lifecycle) | ADLC: lifecycle for LLM-centred products | sdlc-lcm |
| [oss-alm-landscape.md § Comparison Matrix](../sdlc-lcm/oss-alm-landscape.md#comparison-matrix) | Open-source application lifecycle management tools compared for a possible Phase 3 adoption | sdlc-lcm |

Related hubs: [cost.md](cost.md), [security.md](security.md), [plugins.md](plugins.md), [long-running.md](long-running.md).
