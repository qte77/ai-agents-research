---
title: "Introduction to Autonomous Robots (Open Textbook)"
purpose: Background reading on embodied autonomous agents — mechanics, sensing, planning, and coordination
created: 2026-06-13
updated: 2026-12-16
status: assess
---

## What It Is

*Introduction to Autonomous Robots: Mechanisms, Sensors, Actuators, and Algorithms* is a university-level open textbook by Nikolaus Correll, Bradley Hayes, Christoffer Heckman, and Alessandro Roncone (all at the University of Colorado Boulder). Published by MIT Press (1st ed., 2022; ISBN 9780262047555), it covers the computational foundations of mobile and manipulating robots — from kinematics and sensing to path planning, SLAM, and multi-robot coordination.

The LaTeX source is hosted on GitHub under a Creative Commons CC-BY-NC-ND 4.0 licence, permitting non-commercial use with attribution. MIT Press holds copyright over the compiled print edition; no ready-made PDF is distributed online, but readers can compile one from source via LaTeX or Overleaf. The book is also available for purchase on Amazon.

| Detail | Value |
|---|---|
| Authors | Correll, Hayes, Heckman, Roncone |
| Publisher | MIT Press, Cambridge MA |
| Edition / year | 1st, 2022 |
| ISBN | 9780262047555 |
| Source licence | CC-BY-NC-ND 4.0 |
| LaTeX source | [GitHub repo][gh-repo] |
| Project site | [introduction-to-autonomous-robots.github.io][web-book] |

## Scope / Contents

Chapters are inferred from the LaTeX source tree (`chapters/` directory in the GitHub repo):

| Area | Chapters / topics |
|---|---|
| **Foundations** | Linear algebra, statistics, trigonometry, coordinate systems |
| **Kinematics** | Forward, inverse, and differential kinematics; forces |
| **Locomotion & manipulation** | Locomotion, grasping, manipulation |
| **Sensing & perception** | Sensors, vision, features |
| **Probabilistic methods** | Error propagation, localization, mapping, SLAM |
| **Planning** | Path planning, task execution |
| **Learning** | Backpropagation, deep learning |
| **Multi-robot** | Swarm and coordination (implicit in task-execution and planning chapters) |

The book is accompanied by MATLAB and Mathematica (Wolfram Language) worked examples and homework sets.

## Relevance to ai-agents-research

This is **adjacent / background reading**, not a tool or framework. The connection is conceptual: autonomous robots are physical embodiments of the same agent loop (perceive → reason → act → observe) that software agents implement in code.

**What transfers:**

- Planning under uncertainty (probabilistic localization, SLAM) is a well-studied analogue for software agents reasoning over partial information.
- Sensing-to-action loops and error propagation give rigorous mathematical grounding to feedback cycles that software-agent designers treat informally.
- Multi-robot coordination literature (task allocation, decentralised control) is a direct predecessor to multi-agent orchestration patterns.

**What does not transfer:**

- Kinematics, actuator physics, locomotion, and grasping are hardware-specific and have no software-agent equivalent.
- SLAM and vision chapters assume physical sensors and spatial environments; LLM coding agents have no spatial grounding.
- The book predates LLM-based agents entirely; it does not address prompt engineering, tool use, or language-model reasoning.

**Verdict:** Useful as a conceptual reference for researchers bridging the robotics and software-agent traditions, or when designing multi-agent coordination schemes that benefit from formal treatment. Not applicable to day-to-day Claude Code or LLM-agent implementation work.

## LLM-driven robot use: Fast-RUA (read 2026-12-16)

The textbook predates LLM agents, so this entry covers one recent paper where the agent loop above is run by a language model.
[Fast-RUA][fastrua-paper] (arXiv 2612.06021, v1 2026-12-03, v3 2026-12-09) post-trains an open-weight model (Qwen3.8-27B) as a
"robot-use agent": it writes Python that calls 3D perception tools, so the model skips camera-geometry arithmetic, and it
answers in short reasoning, with a per-turn decision under one second (authors' claim). The recipe is supervised fine-tuning on
33,932 decision steps (2,793 trajectories) of concise expert traces from a frontier model (GPT-6 Astra), then reinforcement
learning (GRPO, binary reward) on LIBERO. The authors report 50.8% zero-shot success on the 120 held-out RoboLab tasks, up from
20.0% for the base model with the harness (42.1% after fine-tuning alone), and 70% (35 of 50) against 18% (9 of 50) on five
real Franka tasks with 10 trials each. The paper's 88.76% on LIBERO is a training success rate during RL, not a held-out
result; keep it apart from the 50.8%. The real-robot checkpoint also saw extra RoboLab trajectories in fine-tuning
(paper, section 4.4), so "zero-shot" there is weaker than on the simulated test. All numbers are the authors' own, from one lab.
The [repo][fastrua-repo] is Apache-2.0 (GitHub API, read 2026-12-16) and its README lists released code, checkpoints and
datasets; we did not check the licence of each checkpoint or dataset.

- **Concept:** distil a frontier model's short traces into a small local model, then use RL to close the gap, and read a
  headline number by asking whether it is a training curve or a held-out test.
- **Trajectory:** follows PEAR, an earlier method that also trains open-weight models for robot use with reinforcement
  learning; per this paper a full PEAR run needs an estimated 30,000 H100-equivalent GPU-hours and its answers take
  several seconds. The README shows new checkpoints within days of release. Beyond that, unknown.

## Sources

| Source | Notes |
|---|---|
| [GitHub repo — Introduction-to-Autonomous-Robots][gh-repo] | LaTeX source, licence text, README with citation, chapter file list |
| [Project website — introduction-to-autonomous-robots.github.io][web-book] | Author list, publisher, edition, licensing statement |
| [Fast-RUA paper (arXiv abs and HTML)][fastrua-paper] | Method, numbers, section 4.4 caveat (read 2026-12-16) |
| [Fast-RUA repo][fastrua-repo] | Licence and stars via GitHub API, README release list (read 2026-12-16) |

[gh-repo]: https://github.com/Introduction-to-Autonomous-Robots/Introduction-to-Autonomous-Robots
[web-book]: https://introduction-to-autonomous-robots.github.io/
[fastrua-paper]: https://arxiv.org/abs/2612.06021
[fastrua-repo]: https://github.com/roboterax/Fast-RUA
