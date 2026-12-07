---
title: SDLC Phase Specification
purpose: Standardized dev process phases for all repos in the qte77 ecosystem, mapped to governance frameworks.
created: 2026-03-24
updated: 2026-12-07
validated_links_on: 2026-11-21
status: reference
---

**Authority:** This document is the specification. Implementation lives in qte77/sdlc-lcm-manager.

## SDLC Phase Specification

Dev lifecycle phases for all repos using Ralph, Polyforge, or manual workflows.

> **Legacy note:** RAPID is legacy — the `RAPID-spec-forge` repo was archived 2026-04-26 and superseded by [qte77/qte77](https://github.com/qte77/qte77). RAPID references below are retained for historical SDLC/LCM-pattern context.

## Phase Definitions

### 1. Plan

| Attribute | Value |
|-----------|-------|
| **Entry criteria** | Business requirement or user story exists |
| **Required artifacts** | PRD.md or UserStory.md with acceptance criteria |
| **Responsible tool** | RAPID (BRD -> PRD -> FRD) |
| **Exit gate** | PRD approved, FRD generated, prd.json initialized |

### 2. Design

| Attribute | Value |
|-----------|-------|
| **Entry criteria** | FRD/PRD approved with clear scope |
| **Required artifacts** | Architecture decision records, data model specs |
| **Responsible tool** | Architect agent (via Ralph or manual) |
| **Exit gate** | Technical spec reviewed, dependencies identified |

### 3. Build

| Attribute | Value |
|-----------|-------|
| **Entry criteria** | Design spec exists, dependencies available |
| **Required artifacts** | Source code, inline documentation |
| **Responsible tool** | Ralph TDD loop |
| **Exit gate** | Code compiles/imports, basic smoke test passes |

### 4. Test

| Attribute | Value |
|-----------|-------|
| **Entry criteria** | Build phase complete, code importable |
| **Required artifacts** | Unit tests, integration tests, security tests |
| **Responsible tool** | `make validate` (lint + type check + test) |
| **Exit gate** | All tests pass, coverage meets threshold, no critical findings |

### 5. Release

| Attribute | Value |
|-----------|-------|
| **Entry criteria** | Test phase passed, CHANGELOG.md updated |
| **Required artifacts** | Version bump, git tag, release notes |
| **Responsible tool** | Release runbook (see [lcm-release-runbook.md](lcm-release-runbook.md)) |
| **Exit gate** | Tag pushed, release created, artifacts published |

### 6. Deploy

| Attribute | Value |
|-----------|-------|
| **Entry criteria** | Release tag exists, deployment target configured |
| **Required artifacts** | Deployment manifest, environment config |
| **Responsible tool** | CI/CD pipeline or manual deployment |
| **Exit gate** | Service healthy, smoke tests pass in target environment |

### 7. Maintain

| Attribute | Value |
|-----------|-------|
| **Entry criteria** | Deployed and operational |
| **Required artifacts** | Monitoring dashboards, incident response plan |
| **Responsible tool** | Ops tooling, Polyforge cross-repo visibility |
| **Exit gate** | Transitions to LCM `deprecated` or `retired` phase |
| **Allowed changes** | Bug fixes, security patches, dependency updates only |

## Phase Transition Rules

```text
plan --> design --> build --> test --> release --> deploy --> maintain
                      ^        ^                              |
                      |        |                              v
                      +--------+ (TDD iteration)     LCM phase transition
```

- **Forward only** in normal flow
- **Rework loops**: build <-> test (TDD), design -> build (spec change)
- **No skipping**: every phase must be entered
- **Maintain -> LCM**: transition to product lifecycle (see [lcm-spec.md](lcm-spec.md))

## State Inference

Phase is inferred from repo artifacts, not stored explicitly:

| Signal | Inferred Phase |
|--------|---------------|
| Open PRD/FRD, no implementation branch | Plan |
| Architecture docs updated, no code changes | Design |
| Feature branch active, tests not passing | Build |
| Feature branch active, tests passing, no release | Test |
| Version bumped, tag created, not deployed | Release |
| Deployed to target environment | Deploy |
| Stable, no active development | Maintain |

## Cross-Framework Mapping

| Phase | NIST RMF | ISO 42001 topic | MAESTRO Layers |
|-------|----------|---------------|----------------|
| Plan | MAP | Requirements and specification | L7 |
| Design | MAP | Design and development documentation; data | L2, L3 |
| Build | MANAGE | Design and development documentation | L1, L5 |
| Test | MEASURE | Verification and validation | L1-L7 |
| Release | MANAGE | Deployment | L6 |
| Deploy | MANAGE | Deployment | L4, L6 |
| Maintain | GOVERN+MEASURE | Operation and monitoring | L4 |

The ISO 42001 column names control topics from the titles in the [AI RMF to ISO/IEC 42001 crosswalk][iso-xwalk] that NIST hosts (read 2026-12-07), which maps the final draft (FDIS); no control IDs are given, because the published standard was not read ([governance analysis, ISO 42001][gov-iso]). The phase mapping is this spec's own.

[iso-xwalk]: https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf
[gov-iso]: ai-security-governance-analysis.md#iso-42001--ai-management-system-aims
