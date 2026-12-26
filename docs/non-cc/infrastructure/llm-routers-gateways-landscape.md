---
title: LLM Routers & Gateways Landscape
source: https://openrouter.ai/
purpose: Provider-agnostic model routers, hosted aggregators, self-hostable gateways, and model-fusion/ensemble routing tools — a reference catalog verified 2026-06-16.
created: 2026-06-16
updated: 2026-12-22
status: reference
---

**Details:** informational catalog

## What It Is

A survey of provider-agnostic LLM routers, API gateways, and model aggregators — tools that sit between an AI client and one or more inference backends to add routing, failover, cost control, and observability. Unlike Claude Code-specific proxies (see [CC-model-provider-configuration.md](../../cc-native/configuration/CC-model-provider-configuration.md)), the tools here are general-purpose: they serve any SDK, agent framework, or coding-agent harness that speaks OpenAI-compatible or Anthropic-compatible APIs. Several entries — OpenRouter and LiteLLM in particular — also appear in the CC-routing doc as Claude Code integration targets; those cross-references are noted inline. Entries are organized into three groups: open/self-hostable gateways, hosted aggregators, and model-fusion/ensemble routing.

---

## Open / Self-Hostable Gateways

| Tool | License | Pricing | Models / Providers | Differentiator |
|---|---|---|---|---|
| [LiteLLM](https://github.com/BerriAI/litellm) | MIT (enterprise dir: separate) | Free self-hosted; enterprise custom | 100+ providers incl. OpenAI, Anthropic, Gemini, Azure, Bedrock, Vertex, Cohere, vLLM, HuggingFace | Python SDK + proxy server; 63.9 k stars; v1.111.0 (2026-11-25) (checked 2026-11-26); cost tracking, load balancing, guardrails, Model Context Protocol (MCP) gateway support; [Customer Portal][litellm-portal] (announced 2026-11-13, not yet confirmed in a release): spend tracking and budgets per customer org, team and member, a budget webhook, usage APIs to show costs in your own product; OSS caps each level at 5, per-model key budgets need Enterprise; [agent evaluations][litellm-agent-eval] (blog 2026-11-16, preview): `litellm.agent_eval()` runs your own typed tasks against harness-and-model targets (tool loop, Claude Code, Codex) in fresh workspaces and reports pass rate, cost and duration; the page says published PyPI releases do not include it yet (on `main`, release version not stated), so it is not shipped as of 2026-11-18; also appears in CC-routing doc; [Lens][litellm-lens] (early access; repo [BerriAI/lens][lens-repo], MIT, with no `enterprise/` directory in the repo; 88 stars for the Lens repo; v0.5.0 on 2026-11-25; checked 2026-11-26): a self-hosted trace and investigation service (one container plus ClickHouse) that Claude Code and Codex plugins can send session traces to, and a [Lens CLI][litellm-lens-cli] in private preview (no public install yet) whose `lens run` runs one task set across harness × model configurations (Claude Code, Codex, OpenCode, Pi, Deep Agents and others) and reports pass rate, estimated cost, cost per pass and P50 latency. The launch post's run uses 24 synthetic legal-QA sample tasks: a demo, not a benchmark |
| [Portkey](https://portkey.ai/) | MIT (OSS gateway); managed: proprietary | Free self-hosted / managed from $49/month | 1,600+ LLMs across 200+ providers | TypeScript gateway (13.4 k stars, Portkey-AI/gateway, checked 2026-11-26); dedicated Claude Code Gateway product page; Anthropic/Bedrock/Vertex backends; RBAC, guardrails, semantic caching |
| [Bifrost](https://www.getmaxim.ai/bifrost/) | Apache 2.0 | Free self-hosted; enterprise hosted (no public price) | 23+ providers, 1,000+ models (OpenAI, Anthropic, Bedrock, Vertex, Azure, Cerebras, Mistral, Groq, Ollama) | Go implementation; claims 50× lower P99 latency vs LiteLLM; 10.0 k stars (checked 2026-11-26); core release version unverified (the repo's latest GitHub release tag is a Helm chart); adaptive load balancer, provider fallback, semantic caching, MCP gateway |
| [Helicone AI Gateway](https://www.helicone.ai/) | Apache-2.0 | Hobby free (10 k req/month); Pro $79/month; Team $799/month; Enterprise on-prem | 100+ models incl. OpenAI, Anthropic, Azure, Gemini, DeepSeek, Groq, OpenRouter | TypeScript (91.2%); 6.3 k stars (checked 2026-11-26); v2025.08.21-1; observability-first — request logging, cost tracking, agent tracing, prompt management; SOC-2/HIPAA on Team+ |
| [Arch Gateway (archgw)](https://github.com/katanemo/archgw) | Apache 2.0 | OSS free; free hosted tier (dev); production: self-hosted or contact Katanemo | OpenAI, Anthropic, Azure, DigitalOcean, Vercel AI Gateway, OpenRouter, Kimi Code, Astraflow | Rust 70%; 7.1 k stars (repo now `katanemo/plano`); v0.4.39 (2026-10-24); 4B-param orchestrator model for intent-based routing; zero-code OTel tracing with Agentic Signals; built on Envoy |
| [Apache APISIX AI Gateway](https://apisix.apache.org/ai-gateway/) | Apache 2.0 | Free open source (self-hosted) | OpenAI, Anthropic, DeepSeek, Mistral, Gemini (5+ named providers) | Lua (81.5%); 17.4 k stars; v3.21.0 (2026-11-19) (checked 2026-11-26); traditional API gateway + AI layer; multi-LLM load balancing with dynamic weights, token-level rate limiting, Retrieval-Augmented Generation (RAG) integration |
| [AISIX](https://api7.ai/ai-gateway) | Apache 2.0 | OSS free; managed cloud free to start (no credit card) | 100+ providers incl. OpenAI, Anthropic, Gemini, DeepSeek, Bedrock, Azure, Vertex, Mistral, Groq, Cohere, Qwen | Rust; 236 stars; v1.12.0 (2026-11-26) (checked 2026-11-26); from Apache APISIX team; sub-ms overhead; weighted load balancing, token-level rate limiting (RPM/RPD/TPM/TPD) with Redis sync, PII redaction, OTel/ClickHouse observability |
| [LLM Gateway (llmgateway.io)](https://llmgateway.io/) | AGPLv3 (core); enterprise dir: commercial | Freemium hosted (BYOK free); enterprise custom | 400+ models across 40+ providers (OpenAI, Anthropic, Google, Groq, Mistral) | TypeScript (95.1%); 1.76 k stars; v1.27.0 (2026-11-23) (checked 2026-11-26); real-time cost/latency analytics, LLM guardrails (prompt-injection, PII), model cost calculator |
| [RouteLLM](https://github.com/lm-sys/RouteLLM) | Apache 2.0 | Free OSS; users supply own API keys | Any LiteLLM-supported endpoint (OpenAI, Anthropic, Gemini, Bedrock, Together AI, Ollama) | Stale but widely adopted academic router from the lm-sys team (5.7 k stars); last push 2024-08-10, PyPI 0.2.0 2024-07-08 (`gh api` 2026-11-22) |
| [Kong AI Gateway](https://konghq.com/products/kong-ai-gateway) | Apache 2.0 (OSS core); enterprise: commercial | OSS free; enterprise: contact sales | OpenAI, Anthropic, Azure AI, GCP Gemini, Bedrock, Databricks, Mistral, HuggingFace (8+ named) | Lua (89.2%); 44.4 k stars (github.com/Kong/kong); v3.9.5 (2026-11-19) (checked 2026-11-26); AI features embedded in Kong Gateway; semantic caching/routing, PII sanitization, MCP traffic governance, Agent2Agent Protocol (A2A) observability |
| [free-claude-code][fcc] | AGPL-3.0-only per the LICENSE file (the GitHub API reports NOASSERTION) | Free, runs locally; the providers' own prices or free tiers apply | 61 providers per the README (free, paid, subscription and local), reached through four APIs: Anthropic Messages, OpenAI Chat Completions, OpenAI Responses and Gemini | A local proxy that points coding-agent harnesses at other models: the README lists 12, Claude Code, Codex, OpenCode and Cline among them. Model and provider fallback, an Admin UI and optional bearer-token auth for the proxy; subscription providers such as ChatGPT and GitHub Copilot connect through the user's own account. 80.0 k stars, v6.19.80 (2026-12-14) (checked 2026-12-15). The README says it is not affiliated with Anthropic, and Claude Code's [gateway page][cc-llm-gateway] says Anthropic doesn't support routing Claude Code to non-Claude models through any gateway, so pointing Claude Code at a non-Claude model through this proxy is a setup that page says Anthropic doesn't support |

free-claude-code is a harness-agnostic model-substitution proxy: one local endpoint between many
harnesses and many providers, offered on the strength of free tiers. Its 80 k stars in under a year
(created 2026-01-28) suggest demand for picking the harness and the model separately; that is one
project, not a measured trend. The README's "1.3B+ free tokens per month" is the project's own
figure, not checked here.

---

## Hosted Aggregators

| Tool | License | Pricing | Models / Providers | Differentiator |
|---|---|---|---|---|
| [OpenRouter](https://openrouter.ai/) | Proprietary platform; SDKs Apache-2.0/MIT | Pay-as-you-go credits; `:free` model variants (a 20+ free models count is unverified); no subscription | hundreds of models from many providers (Anthropic, OpenAI, Google, Meta, Amazon, and more); a 400+ models from 60+ providers count is unverified | a State of AI study over 100 trillion tokens (period not stated; a monthly rate is unverified); automatic provider failover; OpenAI-SDK-compatible; MCP server at openrouter.ai/docs/_mcp/server; CC integration via `ANTHROPIC_BASE_URL`; also appears in CC-routing doc |
| [Requesty](https://requesty.ai/) | Proprietary (SDKs: MIT/Apache-2.0) | Free (200 req/day free models); PAYG 5% markup; $10 free credits on signup; Enterprise custom | 400+ models across 30+ providers (Anthropic, OpenAI, Google, Mistral) | Hosted SaaS; automatic failover, prompt caching (up to 90% token cost reduction claimed), per-request cost/latency dashboards, RBAC; CC integration via `ANTHROPIC_BASE_URL=https://router.requesty.ai`; EU residency endpoint |
| [Martian](https://docs.withmartian.com/) | Proprietary (research tools ARES/K-Steering: MIT) | Free (2,500 req); usage-based ($20/5 k req); enterprise SLA/VPC | 200+ models (OpenAI, Anthropic, Google) | Hosted SaaS; per-request ML routing for cost-quality trade-off; Airlock compliance layer; CC integration via `ANTHROPIC_BASE_URL=https://api.withmartian.com/v1`; ~$1.3B valuation (Apr 2026) |
| [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) | Proprietary hosted | No token markup (pass-through); BYOK option; Vercel AI Gateway Credits | 200+ models (Anthropic, OpenAI, xAI, Google, DeepSeek, Alibaba, NVIDIA, and more) | Hosted SaaS; single API key for all providers; zero markup; automatic fallbacks/retries, load balancing, spend monitoring, web search capability; CC integration via `ANTHROPIC_BASE_URL=https://ai-gateway.vercel.sh` |
| [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) | Proprietary hosted | Available on all Cloudflare plans; unified billing option | 24 providers: Bedrock, Anthropic, Azure OpenAI, Cerebras, Cohere, DeepSeek, Google AI Studio, Vertex, Groq, Mistral, OpenAI, OpenRouter, Perplexity, Workers AI, and others | Hosted SaaS; adds observability, semantic/response caching, rate limiting, sequential model fallback (Universal endpoint); changelog updated 2026-06-12; no CC-specific integration documented |
| [Portkey](https://portkey.ai/) | MIT (OSS); managed: proprietary | Managed from $49/month (see OSS row above for self-hosted) | (same as OSS row) | Also offered as managed SaaS; its docs cover Claude Code, with Portkey as the LLM gateway between Claude Code and the provider (read 2026-12-26); Palo Alto Networks acquisition mentioned on homepage (unverified via press release) |
| [Z.AI](https://docs.z.ai/scenario-example/develop-tools/claude) | MIT (SDK + GLM model weights); platform: not disclosed | Pay-per-token: GLM-5.1 $1.00–$1.40/M input, $3.20–$4.40/M output; free tiers for GLM-4.7-Flash and GLM-4.5-Flash; Coding Plans: Lite $30/quarter, Pro $90/quarter, Max $240/quarter | GLM model family: 15+ models across text, vision, image, video, audio (GLM-5.1, GLM-5, GLM-4.7, GLM-4.5, CogView-4, CogVideoX-3, GLM-ASR-2512) | Zhipu AI's international platform; Anthropic-compatible endpoint at `api.z.ai/api/anthropic`; CC model slots: the [devpack page](https://docs.z.ai/devpack/tool/claude) defaults Opus/Sonnet/Haiku to GLM-5.3-Flash (its manual example uses glm-5.4 for Opus/Sonnet and glm-5.3-flash for Haiku); sponsors musistudio/claude-code-router (38.4 k stars, checked 2026-11-26) |
| [Eden AI](https://www.edenai.co/) | Proprietary SaaS; peripheral repos: MIT | 5.5% fee on provider cost (self-serve); Advanced: custom/volume | 500+ models from 50+ providers: LLM, OCR, vision, audio, translation, moderation | Hosted SaaS; unified billing across all providers; EU-region endpoint; edenai-skill (MIT, github.com/edenai/edenai-skill) integrates as a CC tool-belt skill giving CC access to 500+ models |
| [Mammouth](https://mammouth.ai/) | Proprietary (closed SaaS) | Starter €12/month; Standard €24/month; Expert €72/month (incl. $2–$10 API credits); PAYG also available | 20+ models: Claude, GPT, Gemini, Mistral, Llama, Grok, DeepSeek, Kimi, Perplexity; image/video generators | OpenAI-compatible API at `api.mammouth.ai/v1/chat/completions`; subscription model aimed at end-users wanting a single plan for multiple frontier LLMs; no CC-specific integration |
| [TrueFoundry AI Gateway](https://www.truefoundry.com/ai-gateway) | Proprietary (SaaS) | Free Developer (50 k req/month, 3 users); Pro $499/month; Pro Plus $2,999/month; Enterprise custom | 1,600+ models: OpenAI, Anthropic Claude, Google Gemini, Groq, Mistral, 250+ additional LLMs, self-hosted open models | sub-3ms internal latency; latency-based/weighted load balancing, model fallback, RBAC, token budgeting; claims 30% cost reduction; no CC or MCP integration mentioned |
| [AIMLAPI](https://aimlapi.com/) | Proprietary (no OSS repo found) | Pay-as-you-go per token/image/video-second/audio-minute; ≥1 free model (NVIDIA Nemotron 3 Nano Omni) | 500+ models from 15+ providers: OpenAI, Anthropic, Google, xAI, Alibaba, NVIDIA, DeepSeek, Meta, ByteDance | OpenAI-compatible REST API; covers chat, image, video, audio, embeddings; no automatic routing/fallback — users select models explicitly; no CC integration found |
| [ZenMux](https://zenmux.ai/) | Proprietary (closed SaaS, Cloudflare infra) | Credit-based top-up (PAYG); free tier on Product Hunt launch | 200+ models across 12+ providers: OpenAI, Anthropic, Google, DeepSeek, xAI, Meta, Moonshot, Minimax, Qwen, Baidu, Volcengine, Kuaishou | "LLM Insurance" — passive/active compensation for latency or quality failures; smart routing; exposes OpenAI-, Anthropic-, and Vertex AI-compatible endpoints; explicitly markets against OpenRouter |
| [Inworld Router](https://inworld.ai/router) | Proprietary (closed SaaS) | Free during Research Preview; zero markup on provider rates; first-party open models up to 50% below third-party rates | 116 models listed on models page (marketing: 220+); OpenAI, Anthropic, Google, xAI, Mistral, DeepSeek, Meta, Alibaba, MiniMax, Kimi, NVIDIA, Nous Research | CEL-expression conditional routing on user metadata; A/B testing; automatic multi-provider failover; TTS in single API call; voice pipeline routing on acoustic signals; <5 ms overhead; Anthropic SDK drop-in via `base_url=https://api.inworld.ai/v1` |
| [Not Diamond](https://www.notdiamond.ai/) | Apache-2.0 (Python SDK); hosted platform: proprietary | Free early-access (apply); Enterprise: contact sales; small fixed fee per million tokens | 13 providers: OpenAI, Anthropic, Google, Mistral, xAI, Replicate, TogetherAI, Perplexity, Cohere, Minimax, DeepSeek, Qwen, Inception | Per-request ML model prediction (not static rules); privacy-preserving routing; SOC-2 + ISO 27001; custom router training from usage data; OpenRouter integration via `/models` API filter; Python SDK v1.7.0 (2026-05-22) |
| [Zuplo AI Gateway](https://zuplo.com/ai-gateway) | Proprietary (hosted SaaS) | Free (1,000 req/month, ≤3 users); Enterprise from $1,000/month annual | Anthropic, OpenAI, Google Gemini, Mistral (4 confirmed providers) | Explicit CC integration docs at zuplo.com/docs/ai-gateway/integrations/claude-code; semantic caching, prompt-injection protection, PII/secret masking, hierarchical dollar budgets per team/org/app; Galileo/Comet Opik observability |
| [Monid](https://monid.ai/) | Connector layer MIT (`monid-ai/monid` LICENSE); hosted platform: licence not stated | Pay per call from one balance; "No subscription, no seat and no monthly minimum"; USD 1 free credit for new accounts (site, read 2026-12-08) | Tools rather than models: the site says 4,400+ tools from 112+ providers, the repo README 2,000+ tools across 72+ providers (both read 2026-12-08) | "OpenRouter for agent tools" (repo description): one key for third-party tool APIs such as search and scraping, enrichment and media generation. Connectors are declarative definitions that run locally with your own key, in CI against recorded fixtures, or hosted with credentials injected in the transport (README). 6.6 k stars, 14 contributors, created 2026-08-26 (`gh api` 2026-12-08); the site and README name no users |

---

## Model-Fusion / Ensemble Routing

| Tool | License | Pricing | Models / Providers | Differentiator |
|---|---|---|---|---|
| [OpenRouter Fusion](https://openrouter.ai/blog/announcements/fusion-beats-frontier/) | Proprietary (OpenRouter hosted feature) | Billing not stated on the cited blog (billing as the sum of panel completions is unverified); presets not defined there; custom panels supported | Any models on OpenRouter; benchmark panels include Claude Opus 4.8, Fable 5, GPT-5.5, Gemini 3 Flash, Gemini 3.1 Pro, Kimi K2.6, DeepSeek V4 Pro | Dispatches prompt to parallel panel of models + judge synthesizer; single synthesized response; benchmark on DRACO deep-research tasks shows fused panels outperform single frontier models; accessed via `openrouter/fusion` slug or `{"plugins":[{"id":"fusion"}]}` |

### Delegent — frontier model delegates to a small model (added 2026-12-04)

[Delegent][delegent] (arXiv 2611.33098, Gu and Lin, v1 2026-11-24; [castorini/delegent][delegent-repo], Apache-2.0, 11 stars, last push 2026-11-25, `gh api` read 2026-12-04) is not a router in the cascade sense. A frontier model keeps the task and hands bounded subtasks (code investigation, test runs, corpus search) to small-model subagents; no model is trained and either side can be swapped. Coding reuses Claude Code's agent loop and subagents unchanged and adds role-based routing, cache-aware serving and a steering instruction.

- **Self-reported results** (HTML version, read 2026-12-04): with GPT-6.1-Sol as the frontier model and Qwen3.8-27B-FP8 as the small model, frontier cost per task falls to 44% on SWE-bench Verified (50 tasks, 46 solved either way), 37% on SWE-bench Pro (75 tasks, 63 either way) and 33% on DeepSWE (50 tasks, 29 either way). Across 694 search questions it falls to 41% with 663 correct either way. A 2B model (MiniCPM5-2B) gave 34% on DeepSWE. The paper claims no loss in task performance, not a gain.
- **Limitations stated by the authors** (read 2026-12-04): coding depends on Claude Code, which a frontier model may be tuned for; the small model is not free (3 to 10 cents per coding task at one API's price, 38% to 57% of the frontier-only cost in total; no API serves the 2B model); only coding and search were studied, the main runs use one frontier model, and Claude Opus 5.5 was tried on DeepSWE only; delegation is about twice as slow at the median on short coding tasks, measured on shared GPUs; run-to-run non-determinism means improved performance is not guaranteed.
- **Reading**: the headline is frontier spend only (the metered resource); the total including the small model is higher. Sample sizes are small and results come from the authors' own harness.

---

## vLLM Semantic Router

[vLLM Semantic Router][vllm-sr] (`vllm-project/semantic-router`) calls itself an open, programmable decision layer for models and
compute. Apache-2.0, 6,609 stars; latest release `v0.5.0` ships container images, a Helm chart and the `vllm-sr` Python package,
plus bundled "virtual models" defined by versioned recipe files that you bind to your own models in a dashboard (`gh api`, release
notes, read 2026-12-03). Evidence level: documented in the README and release notes; no routing-quality benchmark was read. It is a
different project from [`aurelio-labs/semantic-router`](../../cc-community/CC-community-tooling-landscape.md), which that page
lists separately, and the "Hermes" name its README gives v0.4 is unrelated to Nous Research's Hermes Agent.

## Self-hosted inference: published cost cases

Four companies have published what running models on their own GPUs, or routing them more carefully,
did to their bill. All four are self-reports with different baselines, so the figures can't be
compared with each other or turned into a price for any other deployment (read 2026-12-05).

| Company | Setup | What they report | Baseline and caveats |
|---|---|---|---|
| Revolut ([talk][cost-revolut], AI Engineer NYC, 2026-10-13) | GLM 5.3 served on 56 B200 GPUs to about 2,000 engineers as their coding model | A blended cost near $0.30 per million tokens; about a tenth of the earlier Anthropic and OpenAI invoice | The talk page itself says the cost figures describe Revolut's own deployment and utilisation, "not a portable price for any self-hosted model"; the tenth compares invoices, not cost per task, and the page says the trends do not isolate the model's effect from other changes (read 2026-12-22) |
| Parity ([blog][cost-parity], 2026-09-23) | Trial of DeepSeek V4 Flash on rented GPUs, vLLM serving the model and LiteLLM in front of the developer tools | More than 144,000 requests and almost 12.9 billion tokens from 25 engineers between 16 August and 12 September; about $0.10 per million tokens over the first three days | GPU compute only, with no comparison to hosted-API prices; the GPUs sat idle about 55% of the time |
| Atlassian ([blog][cost-atlassian], 2025-07-22) | Its own self-hosted inference service, the Atlassian Inference Engine | More than 60% lower cost for LLM workloads, more than 80% for non-LLM workloads | Compared with hosting the same workloads at a third party; published 2025, measurement period not stated |
| Prosus ([article][cost-prosus], 2026-08-26) | Model routing, smaller requests, distilled specialist models and GPU load balancing | Token use grew 52x in a year, to 8.2 trillion tokens a month, while AI costs fell 90% | Prosus attributes about half the saving to routing, about a fifth each to smaller requests and distilled specialists, and about a tenth to GPU utilisation, so it is mostly a routing case rather than a self-hosting one; the article names neither the year of the 52x growth nor the baseline and period of the 90% (read 2026-12-22) |

### Sizing hardware before self-hosting: llmfit

Before a self-hosted model can sit behind one of the gateways above, someone has to pick a model
that fits the hardware. [llmfit][llmfit] (MIT, 40.7 k stars, v1.1.26 on 2026-12-14, checked
2026-12-15) does that from the command line. It reads the CPU, RAM, GPUs and VRAM, then estimates
memory and tokens per second for each model from its parameter count, context length and
quantization (GGUF, AWQ, GPTQ, EXL2), and ranks the models on quality, speed, fit and context. It
runs as a TUI, a CLI with JSON output, an HTTP API or a web dashboard. `llmfit bench` measures real tokens per
second against a running provider such as Ollama. Cluster mode reads a Kubernetes cluster, a Ray
dashboard or a `cluster.toml` and plans replicas before vLLM starts; the README says it never
launches or schedules anything. Its speed and memory figures are estimates until `bench` measures
them on the user's own hardware.

## When to Use What

**Need maximum model breadth with a single API key?** OpenRouter (hundreds of models, CC-native via `ANTHROPIC_BASE_URL`) or LiteLLM (100+ providers, self-hosted, MIT). **Need Claude Code integration out of the box?** Requesty, Martian, Portkey, Vercel AI Gateway, and Zuplo all document explicit CC `ANTHROPIC_BASE_URL` patterns. **Prioritizing performance and low overhead?** Bifrost (Go, Apache 2.0, claims 50× faster P99 than LiteLLM), AISIX (Rust, sub-ms overhead), or Arch Gateway (Rust/Envoy, intent-based routing). **Need observability and cost attribution?** Helicone (Apache 2.0, OSS, strong tracing), Kong AI Gateway (44.4 k stars, MCP + A2A governance), or Requesty for per-developer spend dashboards. **Running fully local / air-gapped?** LiteLLM, Apache APISIX, or RouteLLM. **Want ensemble/fusion quality beyond any single model?** OpenRouter Fusion dispatches to a judge-synthesized panel at the cost of all constituent completions. **Which coding harness accepts a custom base URL?** See [Model access and billing](../coding-agents/coding-agents-comparison-landscape.md#model-access-and-billing), which compares 15 harnesses from their own docs. **Fronting many MCP servers?** See [MCP gateways](#mcp-gateways).

---

## MCP gateways

An MCP gateway fronts many Model Context Protocol (MCP) servers behind one endpoint, so a client connects once and the gateway handles the rest. Documented functions across the entries below: aggregating several servers' tools into one namespace, authenticating clients and brokering upstream credentials, allow/deny filtering of which tools a client sees, and logging or tracing of tool calls. The LLM gateways above sit between a client and model providers and route prompts; an MCP gateway sits between an agent and its tools and governs tool calls. Several LLM gateways above (LiteLLM, Kong, Bifrost) add MCP features, and the purpose-built ones below can sit alongside them. Design critique: see the fan-out caveat in [agent identity and auth](../../sdlc-lcm/agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable); agentgateway also appears in the [Goose analysis](../agents/goose-analysis.md).

**When to use:** reach for one when several agents or users share many MCP servers and you need central credentials, tool-level access control or call logs; for one client with one or two servers, skip it.

| Gateway | Licence | Maturity (read 2026-12-02) | What it does |
|---|---|---|---|
| [agentgateway][agw] | Apache-2.0 | 7.0 k stars; v1.8.1 (2026-12-01, still the latest release on 2026-12-22); Linux Foundation project (repo README; stars and release read 2026-12-22) | Agent proxy for MCP, A2A and LLM traffic; documents multiplexing several MCP servers on one endpoint, OAuth/JWT authentication, CEL-based tool authorization, and metrics, logs and traces of tool calls ([docs][agw-docs]). **Keyless LLM access (practitioner write-up):** a [personal-blog post][agw-keyless] by howardjohn (2026-12-02; the author's own blog, not agentgateway documentation) walks from client-key passthrough through gateway-issued virtual keys and JWT identity to dropping provider keys via cloud workload identity (Vertex, Azure, Bedrock, and token exchange for Anthropic and OpenAI), and notes that the last step relies on an Enterprise Agentgateway feature. Upstream docs [document][agw-llm-providers] per-model `auth.aws` (SigV4), `auth.gcp` (Application Default Credentials), `auth.azure` (Entra ID) and `auth.passthrough`; virtual keys, client JWT validation and the Anthropic/OpenAI federation path were not found on that page (read 2026-12-04, other pages not read), so treat those parts as the author's description. **Credential injection on egress (vendor blog):** the agentgateway [blog post][agw-cb4a] (dated 2026-07-27 in its URL) describes the pattern in which the agent calls with no credential and the gateway attaches the real one on the way out, after the individual Internet-Draft [draft-hartman-credential-broker-4-agents-00][cb4a-draft] (not a standard; datatracker lists it as expired, with revision 00 dated 2026-03-29 as the only one, read 2026-12-22). The post says open-source agentgateway supports token exchange (`backendAuth.oauthTokenExchange`: RFC 8693, RFC 7523 and Entra on-behalf-of), while the full pattern, including the consent flow for upstreams such as GitHub or Slack that cannot be reached by exchange, is described as Solo Enterprise for agentgateway; the post does not label each feature's edition, so that split is a reading of the text. It warns that the gateway's token store holds every user's upstream credentials and becomes "a high-value target", that the default SQLite store loses data when the controller restarts, and that its own mitigation is still partial (read 2026-12-22) |
| [IBM ContextForge][cf] | Apache-2.0 | 4.9 k stars; v1.1.2 (2026-11-25) | Registry and proxy federating MCP, A2A and REST/gRPC services; bundles tools into virtual servers; built-in auth, rate limiting and an observability stack (README) |
| [Agent Router (formerly Envoy AI Gateway)][ar] | Apache-2.0 | 2.5 k stars; v1.3.0 (2026-11-18); Agentic AI Foundation project (README) | Envoy-based; the MCP gateway page documents aggregating servers with backend-prefixed tool names, OAuth and JWT-scope policies, upstream key injection and `toolSelector` include filters ([docs][ar-docs]) |
| [Stacklok ToolHive][th] | Apache-2.0 | 2.4 k stars; v0.72.0 (2026-12-01) | Platform to run and manage MCP servers; its gateway component federates servers into a virtual MCP, applies authn/authz policy, filters tools and descriptions, and offers audit logging (README) |
| [Obot][obot] | MIT | 1.2 k stars; v0.28.2 (2026-11-19) | Governance platform whose MCP gateway exposes virtual MCP servers, restricts server and tool access by user or group, manages credentials and can inspect or reject requests via filters (README) |
| [Docker MCP Gateway][dmg] | MIT | 1.7 k stars; v0.44.3 (2026-10-26), every GitHub release so far marked pre-release; last commit 2026-11-19 | Docker CLI plugin that runs catalogued MCP servers in isolated containers behind one gateway, with secrets handling, OAuth flows, profiles and call tracing (README); aimed at local developer use |
| [Kong AI Gateway MCP features][kong-mcp] | Apache-2.0 (Kong core, 44.4 k stars); MCP plugins: licence not checked | Version-gated (audit log "v3.12+"); MCP Registry labelled tech preview (docs) | AI MCP Proxy plugin aggregates APIs into MCP endpoints; an AI MCP OAuth2 plugin; MCP traffic audit log (docs) |

**Stale but widely adopted:** [MetaMCP](https://github.com/metatool-ai/metamcp), an MIT-licensed MCP aggregator and gateway packaged for Docker, has 2,760 stars but the repo is archived (read-only); the last commit was 2026-11-12 and the latest release is v2.4.22 (2025-12-19) (`gh api` read 2026-12-08).

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| Lightport | Criterion 3: 25 stars, no GitHub releases; the only named user is its own maker Glama (README) (`gh api` 2026-11-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://github.com/glama-ai/lightport> |
| RelayPlane | Criterion 3: 211 stars (`RelayPlane/proxy`); names no customers; its savings figures are notional list-price examples, not measured results (product page, 2026-11-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://relayplane.com/> |
| ClawRouters | Criterion 3: no repo, no named customers; "5,000+ integrations", 70-90% savings and SOC 2 claims are unsourced on its own page (2026-11-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://www.clawrouters.com/> |
| ShareAI | Criterion 3: no repo; its only adoption evidence is an unattributed "Companies using ShareAI" logo list of small startups, with no case studies, usage figures or measured benefit (product page, 2026-11-22). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://shareai.now/> |
| Microsoft MCP Gateway | Criterion 3: 936 stars (`microsoft/mcp-gateway`, `gh api` 2026-12-08); no named independent users found in its README. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-02 | <https://github.com/microsoft/mcp-gateway> |
| Pandora's AI Model Routing Box | Criterion 1: paper only: no code link on the arXiv abstract page (v2, 2026-08-21), the HTML version (partly read), a GitHub search or a Hugging Face papers page (none exists), read 2026-12-05. Reassess: a code release | 2026-11-22 | <https://arxiv.org/abs/2608.20316> |

## Sources

Facts compiled from each tool's first-party page (1p-verified 2026-06-16). No third-party claims were introduced; omissions reflect data not present in first-party content at access date.

| Source | Content |
|---|---|
| [openrouter.ai](https://openrouter.ai/) | OpenRouter platform, model/provider counts |
| [Delegent (arXiv 2611.33098)][delegent] · [repo][delegent-repo] | Abstract page, HTML results and Limitations, repo license and stars via `gh api` (2026-12-04) |
| [openrouter.ai/blog/announcements/fusion-beats-frontier/](https://openrouter.ai/blog/announcements/fusion-beats-frontier/) | OpenRouter Fusion benchmark and panel models |
| [github.com/BerriAI/litellm](https://github.com/BerriAI/litellm) | LiteLLM release, license, star count |
| [LiteLLM Agent evaluations blog][litellm-agent-eval] | `litellm.agent_eval` API shape and its preview status (2026-11-16) |
| [LiteLLM Lens docs][litellm-lens] · [Lens CLI docs][litellm-lens-cli] · [Lens CLI blog][litellm-lens-blog] · [BerriAI/lens][lens-repo] | Lens status (early access), data paths, CLI scope (private preview) and metrics; repo licence and release from `gh api` (2026-11-23) |
| [LiteLLM Customer Portal blog][litellm-portal] | Customer Portal announcement (2026-11-13), OSS vs Enterprise limits |
| [Portkey Claude Code docs](https://docs.portkey.ai/docs/integrations/libraries/claude-code) | Portkey as the gateway for Claude Code (replaces the former product page, 404 on 2026-12-26) |
| [docs.requesty.ai/integrations/claude-code](https://docs.requesty.ai/integrations/claude-code) | Requesty CC integration |
| [docs.withmartian.com/integrations/claude-code](https://docs.withmartian.com/integrations/claude-code) | Martian CC integration, pricing |
| [vercel.com/docs/ai-gateway](https://vercel.com/docs/ai-gateway) | Vercel AI Gateway docs |
| [developers.cloudflare.com/ai-gateway/](https://developers.cloudflare.com/ai-gateway/) | Cloudflare AI Gateway docs |
| [helicone.ai](https://www.helicone.ai/) | Helicone pricing, GitHub stats |
| [notdiamond.ai](https://www.notdiamond.ai/) | Not Diamond routing, pricing |
| [docs.z.ai/scenario-example/develop-tools/claude](https://docs.z.ai/scenario-example/develop-tools/claude) | Z.AI CC integration, model/pricing |
| [edenai.co](https://www.edenai.co/) | Eden AI pricing, model breadth |
| [mammouth.ai](https://mammouth.ai/) | Mammouth subscription plans |
| [konghq.com/products/kong-ai-gateway](https://konghq.com/products/kong-ai-gateway) | Kong AI Gateway features |
| [truefoundry.com/ai-gateway](https://www.truefoundry.com/ai-gateway) | TrueFoundry pricing, features |
| [github.com/katanemo/archgw](https://github.com/katanemo/archgw) | Arch Gateway license, stars, features |
| [aimlapi.com](https://aimlapi.com/) | AIMLAPI model breadth, pricing |
| [getmaxim.ai/bifrost/](https://www.getmaxim.ai/bifrost/) | Bifrost (catB) features |
| [apisix.apache.org/ai-gateway/](https://apisix.apache.org/ai-gateway/) | Apache APISIX AI Gateway |
| [api7.ai/ai-gateway](https://api7.ai/ai-gateway) | AISIX features, release |
| [llmgateway.io](https://llmgateway.io/) | LLM Gateway features, release |
| [zenmux.ai](https://zenmux.ai/) | ZenMux LLM Insurance, model count |
| [inworld.ai/router](https://inworld.ai/router) | Inworld Router CEL routing |
| [zuplo.com/ai-gateway](https://zuplo.com/ai-gateway) | Zuplo pricing, CC integration docs |
| [github.com/lm-sys/RouteLLM](https://github.com/lm-sys/RouteLLM) | RouteLLM paper/OSS router |
| [agentgateway keyless post][agw-keyless] · [agentgateway LLM providers docs][agw-llm-providers] | Practitioner write-up on keyless access; documented provider auth blocks (read 2026-12-04) |
| [agentgateway repo][agw] · [MCP docs][agw-docs] | Licence, stars, release, Linux Foundation line; MCP feature headings (2026-12-02; stars and release re-read 2026-12-22) |
| [agentgateway CB4A post][agw-cb4a] · [CB4A draft][cb4a-draft] | Credential injection on egress, open-source versus enterprise split, token-store warning; draft revision and status (read 2026-12-22) |
| [IBM/mcp-context-forge][cf] · [ToolHive][th] · [Obot][obot] · [Docker MCP Gateway][dmg] | Licence (LICENSE file), stars, releases, README feature lists (2026-12-02) |
| [Agent Router repo][ar] · [MCP Gateway docs][ar-docs] | Rename from Envoy AI Gateway, foundation line, MCP feature list (2026-12-02) |
| [Kong MCP docs][kong-mcp] | AI MCP Proxy, OAuth2 plugin, audit log, registry stage label (2026-12-02) |
| [metatool-ai/metamcp](https://github.com/metatool-ai/metamcp) · [microsoft/mcp-gateway](https://github.com/microsoft/mcp-gateway) | Pruned entries: stars, archived flag (2026-12-08); MetaMCP is the stale line in [MCP gateways](#mcp-gateways) |
| [vllm-project/semantic-router][vllm-sr] | Description, license, stars, v0.5.0 release contents, read 2026-12-03 |
| [Revolut talk][cost-revolut] · [Parity][cost-parity] · [Atlassian][cost-atlassian] · [Prosus][cost-prosus] | Self-hosted inference and routing cost cases: setup, reported figures, baselines, read 2026-12-05 |
| [Alishahryar1/free-claude-code][fcc] · [Claude Code: Other LLM gateways][cc-llm-gateway] | LICENSE file, stars, release, README harness, API and provider counts, non-affiliation line; Anthropic's statement on non-Claude models (read 2026-12-15) |
| [AlexsJones/llmfit][llmfit] | LICENSE file, stars, release, README hardware detection, estimates, `bench` and cluster mode (read 2026-12-15) |

Cross-ref: [CC-model-provider-configuration.md](../../cc-native/configuration/CC-model-provider-configuration.md) — OpenRouter and LiteLLM appear there as Claude Code integration targets, and the hosted CC-integrated gateways here (Portkey, Martian, Vercel AI Gateway, Zuplo) are back-ported there with their Claude Code `ANTHROPIC_BASE_URL` config. This landscape stays the authoritative catalog (license/pricing/breadth); the CC doc holds only the CC-specific setup.

[litellm-portal]: https://docs.litellm.ai/blog/customer-portal
[litellm-agent-eval]: https://docs.litellm.ai/blog/agent-evaluations
[litellm-lens]: https://docs.litellm.ai/docs/proxy/lens
[litellm-lens-cli]: https://docs.litellm.ai/docs/proxy/lens/cli
[litellm-lens-blog]: https://docs.litellm.ai/blog/lens-cli
[lens-repo]: https://github.com/BerriAI/lens
[agw]: https://github.com/agentgateway/agentgateway
[agw-docs]: https://agentgateway.dev/docs/standalone/latest/mcp/
[agw-keyless]: https://blog.howardjohn.info/posts/keyless-llm-gateway/
[agw-cb4a]: https://agentgateway.dev/blog/2026-07-27-credential-injection-ai-agent-egress-cb4a/
[cb4a-draft]: https://datatracker.ietf.org/doc/draft-hartman-credential-broker-4-agents/
[agw-llm-providers]: https://agentgateway.dev/docs/standalone/latest/llm/providers/
[cf]: https://github.com/IBM/mcp-context-forge
[ar]: https://github.com/theagentrouter/agent-router
[ar-docs]: https://theagentrouter.ai/docs/capabilities/mcp/
[th]: https://github.com/stacklok/toolhive
[obot]: https://github.com/obot-platform/obot
[dmg]: https://github.com/docker/mcp-gateway
[kong-mcp]: https://developer.konghq.com/mcp/
[vllm-sr]: https://github.com/vllm-project/semantic-router
[delegent]: https://arxiv.org/abs/2611.33098
[delegent-repo]: https://github.com/castorini/delegent
[cost-revolut]: https://ai.engineer/nyc/2026/talks/revolut
[cost-parity]: https://www.parity.io/blog/self-hosted-ai-software-engineering
[cost-atlassian]: https://www.atlassian.com/blog/atlassian-engineering/inference-engine
[cost-prosus]: https://www.prosus.com/news-insights/2026/how-we-cut-our-ai-costs-by-90-while-growing-exponentially
[fcc]: https://github.com/Alishahryar1/free-claude-code
[cc-llm-gateway]: https://code.claude.com/docs/en/llm-gateway
[llmfit]: https://github.com/AlexsJones/llmfit
