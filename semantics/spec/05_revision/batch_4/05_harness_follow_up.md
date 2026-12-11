---
title: "CFS revision, batch 4 (the reasoner): what the harness would need"
created: 2026-12-11
status: draft
method: "LLM-assisted; assembled by script from the structured results of the batch's analysis, code runs and drafting; nothing is added to them"
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 4 (the reasoner): what the harness would need

## 1. What this file is

The revision changes no code. The kernel under `src/fable_harness/` implements parts of the baseline in two modes, `strengthened_v1` and `strict_baseline`, and neither mode is the text being repaired. This file lists what the kernel and its tests would need before they agreed with the draft as batch 4 leaves it. It is a list for later work with its own plan (design, section 10). Nothing in it is approved, and nothing in it is a change request the owner has accepted.

The sources are the batch's analysis (`01_analysis.md`, section 13) and the amendments (`03_amendments.md`). The ids are explained in `../00_index.md`, section 6.

## 2. What the amendments would need from the code

This section is section 8 of `03_amendments.md` as it stands after the batch's repair round, copied unchanged. "Agrees today" names the kernel mode whose behaviour already matches the amended text on the point, as read from the code and the runs. A draft line is a line of `../draft/cfs_revision_draft.md` as this batch left it.

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| D-10 | A setting field on the question record and on the declared indices, so that an undeclared setting can be represented as missing, and a declared map class on a port map. | neither | medium |
| D-13 | A construction witness that records, for each prior contract in the repertoire before the episode, the local difference and the edit that removes it, a handler for its tool, and tests for a renamed duplicate with the same readings (inert), a no-op whose unedited pair is in the contract (inert), the sceptic's cases B and Q and case Q' of `b4r_inert_sufficient.py` (not inert), and an invariance contrast that changes the candidates (not inert). | neither | large |
| R4.2, amendments 4.10, 4.36, 4.41 | An input for the restatement judgment on an account claim, with an account verdict unsettled where the judgment is missing and the verdict depends on it. | no code | small |
| R4.11 and ruling 3, amendments 4.20, 4.59, 4.62, 4.64 | Inputs for the judgment of integration on a deployment claim and for the judgment of a recognized difficulty on an episode claim, each unsettling its verdict where missing. | no code | small |
| R4.4, amendments 4.15, 4.27, 4.37, 4.42 | Fields for license, scope, essential premises and liveness on a standing claim, and a check of ProducesVia that follows an active route through the deploying carrier's representation of the content. | no code | medium |
| R4.6, amendments 4.21, 4.43 | A participant setting on Deploy and on the repertoire, so that newness is read at the claim's setting and the record shows outside help. | no code | medium |
| R4.3 and W4.9, amendments 4.07, 4.08, 4.28, 4.29 | Provenance indexed by boundary for a lineage, the represented-choice clause (a choice keeps the preparation's provenance), and the practice's provenance at the lineage computed from what prepared the retained variant. | no code | medium |
| R4.9 and ruling 4, amendment 4.31 | The five organizations stated with an institution's boundary declaration, an unstated one treated as an unsupplied part of the organization. | no code | small |
| R4.5 and W4.6, amendments 4.17, 4.18, 4.39, 4.63 | A shared-origin relation with its declared grain on receipts, read by the usability of a received leaf and recorded for criticism elsewhere. | no code | small |
| Ruling 7, amendment 4.39 | The declared-input record of a claim should accept the inputs other Parts name as declared (contrasts of an active route, a use task, input domains, starting configurations, a recoding convention). | no code | small |

## 3. Findings of the batch whose outcome is a harness follow-up

| Finding | Why it is a matter for the code and not for the text |
|---|---|
| D-13 | The harness's construction witness and tests need the prior contracts and the inert and non-inert cases (section 8). |
| D-10 | The question record needs a setting field and port maps need a declared class (section 8). |

## 4. What the analysis found about the code

- Question record and declared indices need a setting field, and a port map needs a declared class.
- The construction-witness record needs fields for the prior contract, the local difference and the removing edit, plus a handler, with a padding test and a control.
- An input for the restatement judgment.
- Fields for license, scope and premises, and a production-via relation.
- A setting on deployment and the repertoire.
- Provenance indexed by boundary for lineages.
- A record of the five institutional organizations.
