---
title: LLM Provider Data Use and Training Controls Landscape
purpose: How 17 model providers use prompts and outputs for training, how long they keep them, how zero data retention is obtained, and where data is processed.
created: 2026-12-14
updated: 2026-12-27
status: assess
---

## What It Is

A side-by-side comparison of what model providers say they do with prompts and outputs: whether they train
on them, which setting controls that, how long they keep them, how zero data retention (ZDR) is obtained and
what it leaves out, and where data is processed. Claude Code's own controls are covered in depth in
[CC-data-usage-controls-analysis.md](../cc-native/configuration/CC-data-usage-controls-analysis.md); this doc
puts Anthropic next to the other providers.

**Selection:** 17 providers, not a ranked top 20. No usage ranking was used. The set covers the frontier labs
with their own models (Anthropic, OpenAI, Google, Meta, Mistral, xAI, DeepSeek, Cohere), the three cloud
platforms that resell them (Azure, AWS, Google Vertex AI), routers and open-model hosts (OpenRouter, Groq,
Together AI, Fireworks AI, Hugging Face Inference Providers) and two assistant products agents are built on
or beside (GitHub Copilot, Perplexity).

**How to read it:** every cell was read at the provider's own page on 2026-12-14 (the GitHub Copilot row on 2026-12-23) and is what that page says,
not an audit of what the provider does. Contract terms (a data processing agreement or an enterprise order
form) can override these pages. Not legal advice. Where a page gives no answer, the cell says "not stated"
and the [Not verified](#not-verified) section lists what was read.

## At a glance

"Consumer" is the provider's own chat app; "commercial" is business plans and the API.

| Provider | Consumer: trains by default? | Commercial: trains by default? | Standard retention (commercial) | Zero data retention |
|---|---|---|---|---|
| Anthropic | Legal pages and help pages word it differently; see [part 1][ant-cc] | No; Claude Code sessions only through the opt-in Development Partner Program | See [part 1][ant-cc] | Claude Code: qualified Claude for Enterprise accounts, via sales |
| OpenAI | Yes, opt-out | No (API since 2023-03-01) | Abuse logs up to 30 days | By prior approval; many stateful endpoints excluded |
| Azure OpenAI / Foundry | n/a | No | Abuse store in the customer's geography; period not stated | No product by that name found; Modified Abuse Monitoring by application |
| AWS Bedrock | n/a | No | Set per Region by a retention mode | Mode `none`; some models need account approval |
| Google | Controlled by the History setting; default not stated | Paid API and Vertex AI: no; free API: yes | Paid API: "a limited period", no number | Vertex AI, by configuration per feature |
| OpenRouter | n/a | No (OpenRouter itself) | Metadata only, unless you opt in or content is flagged as potential CSAM | Per request, per account or in guardrails |
| Mistral | Yes, opt-out | Free Studio: may train; pay-as-you-go: opt-out | API: 30 rolling days for abuse monitoring | Pay-as-you-go, stateless calls, by request |
| xAI (SpaceXSI) | May train, with a user setting; default not stated | No | API: 30 days | Team-wide toggle |
| GitHub Copilot | Free, Pro, Pro+, Max: yes since 2026-04-24, opt-out | Business, Enterprise: no, by contract | Business, Enterprise, per the Trust Center: IDE, CLI and Copilot app prompts not kept by default; other surfaces kept for the life of the account (cloud agent chat on Actions: 28 days, see below) | Through GitHub's agreements with model hosts, with named Anthropic exceptions; no customer switch found |
| Meta | Not verified | Standard tier: no; discounted tier: may | No fixed period stated | Qualified teams, via sales |
| DeepSeek | Policy lists training as a purpose; opt-out right listed | Not stated for the API | "As long as necessary" | Not stated |
| Groq | n/a | No (services agreement) | Inference data not retained; logs up to 30 days | Console setting |
| Together AI | n/a | No, opt-in | No fixed period when prompt storage is on | On by default for new organisations |
| Fireworks AI | n/a | No, opt-in | Open models: not logged without opt-in | Open models not logged without opt-in; Enterprise policy rejects requests that would store content |
| Cohere | n/a | Trial: used for research after de-identification; paid default not stated | Logged prompts deleted after 30 days | Enterprise only, by request |
| Perplexity | Yes, opt-out | Enterprise and API: no | Files 30 days (7 days Enterprise); query retention not stated | API: eligible customers, written agreement |
| Hugging Face Inference Providers | n/a | No | Bodies not stored; logs up to 30 days | Not stated; each upstream provider's policy applies |

## Provider notes

### Anthropic

Covered in [CC-data-usage-controls-analysis.md][ant-cc]. Anthropic's privacy policy says it may use consumer
inputs and outputs unless you opt out, while its help pages and the Claude Code docs describe a choice; that
doc gives both wordings and claims no default.

### OpenAI

- **Consumer (Free, Plus, Pro):** "data sharing is enabled by default" ([data controls][oai-controls]). Opt out
  with **Improve the model for everyone** under Settings > Data controls, or **Do not train on my content** in
  the Privacy Portal. Feedback on a response can still put that conversation into training
  ([how data is used][oai-train]).
- **Consumer retention:** deleted chats are scheduled for permanent deletion within 30 days
  ([deleting chats][oai-delete]). A Temporary Chat is not used for training and may be kept "for up to 30 days
  for safety purposes" ([temporary chat][oai-temp]).
- **Business, Enterprise, Edu:** not used for training by default; workspace admins set retention, and deleted
  conversations leave OpenAI's systems within 30 days ([enterprise privacy][oai-ent], updated 2026-01-08).
- **API:** not used for training since 2023-03-01 unless the customer opts in. For "a limited subset" of API
  customers without modified retention and not managed by sales, API content may train safety classifiers;
  this is separate from model training ([how data is used][oai-train]). Abuse monitoring logs are kept up to
  30 days; the Responses API keeps application state 30 days by default ([your data][oai-data]).
- **ZDR and Modified Abuse Monitoring:** both need OpenAI's prior approval, then are set per organisation or
  per project. Not eligible: Conversations, ChatKit threads, Agents, Assistants, Threads, Vector stores,
  voices, Files, fine-tuning, Evals and Batches. Image and file inputs are still scanned for CSAM,
  and a flagged image is kept for review even under ZDR ([your data][oai-data]).
- **Residency:** API projects can pick a region (among them US, EU, Australia, India and Japan); the choice is fixed at
  project creation, and where a region lacks regional processing, data may be processed outside it
  ([data residency][oai-res]).

### Azure OpenAI / Microsoft Foundry

- **Training:** prompts and outputs are not used to train foundation models without permission and are not
  available to OpenAI or other model providers ([data privacy][az-priv]).
- **Abuse monitoring:** stored data sits in the geography of the customer's Foundry resource; the pages give no
  retention period. Customers who meet Limited Access criteria can apply to modify abuse monitoring; a
  `ContentLogging` capability set to false confirms it is off ([abuse monitoring][az-abuse]).
- **Change ahead:** for models made available on or after 2026-11-01, Modified Abuse Monitoring will end "on a
  future date to be announced", with at least 30 days' notice; earlier models keep existing approvals
  ([data privacy][az-priv]; change log row dated 2026-11-17, page footer dated 2026-06-05).
- **Residency:** processing stays in the chosen geography unless the deployment type is Global or DataZone;
  data at rest stays in the customer's geography for all three ([data privacy][az-priv]).

### AWS Bedrock

- **Training and sharing:** AWS and model providers do not use Bedrock inputs or outputs to train Amazon Nova,
  Amazon Titan or third-party models, and inputs and outputs are not shared with model providers
  ([FAQ][aws-faq]).
- **Retention modes:** set per Region, for the account or a project: `none` (ZDR), `default`, `aws_review`,
  `provider_data_share` (legacy) and `inherit` (the default for new accounts and projects). There is no console
  UI at launch; an organisation can restrict modes with the `bedrock:DataRetentionMode` and
  `bedrock-mantle:DataRetentionMode` condition keys ([data retention][aws-ret]).
- **Models that require retention:** Claude Fable 5, 5.1 and 5.2 need `aws_review` or the legacy
  `provider_data_share`; prompts and completions are then kept up to 30 days and may be reviewed by AWS. With
  `none` or `default` these models are unavailable unless the account is approved for ZDR on that model
  ([data retention][aws-ret]).
- **Abuse detection:** flagged traffic from OpenAI models other than the gpt-oss family is kept up to 30 days
  ([abuse detection][aws-abuse]).
- **Residency:** content is stored at rest in the Region in use; geographic cross-Region inference stays
  within the geography, global inference does not ([cross-Region inference][aws-cris]).

### Google

- **Gemini apps:** with the **History** setting on, chats train Google's models. The page states no default for
  that setting. History auto-deletes after 18 months by default; with History off, chats are still kept around
  2 months; chats read by human reviewers are kept up to 3 years ([Gemini Apps Privacy Hub][gem-apps]).
- **Gemini API:** the unpaid tier's content is used to improve products and may be read by human reviewers.
  The paid tier's prompts and responses are not used to improve products but are logged "for a limited period
  of time" for abuse detection; no number is given. Grounding with Google Search stores prompts and output for
  30 days. Apps offered to users in the European Economic Area, Switzerland or the UK must use paid services
  ([terms][gem-api], effective 2026-03-23).
- **Vertex AI:** no training without permission. The implicit cache is deleted within 24 hours. Reaching ZDR is
  per feature: turn off caching, set `store=false` on the Interactions API, and ask the account team for an
  abuse-monitoring exemption. Grounding with Google Search (3 days) and with Maps (30 days) cannot be turned off.
  Partner models have their own ZDR terms ([zero data retention][vertex]).
- **Residency (Vertex AI):** regional and multi-regional endpoints keep cached data in the chosen location; the
  global endpoint does not ([zero data retention][vertex]).

### OpenRouter

- **Default:** OpenRouter stores no prompts or responses unless you opt in to logging or to OpenRouter's use of
  them (for a 1% discount), or content is flagged as potential CSAM; request metadata is always stored ([data collection][or-data]).
- **Upstream providers:** separate settings decide whether requests may go to providers that train on data,
  for paid and for free models. "Safety Retention" lets a provider keep requests for abuse prevention; if you
  set nothing, self-serve accounts allow it and enterprise accounts use ZDR only ([ZDR][or-zdr]).
- **ZDR:** per request (`provider.zdr: true`), in privacy settings or in guardrails. It does not cover plugins
  or web search, and CSAM screening still applies ([ZDR][or-zdr]).
- **Residency:** EU and US in-region routing on Business and Enterprise plans ([in-region routing][or-region]).

### Mistral

- **Consumer:** Mistral's help centre now calls its consumer assistant Vibe. Vibe trains on input and output by
  default unless you opt out under Privacy in its settings; Enterprise customers are opted out by default
  ([training][mis-train], [opt-out][mis-optout]).
- **API (Studio):** the free mode may be used for training; pay-as-you-go can switch off **Anonymous
  improvement data** in the Admin panel. The Vibe and API opt-outs are separate ([opt-out][mis-optout]). API
  input and output are kept 30 rolling days for abuse monitoring, except for some APIs and under ZDR
  ([ZDR help][mis-zdrhelp]).
- **ZDR:** pay-as-you-go, stateless calls only, by request; Mistral reviews each request and may approve or
  deny it. Agents, Batch, Conversations, Libraries, Files, Vibe Work, Chat and Studio Observability traces are
  excluded ([ZDR][mis-zdr]).

### xAI (SpaceXSI)

xAI's docs and legal pages now appear under the SpaceXSI name.

- **API:** no training on API inputs or outputs without explicit permission; requests and responses are kept
  30 days for abuse auditing ([security FAQ][xai-sec]).
- **Consumer Grok:** may be used for training; "Improve the model" under Settings > Data Controls turns it off
  for new conversations. Private Chat is not used for training ([consumer FAQ][xai-faq]).
- **ZDR:** a team-wide toggle in Team Settings; responses carry an `x-zero-data-retention` header. Stateful
  Responses, Files, Collections and Batch are among the excluded features ([security FAQ][xai-sec]).
- **Residency:** the global endpoint may route between regions; the US endpoint serves a subset of models at
  10% higher token prices ([regions][xai-reg]).

### GitHub Copilot

- **Individual plans:** from 2026-04-24, interaction data from Copilot Free, Pro and Pro+ is used for training
  unless the user opts out; Business and Enterprise are not affected ([GitHub blog][gh-blog], 2026-03-25). The
  opt-out is the **Allow GitHub to use my data for AI model training** setting ([manage policies][gh-pol]). The
  policy page, re-read 2026-12-23, also names the Max plan, and says Business and Enterprise data is not used.
- **Which terms apply:** Business and Enterprise bought from GitHub fall under the GitHub Generative AI Services
  Terms (version March 2026), which say GitHub "will not use Inputs or Outputs to train generative AI models, unless
  you have given us documented instructions to do so" (terms linked from the [Trust Center FAQ][gh-trust]). Individual plans fall under section J of
  the Terms of Service, which grants GitHub a license to train on Inputs and Outputs unless the user opts out or a
  customer or volume licensing agreement governs the use ([ToS][gh-tos], effective 2026-04-27).
- **Replaced terms and purchase channel:** the March 2026 terms replaced the GitHub Copilot Product Specific
  Terms, which GitHub marks deprecated effective 5 March 2026. The deprecation note and GitHub's terms update
  log tie the change to new subscriptions and renewals from that date, while section 1.D of the new terms says
  they replace the Product Specific Terms in effect before it; the pages read don't reconcile the two. The
  update log adds that the earlier commitments are included in the replacement terms
  ([terms updates][gh-terms-upd]; the two terms pages, `github.com/customer-terms/github-copilot-product-specific-terms`
  and `/github-generative-ai-services-terms`, are not linked because the link checker gets HTTP 500 from them;
  read 2026-12-27). Copilot bought through Microsoft is outside these terms, which send such customers to the
  Microsoft Product Terms for GitHub Offerings; the Privacy and Security Terms there apply the GitHub Data
  Protection Agreement and Privacy Statement to GitHub Offerings "Notwithstanding anything to the contrary in
  Customer's volume licensing agreement (including these Product Terms and the DPA)"
  ([Product Terms: privacy and security][pt-privsec]). On infringement claims, section 4 of the new terms
  applies the customer agreement's defence clause, if it has one, to Copilot use and Outputs. Microsoft's
  Customer Copyright Commitment for paid Copilots is summarised in
  [Microsoft 365 Copilot's own terms](../non-cc/agents/microsoft-365-copilot-analysis.md#microsoft-365-copilots-own-terms).
- **Retention:** for Business and Enterprise, the Trust Center FAQ says prompts and outputs from the IDE, the Copilot
  app and Copilot CLI are "Not retained by default", though GitHub may keep them for a limited period to
  investigate confirmed violations of its policies or to protect its services; prompts and outputs from other
  Copilot access are "Retained for the life of the account"; user engagement data is kept two years
  ([Trust Center][gh-trust], read 2026-12-23). GitHub's cloud agent docs give a separate figure, not tied to a plan,
  for chat data from agent sessions: 28 days when the session runs on GitHub Actions, the life of the account in a
  cloud sandbox
  ([Copilot on GitHub][gh-surfaces], read 2026-12-23). The two pages don't say how these fit together.
- **Model hosts:** GitHub holds ZDR agreements with some model hosts, such as OpenAI, and with Anthropic for
  generally available Anthropic features; the pages read show no ZDR switch for customers. Re-read 2026-12-23: with
  Claude Fable 5.1, Fable 5.2 and Opus 5.6, Anthropic keeps prompts and outputs by default to run safety
  classifiers. Eligible enterprises can ask for ZDR on the Fable models under an exemption that runs to the end of
  2026; on Opus 5.6, certain eligible Business and Enterprise customers may be approved for ZDR. Either way, the
  customer agrees to use the model only for internal operations ([model hosting][gh-host]).
- **Sub-processors:** GitHub's list covers services to Enterprise customers under its data protection agreement and
  gives at least 30 days' notice of new names. Under "AI Inference and AI Services" it lists Amazon Web Services, Anthropic,
  Cerebras, Fireworks AI, Google Cloud, Microsoft Azure, OpenAI and xAI ([sub-processors][gh-subproc], read
  2026-12-23).

### Meta

- **Meta Model API:** content from Standard Services is not used to train Meta models; content from
  Discounted Services may be, and upgrading to Standard opts out ([commitments][meta-commit]). ZDR is for
  qualified teams via the sales form; the same page says requests flagged for policy violations may be kept up
  to 2 years ([ZDR][meta-zdr]).
- **Llama models:** Meta's help pages now say Llama models are not run through the Model API
  ([Llama and Model API][meta-llama]).

### DeepSeek

- **App:** the privacy policy lists training models among its purposes and lists a right to opt out of
  training, without naming a setting. Data is kept as long as necessary and is stored in the People's Republic
  of China ([privacy policy][ds-priv], updated 2026-02-10).
- **API:** the Open Platform terms (effective 2026-04-29) say nothing about training on API inputs
  ([terms][ds-tos]).

### Inference hosts

- **Groq:** may not use inputs or outputs for training unless the customer permits it
  ([services agreement][groq-msa]). Inference data is not retained by default; logs up to 30 days; ZDR is a
  Data Controls setting; data is stored in Google Cloud buckets in the United States ([your data][groq-data]).
  The docs say all customers can enable ZDR, the services agreement says eligible customers.
- **Together AI:** training is opt-in and off by default; new organisations start with ZDR. Admins control
  three toggles: prompt storage, passthrough models and model training ([privacy][tog-priv],
  [ZDR][tog-zdr]).
- **Fireworks AI:** no training without explicit opt-in ([privacy policy][fw-priv]); no logging for open
  models without opt-in. ZDR does not cover the Batch API, or the Responses API with `store=True` (kept up to
  30 days) ([data handling][fw-data]).
- **Hugging Face Inference Providers:** no user data stored for training; request and response bodies are not
  stored; logs up to 30 days hold no user data. Each upstream provider's own policy also applies
  ([security][hf-sec]).

### Cohere and Perplexity

- **Cohere:** trial and research data may be used for research after de-identification
  ([privacy policy][co-priv], updated 2026-05-01). Users can opt out of training under **Data Controls**;
  logged prompts are deleted after 30 days; ZDR is for enterprise customers by request
  ([enterprise data commitments][co-ent]).
- **Perplexity:** for Free, Pro and Max, **AI data retention** is on by default and controls training; turning
  it off applies only to data collected afterwards ([data collection][px-help]). Uploaded files are kept 30 days,
  7 for Enterprise Pro ([file uploads][px-files]). Enterprise data is never used for training. The API does not
  train on customer content; ZDR needs a written agreement, except Embeddings, which has it by default
  ([API privacy][px-api]).

## Patterns

- **Consumer opt-out, paid opt-in.** Every consumer product that states a default (OpenAI, Mistral, Copilot
  individual plans, Perplexity) trains unless the user turns it off. Most paid business and API tiers do not
  train unless the customer turns it on; Mistral pay-as-you-go and Cohere are opt-out instead, and OpenAI
  may use some API content to train safety classifiers. Free or discounted developer tiers can
  train: the unpaid Gemini API, Mistral's free Studio mode, Meta's Discounted Services and Cohere's trial.
- **ZDR is often gated and always partial.** Many providers require approval or an enterprise plan; Groq,
  Together AI, Fireworks AI, xAI, OpenRouter and Bedrock offer it as a setting. Stateful features
  (stored conversations, files, batch jobs, assistants) are excluded nearly everywhere, and CSAM screening
  continues under ZDR at OpenAI and OpenRouter (Bedrock likewise keeps CSAM review outside its zero operator
  access model).
- **Frontier models pull retention back in.** Bedrock requires retention for Claude Fable 5.x unless an account
  is approved for ZDR, and Azure has announced the end of Modified Abuse Monitoring for models released from
  2026-11-01. Our reading: abuse review for the newest models is winning over ZDR.
- **Residency is an endpoint choice.** OpenAI, Azure, Bedrock, Vertex AI, OpenRouter, Together AI and xAI tie
  processing location to the endpoint or deployment type picked; global endpoints give it up.

## Not verified

Read on 2026-12-14; each item says what was tried.

- **Meta AI app (consumer):** every cell. The English generative-AI privacy page and the Meta help page
  returned HTTP 400 to polyfetch; WebFetch got only Dutch headings and cookie-consent text.
- **Gemini apps:** the default state of the History setting (the Privacy Hub states none).
- **Gemini API:** the number of days paid-tier prompts are logged. The terms page is script-rendered, so these
  cells rest on a model-extracted reading of it.
- **xAI consumer Grok:** the default state of the training setting.
- **GitHub Copilot:** residency, and retention periods for individual plans (the Trust Center answer read on
  2026-12-23 covers Business and Enterprise). The 28-day figure is now read on a GitHub page, for agent sessions
  run on GitHub Actions only; the Trust Center FAQ does not give it.
- **Llama API:** the date Meta wound it down; the notice page now redirects.
- **Mistral residency:** its "where is my data stored" help article returns 404.
- **Azure:** the abuse-monitoring retention period.
- **DeepSeek API:** training, retention and ZDR.

## Cross-References

- [CC-data-usage-controls-analysis.md](../cc-native/configuration/CC-data-usage-controls-analysis.md): the
  Anthropic and Claude Code side in depth.
- [CC-model-provider-configuration.md](../cc-native/configuration/CC-model-provider-configuration.md):
  pointing Claude Code at Bedrock, Vertex AI or Foundry.
- [privacy-law-touchpoints-landscape.md § KB touchpoints](privacy-law-touchpoints-landscape.md#kb-touchpoints):
  why these terms matter when personal data goes to a model API.

## Sources

| Source | Covers |
|---|---|
| [OpenAI: how your data is used][oai-train], [data controls][oai-controls], [deleting chats][oai-delete], [temporary chat][oai-temp] | ChatGPT consumer training and retention |
| [OpenAI enterprise privacy][oai-ent], [your data][oai-data], [data residency][oai-res] | ChatGPT business and API |
| [Azure data privacy][az-priv], [abuse monitoring][az-abuse] | Azure OpenAI / Foundry |
| [Bedrock FAQ][aws-faq], [data retention][aws-ret], [abuse detection][aws-abuse], [cross-Region inference][aws-cris] | AWS Bedrock |
| [Gemini Apps Privacy Hub][gem-apps], [Gemini API terms][gem-api], [Vertex AI zero data retention][vertex] | Google |
| [OpenRouter data collection][or-data], [ZDR][or-zdr], [in-region routing][or-region] | OpenRouter |
| [Mistral training][mis-train], [opt-out][mis-optout], [ZDR help][mis-zdrhelp], [ZDR docs][mis-zdr] | Mistral |
| [SpaceXSI security FAQ][xai-sec], [consumer FAQ][xai-faq], [regions][xai-reg] | xAI |
| [GitHub blog][gh-blog], [manage policies][gh-pol], [model hosting][gh-host] | GitHub Copilot |
| Generative AI Services Terms (linked from the Trust Center FAQ), [Terms of Service § J][gh-tos], [Copilot Trust Center FAQ][gh-trust], [Copilot on GitHub][gh-surfaces], [sub-processors][gh-subproc] | GitHub Copilot terms, retention and sub-processors (read 2026-12-23) |
| Copilot Product Specific Terms (GitHub customer terms site, unlinked: see the GitHub Copilot notes), [terms updates][gh-terms-upd], [Microsoft Product Terms: privacy and security][pt-privsec] | Replaced Copilot terms and the Microsoft purchase channel (read 2026-12-27) |
| [Meta commitments][meta-commit], [ZDR][meta-zdr], [Llama and Model API][meta-llama] | Meta |
| [DeepSeek privacy policy][ds-priv], [Open Platform terms][ds-tos] | DeepSeek |
| [Groq your data][groq-data], [services agreement][groq-msa], [Together privacy][tog-priv], [Together ZDR][tog-zdr], [Fireworks privacy][fw-priv], [Fireworks data handling][fw-data], [Hugging Face security][hf-sec] | Inference hosts |
| [Cohere privacy][co-priv], [enterprise data commitments][co-ent], [Perplexity data collection][px-help], [file uploads][px-files], [API privacy][px-api] | Cohere, Perplexity |

[ant-cc]: ../cc-native/configuration/CC-data-usage-controls-analysis.md
[oai-train]: https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance
[oai-controls]: https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt
[oai-delete]: https://help.openai.com/en/articles/8809935-deleting-and-archiving-chats-in-chatgpt
[oai-temp]: https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt
[oai-ent]: https://openai.com/enterprise-privacy/
[oai-data]: https://developers.openai.com/api/docs/guides/your-data
[oai-res]: https://developers.openai.com/api/docs/guides/data-residency
[az-priv]: https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy
[az-abuse]: https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/abuse-monitoring
[aws-faq]: https://aws.amazon.com/bedrock/faqs/
[aws-ret]: https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html
[aws-abuse]: https://docs.aws.amazon.com/bedrock/latest/userguide/abuse-detection.html
[aws-cris]: https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html
[gem-apps]: https://support.google.com/gemini/answer/13594961
[gem-api]: https://aistudio.google.com/docs/terms
[vertex]: https://docs.cloud.google.com/gemini/platform/resources/zero-data-retention
[or-data]: https://openrouter.ai/docs/guides/privacy/data-collection
[or-zdr]: https://openrouter.ai/docs/guides/features/zdr
[or-region]: https://openrouter.ai/docs/guides/features/in-region-routing
[mis-train]: https://help.mistral.ai/en/articles/347617-do-you-use-my-user-data-to-train-your-artificial-intelligence-models
[mis-optout]: https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training
[mis-zdrhelp]: https://help.mistral.ai/en/articles/347612-can-i-activate-zero-data-retention-zdr
[mis-zdr]: https://docs.mistral.ai/admin/monitor-comply/zero-data-retention
[xai-sec]: https://docs.grok.com/developers/faq/security
[xai-faq]: https://spacexsi.com/legal/faq
[xai-reg]: https://docs.grok.com/developers/advanced-api-usage/regions
[gh-blog]: https://blog.github.com/news-insights/company-news/updates-to-github-copilot-interaction-data-usage-policy/
[gh-pol]: https://docs.github.com/en/copilot/how-tos/manage-your-account/manage-policies
[gh-host]: https://docs.github.com/en/copilot/reference/ai-models/model-hosting
[gh-tos]: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#j-ai-features-training-and-your-data
[gh-trust]: https://copilot.github.trust.page/faq
[gh-surfaces]: https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github
[gh-subproc]: https://docs.github.com/en/site-policy/privacy-policies/github-subprocessors
[gh-terms-upd]: https://github.com/customer-terms/updates
[pt-privsec]: https://www.microsoft.com/licensing/terms/product/PrivacyandSecurityTerms/all
[meta-commit]: https://dev.meta.ai/legal/commitments
[meta-zdr]: https://dev.meta.ai/help/policies-and-privacy/zero-data-retention
[meta-llama]: https://dev.meta.ai/help/about-model-api/llama-and-model-api
[ds-priv]: https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html
[ds-tos]: https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html
[groq-data]: https://console.groq.com/docs/your-data
[groq-msa]: https://console.groq.com/docs/legal/services-agreement
[tog-priv]: https://docs.together.ai/docs/privacy-and-security
[tog-zdr]: https://docs.together.ai/docs/zero-data-retention
[fw-priv]: https://fireworks.ai/privacy-policy
[fw-data]: https://docs.fireworks.ai/guides/security_compliance/data_handling
[hf-sec]: https://huggingface.co/docs/inference-providers/security
[co-priv]: https://cohere.com/privacy
[co-ent]: https://cohere.com/enterprise-data-commitments
[px-help]: https://www.perplexity.ai/help-center/en/articles/11564572-data-collection-at-perplexity
[px-files]: https://www.perplexity.ai/help-center/en/articles/10354810-security-and-privacy-with-file-uploads
[px-api]: https://docs.perplexity.ai/docs/resources/privacy-security
