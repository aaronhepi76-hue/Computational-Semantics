# Instructions for agents working in this repository

This repository pursues two linked missions grounded in an academic literature review
and theoretical synthesis on symbolic representation across human reasoning, non-human
cognition, and artificial/neurosymbolic systems (`ADR-0005`): (1) strengthening,
stress-testing, and refining the Claude Fable Semantics (`semantics/claude_fable_semantics.md`),
and (2) designing and building a symbolic harness for LLMs to drive. It is built with
LLM agents under human direction. These rules apply to every agent session.

## Read first

1. `docs/00_research_charter.md`: mission, questions, scope, framing exclusions, honesty
   clause, evidence standards. Binding.
2. `docs/01_protocol.md`: artifact layers, notes format, citation keys, Marr and
   evidence tags, verification statuses. Binding.
3. `docs/decisions/ADR-0005-semantics-and-harness-mission.md`: twin mission, repeal of
   the ADR-0004 firewall, evidential hygiene, versioned CFS baseline discipline. Binding.
4. `docs/03_search_plan.md`: subtopics and chapter map (and `semantics/README.md` when
   working in `semantics/`).

## Core rules

- **Framing.** Do not frame human, animal or machine intelligence as Bayesian inference,
  predictive processing, free-energy minimisation, connectionist pattern matching or
  next-token prediction. Engage statistical or associationist models only as targets of
  symbolic-camp refutations (charter §4.1).
- **Honesty.** The framing rule never licenses hiding evidence. Report notable challenges
  and failed replications of symbolic-camp claims, with the camp's response (charter
  §4.2).
- **No invented citations & evidential hygiene.** Cite only works you have confirmed
  exist. Use pandoc keys (`[@marcus1999rule]`). In `review/`, `reports/`, and
  `agenda/`, empirical and academic citations may use only keys in
  `bibliography/references.bib` whose `verification` field is `verified` or `corrected`
  (`ADR-0002`), so unverified web URLs in imported `semantics/` docs never leak into
  `references.bib`. Verification records for `semantics/research/` are stored in
  `semantics/research/verification/*.json`.
- **Marr levels.** Tag substantive claims `[Marr:C]`, `[Marr:A]` or `[Marr:I]`. When a
  claim crosses levels, state the linking inference. In `semantics/`, never conflate
  Marr levels with the CFS part–whole grain index `ℓ`.
- **Layers & areas.** Review pipeline: notes (`research_notes/`) → verification
  (`bibliography/`) → chapters (`review/`) → report and agenda (`reports/`, `agenda/`).
  Semantics & harness area (`semantics/`): versioned CFS baseline
  (`claude_fable_semantics.md`), `research/` (+ `research/verification/`), `audit/`,
  and `spec/`. Write only in the layer/files your task names; do not edit another
  agent's notes file unless your task is to verify it.
- **Cross-referencing & CFS baseline (`ADR-0005`).** The `ADR-0004` reference firewall is
  repealed. `review/`, `reports/`, `agenda/`, and `semantics/` may freely
  cross-reference cognitive-science findings, candidate formal strengthenings to CFS,
  and harness engineering, subject to evidential hygiene above. Keep
  `semantics/claude_fable_semantics.md` as the versioned baseline: test its definitions
  and theorems and propose explicit strengthenings in `semantics/research/`,
  `semantics/audit/`, or `semantics/spec/` for author approval rather than editing the
  baseline in place. Audit formal specs in `semantics/spec/` before writing production
  harness code.
- **Marked relation sections (`ADR-0006`).** In `review/`, `reports/`, and `agenda/`,
  material about CFS or the harness goes only in one section headed
  `## Relation to the semantics and harness (non-evidential)`, written after the
  evidential content is final and covering counter-evidence as fully as support. The
  evidence matrix, digests, and glossary never refer to CFS or the harness. Agents writing
  or reviewing evidential content do not read `semantics/` or `src/fable_harness/`.
  `make validate` enforces the placement.
- **Methodological objectivity (no cherry-picking).** Literature searches and notes
  (`research_notes/`) must preserve scientific objectivity and the honesty clause
  (charter §4.2): do not cherry-pick or omit counter-evidence to flatter CFS or the
  harness design (`ADR-0005`).
- **Provenance.** Front matter on every file you write (see protocol and
  `semantics/README.md`). Say "LLM-assisted"; do not record model names or versions.

## Tools that work here

- Web search; Consensus; PubMed; alphaXiv (arXiv full text).
- Crossref and OpenAlex APIs with `curl`, for example
  `curl -s "https://api.crossref.org/works?query.bibliographic=TITLE+AUTHOR&rows=3"` and
  `curl -s "https://api.openalex.org/works?search=TERMS&per-page=5"`.
  The Semantic Scholar API is rate-limited from this environment.
- Never put personal information about the user in a query.

## Checks

- `make validate` runs `scripts/validate_repo.py` (offline): front matter, citation keys,
  verification status, Marr tags, `semantics/` front matter and
  `semantics/research/verification/*.json` records (`ADR-0004`/`ADR-0005`), and a
  framing-term report for human review.
- `make verify-bib` runs `scripts/verify_bib.py` (network): re-checks DOIs and titles in
  `bibliography/references.bib` against Crossref.
- `make pdf` builds the report and chapters with pandoc and citeproc.

## Paths

The research title contains spaces: quote paths in shell commands, for example
`"research_notes/Symbolic cognition across minds and machines/01_lot_ctm_foundations.md"`.

The decisions ledger is `semantics/spec/04_decision_brief.md`: every decision waiting for
the repository owner, with a summary table in its section 2. Read it before proposing a
change to CFS, the specs or the harness. Nothing in it is approved until the owner says so.

The canonical text of the semantics is `semantics/claude_fable_semantics.md`. It was put in
place on 2026-12-15 under the owner's Decision 4 (ledger, end of section 8). It is generated:
it is the revision draft (`semantics/spec/05_revision/draft/cfs_revision_draft.md`) under a
plain header, written by `scripts/place_canonical_text.py`, whose `--check` verifies it. Do
not edit it by hand. A change to the text is an amendment under `semantics/spec/05_revision/`
that the owner approves, followed by a rebuild of the draft and of the canonical file.

The text that file held before is kept unchanged as
`semantics/claude_fable_semantics_first_text.md`, and the owner's later text, from which the
revision started, as `semantics/claude_fable_semantics_later_text.md`. Do not edit either.
Everything written before 2026-12-15 that cites `semantics/claude_fable_semantics.md` by
line, or calls it "the baseline", means the first text: the specs 00 to 04, the audits, the
kernel, the tests, the imports and the relation sections. In the files of the revision,
"draft line N" as the closing batch uses it is line N of the canonical text.

The register of gaps is `semantics/audit/10_revision_gap_register.md`, the comparison of the
first text and the later text is `semantics/audit/11_later_text_comparison.md`, and the audit
of the later text is `semantics/audit/12_later_text_audit/` (start with its `00_index.md`).
The repair is under `semantics/spec/05_revision/` (start with its `00_index.md`); the owner's
decisions on it are at the end of section 8 of the ledger. A first attack on the text's rule
against a restated answer is in `semantics/audit/14_rule_attack_round/`.
A check of 79 leads on the canonical text from bulk reading passes by a second reader (which stand, which do
not, which turn on a reading; with two scripts) is `semantics/audit/16_leads_on_the_canonical_text/`.
A check of 97 leads that the code of a built milestone of the constructor bridge differs from its specification
(69 stand, none changes a reported result; with nine scripts) is `semantics/audit/17_leads_on_the_built_milestones/`.
A check of 68 further leads, on the measured run (M10) against its specification and on four passages of the canonical text
(none changes a reported result; with five scripts), is `semantics/audit/18_leads_on_the_measured_run_and_the_text/`.
The audit of the construction side (what is stated, specified, built and shown to work on how
questions, conjectures and accounts are produced, as distinct from checked) is
`semantics/audit/15_construction_side/` (start with its `00_summary.md`).
A proposal for a constructor above the checker (a theory of the bridge from the semantics to a
constructor of conjectures, and eleven milestones) is `semantics/spec/06_constructor_bridge/` (start
with its `00_index.md`); its decisions for the owner are in the last two subsections of the ledger's
section 8, the second of which holds the questions put to the owner when the first build ended (2026-12-18).
It is a draft: nothing in it is approved. Its first milestone (M1) is built as a test fixture
under `tests/fable_constructor/`, its second (M2) is a specification with a parse script for test use, and from
the third on its code is in `src/fable_constructor/`; the index's section 2c says which milestones are built
and which have been reviewed.
