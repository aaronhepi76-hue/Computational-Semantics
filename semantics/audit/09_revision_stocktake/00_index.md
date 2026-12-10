---
title: "Revision stock-take 00: index of the twelve readers' reports"
created: 2026-12-10
status: draft
method: "LLM-assisted. Twelve readers each read the baseline in full and one body of material, and wrote one report. No reader checked another. Quotations were checked by a script. The repository owner has not reviewed these reports."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - docs/superpowers/plans/2026-12-10-cfs-revision.md
  - workflows/revision_stocktake.js
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 00: index of the twelve readers' reports

Nothing in this folder edits the baseline, a spec, the kernel or the tests, and nothing in it is approved. Marr levels appear only where a report restates a tagged claim from a research note; they are not the baseline's grain index ℓ.

## What this folder is

The owner asked on 2026-12-10 for a revision of the Claude Fable Semantics that takes account of the code and of what every body of research shows and limits. This folder is the first step of the plan in `docs/superpowers/plans/2026-12-10-cfs-revision.md`: twelve reports, each saying what one body of material shows, what it does not show, and where it bears on the baseline. No report proposes amendment wording.

Every report has the same six sections: what was read and what was not; what it shows (numbered findings); what it does not show; bearing on the baseline (a table by finding and baseline line); bearing on open ledger items; questions only the owner can answer.

## The reports

| File | Reader id | Material | Findings | Candidate gaps the reader named |
|---|---|---|---|---|
| `01_ledger_and_audits.md` | LA | The decisions ledger, audits 00 to 08, specs 00 to 03, the semantics research tracks, the two imported packages as audit 08 distils them | 22 | 10 |
| `02_code.md` | CD | The harness code and tests, the witness tables, the changelog, the kernel plans, the audits of the kernel, and a fresh run of the suite | 16 | 8 |
| `03_probe_and_interface.md` | PI | The notation probe and the working audits of the interface research | 17 | 9 |
| `04_review_clusters_A_to_D.md` | RV | The sixteen sections "Relation to the semantics and harness (non-evidential)" of the first review, with chapter digests | 18 | 9 |
| `05_cluster_E_models_checking_formalising.md` | E1 | Research notes 22, 23 and 26 | 16 | 9 |
| `06_cluster_E_problems_transfer_generalisation.md` | E2 | Research notes 24, 25 and 27 | 16 | 9 |
| `07_cluster_F_individual_and_community.md` | F1 | Research notes 28, 29 and 30 | 16 | 8 |
| `08_cluster_F_social_origin_fallibility_creativity.md` | F2 | Research notes 31 and 32 | 15 | 10 |
| `09_source_text_ch01_04.md` | D1 | Deutsch (2011), *The Beginning of Infinity*, chapters 1 to 4 | 30 | 10 |
| `10_source_text_ch05_08.md` | D2 | The same book, chapters 5 to 8 | 26 | 10 |
| `11_source_text_ch09_10_12_13.md` | D3 | The same book, chapters 9, 10, 12 and 13 | 30 | 10 |
| `12_source_text_ch14_18_and_11.md` | D4 | The same book, chapters 14 to 18, and pages 302 to 303 of chapter 11 | 32 | 10 |

In all: 254 findings, 112 candidate gaps (many of them the same gap seen from different material) and 60 questions for the owner.

## How far to trust them

- Each report is one reader's reading. Its status is draft.
- The readers reported what the verified research notes and the existing audits establish; they did not re-open the cited works. Where a note marks a claim as taken from an abstract or a review, or as not replicated, the report carries the mark over.
- The four reports on the book say what the book claims and how the baseline stands to it. They do not judge whether the book is right, and the book is not an authority over the baseline. The book's empirical claims that come without evidence in its text are listed in section 3 of each of those reports.
- Every relation between outside material and the baseline is the reader's own reading; the research notes were written without sight of the semantics (ADR-0006).

## Checks made on 2026-12-10

- Quotations: 171 quotations in the two fixed forms (`Baseline line N: "..."` and `Deutsch p. N: "..."`) were compared by a script with the stated line of the baseline or page of the book, allowing one line or page either side. All 171 were found.
- The baseline's SHA-256 is unchanged: `5a5bb9878bc4e2eb152ad949fff6b0e9f7f94ab90943d176e4401394313d74a3`.
- The harness suite, run once before the code reader started, at commit `1c6c3c1`: 459 passed, 2 failed. Both failures are the known ones in `tests/fable_harness/test_validate_repo.py`.
- `python3 scripts/validate_repo.py`: 0 errors, 12 warnings (the standing framing-term notices).
- No report names a model, and none refers to the working copy of the book's text, which is not part of the repository.

## What comes next

The candidate gaps are merged, put to sceptics and written up as a register in `semantics/audit/10_revision_gap_register.md`. The register is a proposal. Which gaps are closed, and how, is the owner's decision.
