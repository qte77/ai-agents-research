---
title: Open Decision Models Landscape — Community Jev Alternatives, Training, Serving and Tools
purpose: "Open-weight and research Jev alternatives, training and serving your own decision model, and tools built on Jev, scored against the agent substrate rubric."
created: 2026-12-03
updated: 2027-01-02
status: assess
---

## What It Is

The open-weight, research and independent projects that reproduce or build on the interface of
TypeSafe's Jev: a model that answers a typed question (yes/no, multiple choice or a rating) in one
forward pass and returns a probability, with no free text. It also covers how to train or serve
such a model yourself, the tools built on Jev, and the JevSpawn paper. Split on 2026-12-03 out of
[system-1-decision-models-landscape.md](system-1-decision-models-landscape.md), which keeps the
use cases, the vendor models shipped in October 2026 (with this repo's own eval of Cloudflare Clef)
and the Artificial Analysis Decision Index; Jev itself is analyzed in
[jev-analysis.md](../infrastructure/jev-analysis.md).

Every score below follows the [agent substrate rubric][rubric]; licenses are confirmed against
each repository's own `LICENSE` file, not GitHub's license-detection metadata alone.

## Laya (NandhaKishorM)

**Repo**: [NandhaKishorM/laya][laya] | **License**: Apache-2.0 (confirmed against `LICENSE`) |
**Stars**: 28,928 / 2,524 forks, pushed 2026-09-29 (`gh api`, 2026-09-30)

A non-autoregressive System-1 decision engine: typed `choice`/`score`/`noul` decisions over any
text (email, ticket, JSON) in one forward pass — 33 ms for one question, 7.2 ms/question batched,
measured on a T4. Three pinned Hugging Face checkpoints, picked per request by a `Router`: `laya`
(ModernBERT-large, 421M, English), `laya-multilingual` (mmBERT-base, 322M, 100+ languages),
`laya-typed-decisions` (ModernBERT-large, 421M, tuned for typed-decision workflows). Self-hosted
only — no hosted API. `laya.serve` exposes `/v1/systemone` on the same wire protocol as Jev's
hosted API, with a schema-identical answer payload, so an existing Jev client (the README names
the Haskell client `hs-jev`) only needs its `baseUrl` repointed.

The README's own caveat, worth stating plainly: **"Jev figures are third-party published, never
measured here (no TypeSafe API access)."** Every Laya number in its own comparison table comes
from `Router().predict(...)` actually running; every Jev number is someone else's publication, not
a controlled A/B.

`subject: harness`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no [README][laya] (self-hosted, single-process serving; no documented multi-writer store) | no data [README][laya] (a self-hosted HTTP server; no cluster/sync deployment documented) | yes [README][laya] (three Hugging Face checkpoints, unpinned by default (`LAYA_REVISION` and per-checkpoint SHA-256 maps allow pinning), deterministic forward pass, no LLM generation step) | yes [README][laya] (a `Router` swaps checkpoints per request; a JS/TS SDK and third-party projects like `stuntd` train new heads on the frozen encoder) | yes [HF org][laya-hf] (checkpoints are commit-addressable Hugging Face repos; `laya` and `laya-multilingual` carry no Hub tags as of 2026-09-30, and the README's quickstart loads `main` by default — `LAYA_REVISION` and per-checkpoint SHA-256 maps allow pinning) | partial [README][laya] (returns calibrated probabilities and usage counts per call, but its own Jev comparisons are explicitly unmeasured, not an audit trail) |

`scored 2026-09-30`

## Vega (Nandakishor M)

**Repo**: [NandhaKishorM/vegaml][vegaml] | **License**: Apache-2.0 (confirmed against `LICENSE`) |
**Stars**: 301 / 36 forks, created 2026-10-09, pushed 2026-11-09 (`gh api`, 2026-11-11)

Vega is the architecture Laya's own author moved to next, documented in a companion paper,
"From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities"
(Nandakishor M and Anjali M; Preprints.org, DOI `10.20944/preprints202611.0781.v1`, posted
2026-11-09, CC BY 4.0 — plain text, not linked: the host's Akamai bot-check returns 403 to both a
plain fetch and lychee, on two separate checks; read via `polyfetch` headed/patchright 2026-11-11).
Where Laya is one model that answers directly, Vega freezes an
instruction-tuned LLM as a **reader** and trains a separate, tiny **engine** (14M–31M parameters)
on the reader's hidden states: each answer option becomes a Gaussian well in a learned
64-dimensional energy landscape, the question "drops a particle" with an initial position and
momentum, and the answer is read from Boltzmann occupancy along a damped trajectory — a physics
readout, not a classification head.

Per the `vegaml` package itself (PyPI and the GitHub repo above, same author): the default
**vega-U** configuration is one 14.3M-parameter engine shared across frozen readers from 0.8B to
27B (Qwen3.5-0.8B/4B, Qwen3.8-27B, `gemma-3-1b-it` named on the package page), with new readers
attachable by "a closed-form port fit on unlabelled text," no retraining of the engine itself. An
earlier, simpler release — "classic vega" — shipped two fixed-size checkpoints instead of the
frozen-reader design: **0.8B and 4B**, each the engine trained jointly with its own backbone
(confirmed in the README's own comparison table; this corrects the lead for this entry, which
rounded the smaller size to "0.88B"). Serving: `vegaml[serve]` runs `vegaml-serve`, exposing `POST
/v1/decide` — a different path from the `/v1/systemone` convention Laya, Microsoft Foundry,
Strands Decider, and Unsloth's local server use elsewhere in this doc (§ Train your own and
§ Serving without training, below).

**Dropped**: this entry's lead — a social post — claimed Vega's wins were measured against "hosted
Jev 1.13.0." Jev and TypeSafe are named nowhere in the preprint's own abstract, the `vegaml` PyPI
page, or its GitHub README; the only named comparison in any of the three is to CWMI (Sharma et
al., 2025). This corpus found no first-party Jev comparison for Vega and does not repeat the
claim.

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it
could change an open cell in the rubric's evidence census; this entry doesn't, so none is added
here.

## kev (jaredpalmer)

**Repo**: [jaredpalmer/kev][kev] | **License**: Apache-2.0 (confirmed against `LICENSE`) |
**Stars**: 7,997 / 505 forks, pushed 2026-09-29 (`gh api`, 2026-09-30)

A family of decision models on Qwen3.5/Qwen3.8 (0.8B, 4B, 9B, 27B) you can run pretrained or
train yourself. Its API matches TypeSafe's System One, so the TypeSafe Python SDK works against a
local Kev server unchanged (`base_url` repoint only). Unlike Laya, kev **ran Jev itself** on its
own development sets (a `Jev | Hosted | 0.857 / –` row in its comparison table — the README
states Jev was only run on the development sets, never the held-out test sets) — but
hedges the comparison in its own words: **"We don't know what Jev was trained on, so this isn't a
controlled comparison of the two architectures."** On "new sources" (data Kev never trained on),
Kev-27B lands within a point of Jev (0.851 vs 0.857) and Kev-4B/9B within four points. Release
weights ship with SHA-256 checksums and a frozen eval-suite dataset on Hugging Face
(`jaredpalmer/kev-suites`); a `kev-finetune` coding-agent skill runs an end-to-end fine-tune on
Modal from your own labelled examples (about $1/run on an H100 for Kev-4B).

`subject: harness`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no [README][kev] (self-hosted single server; no documented multi-writer semantics) | no data [README][kev] (self-hosted HTTP server; scale-to-zero deploy is one endpoint, not a cluster) | yes [README][kev] (SHA-256-checksummed release weights, a frozen eval-suite dataset, and model cards with the full training recipe per size) | yes [README][kev] (`kev-finetune` skill fine-tunes any released checkpoint on your own data, fits a new temperature, and deploys) | yes [HF org][kev-hf] (Hub tags keep earlier checkpoint versions; GitHub releases carry checksummed weights) | partial [README][kev] (returns calibrated probabilities per typed question and reports Brier scores against held-out sets; no per-answer citation mechanism) |

`scored 2026-09-30`

## Train your own: Unsloth decision-model training

**First-party**: [release v0.1.904-beta][unsloth-release-0.1.904] · [training
guide][unsloth-decision-guide] · [example notebook][unsloth-decision-notebook] · [local serving
docs][unsloth-decision-laya-serving] · [dataset: LocalLLaMA/typed-decisions][typed-decisions-dataset]

Not a new decision-model architecture but a **training path**: Unsloth's v0.1.904-beta release
(2026-10-07, titled "Train your own Decision model") adds two classes, `FastDecisionModel` and
`DecisionTrainer`, that turn an ordinary base LLM into a Jev-style typed-decision model. Per the
guide's own framing: "A small head, the same design as Cloudflare's Clef [above], looks at the
LLM's output over each question and option" — the same joint-schema-head pattern Cloudflare's own
Clef cards describe ([system-1-decision-models-landscape.md § Cloudflare Clef](system-1-decision-models-landscape.md#cloudflare-clef-workers-ai)), built generically over whichever base the user
fine-tunes rather than Cloudflare's fixed Qwen3.8-27B/Qwen3.5-9B pair. Supported bases per the
guide: Qwen3.5 (0.8B/2B/4B), Qwen3.8, Llama 3.2 3B, and Gemma 4 E4B ("other LLMs that Unsloth can
fine-tune should work the same way").

**Method (documented, notebook + release)**: the example notebook
([`Qwen3_5_(4B)-Decision.ipynb`][unsloth-decision-notebook]) loads `unsloth/Qwen3.5-4B`
4-bit-quantized (`load_in_4bit = True`) with LoRA adapters (`r = 16`, `lora_alpha = 16`) — the
release notes label this combination "QLoRA" ("Train any text or vision LLM as a Jev-style
decision model using QLoRA"), though the notebook's own text never uses that word, only "LoRA
adapters" and "4 bit quantization." `DecisionTrainer(model=model, processing_class=tokenizer,
train_dataset=train_items, eval_dataset=eval_items, args=TrainingArguments(...))` trains the new
decision head and LoRA weights together on `LocalLLaMA/typed-decisions`
(`state`/`questions`/`gold` rows); a quick run (`max_steps = 60`) is swapped for a full run
(`num_train_epochs = 2`, `max_steps` removed) for production fine-tunes.
`FastDecisionModel.predict(model, tokenizer, state, questions)` takes the same
`state`/`questions`/`criteria` shape as Clef and Jev (`noul` takes no criteria; `choice` takes a
dict of option names to descriptions; `score` takes an ordered list of levels) and returns an
`answer` plus a `probabilities` dict per question. `FastDecisionModel.calibrate(model, tokenizer,
eval_items)` fits a temperature so that, per the notebook, "an answer given with 90% confidence is
right about 90% of the time," reporting an `ece` (calibration error) score.

**Reported numbers — two different runs, kept separate**: the notebook's own quick run reports
"about 30% accuracy" before training, "75% to 78%" on the test split after 60 steps, and "80% to
84% held-out accuracy and an `ece` of 0.02 to 0.06"; a full 70-step/2-epoch run reaches 78% test
accuracy in 25 minutes on an A100. The separate training guide reports a different, larger
3,000-row test (2,000 `typed-decisions` rows plus 500 each from BANKING77 and CLINC150) across
five base models: Qwen3.5-0.8B (36%→73% on typed-decisions, 78% held-out, 4GB VRAM, 42 min),
Qwen3.5-2B (33%→78%, 81% held-out, 8GB, 40 min), Llama 3.2 3B (79% held-out, 4.1GB, 30 min), Gemma
4 E4B (77% held-out, 14.4GB, 49 min), and a fine-tuned Laya checkpoint (77% held-out, 2.5GB, 10
min) — plus a separate quick-try figure for Qwen3.5-4B, "76% in 10 minutes on an L4" at `max_steps
= 60`. Treat the notebook's and the guide's numbers as different runs on different data, not one
result restated.

**Dataset (documented)**: [`LocalLLaMA/typed-decisions`][typed-decisions-dataset] is
Apache-2.0-licensed and tagged `Synthetic` (no prose on the card states its generation method). It
has 5 configs — `agent_trace_observability`, `customer_service`, `invoice_processing`,
`security_incidents`, and the combined `all` — with each of the four workflow configs split 300
train / 100 test rows (confirmed per-config via the Hugging Face Datasets Server API, 2026-10-11);
`all` combines them into 1,200 train / 400 test rows (1.6k total), matching the card's own "all
(1.6k rows)" label.

**Serving the trained model (documented)**: `UNSLOTH_SYSTEMONE_MODEL=/path/to/merged/model
unsloth studio -H 0.0.0.0 -p 8888` serves a fine-tuned model behind the same local
TypeSafe-compatible endpoint Unsloth already exposes for Laya (above): `POST
http://localhost:8888/v1/systemone`, `model` resolving to `laya`/`default`/`jev-latest` (or a
specific checkpoint name such as `laya-multilingual`), and the `typesafe-sdk` Python client
pointed at it via `TYPESAFE_BASE_URL=http://localhost:8888` — the fourth distinct
`/v1/systemone`-path server in this doc, after Laya's own server, Microsoft Foundry's hosted one,
and the sglang PR serving Cloudflare's Clef ([system-1-decision-models-landscape.md § Cloudflare Clef](system-1-decision-models-landscape.md#cloudflare-clef-workers-ai)). The docs flag one migration
caveat verbatim: "`confidence` uses a different formula [from Jev's], so a threshold tuned on Jev
won't transfer; threshold on `probabilities` instead." A link inside the notebook's own closing
cell — "read our guide" at the path `docs/models/decision-model-training` — 404s (checked
2026-10-11: "The URL `models/decision-model-training` does not exist"); the guide cited above
(`/docs/basics/train-your-own-decision-model-with-unsloth`) is the page that actually exists.

**License (observed, three different licenses in one project)**: the `unslothai/unsloth`
repository's root `LICENSE` is Apache-2.0 (confirmed by fetching its content via `gh api`,
2026-10-11); the Decision API server lives under `studio/`, whose own `studio/LICENSE.AGPL-3.0`
file is the GNU AGPLv3 (confirmed the same way) — so the training library and the local serving
app it ships carry different copyleft terms. The example notebook carries a third, separate
license: its own first markdown cell states "This notebook is licensed [LGPL-3.0]."

No rubric row: this is a training path layered on an existing serving app (Laya's own server,
scored above) and existing base models, not a new decision-model architecture of its own — the
same reasoning this doc already applies to pg-jev.

## Serving without training: Hugging Face `transformers serve` and Ollama

Two more first-party `/v1/systemone` servers surfaced during this batch (checked 2026-11-11),
beyond the four the Unsloth section above counted as of 2026-10-11 (Laya's own server, Microsoft
Foundry's hosted one, the sglang PR serving Cloudflare's Clef, and Unsloth's local server):

- **Hugging Face `transformers serve`** (documented) — the `main`/unreleased docs for the
  `transformers serve` CLI list `/v1/systemone` as a REST endpoint alongside `/v1/chat/completions`
  and the rest: "`/v1/systemone` answers typed questions (choice, score, yes/no) with a probability
  for every allowed answer." Its own worked example sends `model: "Qwen/Qwen2.5-1.5B-Instruct"` — an
  ordinary chat-template LLM with no decision-head training — and the docs state plainly: "The
  model scores the allowed answers without generating text, in one forward pass per prompt." That
  makes it **training-free** in the same sense as AnyJev's `Decider`/`L0` mode above (§ AnyJev):
  neither needs a purpose-trained checkpoint; both read option-logit probabilities off a stock
  model's own distribution. **Version gate**: this endpoint is absent from the latest tagged
  release's docs (`v5.14.0`, checked 2026-11-11 — only `/v1/chat/completions`, `/v1/completions`,
  `/v1/responses`, `/v1/audio/transcriptions`, `/v1/models`, and `/load_model` are listed there); it
  exists only on the `main` branch's docs as of this check, so treat it as unreleased, not shipped.
- **Ollama** (documented, Ollama's own 2026-09-29 blog post) — "This new API is available as of
  Ollama 0.35 by using the new `/v1/systemone` endpoint," shipped with two named decision models:
  **nimble**, a 9B open-source model from Bespoke Labs, and **tev1**/**tev1:0.8b**, 4B and 0.8B
  models from Together AI — the same Tev1 recipe this doc's § Domain example: BioDecision-4B
  already credits to Together AI, below. Ollama reports Nimble 9B averaging 91 ms per decision on
  an M5 Max MacBook Pro. (`edgextract`, § Tools built on Jev below, calls this same endpoint with
  `tev1` as its default local decision model.)

No rubric row for either: both are serving paths over existing models (one training-free, one
Ollama's own packaging), not new decision-model architectures — the same reasoning this doc
already applies to pg-jev.

### Typed decisions from a stock model (added 2026-12-16)

Two small projects skip the decision model. They list the allowed answers, let an ordinary LLM read the input, and
turn the probabilities of its next token into a probability per answer.

- **Benefit:** a typed answer with probabilities from a model you already run, with no training. Run locally, no data
  leaves your machine.
- [open-alternative-jev][oaj] (ikermoel, Apache-2.0, last push 2026-09-25) is a Python library that asks several
  questions in one pass. On the synthetic typed-decisions benchmark, stock Qwen3.6-27B scored 73.7% against 72.7%
  for `jev-1.13.0`. The author calls that gap noise, and the Jev row was measured by the benchmark's authors. The
  clearer difference is in the probabilities, whose distance from the reference answers (Kullback–Leibler
  divergence) is 0.27 against 1.44. Accuracy collapses below 2B parameters, and it has no server.
- [choosekit][choosekit] (NotXf1le, Apache-2.0, last push 2026-11-06) does this in TypeScript and as an MCP server
  over llama.cpp, Ollama or OpenRouter (which sends the prompt out). In [its own run][choosekit-bench] on 1,000
  SuperGPQA questions, Jev 1.13 scored 53.6%. Of nine stock models called through OpenRouter only Kimi K3 did
  better (59.3%), at about 26 times the cost per decision. Its README says the probabilities are not
  calibrated estimates of being right.
- **Possible synergy, our idea:** a local backend for Jev tools such as [jev-cli][jev-cli], whose `-P local` switch
  already accepts Jev-compatible servers such as Laya. Neither project speaks that API yet.

## CLM / CLM-8B (Contrastive-LM)

**Repo**: [Contrastive-LM/CLM][clm] | **License**: Apache-2.0, code and weights (confirmed against
`LICENSE`; weights on [Hugging Face][clm-hf]) | **Stars**: 2,565 / 223 forks, pushed 2026-09-24
(`gh api`, 2026-09-30)

A "Contrastive Language Model" — a System-1 model trained with a contrastive objective that
connects states and actions, served behind a TypeSafe-compatible API. CLM-8B runs its encoder as
a stock `Qwen/Qwen3-8B` pooling server (via `vllm serve`) and downloads a separate, small (~75 MB)
"reference head" on first run; states and actions are embedded independently and cached, which is
what the README credits for its serving speed. Per the README, the head is pre-trained on 60M
Nemotron Q&A pairs, mid-trained on 30M synthetic hard negatives, and post-trained on 1M agentic
trajectories. Self-reported: on par with Jev across computer-use, gaming, and tool-calling tasks
at up to 9× lower latency, and — with lightweight fine-tuning — a new verifier SOTA on
Terminal-Bench 2.1 (87.6%) and DeepSWE (81.6%). **Correction to the plan's lead**: a social post
credited Stanford and NVIDIA for this work; neither institution appears in the README, its
citation block (seven individual co-author names, no affiliations given), or the license file — that
credit is unconfirmed and is dropped here rather than repeated.

`subject: harness`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no [README][clm] (self-hosted encoder + head server; no multi-writer store) | no data [README][clm] (two local server processes — a pooling encoder and the CLM API — not a documented multi-node deployment) | partial [README][clm] (the 8B checkpoint and code are Apache-2.0 and versioned on Hugging Face, but the 60M/30M/1M training corpora are described, not released, so the training pipeline itself can't be rebuilt) | yes [README][clm] (a documented fine-tuning path onto agentic coding verifiers reaches a new reported SOTA) | yes [HF][clm-hf] (weights are a versioned Hugging Face repo) | partial [README][clm] (usage/latency are reported per call; benchmark numbers are the project's own, not independently replicated) |

`scored 2026-09-30`

## GLiNER2.5-Decide (Fastino Labs)

**First-party**: [Fastino's own announcement][gliner-blog] · [HF model card][gliner-hf] |
**License**: Apache 2.0 (per the announcement and model card)

A 340M-parameter open-weight, encoder-based decision model with a constrained decoder for jointly
answering a set of typed, schema-defined questions in one pass — aimed at the high-frequency
judgment calls inside an agent pipeline (routing, triage, tool selection, guardrails). It runs on
CPU (Fastino reports p50 167.3 ms at batch size 1/64 tokens on a 48-vCPU Intel Xeon Platinum
8581C) and is deployable air-gapped. Fastino's own "Fast Decisions" internal benchmark reports
GLiNER2.5-Decide leading with a 60.1% average across 17 datasets, ahead of JevK5 (57.5%), SemIf
(56.4%), GLiFormer (49.0%), and Laya (46.6%) — with Fastino's **own** caveat quoted verbatim:
**"This is an internal benchmark, not JevBench, and JevK5 is an open reproduction rather than
TypeSafe's Jev."** No training-data statement is given in either source.

`subject: harness`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| no [blog][gliner-blog] (a self-hosted or single-endpoint model; no shared-store semantics described) | partial [blog][gliner-blog] (a hosted inference API at `agent.fastino.ai` exists alongside self-hosting; no cluster/sync protocol documented for the open weights themselves) | no data [blog][gliner-blog] (no training-data source is stated in the announcement or model card) | yes [blog][gliner-blog] (an encoder architecture explicitly framed as easy to fine-tune for new schemas) | yes [HF][gliner-hf] (a versioned Hugging Face model repo) | partial [blog][gliner-blog] (returns probabilities, confidence, and constraint-feasibility metadata per answer; the vendor's own benchmark is not third-party audited) |

`scored 2026-09-30`

## RuVector (ruvnet)

**Repo**: [ruvnet/RuVector][ruvector] | **License**: MIT (confirmed against `LICENSE`) |
**Stars**: 4,528 / 607 forks, created 2025-11-19, pushed 2026-09-30 (`gh api`, 2026-09-30)

RuVector predates this batch — it is a Rust-native vector-DB and agent-memory substrate ("Git for
Agent Memory" territory alongside the same author's [AgentiCow][agenticow], already cross-linked
from [agent-frameworks-infrastructure-landscape.md][agenticow-xref]) that added a Jev-compatible
decision layer. That layer, `@ruvector/typesafe`, is a **separate package** — installing the root
`ruvector` package does not enable it. It turns text into typed `choice`/`score`/`noul` decisions
using local embeddings and native decision heads (with a WASM fallback) and can serve a
Jev-compatible HTTP API. **Correction to the plan's lead**: the vs-Jev figures are not only "from
an ad" — they are in RuVector's own README: on a documented 150-ticket test split, its local ONNX
decision engine reports 4–10 ms p95 latency at 77.3–84.0% department accuracy, against a Jev
replay reference at 231 ms p95 and 85.3% accuracy. The README states its own limits plainly:
these are "workload-specific measurements, not a universal speed or quality guarantee," and "the
default hash embedder is a test double... not calibrated for production decisions."

`subject: harness`

| Shared | Distributed | Reproducible | Adaptable | Versionable | Traceable |
|---|---|---|---|---|---|
| partial [README][ruvector] ("optional shared memory" is named as a feature of the broader RuVector substrate; the decision layer itself is single-process) | no [README][ruvector] (an embedded, local-first store; no cluster/remote deployment for the decision layer) | partial [README][ruvector] (local ONNX inference is deterministic, but the default embedder is explicitly a test double, and the production embedding model is left to the integrator) | yes [README][ruvector] (supports labeled examples, evaluation, and a Jev-compatible HTTP server as an alternate serving mode) | no data [README][ruvector] (no snapshot/rollback documented specifically for the decision layer, as distinct from the memory store's own lifecycle controls) | partial [README][ruvector] (reports confidence and abstention per decision; the vs-Jev numbers are self-reported on one documented split, not independently verified) |

`scored 2026-09-30`

## Domain example: BioDecision-4B

[`lighteternal/biodecision-tev1-4b`][biodecision] (and a `-lora-v1.1` variant) on Hugging Face: a
Qwen3.5-4B model with a LoRA fine-tune using the Tev1 recipe (credited to Together AI on the model
card) and Jev's typed decision format, returning calibrated per-answer probabilities for
biomedical multiple-choice/yes-no/score questions in one pass. **Correction to the plan's lead**:
the model card does not claim to be "the first open System-1 model for biomedicine" — that framing
is dropped. The card's own license is research-only use, and it states explicitly it is **not
validated for patient care**. One line only, per this batch's scope — no rubric.

## Drex (Nace.AI)

**Repo**: [nace-ai/drex-decision-models][drex-gh] | **License**: Apache-2.0 for the runtime/docs
repo itself (confirmed against `LICENSE`) — the model weights carry their own, different licenses,
below | **Stars**: 136 / 20 forks, created 2026-10-09, pushed 2026-11-09 (`gh api`, 2026-11-11)

**First-party**: [technical report, arXiv:2611.07854][drex-paper] · [Hugging Face org][drex-hf] ·
[product page][drex-product]

Nace.AI's "Towards Foundation Decision Models: Drex" (Dhankhar, Amantay, Datbayev, Akhmetov, Shah,
Ubaidullayev, Saparkhan, Baha, and Saparov; submitted 2026-11-05, revised 2026-11-09) introduces a
family of four decision models, 8B–35B parameters, that read a state plus caller-supplied options
and return a probability distribution over them in one pass, with no autoregressive decoding. Per
the abstract (documented, verbatim): the flagship, Max, "sets a new state of the art among the
decision models we compare" on what the paper calls "Decision Index 0.4.1" — "67.52 on the public
suite vs. 60.70 for Jev 1.14.0." That index
is edition 0.4.1 (2026-10-21) of the community-run Hugging Face Space
[`multimodalart/jev-decision-index`][decision-index-space]: its data of 2026-12-12 shows the same two public
scores. The public suite no longer counts there, though. On the private tests that set the ranking, Drex Max
scores 66.60 vs Jev's 60.24, Drex v2.0 52.76 and Drex v1.5 45.78 (read 2026-12-17). That confirms the lead
over Jev, but Max is not the top of that board: 54 models rank above it. **Not** the
Artificial Analysis Decision Index tracked above. Drex was not on that one on 2026-10-15; its
[v2.1][aa-decision-index] now lists Drex Max v2 well above Jev 1.14 and Drex 2.0 below it
(read 2026-12-17; on 2026-12-23 both still hold, and Drex Max v2 is also above the newer Jev 1.16).

**License and openness (observed, mixed within the family)**: the abstract states "All four models
are open source," which this corpus does not repeat as a blanket claim. The
`nace-ai/drex-decision-models` GitHub repo (runtime, docs, and model pages) is Apache-2.0 for its
own code, confirmed against its `LICENSE` file — that covers the runtime, not the weights. The
vendor's own product page (`nace.ai/drex`, fetched 2026-11-11) states the flagship, Drex Max, has
"No open weights." Drex 2.0 (35B total parameters, ~3B active per token, a mixture-of-experts build
on `Qwen/Qwen3.6-35B-A3B` with a **Kev pointer head** — see § kev above) is the open-weight
release; its Hugging Face model card gives the weights' own license as a custom **"NACE AI OPEN
RAIL-M LICENSE (MODIFIED)"** (confirmed by fetching that model repo's own `LICENSE` file): a
modified Open RAIL-M grant, "freely accessible to downstream users, including for commercial use,
by individuals and smaller organizations below the thresholds in Attachment A" — not an OSI
license, despite the code repo's separate Apache-2.0 tag. A different checkpoint in the same
family, `drex-dlm` (built on `nvidia/Efficient-DLM-8B`), carries yet another license,
`cc-by-nc-4.0` (non-commercial only), per its own Hugging Face tags. Thirty-six model repos are
public under the `nace-ai` Hugging Face org as of 2026-11-11 (checked via the Hugging Face API),
spanning the Drex family, GGUF/MLX quantizations, and unrelated base-model ports.

**Benchmark (self-reported, vendor's own product page, fetched 2026-11-11)**: on a *different*
pair of benchmarks the page names "Decision Bench" and "DecideBench" — not the paper's "Decision
Index 0.4.1" above, stated as found rather than reconciled — Drex Max leads Jev 1.14 on Decision
Bench (94.2 vs. 92.3) and DecideBench-item (99.0 vs. 98.0) at lower median latency (172 ms vs.
196 ms) and lower cost ($0.03 vs. $0.042 per 1,000 decisions); Jev 1.14 leads on MMLU-Pro (82.1 vs.
75.2) and HLE (19.4 vs. 18.2). Against two frontier LLMs the same page shows "for reference" and
states are "not scored on the Public Decision Index" (GPT-6 Sol, Claude Opus 5.5), Drex Max is far
cheaper and faster but trails on JevBench (93.9 vs. 99.1/100.0) and general knowledge (MMLU-Pro
75.2 vs. 93.0/94.0).

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census; this entry doesn't, so none is added here.

## Tools built on Jev

Eight projects call Jev (or an alternative decision model) as one step in a larger tool. Five have
their own home elsewhere in this corpus and this section only points to them; pg-jev, OntoSmith,
and edgextract have none yet, so their full entries live here.

- **abide** (coldteadotai) — asks Jev one question per AGENTS.md rule on every coding-agent edit or
  turn and has the agent repair a break. See
  [CC-community-tooling-landscape.md § abide][abide-home].
- **jev-ultrafast** (browser-use) — a browser agent whose action-selection loop is a Jev decision
  per step instead of an LLM generating an action. See
  [CC-web-scraping-plugins-analysis.md § Alternative MCP Options][jevultrafast-home] (MCP = Model Context Protocol).
- **jevgrep** (dzhng) — a code-search CLI that uses Jev to judge file/declaration relevance to a
  natural-language question. See [CC-code-tooling-landscape.md § jevgrep][jevgrep-home].
- **typesafe-computer-use** (awlevin) — a macOS computer-use agent whose per-step
  action-selection loop asks the real, hosted TypeSafe Jev model three `Choice` questions (action
  kind, item, site). See [system-1-decision-models-landscape.md § Tool-call gating](system-1-decision-models-landscape.md#3-tool-call-gating).
- **jev-desktop** (vercel-labs/agent-desktop), **removed** — a skill in the agent-desktop repo that drove a
  desktop app from one plain-language goal through TypeSafe's hosted Jev, "without ever reading the
  accessibility tree" in the agent's own context; it needed a repo clone and a `TYPESAFE_API_KEY`.
  Release v1.4.1 (2026-12-09) removed the skill and its scripts and put a decision-models guide in the
  project docs in their place ([commit][agentdesktop-jev-removal], read 2027-01-02). See
  [web-scraping-extraction-landscape.md § Accessibility-tree page representation][agentdesktop-home].
- **pg-jev** (realZachi) — **Repo**: [realZachi/pg-jev][pg-jev] | **License**: PostgreSQL License
  (confirmed against `LICENSE`; GitHub's license detector reports `NOASSERTION` — the file matches
  the [OSI's PostgreSQL License template][osi-pgl] with its `$ORGANISATION` placeholder generalized
  to "the copyright holders" rather than a bespoke or missing license, and the README's own badge
  reads "license-PostgreSQL") | **Stars**: 976, created 2026-09-17, pushed
  2026-10-03, one release `v0.2.1` (2026-10-03) (`gh api`, 2026-10-06). A PostgreSQL extension
  (`CREATE EXTENSION jev CASCADE`) that exposes `jev()`/`jev_prob()`/`jev_choice()`/`jev_score()` as
  ordinary SQL functions, so a plain-language condition composes with `WHERE`, `JOIN`, `GROUP BY`
  and `ORDER BY`. Per its README: it batches 20 rows into one shared Jev `state` with one typed
  question per row (batches of 40/80 rows measured 92–98%/77–94% correct against ground truth,
  vs. 100% at 20), caches answers per row/question for the backend session, and needs PostgreSQL
  14–17 with `plpython3u` and superuser — so it does not run on Supabase, Neon, or RDS. Ships an
  agent skill (`npx skills add realZachi/pg-jev`) that the README names as installable by "Claude
  Code, Codex, Cursor or any other skill-aware agent." This page is pg-jev's home in the corpus, not
  a placeholder. No rubric row: it is a SQL wrapper around Jev's existing decision-model API, not a
  new decision-model architecture, so it cannot bear on any open rubric cell (gap-driven scoring,
  plan 0011 row O1).

- **OntoSmith** (Dongbumlee) — **Repo**: [Dongbumlee/ontosmith][ontosmith] | **License**: MIT
  (confirmed against `LICENSE`) | **Stars**: 369 / 38 forks, created 2026-10-22, pushed
  2026-12-29, latest release `v0.2.4` (2026-12-29) (`gh api`, 2026-12-29). An ontology-driven knowledge-graph builder: a human approves a
  typed schema (entity/relation types with definitions and boundary examples) up front, then
  "models propose, Jev judges, only judged facts are written" — every written triple keeps its
  evidence span and provenance. Per its own CLI output, the judge's score (`p_true`) is explicitly
  "a score to sort and threshold by, not a calibrated probability" — the README's own hedge against
  reading it as Jev's calibrated output directly. Needs Neo4j for a live build;
  `profile`/`inspect`/`validate` run keyless against shipped example artefacts. This page is
  OntoSmith's home in the corpus, not a placeholder. No rubric row: an application of an existing
  decision model, not a new architecture (gap-driven scoring, plan 0011 row O1).

- **edgextract** (raphaelmansuy) — **Repo**: [raphaelmansuy/edgextract][edgextract] |
  **License**: Apache-2.0 (confirmed against `LICENSE`) | **Stars**: 143 / 14 forks, created
  2026-10-03, pushed 2026-11-01 (`gh api`, 2026-11-11). Turns markdown into a knowledge graph under
  a YAML ontology the caller writes: "Your code proposes names. Your ontology says which kinds and
  links are legal. A small local decision model answers one closed yes-or-no question at a time."
  Every candidate name and link goes to Ollama's `POST /v1/systemone` (§ Serving without training,
  above). Its own "Honest limits" section states the library's default model is `nimble` (Bespoke
  Labs' 9B model, § Serving without training above); the quickstart and its published CoNLL04 run
  below both pass `tev1` explicitly — the same Together AI Tev1 recipe this doc's § Domain example:
  BioDecision-4B already covers, not a separate decision model. A caller-set cutoff keeps,
  queues for review, or drops each answer. Its own zero-shot CoNLL04 comparison (288 test
  sentences) reports, against a chat model prompted for JSON (Mistral Small) on the same unseen
  sentences: comparable name-F1 (0.690 vs. 0.643) and higher links-F1 (0.388 vs. 0.330), while the
  README's own prose separately states "the closed decision keeps far fewer wrong links than the
  chat model (links precision 0.41 against 0.27; 218 wrong links kept against 504)." Its own
  "Honest limits" section states plainly: "We do not claim anything about hosted-Jev calibration."
  A browser build (Rust compiled to WASM) runs the same pipeline client-side against a WebGPU ONNX
  build of Tev1. This page is edgextract's home in the corpus, not a placeholder. No rubric row: an
  application of an existing decision model, not a new architecture (gap-driven scoring, plan 0011
  row O1).

**What these tools share (added 2026-12-16).** In the ones worth copying, code owns the action and the model only
answers typed questions. The variants differ in when they ask, and each is described where it belongs:

| Concept | Benefit | Example |
|---|---|---|
| Fixed floor, model optional | Protection survives an outage | pi-warden, [guardrails](system-1-decision-models-landscape.md#2-guardrails-block--grant) |
| Ask on partial input | Act early without acting on half a command | jev-voice-browser, [confidence gate](system-1-decision-models-landscape.md#6-confidence-gate-act--confirm--human-in-the-loop-escalation) |
| Ask once per turn | Pick the model before the work starts | jev-router, [model routing](system-1-decision-models-landscape.md#1-model-routing) |
| Ask per event or on read | Stale memories are marked, never rewritten | invalidate, [memory lens](../../cc-community/CC-memory-tooling-landscape.md#memory-taxonomy) |
| Check the `state` first | Avoids confident wrong answers | Jev Capability Atlas, [when it fits](../infrastructure/jev-analysis.md#an-independent-map-of-the-boundary-added-2026-12-16) |
| No decision model at all | Local, nothing to train | open-alternative-jev, choosekit, [above](#typed-decisions-from-a-stock-model-added-2026-12-16) |

One more pairing is our idea, not something built: [patdown][patdown] checks prose rules from a markdown file in CI, and
abide checks AGENTS.md rules during the agent's turn, so one rule file could serve both.

Trajectory: every project in this table was created between 2026-09-16 and 2026-09-19. pi-warden, jev-cli and
jev-voice-browser were still updated in December and choosekit in November; jev-router, invalidate, patdown, the atlas and
open-alternative-jev have had no commit since September.

**Community catalogs.** Three CC0-licensed awesome lists track decision models and the Jev ecosystem and are
useful discovery sources for this section. Treat their entries as leads to verify, not evidence:

- [AnotiaWang/awesome-decision-models][awesome-dm] — 789 stars (`gh api`, 2026-12-16); not tied to one vendor, with
  sections for hosted APIs, open models, inference techniques, runtimes, benchmarks and papers. The
  31 names this corpus lacked are covered [below](#more-open-decision-models-compared-on-two-community-boards).
- [cobanov/awesome-jev][awesome-jev-cobanov] — 605 stars (`gh api`, 2026-12-16); per its README the
  catalog reached 155 entries after "20 source-reviewed integrations", grouped into provider,
  framework, browser/computer-use, context/compaction and evaluation sections. MrJev/awesome-jev-1
  is a stale fork of it (pushed 2026-09-20 only).
- [MrJev/awesome-jev][awesome-jev-mrjev] — 22 stars; its README states "724 entries · every one
  checked to actually call Jev" (read 2026-12-16), sets a written bar (Jev central, 10+ stars, it runs) and says it
  "is not affiliated with or endorsed by TypeSafe AI." Adds two tables found nowhere else: "What
  We Found Running These" (issues its maintainers report from running tools in containers) and "Running Without Jev" (which tools accept a
  non-Jev endpoint, checked by the maintainers). The account behind it (MrJev, created
  2026-09-18) does not say who runs it, and neither does its website; 17 of its 18 public repos are forks.

## Also found: JevK5 and SemIf

Two more independent, open-weight Jev alternatives turned up first-party sources during this
batch (neither was in the original lead list); light treatment only, per this batch's scope.

- **JevK5** — **Repo**: [allebee/jevk5][jevk5] | **License**: Apache-2.0 (confirmed against
  `LICENSE`; weights and code) | **Stars**: 126, pushed 2026-09-28 (`gh api`, 2026-09-30). An
  independent open-weight alternative (Qwen3.5-4B/9B plus a distilled LoRA, merged), explicitly
  "not affiliated with TypeSafe AI." On the third-party [JevBench v1.4][jevbench] leaderboard it
  ranked second of 76 systems in v1.4; in v1.4.2.2 (95 systems) it ranks fifth (62.04 vs. Jev 1.13.0's 63.29), and the
  second-ranked Plumb-4B (crh225) is built on JevK5 v0.2 plus a LoRA (README checked 2026-11-22).
  In v1.6.1, JevK5 v0.3 is 25th of the ranked open models (64.21 vs. 77.13 for Jev 1.13.0; read 2026-12-17);
  that version scores differently, so the wider gap doesn't mean JevK5 got worse.
  (`ngrok-adhoc/jevk5` is a same-day fork of this repo, not a second independent project.)
- **SemIf** (formerly OpenJev) — **Repo**: [TheoLeeCJ/SemIf-OpenJev][semif] | **License**: MIT
  (confirmed against `LICENSE`) | **Stars**: 4,602, pushed 2026-09-23 (`gh api`, 2026-09-30). An
  independent research project that reproduces Jev's **interface pattern** (typed decisions read
  directly as option-logit probabilities, no generation) with open models — explicitly "not
  affiliated with or endorsed by TypeSafe" and not a reproduction of Jev's own model or training.
  Multiple community backends (CUDA, Apple Silicon MLX/MPS, CPU via llama.cpp). The project
  spells its name **SemIf** (its repository and Fastino's announcement agree).

## More open decision models, compared on two community boards

The [awesome-decision-models][awesome-dm] catalogue listed 31 names this corpus lacked. All 31 were read at
their own repository or model card on 2026-12-17: 25 are in the table below, five are under
[Not included](#not-included), and one, Liquid AI's d1 (two new models), is in the
[d1 section](system-1-decision-models-landscape.md#d1-liquid-ai) of the sister doc.

**What counted as proven.** Most of these projects are under three months old and have few stars, so the
third pruning criterion was read this way: about 1,000 stars or a named independent user, or a published
measurement (with its task set and baseline) in which the model beats Jev or the best model of its size
already in this corpus, on accuracy or speed; for a task none of those cover, its own base model.

**The two boards.** Both are run by third parties, not by the model makers or by TypeSafe:

- **Community Decision Index 0.4.1** ([Space][decision-index-space], data of 2026-12-12, 383 scored models).
  The Full score is 60% private tests of the same skills and 40% private tasks from new domains. The public
  benchmarks are shown but no longer count, so that nobody can train on what is ranked. Models within 0.9
  points of the first in their group share a rank. Baselines (Full score): Jev 1.14 60.24, Kev 27B 59.56,
  9B v2 40.91, 4B 34.93, 0.8B 16.30; JevK5 9B 44.89, 4B 36.59; Laya 9.21.
- **JevBench v1.6.1** ([data][jevbench-v161], runs of 2026-10-02 to 2026-10-07). The table gives its
  Capability score: Jev 1.13.0 is at 77.13, Kev 27B 78.94, JevK5 v0.3 (4B) 64.21 and Laya's typed-decisions
  checkpoint 44.22. Older versions used another formula, so don't compare scores across versions.

**What the boards show:**

- **Public scores overstate most models, and small ones the most.** GS1-4B beats Jev on the public suite (68.97 vs 60.70) but trails
  it on the private new-domain tasks (31.10 vs 48.26). In the table below, only the 27B models from
  AutoTrust and StartLux beat Jev on those tasks. New-domain scores are on their own, lower scale (the board
  rescales them for the Full score), so compare them with Jev's new-domain score, not with public scores. NeoHorse 4B and Intern-Decision v1
  are exceptions: their public and Full scores are about equal.
- **At about 4B there are now much better options than Kev and JevK5.** StartLux, vev, GS1 and RSI-Jev have Full
  scores of about 50 to 55, vs 34.93 for Kev 4B and 36.59 for JevK5 4B.
- **Several cards quote only the public suite**, often from the maker's own run. Read "public" in the table as
  the weaker evidence.

"Own test" means the maker ran it. Licences come from each `LICENSE` file, or from the model card where
marked "(card)". Stars and scores were read on 2026-12-17.

| Model | Licence | Decision Index: Full / public | Other evidence, and its limits |
|---|---|---|---|
| **[AutoTrust][m-autotrust]** 9B to 35B | Apache-2.0 (card) | JEV-27B v1.1: **67.95** / 67.32; JEV-27B: 57.35 / 53.64; JEV-9B: 42.15 / 43.28 | JevBench: JEV-27B 73.86, GEV-26B 70.08 (17th open model). The first JEV-27B (repository name AutoTrust-Decider-Pro-27B) is trained on Jev's published outputs; own test 84.07 vs Jev 83.85, a margin too small to call |
| **[StartLux-Decision][m-startlux]** v1.1, 0.8B to 27B | Code Apache-2.0; **weights CC BY-NC 4.0** | 27B: **67.92** / 72.88; 9B: 58.07 / 69.98; 4B: 54.80 / 67.81; 0.8B: 28.88 / 53.79 | 1,836 stars. Best of this table at 4B and 9B, but no commercial use of the weights without a separate licence. [Paper][m-startlux-paper] |
| **[Standard One][m-standard]** 3B to 35B | 8B: Apache-2.0 | 35B: 60.14 / 66.26 (shares Jev's rank); 8B: 42.93 / 57.40; 3B: 39.79 / 58.08 | JevBench: 8B 58.41. Its card reports that the 8B loses to Jev on hard items (54.95% vs 72.07%) and wins on matching stated probabilities (81.18% vs 72.97%) |
| **[span-02][m-span]** 26B mixture-of-experts | Apache-2.0 (card; links the Gemma 4 terms) | 59.07 / 63.62 | 33 ms median on the board's hardware vs 135 ms for Kev 27B at a similar score (Jev's 196 ms includes the network). Slow tail: one answer in 20 takes 822 ms or more |
| **[RSI-Jev][m-rsi]** 3B to 27B, text and images | Code MIT; weights Apache-2.0 | 27B v6.1: 58.60 / 65.64; 4B v7.0: 49.93 / 60.61; 3B v7.0: 49.68 / 60.00 | RSI = recursive self-improvement: an automated research loop builds it, with 912 experiments and ten releases in 75 days, logged in the repository. The newer v7.1 is not on the board yet |
| **[GS1][m-gs1]** 0.8B to 9B (BIGAI) | Apache-2.0 | 9B: 54.92 / 70.45; 4B: 50.11 / 68.97; 2B: 39.72 / 62.22; 0.8B: 31.09 / 56.12 | A large gap between the public and the Full score. Own test: 12.51 ms median for one short question with the 0.8B model and CUDA Graph |
| **[vev][m-vev]** 4B, text and images | Code Apache-2.0; **weights CC BY-NC 4.0** | 51.11 / 60.32 | Trained on the board's task families, which its README says. On Nimble's test set Jev stays clearly ahead (0.923 vs 0.806) |
| **[Winnow][m-winnow]** 12B and E4B | Apache-2.0 | 12B: 46.57 / 50.66; E4B: 32.72 / 40.86 | JevBench: 71.25 (13th open model). Own test: equal to Jev on JevBench's public items (198 of 231), behind it on Kev's (81.55% vs 87.00%) |
| **[Wald][m-wald]** 4B and 26B | Apache-2.0 | 26B: 55.35 / 62.30; 4B not listed | Own test, 4B, run files published: public suite 60.05 vs 57.96 for Jev 1.13 (but 60.70 for Jev 1.14); web-element choice on Mind2Web 94.9% vs 88.3%; equal on JevBench-XL; slightly worse on adversarial flips. About 23% of its training tokens come from benchmark training splits |
| **[Intern-Decision][m-intern]** 0.8B to 27B (InternLM) | Apache-2.0 code; weights under the Qwen terms (card) | v1 only, 4B: 38.69 / 38.00; 0.8B: 12.71 / 11.81 | 801 stars. The current family, Sage-Decision-1.5, is not on the board; own test on the public suite: 4B 68.63, 27B 73.76 vs Jev 60.70. [Paper][m-intern-paper] |
| **[NeoHorse-Jev-4B][m-neohorse]** | Apache-2.0 (card) | 37.26 / 37.00 | Ahead of JevK5 4B by less than one point. Own six-group average: 77.70 vs Kev 4B 74.25 |
| **[imajev-4b][m-imajev]**, text and images | Apache-2.0 (card) | Not listed | JevBench: 61.89 (31st open model). Its card cites first place in the older v1.4.2.2, which scored differently. Behind Jev on Atlan's decision test (86.6% vs 92.4%) |
| **[Saina Helm 2][m-saina]** 0.8B, with an audio variant | Apache-2.0 | Omni: 26.54 / 37.44; text: 25.29 / 39.26 | Well above Kev 0.8B at the same size. No test of its own published |
| **[AutoJev-27B][m-autojev]** | Code MIT; weights Apache-2.0 | Not listed | JevBench: 71.62. Base model of Security-One below, a named independent user. Own test: 84.60% vs Jev 82.79%, without naming the tasks |
| **[Security-One-27B][m-security-one]** (Superagent) | Apache-2.0 (card); gated | Not listed | Flags prompt injection. Own test on BIPIA: 99.75% vs Jev 1.13 71.75%; on Deepset: 88.79% vs 72.41%. **Over-blocks more:** 87.61% correct on harmless look-alikes vs 97.64%. Access shares your Hugging Face name and email address |
| **[Jeeves][m-jeeves]** 9B (PostHog) | MIT | Not listed | Thinks first only when unsure, on 29% to 76% of questions depending on the test: about 20 ms without, 1.2 s median with. Own test: 0.905 vs Jev 0.857, but 0.780 vs 0.800 on transfer tasks; the Jev figures are ones Kev published |
| **[NanoJev][m-nanojev]** 0.6B | MIT | Not listed | 2,636 stars. A model for small games: 128 of 128 aiming episodes in ViZDoom vs 56 for Jev, but 4 of 10 mazes vs 7. Jev scores the same as the untrained 0.6B model in both ViZDoom tasks, so they say little about Jev |
| **[jevlike][m-jevlike]** | Code MIT | Not listed | 1,376 stars; all commits on one day (2026-09-16). Starter code for training an option scorer, not a finished model; its README says it did not show quality equal to Jev |
| **[VideoJev][m-videojev]** 4B and 35B | Apache-2.0 | Not listed | Finds moments in video: +6.7 and +10.8 points of overlap (mIoU) over its base models, 2.8 to 3.1 times faster. No comparison with Jev. [Paper][m-videojev-paper] |
| **[WebJev][m-webjev]** 35B | Apache-2.0 | Not listed | Drives a browser agent. Own test on 125 live-website tasks the maker chose, checked by a program, results published: 47 of 122 gradable tasks done vs 20 of 120 for Jev 1.13 in the same agent; level on eight one-step tests (83.72% vs 84.70%) |
| **[OpenThai-SystemOne][m-openthai]** 0.8B (iApp) | Apache-2.0 (card) | Not listed | Thai and English. Own test: 82.5% on Thai vs 78.3% for Nimble 9B, but 74.3% vs Jev's 76.0% on 13 public sets. The card contradicts itself on one reading test (89.3% in its table, "at chance" in its text) |
| **[jevos][m-jevos]** | MIT | Not listed | One program that runs on a laptop CPU in about 1 GB of memory. Own test: 30 ms on short inputs vs 129 ms for Laya, and more accurate than Laya on all seven tasks; Jev beats both on all seven. The same seven tasks helped choose the checkpoint |
| **[Dwight-4B][m-dwight]** (Zime) | Apache-2.0 | Not listed | For sales calls. Own private test, 313 questions labelled by an LLM: ahead of Jev on next meeting (0.79 vs 0.57) and pricing (0.86 vs 0.74), behind on objections (0.64 vs 0.79) |
| **[JevAlt][m-jevalt]** 4B: Deem (English), Karar (Turkish), Wähler (German) | Apache-2.0 (project page) | Not listed | Runs on a laptop CPU in about 3 GB. Own test: Deem-4B 94.7% vs Kev-4B 84.7%; 130 live requests per language published in full (122, 113 and 122 correct) |
| **[DecisionGator][m-gator]** 435M | Apache-2.0 | Not listed | A library to embed in an app or web page, with bindings for seven programming languages; English only. **Weak evidence:** 90.6% vs Laya 69% on its own machine-written yes/no questions, 70% on arithmetic. On public human-labelled data, without a baseline: 95.8% on SMS spam, 79.4% on offensive tweets |

**For comparing such models:** the NanoJev authors also published [System1-Arena][m-s1arena] (2026-10-15), with 92k
questions from 268 public sources and 138 interactive environments. Per the abstract, the largest system-1 models
match or beat fast closed LLMs on single decisions at a quarter of the latency, but small ones rarely finish a
multi-step task; the best large open LLMs succeed up to 32.9% of the time.

No rubric rows: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census, and none of these does.

## AnyJev (nokia-applied-research)

**Repo**: [nokia-applied-research/AnyJev][anyjev] | **License**: Apache-2.0 (confirmed against
`LICENSE`) | **Stars**: 1,183 / 144 forks, created 2026-09-21, pushed 2026-10-07 (`gh api`,
2026-10-11)

Turns any open causal LM into a Jev-style decision model two ways. Per the README's own author
block, nine co-authors span Nokia (Sunnyvale, CA), Tencent Hunyuan, and the Hong Kong Polytechnic
University; a companion arXiv technical report — [arXiv:2610.00831][anyjev-paper], "AnyJev
Technical Report," submitted 30 Sep 2026 (v1), same nine authors — is cited from the README's own
citation block, confirmed here only for its title, authors, and submission date (this corpus's
fetch of the abstract page could not reproduce its text verbatim, so no figures or quotes from the
paper are repeated here; the README's own numbers, below, are the first-party source for this
entry). **Training-free** (`Decider`, level `L0`): reads a typed decision from any
HF-transformers/vLLM/SGLang/llama.cpp backend's own next-token distribution, with no training and
no labels,
debiasing option-order and label-prior effects by averaging over cyclic rotations of the option
list, with a rotation-budget stopping rule calibrated against its own full-cycle answer rather than
against held-out labels. **Self-distilled** (`Tacit`): five Hugging Face checkpoints (1.7B–9B, on
Qwen3/Qwen3.5 bases; `Tacit-9B` confirmed public and ungated via the Hugging Face API, 2026-10-11)
trained by self-distillation to answer in one forward pass what the model reaches by reasoning,
with `adaptive=True` escalating a capped share of low-confidence decisions back to chain-of-thought.
Per the README, verbatim: "Not affiliated with TypeSafe AI or Jev."

**API shape vs. System One (documented, from the README's own code samples)**: the two entry
points differ. `Decider.decide(state, [Question.choice(...), ...])` takes one `state` plus a
**list** of named `Question` objects, with answers returned keyed by name — the same
multiple-question-per-call shape as the `state`+`questions` vocabulary this doc tracks for
Jev/Clef/Microsoft-Decision-1/Perplexity's hosted API above, just expressed as Python objects
rather than one JSON body. `Tacit.decide(state, question, options)` and the HTTP gateway's `POST
/v1/decide` instead take one `state` plus a single `question` and `options` list per call
(`{"state", "question", "options"}`), with multiple items batched via `decide_batch([...])` or
`{"items": [...]}` rather than one multi-question request — a narrower, per-item shape for the
self-distilled path. Per the README, the gateway "listens on 127.0.0.1 and has no authentication
of its own." The README is not internally consistent on its own type vocabulary: the
`Tacit`/gateway code sample uses `kind` values `choice` (default), `yes_no`, and `score`, while the
project's own roadmap line reads "`choice`, `noul` and `score` from one prefill" — `yes_no` and
`noul` naming the same binary type in two places of the same document; both are reported here, not
resolved (the same kind of same-document inconsistency this doc already notes for OpenAI's
`predicate`, above).

**Numbers (self-reported — the README's own words: "Every number in this README is read from
committed JSON," not independently reproduced here)**: on Qwen3-8B/BANKING77 20-way (300 test
items), going from raw logits to L0: order-flip rate 0.230 → 0.073, accuracy 0.747 → 0.803,
calibration error (ECE) 0.240 → 0.184, share auto-decidable at ≤5% error 7.7% → 46.3%. The rotation
budget reads ~7.2 of 18 rotations at a "certified" 1% disagreement vs. the full cycle, for 2.2x more
decisions/sec on vLLM and 2.3x–2.7x on transformers, "with accuracy unchanged." Tacit accuracy on
the third-party [JevBench][jevbench] public set (231 items) and the `bev-decision` test split
(46,320 items), one-forward-pass vs. adaptive (escalated share in parentheses): Tacit-9B 0.823 /
0.887 (15.2%) and 0.727 / 0.755 (18.1%); Tacit-4B 0.723 / 0.758 (14.3%) and 0.663 / 0.704 (17.8%);
Tacit-8B 0.736 and 0.663 (adaptive not yet run); Tacit-2B 0.671 and 0.626 (adaptive not yet run);
Tacit-1.7B 0.619 and 0.598 (adaptive not yet run) — the README's own roadmap marks escalation
results for Tacit-8B/2B/1.7B "come next."

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it could
change an open cell in the rubric's evidence census. This entry doesn't, so none is added here.

## Paper: JevSpawn (Fudan, SJTU, Shanghai Innovation Institute)

**Paper**: [arXiv:2610.00437][jevspawn-paper] — "JevSpawn: Adaptive Agentic Inference through
Compositional Action Spaces" (Haoyang Su, Weiran Huang). The paper's own affiliation block lists
three institutions — Fudan University, Shanghai Jiao Tong University, and Shanghai Innovation
Institute (the last listed twice) — without a per-author mapping recoverable from the rendered
page. Submitted 30 Sep 2026; v1 is the only version as of 2026-10-10. Code released at
[github.com/Hoyant-Su/JevSpawn][jevspawn-repo].

**Relation to Jev — established from the paper's own text, not assumed**: JevSpawn extends the
Jev-style finite-field interface rather than running on Jev by default. Its abstract states
(quoted verbatim): "Jev-style models offer fast probabilistic predictions over finite fields, but
require those fields to be specified in advance. This requirement limits autonomous task solving,
where the available actions must be derived from natural language instructions and adapted
through interaction." Its own experimental setup states "JevSpawn and the seven agent baselines
use Qwen3.8-27B as the pretrained policy" — Qwen, not Jev, is the default scorer. The paper
separately measures a "TypeSafe Jev variant," defined in its own appendix as one that "uses API
model jev-1.13.0 for finite scoring and Qwen for declarations and text generation" — the real Jev
API substituted for JevSpawn's own scoring step, benchmarked head-to-head against the default and
seven other agent baselines, not merely named. The repository's README repeats this as one of
three reported configurations: "**TypeSafe Jev** — JevSpawn with API-based finite scoring,"
with a public entry point at `src/jev_spawn/api.py` (`gh api`, 2026-10-10).

**What it is (documented)**: a compositional policy that infers a per-branch finite action space
— named fields with permitted values, plus a renderer turning a complete field assignment into an
executable action — from natural-language task context, instead of taking a developer-predefined
vocabulary. A bounded beam of candidate field assignments is scored by joint probability using
shared-prefix batched evaluation; each candidate runs in its own copy of the environment,
observations update branch history, the top-ranked branch is kept, its declaration can be
revised, and earlier branches stay available for backtracking. No additional training is used.

**Benchmarks (documented — eight tasks, five suites; figures from the paper's own Table 1/Table
2, which the repository README republishes unchanged)**: PPNL, Maze and Grid report success
rates (0–1); LightsOut, RushHour, Sokoban, 2048 and Nullify report benchmark rewards/scores,
against seven agent baselines (LATS, LLMCompiler, AgentPrune, HiAgent, FoldAgent, DyFlow,
LatentMAS). Selected results, JevSpawn (default, Qwen-scored) vs. the strongest *other* baseline
per column:

- Maze 0.960 (tied with the TypeSafe Jev variant) vs. FoldAgent 0.520.
- Grid 0.950 vs. FoldAgent 0.730.
- 2048 score 305.120 vs. LLMCompiler 5.000.
- Nullify reward 0.210 vs. HiAgent/FoldAgent 0.090 (tied).
- Latency: 40.91 s on Maze and 40.58 s on Grid, against the fastest other baseline on each column
  (AgentPrune 47.91 s on Maze; FoldAgent 61.44 s on Grid).
- **Not a universal win, by the paper's own numbers**: AgentPrune scores highest on PPNL (0.956
  vs. JevSpawn's 0.950), RushHour (0.453 vs. 0.390) and Sokoban (0.790 vs. 0.150); LLMCompiler
  (13.61 s) and HiAgent (16.25 s) both beat JevSpawn's own 21.88 s latency on PPNL.

**Jev-as-scorer, measured (documented)**: swapping the real Jev API in for JevSpawn's own Qwen
scorer gives mixed, roughly comparable task quality across the eight columns — the TypeSafe Jev
variant scores higher on PPNL (0.955 vs. 0.950), LightsOut (0.660 vs. 0.610) and Sokoban (0.250
vs. 0.150), ties on Maze (0.960 each), and trails on Grid (0.930 vs. 0.950), RushHour (0.290 vs.
0.390), 2048 (296.000 vs. 305.120) and Nullify (0.170 vs. 0.210) — but costs more latency on every
one of the eight tasks: per the paper's own text, "The TypeSafe Jev variant takes 1.4 to 2.1 times
as long as Qwen scoring across all eight tasks, including API communication."

**Code and license (documented + observed)**: the abstract states "Code is available at
`https://github.com/Hoyant-Su/JevSpawn`," confirmed public (`gh api`, 2026-10-10: 5 stars, 1 fork,
Python, pushed 2026-10-02). No `LICENSE` file exists in the repository root, and its README states
no license terms (checked 2026-10-10) — treat the code as unlicensed, not open-source, until the
author adds one. A GitHub search for "JevSpawn" (`gh api search/repositories`, 2026-10-10) returns
only this repository and the same author's `JevSpawn_web_demo` companion demo — no unrelated or
competing project shares the name.

No rubric row: under this corpus's gap-driven scoring policy, a new row is added only when it
could change an open cell in the rubric's evidence census. This entry doesn't, so none is added
here.

## Not included

Entries removed under the [pruning rule](../../../CONTRIBUTING.md#pruning-entries-well-known-performance-optimised-filter) (alive, adopted or proven; checked 2026-11-22).

| Name | Reason | Date | Link |
|---|---|---|---|
| probably | (criterion 3) 12 stars, no releases, last push 2026-09-19 (`gh api` 2026-11-22); the README calls it "an experimental toy language"; no measured benefit or named independent users. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://github.com/southpolesteve/probably> |
| jev-browser | (criterion 3) 383 stars, v0.8.14 on 2026-11-30 (`gh api` 2026-12-16); the README calls it "early software" and lists five runs on real sites, only one with numbers (about 4 s, $0.0016), with no method or task set, and no benchmark folder or named independent users found. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-11-22 | <https://github.com/jkudish/jev-browser> |
| JEV-as-a-Judge (CMU paper) | (criterion 1) no code, package or weights from the authors: the authors' repository `yubol-bobo/jev-as-a-judge` is a project website only, and the paper's "supplementary reproducibility package" has no link (arXiv HTML and project page, 2026-11-22). Reassess: an official code release | 2026-11-22 | <https://arxiv.org/abs/2609.26550> |
| jev-router, jev-voice-browser | (criterion 3) 688 and 438 stars; no measured benefit published. Their concepts are kept in [system-1 § 1 and § 6](system-1-decision-models-landscape.md#1-model-routing); jev-router has had no commit since 2026-09-19. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-16 | <https://github.com/gargpratyush/jev-router>, <https://github.com/moritzkremb/jev-voice-browser> |
| jev-cli, patdown | (criterion 3) 22 and 16 stars; jev-cli gates agent tool calls from the command line, patdown checks prose rules in CI; no measured benefit found. Reassess: as above | 2026-12-16 | <https://github.com/Nasrallah-AL/jev-cli>, <https://github.com/tyler-dot-earth/patdown> |
| lev (Interfaze AI) | (criterion 3) 32 stars; below JevK5 at the same 4B size on both boards (Decision Index 35.47 vs 36.59, JevBench 61.70 vs 64.21), and its own test puts it behind Jev (0.743 vs 0.761). Not the same project as `lev-350m`. Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-17 | <https://github.com/InterfazeAI/lev> |
| WaterSheep | (criterion 3) 14 stars; a small encoder that runs in the browser, 61.2% on held-out tasks with no baseline run; 78th open model on JevBench (35.57, below Laya's typed-decisions checkpoint at 44.22). Reassess: as above | 2026-12-17 | <https://github.com/SamratDuttaOfficial/WaterSheep> |
| Inola-Decider-Open | (criterion 3) 93 downloads in 30 days; its card claims parity with Jev 1.14 on JevBench's public items, with overlapping intervals, not a gain. Reassess: as above | 2026-12-17 | <https://huggingface.co/inola-ai/Inola-Decider-Open> |
| PlayJev | (criterion 3) 74 stars; plays ten browser games from pixels at 0.57 of its teacher's score, compared only with the teacher and random play. Reassess: as above | 2026-12-17 | <https://github.com/OmniJev/PlayJev> |
| TurinTech compressed decision models | (criterion 3) smaller GGUF builds of other makers' models (Clef, Kev and others), compared only with the originals; no model of its own. Reassess: as above | 2026-12-17 | <https://huggingface.co/collections/turintech/compressed-decision-models> |

## Cross-References

- [system-1-decision-models-landscape.md](system-1-decision-models-landscape.md) — what a
  system-one decision model is, its use cases, the October 2026 vendor models and the third-party
  Decision Index
- [jev-analysis.md](../infrastructure/jev-analysis.md) — TypeSafe's hosted Jev: API, pricing and
  a measured review-gate pilot
- [micro-language-models-landscape.md](micro-language-models-landscape.md) — small models a
  harness runs next to a large one
- [CC-community-tooling-landscape.md § Not included](../../cc-community/CC-community-tooling-landscape.md#not-included)
  — sqwishai/ippon, a local decision model that `ippon claude` makes available to Claude Code
  for triage (pruned under criterion 3 on 2026-12-14, with reassess thresholds)

## Serving engine: Flide

**Flide** ([repo][flide] · [arXiv 2610.42148][flide-paper]; Apache-2.0 per its `LICENSE`, 593 stars, pushed 2026-12-02, `gh api`, read 2026-12-04; v0.2.2, 2026-12-01) is a self-hosted inference engine for decision models that serves the `/v1/systemone` API on NVIDIA, AMD Instinct and Apple silicon (MLX). Its idea, "exact state forking": several yes/no or multiple-choice questions about one input share a single processed state, and each is answered in one forward pass. The README and paper abstract claim each answer equals what the model gives when asked alone in exact arithmetic (paper: submitted 2026-10-30; the abstract page lists no code link, only the project page flide.org). The paper also reports resuming growing agent histories from earlier checkpoints.

**Numbers are vendor-reported and not one comparison.** The abstract and README headline "up to 9.5 times faster than vLLM and SGLang" names no model or hardware. The README's per-model table is median per-request latency on one NVIDIA H200, with the baseline being the engine each model ships with (the faster of vLLM and SGLang for chat models, SGLang for Qwen2.5, a model-specific engine for OneJev), and several rows near 1x (for example Turion at 1.0x to 1.1x); some models ran with `--quantize fp8` (read 2026-12-04). The one worked example: OneJev1.6-0.8B on one H200 took 10.0 ms for a single email and 28 s for 10,000 emails (README). We have not reproduced any of it.

No rubric row: a serving engine over existing decision models, not a new architecture, the same reasoning applied to the servers above.

## Sources

| Source | Content |
|---|---|
| [Community Decision Index, data of 2026-12-12][decision-index-data] · [methodology][decision-index-method] | Full, public and private scores, latency, edition label and changelog (0.4.1, 2026-10-21); read 2026-12-17 |
| [JevBench v1.6.1][jevbench-v161] | Capability scores and open-model ranks, CSV; read 2026-12-17 |
| The 30 models in [this section](#more-open-decision-models-compared-on-two-community-boards) and under [Not included](#not-included) | README or model card and `LICENSE` file where one exists; stars via `gh api`, downloads from each Hugging Face page; read 2026-12-17 |
| [System1-Arena (arXiv:2610.21244)][m-s1arena] | Abstract page only; read 2026-12-17 |
| [open-alternative-jev][oaj] · [choosekit][choosekit] · [jev-cli][jev-cli] · [patdown][patdown] | READMEs, LICENSE files, `gh api` (read 2026-12-16) |
| [Flide][flide] · [paper][flide-paper] | README, LICENSE, releases via `gh api`; arXiv abstract page; read 2026-12-04 |
| [Unsloth decision-model example notebook][unsloth-decision-notebook] | `FastDecisionModel`/`DecisionTrainer` usage, 4-bit+LoRA setup, `calibrate()`/`predict()` shapes, reported accuracy/ECE numbers, LGPL-3.0 notebook license, dead guide link; fetched 2026-10-11 |
| [Unsloth guide — train your own decision model][unsloth-decision-guide] | "Same design as Cloudflare's Clef" framing, supported base models, 3,000-row accuracy table, training hardware/time, `UNSLOTH_SYSTEMONE_MODEL` serving; fetched 2026-10-11 |
| [Unsloth docs — Laya/Jev-API local serving][unsloth-decision-laya-serving] | `/v1/systemone` local endpoint, model-name aliases, `typesafe-sdk` config via `TYPESAFE_BASE_URL`; fetched 2026-10-11 |
| [Unsloth release v0.1.904-beta][unsloth-release-0.1.904] | "Train your own Decision model" release notes, QLoRA wording, `FastDecisionModel` PR title; published 2026-10-07, fetched 2026-10-11 |
| [LocalLLaMA/typed-decisions dataset][typed-decisions-dataset] | License (Apache-2.0), row counts (1.6k total), `Synthetic` tag; fetched 2026-10-11 |
| [Laya][laya] | README, LICENSE (fetched via GitHub contents API, 2026-09-30) |
| [Laya (Hugging Face org)][laya-hf] | Checkpoint versioning |
| [kev][kev] | README, LICENSE (fetched via GitHub contents API, 2026-09-30) |
| [kev (Hugging Face org)][kev-hf] | Weights collection, frozen eval suites |
| [CLM][clm] | README, LICENSE (fetched via GitHub contents API, 2026-09-30) |
| [CLM-8B (Hugging Face)][clm-hf] | Weights, license |
| [GLiNER2.5-Decide announcement][gliner-blog] | Fastino's own blog post: architecture, benchmark, hosting |
| [GLiNER2.5-Decide (Hugging Face)][gliner-hf] | Model card |
| [RuVector][ruvector] | README, LICENSE (fetched via GitHub contents API, 2026-09-30) |
| [BioDecision-4B][biodecision] | Hugging Face model card |
| [pg-jev][pg-jev] | README, LICENSE, releases (fetched via GitHub contents/API, 2026-10-06) |
| [OSI PostgreSQL License template][osi-pgl] | Compared verbatim against pg-jev's `LICENSE` file, 2026-10-06 |
| [JevK5][jevk5] | README, LICENSE (fetched via GitHub contents API, 2026-09-30) |
| [JevBench v1.4][jevbench] | Third-party leaderboard cited by JevK5's own README |
| [SemIf-OpenJev][semif] | README, LICENSE (fetched via GitHub contents API, 2026-09-30) |
| [AnyJev][anyjev] | README, LICENSE (fetched via GitHub contents API, 2026-10-11); `gh api` repo metadata (stars/forks/dates); Hugging Face API check on `morriszjm/Tacit-9B` (public, ungated, Apache-2.0), 2026-10-11 |
| [AnyJev Technical Report (arXiv:2610.00831)][anyjev-paper] | Abstract page: title, authors, submission date (30 Sep 2026, v1) verified; abstract text not reproducible verbatim from this fetch, so not quoted or cited for figures; fetched 2026-10-11 |
| [JevSpawn (arXiv:2610.00437)][jevspawn-paper] | Abstract (arXiv Atom API, verbatim) and HTML full text (jev-1.13.0/Qwen3.8-27B setup, Table 1/2 figures, code-availability sentence); fetched 2026-10-10 |
| [JevSpawn (GitHub)][jevspawn-repo] | README (same Table 1/2, "TypeSafe Jev — API-based finite scoring" wording, entry point `src/jev_spawn/api.py`), root contents (no `LICENSE`); fetched via `gh api`, 2026-10-10 |
| [GLiNER2.5-Decide announcement][gliner-blog] | Use-case bullets ("Model routing," "Tool calling," "Browser and computer use," "Guardrails," "LLM-as-a-judge") re-fetched verbatim, 2026-10-09 |
| [arXiv:2611.07854 — Towards Foundation Decision Models: Drex][drex-paper] | Title, authors, submission/revision dates, abstract text ("All four models are open source", Decision Index 0.4.1 vs. Jev 1.14.0 comparison); fetched via WebFetch 2026-11-11 |
| [nace-ai/drex-decision-models][drex-gh] | `LICENSE` (Apache-2.0, runtime/docs repo) via `gh api`; repo metadata (stars/forks/dates); checked 2026-11-11 |
| [nace.ai/drex product page][drex-product] | Drex Max "No open weights" statement, Decision Bench/DecideBench tables vs. Jev 1.14 and frontier LLMs, GitHub/Hugging Face links; fetched via WebFetch 2026-11-11 |
| [NandhaKishorM/vegaml][vegaml] | `LICENSE` (Apache-2.0) via `gh api`; repo metadata (stars/forks/dates); checked 2026-11-11 |
| [NandhaKishorM/vegaml readme][vegaml] | Confirms zero mentions of "Jev" in the full README (`grep -ci jev`, 2026-11-11) |
| [Dongbumlee/ontosmith][ontosmith] | README ("Jev judges what is true enough to write", `p_true` caveat), `LICENSE` (MIT); fetched via `gh api`, 2026-11-11; README, `LICENSE`, repo figures and releases re-read 2026-12-29 |
| [raphaelmansuy/edgextract][edgextract] | README (YAML ontology, Ollama `/v1/systemone`, default model `tev1`, CoNLL04 comparison table, "Honest limits"), `LICENSE` (Apache-2.0); fetched via `gh api`, 2026-11-11 |
| `unslothai/unsloth` repo `LICENSE` and `studio/LICENSE.AGPL-3.0` | Confirmed Apache-2.0 (root) and AGPL-3.0 (`studio/`, where the Decision API server lives) via `gh api` content fetch, 2026-10-11 |
| GitHub code search, `q=JevSpawn` | Absence-of-collision check: 2 results, both Hoyant-Su's own repos; checked 2026-10-10 |
| Hugging Face API, `models?author=nace-ai` | 36 public model repos, licenses (`other`/`cc-by-nc-4.0`), base models, arXiv tag; checked 2026-11-11 |
| Preprints.org manuscript `10.20944/preprints202611.0781.v1` — "From Laya to Vega" (plain text, not linked: Akamai bot-check returns 403 to both a plain fetch and lychee) | Authors (Nandakishor M, Anjali M), posted date (2026-11-09), CC BY 4.0 license, abstract (Laya 421M/33ms recap; Vega 14M–31M engine, energy-landscape readout, vega-U 0.8B–27B readers); fetched via `polyfetch` headed/patchright (plain WebFetch and the `curl_cffi` tier were both blocked by the same challenge), 2026-11-11 |

[rubric]: ../../sdlc-lcm/agent-substrate-rubric.md
[laya]: https://github.com/NandhaKishorM/laya
[laya-hf]: https://huggingface.co/convaiinnovations/laya
[kev]: https://github.com/jaredpalmer/kev
[kev-hf]: https://huggingface.co/collections/jaredpalmer/kev-6aad9d0ea49f2589665e07cd
[clm]: https://github.com/Contrastive-LM/CLM
[clm-hf]: https://huggingface.co/Contrastive-LM/CLM-v0.1-8B
[gliner-blog]: https://fastino.ai/blog/gliner-2-5-decide-open-weight-decision-model
[gliner-hf]: https://huggingface.co/fastino/GLiNER2.5-Decide
[ruvector]: https://github.com/ruvnet/RuVector
[agenticow]: https://github.com/ruvnet/agenticow
[agenticow-xref]: ../frameworks/agent-frameworks-infrastructure-landscape.md
[biodecision]: https://huggingface.co/lighteternal/biodecision-tev1-4b
[agentdesktop-home]: ../infrastructure/web-scraping-extraction-landscape.md#accessibility-tree-page-representation
[agentdesktop-jev-removal]: https://github.com/vercel-labs/agent-desktop/commit/6c62073ea9aed24d76280e45b21de7f433606b37
[abide-home]: ../../cc-community/CC-community-tooling-landscape.md#abide-coldteadotai
[jevultrafast-home]: ../../cc-native/plugins-ecosystem/CC-web-scraping-plugins-analysis.md#alternative-mcp-options-brief
[jevgrep-home]: ../../cc-community/CC-code-tooling-landscape.md#jevgrep-dzhng
[pg-jev]: https://github.com/realZachi/pg-jev
[awesome-jev-cobanov]: https://github.com/cobanov/awesome-jev
[awesome-jev-mrjev]: https://github.com/MrJev/awesome-jev
[awesome-dm]: https://github.com/AnotiaWang/awesome-decision-models
[oaj]: https://github.com/ikermoel/open-alternative-jev
[choosekit]: https://github.com/NotXf1le/choosekit
[choosekit-bench]: https://github.com/NotXf1le/choosekit/blob/master/benchmarks/README.md
[jev-cli]: https://github.com/Nasrallah-AL/jev-cli
[patdown]: https://github.com/tyler-dot-earth/patdown
[osi-pgl]: https://opensource.org/license/postgresql
[jevk5]: https://github.com/allebee/jevk5
[jevbench]: https://github.com/fstandhartinger/jevbench
[semif]: https://github.com/TheoLeeCJ/SemIf-OpenJev
[anyjev]: https://github.com/nokia-applied-research/AnyJev
[anyjev-paper]: https://arxiv.org/abs/2610.00831
[jevspawn-paper]: https://arxiv.org/abs/2610.00437
[jevspawn-repo]: https://github.com/Hoyant-Su/JevSpawn
[unsloth-decision-notebook]: https://github.com/unslothai/notebooks/blob/main/nb/Qwen3_5_(4B)-Decision.ipynb
[unsloth-decision-guide]: https://unsloth.ai/docs/basics/train-your-own-decision-model-with-unsloth
[unsloth-decision-laya-serving]: https://unsloth.ai/docs/models/decision-laya.md
[unsloth-release-0.1.904]: https://github.com/unslothai/unsloth/releases/tag/v0.1.904-beta
[typed-decisions-dataset]: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
[drex-paper]: https://arxiv.org/abs/2611.07854
[drex-gh]: https://github.com/nace-ai/drex-decision-models
[drex-hf]: https://huggingface.co/nace-ai
[drex-product]: https://nace.ai/drex
[vegaml]: https://github.com/NandhaKishorM/vegaml
[ontosmith]: https://github.com/Dongbumlee/ontosmith
[edgextract]: https://github.com/raphaelmansuy/edgextract
[flide]: https://github.com/OmniJev/Flide
[flide-paper]: https://arxiv.org/abs/2610.42148
[decision-index-space]: https://huggingface.co/spaces/multimodalart/jev-decision-index
[aa-decision-index]: https://artificialanalysis.ai/evaluations/artificial-analysis-decision-index
[decision-index-data]: https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/bc93d1d519daa7151ea620382197a748a0c63481/data/index.json
[decision-index-method]: https://huggingface.co/spaces/multimodalart/jev-decision-index/resolve/bc93d1d519daa7151ea620382197a748a0c63481/data/methodology.json
[jevbench-v161]: https://benchmarkheaven.com/api/decision-results/jevbench/v1.6.1/csv
[m-autotrust]: https://huggingface.co/autotrust
[m-startlux]: https://github.com/StartLuxLabs/StartLux-Decision
[m-startlux-paper]: https://arxiv.org/abs/2610.17309
[m-standard]: https://huggingface.co/StandardThinking/StandardOne-8B
[m-span]: https://huggingface.co/respanai/span-02
[m-rsi]: https://github.com/Shanghua-Gao/RSI-Jev
[m-gs1]: https://github.com/bigai-nlco/GS1
[m-vev]: https://github.com/Xiaooolong/vev
[m-winnow]: https://huggingface.co/EldanRing/Winnow-12B
[m-wald]: https://huggingface.co/org2ai/Wald-4B
[m-intern]: https://github.com/InternLM/Intern-Decision
[m-intern-paper]: https://arxiv.org/abs/2610.22131
[m-neohorse]: https://huggingface.co/TokenRhythm/NeoHorse-Jev-4B
[m-imajev]: https://huggingface.co/mohit67890/imajev-4b
[m-saina]: https://github.com/run-saina/saina
[m-autojev]: https://github.com/denis-pplx/autojev
[m-security-one]: https://huggingface.co/superagent-ai/security-one-27b
[m-jeeves]: https://github.com/PostHog/jeeves
[m-nanojev]: https://github.com/TianyuCodings/NanoJev
[m-jevlike]: https://github.com/vinnylarouge/jevlike
[m-videojev]: https://github.com/MCG-NJU/VideoJev
[m-videojev-paper]: https://arxiv.org/abs/2610.18615
[m-webjev]: https://github.com/lexmount/WebJev
[m-openthai]: https://huggingface.co/iapp/OpenThai-SystemOne
[m-jevos]: https://github.com/feder-cr/jev
[m-dwight]: https://huggingface.co/zime-ai/dwight-4b
[m-jevalt]: https://github.com/mertkayacs/jevalt
[m-gator]: https://github.com/CarlFreeAiEngineer/DecisionGator
[m-s1arena]: https://arxiv.org/abs/2610.21244
