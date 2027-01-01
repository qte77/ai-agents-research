---
title: KV-Cache Serving Landscape — Vendor Prompt Caching & Inference Internals
purpose: "Survey of KV (key-value) cache mechanisms in LLM serving: vendor prompt-caching APIs (Anthropic, OpenAI, Gemini) and open serving-stack internals such as paging, prefix reuse and offload."
created: 2026-07-08
updated: 2027-01-01
status: reference
---

**Details:** informational catalog

How the **KV cache** — the per-token key/value tensors that make autoregressive decoding tractable —
is managed, reused, compressed, and offloaded across LLM serving. Two layers: (1) the **vendor
prompt-caching APIs** a Claude Code / agent consumer bills against, and (2) the **serving-engine
internals** underneath them.

This complements [../cc-native/context-memory/CC-prompt-caching-behavior.md](../../cc-native/context-memory/CC-prompt-caching-behavior.md),
which covers Anthropic prompt caching from the **CC client / session-economics** angle only (what CC
sends, hit-rate, cost). This doc adds the **cross-vendor comparison** and the **serving mechanism**
that doc doesn't. See also the KV-cache-invalidation gotcha for self-hosted backends in
[../cc-native/configuration/CC-model-provider-configuration.md](../../cc-native/configuration/CC-model-provider-configuration.md)
(`CLAUDE_CODE_ATTRIBUTION_HEADER=0`).

## 1. Vendor prompt-caching APIs (KV reuse as a billing/latency feature)

All three expose **cross-request KV reuse** (skip prefill on a shared prefix) as an API feature. Exact
prefix match only — no semantic/fuzzy matching. Cache **read** is ~90% cheaper than base input on most models (Anthropic and OpenAI list cheaper read rates for some newer models; see the table).

| Vendor | Mechanism | Min prefix | TTL | Read / write pricing |
|---|---|---|---|---|
| **Anthropic** | Explicit `cache_control` breakpoints (auto or ≤4 manual); cumulative-hash prefix | 1,024 (Opus 4.8, Sonnet 5/4.6/4.5); 4,096 (Opus 4.6/4.5, Haiku 4.5); 2,048 (Opus 4.7); 512 (Fable 5.x/Mythos 5.x, Opus 5/5.5, Sonnet 5.5, Haiku 5.5) | 5-min default (free refresh) / 1-hour opt-in | read 0.1× (0.05× for Opus 5.5 / Sonnet 5.5; 0.025× for Fable 5.1/5.2 and Mythos 5.1/5.2, per the pricing footnotes); write 1.25× (5m) / 2× (1h) |
| **OpenAI** | Automatic prefix caching (no flag); hash of the initial tokens after hidden OpenAI content (count varies by model); optional `prompt_cache_key` for routing affinity | 1,024 for GPT-5.6 and later; earlier models vary with request settings (reported cached tokens round down to a multiple of 128) | Earlier models: about 5–10 min inactivity, up to 1 h; `24h` retention up to 24 h. GPT-5.6 and later: 30 min default, 12 h in the Responses API | read 0.1× (90% off) on most models, 0.05× on some GPT-6.x models; GPT-5.6 and later write 1.25× (30m) / 2.5× (12h) |
| **Google Gemini** | Implicit (on by default, 2.5+) + explicit `CachedContent` resource (generateContent API) | 2,048 (2.5 Flash/Pro); 4,096 (Gemini 3.1 Pro Preview, 3.6 Flash, 3.8 Flash and the Gemini 4 models) | implicit auto; explicit default TTL not stated on the caching page (a 1 h default is unverified), configurable | the page says only that cost savings are passed on; a ~0.1× rate and a per-hour storage rate are unverified |

Anthropic's per-model minimums verified against the [prompt-caching docs][anthropic-caching]
(2026-07-08; 512-token list re-read 2026-11-23). An earlier note here said Bedrock uses 1,024 for Fable 5 / Mythos 5; that was corrected on 2026-10-15 (see [CC-prompt-caching-behavior.md](../../cc-native/context-memory/CC-prompt-caching-behavior.md#minimum-cacheable-prefix)). CC picks the TTL tier per request (it is not limited to the 5-min tier); see
[CC-prompt-caching-behavior.md](../../cc-native/context-memory/CC-prompt-caching-behavior.md).

## 2. Serving-engine internals

### Batching and scheduling

How a server groups requests affects how long each KV cache stays in memory, so this comes before the cache sections.

- **Orca** ([paper][orca], OSDI '22, 2022-07; Seoul National University and FriendliAI). With request-level
  batching, a finished request waits for the whole batch and a new one waits for the next batch. Orca's
  *iteration-level scheduling* runs the model one iteration at a time on the batch, so requests can leave and join
  between iterations. *Selective batching* batches the other operations but runs attention separately for each
  request, because requests that have processed different numbers of tokens give attention inputs of different
  shapes, which cannot be merged into one batch. Authors' headline number: 36.9x throughput at the same latency
  against NVIDIA FasterTransformer on GPT-3 175B (PDF abstract, read 2026-12-26).
- **Related names.** FriendliAI, where several Orca authors work, calls it "iteration batching (a.k.a. continuous
  batching)" and says it came out of the Orca paper ([blog][friendli-iter], 2023-09-27, read 2026-12-26). vLLM lists
  "Continuous batching of incoming requests" ([docs][vllm-docs]) and TensorRT-LLM describes in-flight batching
  ([overview][trtllm-overview]); the PagedAttention [paper][paged] cites Orca for iteration-level scheduling. The vLLM
  and TensorRT-LLM pages do not say their feature is Orca's; reading them as the same kind of scheduling is our
  inference.
- **Later work:** Sarathi-Serve splits prefill (processing the prompt) into chunks, so new requests can join without
  stalling decode (token-by-token generation); see its row in
  [Which bottleneck each paper removes](#which-bottleneck-each-paper-removes).

### Memory management / paging

- **PagedAttention** ([arXiv 2309.06180][paged] · [vLLM][vllm]) — KV cache as OS-style paged virtual
  memory: non-contiguous blocks, near-zero fragmentation, cross-sequence sharing. **Shipped** — the de
  facto standard, echoed by TensorRT-LLM / SGLang / TGI.
- **vAttention** ([arXiv 2405.04437][vattention], Microsoft) — CUDA virtual-memory demand paging to
  keep KV contiguous without block indirection. Research/early.
- **kvcached** ([site][kvcached-site] · [repo][kvcached-repo], Apache-2.0) — applies the OS-style
  virtual-memory idea one level up from PagedAttention: decouples GPU *virtual* addressing from
  *physical* KV allocation so vLLM (≥v0.8.4) and SGLang (≥v0.4.9) can elastically share one GPU across
  multiple LLM instances with no engine-code changes, plus a frontend router and per-model sleep mode.
  **Shipped** — v0.1.6 (2026-10-03), 2,055 stars (`gh api` 2026-11-26), and listed under the README's own "Trusted and
  deployed by" logos (Google, LinkedIn, Intel, AMD, Red Hat, and others; accessed 2026-09-24). Vendor-
  reported benchmark: **2–28x TTFT reduction** serving three Llama-3.1-8B instances on one A100-80G
  under intermittent-peak load, vs. static per-model memory reservation.

### Cross-request reuse (prefix caching)

- **vLLM Automatic Prefix Caching** ([docs][vllm-apc]) — content-hashed KV blocks; only complete
  blocks reused; LRU eviction. **Shipped**, default-on recently.
- **SGLang RadixAttention** ([arXiv 2312.07104][sglang] · [docs][radix]) — a radix tree over all KV,
  automatic longest-prefix match across branching/forking (agents, tree search); LRU/LFU/… eviction;
  **HiCache** tiers it GPU→CPU→disk. **Shipped**. More flexible than vLLM's fixed block granularity.

### Quantization

- **FP8 KV cache** ([vLLM][vllm-fp8] · [TensorRT-LLM][trtllm-quant]) — 8-bit K/V, hardware-native on
  Hopper/Ada+. **Shipped** production knob. TensorRT-LLM also lists an NVFP4 KV cache for Blackwell (sm100/103) and,
  with restrictions, Rubin (sm107), for selected models (LLaMA-v2, LLaMA 3, Qwen-3, DeepSeek-R1); it needs offline quantization with NVIDIA Model Optimizer first
  ([docs][trtllm-quantdoc], read 2026-12-25).
- **KIVI** ([arXiv 2402.02750][kivi]), **KVQuant** ([arXiv 2401.18079][kvquant]) — tuning-free 2-bit /
  outlier-aware low-bit for long context. **Research** (not mainline defaults). KVQuant is cited as a
  research concept, not an option to deploy: its [reference repo][kvquant-repo] was last pushed 2024-08-13
  (`gh api`, 2026-11-22).
- **UltraQuant / Ultra-TurboQuant** ([arXiv 2606.20474][ultraquant], AMD) — 4-bit K/V for context-heavy
  agentic serving; Ultra-TQ = optimized rotation+codebook (TurboQuant-derived), UltraQuant = hardware-
  native FP4 via AMD CDNA4 scaled-MFMA. Vs. vLLM's FP8 KV baseline on AMD MI355X: P50 TTFT 3.47x faster
  in cache-pressured late rounds (2.3x averaged), 1.63x output throughput — though FP8 stays ahead
  (0.86x) in early "warm" rounds, so the gain is concentrated in the long-context/high-concurrency
  regime. **Research**; the paper (HTML version, appendix A.2, read 2026-11-22) says the Ultra-TQ decode
  kernel was upstreamed into vLLM mainline and the UltraQuant FP4 kernel is planned as a follow-up release.

#### Quantization formats and where they run

Names that travel together but are different kinds of thing: a file container, quantization types, methods, number
formats, quantizers and a kernel. Most concern model weights (and activations), not the KV cache. Each cell comes from that project's own
README, docs or paper (read 2026-12-25); an unlisted runtime was not checked, not ruled out. GPTQ and SmoothQuant have
paper rows in [Which bottleneck each paper removes](#which-bottleneck-each-paper-removes).

| Name | Kind | What it is | Where it runs |
| ---- | ---- | ---------- | ------------- |
| GGUF | File container | Binary model file for GGML-based executors; its tensor types include the `_K` family (K-quants), MXFP4 and NVFP4 ([spec][gguf]) | [llama.cpp][llamacpp-quantize]; Ollama imports it and does not quantize it on import ([docs][ollama-import]); SGLang loads it ([docs][sglang-quant]); vLLM through an out-of-tree plugin, marked highly experimental ([docs][vllm-gguf]) |
| K-quants | Quantization types inside GGUF | `llama-quantize` mixes k-quant types within one model unless `--pure` is set ([README][llamacpp-quantize]) | llama.cpp |
| imatrix | Calibration | Importance matrix computed from a calibration text ([README][llamacpp-imatrix]) and passed to `llama-quantize --imatrix` | llama.cpp |
| [AWQ][awq] (Activation-aware Weight Quantization) | Weight-only method | Uses activation statistics to find the most important weight channels and scales them before low-bit quantization | vLLM ([docs][vllm-quant]), SGLang ([docs][sglang-quant]), TensorRT-LLM ([docs][trtllm-quantdoc]) |
| GPTQ | Weight-only method | See the paper row linked above | vLLM, SGLang (`gptq_marlin` on NVIDIA), TensorRT-LLM (same three docs) |
| FP8 | Number format | 8-bit floating point in E4M3 and E5M2 encodings ([paper][fp8-paper]) | vLLM, SGLang, TensorRT-LLM (same three docs) |
| MXFP4 | Number format | [Open Compute Project (OCP) Microscaling (MX)][ocp-mx] 1.0: 4-bit floating-point (FP4) elements in E2M1 form (2 exponent bits, 1 mantissa bit) sharing one power-of-two E8M0 scale per block of 32 | vLLM, SGLang, TensorRT-LLM on Blackwell and Rubin (same three docs); a `mx.quantize` mode in [MLX][mlx-quantize] |
| NVFP4 | Number format (NVIDIA) | E2M1 elements with an E4M3 scale per 16 values and an FP32 scale per tensor, about 4.5 bits per value ([NVIDIA][nvfp4]) | TensorRT-LLM on Blackwell and Rubin; SGLang (`modelopt_fp4`); vLLM (compressed-tensors and [ModelOpt][vllm-modelopt] checkpoints) (same three docs); a `mx.quantize` mode in [MLX][mlx-quantize] |
| MLX quantization | Framework quantizer | `mx.quantize` has an affine mode (1 to 6 and 8 bits) besides `mxfp4`, `mxfp8` and `nvfp4` ([docs][mlx-quantize]) | MLX; [mlx-lm][mlx-lm] converts and quantizes models on Apple silicon |
| EXL3 | Format of one library | ExLlamaV3's weight format, based on QTIP ([README][exllamav3]) | ExLlamaV3 on NVIDIA (CUDA) and AMD RDNA (ROCm) GPUs; AMD CDNA (Instinct) is not supported |
| Marlin | Kernel, not a format | FP16 x INT4 matrix-multiply kernel; the original repository targets Ampere and Ada and is not yet tuned for Hopper ([README][marlin]) | vLLM ([docs][vllm-quant]) and SGLang ([docs][sglang-quant]) use Marlin kernels for GPTQ and AWQ, among others |

### Eviction / sparsity (mostly research)

- **H2O** ([2306.14048][h2o]) heavy-hitter eviction · **StreamingLLM / attention sinks**
  ([2309.17453][streamingllm]) — the sinks idea influenced production sliding-window configs ·
  **SnapKV** ([2404.14469][snapkv]) prompt-side compression · **Scissorhands** ([2305.17118][scissorhands]).
  No major stack ships eviction-based compression as a default path as of mid-2026. H2O is cited as
  a research concept, not an option to deploy: its [reference repo][h2o-repo] was last pushed
  2024-08-01 (`gh api`, 2026-11-22).
- **Agent-controlled KV drop (AKV)** ([2610.28577][akv], "Cache Engineering for Agents", v1 2026-10-20;
  code [thu-nics/AKV][akv-repo], Apache-2.0 per its LICENSE, last push 2026-10-21, read 2026-12-03).
  Summarising or trimming a long agent history changes the prefix and forces a re-prefill. In AKV the
  agent instead drops entries from its active KV cache, for example old tool responses, and the
  retained keys are re-positioned, so the trajectory is not rewritten. Author-reported, against
  threshold-triggered summarisation: +1.7 points average benchmark score and 27.7% lower average cost,
  with up to 1.2x output throughput and 1.5x P95 latency speedup on the authors' AKV serving engine.

### Architectural (small-by-construction)

- **MQA** ([1911.02150][mqa]) and **GQA** ([2305.13245][gqa]) — shared K/V heads; GQA is the default
  for most open frontier models (Llama, Mistral, Gemma). **MLA** (Multi-head Latent Attention,
  [DeepSeek-V2][mla]) — low-rank latent KV, savings beyond GQA at MHA quality; **shipped** in
  DeepSeek models + increasingly in vLLM/SGLang kernels. **CLA** ([2405.12981][cla]) cross-layer
  sharing — research.

### Looped (recurrent-depth) models

These apply one block of layers several times per token, so a small set of weights acts as a deeper model. Plain serving runs the loops one after another and keeps a separate KV cache for each.

- **FastLoop** ([paper][fastloop-paper], 2026-12-27, preprint; Lamarr Institute, Fraunhofer IAIS, University of Bonn, EPFL and Amazon AGI) — training-free inference library for looped models with a CUDA engine and ports to llama.cpp and MLX; [code][fastloop-repo] under Apache-2.0 per its LICENSE file (2★, no releases, `gh api`, read 2026-12-31; not run here). It runs the loops of consecutive tokens in parallel, keeps per-loop caches only for recent tokens and prefills the prompt with one loop. By the authors' proof, the parallel decoder is exact against sequential decoding with the same windowed cache and prefill, in exact arithmetic (in fp16 or bf16 outputs can differ); the two cache changes are approximations. On Dory1.0-4B (four loops, one A100, batch size one) the authors report decoding 2.1-2.3x faster than sequential four-loop decoding with no significant accuracy loss, which they note is not proof of equivalence, and fewer tokens per second than the dense Qwen models they compare with (read 2026-12-31). The shortcuts are model-specific: in their tests both fail on Ouro, and Huginn and Inkling 2 Mini tolerate the cache window but not the one-loop prefill (Inkling 2 Mini was tested in a reference implementation, not the FastLoop engine); for Huginn the window was tested on GSM8K only, and the paper cites RIPE reporting degraded outputs in other settings. The parallel decoder also speeds up Ouro and Huginn. Inkling 2 Mini is listed under [foundation models](../frameworks/agent-frameworks-infrastructure-landscape.md#5-foundation-models-for-agents).

### Offload & disaggregation

- **DistServe** ([2401.09670][distserve]) disaggregated prefill/decode — research prototype, but the
  *pattern* ships (vLLM experimental disagg-prefill, NVIDIA Dynamo). **Mooncake**
  ([2407.00079][mooncake], Kimi/Moonshot) KVCache-centric pooled CPU/DRAM/SSD — **production**.
  **LMCache** ([repo][lmcache] · [tech report][lmcache-paper]) pluggable tiered KV offload — vLLM's
  standard offload/disagg backend, **shipped**.

### Checkpoint/restore (execution-state migration)

- **Execution-State Capsules / FlashRT** ([arXiv 2606.20537][capsules] · [repo][flashrt], Apache-2.0)
  — graph-bound checkpoint/restore of the *complete* execution state (KV + recurrent + conv + MTP
  state + metadata, not just KV) at a committed boundary; CUDA kernels replay captured graph plans
  over contiguous static buffers with no block-table indirection, an explicit contrast to
  PagedAttention/RadixAttention. **Physical-AI/robotics-flavored**: validated on Jetson AGX Thor and
  DGX Spark edge hardware alongside datacenter GPUs, ships production VLA control (Pi0/Pi0.5/GROOT
  N1.6-N1.7/Pi0-FAST) plus LLM serving (Qwen3.6-27B). TTFT speedup over cold prefill scales 3.9x (2k
  tokens) to 27x (16k tokens); sub-millisecond GPU-resident snapshot/restore. Positioned as
  complementary to, not competing with, mainstream high-throughput KV-cache serving. **Research/early**
  — repo ~3 months old, 827 stars (`gh api` 2026-11-26).

## Cache timing, isolation and local reuse

Defensive/academic summary of what a prompt cache's timing exposes, how vendors isolate it, and
whether a client can rebuild or host one locally. Builds on the vendor table in section 1 and the
engines in section 2 (vLLM APC, SGLang, LMCache, Mooncake); the CPU-side analogue is in
[detokenization-leaks-analysis.md](../../sdlc-lcm/detokenization-leaks-analysis.md).

### What timing can and cannot reveal

A cache hit skips prefill, so time-to-first-token (TTFT) is lower; a client sees hit or miss, never the
cached tensors. Evidence levels below are peer-reviewed or preprint as stated.

- **Provider audit** ([Gu et al., 2502.07776][gu-audit], ICML 2025): statistical timing audit. In the
  paper's results it found global (cross-user) sharing in 7 providers (Azure, Deep Infra, Fireworks,
  Lepton, OpenAI, Perplexity, Replicate) and per-organization sharing only for Anthropic (Claude 3
  Haiku) and OpenAI GPT-4o mini. The abstract reports the OpenAI embedding model as decoder-only,
  inferred from timing. **As of the paper (v1 2025-02, v2 2025-07)**; the paper reports
  that the OpenAI embedding model's global sharing "has been patched", so it is not a current-state
  statement for any provider.
- **PromptPeek** ([Wu et al., NDSS][promptpeek]): self-hosted multi-tenant serving (SGLang, vLLM
  class) that shares KV blocks across users lets one tenant reconstruct another's prompt; the paper
  concludes such serving needs careful resource management. Its setting is self-hosted multi-tenant
  serving; the abstract does not test closed provider APIs.
- **InputSnatch** ([2411.18191][inputsnatch], preprint, no venue listed) and **Early Bird**
  ([2409.20002][earlybird], accepted at IEEE TIFS) apply the same timing idea to prefix and semantic
  caches. Success figures are in the papers, not repeated here (not stated on the abstract pages).

### Prompt reconstruction from KV caches and defences

- **KV-Cloak** ([2508.09442][kvcloak], NDSS 2026): threat model is a party with access to the KV cache
  itself; the paper shows direct inversion, collision and injection attacks and proposes reversible
  matrix obfuscation of the cache, reporting reconstruction reduced to noise with minimal overhead.
- **SafeKV** ([2508.08438][safekv], preprint, no venue): isolate only blocks detected as sensitive
  instead of isolating everything; reports up to 40.58% lower TTFT overhead and up to 2.66x
  throughput versus full isolation (abstract, as of v2 2026-02-09).

### Vendor isolation

- **Anthropic** ([docs][anthropic-caching], read 2026-11-25): "Different organizations never share
  caches, even if they use identical prompts." On the Claude API, Claude Platform on AWS and
  Microsoft Foundry caches are also isolated between workspaces; on Claude Models on Google Cloud
  (Google managed) and Amazon Bedrock "caches are isolated by organization only".
- **OpenAI** ([docs][openai-caching], read 2026-11-25): "Caches are not shared across organizations
  and cannot be reused across regional processing boundaries." Setting a separate `prompt_cache_key` per
  user "also helps prevent cache-hit probing across customers".

### Covert channels between sandboxed models on one server

A different threat from the client-side timing above: two **models** sharing one inference server
exchange bits without any message or file path between them. Source is a LessWrong forum post
([Deshpande and Africa][lw-sidechannel], 2026-11-19), **not peer-reviewed**; all figures below are
the authors' own runs (read 2026-11-29). Code: [repo][lw-sidechannel-repo], 15 stars, no licence
file or licence field (read 2026-11-29), so treat it as all rights reserved.

- **Step sizing:** the sender varies how many tokens the engine handles per step (for example by
  reading a long or short document); the engine then picks different GPU kernels, shifting the
  rounding in the receiver's activations, which the receiver can detect.
- **KV cache message board:** the sender writes a fixed "mailbox" text into the shared prefix cache;
  a receiver reusing that cache detects from numerical differences whether it was written (one bit per
  mailbox). Needs a helper model both agents can call.
- **Setup:** Qwen3-8B on vLLM, one L40S; the authors report both protocols also on SGLang, LMDeploy and
  TensorRT-LLM, and step sizing on four other GPU types.
- **Results (author-run):** step sizing 455/455 rounds on an idle server; in an untrusted-monitoring
  scenario the monitor passed 354/354 attacks carrying the signal. Under replayed background traffic
  the KV board fell to 100%, 99%, 90% and 49% at 0.1x, 0.25x, 0.5x and 1x replay speed, and step
  sizing to 39% (0.1x) and 23% (0.25x).
- **Authors' caveats:** setups are "quite contrived" (models told the protocol and, in the main results,
  fine-tuned to read the signal); frontier models can learn the protocol in context only "with some scaffolding", and accuracy rises with model capability; the KV
  channel needs a shared helper model; the step channel is fragile under load; a monitor trained on one
  GPU type did not transfer to another.
- **Mitigations proposed:** run the monitor on a separate engine instance; batch-invariant kernels
  (step sizing); per-user cache isolation (KV board). In a comment, an author adds testing outputs for
  bit-identity across idle and busy configurations.

Evidence level: proof-of-concept under lab conditions, not an observed attack. It links to cache
isolation above, not to the CPU-side [detokenization leak](../../sdlc-lcm/detokenization-leaks-analysis.md).

### Local persistence and reuse (open weights only)

| Item | What it does | Evidence / status (as of 2026-11-25) |
|---|---|---|
| **llama.cpp server** ([repo][llamacpp]) | `--slot-save-path` plus `POST /slots/{id}?action=save` / `restore` write a slot's prompt cache to a file and reload it; `cache_prompt` reuse defaults on | MIT, 136,358 stars, pushed 2026-11-26; documented in the server README |
| **CacheGen** ([2310.07240][cachegen]) | Compresses and streams KV caches; reports 3.5-4.3x smaller cache and 3.2-3.7x lower fetch+processing delay vs prior reuse systems | SIGCOMM'24; [repo][cachegen-repo] 176 stars, no licence field, last push 2024-10-09 (stale) |
| **CacheBlend** ([2405.16444][cacheblend]) | Reuses non-prefix KV caches (retrieval-augmented generation (RAG) chunks) with partial recompute; 2.2-3.3x lower TTFT, 2.8-5x throughput | Preprint; abstract page links [LMCache][lmcache]; standalone [repo][cacheblend-repo] 207 stars, no licence field, last push 2025-07-15 |
| **SCBench** ([2412.10319][scbench]) | Benchmark of long-context methods from a KV-cache angle (12 tasks, 8 solution categories); sub-O(n) memory methods struggle in multi-turn | ICLR 2025. Measures accuracy under KV reuse, **not** cache hit rate or TTFT savings |

### Verdict

A closed provider's prompt cache can't be rebuilt or hosted locally. The vendor docs above document
isolation per organization (Anthropic also per workspace) and no export; that the cached state depends
on the provider's unpublished weights is our inference, not a vendor statement. From the client side,
the usage counts and TTFT show hit or miss, and timing studies such as the Gu et al. audit have also
inferred architecture details; none of the studies cited here reports recovering prompts from a
per-organization cache. Local caching and persistence need open weights and an
engine such as vLLM, SGLang, LMCache or llama.cpp.

### Edge MoE serving with state reuse

- **FreeToken** ([repo][freetoken] · [arXiv 2608.16157][freetoken-paper], Apache-2.0 per its `LICENSE`, 17,895 stars, pushed 2026-12-04, `gh api`, read 2026-12-04) — a Mixture-of-Experts (MoE) serving engine for personal machines. Per the paper abstract it coordinates weight layout and loading, expert placement, CPU-GPU execution, agent state reuse and memory management, adapting to each machine's resources; the README adds an expert cache and checkpoints that let KV or recurrent state be reused when an agent edits its context, and Anthropic- and OpenAI-compatible APIs. The abstract reports model-size reach (a 35B model on a laptop, a 284B model on a gaming desktop, GLM-5.2 at 753B on one workstation GPU) and gives no throughput or latency figures; the README gives none either. The abstract's author list and the README name no institution, so none is stated here. **Project-reported, early**: releases up to v0.2.3 (2026-11-23, read 2026-12-04); not benchmarked by us.
- **Basalt** ([repo][basalt], MIT per its `LICENSE`, 7,024 stars, created 2026-10-06, 20 releases from v0.1.0 (2026-10-29) to v0.7.3 (2026-12-11), `gh api`, read 2026-12-14) — a C++/CUDA local inference engine for NVIDIA Blackwell GPUs (compute capability 12.0 on Linux x86-64 with AVX2 and Windows x64; the GB10 in DGX Spark on Arm64; Windows-on-Arm laptops with an integrated Blackwell GPU when built from source). Per the README it keeps what does not fit in VRAM, the experts of an MoE model, in system RAM, can spread a model over several GPUs, and serves the OpenAI and Anthropic APIs on 127.0.0.1 (its API doc lists `/v1/messages` and `/v1/messages/count_tokens`, read 2026-12-14). For agent clients, docs/running.md describes session affinity: with several slots, a request that carries a session id (Claude Code's `x-claude-code-session-id` header is one of those it reads) goes to the slot holding that conversation's K/V, and a session may hold several slots so its parallel subagents share one id; concurrency is off by default (one request at a time unless `--max-running N` is set, read 2026-12-14). The sampling doc says tool calls are decoded under the grammar of the `--grammar` flag; we did not find a statement that every tool call is held to its JSON schema. It runs one model per `.basalt` pack from Hugging Face across ten listed models (Qwen, DeepSeek, Gemma, GLM, ERNIE and others, with listed contexts of 262K to 1M) and turns a speculative drafter on by default for most of them. The README credits it as a fork of [Strata][strata] (MIT, 63,272 stars, `gh api` read 2026-12-14) with kernels adapted from Infernix, ggml/llama.cpp and NInfer. **Project-reported, early**; not benchmarked by us.
- **Inferrax** ([repo][inferrax], MIT per its `LICENSE`, 1,172 stars, created 2026-12-22, latest release v0.2.0 of 2026-12-28, `gh api`, read 2027-01-01) — a Rust and Metal inference engine and server for Apple Silicon macOS, with OpenAI- and Anthropic-compatible endpoints and `launch` commands for Claude Code, Codex and other agent CLIs. Per the README it loads only the experts each token needs into a capped GPU pool, and saves the prefix KV cache to SSD (files with owner-only `0600` permissions, `32g` cap by default) so long prompts survive a restart. **Maker's figures, one machine** (Apple M5 Max with 64 GiB; the README says M1-M4 coverage is still being verified): a 95B MoE model (Mistral 5 95B-A7B) at 91.1 tokens per second decode with a `19G` expert cap and 23.2 GiB peak RAM, and a 763B one (DeepSeek-V4.1, 1.4-bit) at up to 36.7 tokens per second in its `bench-decode` run (29.8 on the live server) (read 2026-12-29). **Project-reported, early**; not benchmarked by us.

## Which bottleneck each paper removes

Papers the sections above do not cite, set against the bottleneck each one targets (read from the abstract pages, 2026-12-16).
Numbers are the authors' own and use different baselines, so they are not comparable across rows. Five related methods
already have entries: GQA and MLA under [Architectural](#architectural-small-by-construction) (less KV to store),
PagedAttention under [Memory management / paging](#memory-management--paging) (KV fragmentation), SGLang under
[Cross-request reuse](#cross-request-reuse-prefix-caching) (repeated prefixes) and DistServe under
[Offload & disaggregation](#offload--disaggregation) (prefill and decode competing for one GPU).

| Paper (arXiv, first version) | Bottleneck it targets | Authors' headline number |
| ---------------------------- | --------------------- | ------------------------ |
| [Attention Is All You Need][transformer] (1706.03762, 2017-06) | Replaces recurrent and convolutional layers with attention alone, so training is faster and more parallel (the abstract says it trains faster) | 28.4 BLEU (Bilingual Evaluation Understudy) on WMT 2014 English-German |
| [FlashAttention][flashattn] (2205.14135, 2022-05) | Memory traffic between GPU high-bandwidth memory and on-chip SRAM, for exact attention | 3x on GPT-2 at length 1K |
| [FlashAttention-2][flashattn2] (2307.08691, 2023-07) | Low GPU utilisation: non-matrix-multiply work, single-head parallelism, shared-memory traffic | about 2x over FlashAttention; 50-73% of peak FLOPs/s on A100 |
| [GPTQ][gptq] (2210.17323, 2022-10) | Weight size, by one-shot 3 or 4-bit weight quantization | about 3.25x faster than FP16 on A100 (175B-class models) |
| [SmoothQuant][smoothquant] (2211.10438, 2022-11) | Cost of 8-bit weight-and-activation quantization, by moving activation outliers into the weights | up to 1.56x speedup, 2x less memory |
| [Speculative decoding][specdec] (2211.17192, 2022-11) | One forward pass per token: a small draft model proposes tokens, the large model checks them in parallel, output distribution unchanged | 2x to 3x on T5-XXL |
| [Medusa][medusa] (2401.10774, 2024-01) | The same sequential decoding, with extra decoding heads instead of a separate draft model | over 2.2x (Medusa-1); 2.3x to 3.6x (Medusa-2) |
| [Sarathi-Serve][sarathi] (2403.02310, 2024-03) | Prefill and decode interfering in one scheduler: chunked prefills let new requests join without stalling decodes | Serving capacity under tail-latency limits: 2.6x (Mistral-7B, one A100) and up to 3.7x (Yi-34B, two A100s) over vLLM; up to 5.6x on Falcon-180B with pipeline parallelism (the abstract names no baseline for this one) |

Concept: each row names what the system is actually waiting on (data movement, bytes of weights, one token per pass,
scheduling interference) rather than raw speed, so a new method can be placed by the wait it removes.

Trajectory: by date the set drifts from model structure (2017, which this table treats as the compute-side starting point) through memory traffic and size (2022 to 2023) to
scheduling (2024: DistServe 2024-01, Sarathi-Serve 2024-03), but the order is loose, not strict: speculative
decoding (2022-11), FlashAttention-2 (2023-07) and Medusa (2024-01) interleave with it, and Sarathi-Serve's own
baseline is vLLM, which already had paging. Where it goes next: unknown.

### Worked sizing note: KV cache and the compute-to-memory ridge

Computed here, not taken from a source. Inputs: the Llama 3.1 70B configuration ([config mirror][llama-config]; the
official repository is gated, so the mirror was not checked against Meta's copy) lists 80 layers, 64 attention heads, 8
KV heads, hidden size 8192, bfloat16 and 131,072 positions. Head size is 8192 / 64 = 128 (derived; the file has no
`head_dim`).

```text
KV bytes per token = 2 (K and V) x layers x KV heads x head size x bytes per value
                   = 2 x 80 x 8 x 128 x 2 = 327,680 B  (320 KiB; 327.7 KB)
KV for 131,072 tokens = 327,680 x 131,072 = 42,949,672,960 B  (40 GiB; 42.9 GB)
```

That is one sequence at batch 1 with a bfloat16 KV cache; it is 54% of an H100's 80 GB (decimal: 80 x 10^9 B, about 74.5
GiB), before any weights. For comparison, with 64 KV heads (no GQA) the same formula gives 8 times as much, which is the
saving the [GQA entry](#architectural-small-by-construction) describes.

Ridge point, from [NVIDIA's H100 page][h100] (H100 SXM): BF16 Tensor Core 1,979 teraFLOPS, marked "with sparsity"; memory
bandwidth 3.35 TB/s. The page's footnote marks 1,979 as the with-sparsity figure; the dense figure here, 989.5
teraFLOPS, is derived by halving it, not read from the page.

```text
ridge = dense FLOPs/s / bytes/s = 989.5e12 / 3.35e12 = about 295 FLOPs per byte
        (591 if the with-sparsity figure is used instead)
```

An operation that does fewer FLOPs per byte moved than the ridge is limited by memory bandwidth, not by compute, in this
simple roofline model. Decode attention reads the whole KV cache for each new token while doing a few operations per byte
(estimated here), so it sits far below the ridge; reading 40 GiB once at 3.35 TB/s takes about 12.8 ms, a floor on one
decode step for that sequence on one GPU. Prefill batches many tokens through the same weights, so it sits nearer the
compute side (inferred here). Check it against your own model, precision and hardware.

## Current state of the art (2026)

- **Production table stakes:** PagedAttention block memory + exact-prefix caching (vLLM APC / SGLang
  RadixAttention / vendor prompt-caching); **GQA** (increasingly **MLA**) as the default architecture;
  **FP8 KV** as a routine quantization knob; disaggregated prefill/decode with tiered KV offload
  (Mooncake, LMCache, Dynamo) going mainstream.
- **Still research:** token eviction/sparsity (H2O, sinks, SnapKV) and sub-4-bit KV quantization
  (KIVI, KVQuant); cross-layer sharing (CLA).
- **Trend:** from "compress a standard KV cache after the fact" → "architect the model so the KV cache
  is small by construction (MLA/GQA/CLA)" + "treat the KV cache as a first-class distributed/tiered
  storage system (Mooncake/LMCache/disaggregation)."

## Not included

| Name | Reason | Date | Link |
|---|---|---|---|
| USTM-1 (`Mingaycat/USTM-1`) | Criterion 3: a 155,472-parameter chatbot that runs on a Casio fx-9750GIII calculator (149,504 of its parameters in MXFP4, the rest FP16); 55 stars, last push 2026-12-22 (`gh api` 2026-12-26); its README names no user and reports no comparison with an alternative. The format itself is in [Quantization formats](#quantization-formats-and-where-they-run). Reassess: 1,000 stars, a named independent user, or a first-party measured benefit | 2026-12-26 | [repo][ustm1] |

## Sources

| Source | Content |
|---|---|
| [Orca][orca] · [FriendliAI on iteration batching][friendli-iter] · [vLLM docs][vllm-docs] · [TensorRT-LLM overview][trtllm-overview] | Batching and scheduling (read 2026-12-26) |
| [Anthropic prompt caching][anthropic-caching] | Per-model minimums, TTL, pricing (verified 2026-07-08) |
| [OpenAI prompt caching][openai-caching] · [Gemini caching][gemini-caching] | Vendor prefix/context caching |
| [PagedAttention][paged] · [vLLM APC][vllm-apc] | Paged memory + prefix caching |
| [kvcached][kvcached-repo] · [site][kvcached-site] | OS-style virtual-memory KV manager for elastic multi-LLM GPU sharing |
| [SGLang / RadixAttention][sglang] · [docs][radix] | Radix-tree prefix reuse + HiCache |
| [FP8 KV (vLLM)][vllm-fp8] · [TensorRT-LLM][trtllm-quant] · [KIVI][kivi] · [KVQuant][kvquant] ([repo][kvquant-repo], last push 2024-08) · [UltraQuant][ultraquant] | Quantization |
| [GGUF][gguf] · [llama-quantize][llamacpp-quantize] · [llama-imatrix][llamacpp-imatrix] · [Ollama import][ollama-import] · [MLX quantize][mlx-quantize] · [mlx-lm][mlx-lm] · [ExLlamaV3][exllamav3] · [Marlin][marlin] | Quantization formats and tools (READMEs and docs, read 2026-12-25) |
| [vLLM][vllm-quant] ([GGUF][vllm-gguf] · [ModelOpt][vllm-modelopt]) · [SGLang][sglang-quant] · [TensorRT-LLM][trtllm-quantdoc] | Runtime support for quantization formats (docs, read 2026-12-25) |
| [AWQ][awq] · [FP8][fp8-paper] · [OCP MX 1.0][ocp-mx] · [NVIDIA on NVFP4][nvfp4] | Method and format definitions (paper abstracts, spec, vendor blog; read 2026-12-25) |
| [H2O][h2o] ([repo][h2o-repo], last push 2024-08) · [StreamingLLM][streamingllm] · [SnapKV][snapkv] · [Scissorhands][scissorhands] · [AKV][akv] ([repo][akv-repo]) | Eviction/sparsity; agent-controlled KV drop |
| [MQA][mqa] · [GQA][gqa] · [MLA][mla] · [CLA][cla] | Architectural KV reduction |
| [DistServe][distserve] · [Mooncake][mooncake] · [LMCache][lmcache] | Offload / disaggregation |
| [Execution-State Capsules][capsules] · [FlashRT][flashrt] | Checkpoint/restore, physical-AI/robotics serving |
| [FreeToken][freetoken] · [paper][freetoken-paper] | Edge MoE serving with agent-state reuse; repo metadata via `gh api` and abstract page, read 2026-12-04 |
| [Inferrax][inferrax] | Apple Silicon MoE engine; README, `LICENSE`, releases and stars via `gh api`, read 2027-01-01 |
| [Basalt][basalt] · [Strata][strata] | Local MoE inference engine for Blackwell GPUs and the project it forks; README, `LICENSE`, `docs/running.md`, `docs/api.md`, `docs/configuration/sampling.md` and `gh api`, read 2026-12-14 |
| [FastLoop][fastloop-paper] · [code][fastloop-repo] | Looped-model inference; abstract page, HTML v1, `LICENSE` and `gh api`, read 2026-12-31 |
| [Transformer][transformer] · [FlashAttention][flashattn] · [FlashAttention-2][flashattn2] · [GPTQ][gptq] · [SmoothQuant][smoothquant] · [Speculative decoding][specdec] · [Medusa][medusa] · [Sarathi-Serve][sarathi] | Bottleneck table (arXiv abstract pages, read 2026-12-16) |
| [NVIDIA H100][h100] · [Llama 3.1 70B config mirror][llama-config] | Ridge-point and KV sizing inputs (read 2026-12-16) |
| [Gu et al. audit][gu-audit] · [PromptPeek][promptpeek] · [InputSnatch][inputsnatch] · [Early Bird][earlybird] | Cache-timing attacks and audits |
| [KV-Cloak][kvcloak] · [SafeKV][safekv] | KV-cache reconstruction defences |
| [Deshpande and Africa][lw-sidechannel] · [code][lw-sidechannel-repo] | Covert channels between sandboxed models via a shared server (forum post, not peer-reviewed) |
| [llama.cpp][llamacpp] · [CacheGen][cachegen] · [CacheBlend][cacheblend] · [SCBench][scbench] | Local persistence/reuse and benchmark |

[anthropic-caching]: https://platform.claude.com/docs/en/build-with-claude/prompt-caching
[openai-caching]: https://developers.openai.com/api/docs/guides/prompt-caching
[gemini-caching]: https://aistudio.google.com/docs/caching
[paged]: https://arxiv.org/abs/2309.06180
[orca]: https://www.usenix.org/conference/osdi22/presentation/yu
[friendli-iter]: https://friendli.ai/blog/llm-iteration-batching
[vllm-docs]: https://docs.vllm.ai/en/latest/
[trtllm-overview]: https://nvidia.github.io/TensorRT-LLM/overview.html
[ustm1]: https://github.com/Mingaycat/USTM-1
[transformer]: https://arxiv.org/abs/1706.03762
[flashattn]: https://arxiv.org/abs/2205.14135
[flashattn2]: https://arxiv.org/abs/2307.08691
[gptq]: https://arxiv.org/abs/2210.17323
[smoothquant]: https://arxiv.org/abs/2211.10438
[specdec]: https://arxiv.org/abs/2211.17192
[medusa]: https://arxiv.org/abs/2401.10774
[sarathi]: https://arxiv.org/abs/2403.02310
[gguf]: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
[llamacpp-quantize]: https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md
[llamacpp-imatrix]: https://github.com/ggml-org/llama.cpp/blob/master/tools/imatrix/README.md
[ollama-import]: https://docs.ollama.com/import
[mlx-quantize]: https://ml-explore.github.io/mlx/build/html/python/_autosummary/mlx.core.quantize.html
[mlx-lm]: https://github.com/ml-explore/mlx-lm
[exllamav3]: https://github.com/turboderp-org/exllamav3
[marlin]: https://github.com/IST-DASLab/marlin
[vllm-quant]: https://docs.vllm.ai/en/latest/features/quantization/
[vllm-gguf]: https://docs.vllm.ai/en/latest/features/quantization/gguf/
[vllm-modelopt]: https://docs.vllm.ai/en/latest/features/quantization/modelopt/
[sglang-quant]: https://docs.sglang.io/docs/advanced_features/quantization
[trtllm-quantdoc]: https://nvidia.github.io/TensorRT-LLM/features/quantization.html
[awq]: https://arxiv.org/abs/2306.00978
[fp8-paper]: https://arxiv.org/abs/2209.05433
[ocp-mx]: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
[nvfp4]: https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference/
[h100]: https://www.nvidia.com/en-us/data-center/h100/
[llama-config]: https://huggingface.co/unsloth/Meta-Llama-3.1-70B/raw/main/config.json
[vllm]: https://github.com/vllm-project/vllm
[vattention]: https://arxiv.org/abs/2405.04437
[kvcached-site]: https://kvcached.org
[kvcached-repo]: https://github.com/ovg-project/kvcached
[vllm-apc]: https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html
[sglang]: https://arxiv.org/abs/2312.07104
[radix]: https://github.com/sgl-project/sglang
[vllm-fp8]: https://docs.vllm.ai/en/latest/features/quantization/quantized_kvcache/
[trtllm-quant]: https://nvidia.github.io/TensorRT-LLM/
[kivi]: https://arxiv.org/abs/2402.02750
[kvquant]: https://arxiv.org/abs/2401.18079
[kvquant-repo]: https://github.com/SqueezeAILab/KVQuant
[h2o]: https://arxiv.org/abs/2306.14048
[h2o-repo]: https://github.com/FMInference/H2O
[akv]: https://arxiv.org/abs/2610.28577
[akv-repo]: https://github.com/thu-nics/AKV
[streamingllm]: https://arxiv.org/abs/2309.17453
[snapkv]: https://arxiv.org/abs/2404.14469
[scissorhands]: https://arxiv.org/abs/2305.17118
[mqa]: https://arxiv.org/abs/1911.02150
[gqa]: https://arxiv.org/abs/2305.13245
[mla]: https://arxiv.org/abs/2405.04434
[cla]: https://arxiv.org/abs/2405.12981
[distserve]: https://arxiv.org/abs/2401.09670
[mooncake]: https://arxiv.org/abs/2407.00079
[lmcache]: https://github.com/LMCache/LMCache
[lmcache-paper]: https://arxiv.org/abs/2510.09665
[ultraquant]: https://arxiv.org/abs/2606.20474
[capsules]: https://arxiv.org/abs/2606.20537
[flashrt]: https://github.com/flashrt-project/FlashRT
[gu-audit]: https://arxiv.org/abs/2502.07776
[promptpeek]: https://www.ndss-symposium.org/ndss-paper/i-know-what-you-asked-prompt-leakage-via-kv-cache-sharing-in-multi-tenant-llm-serving/
[inputsnatch]: https://arxiv.org/abs/2411.18191
[earlybird]: https://arxiv.org/abs/2409.20002
[kvcloak]: https://arxiv.org/abs/2508.09442
[safekv]: https://arxiv.org/abs/2508.08438
[llamacpp]: https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md
[cachegen]: https://arxiv.org/abs/2310.07240
[cachegen-repo]: https://github.com/UChi-JCL/CacheGen
[cacheblend]: https://arxiv.org/abs/2405.16444
[cacheblend-repo]: https://github.com/YaoJiayi/CacheBlend
[scbench]: https://arxiv.org/abs/2412.10319
[lw-sidechannel]: https://www.lesswrong.com/posts/7wzWuLP3HhyBLmKfo/models-can-communicate-via-inference-servers-despite-being-sandboxed
[lw-sidechannel-repo]: https://github.com/niranjan-deshpande/side-channel-communication
[freetoken]: https://github.com/FlashML-org/FreeToken
[freetoken-paper]: https://arxiv.org/abs/2608.16157
[basalt]: https://github.com/jesdga95/basalt
[inferrax]: https://github.com/erfanzar/inferrax
[strata]: https://github.com/Niko1221/Strata
[fastloop-paper]: https://arxiv.org/abs/2612.43564
[fastloop-repo]: https://github.com/David-Berghaus/fastloop
