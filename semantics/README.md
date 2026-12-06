# Semantics area

This directory holds the **semantics project** that the literature review will feed
(charter §1): the Claude Fable Semantics itself, research on implementing it, and audits
of that research. It is kept apart from the literature review by
[ADR-0004](../docs/decisions/ADR-0004-semantics-area.md).

## Firewall

The review pipeline, `research_notes/` → `bibliography/` → `review/` → `reports/` and
`agenda/`, does not read from this directory.

- **Nothing in `semantics/` may be cited, linked or listed in `sources:` from
  `review/`, `reports/` or `agenda/`.** `make validate` fails if one of those files
  refers to `semantics/`.
- **The semantics must not steer the review.** Topic choice, briefs, searches, emphasis
  and conclusions in the review layers are set by the charter alone, never by what the
  semantics needs (charter §1, downstream-bias rule; ADR-0001 point 4).
- Reading goes one way: work here may read and cite the review, stating each source's
  verification status as recorded in `bibliography/`. It never writes back.
- Sources cited here are **not** verified under ADR-0002 unless an audit file says so,
  and they are not merged into `bibliography/references.bib`.

## Files

| Path | What it is | Provenance |
|------|------------|------------|
| [`claude_fable_semantics.md`](claude_fable_semantics.md) | The Claude Fable Semantics: a structural class of explanatory creativity, with selected and constructed correspondence (Parts 0–XVI). | User-supplied revision, imported 2026-12-05. Body byte-for-byte as supplied; changes only by a new revision from its author. |
| [`research/symbolic_languages_for_fable_harness.md`](research/symbolic_languages_for_fable_harness.md) | "Symbolic Languages and Harness Architectures for Claude Fable Semantics": proposed symbolic languages and harness stacks (Catlab/AlgebraicJulia, Z3/cvc5, Clingo, egglog, Lean 4, Maude, Rosette, constrained decoding…). | Owner-supplied Google Doc ([original](https://docs.google.com/document/d/1jP7d7n9f3r33lufkXTYuchChX1rXrqt8UCGQaDlKu9g/edit)), imported 2026-12-05. Read it with the audit. |
| [`research/clean_gdoc_export.py`](research/clean_gdoc_export.py) | The mechanical cleanup applied to the Google Docs Markdown export (heading bold markers, Works cited layout, URL escapes). | Committed so the import can be repeated and checked. |
| [`audit/00_audit_summary.md`](audit/00_audit_summary.md) | Verdict on the research doc, top findings and next steps. | LLM-assisted. |
| [`audit/01_fidelity_to_semantics.md`](audit/01_fidelity_to_semantics.md) | Does the doc state the semantics correctly? Findings graded critical / major / minor. | LLM-assisted audit. |
| [`audit/02_citations_and_tool_claims.md`](audit/02_citations_and_tool_claims.md) | Do the Works cited entries exist and support the text, and do the tools do what the doc says? | LLM-assisted audit. |
| [`audit/03_repo_crosswalk.md`](audit/03_repo_crosswalk.md) | What in this repository's review bears on the doc and the semantics, with verification status. | LLM-assisted. |

## Rules for files here

- Front matter on every Markdown file except this README: at least `title`, and
  `imported` (imported material) or `created` (new work). Say "LLM-assisted"; do not
  record model names or versions. `make validate` checks this.
- Do not edit imported bodies. Fix an imported document at its source and re-import; for
  the Google Doc, re-export with
  `gdrive readonly export 1jP7d7n9f3r33lufkXTYuchChX1rXrqt8UCGQaDlKu9g export.md --format md`
  and run `python3 semantics/research/clean_gdoc_export.py export.md`.
- No invented citations, here as everywhere in the repository (`CLAUDE.md`).
