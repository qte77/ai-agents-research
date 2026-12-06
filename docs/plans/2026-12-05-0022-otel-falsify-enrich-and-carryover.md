---
title: OpenTelemetry falsify-and-enrich pass and owner-gated carry-over
status: superseded
issue: "#1071"
created: 2026-12-05
updated: 2026-12-06
---

Tracking issue: #1071 (kept from plan 0021). Successor to
[plan 0021](2026-12-03-0021-doc-splits-rank-bands-and-carryover.md): its nine open rows moved here with
their IDs, so there is one live plan, and `make reconcile`, which reads only the newest plan, checks all of
it. Shipped rows and their history stay in plan 0021 and its predecessors.

## Handoff (read first)

**State on 2026-12-05:** plan 0021 closed with every agent row shipped (N178 in `#1275`, N179 in `#1274`) except N177, which waits on the arXiv API (HTTP 429 on 2026-12-04).
The owner then asked for two things: falsify and enrich the corpus on OpenTelemetry (OTel), its usage and
its alternatives (N180), and reassess the BigSurvey citation, whose PDF link failed the CI link check (N181,
shipped in the PR that opens this plan, `#1276`). N180 shipped in `#1277` (Claude Code docs) and `#1278` (observability doc). N177 shipped once the arXiv API answered again on 2026-12-05 (`#1279`). The owner's second screenshot inbox gave two rows: N182 (cost cases) and N183 (industrial MCP servers); its other leads were already covered or couldn't be confirmed at source. Next free row ID: N184.

**Next, in order:**

1. ~~**N180, OTel falsify and enrich**~~ (shipped; kept as the record of how the enrich-topic run went), in the enrich-topic mode of the `adding-research-source` skill:
   - a read-only gap survey (done 2026-12-05; its findings are leads, re-checked with `git grep`);
   - shared evidence gathered once by the lead: the current status, repository and file paths of the
     generative AI (GenAI) semantic conventions, what "v1.37" refers to on Datadog's page, the licence
     and push dates of OpenInference, OpenLLMetry and OpenLIT, and Claude Code's monitoring page;
   - lane A, the observability methods doc: falsify its OTel claims, fix the tool counts and section
     dates, add a who-emits-OTel table and an alternatives-and-complements section;
   - lane B, the Claude Code docs: the agent-teams doc's "no trace spans" claim against the beta traces
     in the monitoring doc, the `gen_ai.*` attributes the two docs disagree on, and the export interval;
   - the lead adds glossary and existing hub rows and fixes the mislabelled link in the agentic
     engineering disciplines landscape; two falsification passes; one PR per lane.

**How to run:** one worktree and branch per lane from `origin/main`; lanes write only their own files;
strike the row in the PR that ships it; merges one at a time (bring the branch up to date, diff link-check
failures against `main`, merge pinned to the head commit, confirm MERGED, delete the worktree and both
branches).

**Stop when:** N180 is done (and N177, if the arXiv API answers), or the owner pauses the arc. The other carried rows wait on the owner or on data;
their defaults are in [plan 0020 § Owner decisions](2026-12-01-0020-gold-set-refresh-and-carryover.md#owner-decisions).

**Watch-outs:**

- **Absence claims:** before writing that a product does not emit OTel, check its docs site, its GitHub
  organisation and the linked repos; otherwise leave the product out of the table.
- **Scope:** don't refresh every platform section of the observability doc (version numbers and the
  like); that is the `refresh-docs` workflow's job. Bump `validated_links_on` only after a full link
  check of that doc.
- **CI link check:** a failure counts only if it is in the PR's diff or still fails a local recheck.
  No excludes without the owner.
- **Never write operator commands into repo files:** merge-bypass flags, token-unsetting wrappers and
  local absolute paths.

## Source map

| Row | Files and functions | External references | First step once unblocked |
|---|---|---|---|
| N180 | `docs/non-cc/protocols/agent-observability-methods-analysis.md` (lane A); `docs/cc-native/configuration/CC-monitoring-telemetry-analysis.md`, `docs/cc-native/agents-skills/CC-agent-teams-orchestration.md`, `docs/cc-native/agents-skills/CC-dynamic-workflows-analysis.md`, `docs/cc-native/configuration/CC-binary-architecture.md` (lane B); `docs/glossary.md`, `docs/_topics/visualization.md`, `docs/sdlc-lcm/agentic-engineering-disciplines-landscape.md` (lead) | opentelemetry.io GenAI semantic conventions; `open-telemetry/semantic-conventions-genai` and `open-telemetry/semantic-conventions`; Datadog's GenAI semconv post; OpenInference, OpenLLMetry and OpenLIT repos; Claude Code monitoring docs | Gather the shared evidence, then brief the lanes |
| N181 | `docs/sdlc-lcm/evaluation-data-resources-landscape.md` § BigSurvey row | ijcai.org/proceedings/2022/591; github.com/StevenLau6/BigSurvey | Read the paper and the repo README |
| N38 | This repo: `triage/kb-papers/arxiv-kb.jsonl`, `.github/scripts/build-kb-papers-feed.py` | `qte77/paperverse` plan 0001 lanes D and S1 to S3, and paperverse#187. Observed 2026-12-01: the four weekly `sync-real-feed.yml` runs from 11-04 to 11-25 succeeded; paperverse's `main` rules require signatures and the CodeFactor and CodeQL checks | Run it in a paperverse session from that plan's handoff |
| 13-A5 | `.github/workflows/issue-triage.yaml` | `qte77/gha-issue-triage` | Once about 50 shadowed issues carry the shadow section, sweep `hi` against the labels |
| 13-O5 | None | The Codespace's devcontainer secrets | Owner rebuilds the Codespace |
| 13-O10 | None (fixes shipped in `qte77/ldnmxx-hack` and `qte77/qte77.github.io`) | The owner's private checklist | Owner closes the checklist |
| N126 | `docs/sdlc-lcm/ai-certifications-landscape.md` | `qte77/agentic-job-offer-to-application-kit#544` (open, deferred) | Read the format #544 asks for |
| N127 | None yet | `qte77/agentic-job-offer-to-application-kit#544`, `#545` (open, deferred) | Owner names the site |
| N175 | `docs/sdlc-lcm/agent-code-analysis-landscape.md` § Not included (everystate row) | The everystate repo (`gh api`: stars, push date, releases) and any named users | Re-check pruning criterion 3; add an entry or keep it under Not included with the new date |
| N176 | `CHANGELOG.md`, `changelog.d/` | None | Collect the fragments into v0.34.0 once the owner says go |
| N177 | `triage/kb-papers/arxiv-kb.jsonl` (built by `.github/scripts/build-kb-papers-feed.py`) | arXiv API | Run `make kb-papers`; six cited papers were still to fetch on 2026-12-04 |
| N182 | `docs/non-cc/infrastructure/llm-routers-gateways-landscape.md` § Self-hosted inference: published cost cases; `docs/_topics/cost.md` | ai.engineer Revolut talk page; Parity, Atlassian and Prosus posts | Read each source again before changing a figure |
| N183 | `docs/cc-native/plugins-ecosystem/CC-business-api-integrations.md` | Vendor docs: Microsoft Learn (Dynamics 365 ERP MCP), PTC Windchill help, Tulip, Limble, CODESYS help, B&R community news | Read each vendor page; state read or write only as the page documents it |

## Remaining work

| Row | Item | Gate | Done when |
|---|---|---|---|
| ~~N180~~ | ~~Falsify and enrich OpenTelemetry: its usage and its alternatives (owner 2026-12-05)~~ | agent | Shipped: lane B (Claude Code docs) in `#1277`, lane A (observability methods doc, glossary Observability section, hub row, disciplines link label) in this PR; two falsification passes ran on each lane |
| ~~N181~~ | ~~Reassess the BigSurvey citation, whose PDF link failed the CI link check (owner 2026-12-05)~~ | agent | Shipped in this PR: the row links the IJCAI-22 proceedings page and the dataset repo, states the task and the README licence, and gives both abstract counts the paper reports |
| N38 | paperverse: make the weekly real-feed sync mergeable, add `triage/kb-papers` as a source, one catch-up sync | agent in a paperverse session; owner for the `SYNC_PAT` secret (deferred 2026-12-02) | The sync PR merges unaided; paperverse `main` holds every weekly file and `arxiv-kb.jsonl`; the deployed page shows them |
| 13-A5 | Labels from `decide()` in issue triage at a measured threshold (13 issues and PRs across 7 repos carried the shadow section on 2026-12-05) | data | About 50 shadowed issues carry the shadow section; `hi` swept against the labels the existing triage set, and decided |
| 13-O5 | Stale `GH_TOKEN` from an expired secret mapping in the Codespace environment; the full fix is a container rebuild. `GITHUB_TOKEN` stays: the commit signer uses it | owner (deferred 2026-11-22, again 2026-12-02 and 2026-12-05) | Owner has rebuilt the Codespace |
| 13-O10 | Cloudflare account details in public repos; the open decisions are in the owner's private notes | owner (deferred 2026-11-22, again 2026-12-02) | Owner has closed the private checklist |
| N126 | Certification-name list for ajoa's cert-demand counts (`qte77/agentic-job-offer-to-application-kit#544`) | data | ajoa's owner reopens `#544` and names the format; the list ships here |
| N127 | Career pages built on ajoa's anonymised trend data (`#544`, `#545`) | data | Site named: `qte77.github.io` (owner 2026-12-02). Built once ajoa ships the aggregates with its minimum-n rule |
| N175 | Re-check everystate under the pruning rule, as its Not-included entry promises | data (from 2026-12-12) | Re-checked on or after 2026-12-12: added as an entry, or kept under Not included with the new date and reason |
| N176 | Release v0.34.0 with N163 to N174 | owner | Owner says go; release published with the collected fragments |
| ~~N177~~ | ~~`make kb-papers` catch-up for papers cited in N174~~ | agent | Shipped in `#1279`: the arXiv API answered on 2026-12-05; six papers fetched, 362 in the feed |
| ~~N182~~ | ~~Self-hosted inference cost cases from the owner's screenshot inbox (owner 2026-12-05)~~ | agent | Shipped in `#1280`: four cases read at source with their baselines; hub row in `cost.md` |
| ~~N183~~ | ~~Industrial and manufacturing software with an official MCP server, from the same inbox (owner 2026-12-05)~~ | agent | Shipped in this PR: Dynamics 365 ERP MCP under ERP; Windchill, Tulip, Limble, CODESYS and B&R in a manufacturing section, read or write as each vendor documents it |
