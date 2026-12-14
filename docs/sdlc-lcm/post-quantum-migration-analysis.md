---
title: Post-Quantum Cryptography Migration — AI Vendors' Timeline and Agent Tooling
purpose: What Anthropic and OpenAI said on 2026-12-05 about weaknesses in some current cryptography and their move to post-quantum migration, plus Factory's migration skill, with a trajectory.
created: 2026-12-14
updated: 2026-12-14
status: assess
---

Two things happened in the first week of December 2026: a US government statement and a joint vendor
statement said weaknesses in some cryptography in use had been found during AI model testing, and AI vendors moved their
own migration to post-quantum cryptography (PQC, algorithms meant to resist quantum computers) forward.
An agent skill for the migration work appeared the same week. This doc records what the
first-party pages say, what they leave out, and where the timeline is heading. It is a landscape note,
not a migration guide.

Cross-ref: [agentic-ai-vulnerability-landscape.md](agentic-ai-vulnerability-landscape.md) ·
[agent-identity-auth-landscape.md](agent-identity-auth-landscape.md) ·
[agent-security-lifecycle-landscape.md](agent-security-lifecycle-landscape.md)

## What was said, in order

| Date (2026) | Statement | What it says | Evidence level |
|---|---|---|---|
| 12-02 | [Joint statement of the Office of the National Cyber Director (ONCD), National Security Agency (NSA) and Cybersecurity and Infrastructure Security Agency (CISA)][cisa] | American AI companies disclosed discoveries that affect the security of some cryptography in use; the current assessment, in consultation with those companies, is that this is not an immediate and widespread threat; industry and government should upgrade digital infrastructure expeditiously. It also cites a June executive order (14412) on accelerating post-quantum readiness. | Government statement (read 2026-12-14) |
| 12-02 | [Joint statement on transition to post-quantum cryptography][oai-pqc] from Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle | Supports the US government's guidance to move to the algorithms in the National Institute of Standards and Technology (NIST) PQC standards and to accelerate migration. Carries no dates and does not mention weaknesses. | Announced (read 2026-12-14, on OpenAI's page) |
| 12-05 | [Joint statement from Anthropic and OpenAI on recent advances in cryptography][anth-joint] | See below. | Announced (read 2026-12-14, on Anthropic's page) |

### The 2026-12-05 Anthropic and OpenAI statement

What the page says (our paraphrase):

- Researchers at both companies, separately and while testing unreleased models, found weaknesses in
  some of the cryptography that protects the internet. The weaknesses are in the underlying
  mathematics and have always existed.
- The findings do not affect NIST's post-quantum standards and are not an immediate threat to the
  public, according to the statement, which adds that the new standards rely on different math. They are described
  as unrelated to Anthropic's recent papers on lattice cryptography.
- The findings were reported promptly to the US government, which referred to them in its 2026-12-02
  announcement. Access to the findings is restricted, security around the most capable models is
  tightened, and methods and exact discovery dates are not published.
- Both companies are moving migration of their own systems from "several years out" to the first half
  of 2027, with critical systems finishing earlier. The date applies to the companies' own systems,
  not to the wider internet.
- Both companies say they are increasing safeguards so their models do not help develop new attacks on
  widely used cryptography.

What it does not say: it names no algorithm, protocol or implementation, gives no discovery dates, and
gives no figure for the effort. Which cryptography is affected is therefore unknown to us; Factory's
README says the same of the government statement (below). We do not link these findings to any earlier
research post, because the statement does not.

Provenance: we read the statement on Anthropic's site. We did not find an OpenAI-hosted copy of the
2026-12-05 statement (one guessed URL returned 404 on 2026-12-14; OpenAI's news index was not
searched), so the OpenAI side rests on Anthropic's page describing it as joint. OpenAI's page for the
2026-12-02 statement does exist (above).

## Factory's migrate-post-quantum skill

[Factory-AI/migrate-post-quantum][factory] is an agent skill in the [Agent Skills](https://agentskills.io)
format. Facts below are from its README and repository metadata (read 2026-12-14).

| Aspect | Detail |
|---|---|
| Purpose | Audit uses of RSA, ECDSA, ECDH, EdDSA, X25519, finite-field Diffie-Hellman and DSA across codebases, infrastructure, vendors and dependencies, then open draft pull requests for approved code or configuration fixes |
| Algorithm stance | Inventories all classical public-key use rather than guessing which are affected; the README says the government statement does not name algorithms |
| Outputs | `findings.json`, `cbom.json` (a cryptographic bill of materials, CBOM, in CycloneDX 1.6), `coverage-ledger.json`, `REPORT.md`, `REMEDIATION-PLAN.md`, `VENDOR-STATUS.md`, vendor questionnaires |
| Human gates | A person always keeps merging, key rotation and deletion, production changes and sending anything to a vendor; one mandatory approval after the report on which items to fix |
| Default run | One lead agent and six helpers per codebase, about 35 minutes (README); a slower "thorough" mode is opt-in and unmeasured |
| Measured claim (vendor) | On a held-back codebase, runs with the work list found 90.0% of reference items against 74.6% for a plain agent; the README itself says the sample is small (four open-source codebases, one grader) and ranking agreement was only 0.45 |
| Maturity | MIT (repository license field), 125 stars, 24 forks, created 2026-12-03, last push 2026-12-11, no GitHub release (read 2026-12-14) |

Treat the measured numbers as the vendor's own and small-sample. The design choices worth noting for
agent builders are shared with other skills here: a human-owned merge and rotation gate, live observation of
running systems that is read-only and off by default, and a stated rule to treat what the agent reads as evidence, not instructions.

## Trajectory

Evidence-based, with inference marked:

- **Dated commitments now exist for AI vendors.** Anthropic and OpenAI put their own migration at the
  first half of 2027, with critical systems earlier, down from "several years out" (announced
  2026-12-05). A nine-company statement backs the NIST standards without dates (2026-12-02).
- **The driver changed.** The 2026-12-02 government statement and the 2026-12-05 Anthropic and OpenAI
  statement link acceleration to weaknesses found during AI model testing, not only to future quantum computers; the
  nine-company statement of 2026-12-02 does not mention weaknesses. The vendor statement itself says the weaknesses
  are separate from the post-quantum standards. *Inference:* planning that waited for a quantum
  milestone now has an AI-capability trigger, and that one is already running.
- **Tooling is moving to inventory-first.** Factory's skill starts with a cryptographic inventory
  (CBOM) because the affected algorithms are not public; an inventory of all classical public-key use
  is the only plan that does not need that list. *Inference:* expect CBOM output to become a standard
  artifact of such audits and of vendor questionnaires.
- **Open items to watch:** whether the affected algorithms are ever named; whether OpenAI hosts its own
  copy of the 2026-12-05 statement; whether other model vendors publish dated migration targets;
  whether Factory's skill gains releases and independent measurements.

## Not included

| Item | Reason | Reassess when |
|---|---|---|
| Specific algorithm advice | The statement names no affected algorithm and we do not guess | A first-party source names the affected cryptography |
| Earlier Anthropic cryptanalysis research posts | Not read for this note; the statement does not tie its findings to them | The statement or a vendor page links them |

## Sources

| Source | Content |
|---|---|
| [ONCD, NSA and CISA joint statement][cisa] | Government assessment, 2026-12-02 (read 2026-12-14) |
| [Joint statement on transition to PQC (OpenAI page)][oai-pqc] | Nine-company support for NIST standards, 2026-12-02 (read 2026-12-14) |
| [Anthropic and OpenAI joint statement][anth-joint] | Weaknesses, no algorithms named, H1 2027 own-system migration, 2026-12-05 (read 2026-12-14) |
| [Factory-AI/migrate-post-quantum][factory] | Skill README and metadata (read 2026-12-14) |

[cisa]: https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
[oai-pqc]: https://openai.com/index/joint-statement-post-quantum-cryptography/
[anth-joint]: https://www.anthropic.com/news/joint-statement-cryptography
[factory]: https://github.com/Factory-AI/migrate-post-quantum
