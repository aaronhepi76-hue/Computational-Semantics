# Semantics area

This directory is central to the repository's twin mission under
[ADR-0005](../docs/decisions/ADR-0005-semantics-and-harness-mission.md) (which
supersedes the firewall in [ADR-0004](../docs/decisions/ADR-0004-semantics-area.md)):

1. **Strengthen, stress-test, and refine the Claude Fable Semantics**
   ([`claude_fable_semantics.md`](claude_fable_semantics.md)): formalize prose clauses,
   test theorem hypotheses and Part XV defeat conditions, relate CFS precisely to
   causal abstraction and cognitive science, and surface explicit strengthening
   proposals for author approval; and
2. **Design and build a symbolic harness for LLMs to drive**, grounded in CFS and
   informed by the symbolic-cognition and neurosymbolic literature corpus.

## Open decisions: one ledger

Every decision that is waiting for the repository owner is kept in one place:
[`spec/04_decision_brief.md`](spec/04_decision_brief.md). Its section 2 is the summary
table: A1–A17 are needed before the notation's design document, B1–B12 concern the
baseline, the candidate strengthenings and settings, and C1–C10 are corrections that go
ahead unless the owner objects. Its section 7 lists candidates X1–X20 from an external
review, and its section 8 points to the revision material of 2026-12-10 (decisions Y1–Y5). Nothing in it is approved until the owner says so. Read it
before proposing a change to CFS, the specs or the harness, and record new open decisions
there, not in a new file.

## Governance and evidential hygiene (ADR-0005)

- **No gag firewall:** The `ADR-0004` reference ban and one-way reading restriction are
  repealed. `semantics/` and the synthesis/agenda layers (`review/`, `reports/`,
  `agenda/`) may freely cross-reference cognitive-science findings, candidate formal
  strengthenings to CFS, and harness engineering.
- **Bibliographic separation (`ADR-0002` retained):** Sources and web URLs inside
  `semantics/` are **not** merged into `bibliography/references.bib`. Literature-review
  layers (`review/`, `reports/`, `agenda/`) still require `bibliography/references.bib`
  keys with `verification = verified` or `corrected`. Verification records for
  `semantics/research/` are stored separately in `semantics/research/verification/*.json`
  and checked by `make validate`.
- **Canonical CFS text:** [`claude_fable_semantics.md`](claude_fable_semantics.md) is the
  canonical text of the semantics, put in place on 2026-12-15 (ledger, Decision 4). It is
  generated from the revision draft by `scripts/place_canonical_text.py` and is not edited by
  hand. Research, audits and specifications test its definitions and theorems and propose
  explicit strengthenings for author approval; an approved change enters as an amendment
  under [`spec/05_revision/`](spec/05_revision/00_index.md), followed by a rebuild.
  The text that file held before is kept as
  [`claude_fable_semantics_first_text.md`](claude_fable_semantics_first_text.md), and the
  owner's later text, from which the revision started, as
  [`claude_fable_semantics_later_text.md`](claude_fable_semantics_later_text.md). Files
  written before 2026-12-15 that cite `claude_fable_semantics.md` by line, or call it the
  baseline, mean the first text.
- **Spec-before-code discipline:** Formal build proposals and harness/CFS-refinement
  specifications are written and audited in `semantics/spec/` (alongside research
  agendas in `semantics/research/` and audits in `semantics/audit/`) before production
  harness code is written.

## Directory & files

| Path | What it is | Provenance |
|------|------------|------------|
| [`claude_fable_semantics.md`](claude_fable_semantics.md) | The Claude Fable Semantics (CFS): a structural class of explanatory creativity, with selected and constructed correspondence (Parts 0–XVI). | Canonical text since 2026-12-15: the owner's later text with the 232 amendments of the revision ([`spec/05_revision/`](spec/05_revision/00_index.md)) under a plain header. Generated, not edited by hand; `scripts/place_canonical_text.py --check` verifies it against the revision draft. Changes only via amendments approved by its author (ADR-0005). |
| [`claude_fable_semantics_first_text.md`](claude_fable_semantics_first_text.md) | The text of CFS that the repository held as `claude_fable_semantics.md` until 2026-12-15 (785 lines). The specs 00 to 04, the audits, the kernel and the tests written before that date cite it by line and call it the baseline. | User-supplied, imported 2026-12-05. Bytes unchanged by the move (SHA-256 begins `5a5bb9878bc4e2eb`). |
| [`claude_fable_semantics_later_text.md`](claude_fable_semantics_later_text.md) | A later text of CFS (Parts 0–XVI): 163 lines new or rewritten against the first text, Parts VI and XIII unchanged. On 2026-12-10 the owner chose it as the text the revision starts from. It was audited on the same day ([`audit/12_later_text_audit/`](audit/12_later_text_audit/00_index.md)); its own header was written at import, before that audit. The specs, kernel and tests are keyed to the first text. | User-supplied, imported 2026-12-10. Lines 13 to 882 are the supplied file byte-for-byte; compared with the first text in [`audit/11_later_text_comparison.md`](audit/11_later_text_comparison.md). |
| [`research/symbolic_languages_for_fable_harness.md`](research/symbolic_languages_for_fable_harness.md) | "Symbolic Languages and Harness Architectures for Claude Fable Semantics": survey of proposed symbolic languages and harness stacks. | Owner-supplied Google Doc ([original](https://docs.google.com/document/d/1jP7d7n9f3r33lufkXTYuchChX1rXrqt8UCGQaDlKu9g/edit)), imported 2026-12-05 (`status: audited`). Read alongside [`audit/00_audit_summary.md`](audit/00_audit_summary.md). |
| [`research/clean_gdoc_export.py`](research/clean_gdoc_export.py) | Mechanical cleanup applied to the Google Docs Markdown export (heading bold markers, Works cited layout, URL escapes). | Committed so the import can be repeated and checked. |
| [`research/00_gaps_1_2_5_research_agenda.md`](research/00_gaps_1_2_5_research_agenda.md) | Slice 1 (Gaps 1, 2, 5) research agenda across Tracks R1–R3 and spec-readiness gates `G1–G4`. | LLM-assisted research design (`status: verified`). |
| [`research/01_cfs_ir_and_llm_protocol.md`](research/01_cfs_ir_and_llm_protocol.md) | Track R1 (Gap 1): multi-sorted `CFS-IR` AST, role/query/`(A)` formalization, Pydantic/JSON-Schema audit, 12-tool MCP protocol (`CS1–CS7`). | LLM-assisted (`status: verified`; 14 records in [`research/verification/01_cfs_ir_and_llm_protocol.json`](research/verification/01_cfs_ir_and_llm_protocol.json)). |
| [`research/02_solver_algorithms_z3_clingo.md`](research/02_solver_algorithms_z3_clingo.md) | Track R2 (Gap 2): Z3 `5.5.0` `(F1)` portfolio, SCM causal-abstraction separation, `NC+`, `(K)`/`≡_ℓ`, Clingo `5.8.3` `(S)`/`(K2)/(K3)`, $\Sigma_2^P$/treewidth proofs (`R2-S1–R2-S5`). | LLM-assisted (`status: verified`; 23 records in [`research/verification/02_solver_algorithms_z3_clingo.json`](research/verification/02_solver_algorithms_z3_clingo.json)). |
| [`research/03_witnesses_and_part_xv_workbench.md`](research/03_witnesses_and_part_xv_workbench.md) | Track R3 (Gap 5): Derivation 10 `{0..5}`, Part V–VII witnesses, 12/12 Part XV theorem & hypothesis-drop checks, Attacks A–E (`S-NC1`, `S-D1`, `S-D11`, `S-D10`, `S-I2/S-CT2`, `S-AttE`). | LLM-assisted (`status: verified`; 10 records in [`research/verification/03_witnesses_and_part_xv_workbench.json`](research/verification/03_witnesses_and_part_xv_workbench.json)). |
| [`audit/00_audit_summary.md`](audit/00_audit_summary.md) | Verdict on the Google Doc survey, top findings across fidelity/citations/crosswalk, and remediation steps. | LLM-assisted (`status: verified`). |
| [`audit/01_fidelity_to_semantics.md`](audit/01_fidelity_to_semantics.md) | Does the Google Doc state CFS accurately? Findings graded critical / major / minor. | LLM-assisted audit (`status: verified`). |
| [`audit/02_citations_and_tool_claims.md`](audit/02_citations_and_tool_claims.md) | Do the Works cited entries exist and support the text, and do tool claims hold? | LLM-assisted audit (`status: verified`). |
| [`audit/03_repo_crosswalk.md`](audit/03_repo_crosswalk.md) | Crosswalk mapping verified repository findings and tooling to the Google Doc and CFS. | LLM-assisted (`status: verified`). |
| [`audit/04_build_proposal_audit.md`](audit/04_build_proposal_audit.md) | Two-lens adversarial audit of `spec/00_–03_` (CFS mathematical fidelity & strengthening soundness; cross-spec consistency, empirical grounding & guardrails). | LLM-assisted two-lens adversarial audit (`status: verified`). |
| [`audit/05_owner_additions_audit.md`](audit/05_owner_additions_audit.md) | Audit of the ten owner commits e47735c to 610d6a1 (governance, validator, semantics research and specs, `src/fable_harness`, tests, CI): 112 findings that verifiers confirmed (77) or partly confirmed (35), 1 critical and 28 major, each with a proposed fix, plus 22 issues the verifiers found, with reproduction scripts in [`audit/05_repro/`](audit/05_repro/). | LLM-assisted: nine audit lanes, each checked by an independent adversarial verifier (`status: reviewed`; not yet reviewed by the owner). |
| [`audit/06_reader_guide_comparison_and_kernel_check.md`](audit/06_reader_guide_comparison_and_kernel_check.md) | Comparison of the owner's reader's guide with the baseline (17 points confirmed, 13 corrected in wording, none refuted), six loose spots in the baseline (L1–L6) and three doubts about the kernel (K1–K3), with reproduction scripts in [`audit/06_repro/`](audit/06_repro/). | LLM-assisted (`status: reviewed`). |
| [`audit/07_kernel_followup_fidelity_and_clamp.md`](audit/07_kernel_followup_fidelity_and_clamp.md) | Follow-up on the kernel doubts: the fidelity failures in the notation probe came from how the probe was encoded, and the clamp test of `CFS-S01` compares answers only, which is a defect in that candidate's wording; reproduction scripts in [`audit/07_repro/`](audit/07_repro/). | LLM-assisted (`status: reviewed`). |
| [`audit/08_imported_packages_verification.md`](audit/08_imported_packages_verification.md) | Verification of the two owner-supplied packages in [`imports/`](imports/README.md): nine passes, per-claim verdicts, corrections, what was not checked, a table mapping the external review's recommendations to the decisions ledger, and twenty candidate additions to it (X1–X20). | LLM-assisted (`status: reviewed`; not yet reviewed by the owner). |
| [`audit/09_revision_stocktake/`](audit/09_revision_stocktake/00_index.md) | Stock-take for the revision: twelve reports, one reader each, on what the ledger and audits, the code, the notation probe, the first review, research clusters E and F and the book behind much of the theory show and do not show about the baseline (254 findings). | LLM-assisted (`status: draft`; one reader per report; quotations checked by script). |
| [`audit/10_revision_gap_register.md`](audit/10_revision_gap_register.md) | **Register of gaps for the revision.** Eight gaps that survived a sceptic (G-01 to G-08), sixteen choices of theory (T-01 to T-16), twelve candidates already in the ledger, twenty-three that did not stand, and minor points of wording, each with its status in the later text. No amendment wording. | LLM-assisted (`status: draft`; one sceptic per entry; no completeness critic; not reviewed by the owner). |
| [`audit/11_later_text_comparison.md`](audit/11_later_text_comparison.md) | Comparison of the later text with the baseline: why it is the later one, what changed by Part, how it stands on every open ledger decision and every register candidate, what it adds and removes, the decisions it takes that the ledger left to the owner, and thirteen problems seen in passing. | LLM-assisted (`status: draft`; one comparer; the later text itself is audited in `audit/12_later_text_audit/`). |
| [`audit/12_later_text_audit/`](audit/12_later_text_audit/00_index.md) | **Audit of the later text.** Four reports (organizations, questions and the account; transports, composition and derivations; the reasoner, the social material and the defeat conditions; the code and the specs), a sceptic's verdicts on each finding rated serious, an index that groups the 59 findings into twelve groups with what each needs from the owner, and the check scripts. One finding stands as serious: background in the single-component fidelity check breaks Derivation 1's corollary. No amendment wording. | LLM-assisted (`status: draft`; one auditor per report; a sceptic on the twelve findings rated serious only; the other forty-seven are unjudged; quotations checked by script). |
| [`imports/`](imports/README.md) | Two packages produced outside this repository's pipeline and supplied by the owner on 2026-12-10: a research review of CFS against commit `d23ea42`, and a literature review on the social embedding of human understanding. Not evidential content; their references are not in `bibliography/references.bib`. | Owner-supplied, imported 2026-12-10; bodies unchanged apart from added front matter and one documented removal. Read with audit 08. |
| [`spec/00_build_proposal_overview.md`](spec/00_build_proposal_overview.md) | Build Proposal Overview (Slice 1: Gaps 1, 2, 5): pre-implementation blueprint and proposed target layout (`NOT YET BUILT` snapshot; Track-2 §5 8-item human checklist remains pending — see Harness implementation status below for M1/M2 code), R1–R3 decision table, M1–M5 plan. | LLM-assisted specification (pre-code human audit). |
| [`spec/01_cfs_strengthening_proposals.md`](spec/01_cfs_strengthening_proposals.md) | Canonical reconciliation of 18 Track R1–R3 findings into `CFS-S01`–`CFS-S12` (Tiers 1–3), CFS loci/lines, and `strengthened_v1` vs. `strict_baseline` mode contracts. | LLM-assisted specification (pre-code human audit). |
| [`spec/02_cfs_ir_and_driver_protocol_spec.md`](spec/02_cfs_ir_and_driver_protocol_spec.md) | Normative `CFS-IR` v1.0 type grammar (`I-01`–`I-08`, `ExprDAG_FlatSSA`, external `Θ`/`𝒩`, `VerdictEnvelope`) and 12-tool MCP driver protocol. | LLM-assisted specification (pre-code human audit). |
| [`spec/03_verification_kernel_and_witness_spec.md`](spec/03_verification_kernel_and_witness_spec.md) | Normative Z3 `5.5.0` / Clingo `5.8.3` verification kernel (`derive_roles`, 4-stage `(F1)`, `NC++`, `(K)`/`≡_ℓ`, `(S)`/`(K2)/(K3)`, complexity envelope) and golden Suites `W1–W6`. | LLM-assisted specification (pre-code human audit). |
| [`spec/04_decision_brief.md`](spec/04_decision_brief.md) | **The decisions ledger.** Every open decision for the owner on the baseline, the candidate strengthenings, the kernel and the notation, with options and a recommendation for each; summary table in its section 2. | LLM-assisted (`status: reviewed`; not yet reviewed by the owner). |
| [`spec/05_revision/`](spec/05_revision/00_index.md) | **The revision of the later text.** Four repair batches in the order the theory depends on the twelve groups of the audit, each with an analysis, the amendments as exact old and new paragraphs, a sceptic's verdicts and a follow-up list for the harness; a draft generated by `scripts/build_revision_draft.py`; and an index with the state of every batch, the answers taken to the questions that change what the theory claims, and the outcome of every finding. Neither text is edited by it. | LLM-assisted (`status: draft`; in progress; nothing in it is approved). |

## Harness implementation status (Slice 1)

- **Milestone M1 (Complete — `38` baseline M1 exit-gate tests):**
  - **Packaging & build:** [`../pyproject.toml`](../pyproject.toml), [`../constraints-harness.txt`](../constraints-harness.txt), [`../Makefile`](../Makefile) (`test-harness` target), [`../.gitignore`](../.gitignore).
  - **`CFS-IR` v1.0 & protocol schemas ([`../src/fable_harness/ir/`](../src/fable_harness/ir/)):** `StrictModel` base (`extra="forbid"`, zero defaults), 7 `PortSort` variants & `GroundVal`, non-recursive `ExprDAG_FlatSSA` & `ExprBuilder`, `OrganizationIR` / `EditAlgebra` / `AlgebraicReparamDecl`, `QuestionIR`, `TransportIR` / `CandidateAccountIR`, external `ThetaInterface` / `NormativeInterface` / `ScopeAndNormalLedger`, `CriticismIR`, `VerdictEnvelope` (`GradedStandardFS`, `TrajectoryBoundT2`), 12-tool `MCP_TOOLS` & `MCP_PHASE_SCHEDULE` (`mcp_schemas.py`), and JSON Schema Draft `2020-12` / `sha256:` handle adapters (`schema_adapters.py`).
  - **Z3 compiler, algebra checks & role engine ([`../src/fable_harness/kernel/`](../src/fable_harness/kernel/)):** isolated-context `CompiledOrg` (`z3_compiler.py`), domain/Kleene/cylinder/reporting & exposure checks (`algebra_checks.py`), and `projections_equal`, interventional `derive_roles`, and `infer_respect` (`roles.py`) supporting `strengthened_v1` and `strict_baseline`.
  - **Exit gates & tests ([`../tests/fable_harness/`](../tests/fable_harness/)):** `38` baseline M1 exit-gate tests across `test_schema_compat.py` (`I-01`–`I-08`, 12-tool & phase union checks), `test_w1_deriv10.py` (`W1-01`, `W1-02a/b`, `W4-06` XOR/collider trap), `test_w5_part7.py` (`W5-06` `QF_NRA` shadow, `W5-01` `QF_LRA`, `W5-02` `QF_LIA`), and `test_ir_and_algebra.py`.
- **Milestone M2 & Track-1 Hardening (M1/M2-Scoped Implementation — `65` baseline M1/M2 tests + Track-1 regression & CI coverage suites):**
  - **Hybrid `(F1)` & `(F2)/(A)/NC++/NV` verification kernel ([`../src/fable_harness/kernel/`](../src/fable_harness/kernel/)):** 4-stage hybrid `(F1)` verification portfolio (`f1_portfolio.py`: component-exposure gate, folded forward sweep, independent cluster decomposition, BFS `|U| <= 2`, selector-folded finite MBQI & `QF_LRA` Maximal-Grow CEGAR + `qe` projection, minimal failing subset shrinking), exact relational hash-join fast path (`finite_eval.py`: `ExprVar`/`ExprConst` maps, `(F1)`, `(F2)`, `try_finite_query_fidelity`, `NC++`), whole-target `(F2)` & `tau` monoid homomorphism with `(F1)` whole-target short-circuiting, query pushforward & pullback factorization `(A)`, `QRange_C(t)`, `NC++` (`CFS-S01`) vs. `strict_baseline`, `NonVacuous`, and orchestrator `check_account` (`f2_a_nc_nv.py`), plus shared-context prefixing, projection caching, and non-BV `push()/pop()` solver reuse (`z3_compiler.py`, `algebra_checks.py`, `roles.py`).
  - **Spec update ([`spec/03_verification_kernel_and_witness_spec.md`](spec/03_verification_kernel_and_witness_spec.md)):** documented the `W3-01a` `NC (strict / NC++) = True / False` expectation under `CFS-S01` (`NC++` rejects constant auxiliary dummy ports).
  - **M1/M2-scoped Witness Coverage & SLAs ([`../tests/fable_harness/`](../tests/fable_harness/)):** `36/45` `W1–W5` rows + M2 `(F1)` slice of `W4-09` (`65 baseline M1/M2 tests + Track-1 regression & CI coverage suites` across `test_schema_compat.py`, `test_ir_and_algebra.py`, `test_w1_deriv10.py`, `test_w2_grouping.py`, `test_w3_nonaccounts.py`, `test_w4_kernel.py`, `test_w5_part7.py`, plus `test_normative_coverage.py`, `test_validate_repo.py`, `test_sla_telemetry.py`, and Track-1 regression suites; see [`../tests/fable_harness/normative_coverage.json`](../tests/fable_harness/normative_coverage.json) and [`../tests/fable_harness/sla_telemetry.py`](../tests/fable_harness/sla_telemetry.py) for `FABLE_SLA_SCALE` / `B118` telemetry; `conftest.py` flushes cross-test Z3 finalizers).
- **Milestones M3–M5 (Pending):** `kernel/{kinds_equiv,clingo_support,clingo_receipts}.py`, `mcp/{server,handles,metamorphic}.py`, M3 rows (`W1-05a`, `W1-05b`, `W1-07a`, `W1-07b`, `W1-08`, `W4-02`, `W4-03`, `W4-04`, `W4-05`), M3 `W4-09` sub-benchmarks (`(S)` cache, `(K)`, `≡_ℓ`), and all `18` `W6` rows (`W6-T01`–`W6-T12`, `W6-AttA`–`W6-AttE`, `W6-Meta`) remain pending per [`spec/00_build_proposal_overview.md`](spec/00_build_proposal_overview.md) and [`../tests/fable_harness/normative_coverage.json`](../tests/fable_harness/normative_coverage.json).
- **Baseline integrity:** [`claude_fable_semantics_first_text.md`](claude_fable_semantics_first_text.md) (the text these milestones were built against, then named `claude_fable_semantics.md`) and [`research/symbolic_languages_for_fable_harness.md`](research/symbolic_languages_for_fable_harness.md) remain unchanged.

## Rules for files here

- Front matter on every Markdown file in `semantics/` except `README.md`: at least
  `title`, and `imported` (imported material) or `created` (new work). Say
  `"LLM-assisted"`; do not record model names or versions. `make validate` checks this.
- Verification records in `semantics/research/verification/*.json` (when present) must be
  JSON arrays of objects with at least `key`, `authors`, `year`, `title`, and `status`
  (`make validate` checks this).
- Never conflate Marr levels (`[Marr:C|A|I]`) with the CFS part–whole grain index `ℓ`.
- Do not silently edit imported bodies (`claude_fable_semantics_first_text.md`,
  `claude_fable_semantics_later_text.md`, `symbolic_languages_for_fable_harness.md`). Propose CFS amendments explicitly for
  author approval (`ADR-0005`); for the Google Doc, re-export with
  `gdrive readonly export 1jP7d7n9f3r33lufkXTYuchChX1rXrqt8UCGQaDlKu9g export.md --format md`
  and run `python3 semantics/research/clean_gdoc_export.py export.md`.
- No invented citations, here as everywhere in the repository (`CLAUDE.md`).
