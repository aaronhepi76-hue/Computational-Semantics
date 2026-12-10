---
title: "Revision stock-take 02: the harness code, its tests, witnesses and audits"
created: 2026-12-10
status: draft
method: "LLM-assisted. One reader, not independently checked. Read the IR package in full, the kernel's module docstrings, public signatures and targeted parts, the test names and witness-builder docstrings, the spec 03 witness tables, the CHANGELOG, the two kernel plans, audits 05 (summary, verdicts and the findings cited), 06 (kernel check) and 07, the fitness assessment and the two logs; the kernel bodies, most test bodies and most of audit 05's individual findings were left unread."
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - semantics/claude_fable_semantics.md
  - src/fable_harness/ir/
  - src/fable_harness/kernel/
  - tests/fable_harness/
  - tests/fable_harness/normative_coverage.json
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - semantics/spec/04_decision_brief.md
  - CHANGELOG.md
  - docs/superpowers/plans/2026-12-08-kernel-fixes.md
  - docs/superpowers/plans/2026-12-08-kernel-fixes-followup.md
  - semantics/audit/05_owner_additions_audit.md
  - semantics/audit/06_reader_guide_comparison_and_kernel_check.md
  - semantics/audit/07_kernel_followup_fidelity_and_clamp.md
  - .superpowers/audit/2026-12-09-interface-research/03_fitness_of_built_tool.md
  - .superpowers/audit/2026-12-10-revision/test_log.txt
  - .superpowers/audit/2026-12-10-revision/validate_log.txt
layer: semantics (audit; revision stock-take; see ADR-0005)
---

# Revision stock-take 02: the harness code, its tests, witnesses and audits

Nothing in this file edits the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read, and what was not

Terms used below. The **baseline** is `semantics/claude_fable_semantics.md`; line N means a line of that file. The **IR** is the typed model package `src/fable_harness/ir/`. The **kernel** is the checker package `src/fable_harness/kernel/`. A **witness** is a named test case from the tables of spec 03 section 8 (ids W1-01 to W6-Meta). The **manifest** is `tests/fable_harness/normative_coverage.json`, which records for each witness whether a test implements it. The two **modes** are `strengthened_v1`, which applies the candidate strengthenings of spec 01, and `strict_baseline`, which is meant to follow the baseline without them. **NC-F** is the owner-approved rule (2026-12-08) in spec 03 line 232 that the kernel uses to decide non-circular dependence factor by factor; a **clamp** is a component that, under NC-F, already gives the target's baseline answer on its own. **Ledger** means the decision brief `semantics/spec/04_decision_brief.md`.

Read: the baseline in full (three parts); every IR file (about 3,500 lines; `sorts.py`, `expr_dag.py`, `builders.py` and `schema_adapters.py` only by their docstrings and class lists); the kernel's module docstrings, public signatures, and the bodies of `check_boundary_baseline_closure`, the heads of `check_account`, `eval_noncircular`, `check_query_fidelity` and `infer_respect`, plus targeted greps; every `def test_` name and the witness-builder docstrings, with a few test bodies (W1-01, W1-03, W2-02, the provenance unit test, the metamorphic test); the spec 03 witness tables (section 8); the CHANGELOG entries of 2026-12-06 and 2026-12-08; both kernel plans (header, the sections Not in this plan and After this plan, and the follow-up's findings table, since it has no such sections); audit 05's status, counts, lane verdicts, L7-01, L4-01 to L4-08; audit 06 sections 1, 3 to 6; audit 07 in full; the fitness assessment's verdict, ranked findings and questions 1 and 4 to 9; both logs.

Not read: the kernel bodies beyond the parts named (about 14,000 lines); spec 03 sections 2 to 7 beyond the NC-F lines; audit 05's minor and info findings except those cited; the repro scripts of audits 05 to 07. Both logs were present. I did not run the suite or any code.

## 2. What it shows

**CD-1. The suite is green on the kernel and red on two validator tests.** The log ends with 2 failed, 459 passed, both failures in `tests/fable_harness/test_validate_repo.py`, which expect one validator warning and receive twelve framing-term warnings; 39 of 39 timing checks passed (test_log.txt, summary and telemetry block). The validator log shows 0 errors, 12 warnings, exit 0. The log records HEAD 1c6c3c1 and the baseline hash 5a5bb987...74a3, which matches the file now and audit 05 (L3 strengths). Strength: one run, made before I started; the CHANGELOG (2026-12-08, follow-up) reports the same two failures and attributes them to unmerged draft pull request #1.

**CD-2. Fewer than three fifths of the normative witnesses exist.** The manifest has 63 rows: 36 present, 27 pending. Pending are W1-05a/b (twin kinds), W1-07a/b ((G), (P), (EK) with and without Θ), W1-08 (repertoire and relay), W4-02 to W4-05 (Part VI supports and Part IX receipts) and all of W6 (the twelve Part XV theorem checks, Attacks A to E, the metamorphic gate). Source: the manifest; audit 05 L8 confirms the counts.

**CD-3. The kernel implements Parts II, III, V and VII and little else.** The kernel modules cover solution sets (`z3_compiler.py`), edit algebra checks (`algebra_checks.py`), roles and question kind (`roles.py`), (F1) (`f1_portfolio.py`, `finite_eval.py`), and (F2), (A), non-circularity, non-vacuity and Account (`f2_a_nc_nv.py`). Four of the twelve tool schemas (`check_support`, `compose_transports`, `record_construction_witness`, `submit_criticism`; `ir/mcp_schemas.py` lines 139 to 201) have no handler anywhere in `src/` (grep; audit 06 K3; ledger C9). The package docstring names a Clingo engine, but the only Clingo trace is a timeout field (`f1_portfolio.py` line 61). No code computes kinds under (K): no kind-correspondence search exists (fitness assessment, question 6).

**CD-4. On finite instances, the code confirms many of the baseline's worked constructions.** Each passes in the log and was spot-checked by hand against the baseline by audit 05 (L4 strengths):

- Derivation 10 occupancies and surprise (lines 759, 763): W1-01; no occupancy-only predictor survives the extended history (line 765): W1-03b, Z3 unsat;
- the swap rival is not an account on sensory changes, displacement separates it, a recoding passes (line 769): W1-06a to W1-06d;
- the grouping counterexample (line 355): W2-01;
- composition of transports checked only on singletons and the whole fails, and a faithful composite need not be an account (line 785): W2-02, W2-03;
- breadth as query range (line 347): W2-04;
- the classic non-accounts (lines 339 to 345): W3 suite;
- parallel against priority wiring (line 755): W4-01;
- the two balances (line 423): W5-01;
- eliminative explanation by zeroed couplings, with deletion failing (line 433): W5-03;
- the odd skew-symmetric account (line 439): W5-04;
- constitutive rule signature (line 443): W5-05;
- shadow direction (line 417): W5-06.

Strength: these are single finite instances. Audit 05 found that the W1-03a surprise assertion and the W5-02 unreachability check cannot fail as written (L8-05), and W4-01 was strengthened only after L8-04 (CHANGELOG 2026-12-08). W5-04 checks order 3 only.

**CD-5. The existential clause of non-circular dependence, read alone, accepts what line 343 rejects.** In `strict_baseline`, which evaluates the boundary-copy test and the block-removal clause only (spec 03 line 245), the p-because-p account with a law deletion and the bell-beside-the-tide account are certified; W3-03a, W3-03a' and W3-03b assert this, and audit 05 reproduced it (L4-01). Line 343 says both fail:

Baseline line 343: "packaging a genuine dependence that answers a different question beside it does not repair this (the bell does not explain the tide)."

The rejection must come from the structural sentence:

Baseline line 325: "The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component"

Strength and dispute: audit 05 L4-01 (confirmed by its verifier) holds that this sentence already excludes both cases, so the fault is in calling `strict_baseline` the literal reading. Audit 07 section 3 holds that the strengthening exists because the existential clause alone accepts them. Both agree that the structural sentence is not stated as a condition a checker can evaluate; the kernel needed NC-F to make it decidable.

**CD-6. NC-F rejects some cases that line 325 accepts.** When the target's baseline answer is the whole codomain of the queried ports, every Γ component that leaves those ports free counts as a clamp, including components that do not touch a queried port, so an answer-moving edit counts as touching only clamps (audit 07 section 3, cases 2d, V2, V5; kernel equal to an independent enumeration in 44 cases). Audit 07 classifies this as a spec defect: high confidence in the mechanism, medium that the strictness exceeds its purpose. Exempting whole-codomain answers outright would admit a whole-codomain restater (supplementary check j1, written by the judging pass and not checked by a second agent). A second case, 3B-1, is rejected because an answer-defining rule was declared background; audit 07 leaves undetermined whether the baseline means to reject it. The baseline does not define what it is for a component to restate the answer (line 343) that settles either case.

**CD-7. Component fidelity on sets of two or more parts has two readings, and the code takes one.** Line 299 holds declared background fixed in the whole candidate, while line 307 fixes singletons:

Baseline line 299: "with any declared background held fixed"

For two or more components the baseline does not say whether background enters (F1). Spec 03 lines 149 and 150 join background for pairs in both modes, and for singletons in `strengthened_v1`. Mirror encodings then fail (F1) where a background part's twin in the target lies outside the anchors (audit 07 section 2: all nine failures explained; high confidence in the mechanism, medium that there is no spec defect, since that rests on this reading).

**CD-8. The kernel never returns `unsettled`; a missing scope gives `refuted`.** No kernel path builds an `unsettled` verdict (audit 06 K1, lines 206 to 209 of that audit); an admitted edit left out of C without a stated exclusion yields `refuted` with defect `silent_exclusions`; a flag (`require_scope_exclusions=False`) certifies without the input; missing indices are filled with `declared_default` (audit 05 L4-15). The baseline pulls both ways: lines 327 and 345 support refutation of a silent exclusion, while

Baseline line 650: "where the input is missing, the verdict is unsettled and the semantics says so rather than choosing the input from the verdict wanted."

Strength: audit 06 tested one declared input only, the contract's scope.

**CD-9. Not stated and unconstrained are one value in the IR.** `FullRel` serves deletion and exogenous inputs (`ir/organization.py` lines 44 to 47). A replaced component with no relation entry silently receives the full relation, and a deleted component with an explicit entry uses that entry instead (fitness assessment, question 5, items 1 and 2; audit 05 L6-02). The baseline licenses the full relation for deletion only:

Baseline line 127: "A deleted component imposes the full relation on its ports."

On the six probe encodings, non-circularity failed because of unstated parts written as `full_rel`, not because of the questions (audit 06 K2, core confirmed by three experiments that could have refuted it).

**CD-10. The question format is narrower than line 180, and the question kind is trusted.** `QueryAST` is a closed union of five kinds (`ir/question.py` line 82), whereas

Baseline line 180: "is a specified set-theoretic operation on \(D\), its solutions and its component structure, with codomain \(Y_p\)"

Audit 06 K3 confirms the narrowing. `infer_respect` reads edit tags, which the algebra checks verify against solutions (cylinder and reporting checks, `ir/errors.py`), so the kind is derived as line 190 asks; but `check_query_fidelity` trusts the caller's `inferred_respect` unless `enforce_respect=True`, and the default is `False` (`f2_a_nc_nv.py` lines 1795, 1858). A misposed question declared a production question then passes (A) (fitness assessment, question 5, item 8: one reader's run, not in audit 05). Separately, (A) is checked over all of the target's value space rather than the stated scope (audit 05 L4-04, confirmed; over-rejection, not false certification), against line 232, which defines the port map on the stated scope only.

**CD-11. Provenance is evaluated from caller-supplied flags, and two rules depart from Part IV.** `evaluate_provenance` (`ir/primitives.py` lines 453 to 539) reads the clauses in the order of line 238 and returns `unsettled` without Θ, matching line 279. But it decides selection, directedness, critic availability, ownership and nontrivial binding from booleans in the record; it checks no history. Induced transports are always undirected (lines 500 to 511), although lines 244 and 260 to 261 let them be directed (ledger C6). A construction witness outside the boundary yields `unsettled` (test line 1094), so ownership, a Part X condition (line 530), is applied inside the Part IV clause (line 242), which does not mention it. Constructed provenance is always marked directed. The function is tested once (`test_part_iv_provenance_order_and_reason_use_record`) and no kernel function calls it.

**CD-12. Several kernel rules are not in the baseline.** Besides NC-F (CD-5, CD-6) and background joining (CD-7):

- boundary-baseline closure: every pair (a,b) in C requires (1,b) in C, an error in `strengthened_v1` (`algebra_checks.py` lines 365 to 393), whereas line 180 requires only the baseline pair (1,b0);
- pullback factorization for (A) (CFS-S05; CD-10);
- interventional role masking that needs an edit in C setting the masking port (CFS-S04); it misses a real dependence on its own collider witness (audit 05 L4-03, confirmed), where line 140 asks only that the compared edits leave the masking port's values unchanged;
- relabelling-only contracts refuted under non-vacuity with caller-declared relabelling edits (`f2_a_nc_nv.py` lines 4001 to 4047), where line 327 says such a contract fails non-circular dependence;
- graded standards with an optional full-coverage requirement and uncovered-measure report (`ir/verdicts.py` lines 111 to 206; CFS-S08), not in (FS);
- Derivation 10 on a bounded line with six out-of-bounds edits excluded by stated scope (W1-01; CFS-S06).

The port-setting cylinder check and the reporting-edit invariance check (`ir/errors.py`) read lines 119, 133 and 142 faithfully and are not additions.

**CD-13. Derivation 10 needed readings the baseline does not supply.** The baseline does not say what happens at cells 0 and 5; the witness builders offer bounded, clamped and modulo-6 variants (`witness_builders.py` lines 669 to 681). The claim at line 769 that the two persistence components are of one kind is not executed: W1-05a is pending, and W1-05b (pending) holds per spec 03 that it fails unless initial positions are factored out of the continuity components. The W1-02 role values hold only for the builder's 22-pair contract, not the spec's stated 4- and 5-pair contracts (audit 05 L4-05; ledger B4).

**CD-14. Parts IX to XIII have records but no evaluation.** Reason use is the conjunction of four caller booleans (`ReasonUseRecord.is_valid_reason_use`, `ir/criticism.py` lines 35 to 42). (K1) bearing is exercised only by building the account of the defect and calling `check_account` (W1-03c), which follows line 485. (K2), (K3) and receipts are schemas. Deploy, Build, (New), (G), (P) and (EK) have records of booleans (`DeploymentRecord`, `ConstructionWitness`, `ObligationOutcomeEntry`) and no evaluator. (CT1) appears as two booleans; nothing implements (CT2) to (CT4), (CA), (RC) or (U1) to (U3). The verdict envelope's `given` list always holds one generic entry (fitness assessment, finding 4), so declared inputs (line 650) are not itemized.

**CD-15. The code separates proposer and checker, but records authorship without using it.** The tool schedule puts `propose_account` and `check_account` in separate phases (`ir/mcp_schemas.py` lines 219 to 246). `CandidateAccountIR.author_boundary_tag` (inside or outside β) and `QuestionIR.contract_provenance` are required fields, but no kernel function reads either (grep). The status `conditional_certified`, which spec 03 W1-07a expects for verdicts given Θ, is typed but never issued. Audits 06 and 07 show that the encoder's choices (background lists, unstated parts) decide verdicts on the same reading: a stated reading certifies in both modes once background is placed in the assembly list or Γ (audit 07 section 4).

**CD-16. Role derivation is decidable and checked on finite cases.** `derive_roles` matched a brute-force oracle of Part II on about 3,200 random organizations, and `infer_respect` on 4,852 queries (audit 05 L6 strengths). `DerivedRolesResult` cannot distinguish a dependence no admissible edit can test from one tested and found absent (kernel-fixes plan, section Not in this plan; ledger A11).

## 3. What it does not show

- **Theorems are not proved by any code.** The finite monotone and block theorems, (I2), (I3), (O1), (T2), (CT2), (FC) and Derivations 1 to 3 and 11 are universal claims; the W6 checks that would test bounded instances and hypothesis drops are all pending (CD-2). Even when run, spec 03 bounds them (for example n up to 4); they could refute, not establish. `TrajectoryBoundT2.compute_bound` evaluates the (T2) formula; it does not test the bound.
- **No verdict on the constitutive conjecture or the Attacks.** Line 39 and Part XV concern every explanatory achievement; a bounded enumerator can at most find a counterexample. The baseline says as much of capabilities:

Baseline line 637: "a finite performance record does not establish it."

- **No executable counterpart** exists for Part I, (K) kinds, representation (R), accuracy and malfunction, Part VI, the criticism and reason-use machinery beyond (K1), Part X (construction, newness, origin, ownership), Part XI, Part XII beyond two booleans, Part XIII, and Derivations 5 and 6 (CD-3, CD-14). Derivation 4 is touched only by a tautological assertion (CD-4).
- **What a pass means.** A certified verdict says that a supplied finite encoding meets the kernel's rules on supplied pairs, in the kernel's mode. Several of those rules differ from the baseline (CD-12), and encodings decide verdicts (CD-15). A pass is evidence about the baseline only where the rule and the encoding are the baseline's; this is clearest in the W2 and W5 constructions and least clear wherever NC-F, background joining or pullback factorization decides.
- **Second-hand and single-reader items.** Audit 05 findings were verifier-checked; audits 06 and 07 used separate executors and judges but are unreviewed by the owner. The fitness assessment is one reader's working document; its finding on `enforce_respect` is not reproduced elsewhere. The spec 03 tables cite scratch scripts outside the repository (audit 05 L3-02).
- **Contested.** Whether `strict_baseline` reading of line 325 is the baseline (CD-5); whether NC-F's strictness at whole-codomain answers serves any purpose (CD-6, medium confidence); R1 against R2 (CD-7); refuted against unsettled (CD-8).

## 4. Bearing on the baseline

Coverage by Part (code / test / witness). Record means a data model with no evaluator.

| Part | Code | Test | Witness |
|---|---|---|---|
| 0, I | none | none | W4-01 touches line 45 |
| II (O), roles, (K) | yes; (K) none | yes | W1-02, W4-06, W5-06; (K) W1-05 pending |
| III (Q), respect, scope | yes, five kinds | yes | W5-06, W3-02, W3-04 |
| IV transports, provenance, (R) | maps, flags; (R) none | unit only | W1-03 (surprise) |
| V (F1), (F2), (A), (E), (FS); (FC) | yes; (FC) none | yes | W2, W3, W4-07, W4-08; W6-T08 pending |
| VI (S), (B), (D) | schema only | none | W4-02 to W4-04 pending |
| VII (I1)-(I4), (O1), eliminative, skew, rules | via Z3 and check_account | yes | W5-01 to W5-05 |
| VIII (T1), (T2), recoding | (T2) arithmetic; recoding test | yes | W1-06d; W6-T06 pending |
| IX (K1), reason use, (K2), (K3) | (K1) via (E); others record | unit | W1-03c; W4-05 pending |
| X, XI, XII, XIII | records | unit | W1-07, W1-08, W6-T07 pending |
| XIV, XV | indices, envelope; none | none | W6 pending |
| XVI | D8, D9, D10, D11 (negative) | yes | W1, W2, W4-01; D1-D3, D5, D11 (positive) pending |

| Finding | Baseline location | Relation | Kind of change it points to |
|---|---|---|---|
| CD-4 | lines 355, 417, 423, 433, 439, 443, 755, 759 to 769, 785 | supports the text as written | none |
| CD-5 | line 325 (E); line 343 | the text uses a term it does not define | clarify wording |
| CD-6 | line 343; line 664 | the text uses a term it does not define | define a term |
| CD-7 | lines 299, 307 (F1) | the text is silent | the owner's intent decides |
| CD-8 | lines 327, 345 against 650 | the text says something different | the owner's intent decides |
| CD-9 | line 127 (O); lines 113, 650 | the text is silent | add a new notion |
| CD-10 | line 180 (Q); line 190; line 232 | supports the text as written | none |
| CD-11 | lines 238, 242, 244, 260 to 261 | the text says something different | clarify wording |
| CD-12 | lines 140, 180, 327; (FS) line 362 | no bearing | none |
| CD-13 | lines 759, 769 (Derivation 10) | the text is silent | add a condition |
| CD-14 | Parts IX to XIII; line 650 | no bearing | none |
| CD-15 | lines 502, 530, 593 | the text is silent | the owner's intent decides |
| CD-16 | lines 133 to 142 | supports the text as written | none |
| CD-2, CD-3 | Part XV; line 679 | no bearing | none |

On CD-10 and CD-12: the code's departures are the code's; where the baseline is clear (line 180, line 140, line 327) the finding bears on the code and specs, not on the text. On CD-11, lines 242 and 530 sit in different Parts, and the code's merging shows a reader can take the construction witness of line 242 to include ownership.

The findings meet at non-circular dependence (line 325 with 343 and 664): CD-5, CD-6, CD-9 and CD-15 all turn on what it means for a component to restate the answer and on how an unstated part is written. They meet a second time at the declared background of line 299 and the declared inputs of line 650 (CD-7, CD-8, CD-9), where the baseline names a category but not how an absent or partial declaration behaves.

## 5. Bearing on open ledger items

- CD-5: A2, B1 (CFS-S01).
- CD-6: A5, A6, A8.
- CD-7: A7, A8, X2.
- CD-8: A3, A1 (the mode default), and B6 indirectly through line 650.
- CD-9: A4, A10.
- CD-10: A9, A12; C9 for the absent Part VI handler.
- CD-11: C6; B7 and X12 touch provenance records.
- CD-12: A11 (masking), A12, A13 (ledger), B3 (full coverage), B1 (CFS-S04, S05, S06, S08).
- CD-13: B4; B1 (CFS-S06).
- CD-14: X11 (Lic and ProducesVia are not represented beyond names); C9.
- CD-15: X7 (who wrote an evaluator), X8 (admitted translation maps).
- CD-2: C10 (W6-T01 expected value), B5 (the metamorphic gate).
- CD-1, CD-3, CD-4, CD-16: no ledger item beyond those named.

## 6. Questions only the owner can answer

1. Does the structural sentence of line 325 already carry the rejection of p because p and the bell beside the tide, so that a revision only states it checkably, or is the existential clause meant to be the whole condition?
2. When the target's baseline answer is the whole codomain, may a component that never touches the queried port count as restating it?
3. For two or more active components, does the background held fixed in line 299 enter component fidelity (F1)?
4. Where line 650's missing input meets lines 327 and 345's silent exclusion, which governs?
5. Is ownership (line 530) a condition of constructed provenance (line 242), or only of Build?
