---
title: Cloud Landing Zones — Azure, AWS, Google Cloud and the Agentic Infrastructure Built on Them
purpose: What a cloud landing zone is, how it rests on declarative, idempotent infrastructure as code, the per-cloud offers, and the agentic and AI infrastructure built on them.
created: 2026-12-10
updated: 2026-12-10
status: assess
---

**Abbreviations:** IaC = infrastructure as code; CaC = configuration as code; DSC = desired-state configuration; CAF = Cloud Adoption Framework (Microsoft); ALZ = Azure Landing Zones; AVM = Azure Verified Modules; SCP = service control policy (AWS); AFT = Account Factory for Terraform; LZA = Landing Zone Accelerator on AWS; FAST = Fabric FAST, the organisation toolkit in Cloud Foundation Fabric; CDK = Cloud Development Kit; OU = organizational unit; MCP = Model Context Protocol; GA = generally available; BSL = Business Source License.

## What It Is

A landing zone is the governed starting environment for a cloud tenant: an account or subscription hierarchy,
shared services (networking, logging, identity) and policy guardrails that every workload account inherits.
It has no AI part by itself. It belongs in this corpus because it is the most concrete production form of
configuration as code, desired-state configuration and idempotent deployment, and because the agent platforms
of the three large clouds are now documented as sitting on top of one. All three vendors publish the landing
zone as code, so an agent that writes Terraform or Bicep is writing for it.

## 1. What a Landing Zone Is

| Cloud | First-party definition | Parts | Source |
|---|---|---|---|
| Azure | "an Azure landing zone is a proven and flexible architecture for governing, securing, and scaling a multi-subscription Azure environment" (page updated 2026-10-16) | Platform landing zone (management group hierarchy plus centralised resources) and workload landing zones | [CAF][caf-lz] |
| AWS | "a well-architected, multi-account environment that's based on security and compliance best practices", built by Control Tower on Organizations, Service Catalog and IAM Identity Center | Landing zone, controls, Account Factory, dashboard | [Control Tower][ct-what] |
| Google Cloud | "A landing zone, also called a cloud foundation, is a modular and scalable configuration" for adopting Google Cloud | Console setup guide, Terraform example foundation, partners, blueprints | [Google landing zones][gc-lz] |

Three mechanisms recur (all documented, read 2026-12-10):

- **Vending.** A repeatable, automatable way to hand a new workload its own subscription or account. Azure calls it
  subscription vending and says workload landing zones need a repeatable request, create and distribute process
  ([CAF][caf-lz]). AWS Account Factory is "a configurable account template" with pre-approved configurations
  ([Control Tower][ct-what]); AFT adds a Terraform pipeline fed by an account request file and a `git push`
  ([AFT][aft]).
- **Guardrails.** Policy attached at the hierarchy and inherited downwards. Azure Policy definitions are JSON rules
  assigned to management groups, subscriptions or resources, with effects such as deny and audit
  ([Azure Policy][az-policy]); Azure states that each subscription "inherit[s] the governance and security policies"
  applied to the hierarchy ([CAF][caf-lz]). An AWS SCP "defines a permission guardrail, or sets limits" and grants
  nothing, and it does not apply to the management account ([SCPs][scp]); Control Tower controls are preventive,
  detective or proactive ([Control Tower][ct-what]). Google's Organization Policy Service gives "centralized and
  programmatic control" over an organisation's resources through constraints ([Org Policy][gc-orgpol]).
- **Drift.** Divergence between the declared and the real state. Control Tower defines drift as "divergence from
  best practices", detects it automatically, scans its managed SCPs, resource control policies and declarative
  policies daily and notifies through SNS (Simple Notification Service) ([drift][ct-drift]). Azure Policy
  evaluates once every 24 hours in its standard cycle and can remediate existing and new resources in bulk or
  automatically ([Azure Policy][az-policy]). The Google page read for this entry did not describe drift handling,
  so none is claimed.

## 2. The IaC Cornerstones

| Concept | What it means for a landing zone | First-party text |
|---|---|---|
| Declarative desired state | The code states the end state; the tool works out the steps. | Terraform: configuration files "describe the end state of your infrastructure"; it makes a plan, then applies it on approval, and keeps a state file that "acts as a source of truth" ([Terraform intro][tf-intro]) |
| Idempotency | Applying the same configuration twice leaves the same result, so a pipeline can re-run safely. | Ansible: "An operation is idempotent if the result of performing it once is exactly the same as the result of performing it repeatedly" ([Ansible glossary][ansible-gloss], quote cut short at the page; read 2026-12-10). The corpus's retry-safety use of the term is in [Communication](../../sdlc-lcm/distributed-systems-concepts-landscape.md#communication). |
| Drift detection and reconciliation | Compare real state with declared state, report or repair the difference. | See the drift row in [section 1](#1-what-a-landing-zone-is); Terraform's plan step does the same for resources it manages |
| Policy as code | Guardrails live in version control and go through review. | Azure Policy docs recommend managing policy resources "as code with manual reviews" ([Azure Policy][az-policy]) |

"Desired-state configuration" is an established term for the same idea in host configuration (PowerShell DSC is
mentioned in [microsoft-agent-stack-analysis.md](../agents/microsoft-agent-stack-analysis.md) for Microsoft 365
tenant settings); this doc does not define it further. The glossary has no entry for any of these terms
(checked 2026-12-10).

### Tools

Repository facts from the GitHub API, read 2026-12-10.

| Tool | One line | Stars | Licence |
|---|---|---|---|
| [Terraform][tf-repo] | Declarative HCL, plan then apply; the language of AFT, the ALZ Terraform accelerator and Google's example foundation. The repo describes itself as source-available. | 50,542 | Business Source License (licensor IBM, from the LICENSE file; the API reports `NOASSERTION`) |
| [OpenTofu][tofu-repo] | Declarative infrastructure management; Cloud Foundation Fabric ships `default-versions.tofu` files beside its Terraform ones | 31,150 | MPL-2.0 |
| [Pulumi][pulumi-repo] | "Infrastructure as Code in any programming language" | 25,994 | Apache-2.0 |
| [Crossplane][xp-repo] | "The Cloud Native Control Plane" (Kubernetes-based) | 12,311 | Apache-2.0 |
| [Bicep][bicep-repo] | Declarative language for Azure resources; the ALZ accelerator uses it with AVM | 3,668 | MIT |
| [AWS CDK][cdk-repo] | Defines cloud infrastructure in code; LZA is built on it | 13,003 | Apache-2.0 |

The corpus covers the agent-facing side of Terraform and Pulumi (their MCP servers) in
[Infrastructure operations](../../cc-native/plugins-ecosystem/CC-business-api-integrations.md#infrastructure-operations-monitoring-infrastructure-as-code-hosting).
It has no other coverage of Bicep, OpenTofu, Crossplane or CDK (git grep, 2026-12-10).

## 3. Landing-Zone Offers per Cloud

| Cloud | Offer | What it is | Repo (stars, licence, pushed; read 2026-12-10) | Status |
|---|---|---|---|---|
| Azure | ALZ IaC accelerator with AVM (Terraform or Bicep) | Four phases (planning, prerequisites, bootstrap with a PowerShell module, run through CI/CD); supports Azure DevOps and GitHub. CAF marks it the recommended route; the portal accelerator is for organisations without IaC expertise ([options][caf-impl], page updated 2026-12-01) | [alz-terraform-accelerator][alz-acc]: 211, MIT, 2026-12-10 | Recommended by CAF |
| Azure | Azure Landing Zones (Enterprise-Scale) reference implementation | Same architecture under its older name; documentation moved to Microsoft Learn | [Enterprise-Scale][es]: 1,969, MIT, 2026-12-10 | Active |
| Azure | ALZ-Bicep (classic Bicep) | README dates: starter module removed from the accelerator on 2026-02-16; repository archived on 2027-02-16; AVM Bicep is the successor | [ALZ-Bicep][alz-bicep]: 890, MIT, 2026-12-09 | Retiring |
| AWS | Control Tower | Managed service that builds the landing zone; controls, Account Factory, drift detection | service, no repo | Documented ([Control Tower][ct-what]) |
| AWS | Account Factory for Terraform | Terraform pipeline for provisioning and customising accounts; needs an existing Control Tower landing zone and is "not intended" for application resources ([AFT][aft]) | [AFT][aft-repo]: 825, Apache-2.0, 2026-11-11 | Documented |
| AWS | Landing Zone Accelerator on AWS | Built with CDK, configured by files; its README recommends Control Tower as the foundation | [LZA][lza]: 843, Apache-2.0, 2026-12-09 | Active |
| Google Cloud | Terraform example foundation | "Highly opinionated" landing zone built from Terraform modules, following the Enterprise Foundations Blueprint; its README says to fork it rather than reference the modules remotely | [example foundation][gc-ef]: 1,571, Apache-2.0, 2026-12-10 | Active |
| Google Cloud | Cloud Foundation Fabric, FAST | Organisation toolkit: a design for a Google Cloud organisation plus a Terraform implementation. The Google landing-zone page does not name it | [Fabric][fabric]: 2,161, Apache-2.0, 2026-12-10 | Active |

## 4. Agentic and AI Infrastructure on Top

| Offer | What it does | Link to the landing zone | Control and status (read 2026-12-10) |
|---|---|---|---|
| Azure AI Landing Zones | Reference architecture and code (Portal, Bicep, Terraform on AVM) with an Agent Landing Zone and an AI Gateway Landing Zone; deployable with or without a platform landing zone. The Agent Landing Zone repo has 1,204 stars, MIT | The README calls it an application landing zone; CAF says workload landing zones host AI workloads and policy updates in the platform apply to them ([README][ailz], [CAF][caf-lz]) | The README says "The AI Landing Zone is currently in preview" and that it may use preview services |
| Azure Copilot Deployment agent | Plans a deployment, then generates Terraform or Bicep that you review, edit and open in VS Code for the Web, a GitHub pull request, or the portal | Its page points to the `azure-skills` repo's enterprise infrastructure planner for use outside the portal. No Azure Policy link on the pages read | GA ([agents][az-agents], updated 2026-11-17). "No actions are performed without approval." Greenfield only; no automated CI/CD integration ([Deployment agent][az-deploy], updated 2026-10-15) |
| AWS Bedrock baseline in a landing zone | Architecture blog (2025-06-23) placing Bedrock in a service-network and a generative-AI account | Names the AWS landing zone and LZA networking practices | Reference architecture, not a product ([blog][aws-bedrock-lz]) |
| AWS agentic platform on AgentCore | Blog (2026-10-28): the management and governance layer "can map to an existing AWS Control Tower landing zone"; SCPs cap the permissions of platform and workstream accounts; pipelines check `cdk-nag` output | Documented mapping onto Control Tower | Reference architecture ([blog][aws-agentcore]) |
| AWS multi-account AgentCore Gateway pattern | Blog (2026-09-24): each line-of-business account runs an MCP server and the platform account's AgentCore Gateway aggregates them; deployed with CDK across four accounts | Requires an Organizations multi-account setup; the blog text read does not name Control Tower | Reference implementation ([blog][aws-multiacct]) |
| AWS IaC MCP server | Validates CloudFormation with cfn-lint, checks compliance with cfn-guard and Control Tower proactive controls, searches CDK and CloudFormation docs, analyses failed deployments | Checks templates against Control Tower proactive controls | Part of `awslabs/mcp` (10,015 stars, Apache-2.0) ([README][aws-iac-mcp]). Terraform and Pulumi MCP servers: [Infrastructure operations](../../cc-native/plugins-ecosystem/CC-business-api-integrations.md#infrastructure-operations-monitoring-infrastructure-as-code-hosting) |
| Gemini Cloud Assist | Natural-language design and operation of cloud architectures; generates "Terraform code for infrastructure and organizational policies" | Organization policy is a generation target; no landing-zone link on the page | The page labels it Preview ([overview][gc-assist]) |
| Agent Runtime (Vertex AI Agent Engine) | The overview's enterprise-security table marks VPC Service Controls and customer-managed encryption keys as supported for Agent Runtime; encryption keys only on single-region endpoints | These are the controls a Google foundation applies to the project the agent runs in; the page does not say so | Documented ([overview][gc-runtime]); [per-cloud stack doc](../agents/google-cloud-agent-stack-analysis.md) |

Name clash: AWS Control Tower is the landing-zone service above; ServiceNow's "AI control tower" in
[agentic-enterprise-os-landscape.md](../frameworks/agentic-enterprise-os-landscape.md) is an unrelated agent
governance product.

## 5. Regional Providers

STACKIT ships [stackit-landing-zone][stackit] (Apache-2.0, 28 stars, read 2026-12-10), which its description calls a
way to structure and govern a STACKIT organisation as code. Alibaba Cloud ships
[alibabacloud-landing-zone][alibaba] (MIT, 174 stars, pushed 2026-11-24). The search covered more than these two:
the GitHub repository search for "landing zone" sorted by stars, plus organisation-scoped queries for OVH, Hetzner,
Scaleway, Oracle, IBM and UpCloud (an Open Telekom Cloud query failed and was not retried). That surfaced Oracle's
[oci-landing-zones][oci] organisation (UPL-1.0 licence; its largest repo, the CIS landing-zone quickstart, has 184 stars) and tiny repos from Scaleway
and IBM. OVH, Hetzner and UpCloud queries returned no hit; that shows only that the pattern did not match, not that
none exists.

## Not Included

- Hands-on landing-zone design (network topology, management group layout, account naming).
- Prices and service quotas.
- Cloud security posture products that audit a landing zone from outside.

## See Also

- [aws-agent-stack-analysis.md](../agents/aws-agent-stack-analysis.md) — AgentCore, roles and licences.
- [microsoft-agent-stack-analysis.md](../agents/microsoft-agent-stack-analysis.md) — Foundry and Agent 365.
- [google-cloud-agent-stack-analysis.md](../agents/google-cloud-agent-stack-analysis.md) — Agent Runtime and identity.
- [cloud-agent-platforms-landscape.md](cloud-agent-platforms-landscape.md) — the six stacks side by side.
- [Infrastructure operations](../../cc-native/plugins-ecosystem/CC-business-api-integrations.md#infrastructure-operations-monitoring-infrastructure-as-code-hosting) — IaC MCP servers that act on what a landing zone governs.

## Sources

| Ref | Source | Read |
|---|---|---|
| [caf-lz] | [Azure landing zone overview (CAF)](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/) | 2026-12-10 |
| [caf-impl] | [Platform landing zone implementation options](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/implementation-options) | 2026-12-10 |
| [az-policy] | [Overview of Azure Policy](https://learn.microsoft.com/en-us/azure/governance/policy/overview) | 2026-12-10 |
| [az-agents] | [Agents in Azure Copilot](https://learn.microsoft.com/en-us/azure/copilot/agents) | 2026-12-10 |
| [az-deploy] | [Azure Copilot Deployment agent](https://learn.microsoft.com/en-us/azure/copilot/deployment-agent) | 2026-12-10 |
| [ct-what] | [What is AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html) | 2026-12-10 |
| [ct-drift] | [Detect and resolve drift in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/drift.html) | 2026-12-10 |
| [aft] | [AFT overview](https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html) | 2026-12-10 |
| [scp] | [Service control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) | 2026-12-10 |
| [aws-bedrock-lz] | [Amazon Bedrock baseline architecture in an AWS landing zone](https://aws.amazon.com/blogs/architecture/amazon-bedrock-baseline-architecture-in-an-aws-landing-zone/) | 2026-12-10 |
| [aws-agentcore] | [Building an agentic AI platform on Amazon Bedrock AgentCore](https://aws.amazon.com/blogs/machine-learning/building-an-agentic-ai-platform-on-amazon-bedrock-agentcore/) | 2026-12-10 |
| [aws-multiacct] | [Build a multi-account AI agent with AgentCore Gateway and MCP](https://aws.amazon.com/blogs/machine-learning/build-a-multi-account-ai-agent-with-agentcore-gateway-and-mcp/) | 2026-12-10 |
| [aws-iac-mcp] | [awslabs/mcp, aws-iac-mcp-server README](https://github.com/awslabs/mcp/tree/main/src/aws-iac-mcp-server) | 2026-12-10 |
| [gc-lz] | [Landing zones, Google Cloud Architecture Center](https://docs.cloud.google.com/architecture/landing-zones) | 2026-12-10 |
| [gc-orgpol] | [Organization Policy Service overview](https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview) | 2026-12-10 |
| [gc-assist] | [Gemini Cloud Assist overview](https://docs.cloud.google.com/gemini/docs/cloud-assist/overview) | 2026-12-10 |
| [gc-runtime] | [Agent Engine overview](https://docs.cloud.google.com/agent-builder/agent-engine/overview) | 2026-12-10 |
| [tf-intro] | [Terraform introduction](https://developer.hashicorp.com/terraform/intro) | 2026-12-10 |
| [ansible-gloss] | [Ansible glossary](https://docs.ansible.com/ansible/latest/reference_appendices/glossary.html) | 2026-12-10 |
| [es] | [Azure/Enterprise-Scale](https://github.com/Azure/Enterprise-Scale) | 2026-12-10 |
| [alz-bicep] | [Azure/ALZ-Bicep](https://github.com/Azure/ALZ-Bicep) | 2026-12-10 |
| [alz-acc] | [Azure/alz-terraform-accelerator](https://github.com/Azure/alz-terraform-accelerator) | 2026-12-10 |
| [ailz] | [Azure/AI-Landing-Zones](https://github.com/Azure/AI-Landing-Zones) | 2026-12-10 |
| [aft-repo] | [aws-ia/terraform-aws-control_tower_account_factory](https://github.com/aws-ia/terraform-aws-control_tower_account_factory) | 2026-12-10 |
| [lza] | [awslabs/landing-zone-accelerator-on-aws](https://github.com/awslabs/landing-zone-accelerator-on-aws) | 2026-12-10 |
| [gc-ef] | [terraform-google-modules/terraform-example-foundation](https://github.com/terraform-google-modules/terraform-example-foundation) | 2026-12-10 |
| [fabric] | [GoogleCloudPlatform/cloud-foundation-fabric](https://github.com/GoogleCloudPlatform/cloud-foundation-fabric) | 2026-12-10 |
| [tf-repo] | [hashicorp/terraform](https://github.com/hashicorp/terraform) | 2026-12-10 |
| [tofu-repo] | [opentofu/opentofu](https://github.com/opentofu/opentofu) | 2026-12-10 |
| [pulumi-repo] | [pulumi/pulumi](https://github.com/pulumi/pulumi) | 2026-12-10 |
| [xp-repo] | [crossplane/crossplane](https://github.com/crossplane/crossplane) | 2026-12-10 |
| [bicep-repo] | [Azure/bicep](https://github.com/Azure/bicep) | 2026-12-10 |
| [cdk-repo] | [aws/aws-cdk](https://github.com/aws/aws-cdk) | 2026-12-10 |
| [stackit] | [stackitcloud/stackit-landing-zone](https://github.com/stackitcloud/stackit-landing-zone) | 2026-12-10 |
| [alibaba] | [aliyun/alibabacloud-landing-zone](https://github.com/aliyun/alibabacloud-landing-zone) | 2026-12-10 |
| [oci] | [oci-landing-zones](https://github.com/oci-landing-zones) | 2026-12-10 |

[caf-lz]: https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/
[caf-impl]: https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/implementation-options
[az-policy]: https://learn.microsoft.com/en-us/azure/governance/policy/overview
[az-agents]: https://learn.microsoft.com/en-us/azure/copilot/agents
[az-deploy]: https://learn.microsoft.com/en-us/azure/copilot/deployment-agent
[ct-what]: https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html
[ct-drift]: https://docs.aws.amazon.com/controltower/latest/userguide/drift.html
[aft]: https://docs.aws.amazon.com/controltower/latest/userguide/aft-overview.html
[scp]: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html
[aws-bedrock-lz]: https://aws.amazon.com/blogs/architecture/amazon-bedrock-baseline-architecture-in-an-aws-landing-zone/
[aws-agentcore]: https://aws.amazon.com/blogs/machine-learning/building-an-agentic-ai-platform-on-amazon-bedrock-agentcore/
[aws-multiacct]: https://aws.amazon.com/blogs/machine-learning/build-a-multi-account-ai-agent-with-agentcore-gateway-and-mcp/
[aws-iac-mcp]: https://github.com/awslabs/mcp/tree/main/src/aws-iac-mcp-server
[gc-lz]: https://docs.cloud.google.com/architecture/landing-zones
[gc-orgpol]: https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview
[gc-assist]: https://docs.cloud.google.com/gemini/docs/cloud-assist/overview
[gc-runtime]: https://docs.cloud.google.com/agent-builder/agent-engine/overview
[tf-intro]: https://developer.hashicorp.com/terraform/intro
[ansible-gloss]: https://docs.ansible.com/ansible/latest/reference_appendices/glossary.html
[es]: https://github.com/Azure/Enterprise-Scale
[alz-bicep]: https://github.com/Azure/ALZ-Bicep
[alz-acc]: https://github.com/Azure/alz-terraform-accelerator
[ailz]: https://github.com/Azure/AI-Landing-Zones
[aft-repo]: https://github.com/aws-ia/terraform-aws-control_tower_account_factory
[lza]: https://github.com/awslabs/landing-zone-accelerator-on-aws
[gc-ef]: https://github.com/terraform-google-modules/terraform-example-foundation
[fabric]: https://github.com/GoogleCloudPlatform/cloud-foundation-fabric
[tf-repo]: https://github.com/hashicorp/terraform
[tofu-repo]: https://github.com/opentofu/opentofu
[pulumi-repo]: https://github.com/pulumi/pulumi
[xp-repo]: https://github.com/crossplane/crossplane
[bicep-repo]: https://github.com/Azure/bicep
[cdk-repo]: https://github.com/aws/aws-cdk
[stackit]: https://github.com/stackitcloud/stackit-landing-zone
[alibaba]: https://github.com/aliyun/alibabacloud-landing-zone
[oci]: https://github.com/oci-landing-zones
