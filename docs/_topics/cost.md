# Topic Hub: Cost

Token usage and spend: what drives them in Claude Code and agent sessions, the settings and habits
that lower them, and the tools that measure them. Pointers only; see [the hub index](README.md).

## What drives the bill

| Doc / section | What it covers | Bucket |
|---|---|---|
| [coding-agents-comparison-landscape.md § Model access and billing](../non-cc/coding-agents/coding-agents-comparison-landscape.md#model-access-and-billing) | BYOK, custom base URL, vendor pricing model and documented cost controls across 15 coding agents (vendor docs, 2026-11-22) | non-cc |
| [coding-agents-comparison-landscape.md § Using subscriptions in other harnesses](../non-cc/coding-agents/coding-agents-comparison-landscape.md#using-subscriptions-in-other-harnesses) | Which harnesses accept a consumer subscription, what each vendor's terms say about third-party use, limits and data handling | non-cc |
| [CC-prompt-caching-behavior.md § Why Hit Rates Are So High in CC](../cc-native/context-memory/CC-prompt-caching-behavior.md#why-hit-rates-are-so-high-in-cc) | Each request re-sends the whole prefix; cache reads dominate input | cc-native |
| [CC-prompt-caching-behavior.md § One week of sessions on one machine](../cc-native/context-memory/CC-prompt-caching-behavior.md#one-week-of-sessions-on-one-machine-2026-11-07-to-2026-11-14) | Measured share of cache reads, writes and idle rewrites over seven days | cc-native |
| [CC-prompt-caching-behavior.md § Actions That Invalidate vs. Keep the Cache](../cc-native/context-memory/CC-prompt-caching-behavior.md#actions-that-invalidate-vs-keep-the-cache) | Mid-session changes that force a full cache rewrite | cc-native |
| [CC-models-reference.md § Model Pricing (current lineup)](../cc-native/configuration/CC-models-reference.md#model-pricing-current-lineup) | Per-model input, output and cache prices | cc-native |
| [CC-extended-context-analysis.md § Pricing Model](../cc-native/context-memory/CC-extended-context-analysis.md#pricing-model) | How the 1M-token window is billed | cc-native |
| [CC-session-cost-analysis.md § Shared plan usage across Claude products](../cc-native/sessions/CC-session-cost-analysis.md#shared-plan-usage-across-claude-products) | Plan usage limits shared across Claude surfaces | cc-native |
| [software-factory-landscape.md § Economics, failure and verification evidence](../sdlc-lcm/software-factory-landscape.md#economics-failure-and-verification-evidence) | Factory-scale economics: Uber's cost per session and spend trend (vendor claims) beside the measured cost of agent PRs after merge | sdlc-lcm |
| [CC-web-auth-setup-analysis.md § What a Scripted Run Bills](../cc-native/ci-remote/CC-web-auth-setup-analysis.md#what-a-scripted-run-bills) | Which pool `claude -p`, the Agent SDK, cloud sessions and scheduled tasks draw on; monthly API credits on Max, Ultra and Team | cc-native |

## Levers

| Doc / section | Lever | Bucket |
|---|---|---|
| [CC-prompt-caching-behavior.md § TTL varies by request bucket and billing method](../cc-native/context-memory/CC-prompt-caching-behavior.md#ttl-varies-by-request-bucket-and-billing-method) | Cache TTL per request bucket, and how to choose it | cc-native |
| [CC-prompt-caching-behavior.md § Idle compaction (before the cache expires)](../cc-native/context-memory/CC-prompt-caching-behavior.md#idle-compaction-before-the-cache-expires) | Compacting an idle session before its cache expires | cc-native |
| [CC-prompt-caching-behavior.md § Cost levers and their evidence](../cc-native/context-memory/CC-prompt-caching-behavior.md#cost-levers-and-their-evidence) | Smaller context, a stable prompt start and no idle past the cache lifetime, each backed by papers, vendor docs or own measurements | cc-native |
| [CC-prompt-caching-behavior.md § Stopped host options](../cc-native/context-memory/CC-prompt-caching-behavior.md#stopped-host-options) | When the container, VM or function running Claude Code stops: compact before stop, a longer host idle limit, or one cold rewrite | cc-native |
| [CC-prompt-caching-behavior.md § Predicting a hit or a miss](../cc-native/context-memory/CC-prompt-caching-behavior.md#predicting-a-hit-or-a-miss) | Hit or miss is predictable from prefix bytes, model, workspace and elapsed time; contents are not | cc-native |
| [CC-env-vars-reference.md § Context & Token Control](../cc-native/configuration/CC-env-vars-reference.md#context--token-control) | Auto-compact threshold and window, compaction switches, Bash/MCP output caps, output and thinking budgets, MCP tool search | cc-native |
| [CC-extended-context-analysis.md § Setting the auto-compact window (`/autocompact`)](../cc-native/context-memory/CC-extended-context-analysis.md#setting-the-auto-compact-window-autocompact) | `/autocompact`, `--autocompact`, `autoCompactWindow` and the env var: precedence, per-model and subagent windows | cc-native |
| [CC-env-vars-reference.md § Prompt Caching](../cc-native/configuration/CC-env-vars-reference.md#prompt-caching) | Cache TTL and disable variables | cc-native |
| [CC-env-vars-reference.md § Model & Agent Selection](../cc-native/configuration/CC-env-vars-reference.md#model--agent-selection) | Cheaper model for subagents; effort level | cc-native |
| [CC-model-provider-configuration.md § Effort Levels](../cc-native/configuration/CC-model-provider-configuration.md#effort-levels) | Effort levels and default effort per model; resolution order and persistence | cc-native |
| [CC-model-provider-configuration.md § EU-hosted OpenAI-compatible inference providers](../cc-native/configuration/CC-model-provider-configuration.md#eu-hosted-openai-compatible-inference-providers) | List prices per 1M tokens at OVHcloud, Scaleway, IONOS, STACKIT, Hetzner and Infomaniak, free tiers, data-location claims, Terraform providers and landing-zone repos (read 2026-12-10) | cc-native |
| [CC-model-provider-configuration.md § Regional clouds outside the EU](../cc-native/configuration/CC-model-provider-configuration.md#regional-clouds-outside-the-eu) | Magalu Cloud AI Hub (Brazil), Alibaba Cloud Model Studio, Naver CLOVA Studio: what the first-party pages state; prices not public | cc-native |
| [CC-session-cost-analysis.md § Documented cost levers](../cc-native/sessions/CC-session-cost-analysis.md#documented-cost-levers) | The docs' own levers: `/usage`, `/context`, `/clear` between tasks, focused `/compact`, output styles, lower effort, smaller subagent models and which model a subagent runs on | cc-native |
| [CC-session-cost-analysis.md § `/insights` report](../cc-native/sessions/CC-session-cost-analysis.md#insights-report) | What the `/insights` report covers, which sessions it reads, its token cost, where it is written and when it is deleted | cc-native |
| [CC-memory-system-analysis.md § Path-Scoped Rules Deep Dive](../cc-native/context-memory/CC-memory-system-analysis.md#path-scoped-rules-deep-dive) | Rules and subdirectory CLAUDE.md files that load only when matching files are read | cc-native |
| [CC-memory-system-analysis.md § Anti-Patterns](../cc-native/context-memory/CC-memory-system-analysis.md#anti-patterns) | Keeping CLAUDE.md short; splitting it into rules or imports | cc-native |
| [CC-memory-system-analysis.md § `claudeMdExcludes`](../cc-native/context-memory/CC-memory-system-analysis.md#claudemdexcludes) | Skipping irrelevant CLAUDE.md files in a monorepo | cc-native |
| [CC-skills-adoption-analysis.md § Description budget (always loaded)](../cc-native/agents-skills/CC-skills-adoption-analysis.md#description-budget-always-loaded) | The always-loaded skill-description budget and how to take a skill out of it | cc-native |
| [CC-skills-adoption-analysis.md § Skills as the replacement for procedural CLAUDE.md content](../cc-native/agents-skills/CC-skills-adoption-analysis.md#skills-as-the-replacement-for-procedural-claudemd-content) | Moving procedures from CLAUDE.md into on-demand skills | cc-native |
| [CC-skills-adoption-analysis.md § `context: fork` — Mechanics and Economics](../cc-native/agents-skills/CC-skills-adoption-analysis.md#context-fork--mechanics-and-economics) | Running a skill in a forked context so its output does not stay in the parent | cc-native |
| [CC-recursive-spawning-patterns.md § Token Cost Warning](../cc-native/agents-skills/CC-recursive-spawning-patterns.md#token-cost-warning) | Each `claude -p` subprocess re-reads the full system prompt; minimal config for spawned runs | cc-native |
| [CC-agentic-harness-patterns-analysis.md § 5. Progressive Context Compaction](../cc-native/agents-skills/CC-agentic-harness-patterns-analysis.md#5-progressive-context-compaction) | CC's compaction layers and what a compaction loses | cc-native |
| [CC-advisor-tool-analysis.md § Claude Code surface](../cc-native/configuration/CC-advisor-tool-analysis.md#claude-code-surface) | Cheaper executor model with a stronger advisor; compared with `opusplan` and per-subagent models | cc-native |
| [CC-fast-mode-analysis.md § Pricing](../cc-native/configuration/CC-fast-mode-analysis.md#pricing) | What fast mode costs | cc-native |
| [CC-extended-context-analysis.md § Mitigation](../cc-native/context-memory/CC-extended-context-analysis.md#mitigation) | Keeping long sessions out of the degraded zone | cc-native |
| [CC-memory-system-analysis.md § CLAUDE.md Growth and Catastrophic Remembering (arXiv 2608.11095)](../cc-native/context-memory/CC-memory-system-analysis.md#claudemd-growth-and-catastrophic-remembering-arxiv-260811095) | Instruction-file size loaded on every request | cc-native |
| [CC-skills-adoption-analysis.md § Skill Context Budgets](../cc-native/agents-skills/CC-skills-adoption-analysis.md#skill-context-budgets) | Progressive disclosure for skills | cc-native |
| [CC-session-cost-analysis.md § Message Batches API](../cc-native/sessions/CC-session-cost-analysis.md#message-batches-api) | Batch pricing for non-interactive work | cc-native |
| [CC-community-tooling-landscape.md § Token-Waste Reduction Stack](../cc-community/CC-community-tooling-landscape.md#token-waste-reduction-stack) | Layered approach: env settings, hook filters, wrappers, output styles, prompt compression, tool-output sandbox (context-mode), compression proxy (Headroom); an Evidence column says who measured each saving | cc-community |
| [CC-community-tooling-landscape.md § TokenEconomizer (microsoft)](../cc-community/CC-community-tooling-landscape.md#tokeneconomizer-microsoft) | Per-repo tool pruning and loop guard; reported savings not independently replicated | cc-community |
| [CC-community-tooling-landscape.md § RTK (Rust Token Killer)](../cc-community/CC-community-tooling-landscape.md#rtk-rust-token-killer) | Filtering CLI output before it enters context; an independent check found no savings on `cat`, `grep`, `pytest` or `ruff` | cc-community |
| [CC-community-tooling-landscape.md § magpie](../cc-community/CC-community-tooling-landscape.md#magpie-plan-pooling-gateway) | Gateway that pools coding-agent subscription plans; check the vendors' terms first | cc-community |
| [CC-community-skills-landscape.md § Caveman (JuliusBrussee)](../cc-community/CC-community-skills-landscape.md#caveman-juliusbrussee) | Output-voice skill plus local token-saving proxy; author-run figures, and an independent A/B measured 8.5% fewer output tokens | cc-community |
| [CC-code-tooling-landscape.md § Research: do code maps help coding agents?](../cc-community/CC-code-tooling-landscape.md#research-do-code-maps-help-coding-agents) | Whether a code map saves exploration tokens | cc-community |
| [aider-analysis.md § Codebase mapping (repo map)](../non-cc/coding-agents/aider-analysis.md#codebase-mapping-repo-map) | A repo map capped by a token budget | non-cc |
| [fastcontext-analysis.md § Adoption Decision](../non-cc/context-memory/fastcontext-analysis.md#adoption-decision) | A dedicated, cheaper repo-exploration subagent | non-cc |
| [llm-routers-gateways-landscape.md § When to Use What](../non-cc/infrastructure/llm-routers-gateways-landscape.md#when-to-use-what) | Routing requests to cheaper models through a gateway; LiteLLM `agent_eval` (preview) reports pass rate, cost and duration per harness | non-cc |
| [llm-routers-gateways-landscape.md § vLLM Semantic Router](../non-cc/infrastructure/llm-routers-gateways-landscape.md#vllm-semantic-router) | Open, programmable decision layer that routes requests across models, with recipe-defined "virtual models" | non-cc |
| [context-management.md](../cc-native/examples/rules/context-management.md) | Example rule: context-utilization target and compaction triggers | cc-native |
| [kv-cache-serving-landscape.md](../non-cc/infrastructure/kv-cache-serving-landscape.md) | KV cache in serving: vendor prompt-caching APIs and open serving-stack internals | non-cc |
| [kv-cache-serving-landscape.md § Eviction / sparsity](../non-cc/infrastructure/kv-cache-serving-landscape.md#eviction--sparsity-mostly-research) | Agent-controlled KV drop (AKV) instead of summarising long agent histories | non-cc |
| [kv-cache-serving-landscape.md § Cache timing, isolation and local reuse](../non-cc/infrastructure/kv-cache-serving-landscape.md#cache-timing-isolation-and-local-reuse) | Vendor prompt-cache isolation, what timing reveals, and local KV cache persistence with open weights (llama.cpp slots, CacheGen, CacheBlend); FreeToken, edge MoE serving that reuses agent state | non-cc |
| [agent-frameworks-infrastructure-landscape.md § 5. Foundation Models for Agents](../non-cc/frameworks/agent-frameworks-infrastructure-landscape.md#5-foundation-models-for-agents) | Open-weight models for agents, including PrismML's ternary-weight Bonsai 2.5 27B (5.93 GB, vendor-quoted 204 tokens/s on an RTX 4090; vendor-reported coding scores) | non-cc |
| [browser-agents-landscape.md § Record-and-replay and self-healing automation](../non-cc/agents/browser-agents-landscape.md#record-and-replay-and-self-healing-automation) | Replaying a recorded browser task skips the model call; the model runs again only to repair a step | non-cc |
| [llm-routers-gateways-landscape.md § Delegent](../non-cc/infrastructure/llm-routers-gateways-landscape.md#delegent--frontier-model-delegates-to-a-small-model-added-2026-12-04) | A frontier model keeps control and hands easy subtasks to a local small model; the authors report lower frontier spend at equal solved counts on small samples | non-cc |
| [llm-routers-gateways-landscape.md § Self-hosted inference: published cost cases](../non-cc/infrastructure/llm-routers-gateways-landscape.md#self-hosted-inference-published-cost-cases) | What Revolut, Parity, Atlassian and Prosus report about serving models on their own GPUs or routing them; self-reports, baselines differ | non-cc |
| [CC-community-tooling-landscape.md § sleepytoken](../cc-community/CC-community-tooling-landscape.md#sleepytoken-overnight-quota-use) | sleepytoken: schedules coding agents into subscription windows that would otherwise go unused | cc-community |

## Measuring

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-session-cost-analysis.md § Cost Extraction Recipes](../cc-native/sessions/CC-session-cost-analysis.md#cost-extraction-recipes) | `jq` recipes over session transcripts | cc-native |
| [CC-session-cost-analysis.md § All sessions ranked by cache read (dominant cost driver)](../cc-native/sessions/CC-session-cost-analysis.md#all-sessions-ranked-by-cache-read-dominant-cost-driver) | Finding the sessions that cost most | cc-native |
| [CC-session-cost-analysis.md § CLI `-p --output-format json` Result Fields](../cc-native/sessions/CC-session-cost-analysis.md#cli--p---output-format-json-result-fields) | Per-run cost fields for headless runs | cc-native |
| [CC-web-auth-setup-analysis.md § Org-Level Rate Limits and Spend Caps](../cc-native/ci-remote/CC-web-auth-setup-analysis.md#org-level-rate-limits-and-spend-caps) | Spend caps and workspace limits for API keys | cc-native |
| [CC-web-auth-setup-analysis.md § Monitoring Org Spend — Usage and Cost Admin API](../cc-native/ci-remote/CC-web-auth-setup-analysis.md#monitoring-org-spend--usage-and-cost-admin-api) | Org spend reports per key, workspace and model | cc-native |
| [CC-session-cost-analysis.md § Relationship to Statusline](../cc-native/sessions/CC-session-cost-analysis.md#relationship-to-statusline) | Live cost and context in the status line; see the [statusline.sh](../cc-native/examples/statusline.sh) example | cc-native |
| [CC-monitoring-telemetry-analysis.md § Cost attribution](../cc-native/configuration/CC-monitoring-telemetry-analysis.md#cost-attribution) | Team and cost-centre tags, per-subagent spend from `agent_id`, per-user options by billing path | cc-native |
| [CC-usage-tooling-landscape.md § Optimization Rules](../cc-community/CC-usage-tooling-landscape.md#optimization-rules) | CodeBurn's waste-detection rules | cc-community |
| [CC-usage-tooling-landscape.md](../cc-community/CC-usage-tooling-landscape.md) | ccusage, Claude-Code-Usage-Monitor | cc-community |
| [CC-community-tooling-landscape.md § Session-log browsers and usage dashboards](../cc-community/CC-community-tooling-landscape.md#session-log-browsers-and-usage-dashboards) | claude-usage, a local dashboard of tokens and estimated API cost over Claude Code and Codex logs | cc-community |
| [CC-plugin-packaging-research.md § Measure](../cc-native/plugins-ecosystem/CC-plugin-packaging-research.md#measure-token-cost-and-usage) | A plugin's token cost and usage signals: `claude plugin details`, `/usage`, OpenTelemetry plugin events and the Enterprise Analytics API | cc-native |

Related hubs: [context.md](context.md), [harness.md](harness.md), [long-running.md](long-running.md), [management.md](management.md).
