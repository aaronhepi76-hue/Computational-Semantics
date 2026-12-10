---
title: "Source-locked review briefs"
status: imported
source: "owner-supplied package \"CFS attachment and repository research review\" (archive dated 2026-12-10)"
imported: 2026-12-10
provenance: >-
  Supplied by the repository owner. Produced by another LLM-assisted system outside this
  repository's pipeline. Everything after this front matter is the supplied file,
  unchanged. What was checked, and what was found, is recorded in
  semantics/audit/08_imported_packages_verification.md. Labels such as "verified" inside
  this file are the package's own and are not this repository's verification.
layer: semantics (imported package; see semantics/imports/README.md)
---

# Source-locked review briefs

**Base commit for every brief:** `d23ea42381f9b915930af9e73844f6108be15762`  
**Execution status:** no sub-agent endpoint was available. These briefs document the separate review passes actually used; they are not fabricated worker reports. The orchestrator completed the work and wrote all listed outputs.

## Brief A — Formal baseline and candidate amendments

- **Goal:** identify genuine mathematical defects in the attachment and distinguish them from defects in candidate amendments or the harness.
- **Cone:** `review/02_formal_critique.md`, `review/05_hard_to_vary_audit.md`, `verification/independent_checks*`.
- **Acceptance:** every claimed defect names exact attachment clauses and a finite witness; every alleged non-defect has a control; `independent_checks.py` passes final assertions.
- **Out of scope:** editing the CFS baseline, treating `strict_baseline` as full CFS, accepting candidate proposals as approved, empirical claims beyond cited sources.

## Brief B — Literature-to-attachment crosswalk

- **Goal:** cover every research note and every attachment part, separating additions, qualifications, open attacks, and non-refutations.
- **Cone:** `review/01_claim_crosswalk.md`, `review/03_literature_bearing.md`, `evidence/`.
- **Acceptance:** all 24 source notes and all attachment Parts 0–XVI are addressed; Part XV claims include the required logical link; full source paths are named.
- **Out of scope:** changing evidential text, using a definition’s non-membership as an empirical refutation, treating multiple reports derived from one source as independent confirmation.

## Brief C — Uploaded-book context

- **Goal:** identify theoretical support and challenges from the five books with checkable locators.
- **Cone:** `review/04_book_context.md`, `references/book_source_register.md`.
- **Acceptance:** all five books are identified; every substantive use names a chapter or uploaded-PDF page; biological and CFS senses of “construction” are kept apart; no long quotation is used.
- **Out of scope:** cover-to-cover summary claims, treating books as independent primary evidence, using 2019 AI claims as current performance facts.

## Brief D — Missing topics 24–26

- **Goal:** produce bounded supplementary notes for the three planned but absent topics.
- **Cone:** `supplementary/24_*`, `supplementary/25_*`, `supplementary/26_*`, `supplementary/references.bib`, `supplementary/source_register.md`, `supplementary/verification/`.
- **Acceptance:** each note has scope, key findings, challenges, open questions, sources, and verification tags; no unverified source supports a quantitative claim; “not found” is bounded by search date.
- **Out of scope:** claiming the supplements are exhaustive, silently adding them to the original repository, using CFS to select only favourable evidence.

## Brief E — Repository quality and reproducibility

- **Goal:** verify source integrity, validator state, tests, and latest audit experiments.
- **Cone:** `review/06_research_quality_and_gaps.md`, `verification/reproduction.md`, `verification/*log`, `verification/*json`, `verification/harness_tests.txt`, `verification/repository_validation.txt`.
- **Acceptance:** commit and attachment hashes are recorded; validator and full harness outcomes are reported with failures; all five audit experiments are rerun and compared without timing fields; the corrected independent-test rig is disclosed.
- **Out of scope:** converting a test pass into a theory proof, hiding failing tests, modifying or pushing the remote repository.

## Brief F — Final adversarial review

- **Goal:** check that the package does not confuse baseline defects, candidate-repair defects, implementation defects, empirical counter-evidence, and unresolved attacks.
- **Cone:** `review/00_executive_assessment.md`, `START_HERE.md`, final manifest/checksums.
- **Acceptance:** all high-level verdicts trace to detailed review files; no claim of independent sub-agent agreement; no source file is silently altered; ZIP opens and checksums pass.
- **Out of scope:** changing the evidence to fit the executive summary or assigning a numeric truth score to CFS.

## Coordination decisions

- The work was divided into non-overlapping output cones.
- The formal critique did not rely on the literature pass’s conclusions as evidence.
- The supplementary research did not read CFS as a warrant for source selection; its separate CFS-bearing sections are explicitly non-evidential.
- Final review used the fixed commit and original attachment, not an assumed current branch state.
- The remote repository was read only. No commits or pushes were made.
