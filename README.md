# Symbolic cognition across minds and machines

An exhaustive literature review and theoretical synthesis on **symbolic structures and
symbolic representations** in human reasoning, non-human biological cognition (animals
and pre-linguistic infants) and non-reasoning artificial systems, grounded in classical
computational cognitive science, biolinguistics and the Language of Thought tradition.

The repository is also a worked example of how to run an LLM-assisted research agenda
so that every claim stays traceable, checkable and open to revision.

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
| The downstream semantics project (Claude Fable Semantics, harness research, audits); not part of the review | [`semantics/`](semantics/README.md) ([ADR-0004](docs/decisions/ADR-0004-semantics-area.md)) |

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
│   ├── 00_research_charter.md    questions, scope, exclusions, honesty clause, standards
│   ├── 01_protocol.md            pipeline, notes format, tags, citation verification
│   ├── 02_glossary.md            key terms
│   ├── 03_search_plan.md         subtopic decomposition and chapter map
│   └── decisions/                architecture decision records (ADRs) for method choices
├── workflows/                    orchestration scripts and topic briefs (topics.json)
├── research_notes/<title>/       layer 1: one notes file per subtopic
├── bibliography/
│   ├── verification/             layer 2: per-citation verification records (JSON)
│   ├── references.bib            layer 2: merged, verified bibliography
│   └── evidence_matrix.md        layer 2: landmark paradigms
├── review/                       layer 3: literature-review chapters
├── reports/                      layer 4: integrated theoretical synthesis
├── agenda/                       layer 4: research agenda and open questions
├── semantics/                    downstream semantics project, firewalled from the review (ADR-0004)
│   ├── claude_fable_semantics.md the Claude Fable Semantics (imported, body unchanged)
│   ├── research/                 harness research (imported Google Doc + export cleanup script)
│   └── audit/                    audits of the research: summary, fidelity, citations, repo crosswalk
├── scripts/                      validate_repo.py (offline), verify_bib.py (Crossref)
├── Makefile                      make validate | verify-bib | html | pdf
└── .github/workflows/validate.yml  CI: runs the offline checks on every push
```

## How this repository uses LLM agents (practices)

1. **Charter before search.** Questions, inclusion and exclusion criteria, and evidence
   standards are fixed in writing before any agent searches, and changed only through a
   decision record. This keeps many agents aligned and stops scope drift.
2. **Agent instruction file.** `CLAUDE.md` (mirrored by `AGENTS.md`) states the binding
   rules every agent session loads: framing, honesty, citation integrity, Marr tags,
   layer discipline.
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

## Working with the repository

```bash
make validate        # offline consistency checks (also run in CI)
make verify-bib      # re-check DOIs and titles against Crossref (network)
make html            # build HTML with pandoc + citeproc into build/
```

To extend the review: add a subtopic brief to `workflows/topics.json`, run the research
workflow for it, let the verifier pass, then update the affected chapter and the report.
Record method changes as a new ADR.

## Status

See [`CHANGELOG.md`](CHANGELOG.md).
