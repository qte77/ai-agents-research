---
title: World Models Landscape
purpose: World models agents can use as simulators or planners. World Labs Atlas (with its MCP server) in depth, six comparable models, trajectory and name clashes.
created: 2026-12-14
updated: 2026-12-14
status: assess
---

**Details:** Every fact below was read at a first-party page or repo on 2026-12-14 (see [Sources](#sources)). Quality
and benchmark figures are vendor claims; none was reproduced here.

## What It Is

A *world model*, as the vendors below use the term, learns how a scene looks and changes, and then generates or
predicts it under control inputs (camera moves, text prompts, robot actions). For agents this matters in three ways:

1. **As a simulator.** An embodied or robotic agent can be trained or tested in a generated environment instead of a real one.
2. **As a planner.** An action-conditioned model predicts the result of an action before the agent takes it.
3. **As a tool.** A coding agent can call a hosted world model to build 3D assets, for example over the Model Context Protocol (MCP).

The models split into two lineages:

- **Video or 3D generators:** Atlas, Marble, Genie, Cosmos, GWM-1, HunyuanWorld, Matrix-Game.
- **Latent predictive models:** V-JEPA 2-AC. These plan in an embedding space and generate no pixels.

For a self-improvement loop where the world model also chooses actions and training data, see the recursive self-improvement (RSI) entry
[RSI-Anything](../reference/weco-aide-recursive-self-improvement-analysis.md#rsi-anything--world-models-choose-actions-and-training-data-added-2026-12-03).

## World Labs Atlas

**Who:** World Labs, now part of AMD.

- AMD announced the all-stock deal, valued at about $8.2 billion, on 2026-09-28 ([AMD][amd-announce]).
- The acquisition completed on 2026-11-16; Fei-Fei Li joined AMD as executive vice president and chief scientist ([AMD][amd-complete]).

**What it is.** Atlas was announced on 2026-09-01 ([blog][wl-atlas]). It is an "omni" model pretrained from scratch
to work on text, images, video and 3D. The technical section says it currently works on text, images, camera poses
and 3D depth maps, with video handled as image sequences.

- **Video:** generates up to one minute at 1440p, with camera geometry as a native input.
- **3D:** reconstructs a scene from one to dozens of images (it can use more than a hundred) and outputs point clouds
  or 3D Gaussian splats.

**Access.**

- **Hosted:** web apps and a developer API ([blog][wl-atlas]).
- **Weights:** the paper post says World Labs plans to release code and weights in early 2027 ([paper post][wl-atlas-paper]).
- **Paper:** "Atlas: Autoregressive View Synthesis from Reconstruction to Generation", [arXiv 2612.12474][atlas-arxiv], submitted 2026-12-08.
- **Frameboy:** a research preview that streams frames from cloud GPUs to the browser at up to 15 fps
  ([blog, 2026-11-05][wl-atlas-rt]).
- **Price:** 1,000 credits per US dollar; one Frameboy session of up to a minute costs 500 credits ($0.50)
  ([billing][wl-billing]).

**Agent surface.** This is why Atlas gets a section of its own.

- **MCP server:** a hosted server at `https://api.atlas.worldlabs.ai/mcp` ([docs][wl-mcp]).
  - Sign-in is with the World Labs account; there is no API key.
  - Fixed tools: `list_projects`, `import_image`, `create_image_upload`, `get_operation` and `get_asset`.
  - Per-task tools, whose names come from `list_projects`.
- **Agent skills:** the [`worldlabsai/skills`][wl-skills] repo (Apache-2.0, 31 stars, last push 2026-11-12, `gh api` 2026-12-14).

**Vendor benchmarks (not reproduced).**

- **Camera control:** third-party raters preferred Atlas's camera control over five video models. Win rates ran from
  75% (MiniMax H3) to 94% (Seedance 2.5) ([Atlas post][wl-atlas]; the chart labels are partly garbled).
- **3D reconstruction:** given ground-truth camera poses, the paper post reports an absolute relative depth error
  (AbsRel), averaged over seven depth benchmarks, of 25.5 × 10⁻³, against 29.1 × 10⁻³ for the next best method
  ([paper post][wl-atlas-paper]).

**Marble**, World Labs' earlier product, has been generally available since 2025-11-12. It builds 3D worlds and exports
them as Gaussian splats, meshes or video ([blog][wl-marble]).

## Comparable world models

| Model | Maker | Access and licence | What it does | Agent angle |
|---|---|---|---|---|
| [Genie 4][genie] | Google DeepMind | Hosted preview: Project Genie (starting with eligible Google AI Ultra subscribers), Gemini API, Google AI Studio | Real-time worlds changed by natural-language prompts, with generated audio; builds on Gemini family capabilities | DeepMind names it as a place where agents such as SIMA could learn skills, and shows experiments with Gemini Robotics |
| [Cosmos 3][cosmos] | NVIDIA | Open: code and models under OpenMDW-1.1 (per README); 12,614 stars | One model family that "sees, reasons, simulates, and acts". Super 64B and Nano 16B (May 2026), Edge 4B for on-device use on Jetson or RTX Pro 6000 (July 2026), plus driving variants post-trained from Nano | Recipes the README calls agent-runnable; synthetic data and simulation, with driving variants |
| [V-JEPA 2 / 2-AC][vjepa2] | Meta | Open: mostly MIT, some files Apache-2.0; 4,987 stars | Self-supervised video encoder. V-JEPA 2-AC is a latent world model conditioned on actions; V-JEPA 2.1 released 2026-03-16 | Robot planning from image goals, without generating pixels |
| [GWM-1][runway-gwm] | Runway | Hosted | Real-time, autoregressive model built on Gen-4.5 (2025-12-11), in three variants: Worlds, Avatars, Robotics. The page lists video up to 2 minutes and 720p as separate features | Runway says it is working toward one base model across domains and action spaces |
| [HunyuanWorld-Voyager][voyager] | Tencent | Weights under the Tencent community licence, which excludes the EU, UK and South Korea and needs a separate licence above 1M monthly users; 1,618 stars | Explorable 3D world generation | Check the licence before any EU use |
| [Matrix-Game][matrix-game] | Skywork AI | Open: v4.0 Apache-2.0, repo root MIT, earlier versions keep their own terms; 3,054 stars | A series of open interactive world models | Open option for game-like environments |

Star counts and licence fields are from `gh api` on 2026-12-14. Genie 4 has no release date on its page.

## Trajectory

- **Simulators for embodied agents.** Atlas (Real-to-Sim for navigation and manipulation), Cosmos (synthetic data and driving simulation) and
  Genie (SIMA, Gemini Robotics) all pitch world models as places to generate or test robot and agent behaviour.
- **One model that perceives, predicts and acts.** Cosmos 3 states this as its design. Runway states it as its goal.
- **Real time.** Frameboy (15 fps) and GWM-1 move from offline rendering to interactive streams.
- **Agent-native access.**
  - Atlas ships a documented MCP server and agent skills for its world model.
  - Runway offers an MCP connection, but whether it covers GWM-1 was not checked.
  - The others offer hosted apps, APIs or open weights.
- **Consolidation and openness diverge.** World Labs is now part of AMD and still hosted-only. NVIDIA, Meta, Skywork
  and Tencent publish weights, with licences ranging from MIT to territory-restricted.

## Fit for this estate

Checked 2026-12-14: the descriptions of all 178 qte77 repos, matched on 3D, simulation, vision, CAD, render,
digital twin, robot, spatial, scene and world; the READMEs of the matches were then read.

- **[so101-biolab-automation](https://github.com/qte77/so101-biolab-automation)** trains SO-101 arms with LeRobot. It
  would fit: action-conditioned planning (V-JEPA 2-AC), synthetic data (Cosmos) and Real-to-Sim (Atlas). The repo is
  archived (`gh api` 2026-12-14, last push 2026-11-24), so no issue was opened there.
- **[agentic-cax-gauge](https://github.com/qte77/agentic-cax-gauge)** checks exported CAD meshes. No fit identified: world
  models output scenes and depth, not toleranced part geometry. Reconstructing a printed part from photos to
  compare against its CAD model is a possible lead, not tested here.
- **[paperverse](https://github.com/qte77/paperverse)** renders a 3D point cloud of papers in the browser. No fit
  identified beyond a shared interest in 3D rendering. The other matches (lab vision, a MuJoCo protocol
  visualiser, a lab-protocol-to-robot-code benchmark, pipetting) showed no clear fit either.

## Name clashes

- **[Atlas-World-Model/atlas](https://github.com/Atlas-World-Model/atlas)** is unrelated to World Labs.
  - It is an autonomous agent whose memory comes from ranked Farcaster answers, not a generative world model.
  - AGPL-3.0, 6 stars, last push 2026-05-29 (`gh api` 2026-12-14).
  - Not added beyond this note.
- **papapitufo/atlas** is a code-navigation tool, listed under
  [CC-code-tooling-landscape.md § Not included](../../cc-community/CC-code-tooling-landscape.md#not-included).
- **Kosmos** in [research-agents-landscape.md](../knowledge-management/research-agents-landscape.md) is a research agent, not NVIDIA Cosmos.
- **Genie** in [databricks-genie-analysis.md](databricks-genie-analysis.md) is a Databricks product, not DeepMind's.

## Sources

| Source | Content |
|---|---|
| [World Labs: Atlas][wl-atlas] | Announcement 2026-09-01: inputs, outputs, access, camera-control and reconstruction benchmarks (read 2026-12-14) |
| [World Labs: Atlas paper post][wl-atlas-paper] | Paper summary, reconstruction figures, early-2027 weights plan (read 2026-12-14) |
| [arXiv 2612.12474][atlas-arxiv] | Atlas technical report, submitted 2026-12-08 |
| [World Labs: Atlas real time][wl-atlas-rt] | Frameboy research preview, 2026-11-05, up to 15 fps (read 2026-12-14) |
| [Atlas docs: MCP][wl-mcp] and [billing][wl-billing] | MCP endpoint, sign-in, tools; credits and Frameboy price (read 2026-12-14) |
| [worldlabsai/skills][wl-skills] | Agent skills repo |
| [World Labs: Marble][wl-marble] | Marble general availability 2025-11-12, export formats |
| AMD press releases [1299][amd-announce] and [1306][amd-complete] | Deal announced 2026-09-28; completed 2026-11-16 |
| [Google DeepMind: Genie][genie] | Genie 4 page (read 2026-12-14) |
| [NVIDIA/Cosmos][cosmos] | Cosmos 3 README: tiers, dates, licence, recipes |
| [facebookresearch/vjepa2][vjepa2] | V-JEPA 2, 2-AC and 2.1; licence section |
| [Runway: GWM-1][runway-gwm] | GWM-1 announcement, 2025-12-11 |
| [Tencent-Hunyuan/HunyuanWorld-Voyager][voyager] | README and LICENSE |
| [SkyworkAI/Matrix-Game][matrix-game] | README and licence notes |

[wl-atlas]: https://worldlabs.ai/blog/atlas
[wl-atlas-paper]: https://worldlabs.ai/blog/atlas-paper
[atlas-arxiv]: https://arxiv.org/abs/2612.12474
[wl-atlas-rt]: https://worldlabs.ai/blog/atlas-realtime
[wl-mcp]: https://docs.atlas.worldlabs.ai/mcp
[wl-billing]: https://docs.atlas.worldlabs.ai/billing
[wl-skills]: https://github.com/worldlabsai/skills
[wl-marble]: https://worldlabs.ai/blog/marble-world-model
[amd-announce]: https://ir.amd.com/news-events/press-releases/detail/1299
[amd-complete]: https://ir.amd.com/news-events/press-releases/detail/1306
[genie]: https://deepmind.google/models/genie/
[cosmos]: https://github.com/NVIDIA/Cosmos
[vjepa2]: https://github.com/facebookresearch/vjepa2
[runway-gwm]: https://runway.com/research/introducing-runway-gwm-1
[voyager]: https://github.com/Tencent-Hunyuan/HunyuanWorld-Voyager
[matrix-game]: https://github.com/SkyworkAI/Matrix-Game
