---
title: "Source map at the fixed commit"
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

# Source map at the fixed commit

**Commit:** `d23ea42381f9b915930af9e73844f6108be15762`  
**Tree:** `ea986322dd28e9896da84fe08ebbba130c72d23a`  
**Tracked files:** 473

| Area | Contents used |
|---|---|
| `research_notes/Symbolic cognition across minds and machines/` | 24 full notes: 01–21, 22, 23, 27 |
| `bibliography/verification/` | 148 JSON files, 2,914 records at this snapshot |
| `bibliography/references.bib` | 2,204 entries reported by the validator |
| `bibliography/evidence_matrix*` | landmark evidence tables and 12 domain files |
| `review/` | 14 chapters and 14 digests |
| `reports/` | integrated synthesis |
| `agenda/` | 50-question research agenda |
| `semantics/claude_fable_semantics.md` | attachment body plus front matter |
| `semantics/research/` | semantics/harness research and separate verification records |
| `semantics/spec/` | candidate amendments and formal specifications |
| `semantics/audit/` | audits 00–06 and reproduction scripts |
| `src/`, `tests/` | harness implementation and 461 collected tests |
| `docs/`, `workflows/` | charter, protocol, topic briefs, search plan, orchestration and review records |

## Planned but absent source notes

- `24_problem_formulation_theory_revision`
- `25_method_transfer_novel_problems`
- `26_formalising_philosophical_claims`

Their full briefs exist in `workflows/topics.json`; they are included as bounded supplementary notes in this package, not represented as source-branch work.

## Working-copy note

The first network clone failed on transport. A second clone obtained the complete Git object database but could not check out all files on the destination filesystem. A compatible local working copy was then created from that complete snapshot. GitHub’s file/directory API independently confirmed the branch head and research directory. The packaged original tree comes from `git archive` of the fixed commit, not from the failed checkout.
