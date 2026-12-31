# Topic Hub: Agentic Web

Agents on the web and the desktop: browser and computer-use agents, fetching and scraping, and how
sites identify, admit and charge agents. Pointers only; see [the hub index](README.md).

## Browser agents

| Doc / section | What it covers | Bucket |
|---|---|---|
| [browser-agents-landscape.md § Agentic browsers and in-browser agents](../non-cc/agents/browser-agents-landscape.md#agentic-browsers-and-in-browser-agents) | Agentic browsers and in-browser agents; OpenCLI (a CLI that drives the user's logged-in Chrome, Apache-2.0) | non-cc |
| [browser-agents-landscape.md § Claude in Chrome vs DevTools MCP vs Playwright MCP](../non-cc/agents/browser-agents-landscape.md#claude-in-chrome-vs-devtools-mcp-vs-playwright-mcp) | Claude in Chrome vs Chrome DevTools MCP vs Playwright MCP | non-cc |
| [browser-agents-landscape.md § WebMCP](../non-cc/agents/browser-agents-landscape.md#webmcp) | WebMCP: W3C community-group draft, Chrome and Edge origin trials | non-cc |
| [browser-agents-landscape.md § Hosted agent browsers](../non-cc/agents/browser-agents-landscape.md#hosted-agent-browsers) | Hosted agent browsers | non-cc |
| [browser-agents-landscape.md § Record-and-replay and self-healing automation](../non-cc/agents/browser-agents-landscape.md#record-and-replay-and-self-healing-automation) | Record a browser task once, replay it without model calls, and repair it when the page changes (Stagehand, workflow-use, Skyvern, Playwright test agents) | non-cc |
| [browser-agents-landscape.md § QA and exploratory-testing agents](../non-cc/agents/browser-agents-landscape.md#qa-and-exploratory-testing-agents) | Hosted agents that write and maintain end-to-end tests (QA Wolf, Momentic) | non-cc |
| [CC-chrome-extension-analysis.md](../cc-native/plugins-ecosystem/CC-chrome-extension-analysis.md) | Claude in Chrome: mechanics, safety, when to use it | cc-native |
| [CC-community-skills-landscape.md § Browser Automation Architecture](../cc-community/CC-community-skills-landscape.md#browser-automation-architecture) | A community browse daemon using accessibility-tree snapshots | cc-community |

## Computer use

| Doc / section | What it covers | Bucket |
|---|---|---|
| [computer-use-agents-landscape.md § First-party Claude computer use](../non-cc/agents/computer-use-agents-landscape.md#first-party-claude-computer-use) | Claude computer use tool and Claude Desktop | non-cc |
| [computer-use-agents-landscape.md § Other vendors](../non-cc/agents/computer-use-agents-landscape.md#other-vendors) | OpenAI, Gemini and Apple computer use | non-cc |
| [computer-use-agents-landscape.md § Agent desktops across clouds](../non-cc/agents/computer-use-agents-landscape.md#agent-desktops-and-browser-sandboxes-across-clouds-read-2026-12-24) | Hosted desktops and browser sandboxes for agents: Microsoft, AWS, Google Cloud, Hetzner | non-cc |
| [computer-use-agents-landscape.md § Skydive and similar desktop agents](../non-cc/agents/computer-use-agents-landscape.md#skydive-and-similar-desktop-agents) | Skydive's speed, cost, controls and safety tests; closed desktop agents compared; open-source lookalikes (Freefall, Opensky, DeskDive) | non-cc |
| [computer-use-agents-landscape.md § Doublespeed](../non-cc/agents/computer-use-agents-landscape.md#doublespeed-social-accounts-run-by-agents-on-real-phones-read-2026-12-27) | Social accounts run by agents on real phones: MCP server, terms, TikTok's automation rule, press reports | non-cc |
| [computer-use-agents-landscape.md § Open models and frameworks](../non-cc/agents/computer-use-agents-landscape.md#open-models-and-frameworks) | Agent S, OpenCUA, UI-TARS (archived), DeepSeek; Nod (n8n), an Apache-2.0 personal agent with its own sandboxed computer; NVIDIA NOCA, a research harness acting on a separate target machine | non-cc |
| [computer-use-agents-landscape.md § Pixels versus accessibility tree](../non-cc/agents/computer-use-agents-landscape.md#pixels-versus-accessibility-tree) | Screenshot vs accessibility-tree input | non-cc |
| [computer-use-agents-landscape.md § App bridges instead of screens](../non-cc/agents/computer-use-agents-landscape.md#app-bridges-instead-of-screens-blender-and-bonsai-checked-2026-11-24) | MCP for Blender and the Bonsai (IFC/BIM) MCP bridges: driving a desktop app through its scripting API; IFC-MCQ benchmark | non-cc |
| [computer-use-agents-landscape.md § CUA-S1](../non-cc/agents/computer-use-agents-landscape.md#cua-s1-small-decision-models-from-cua) | Cua's small "System 1" models for fast, bounded GUI decisions, and their narrow benchmark | non-cc |
| [CC-cli-reference.md § Computer use in the CLI](../cc-native/configuration/CC-cli-reference.md#computer-use-in-the-cli) | Computer use from the Claude Code terminal on a Mac: requirements, app approvals, limits, differences from Desktop | cc-native |

## Fetching and scraping

| Doc / section | What it covers | Bucket |
|---|---|---|
| [CC-web-scraping-plugins-analysis.md § Built-in Tools: WebSearch & WebFetch](../cc-native/plugins-ecosystem/CC-web-scraping-plugins-analysis.md#built-in-tools-websearch--webfetch) | Claude Code's WebSearch and WebFetch | cc-native |
| [coding-agents-comparison-landscape.md § Web fetch and search by harness](../non-cc/coding-agents/coding-agents-comparison-landscape.md#web-fetch-and-search-by-harness) | Web fetch and search tools in Claude Code, Codex CLI, Gemini CLI, Copilot CLI, OpenCode, Aider and Cline compared | non-cc |
| [web-scraping-extraction-landscape.md § Rendered-session scripting: polyfetch-scrape](../non-cc/infrastructure/web-scraping-extraction-landscape.md#rendered-session-scripting-polyfetch-scrape) | polyfetch-scrape: scripting a rendered session | non-cc |
| [web-scraping-extraction-landscape.md § Search APIs](../non-cc/infrastructure/web-scraping-extraction-landscape.md#search-apis) | Search APIs, re-priced 2026-11-18 | non-cc |
| [web-scraping-extraction-landscape.md § Scrape-Quality Evidence](../non-cc/infrastructure/web-scraping-extraction-landscape.md#scrape-quality-evidence) | Measured scrape quality | non-cc |
| [web-scraping-extraction-landscape.md § Legal and Terms Note](../non-cc/infrastructure/web-scraping-extraction-landscape.md#legal-and-terms-note) | Case law and terms, neutral note (not legal advice) | non-cc |
| [web-scraping-extraction-landscape.md § Video transcripts (YouTube)](../non-cc/infrastructure/web-scraping-extraction-landscape.md#video-transcripts-youtube) | YouTube transcript routes from a cloud IP, tested 2026-12-31 | non-cc |
| [web-scraping-extraction-landscape.md § Web archives as a fallback source](../non-cc/infrastructure/web-scraping-extraction-landscape.md#web-archives-as-a-fallback-source) | Wayback, Arquivo.pt, Common Crawl, archive.today as a fetch fallback, with limits and opt-outs | non-cc |
| [searxng-analysis.md](../non-cc/infrastructure/searxng-analysis.md) | SearXNG: self-hosted metasearch as a web-search backend for agents | non-cc |

## Agent identity, access and payments

| Doc / section | What it covers | Bucket |
|---|---|---|
| [web-scraping-extraction-landscape.md § Agent Identity and Vendor Handling](../non-cc/infrastructure/web-scraping-extraction-landscape.md#agent-identity-and-vendor-handling) | Web Bot Auth on RFC 9421, Cloudflare signed agents, pay per crawl, dated vendor table | non-cc |
| [agent-identity-auth-landscape.md § 2. Authorize the agent on behalf of a human (delegated, scoped, auditable)](../sdlc-lcm/agent-identity-auth-landscape.md#2-authorize-the-agent-on-behalf-of-a-human-delegated-scoped-auditable) | auth.md: a Markdown file a site hosts so agents can sign up for a user, adopted by Fly.io; WorkOS Agent Auth (blueprint, instance, revocable session) | sdlc-lcm |
| [agent-identity-auth-landscape.md § 3. Personhood & the bot-vs-authorized-agent distinction](../sdlc-lcm/agent-identity-auth-landscape.md#3-personhood--the-bot-vs-authorized-agent-distinction) | Telling bots from authorized agents | sdlc-lcm |
| [ai-crawlers-discoverability-landscape.md § Publisher-side controls (Cloudflare)](../non-cc/infrastructure/ai-crawlers-discoverability-landscape.md#publisher-side-controls-cloudflare) | Publisher-side crawler controls | non-cc |
| [agentic-payments-landscape.md § The standards](../non-cc/protocols/agentic-payments-landscape.md#the-standards) | x402, AP2, MPP, L402, UCP, card networks, merchant feeds | non-cc |
| [agentic-payments-landscape.md § Example: Fly.io credit top-up (MPP over 402, approved in Link)](../non-cc/protocols/agentic-payments-landscape.md#example-flyio-credit-top-up-mpp-over-402-approved-in-link) | An agent tops up cloud credit over MPP and HTTP 402, the human approving in Link; Sprites' Link connector | non-cc |
| [agentic-payments-landscape.md § Agents paying people: RentAHuman](../non-cc/protocols/agentic-payments-landscape.md#agents-paying-people-rentahuman) | A person as a tool an agent calls: escrow, fee, who is liable, trajectory | non-cc |
| [CC-llms-txt-analysis.md § Specification (llmstxt.org)](../cc-native/context-memory/CC-llms-txt-analysis.md#specification-llmstxtorg) | The llms.txt spec | cc-native |
| [corsair-analysis.md](../non-cc/infrastructure/corsair-analysis.md) | Corsair: managed OAuth and a unified API layer for agents | non-cc |

Related hubs: [evals-benchmarks.md](evals-benchmarks.md), [security.md](security.md), [management.md](management.md), [context.md](context.md).
