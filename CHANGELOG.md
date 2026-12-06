# Changelog

All notable changes to the research corpus and its method. Newest first.

## 2026-12-05

### Semantics area (outside the review)
- New top-level `semantics/`, firewalled from the review layers by ADR-0004
  (`docs/decisions/ADR-0004-semantics-area.md`): nothing in it may be cited from
  `review/`, `reports/` or `agenda/`, and the semantics must not steer the review.
- Imported the Claude Fable Semantics (`semantics/claude_fable_semantics.md`; user-supplied
  revision, body unchanged) and the owner-supplied Google Doc "Symbolic Languages for
  Fable Harness" (`semantics/research/symbolic_languages_for_fable_harness.md`; mechanical
  export cleanup by `semantics/research/clean_gdoc_export.py`).
- Verified LLM-assisted audits of the Google Doc in `semantics/audit/` (synthesized in
  `00_audit_summary.md`):
  - `01_fidelity_to_semantics.md`: 3 critical, 12 major (M12 noted as arguable rather than
    settled), 15 minor findings against the semantics.
  - `02_citations_and_tool_claims.md`: 126 Works cited audited (97 verified, 8 verified
    [bot wall], 10 corrected, 11 unsupported, 0 not found, 0 dead links) plus benchmark
    and tool-capability verification.
  - `03_repo_crosswalk.md`: one-way crosswalk across 21 verified notes and 2,578
    verification records (2/126 citation overlap; 80 verified/corrected keys mapped in
    6 areas plus tooling).
- `scripts/validate_repo.py`: checks front matter in `semantics/` and fails if a review,
  report or agenda file refers to `semantics/`.
- `CLAUDE.md`: "Semantics firewall" and `make validate` semantics/firewall coverage added.

### Research pass 1 (layer 1)
- Notes for all 13 subtopics in `research_notes/Symbolic cognition across minds and machines/`
  (about 8,000–13,500 words each).
- 1,625 citation records checked by independent verifiers
  (`bibliography/verification/`): 1,585 verified, 37 corrected, 2 unverifiable, 1 not
  found (removed). Claim fidelity: 1,356 supported, 223 partially supported and
  rewritten, 7 misrepresented and rewritten, 39 routine background citations not checked.
- Researcher-reported gaps collected in `workflows/research_gaps.json` for the
  gap-analysis round (`workflows/gap.js`).

### Added
- Research charter, protocol, search plan and chapter map (`docs/`).
- Agent instructions (`CLAUDE.md`, `AGENTS.md`).
- Decision records ADR-0001 (scope, exclusions, honesty clause), ADR-0002 (layered
  provenance and citation verification), ADR-0003 (Marr-level and evidence tagging).
- Topic briefs for 13 subtopics (`workflows/topics.json`) and the research workflow
  (`workflows/research.js`).
- Validation scripts (`scripts/validate_repo.py`, `scripts/verify_bib.py`), `Makefile`,
  CI workflow.
