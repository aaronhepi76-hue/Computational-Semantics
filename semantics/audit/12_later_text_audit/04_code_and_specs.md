---
title: "Later-text audit, report 04: the code and the specs"
created: 2026-12-10
status: draft
method: "LLM-assisted. One auditor read the later text in full and set every change the harness bears on against the IR, the kernel, the specs, the witnesses and the test log of 2026-12-10. The auditor ran two existing tests singly and no new code, did not rerun the suite, did not read every kernel body, and proved or refuted none of the later text's derivations. One sceptic then tried to refute each finding rated serious; the verdicts on report 04 are in this folder. The repository owner has not reviewed this report. Nothing in it is approved, and it contains no amendment wording."
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
layer: semantics (audit of the later text; see ADR-0005)
---

# Later-text audit, report 04: the code and the specs

Nothing in this file edits the later text, the baseline, a spec, the kernel or the tests, and nothing in it is approved.

## 1. What was read and what was not

Terms. "The later text" is `semantics/claude_fable_semantics_later_text.md`; "later line N" is a line of it. "The baseline" is `semantics/claude_fable_semantics.md`; "baseline line N" is a line of it. The IR is the typed model package `src/fable_harness/ir/`; the kernel is the checking package `src/fable_harness/kernel/`. The kernel has two modes: `strengthened_v1`, which applies the unapproved candidate strengthenings CFS-S01 to CFS-S12 of spec 01, and `strict_baseline`. A witness is a named test case from spec 03 section 8 (W1-01 and so on). "The log" is the test log of 2026-12-10 (commit 1c6c3c1: 459 passed, 2 failed, both in `test_validate_repo.py`), so every other test named here passed. "The ledger" is `semantics/spec/04_decision_brief.md`. NC-F is the owner-approved kernel rule of spec 03 section 4.3 for non-circular dependence; a clamp is a component that alone already gives the target's baseline answer under it. "Problem n" is item n of audit 11 section 8.

Read in full: the later text, audit 11, the mechanical map, stock-take reports 02 and 01 (sections 1 and 2), spec 01, and most of the ledger. Read in part: specs 02 and 03. Code read: the functions and classes each finding names, at the lines it gives, and the bodies and builders of the witnesses it cites.

Run singly: `test_w1_deriv10.py::test_w4_06_xor_masker_and_collider_trap` and `test_w2_grouping.py::test_w2_04_b3_qrange_partition_lattice`; both passed.

Not read: most kernel bodies, the rest of specs 02 and 03, audits 05 to 07 beyond what the ledger and stock-take cite, and the research behind spec 01.

## 2. The later text's changes against the harness

| Later lines | The change (at most fifteen words) | Kernel in strengthened_v1 | Kernel in strict_baseline | Tests or witnesses | Relation |
|---|---|---|---|---|---|
| 111, 127 to 131 | Every organization, target included, carries a two-kind background partition | Lists on the candidate only (`ir/transport.py`) | Same | W1-04a, W4-08 | matches neither |
| 336 | Singleton (F1) joins the subnetwork background that constrains the component | Joined, chained reading | Not joined for singletons | W4-08 | matches the strengthened mode |
| 131, 334 | (F1) for any set joins subnetwork background | Chained background, projected onto the set's ports | Same for two or more parts | W4-08 `bg_cex` | matches the strengthened mode |
| 340, 350, 354 | (F2), (A), non-circularity on the assembled candidate with both backgrounds | Both lists joined | Same | W1-04a | matches the strengthened mode |
| 117 | An unsupplied relation is unstated, not the full relation | Replaced component without entry gets `FullRel` | Same | none direct | matches neither |
| 219, 356, 714 | Missing scope, setting, relation or map class leaves assessment unsettled | No path issues `unsettled`; indices defaulted | Same | none | matches neither |
| 219, 356 | Silent exclusion is a defect | Refuted, `silent_exclusions` | Same | W3-04a | matches the strengthened mode |
| 219 | Stated but unjustified exclusion is a further defect | Rationale required; nothing judges it | Same | none | not implemented |
| 142 to 146 | Masking by composite intervention against the masker alone | Interventional, with an extra proviso | Observational slice | W4-06 | matches the strengthened mode |
| 146 | Masked dependence with no comparison is unknown, not absent | Reported absent; no field for unknown | Slice reports it present | W4-06 | matches neither |
| 146 | A declared fixed boundary may serve as the masker | Absent | Absent | none | not implemented |
| 158 to 172, 760 to 768 | Kinds need bijections plus replacement and port-setting alignment | No (K) checker | None | W1-05a/b, W6-T09 pending | not implemented |
| 344 to 352 | (A) and its factorization on in-scope solutions only | Factorization over all of X_D | Same | W2-03, W2-04 | matches neither |
| 354 | Non-restatement and block witness are separate requirements | Both, through NC++ and NC-F clamps | Block witness only | W3-03a, W3-03a′, W3-03b | matches the strengthened mode |
| 356 | A relabelling-only contract fails non-circular dependence | Refuted under non-vacuity | Same | W3-04b | matches neither |
| 191 | Contract need contain only the baseline pair (1, b0) | Requires (1, b) for every b used | Warns only | W1-02a/b | matches the strict mode |
| 248, 356, 638 | Map class declared before fidelity is assessed | No field | Same | none | not implemented |
| 189, 197, 716 | Participant setting ζ in the question and among indices | No field | Same | none | not implemented |
| 386, 392 to 396 | w(C) > 0; uncovered region reported; uncovered failure not a pass | Reported by an unwired helper; w(C) = 0 not refused | Same helper | W4-08 | matches the strengthened mode |
| 449 | (I2) factorization on attainable readings; empty Z gives empty factorization | Grouping over solutions; vacuous when none | Same | `test_t1_2b_qid_identified_bool_f04_regression` | matches the strengthened mode |
| 496 | Λ ≥ 0, 0^0 = 1, step-indexed reactive targets | `TrajectoryBoundT2` | Same | W4-08 | matches the strengthened mode |
| 834 | Bounded line, explicit exclusions, no wraparound, no clamping | Builder with six excluded edits | Same | W1-01 | matches the strengthened mode |
| 834, 840 | Initial states factored; persistence twins of one kind | Initial states in assembly background; kinds unchecked | Same | W1-05a/b pending | not implemented |
| 250 to 254, 850 to 881 | Composition needs anchors, exposure, background compatibility, scope inclusion | No composition handler | None | W2-02 (negative only); W6-T12 pending | not implemented |
| 565 to 572, 800 to 804 | Substantive question construction replaces CFS-S07 | No handler or difference field | None | none | not implemented |
| 297 to 305 | (R) on a carrier contract with declared interpretation | No (R) evaluator | None | none | not implemented |

All line numbers in the first column are later lines. Spec 01's proposals reach the later text in altered form: CFS-S01 keeps an undefined restatement clause (D-04); CFS-S02 matches in wording with no code; CFS-S03 moves background onto every organization and joins all of it (D-05, D-06); CFS-S04 gains an unknown outcome and a boundary masker and loses the closure (D-03, D-12), while the kernel adds a proviso spec 01 lacks (D-08); CFS-S05 is replaced by in-scope factorization (D-01); CFS-S07 is replaced (D-13); CFS-S08 and CFS-S09 are kept in part.

## 3. Findings

### D-01: In-scope question fidelity contradicts witness W2-04 and its breadth example

- where: later lines 348 to 352 and 374.

Later text line 352: "The requirement of equality on in-scope solutions is not replaced by a stronger requirement over every physically or formally impossible valuation."

- what is wrong: W2-04 builds a target with one port u in {0,1,2} whose only in-scope solution on its contract C_base = [(1,b0)] is u = 1. Under later line 348 only in-scope valuations with one image must share an answer, so with one in-scope valuation every partition query factorizes, and both the coarse transport (0 and 2 to a, 1 to b) and the fine one keep all five partition queries. W2-04 asserts that the coarse transport keeps two and that three fail with `factorization_collapse`, because `_check_query_factorization` (`kernel/f2_a_nc_nv.py` lines 1159 to 1245) ranges over the whole domain in both modes. Later line 374, unchanged from baseline line 347, cites coarse against fine as differing in range; on the harness's only executed instance, the later text's own (A) removes the difference.
- severity: serious.
- against: The later text adopts the ledger's preferred option for A12; the full-domain test is CFS-S05, not the baseline. With an edit deleting all three components, 0, 1 and 2 are all in scope and the coarse transport collapses 0 with 2, so the breadth claim survives on a larger contract. W2-03 is unaffected: its in-scope solutions share an image and differ in answer.
- ways to repair: re-encode W2-04 on a contract whose in-scope solutions collapse; give later line 374 an example that holds under in-scope (A); leave it and say so.
- owner: no.
- relation: independent of problems 1 to 13 (problem 4 is adjacent); A12, B1 (CFS-S05).

### D-02: The kernel gives unstated relations the full relation and never says unsettled

- where: later lines 117 and 219.

Later text line 117: "A relation that has not been supplied is not thereby the full relation."

- what is wrong: `CompiledOrg.get_effective_rel_spec` (`kernel/z3_compiler.py` lines 1264 to 1283) returns `FullRel` for a replaced component with no relation entry, in both modes, and no kernel path builds an `unsettled` verdict, although the status type allows one (`ir/verdicts.py` line 363) and spec 03 line 39 requires it for missing inputs. Index defaults (`_default_indices`, `f2_a_nc_nv.py` lines 117 to 124) also decide what later line 716 calls a missing input. So where the later text says unsettled, the kernel decides. The later text itself keeps (O) and (E) two-valued (problem 8), so even a corrected kernel has no rule for which conjunct becomes unsettled.
- severity: serious.
- against: No test pins the full-relation default; the nearest, `test_noop_rel_replace_without_entries_stays_valid`, covers an empty replacement set. Spec 03 already agrees with the later text, so the defect lies in the code.
- ways to repair: add a not-stated relation marker and an unsettled path (ledger A4, A3); state how unsettled conjuncts combine in (E); leave it and say so.
- owner: yes, for how (E) combines unsettled conjuncts.
- relation: confirms problem 8; A3, A4, A10; G-03 adjacent.

### D-03: A masked role "unknown" cannot be reported; the Collider Trap shows it

- where: later lines 142 to 146.

Later text line 146: "Where the contract supplies no such comparison, the masked role is unknown rather than absent."

- what is wrong: The Collider Trap (`build_collider_trap`: inputs u and v, up = u XOR v, w = v; edits set u=1, set up=0, set w=0 and the composite; no edit sets v; one boundary) gets three readings. `strict_baseline` reports up and w downstream of u, the second a collider artefact. `strengthened_v1` finds no masker comparison and reports neither. The later text gives w not downstream and up's dependence on u unknown, since only holding v would show it. `DerivedRolesResult` (`kernel/roles.py` lines 2634 to 2643) has no place for unknown, so the kernel turns it into absent, and roles feed later checks. W4-06 passes asserting the empty list.
- severity: serious.
- against: An empty list could be read as "not established" rather than "absent". On the XOR witness the later text and the strengthened mode agree.
- ways to repair: add an unknown-role list (ledger A11); add a boundary fixing v to the witness to exercise the boundary masker; leave it and say so.
- owner: no.
- relation: independent; A11, B1 (CFS-S04); LA-8.

### D-04: Non-restatement stays undecidable; neither mode is the later text's clause

- where: later line 354, with later line 370.

Later text line 354: "A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question."

- what is wrong: The later text keeps two requirements but defines only the block witness. `strict_baseline` runs the block witness alone and certifies "p because p" and the bell beside the tide: W3-03a, W3-03a′ and W3-03b assert `certified` in strict mode, which later lines 354 and 370 contradict. `strengthened_v1` rejects them through NC-F's clamp test, which also rejects a case the block witness accepts (ledger A5). The later text gives no rule a checker could follow to choose.
- severity: serious.
- against: The baseline already had the structural sentence, and audit 05 held that it rejects both cases; the new sentence makes the bell explicit. NC-F is owner-approved and may be the intended reading.
- ways to repair: state a decidable restatement test or adopt CFS-S01 with NC-F as its reading; rename `strict_baseline` (ledger A2); leave it and say so.
- owner: yes.
- relation: independent of the thirteen problems; A2, A5, A6, CFS-S01; T-10 adjacent.

### D-05: The target's own background has no place in the IR

- where: later lines 111 and 129 to 131.

Later text line 131: "the solution set of the corresponding restricted organization, including its subnetwork background;"

- what is wrong: The later text gives every organization, the target included, a background partition, and the left side of (F1) then reads the anchors with the target's own subnetwork background. The IR carries background only on `CandidateAccountIR` (`ir/transport.py` lines 101 to 160), and the (F1) checks build the anchor side from the anchors' relations alone (`f1_portfolio.py` lines 784 to 786; `finite_eval.py` line 572). Such a target cannot be encoded, and the kernel's left side would be too large for it.
- severity: moderate.
- against: No witness gives the target a background, so no logged verdict changes; the background could be folded into each anchor at the cost of the anchors' meaning.
- ways to repair: put the partition on `OrganizationIR` and join the target's background on the anchor side; restrict the later text's clause to the model side; leave it and say so.
- owner: yes.
- relation: independent; A7, A8, CFS-S03.

### D-06: Which background joins (F1), and on which ports, is stated three ways

- where: later lines 131, 334 and 336.

Later text line 336: "the right-hand side is its own relation together with any declared subnetwork background that constrains it."

- what is wrong: Later line 131 joins all subnetwork background to every set; later line 336 joins only what "constrains" a singleton; the kernel joins the background transitively connected to the set's ports (`_intersecting_subnetwork_bg`, `f1_portfolio.py` lines 624 to 646). They differ when a disconnected background component has no solutions. Once background is joined, the right side ranges over the background's ports too, while the left ranges over the set's ports; the kernel projects, the text does not say so. Derivation 1 (later line 756) then equates this joined relation with the bare signature of (K), which is problem 1.
- severity: moderate.
- against: On a satisfiable background the readings agree on the set's ports, and the projection may be implicit at later line 332.
- ways to repair: state one join rule and the projection; restrict Derivation 1 to components no background touches; leave it and say so.
- owner: no.
- relation: confirms problem 1; C7, A7.

### D-07: Derivation 10's twin kinds rest on an unstated background placement

- where: later lines 834 and 840.

Later text line 840: "The two persistence components share the same form of law; the asymmetric initial-state assignments do not break their kind correspondence because they are not fused into those laws."

- what is wrong: The claim is unexecuted: no (K) checker exists and W1-05a/b are pending. The harness puts the initial states in assembly background (W1-04a). If they were subnetwork background, later line 336 would join each persistence component with its own initial state, cell 1 against cell 5, the singleton relations would differ, and by problem 1 the kind conclusion would no longer follow. The later text says only that the initial states are separate components.
- severity: moderate.
- against: Later line 129 names input components as assembly background, and an initial state plausibly is one.
- ways to repair: say in Derivation 10 which background the initial states are; build W1-05a/b with a control using the other placement; leave it and say so.
- owner: yes.
- relation: confirms problem 1; X1, B1 (CFS-S02, CFS-S06), B4.

### D-08: The kernel's interventional masking adds a proviso no text states

- where: later lines 142 to 146.

Later text line 146: "Masking requires a genuine port-setting intervention or a declared fixed boundary, not observational selection on a downstream collider."

- what is wrong: Before comparing the composite with the masker edit, `derive_roles` skips any masker whose values the edit on u changes (`kernel/roles.py` lines 3475 to 3476), a remnant of baseline line 140's proviso; neither spec 01 nor later line 142 has it. Hand counterexample, not run: Boolean ports u, u′, w with u′ = u and w = u XOR u′; edits set u=1, set u′=0, their composite, set w=0. The composite gives w = 1 while set u′=0 alone gives w in {0,1}, so the later text finds w downstream of u. The kernel skips u′ as masker, because setting u moves it, and reports no dependence.
- severity: moderate.
- against: The proviso guards against downstream maskers, which the later text's collider ban also targets; the counterexample is unrun.
- ways to repair: drop the proviso in a later-text mode; state whether a masker may lie downstream of u; leave it and say so.
- owner: no.
- relation: independent; A11, CFS-S04.

### D-09: Missing, silent and stated-but-unjustified exclusions are not representable apart

- where: later lines 219 and 356.

Later text line 219: "A missing scope, an undeclared setting on which the question depends, or an unstated component relation leaves the corresponding assessment unsettled."

- what is wrong: `QuestionIR.scope_exclusions` is a required list, so "no scope stated" and "no exclusions" are one value, and every `ScopeExclusion` needs a nonempty rationale, so an exclusion without a reason cannot be written. W3-04a's refutation of a silent exclusion matches later line 356. The stated-but-unjustified exclusion has no verdict in the later text (problem 9), so a new IR state would have no rule to call.
- severity: moderate.
- against: Reading the empty list as "stated: none" is a defensible encoding of later line 356 alone.
- ways to repair: allow an absent scope and an unreasoned exclusion in the IR; give the unjustified exclusion a verdict in the text; leave it and say so.
- owner: yes.
- relation: confirms problem 9; A3; T-11.

### D-10: The setting, the map class and undeclared indices have no IR fields

- where: later lines 189, 197, 248, 356 and 716.

Later text line 248: "the restriction is declared before fidelity is assessed and is not selected because it produces the desired alignment."

- what is wrong: `QuestionIR` has no ζ_p, and `DeclaredIndices` (`ir/primitives.py` lines 344 to 351) has grain, boundary, continuity and contract only; missing ones are filled with "declared_default", where later line 716 makes them missing inputs. Port maps admit any table or expression with no declared class, so later line 356's undeclared map class cannot be detected, and nothing says how a checker would know a verdict depends on one.
- severity: moderate.
- against: Later line 197 lets formal questions leave ζ null, which covers every current witness.
- ways to repair: add optional setting and map-class fields with an unsettled path; leave it and say so.
- owner: no.
- relation: independent (problem 12 adjacent); X8, A3.

### D-11: "Not counted as a pass" is not a verdict, and the helper counts it as one

- where: later lines 386 and 392 to 396.

Later text line 396: "An uncovered failure is not counted as a pass merely because no listed contrast class contains it."

- what is wrong: `evaluate_fs_standard` (`ir/verdicts.py` lines 111 to 206) reports uncovered pairs but returns `passes_fs = True` when every class passes and an uncovered pair fails, unless full coverage is required. The later text forbids counting that failure as a pass but does not say what the verdict then is. The helper also returns zero shares when w(C) = 0, against later line 386, and `check_account` never calls it (ledger B3).
- severity: moderate.
- against: Read as a reporting rule, the sentence is met by listing uncovered pairs.
- ways to repair: state whether an uncovered failure fails the standard or leaves it unsettled; report failing uncovered pairs and refuse w(C) = 0; leave it and say so.
- owner: yes.
- relation: independent; B3, CFS-S08.

### D-12: The strengthened mode's boundary-baseline closure is not in the later text

- where: later lines 139, 146 and 191.

Later text line 146: "A boundary condition that fixes the masker may play the role of \(a_m\) when the contract admits both comparisons and the boundary itself is not chosen after seeing the answer."

- what is wrong: Later line 139 compares against the unedited organization at boundary b, and later line 146 allows comparisons across boundaries, but later line 191 guarantees only (1, b0) in the contract. `strengthened_v1` raises `BoundaryBaselineClosureError` unless (1, b) is in the contract for every b used (`algebra_checks.py` lines 364 to 393); the later text neither adopts nor rejects this, so on this point it matches `strict_baseline`.
- severity: moderate.
- against: The comparison needs (1, b) to be well defined, not admitted; the later text may intend exactly that.
- ways to repair: state whether the compared baseline pair must be in the contract; drop the closure in a later-text mode; leave it and say so.
- owner: yes.
- relation: independent; CFS-S04; register entry A-11 of audit 11 section 4.

### D-13: Substantive question construction has nothing a harness could check

- where: later lines 565 to 572 and 800 to 804.

Later text line 565: "**Substantive question construction.** When the content is a contract or query, a new syntactic object is not enough."

- what is wrong: The construction-witness tool has a schema and no handler (`ir/mcp_schemas.py` lines 166 to 184), and `ConstructionWitness` (`ir/primitives.py` lines 268 to 284) has no field for the closest prior contract, the local difference or the edit that removes it. The first two clauses could be checked with existing machinery on two contracts; the last two rest on undefined terms (problem 12). No witness or control exists, as ledger X4 asked.
- severity: moderate.
- against: CFS-S07 was never built either, so nothing executable is lost.
- ways to repair: build a padding witness and a control for the first two clauses; define the last two first; leave it and say so.
- owner: no.
- relation: confirms problem 12; X4, CFS-S07.

### D-14: Derivation 11's new conditions have no executable test

- where: later lines 850 to 862.

Later text line 862: "Then \(t'\circ t\) is faithful on \(C\). Organizations with their contracts, and faithful transports satisfying these conditions between them, form a category with identity transports."

- what is wrong: The composition tool has no handler; W2-02 shows only that singletons and the whole are not enough, and W6-T12 is pending. The notation and exposure completeness are undefined (problem 10) and closure is unshown (problem 11), so no test of the category claim can yet be written.
- severity: minor.
- against: W2-02 supports the claim's motivating counterexample.
- ways to repair: build W6-T12 with and without each condition; leave it and say so.
- owner: no.
- relation: confirms problems 10 and 11; X2, CFS-S03.

### D-15: Relabelling-only contracts fail a different conjunct in code and text

- where: later line 356.

Later text line 356: "**Non-vacuity.** \(\operatorname{Sol}_D(1,b_0)\neq\varnothing\)."

- what is wrong: The rest of later line 356, unchanged from the baseline, says a relabelling-only contract fails non-circular dependence; the kernel refutes it under non-vacuity with defect `relabelling_only` (`f2_a_nc_nv.py` lines 4001 to 4047; W3-04b). The account verdict is the same; the reported conjunct differs.
- severity: minor.
- against: The sentence sits in the non-vacuity paragraph, which invites the kernel's reading.
- ways to repair: report the defect under non-circularity; leave it and say so.
- owner: no.
- relation: independent; CD-12 of stock-take 02.

## 4. Executable evidence for and against the changes

With executable support (a passing test exercises the changed behaviour in at least one mode): every row of section 2 marked as matching a mode, with the tests named there; the grouping counterexample behind Derivation 11 (W2-01, W2-02); and W2-03, which holds under both readings of (A).

With no executable support: every row of section 2 marked as not implemented or as matching neither, except those named below, and every new clause of Parts IX to XIII.

With evidence against (a passing test whose expected result the later text contradicts): W2-04 (D-01); both halves of W4-06's Collider Trap assertions (D-03); the strict-mode halves of W3-03a, W3-03a′ and W3-03b (D-04).

## 5. What would have to change in the harness

A third mode is needed. Neither existing mode matches the later text on unsettled verdicts, in-scope (A), the unknown role or target background, and changing `strengthened_v1` in place would break its tie to spec 01 and to the ledger's B1 decisions.

| File | What | Size |
|---|---|---|
| `ir/base.py` | Third mode value | small |
| `ir/organization.py` | Background partition on the organization; not-stated relation marker | medium |
| `ir/question.py`, `ir/primitives.py` | Optional ζ_p; absent scope; unreasoned exclusion; ζ in indices; construction difference fields | small |
| `ir/transport.py` | Declared map class | small |
| `ir/verdicts.py` | Itemised unsettled reasons; failing uncovered pairs; refuse w(C) = 0 | small |
| `kernel/z3_compiler.py` | Not-stated relations yield unsettled, not `FullRel` | medium |
| `kernel/roles.py` | Unknown role list; boundary masker; no proviso in the new mode | medium |
| `kernel/f1_portfolio.py`, `kernel/finite_eval.py` | Target-side background; one join rule | medium |
| `kernel/f2_a_nc_nv.py` | In-scope factorization; unsettled paths; no index defaults; relabelling under non-circularity | large |
| `kernel/algebra_checks.py` | Closure rule per mode | small |
| new kernel modules | (K) checker; composition handler; construction check | large |
| `tests/fable_harness/` and manifest | New-mode runs; W2-04 and W4-06 re-encoded; W1-05a/b, W6-T09, W6-T12; new witnesses | large |
| specs 01 to 03 and ledger | Mark carried proposals; new fields and mode; re-key lines; restate A3, A4, A7, A11, A12, B3 | large |

## 6. Line citations and re-keying

Search: the pattern `[Ll]ines? `?[0-9]{2,3}` over `*.md`, `*.py` and `*.json` files. Counts are upper bounds, since the pattern also catches code and spec line references.

- Specs: 271 matches in 4 files: spec 01 131, the ledger 137, spec 00 two, spec 03 one, spec 02 none.
- Audits: 1,568 matches in 22 files, 900 of them in the stock-take; audits 10 and 11 also carry 394 short tokens such as B140.
- Kernel and tests: none. They cite through CFS-S ids (keyed to baseline lines in spec 01), witness ids (keyed to spec 03 section 8) and the 63 manifest rows.

Expanding spec 01's ranges gives 456 baseline line references: 213 land on lines that recur word for word in the later text, 117 on rewritten lines and 126 on blank lines. The 213 can be re-keyed by script from the mechanical map, line by line, since offsets vary within runs; the 117 need a reader, and quotations of rewritten lines cannot be re-keyed. The ledger's 304 expanded references split 142, 49 and 113 in the same way. Audits are dated records and are better left keyed to the baseline; specs 01 to 03 and the ledger would need re-keying before a later-text mode is specified.

## 7. What the later text gets right according to the code

- The disjoint background split (later lines 129 to 131) is what the IR enforces, and it lets W1-04a certify.
- Singleton (F1) with subnetwork background (later line 336) is what W4-08's `bg_cex` pair needs.
- Interventional masking removes W4-06's slice false positive and keeps the XOR result.
- Refusing silent exclusions is what W3-04a checks.
- The bounded line (later line 834) is W1-01's construction, with the same trajectories.
- (I2) on attainable readings, the (T2) conventions and the uncovered share match existing code.
- Rejecting the bell agrees with the strengthened mode on W3-03b.

Later text line 834: "Transitions that would leave the bounded line are outside the contract and are listed as explicit exclusions rather than silently mapped to another cell."

## 8. What this audit did not check

No new code was run. Each run below would settle an open point using existing builders.

1. D-01: `compute_qrange` on the W2-04 builder with contract [(1,b0), (del_all,b0)], del_all deleting all three target components and all three coarse-model components, with factorization restricted to in-scope solutions; expected: coarse keeps two queries, fine all five.
2. D-03: `derive_roles` on `build_collider_trap()` with a second boundary b1 fixing v = 0 and the contract extended by (1,b1) and (set u=1, b1); expected under the later text: up downstream of u, w not.
3. D-08: `derive_roles` in strengthened mode on Boolean u, u′ = u, w = u XOR u′ with edits set u=1, set u′=0, their composite, set w=0; the later text predicts w downstream of u.
4. D-07: a (K) check of W1-04a's persistence components with the initial states moved to subnetwork background.
5. D-02: `check_account` on W3-01b's builder with one relation entry of a replacing edit removed.
6. D-11: `evaluate_fs_standard` with a failing uncovered pair, and with all weights zero.

Also unchecked: the later text's derivations and category claim; Parts IX to XIII beyond noting that no code exists; whether the chained and full background joins ever differ on a suite witness.

## 9. Questions only the owner can answer

1. When a contract offers no masker comparison, should the harness report the role as unknown and let dependent checks return unsettled?
2. Does the target organization's own subnetwork background enter the anchor side of (F1)?
3. In Derivation 10, are the initial-state components assembly background?
4. What verdict does a stated but unjustified exclusion receive?
5. Should an uncovered failure fail a graded standard or leave it unsettled?
6. Should the later text be checked by a third kernel mode, leaving the two existing modes as they are?
