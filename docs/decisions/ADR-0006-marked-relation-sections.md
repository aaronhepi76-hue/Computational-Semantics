---
title: "ADR-0006: Semantics and harness material in marked, non-evidential sections"
status: accepted
date: 2026-12-07
method: "LLM-assisted draft; the design (marked sections) was approved by the project lead on 2026-12-07."
---

# ADR-0006: Semantics and harness material in marked, non-evidential sections

Amends point 2 of [ADR-0005](ADR-0005-semantics-and-harness-mission.md) ("Free
cross-referencing"). Every other part of ADR-0005 stands.

## Context

ADR-0005 lets `review/`, `reports/` and `agenda/` cross-reference the Claude Fable
Semantics (CFS, `semantics/claude_fable_semantics.md`) and the harness
(`src/fable_harness`). The original brief also says, of the semantics project: "do not
use that to bias your focus" (`docs/04_original_brief.md`). Unrestricted
cross-referencing creates three risks for the literature review:

1. **Selection bias.** A writer who knows the downstream theory can choose, weight or
   phrase evidence to suit it, even without meaning to.
2. **Mixed evidential status.** A reader cannot tell which sentences report the
   literature and which apply it to CFS. The applications rest on the author's
   definitions rather than on verified sources.
3. **Circularity.** If a chapter applies CFS and a later CFS strengthening cites that
   chapter as evidence, the theory supports itself.

Audit 05 (`semantics/audit/05_owner_additions_audit.md`, lane L9) found no mechanism
that kept semantics material out of evidential prose. It also found that the citation
gate missed bare `@key`, `@{key}` and `nocite` citations (finding L2-04). The project
lead chose "marked sections" on 2026-12-07.

## Decision

1. **Blind evidential stages.** Agents that write or review evidential content do not
   read `semantics/` or `src/fable_harness/` while doing so. These agents are the
   evidence-matrix writers and auditors, the chapter writers, both chapter reviewers,
   the digest writers, and the report, agenda and glossary writers and reviewers. The
   research notes are already written this way.
2. **One marked section per document, written last.** After the chapters, their
   digests, the report and the agenda are final, a separate relation stage adds to each
   chapter one section headed exactly:

   `## Relation to the semantics and harness (non-evidential)`

   The section goes after "## Open questions" and before "## Review log". The integrated
   report and the research agenda each get one such section in the same way, after
   the chapters' sections are written. Each relation section is then checked by an
   independent adversarial checker. The section:
   - says where the document's evidence supports, constrains or cuts against specific
     CFS definitions, theorems or defeat conditions and specific harness design choices,
     naming the file and section it refers to;
   - is symmetric: it must report counter-evidence and tensions as fully as support;
   - adds no empirical claims beyond those in the evidential part of the document, and
     cites only keys that the evidential part already cites;
   - does not change the evidential part of the document. If writing the section shows
     that the evidential part is wrong, the relation agent records this as a residual
     concern for a later review; it does not fix it in the relation stage.

   Candidate strengthenings of CFS that the section suggests are proposed in
   `semantics/research/`, `semantics/audit/` or `semantics/spec/`, as ADR-0005 requires.
   The section may point to them.
3. **Blind layers.** The evidence matrix (`bibliography/evidence_matrix*`), the chapter
   digests (`review/digests/`) and the glossary (`docs/02_glossary.md`) contain no
   relation section and no reference to CFS or the harness. The report writer works from
   the digests, so this keeps the report's evidential part blind too.
4. **Mechanical check.** `scripts/validate_repo.py` reports an error when, in `review/`,
   `reports/` or `agenda/`, any of the following tokens appears outside the marked
   section and outside "## Review log":
   - `CFS` (as a word, so `CFS-IR` and `CFS-S01` count);
   - `Claude Fable`;
   - `fable_harness` or `fable harness`;
   - the harness mode names `strengthened_v1` and `strict_baseline`;
   - paths into `semantics/`.

   It also reports an error for any such token or any relation section in a blind
   layer, for more than one relation section in a file, and for any level-1 or level-2
   section after the relation section other than "Review log", "Method and review note"
   or a references heading. Front matter counts as outside every section. The words
   "semantics" and "harness" on their own are not flagged. Because "CFS" is reserved for
   the semantics, evidential prose spells out other expansions, such as continuous flash
   suppression.

   The check works on pandoc's parse of the file (`pandoc -f markdown -t json`, the
   reader `make pdf` uses). Sections are top-level headings, whether ATX or setext.
   Footnotes and reference links count where they are used. Text is NFKC-normalised
   and format characters are removed. Without pandoc an approximate line scanner is used
   with a warning. CI installs pandoc and runs `--require-pandoc`. A first regex-only
   version was probed adversarially on 2026-12-07. The probes found 16 bypasses and 11
   false positives. The pandoc-based check closes all of them except one false positive,
   "CFS" used for another term, which the writing convention above handles. The
   regression tests are in the test file named below.
5. **Full citation grammar.** The citation gate checks every citation that pandoc
   renders: `[@key]`, `[-@key]`, bare `@key`, `@{key}`, and keys in YAML metadata such as
   `nocite`, including YAML-escaped forms. It refuses `nocite: @*` and empty keys. The
   keys come from pandoc's parse, so code, comments, math, raw HTML, links and example
   lists are handled as pandoc handles them (Audit 05, L2-04).

## Consequences

- The evidential parts of `review/`, `reports/` and `agenda/` can be read, checked and
  cited without the relation sections. A reader who wants only the literature can skip
  one clearly labelled section per document.
- The relation to CFS and the harness stays next to the evidence it draws on, as
  ADR-0005 intended, and is written by an agent that sees the finished evidence.
- The token check is lexical. A paraphrase such as "the author's theory" evades it.
  Blind drafting (point 1) is therefore the main safeguard, and the check is a backstop.
  Reviewers should flag paraphrased applications in evidential prose.
- `workflows/evidence.js`, `workflows/chapters.js` and `workflows/report.js` implement
  points 1 and 3. `workflows/relation.js` implements point 2. It runs after
  `report.js`, so no evidential writer, including the report writer, ever sees a
  relation section. `tests/fable_harness/test_validate_cfs_containment.py` tests points
  4 and 5.

## Alternatives considered

- **Free cross-referencing (ADR-0005 as written).** Rejected because of the risks above.
- **Relation material only in `semantics/`** (for example one crosswalk file per
  chapter). This option keeps `review/` fully blind. It was rejected because it separates
  the relation from the evidence and makes cross-chapter drift more likely. It remains
  the place for proposals and longer analyses.
- **A single relation appendix in the report.** Rejected because chapter-level detail
  would be lost.
