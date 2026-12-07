---
title: "ADR-0005: Semantics strengthening and symbolic harness mission"
status: "accepted; point 2 amended by ADR-0006"
date: 2026-12-05
---

# ADR-0005: Semantics strengthening and symbolic harness mission

> Point 2 (free cross-referencing) is amended by
> [ADR-0006](ADR-0006-marked-relation-sections.md): CFS and harness material in
> `review/`, `reports/` and `agenda/` is confined to one marked, non-evidential section.

## Context

In `docs/04_original_brief.md`, the project lead wrote:

> This is for my semantics project. But do not use that to bias your focus.

That sentence instructed **methodological non-cherry-picking** during the literature
review: agents surveying cognitive science, animal cognition, neuroscience, and machine
learning must report what the evidence actually shows (including challenges and failed
replications under charter §4.2) rather than selectively distorting or suppressing
empirical literature to flatter a downstream design.

An earlier LLM-assisted draft of `docs/00_research_charter.md` (v1.0) misconstrued that
instruction as: *"The review is written for cognitive science, not for semantics."*
[ADR-0001](ADR-0001-theoretical-scope-and-exclusions.md) (point 4) and
[ADR-0004](ADR-0004-semantics-area.md) (points 2–3) then layered an over-restrictive gag
firewall (`FIREWALL_RE` and one-way reading) on top of that misreading. That firewall
banned `review/`, `reports/`, and `agenda/` from referencing `semantics/`, treated the
Claude Fable Semantics (`semantics/claude_fable_semantics.md`, hereafter CFS) as
untouchable rather than an active target of formal stress-testing, and obscured why the
repository exists.

The project lead has clarified the true mission of the repository so that the literature
corpus, formal theory work, and engineering work align directly.

## Decision

1. **Twin repository mission.** Grounded in and supported by the symbolic-cognition and
   neurosymbolic literature corpus, the repository's overarching mission is twofold:
   - **(1) Strengthen, stress-test, and refine the Claude Fable Semantics
     (`semantics/claude_fable_semantics.md`):** formalize prose clauses, probe theorem
     hypotheses and Part XV defeat conditions, establish exact formal relations and
     separations against neighbouring frameworks (such as structural causal models and
     causal abstraction), and propose explicit formal strengthenings for author
     approval; and
   - **(2) Design and build a symbolic harness for LLMs to drive:** specify, formally
     verify, and (following human audit of formal specifications) implement an auditable
     symbolic harness grounded in CFS and informed by cognitive-science and neurosymbolic
     evidence.

2. **Repeal of the gag firewall; replacement with evidential hygiene.**
   - Point 4 of `ADR-0001` is clarified as methodological objectivity rather than
     isolation, and the gag-firewall rules of `ADR-0004` (point 2's `FIREWALL_RE`
     reference ban and point 3's one-way reading ban) are **repealed**. `ADR-0004` is
     marked `superseded by ADR-0005`.
   - **Methodological objectivity (`charter §4.1–§4.2`):** Literature notes
     (`research_notes/`) and review chapters (`review/`) keep full scientific objectivity
     and the honesty clause: evidence and counter-evidence are reported faithfully without
     cherry-picking to favour CFS or a harness design.
   - **Citation hygiene (`ADR-0002` preserved):** Empirical and academic citations in
     `review/`, `reports/`, and `agenda/` still require verified keys in
     `bibliography/references.bib` (`verification = verified` or `corrected`), ensuring
     that unverified web URLs in imported `semantics/` documents never leak into
     `bibliography/references.bib`. Citations inside `semantics/` remain segregated unless
     independently vetted under `ADR-0002`, and `semantics/research/` verification records
     are stored separately in `semantics/research/verification/*.json`.
   - **Free cross-referencing:** Subject to the evidential and citation rules above,
     `review/`, `reports/`, `agenda/`, and `semantics/` may freely cross-reference
     cognitive-science findings, neurosymbolic results, candidate formal strengthenings
     to CFS, and symbolic harness engineering.

3. **Versioned CFS baseline and explicit refinement workflow.**
   - `semantics/claude_fable_semantics.md` remains the **versioned baseline** of the
     theory. Agents must not silently mutate it in place.
   - Work in `semantics/research/`, `semantics/audit/`, and `semantics/spec/` tests its
     definitions, constructions, and theorems and surfaces explicit candidate
     strengthenings or amendments for **author approval** before the baseline itself is
     updated via a new versioned revision.
   - Similarly, formal build proposals and specifications are audited in
     `semantics/spec/` (and `semantics/research/`) before production harness code is
     written.

4. **Governance retained from `ADR-0004`.**
   - Keep the top-level `semantics/` layout, expanded to include `semantics/spec/` for
     audited build proposals and formal specifications alongside `semantics/research/`
     (including `semantics/research/verification/`) and `semantics/audit/`.
   - Keep YAML front-matter validation on every Markdown file in `semantics/` except
     `README.md` (`title`, plus `imported` or `created`; provenance says
     `"LLM-assisted"` with no LLM model names or versions).
   - Keep `ADR-0002` bibliographic separation and validate JSON verification records in
     `semantics/research/verification/*.json` when present.

## Consequences

- `docs/00_research_charter.md` is updated to version `1.1` to state the twin mission and
  evidential hygiene.
- `ADR-0001` point 4 and `ADR-0004` are annotated to record this clarification and
  supersession.
- `CLAUDE.md`, `README.md`, and `semantics/README.md` replace the firewall instructions
  with `ADR-0005` governance, document `semantics/spec/`, and preserve the baseline and
  provenance rules.
- `scripts/validate_repo.py` removes `FIREWALL_RE` and the cross-reference error over
  `review/`, `reports/`, and `agenda/`, retains `semantics/**/*.md` front-matter checks,
  and validates `semantics/research/verification/*.json` records against the same
  required keys as `bibliography/verification/*.json`.
