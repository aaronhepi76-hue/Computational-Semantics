---
title: "ADR-0002: Layered artifacts, provenance and adversarial citation verification"
status: accepted
date: 2026-12-05
---

# ADR-0002: Layered artifacts, provenance and adversarial citation verification

## Context

LLM research agents produce fluent text that can contain invented or conflated
citations, wrong years and venues, and overstated findings. A literature review is only
as good as its traceability from claim to source.

## Decision

1. Work is split into four layers (protocol §1): per-subtopic notes, verification
   records and bibliography, review chapters, integrated report and agenda. Each layer
   reads only from the layers above it.
2. Every citation in the notes is checked by a separate verifier agent whose default
   stance is "not verified" until an authoritative record is found. Results are stored as
   JSON in `bibliography/verification/`, and the notes are corrected in place.
3. Claim fidelity (does the source say this?) is checked for every landmark, challenge
   and quantitative claim.
4. Chapters and reports may cite only keys whose `verification` field in
   `references.bib` is `verified` or `corrected`; `make validate` enforces this.
5. Orchestration scripts and topic briefs are versioned in `workflows/`, so the run can
   be inspected and repeated. Provenance notes say "LLM-assisted" and do not record
   model names or versions.

## Consequences

- Verification roughly doubles the agent cost of the research phase; accepted.
- Books and chapters without Crossref records are verified against publisher or library
  catalogue pages; `scripts/verify_bib.py` reports them as `no-record`, which is expected.
