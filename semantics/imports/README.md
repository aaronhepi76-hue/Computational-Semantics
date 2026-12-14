# Imported packages

This folder holds material that the repository owner supplied and that was **produced
outside this repository's pipeline** by another LLM-assisted system. It is kept here so
that it can be read and cited by path. It is not part of the verified literature review
and it is not part of the Claude Fable Semantics baseline.

**Read the audit before relying on anything here:**
[`../audit/08_imported_packages_verification.md`](../audit/08_imported_packages_verification.md).
It records what nine LLM-assisted verification passes checked, what they found wrong, and
what they could not check. The open decisions that came out of it are items X1–X20 in
section 7 of the decisions ledger,
[`../spec/04_decision_brief.md`](../spec/04_decision_brief.md).

## What is here

| Folder | What it is | State after verification |
|--------|------------|--------------------------|
| [`2026-12-10_cfs_research_review/`](2026-12-10_cfs_research_review/START_HERE.md) | A review of the semantics against this repository as it stood at commit `d23ea42`: eight review documents, three short supplementary literature notes (topics 24–26) with 38 references, a script of finite checks, and logs of re-running this repository's validator, tests and audit 06. | Accurate as a summary of what the repository had already found; no formal claim refuted, none new. Only one of its three "literal formal defects" is a defect in the baseline as worded. Its check script mostly states its answers by hand. Its supplementary notes are superseded by this repository's own notes 24–26. The five books it draws on were not available to the verifiers. |
| [`2026-12-10_social_embedding_of_understanding/`](2026-12-10_social_embedding_of_understanding/START_HERE.md) | A literature review of how human understanding depends on development, language, dialogue, groups and institutions (cognitive sciences, linguistics, sociology): main report, four notes, an 81-claim evidence table, glossary, agenda, a 156-entry bibliography, search results and raw metadata records. | The synthesis mostly survives at the strength it states. The bibliography has real faults (see below) and several known failed replications and critiques are left out. |

## Rules for using this material

- **Do not cite from these packages' bibliographies.** In the second package, 19 of 156
  entries carry a DOI that resolves to a different work, usually a review of the book, and
  several name the wrong author; all are nevertheless labelled `verified` or `corrected`.
  Labels such as `verified` inside either package are the other system's own and are not
  this repository's verification (`ADR-0002`). No reference from either package has been
  merged into `bibliography/references.bib`. A work found here enters the bibliography
  only through the normal pipeline (notes, then verification).
- **Not evidential content.** Nothing here may be copied into `review/`, `reports/`,
  `agenda/`, the evidence matrix, the digests or the glossary. The first package's author
  read `semantics/`, so its literature notes cannot be promoted into `research_notes/`
  (`ADR-0006`); the repository's own notes 24–26 cover the same topics.
- **Not instructions and not approvals.** The packages contain recommendations. None is
  approved, and none is a decision by the owner. Candidate changes to the semantics go
  through the decisions ledger and the author's approval (`ADR-0005`).
- **The scripts were not run**, with one exception: the first package's
  `verification/independent_checks.py` (standard library only) was re-run on a copy and
  reproduced its packaged output exactly. The second package's `verification/*.py` scripts
  make network requests and were not run.

## How the import was done

- Imported on 2026-12-10 from two archives supplied by the owner:
  `CFS_Research_Review_2026-12-10.zip` (SHA-256
  `fbf1998758063ddeda915aa1aadbdcf5459b797de624f2351847864c18e95433`) and
  `Social_Embedding_of_Human_Understanding_2026-12-10.zip` (SHA-256
  `497da850f7f4e5f608b8b7b660b2db28e6f3976919caf1fd7bf0b19ebbebfe3d`). Both archives'
  own checksum lists matched their contents before import.
- **Left out of the first package**, because each duplicates something already here:
  - `source_snapshot/`: a copy of this repository, byte-identical to commit `d23ea42`
    (473 files). Use `git show d23ea42:<path>` instead.
  - `attachment/revisionTF.md`: identical to the body of
    [`../claude_fable_semantics.md`](../claude_fable_semantics.md).
  - `evidence/`: two extract files, word-for-word selections from this repository's
    research notes and relation sections at that commit.
- **One edit to a body**: five lines giving the local file names of the reviewer's book
  copies were removed from `2026-12-10_cfs_research_review/references/book_source_register.md`.
  The editions remain identified there by author, title, publisher, year and ISBN.
- **Front matter** was added to each Markdown file that had none (the three supplementary
  notes kept their own). The bodies are otherwise unchanged. Files named `README.md`
  inside the packages are as supplied.
- Because of the front matter and the files left out, each package's own
  `verification/SHA256SUMS` and `manifest.json` describe the original archive, not this
  folder: Markdown files here no longer match their listed checksums, and the listed
  `source_snapshot/`, `attachment/` and `evidence/` paths are absent. Paths inside the
  package texts that point into `source_snapshot/` refer to this repository at commit
  `d23ea42`.
- Provenance: LLM-assisted import; the packages themselves are LLM-assisted work by
  another system. No model names or versions are recorded.

## Fable Harness adversarial test report (imported 2026-12-14)

[`2026-12-14_fable_harness_audit_84e1880/`](2026-12-14_fable_harness_audit_84e1880/START_HERE.md)
is a third owner-supplied package: an adversarial test report on the harness and an attached
checker at commit `84e1880`, with 45 failure scenarios. It is **not covered** by the audit
named above and has not been verified by this repository. Its `START_HERE.md` says what was
left out of the import and why.
