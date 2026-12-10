---
title: "CFS attachment and repository research review"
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

# CFS attachment and repository research review

**Review date:** 2026-12-10  
**Repository:** `aaronhepi76-hue/Computational-Semantics`  
**Branch:** `claude/symbolic-cognition-literature-review-a8q2bq`  
**Source commit:** `d23ea42381f9b915930af9e73844f6108be15762`  
**Attachment:** `revisionTF.md`

## Bottom line

The repository adds substantial evidence, formal tests, neighbouring literature, and explicit attack cases to the attachment. It also contains genuine challenges to the attachment’s literal formal wording. It does **not** establish a wholesale empirical refutation of Claude Fable Semantics (CFS), partly because CFS expressly defines classes without claiming that any actual human, animal, or machine belongs to them.

The strongest theory-level findings are:

1. **Kinds need stronger correspondence conditions.** On the literal wording, relation-preserving but non-bijective value translations undermine the claim that kind is an equivalence relation and weaken the Derivation 1 corollary. This is a real formal gap, addressed by candidate `CFS-S02`.
2. **Faithful composition needs additional hypotheses.** Assembly background, empty anchors, and contract scope can invalidate an unqualified composition reading. This is a real formal gap, addressed by candidate `CFS-S03` and illustrated by a new finite check in this package.
3. **Identification needs an attainable-domain clarification.** The empty-domain reading of `(I2)` exposes a total-function edge case. Candidate `CFS-S09` supplies the natural domain restriction.
4. **Question-finding remains exposed to trivial variation.** The proposed `CFS-S07` repair does not block padding of an already non-vacuous question. The attachment’s existing `Build` condition may do some of the work, so this is an unresolved Attack E issue rather than a demonstrated counterexample to the whole theory.
5. **Fidelity can be cheap unless the map class and physical decomposition are constrained.** The interpretability literature and Piccinini’s mechanistic account make this the most important open explanatory burden. It is not yet a Part XV counterexample.
6. **Several apparent refutations are misclassified in the repository itself.** In particular, `strict_baseline` accepts “p because p” only because it omits the attachment’s structural non-restatement clause. That is an implementation/specification mismatch, not an Attack A counterexample.

The literature mostly supplies **test cases, qualifications, and design requirements**. Failed infant replications, contested object-file interpretations, partial LLM transfer, and successful verifier-trained reasoning do not directly refute CFS. The newest notes on machine-written models and checking methods add a stronger practical conclusion: a formal check can certify consistency with a supplied formal object without certifying fidelity to the intended target.

## Where to read next

- **Short assessment:** `review/00_executive_assessment.md`
- **Claim-by-claim additions and contradictions:** `review/01_claim_crosswalk.md`
- **Formal defects, non-defects, and counterexamples:** `review/02_formal_critique.md`
- **What the cognitive and machine literature adds:** `review/03_literature_bearing.md`
- **How the five uploaded books bear on the theory:** `review/04_book_context.md`
- **Hard-to-vary stress test of the core explanation:** `review/05_hard_to_vary_audit.md`
- **Research quality, missing work, and current verification status:** `review/06_research_quality_and_gaps.md`
- **Prioritized decisions and next experiments:** `review/07_prioritized_revisions.md`

## Added research

Three planned topics had briefs but no notes in the source branch. Bounded supplementary notes are supplied here:

- `supplementary/24_problem_formulation_theory_revision.md`
- `supplementary/25_method_transfer_novel_problems.md`
- `supplementary/26_formalising_philosophical_claims.md`

These are focused additions, not replacements for the repository’s full research pipeline. Each claim carries a verification tag and source key. `supplementary/references.bib`, `supplementary/source_register.md`, and `supplementary/verification/` contain the supporting records.

## Source material

- `source_snapshot/` is the complete tracked source tree at the commit above, including all research notes, review chapters, integrated report, agenda, bibliography, verification records, semantics research, specifications, audits, reproduction scripts, and tests.
- `attachment/revisionTF.md` is the uploaded attachment, unchanged.
- `references/book_source_register.md` identifies the uploaded books and the chapters used. The books themselves are not duplicated in the ZIP.
- `evidence/` contains convenient extracts of every note’s scope/challenges/open questions and every marked literature-to-semantics relation section. These are navigation aids; the full originals remain in `source_snapshot/`.

## Verification

- `verification/reproduction.md` gives commands, outcomes, and limitations.
- `verification/independent_checks.py` and `.json` contain the new standard-library-only finite checks.
- `verification/repository_validation.txt` records the repository validator result.
- `verification/harness_tests.txt` records 459 passed and 2 failed tests.
- `verification/audit06_rerun/` records all five latest audit experiments rerun successfully.
- `verification/SHA256SUMS` and `verification/manifest.json` identify the packaged files.

## Scope and independence

No repository file was edited and nothing was pushed to GitHub. The source snapshot was obtained with `git archive` at the fixed commit. The uploaded theory body and the repository baseline body are identical; their file-level hashes differ only because the repository adds YAML front matter.

The requested sub-agent endpoint was unavailable in this runtime. Separate review briefs and a coordination log are included under `coordination/`, but the work was performed as source-locked review passes by the orchestrator, not falsely represented as independent sub-agent execution. Book readings were targeted to theory-relevant chapters rather than cover-to-cover summaries. Supplementary searches ran through 2026-12-10 and are deliberately bounded; “not found” statements describe those searches, not impossibility proofs.
