# Symbolic cognition across minds and machines

A research and engineering repository with two linked goals ([ADR-0005](docs/decisions/ADR-0005-semantics-and-harness-mission.md)),
grounded in an exhaustive literature review and theoretical synthesis on **symbolic
structures and symbolic representations** in human reasoning, non-human biological
cognition (animals and pre-linguistic infants) and neurosymbolic/artificial systems:

1. **Strengthen, stress-test, and refine the Claude Fable Semantics**
   ([`semantics/claude_fable_semantics.md`](semantics/claude_fable_semantics.md)); and
2. **Design and build a symbolic harness for LLMs to drive**, specified and verified
   from the semantics and informed by the cognitive-science and neurosymbolic corpus.

The repository is also a worked example of how to run an LLM-assisted research and
specification agenda so that every claim stays traceable, checkable and open to revision.

## Start here

| If you want… | Read |
|--------------|------|
| The synthesis | [`reports/Symbolic cognition across minds and machines.md`](reports/) |
| The full literature review, by theme | [`review/`](review/) (chapter map in [`docs/03_search_plan.md`](docs/03_search_plan.md)) |
| The landmark experiments in one table | [`bibliography/evidence_matrix.md`](bibliography/) |
| Open questions and next steps | [`agenda/research_agenda.md`](agenda/) |
| Scope, questions, exclusions, evidence standards | [`docs/00_research_charter.md`](docs/00_research_charter.md) |
| How the work was done and checked | [`docs/01_protocol.md`](docs/01_protocol.md), [`docs/decisions/`](docs/decisions/) |
| Terms (variable binding, Merge, role–filler independence…) | [`docs/02_glossary.md`](docs/) |
| Semantics & symbolic harness area (CFS baseline, R1–R3 research, audits, specs) | [`semantics/`](semantics/README.md) ([ADR-0005](docs/decisions/ADR-0005-semantics-and-harness-mission.md)) |
| Slice 1 build proposal & spec suite (`00_–03_` + `CFS-S01..S12`) | [`semantics/spec/00_build_proposal_overview.md`](semantics/spec/00_build_proposal_overview.md), [`01_`](semantics/spec/01_cfs_strengthening_proposals.md), [`02_`](semantics/spec/02_cfs_ir_and_driver_protocol_spec.md), [`03_`](semantics/spec/03_verification_kernel_and_witness_spec.md), [`audit/04_`](semantics/audit/04_build_proposal_audit.md) |
| Symbolic harness package (Milestone M1 complete; M2–M5 pending) | [`src/fable_harness/`](src/fable_harness/), [`tests/fable_harness/`](tests/fable_harness/), [`pyproject.toml`](pyproject.toml) |

## Research questions

1. **Foundations.** What makes a representation discrete and symbolic, at each of
   Marr's three levels?
2. **Non-human and pre-linguistic symbols.** What is the strongest evidence that animals
   and infants compute over symbolic primitives with specialised mechanisms rather than
   by association?
3. **Human singularity.** How do recursive syntax and conceptual bootstrapping combine
   core systems into open-ended, cross-domain thought?
4. **The reasoning boundary.** What architecture does genuine reasoning require, and how
   do LLMs and other subsymbolic systems fare against it?
5. **Mechanistic tests.** When does mechanistic evidence show that continuous hardware
   implements a discrete symbolic algorithm?
6. **Internal debates.** What is unresolved inside the symbolic camp?

## Repository layout

```
├── CLAUDE.md, AGENTS.md          rules for any agent working here (read first)
├── docs/
│   ├── 00_research_charter.md    mission, questions, scope, exclusions, honesty clause, standards
│   ├── 01_protocol.md            pipeline, notes format, tags, citation verification
│   ├── 02_glossary.md            key terms
│   ├── 03_search_plan.md         subtopic decomposition and chapter map
│   └── decisions/                architecture decision records (ADR-0001..ADR-0005)
├── workflows/                    orchestration scripts and topic briefs (topics.json)
├── research_notes/<title>/       layer 1: one notes file per subtopic
├── bibliography/
│   ├── verification/             layer 2: per-citation verification records (JSON)
│   ├── references.bib            layer 2: merged, verified bibliography
│   └── evidence_matrix.md        layer 2: landmark paradigms
├── review/                       layer 3: literature-review chapters
├── reports/                      layer 4: integrated theoretical synthesis
├── agenda/                       layer 4: research agenda and open questions
├── semantics/                    semantics strengthening & symbolic harness area (ADR-0005)
│   ├── claude_fable_semantics.md versioned Claude Fable Semantics baseline (changes via author approval)
│   ├── research/                 00_–03_ Gaps 1, 2, 5 agenda & reports (+ verification/01_–03_.json)
│   ├── audit/                    audits 00_–03_ (Google Doc) + 04_build_proposal_audit.md (spec suite)
│   └── spec/                     00_–03_ Slice 1 build proposal, CFS-S01..S12, CFS-IR/MCP & kernel specs
├── src/fable_harness/            symbolic harness (Milestone M1 complete; M2–M5 pending)
│   ├── ir/                       CFS-IR v1.0 schemas, ExprDAG, 12-tool MCP schemas, adapters
│   └── kernel/                   Z3 compiler, static/algebra checks, interventional role engine
├── tests/fable_harness/          M1 exit gates & property/schema tests (38 passed)
├── pyproject.toml                fable-harness package & pytest configuration
├── scripts/                      validate_repo.py (offline), verify_bib.py (Crossref)
├── Makefile                      make validate | verify-bib | test-harness | html | pdf
└── .github/workflows/validate.yml  CI: runs the offline checks on every push
```

## How this repository uses LLM agents (practices)

1. **Charter before search.** Questions, inclusion and exclusion criteria, and evidence
   standards are fixed in writing before any agent searches, and changed only through a
   decision record. This keeps many agents aligned and stops scope drift.
2. **Agent instruction file.** `CLAUDE.md` (mirrored by `AGENTS.md`) states the binding
   rules every agent session loads: framing, honesty, citation integrity, Marr tags,
   layer discipline, evidential hygiene.
3. **Decompose, then parallelise.** The question is split into mutually exclusive,
   jointly exhaustive subtopics (`workflows/topics.json`), each researched by its own
   agent with an explicit brief and seed list.
4. **Seeds are hypotheses, not facts.** Seed citations from human memory are marked
   unverified and must be confirmed by the agent before use.
5. **Adversarial verification.** A separate verifier checks every citation against
   Crossref, OpenAlex, PubMed, arXiv, publisher or catalogue records, and checks that
   landmark claims match their sources. Results are stored, and the notes corrected in
   place.
6. **Layered provenance.** Notes → verified bibliography → chapters → report. Each layer
   cites only what the layer above verified; `make validate` enforces it in CI.
7. **Independent review of synthesis.** Each chapter is reviewed by a fresh agent for
   framing violations, citation fidelity and level confusions, and the fixes are logged.
8. **Explicit levels and evidence types.** Inline `[Marr:C|A|I]` and `[Evidence:…]` tags
   keep levels of analysis apart and make the strength of support visible.
9. **Honest scope.** Exclusions govern framing, not facts: challenges to the favoured
   view are reported with the response (ADR-0001).
10. **Reproducible orchestration.** Workflow scripts and briefs are committed, so the run
    can be inspected, criticised and repeated; provenance says "LLM-assisted" rather than
    naming models.
11. **Evidential hygiene & spec-before-code (ADR-0005).** Synthesis layers and
    `semantics/` cross-reference freely without a gag firewall while keeping
    `bibliography/references.bib` segregated from unverified web URLs (`ADR-0002`);
    `semantics/claude_fable_semantics.md` stays a versioned baseline refined through
    explicit proposals, and formal specifications in `semantics/spec/` are audited
    before production harness code is built.

## Working with the repository

```bash
make validate        # offline consistency checks (also run in CI)
make test-harness    # run Milestone M1 symbolic harness pytest suite (38 passed; M2–M5 pending)
make verify-bib      # re-check DOIs and titles against Crossref (network)
make html            # build HTML with pandoc + citeproc into build/
```

To extend the review: add a subtopic brief to `workflows/topics.json`, run the research
workflow for it, let the verifier pass, then update the affected chapter and the report.
Record method changes as a new ADR.

## Status

See [`CHANGELOG.md`](CHANGELOG.md).
