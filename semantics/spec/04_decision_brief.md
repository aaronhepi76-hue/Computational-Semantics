---
title: "Spec 04: Decision brief for the owner (open decisions on the baseline, the candidate strengthenings, the kernel and the notation)"
created: 2026-12-10
status: reviewed
method: >-
  LLM-assisted. The items were gathered from the kernel-fixes plan ("Not in this plan" and
  "After this plan", item 3), CHANGELOG.md ("Not fixed" and "Known limitations"), spec 00
  section 5, spec 01 (CFS-S01 to CFS-S12), audits 05, 06 and 07, the follow-up plan and the
  notation-probe report. Each item was checked against the working tree on 2026-12-10 (code
  under src/fable_harness/, the specs and the changelog) to confirm that it is still open.
  Items that are the same decision seen from two documents were merged. An independent
  LLM-assisted check then verified the facts on 2026-12-10 (quotations, line numbers, what the
  code does, and whether each item is still open), corrected line numbers and claims that did
  not hold, added decisions the first draft missed (A17, B12, C10) and marked recommendations
  that rest on inference. The repository owner has not reviewed this brief. Every option and
  recommendation here is a proposal. Nothing in this brief is approved, and nothing in it
  records a decision by the owner.
baseline: "semantics/claude_fable_semantics.md (not edited)"
sources:
  - CLAUDE.md
  - CHANGELOG.md
  - docs/decisions/ADR-0005-semantics-and-harness-mission.md
  - docs/superpowers/plans/2026-12-08-kernel-fixes.md
  - docs/superpowers/plans/2026-12-08-kernel-fixes-followup.md
  - docs/superpowers/spikes/2026-12-09-notation-probe/report.md
  - semantics/claude_fable_semantics.md
  - semantics/spec/00_build_proposal_overview.md
  - semantics/spec/01_cfs_strengthening_proposals.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - semantics/audit/05_owner_additions_audit.md
  - semantics/audit/06_reader_guide_comparison_and_kernel_check.md
  - semantics/audit/07_kernel_followup_fidelity_and_clamp.md
  - semantics/audit/08_imported_packages_verification.md
  - review/11_neurosymbolic.md
  - bibliography/verification/11_neurosymbolic_planning_p1.json
  - src/fable_harness/
layer: semantics (decision brief; see ADR-0005)
---

# Spec 04: Decision brief for the owner

Nothing in this file edits the baseline, a spec, the IR, the kernel or the tests. It proposes
no code and no patch. Marr levels are not at issue anywhere in this brief, and nothing here
concerns the grain index ℓ of the baseline.

Terms used throughout. "Baseline" is `semantics/claude_fable_semantics.md`; "line N" without a
file name is a line of it. "Spec 00" to "spec 03" are the files of that number in
`semantics/spec/`. "The kernel" is the checking code in `src/fable_harness/kernel/`; "the IR"
is the model format in `src/fable_harness/ir/`. An account (the baseline's explanatory
candidate) is a model E of a target D, a translation between them, and a set Γ of the model's
parts said to do the work. The kernel checks five conditions on it: component fidelity (F1:
each part of Γ, and each set of such parts, behaves like the target parts it is anchored to),
whole-model fidelity (F2), question fidelity (A: the model gives the target's answer),
non-circularity (the answer is not built into the account) and non-vacuity (the contract is
not silently narrowed). The contract is the set of admitted changes, as edit–boundary pairs,
that a claim ranges over. "Background" is the parts outside Γ that are held fixed; the IR has
two kinds, subnetwork background (joined into the check of each part it touches) and assembly
background (held fixed only for the whole model). A witness is a fixed test case that spec 03
lists with its expected result. "The probe" is the notation probe of 2026-12-09, which encoded
six readings of LLM responses (P1 to P6) in the IR and checked them. The kernel runs in one of
two modes: `strengthened_v1` applies the candidate strengthenings CFS-S01 to CFS-S12 of
spec 01, and `strict_baseline` is meant to apply the baseline as written. Ids such as L4-10 are
findings of audit 05; K1 to K3 and CP-L1 to CP-L6 come from audit 06; the readings R1 and R2
come from audit 07 (not the same as finding R-1 of the follow-up plan).

## 1. How to use this brief

Read the summary table first. Group A must be settled before the design document for the
tool's notation can be written: each answer changes what a line of the notation must say or
what answers the kernel can give back. Group B concerns the baseline, the candidate
strengthenings and other choices that change neither, and can wait. Group C lists corrections
that go ahead unless you object. Section 6 lists items found closed or overtaken, with the
evidence. The probe report's section 7 raises further interface questions (several readings
of one question, statements about fair tests, open items against parameters); they belong to
the design conversation, except the two that A4 and A9 cover.

## 2. Summary table

| Id | Question (at most fifteen words) | Group | Recommendation (at most eight words) |
|---|---|---|---|
| A1 | Must every kernel call name its mode, and what if modes disagree? | A | Require the mode; refuse a mismatch |
| A2 | Is `strict_baseline` the baseline, or only its block-removal clause? | A | Rename it; keep a literal mode separately |
| A3 | Does a missing declared input give "unsettled" or "refuted"? | A | Unsettled for missing; refuted for silent exclusion |
| A4 | Can a model say "behaviour not stated" apart from "unconstrained"? | A | Yes: add a distinct not-stated marker |
| A5 | May parts that never touch the queried port count as restating it? | A | Test a touch-based narrowing; keep j1 rejected |
| A6 | Is "restating" judged against the target's answer or the model's own? | A | Keep the target's; evidence does not decide |
| A7 | For sets of parts, does fidelity include the declared background (R1 or R2)? | A | Undecided; owner's intent decides |
| A8 | What may be declared background, and may an answer-defining rule be? | A | State the rule; answer-defining rules go in Γ |
| A9 | Are five closed question kinds a deliberate restriction of line 180? | A | Declare it; add "find or attribute" later |
| A10 | How does a model say "this edit leaves the part unchanged"? | A | Add an explicit no-op edit kind |
| A11 | When no edit can test a dependence, report absent or untested? | A | Report "untested" separately |
| A12 | Is question fidelity (A) checked on the stated scope or everywhere? | A | Check on the stated scope |
| A13 | Does dropping a failed pair keep the old contract id? | A | No: any dropped pair needs a new id |
| A14 | May a relation use sin, cos, exp, log directly? | A | No; require a re-parameterisation or delegation tag |
| A15 | Is a time budget one overall deadline or per sub-check? | A | One overall deadline per call |
| A16 | In strict mode, may a diagnostic timeout replace a decided verdict? | A | No; keep verdict, add a warning |
| A17 | Is "timeout" only for exhausted budgets, or also solver gaps and errors? | A | Separate the causes; keep refutations already found |
| B1 | Which of CFS-S01 to CFS-S12 should go into the next revision? | B | Decide one by one; S01, S04, S05 first |
| B2 | What is the next revision of the baseline called? | B | One that cannot collide with "Revision 1.3" |
| B3 | Must graded standards (FS) cover the whole contract by default? | B | Default off; always report the uncovered share |
| B4 | Which contract do witnesses W1-02a/b use, and does audit 04's claim stand? | B | State the 22-pair contract; withdraw "100% pass" |
| B5 | What should the relabelling gate test, and with how many trials? | B | Test the driver too; 10 to 25 online |
| B6 | In (R), is "c's contract" on the content or the carrier? (CP-L1) | B | Take up as a Tier 2 proposal |
| B7 | Should the lineage history have the type of H? (CP-L2) | B | Take up as a wording proposal |
| B8 | Must the population be fixed before a test? (CP-L3) | B | Take up; match the rule for scopes |
| B9 | On which transport and contract does surprise fail? (CP-L4) | B | Take up as a wording proposal |
| B10 | Is ReasonUse's recoding clause relative to resources? (CP-L5) | B | Take up; evidence does not pick the form |
| B11 | Is the user-supplied reader's guide a reliable guide to the baseline? | B | Use it with audit 06's list of differences |
| B12 | Which default time and size limits should the kernel use? | B | Record current values as provisional; revisit after A15 |

Section 7 lists candidate additions X1 to X20 from the external review of 2026-12-10 (audit 08); they are not yet worked up and are not part of this table.

Section 8 points to the material of the revision begun on 2026-12-10 (the stock-take, the register of gaps, a later text of the semantics and the audit of that text) and lists five decisions, Y1 to Y5; they are not part of this table either. Decisions the owner has taken since 2026-12-10 are recorded at the end of section 8. After them come the questions of the repair batches that were answered in the owner's place (R1.1 onwards), the rulings made in the repair rounds, the sceptics' doubts about those answers and what each batch leaves open: all of these wait for the owner's reading.

## 3. Group A: decisions needed before the notation's design document

### A1. Choosing the mode (spec 00 Decision 1, default part; L4-10; L7-08)

- **Question:** Must every kernel call state its mode, and what happens when the question and the account declare different modes?
- **Why it matters:** The top-level account check takes the mode from the account, which the IR requires. Lower-level functions (role derivation, the (F1) and (F2) helpers, the algebra checks, provenance) fall back to `strengthened_v1`, and tests call role derivation without a mode, so unapproved strengthenings decide those results by default. A question declared `strict_baseline` is checked in `strengthened_v1`, without warning, if the account says so; audit 05 reproduced this.
- **Options:**
  1. Keep `strengthened_v1` as default; call it "proposed default" in specs 01 and 03 (specs).
  2. Make the mode a required argument of every kernel function, as the IR already does (kernel, specs).
  3. As 2, and refuse or warn on a question/account mismatch, passing the mode to the non-vacuity check too (kernel, spec 03).
- **Recommendation:** Option 3. Unapproved strengthenings then never act by default. The brief found no caller that needs the default, but tests that omit the mode would need updating.
- **Evidence:** spec 00 line 201; audit 05 L4-10 (lines 676 to 682), L7-08 (lines 901 to 911); defaults at `kernel/f1_portfolio.py` 424, 922, 997, 1928, `kernel/f2_a_nc_nv.py` 359, 2152, `kernel/roles.py` 3059, `kernel/algebra_checks.py` 401, `ir/primitives.py` 457; `eval_nonvacuous` (line 3839) has no mode argument.

### A2. What `strict_baseline` is (L4-01; audit 07 §5)

- **Question:** Should `strict_baseline` implement the baseline's whole non-circularity clause, or be renamed for what it does: it checks only that some admitted edit replacing part of Γ moves the answer ("block removal")?
- **Why it matters:** It certifies "p because p" and "bell beside tide", which lines 325 and 343 reject, so comparisons run in it blame the baseline for verdicts the baseline does not give. Spec 01 still calls it "the unamended literal reading" and presents CFS-S01 as a soundness repair. Audit 07 adds that it equals the baseline only under reading R2 (A7).
- **Options:**
  1. Implement line 325's structural sentence (the answer may not reappear as an input or a part) in the mode (kernel, spec 03, W3 witnesses).
  2. Rename it (for example `block_removal_only`) and describe CFS-S01 as making line 325 decidable (specs 01 and 03, test labels).
  3. Do 2 now; add a literal mode once A7 is decided (specs, later kernel).
- **Recommendation:** Option 3. Renaming is cheap and true now; a literal mode also needs the A7 ruling, because the mode's (F1) check already takes R2.
- **Evidence:** audit 05 L4-01 (lines 262 to 268); spec 01 line 32; spec 03 line 245; `kernel/f2_a_nc_nv.py` lines 3672 to 3755 (`_run_nc_strict`).

### A3. A missing declared input: "unsettled" or "refuted"? (K1; spec 00 Decision 8, first half; CP-L6)

- **Question:** When a declared input such as the contract's scope is missing, should the kernel answer "unsettled" (line 650, specs) or "refuted" (the kernel now)?
- **Why it matters:** The kernel never returns "unsettled". It fills missing grain, boundary and continuity indices with placeholders without saying so (L4-15), and with the scope check switched off it certifies without the input. Lines 327 and 345 support "refuted" for a silent exclusion (an admitted edit left out of the contract with no stated scope); line 650 supports "unsettled" for an absent input. The notation must know whether "not stated" is a legal input state.
- **Options:**
  1. Keep "refuted"; change spec 02 line 610 and spec 03 line 39 (specs).
  2. "Unsettled" for an absent input, "refuted" for a silent exclusion (kernel, IR, specs).
  3. As 2, and report verdicts given with the check off or with placeholder indices as conditional; take up CP-L6 (an undeclared index counts as a missing input) (kernel, specs, spec 01).
- **Recommendation:** Option 3. It keeps both baseline readings, each for its own case.
- **Evidence:** audit 06 K1 (lines 191 to 267), §3 CP-L6; audit 05 L4-15; spec 00 line 215; `kernel/f2_a_nc_nv.py` line 117 (`_default_indices`); no kernel path builds an "unsettled" verdict.

### A4. A part whose behaviour was never stated (K2 (a); probe report §7)

- **Question:** Should the IR mark a part's behaviour as "not stated", separately from the full relation that line 127 gives a deleted part?
- **Why it matters:** `FullRel` (the relation that allows every value) now serves deletion, exogenous inputs and, in practice, unstated parts. In the probe, 38 of 43 parts had no stated behaviour, and non-circularity failed in all six encodings because of how parts were encoded, not because of the questions. Line 433 says deletion leaves an effect "unconstrained rather than absent"; nothing licenses that for an unstated part.
- **Options:**
  1. Keep `FullRel` for all three uses; document the consequence for encoders (specs 02, 03).
  2. Add a "not stated" marker; a check that depends on such a part returns "unsettled" (IR, kernel, notation).
  3. Add the marker, and have the notation refuse a model until every part in Γ has stated behaviour (notation, IR).
- **Recommendation:** Option 2. It lets the tool say what is missing instead of giving a misleading "refuted", and it fits A3.
- **Evidence:** audit 06 K2 (lines 269 to 367), §5 row K2 (a); `ir/organization.py` lines 44, 50; probe report §3.5, §7.

### A5. The clamp test compares answers only (audit 07, case 2d; K2 (b))

- **Question:** When the target's answer is the whole range of the queried port, may a part that touches no queried port count as restating the answer?
- **Why it matters:** CFS-S01 calls a part of Γ a "clamp" when it alone already gives the target's answer; an edit that replaces only clamps does not count as showing dependence (rule NC-2b′, with factors fixed by rule NC-F, which CHANGELOG records as approved on 2026-12-08). With a whole-range answer every part is a clamp, so the kernel refutes accounts line 325 accepts, such as audit 06's test case 2d. Audit 07 calls this a spec defect. Exempting whole-range answers outright would admit a restater (audit 07's check j1) that lines 343 and 664 reject.
- **Options:**
  1. Keep the rule; record the over-rejection as a known limit (spec 03).
  2. Count as clamps only parts that touch a queried port (audit 07's "D-touch"), then re-test (spec 01, spec 03, kernel).
  3. Another narrowing that keeps j1 rejected (same artifacts).
- **Recommendation:** Option 2 as a candidate only. On 46 cases it kept every listed rejection and accepted 2d, but audit 07 calls D-touch an instrument, not a proposal, and no proof exists; adopting it needs one or a wider test.
- **Evidence:** audit 07 §3 (2d, j1, j2), §5 row 5, §6; spec 01 line 77; spec 03 lines 232, 239, 241.

### A6. Restating judged against whose baseline answer? (kernel-fixes plan, rule NC-F limit)

- **Question:** Should "restating" be judged against the target's baseline answer, as now, or the model's own?
- **Why it matters:** On a model that already fails question fidelity (A) at the baseline, a standalone non-circularity call can miss a restating part; the full account check still refutes it through (A) and (F2). A notation that offers non-circularity as its own tool exposes the gap. The follow-up's case `B-chain-frees` is one such model. It is in group A because it changes what a standalone call can return.
- **Options:**
  1. Keep the target's answer; state the limit wherever the check is offered alone (spec 03, notation).
  2. Judge against the model's own baseline answer (spec 03 NC-F, kernel).
  3. Judge against both; either one marks restating (spec 03, kernel).
- **Recommendation:** Option 1 for now. The evidence does not favour an option; running 2 and 3 on models that fail (A) at the baseline would decide it.
- **Evidence:** kernel-fixes plan lines 79, 792; spec 03 line 232 ("Limit"); CHANGELOG "Known limitations" and R-1.

### A7. Fidelity on sets of parts: with or without background (audit 07 §2; CFS-S03)

- **Question:** For a set of two or more parts, is component fidelity (F1) checked on the set alone (reading R1) or on the set joined with the subnetwork background it touches (reading R2)?
- **Why it matters:** Line 307 settles single parts (no background); the baseline is silent for larger sets. Both specs, even `strict_baseline`, take R2 for pairs without calling it a choice. Under R2 a faithful mirror fails when background constrains Γ's ports and its target twin lies outside the anchors: this explains all nine (F1) failures audit 07 examined, three of them probe encodings. `strengthened_v1` also joins background on single parts, beyond CFS-S03's stated purpose.
- **Options:**
  1. R1 for every set (baseline proposal; spec 03 lines 149 to 150; kernel).
  2. R2 for two or more parts, R1 for single parts, stated as a reading (baseline proposal; spec 03).
  3. R2 everywhere, as `strengthened_v1` does now (CFS-S03 as written).
- **Recommendation:** The evidence does not decide; your intent for line 299 ("with any declared background held fixed") does. If R2 is meant, option 2 still catches CFS-S03's target case without the single-part join.
- **Evidence:** audit 07 §2, §5 rows 3 and 4, §6; `kernel/f1_portfolio.py` line 780; `kernel/finite_eval.py` line 557.

### A8. What may be declared background (audit 07 §5 rows 2 and 6; case 3B-1)

- **Question:** What may go in subnetwork background, and may a rule that defines the queried value go there?
- **Why it matters:** No spec says such background is safe only when the anchors of the parts it touches already imply its constraint. The probe put every part outside Γ there by default, which caused its (F1) failures; in audit 07's case 3B-1 it made rule NC-F count a part of Γ as restating a three-valued answer that it reproduces only with that background. The kernel also ignores anchors given to background parts.
- **Options:**
  1. State the safety condition in specs 02, 03 and CFS-S03; warn when a background part's twin lies outside every anchor; make anchoring a background part an error (specs, kernel, notation).
  2. As 1, and forbid a rule defining a queried value from being background; it goes in Γ (specs, notation).
  3. Leave placement free; narrow NC-F for multi-valued answers reproduced only with background (spec 03, kernel).
- **Recommendation:** Option 2. Audit 07 traced every (F1) failure and 3B-1 to this placement, and option 2 leaves NC-F unchanged. Whether line 343 means to reject 3B-1 is your call; audit 07 found it undetermined.
- **Evidence:** audit 07 §2 ("Cause"), §3 (3B-1), §5, §6; spec 02 line 340; spec 03 lines 149 to 151.

### A9. The five question kinds (K3; probe report §7)

- **Question:** Is the IR's closed list of five question kinds a deliberate restriction of line 180, and should the notation offer more?
- **Why it matters:** Line 180 allows any set-theoretic operation on the model, its solutions and its parts, and line 190's list is not said to be exhaustive. The probe met requests "to find or attribute something" that no kind expresses. The specs declare the closure, but not as a narrowing.
- **Options:**
  1. Declare the closure in spec 02 §2.5 as a restriction of line 180, listing what it omits (spec 02).
  2. As 1, and add a "find or attribute" kind in a later IR version (spec 02, IR, kernel, notation).
  3. Replace the list with a general operation language (IR, kernel, notation).
- **Recommendation:** Option 1 now, option 2 as a planned extension. Option 3 is the largest change; spec 02's invariant I-01 would still require every query to parse into a closed tree, and no document has tested whether a general language can meet that.
- **Evidence:** audit 06 K3 (lines 369 to 415); `ir/question.py` line 82; spec 02 lines 49, 250 to 252.

### A10. Edits that change nothing; deleted parts with a relation (L5-01, rest; L6-02)

- **Question:** How should a model say "this edit leaves the part unchanged", and may a deletion edit carry its own relation?
- **Why it matters:** A relation-replacement edit with an empty list of replaced parts is accepted, and three witnesses use it to mean "ignored", though spec 02 §2.4 allows it only in a "no-op test" the format cannot express. Spec 02 line 203 also lets a deletion override the full relation line 127 gives a deleted part, so a stray entry silently changes a deletion.
- **Options:**
  1. Keep the empty form; write it into spec 02 as the way to say "ignored" (spec 02).
  2. Add an explicit no-op edit kind; migrate the three witnesses (IR, spec 02, tests, notation).
  3. Either, plus: a deleted part always takes the full relation, and entries on it are rejected (spec 02, IR).
- **Recommendation:** Option 2 with the deletion rule of option 3. The notation then says what is meant, and deletion follows line 127.
- **Evidence:** CHANGELOG "Fixed" (L5-01 in part), "Not fixed"; audit 05 L5-01 (lines 310 to 316), L6-02 (lines 796 to 802); spec 02 lines 203, 204.

### A11. Dependences no edit can test (L4-03; `DerivedRolesResult`)

- **Question:** When no edit in the contract sets the port needed to test a dependence, should the role engine report it absent, report it untested, or test it another way?
- **Why it matters:** CFS-S04's interventional masking tests whether one port depends on another by holding a third port with an edit. In its own Collider Trap it misses the real dependence of `up = u XOR v` on `u`, because no edit sets `v`. The result has no "untested" field, so the miss reads as "no dependence", and spec 01 calls the result "100% exactness". These roles feed later checks.
- **Options:**
  1. Keep the rule; declare the omission deliberate in spec 01 and witness W4-06 (specs).
  2. Report untested pairs separately (kernel, IR, spec 03).
  3. Quantify over the masking port's values when no edit sets it, then prove or relabel CFS-S04 (specs 01, 03, kernel).
- **Recommendation:** Option 2, with spec 01 line 149 corrected. It is honest without committing to a new rule; option 3 can follow under B1.
- **Evidence:** audit 05 L4-03 (lines 278 to 284); spec 01 line 149; `kernel/roles.py` line 2634; kernel-fixes plan line 795.

### A12. Question fidelity on the stated scope or everywhere (L4-04; CFS-S05)

- **Question:** Should the factorization test for question fidelity (A) range over every value of the target or only over in-scope solutions?
- **Why it matters:** The kernel checks every value, in both modes, so it refutes an account that answers correctly on every in-scope solution, for example a model that reads the queried value from a faithful sensor the contract never edits. Line 232 states the map "on the stated scope", so spec 01's "iff" is false. The same full-range lookup also makes non-circularity fail in that case.
- **Options:**
  1. Restrict the test, and the search for queried ports, to in-scope solutions (specs 01, 03, kernel).
  2. Keep it; label CFS-S05 a strengthening and put `strict_baseline` on the scoped reading (spec 01, kernel).
- **Recommendation:** Option 1. It follows line 232; audit 05 found that the full-range test only over-rejects and never certifies wrongly.
- **Evidence:** audit 05 L4-04 (lines 286 to 292); spec 01 line 176; `kernel/f2_a_nc_nv.py` line 1159.

### A13. Narrowing a contract after a failure (L5-03)

- **Question:** If a contract drops a failed pair, or gains a scope exclusion after a failure, but keeps its id, is that a new claim needing a new id?
- **Why it matters:** The guard counts only a strict subset as narrowing, so swapping out the failing pair passes under the old id, against lines 198, 200 and 557. The dry-run and append paths disagree, and one error code is wrong. A notation that lets users revise contracts needs the rule.
- **Options:**
  1. Keep spec 02 §2.7.2; fix only the disagreement and the error code (kernel).
  2. Any dropped pair or post-failure exclusion needs a new id; the kernel refutes a reused id (spec 02, kernel).
- **Recommendation:** Option 2. Audit 05 found that spec 02 §2.7.2 itself falls short of lines 198, 200 and 557, so a code-only fix would not meet them.
- **Evidence:** audit 05 L5-03 (lines 318 to 324); `ir/primitives.py` lines 373 to 383, 400 to 449.

### A14. Transcendental functions in relations (spec 00 Decision 4; CFS-S11)

- **Question:** May a relation use `sin`, `cos`, `exp`, `log` or `cot` directly, or must it declare an order-preserving algebraic re-parameterisation or a delegation tag?
- **Why it matters:** It decides what a relation line may contain. The IR's operator list has no such functions, so it rejects them in both modes, unapproved. The re-parameterisation declaration exists but is prose the kernel does not check beyond the name of its extra port, and the IR has no delegation tag.
- **Options:**
  1. Confirm the rejection with its two escape routes (spec 00, spec 01 CFS-S11).
  2. As 1, and require the re-parameterisation as a formula the kernel checks (IR, kernel, notation).
  3. Allow the functions and return "unsettled" when the solver cannot decide (IR, kernel, notation).
- **Recommendation:** Option 1, with option 2 before the notation relies on it. The solver cannot decide such formulas; the unchecked declaration is this check's inference from the code, not an audit finding.
- **Evidence:** spec 00 line 207; spec 01 lines 294 to 308; `ir/expr_dag.py` lines 14 and 16 (the operator lists); `ir/organization.py` line 53; `kernel/algebra_checks.py` line 84.

### A15. Hard or soft deadlines (spec 00 Decision 5; CFS-S12; L6-04)

- **Question:** Is a time budget one overall deadline per call, or a budget each sub-check restarts?
- **Why it matters:** The role engine and algebra checks restart it per sub-check; with a 20 ms budget a call ran about 400 to 560 ms without timing out. A hard deadline would return "timeout" instead, so the answer changes what the kernel can return. Audit 05 notes that a per-call reading is defensible for the role engine; the defect is that the rule is undocumented and unbounded.
- **Options:**
  1. Soft: keep per-sub-check budgets and document them (spec 03).
  2. Hard: one deadline per call, remaining budget passed down (kernel, spec 03).
  3. Hard by default, with an opt-out for offline runs (kernel, spec 03).
- **Recommendation:** Option 2. An interactive tool needs bounded latency; audit 05 found no wrong answers either way.
- **Evidence:** spec 00 line 209; spec 01 line 325; audit 05 L6-04 (lines 812 to 818); spec 03 §7.3 (line 395).

### A16. A diagnostic timeout in strict mode (L7-07)

- **Question:** In `strict_baseline`, when the strict verdict is decided but the strengthened diagnostic (run only to add a warning) times out, should the result be "timeout"?
- **Why it matters:** Today it is, so the cheaper mode times out whenever its optional diagnostic is slow, depending on budget settings.
- **Options:**
  1. Keep "timeout", since the warning cannot be decided (no change).
  2. Keep the strict verdict and add a "diagnostic timed out" warning (kernel, spec 03).
- **Recommendation:** Option 2. The verdict is fully decided, and the warning keeps the gap visible.
- **Evidence:** audit 05 L7-07 (lines 887 to 899); `kernel/f2_a_nc_nv.py` lines 3741 to 3743.

### A17. What a "timeout" may hide (L6-08; L7-11; L7-12)

- **Question:** Should "timeout" mean only that a budget ran out, with solver incompleteness, internal solver errors and an unfinished shrinking step reported separately?
- **Why it matters:** Spec 03 §7.3 turns every undecided solver answer into "timeout". The kernel also reports every solver exception as a timeout, so an encoding bug looks like resource exhaustion. And when a refutation is found but shrinking its counterexample to a minimal one times out, the sound refutation is thrown away and only "timeout" is returned. Callers will retry with bigger budgets that cannot help.
- **Options:**
  1. Keep spec 03 §7.3 as is (no change).
  2. Keep the status "timeout" but record the cause (budget, solver incomplete, error) in the diagnostic, and re-raise errors that are not timeouts (kernel, spec 03).
  3. As 2, and return "refuted, counterexample not minimal" when a refutation was already found (spec 03, kernel, notation).
- **Recommendation:** Option 3. Audit 05 proposed each part; none was reproduced in this check beyond reading the code.
- **Evidence:** audit 05 L6-08 (lines 1102 to 1106), L7-11 (lines 1118 to 1122), L7-12 (lines 1126 to 1130); spec 03 §7.3; `kernel/f1_portfolio.py` lines 861, 2298 to 2306.

## 4. Group B: decisions about the baseline, the candidate strengthenings and settings

### B1. The candidate strengthenings CFS-S01 to CFS-S12 (spec 00 Decision 1, approval part)

- **Question:** Which of CFS-S01 to CFS-S12 should enter the next author-approved revision of the baseline?
- **Why it matters:** None is approved, yet several already decide verdicts (table below). Audit 05 also found that CFS-S07's gate is undefined and cannot fire on its target (L4-08), and that CFS-S09 partly restates the baseline and, as written, breaks the (CT2) equivalence (L4-09).
- **Options:**
  1. Approve all twelve as written (baseline revision).
  2. Decide one by one, after A2, A5, A11 and A12 correct S01, S04 and S05 (baseline revision, spec 01).
  3. Approve none; keep them as harness rules (spec 01).
- **Recommendation:** Option 2, starting with S01, S04 and S05, which already decide verdicts and have known defects.
- **Evidence:** spec 00 line 201; spec 01 §6; CHANGELOG "Not fixed"; audit 05 L4-08, L4-09 (lines 660 to 672).

Whether the kernel already applies each without approval (checked in `src/fable_harness/` on 2026-12-10 by reading code, not by running it):

| Proposal | What it does, in brief | Applied without approval? |
|---|---|---|
| CFS-S01 | Non-circularity per query factor, with clamps (now with rule NC-F) | Yes, in `strengthened_v1` |
| CFS-S02 | Value maps in the kind relation (K) must be one-to-one | No: the (K) checker is not built |
| CFS-S03 | Background split; single-part join; Derivation 11 conditions | Partly: the two background kinds exist in both modes; the single-part join only in `strengthened_v1`; Derivation 11 composition not built |
| CFS-S04 | Interventional role masking; pure-cylinder setting edits; baseline pair in every contract | Yes: masking and the baseline-pair rule in `strengthened_v1`; cylinder check in both modes |
| CFS-S05 | Factorization test for question fidelity (A) | Yes, in both modes (A12) |
| CFS-S06 | Factored twins in the Derivation 10 witnesses | In the witness suite only |
| CFS-S07 | Question-finding (G) gated by non-vacuity | No: that tool has a schema only; the gate is undefined (L4-08) |
| CFS-S08 | Uncovered share of graded standards; Part VI hypothesis guard | No: the IR helper is not called by the account check; the Part VI tool is not built |
| CFS-S09 | Time index on feedback-reactive histories; (T2) bound | Partly: the IR requires the time index in every mode |
| CFS-S10 | Causal-abstraction note; (F2) never replaces (F1) | Mostly a note; the account check runs (F1) and (F2) in both modes |
| CFS-S11 | Decidable-fragment gate on relations | Yes, in both modes (A14) |
| CFS-S12 | Cluster decomposition; clean "timeout" | Yes, in both modes; overall deadline open (A15) |

### B2. Name of the next revision

- **Question:** What should the next revision of the baseline be called?
- **Why it matters:** The plan says "CFS v1.1", but the user-supplied reader's guide cites the current baseline as "Revision 1.3", so "1.1" would look older. The baseline file itself carries no revision number.
- **Options:**
  1. "Revision 1.4" (baseline front matter, plan, specs).
  2. A dated name unrelated to the guide's numbers (same artifacts).
  3. Keep "v1.1" with a note (plan, specs).
- **Recommendation:** Option 1 if "1.3" is your numbering, otherwise option 2; the repository cannot tell which.
- **Evidence:** kernel-fixes plan line 789; audit 06 §1 (lines 21 to 27), §2.1, §2.10.

### B3. Full coverage for graded standards (spec 00 Decision 7, first half; CFS-S08)

- **Question:** Should a graded standard (FS) by default require its classes to cover the whole contract?
- **Why it matters:** Without it, part of a contract may go unassessed; reporting the uncovered share keeps that visible. No verdict depends on it yet, because the account check does not call the helper `evaluate_fs_standard`.
- **Options:**
  1. Default off; always report the uncovered share (spec 01, spec 03).
  2. Default on (same).
- **Recommendation:** Option 1. It loses no information.
- **Evidence:** spec 00 line 213; spec 01 lines 223 to 243; `ir/verdicts.py` line 111.

### B4. The Derivation 10 role witnesses (spec 00 Decision 7, second half; L4-05; L4-06)

- **Question:** Which contract do witnesses W1-02a/b use, and should audit 04's "verified (100% pass)" be withdrawn?
- **Why it matters:** Spec 03 lists 4- and 5-pair contracts with expected values that only the tests' 22-pair contract gives; audit 04 also passed W3-01a, changed later.
- **Options:**
  1. Restate both rows with the 22-pair contract, keep Variants A and B (without and with the occlusion-setting edit), add an addendum withdrawing the claim (spec 03, audit).
  2. Keep the short contracts; recompute the values (spec 03, tests).
- **Recommendation:** Option 1. The tests already use it.
- **Evidence:** audit 05 L4-05, L4-06 (lines 294 to 308); spec 03 lines 410 to 411.

### B5. The relabelling gate (spec 00 Decision 6; plan item on spec 02 §3.4)

- **Question:** What should the (unbuilt) relabelling gate test, and with how many trials online?
- **Why it matters:** As specified it tests the kernel's invariance to names, not whether a driver's model changes when names change, the risk that justified it.
- **Options:**
  1. Kernel-side gate, 100 trials online (spec 00, spec 02).
  2. Kernel-side gate, 10 to 25 online, 100 in tests (same).
  3. Add a driver-side test: relabel the input text, compare the models (spec 02, a later probe).
- **Recommendation:** Options 2 and 3 together: 3 tests the stated risk, 2 keeps latency down.
- **Evidence:** spec 00 line 211; spec 02 lines 815, 897; kernel-fixes plan line 795.

### B6. Whose contract in (R) (CP-L1)

- **Question:** In (R), the baseline's definition of representing, is "c's contract" a contract on the content, carried back to the carrier by a stated rule, or the usual Part V contract on the carrier?
- **Why it matters:** Lines 265 and 268 and Part V (lines 180, 299 to 301) read differently, and no rule links them.
- **Options:**
  1. Take up CP-L1 as a Tier 2 (precision) proposal (spec 01).
  2. Leave the baseline as is.
- **Recommendation:** Option 1; audit 06 found the gap real.
- **Evidence:** audit 06 §3, L1.

### B7. Type of the lineage history (CP-L2)

- **Question:** Should the lineage history of line 559 have the type of H in line 240 (edit and boundary pairs)?
- **Why it matters:** Line 559 calls it a record of comparisons; the gap is in wording and typing.
- **Options:**
  1. Take up CP-L2 as a wording proposal (spec 01).
  2. Leave it.
- **Recommendation:** Option 1; it is cheap and removes an ambiguity.
- **Evidence:** audit 06 §3, L2.

### B8. When the population is fixed (CP-L3)

- **Question:** Must the population of a selected transport be stated before Derivation 3 is applied, as scopes must?
- **Why it matters:** Otherwise a population could be chosen after a test, which lines 200 and 252 forbid for scopes.
- **Options:**
  1. Add a timing rule to Part IV or XII (spec 01 proposal).
  2. State that no such rule is intended (spec 01 proposal).
- **Recommendation:** Option 1, unless you intend option 2.
- **Evidence:** audit 06 §3, L3; line 607.

### B9. Surprise (CP-L4)

- **Question:** Should the definition of surprise name the transport and contract on which fidelity fails, with Derivation 4 worded as line 198?
- **Why it matters:** Line 288 names neither, and Derivation 4 glosses C as "changes the world admits".
- **Options:**
  1. Take up CP-L4 as a wording proposal (spec 01).
  2. Leave it.
- **Recommendation:** Option 1.
- **Evidence:** audit 06 §3, L4; lines 198, 285 to 289, 719.

### B10. ReasonUse and recoding (CP-L5)

- **Question:** Is ReasonUse's requirement that content-preserving recodings reach the same transition relative to the responder's resources?
- **Why it matters:** Line 472 expects recodings to differ in tractability, yet line 490 lets a bounded reader fail ReasonUse for that.
- **Options:**
  1. Add a resource index to ReasonUse (spec 01 proposal).
  2. Restrict the clause to recodings the responder can apply (spec 01 proposal).
- **Recommendation:** Take up CP-L5; the evidence does not choose the form, your intent for line 472 does.
- **Evidence:** audit 06 §3, L5; lines 472, 490.

### B11. The reader's guide (audit 06 §5, first row)

- **Question:** Should the user-supplied reader's guide be treated as a reliable guide to the baseline?
- **Why it matters:** Of 30 claims checked, 17 were confirmed and 13 partly; it states some conditions more strongly or narrowly, leaves some out, and cites companion files not in the repository.
- **Options:**
  1. Use it, with audit 06's list of differences beside it.
  2. Do not use it.
- **Recommendation:** Option 1; no claim was refuted.
- **Evidence:** audit 06 §2, §5, §6.

### B12. Default resource limits (spec 00 Decision 5, first half)

- **Question:** Which default time and size limits should the kernel use (3 s per solver call, 5 s per loop, at most 12 parts for exact support, and others)?
- **Why it matters:** Decision 5 asks you to approve these values. The kernel already uses them, unapproved; they decide when a check returns "timeout" but not which verdict it gives otherwise.
- **Options:**
  1. Approve the values in spec 03 §7.3 (spec 00, spec 03).
  2. Record them as provisional and set them after A15, once the deadline rule is known (spec 03).
- **Recommendation:** Option 2. The values mean different things under a hard and a soft deadline.
- **Evidence:** spec 00 line 209; spec 03 §7.3; `kernel/f1_portfolio.py` lines 56 to 67; audit 05 L4-02.

## 5. Group C: corrections that go ahead unless you object

- **C1 (L6-03).** Spec 03 §2.3(4) (line 129) requires a reporting edit's source port to equal u; the code, witness W1-02b and line 142 do not. Drop the clause and note that the source port serves only the reporting-invariance check.
- **C2 (L7-06).** Spec 03 line 245 names a check "naive `len(V_aux) > 0`" in `strict_baseline` that the kernel has never made and witness W3-03a contradicts. Drop the words (CHANGELOG, "Known limitations").
- **C3 (L9-05).** Spec 02 line 898 says a study "proved" first-error feedback better than pass/fail (87% against 60%); that held in one domain (Blocksworld), and resampling kept most of the gain. Spec 00 line 45 overstates the Planetarium result, and line 161 attributes the 87%/60% figures to self-critique, although they compare two kinds of sound-verifier feedback. Correct the wording, by erratum if the specs stay frozen.
- **C4.** The Mystery Blocksworld figures in spec 00 (lines 45, 161) and spec 02 (line 897) read "0.16% vs 34.6%". The source's counts are 1 of 600 zero-shot (about 0.17%) and 26 of 600 one-shot, against 210 of 600 on Blocksworld, which the paper prints as 34.6% (review chapter 11; verification record for `valmeekam2023planning`). Restate them as the counts with their conditions (kernel-fixes plan line 795; review chapter 11, "Candidate follow-ups").
- **C5 (L4-02).** Specs 00 (lines 30, 99, 100, 103, 129), 02 (line 24) and 03 (lines 35, 381) still say no `src/` code exists or may be written. Code exists. Update the statements.
- **C6.** `evaluate_provenance` (`ir/primitives.py`, the "Induced" branch, lines 500 to 506) marks every induced transport undirected. Lines 244 and 260 to 261 let an induced transport be directed under its builder's conditions. Spec 02 §2.7.3 is silent; state the rule there and follow it in the code.
- **C7.** Spec 03 line 149 says background parts "whose footprint intersects" a set of parts are joined; the kernel joins the chained set, as spec 03 line 232 already says for NC-F. Align line 149 to the chained reading. No verdict in audit 07 depended on it.
- **C8.** The probe report (§3.5, line 103) says the cause of "refuted" was not tested. Add a dated note: non-circularity failed because of unstated behaviours (audit 06 K2) and, in one reading, also the clamp rule; (F1) failed because of the background placement (audit 07 §2); and a stated reading certifies in both modes (audit 07 §4). Audit 07 also asks whether to re-encode the six readings; this brief judges that unnecessary before the design, but that is a judgement, not a finding.
- **C9 (K3).** The Part VI support tool (`check_support`) has a schema but no handler, and witnesses W4-02 to W4-04 are pending. List this as a known gap wherever the harness is described as covering Part VI.
- **C10 (L4-07).** Witness W6-T01 in spec 03 (line 481) expects critical singletons [1,2]; by the definition at line 397 audit 05 finds [0,1,2]. The demonstration still holds. Correct the expected value.

## 6. Closed or overtaken

- **L5-01, out-of-replaced-parts half, and L6-02, second half** (relations on parts an edit does not replace were silently ignored): closed; the IR now rejects them (CHANGELOG 2026-12-08, `ir/organization.py` line 439).
- **L4-12** ("independent query factor" undefined): closed by rule NC-F, spec 03 line 232 (CHANGELOG 2026-12-08).
- **Direct against chained background in the clamp model** (follow-up finding R-1): closed for NC-F; spec 03 line 232 states the chained reading. The same question for line 149 is C7.
- **Spec 00 Decision 2** (single Python and Z3 stack; Lean or Maude and live neural probing deferred): overtaken in practice; the kernel was built on that stack and `constraints-harness.txt` pins it (audit 05 L4-02). No sign-off was found; if you want it recorded, it needs only a confirmation.
- **Spec 00 Decision 3** (schema rules for the twelve-tool form): treated as overtaken by the interface redesign the plan sets out ("After this plan", item 1), which the notation's design document will settle. No sign-off was found. Its sub-question on how pairs are written (L5-07) goes to that design.
- **Spec 00 Decision 8, second half** (approve the package layout for kickoff): overtaken; `src/fable_harness/` and `tests/fable_harness/` exist (audit 05 L4-02), without a recorded sign-off. The first half is A3.
- **Spec 00 Decision 5, timeout part** (a timeout is never turned into another verdict): implemented in spec 03 §7.3 and in the kernel's clean timeouts (CHANGELOG, L7-03), without a recorded sign-off. The open questions are A15, A17 and B12.

## 7. Candidate additions after the external review of 2026-12-10 (not yet worked up)

These items come from audit 08 (`semantics/audit/08_imported_packages_verification.md`,
section 6), which verified two owner-supplied packages. They have no options or
recommendations yet, and nothing here is approved. "P1" is the CFS research review
(`semantics/imports/2026-12-10_cfs_research_review/`) and "P2" the review of the social
embedding of understanding (`semantics/imports/2026-12-10_social_embedding_of_understanding/`).

| Id | Decision in one plain sentence | Source (audit 08 section; package file) | Touches |
|---|---|---|---|
| X1 | Decide CFS-S02 on its own: full value bijections, replacement and port-setting alignment, a proof of the Derivation 1 corollary, hypothesis-drop controls. | audit 08 §3.1, §5 rec 1.1; P1 `review/07` §1.1 | B1 |
| X2 | After A7, state Derivation 11's conditions: compatibility, nonempty anchors (empty-anchor case unanalysed), exposure, scope inclusion in the category sentence (line 234). | audit 08 §3.1, §5 rec 1.2; P1 `review/07` §1.2 | A7, A8, B1 |
| X3 | Split CFS-S09 so the (I2) domain clause and dropping redundant metric/Lipschitz clauses are decided apart from the (CT2) change L4-09 rejects. | audit 08 §3.1, §5 recs 1.3, 4.3; P1 `review/07` §1.3, §4 | B1 |
| X4 | Withdraw or replace CFS-S07, after testing whether `Build` already rejects padding; give any new clause a witness and a near-neighbour control. | audit 08 §3.1, §5 rec 2; P1 `review/07` §2 | B1 |
| X5 | Encode CFS-S10's CA-2 witness under one named causal-abstraction definition before calling it verified (L3-06). | audit 08 §5 rec 4.4; P1 `review/07` §4 | B1 |
| X6 | Make CFS-S12 separate proved, cited and conjectured complexity results and withdraw "exact FPT" (L3-04, L3-05). | audit 08 §5 rec 4.5; P1 `review/07` §4 | B1, A15, B12 |
| X7 | Record who wrote an account's evaluator, and keep evaluator ids after failure or narrowing as contract ids are kept. | audit 08 §3.3, §5 rec 5.7; P1 `review/07` §5, `review/05` §5 | A13 |
| X8 | Declare or restrict the translation maps admitted in fidelity, against arbitrary-map triviality, and test this (experiment 7A). | audit 08 §3.3, §5 rec 7A; P1 `review/07` §7A, `review/05` §2 | none |
| X9 | Give informal requirements a place, since targets and transports are defined only between organizations. | audit 08 §3.3; P1 `review/05` §5 | none |
| X10 | Decide whether to run any of experiments 7B–7E (translation fidelity, method construction, interactive criticism, evaluator revision). | audit 08 §5 recs 7B–7E; P1 `review/07` §7 | B10 (7D) |
| X11 | Define `ProducesVia` (line 553) and the license Lic in (K2) (line 495), which the baseline uses but never defines. | audit 08 §3.3, §4.5; P1 `review/05` §3; P2 `notes/04` §7 | none |
| X12 | Record provenance as a layered history of distinct events, including institutional authorization (in tension with line 89 unless modelled as Lic); pass 4 calls layered provenance new, while pass 9 finds four of its five kinds already in the baseline. | audit 08 §3.4, §4.5; P1 `review/04`; P2 `notes/04` §7 (I2) | B7, C6 |
| X13 | Distinguish joint commitment, a group attitude, from the sum of members' states. | audit 08 §4.5; P2 `notes/04` §7 (I5) | none |
| X14 | Count receipts sharing an upstream source once, with a rule for counting receipts, without which independence changes no verdict. | audit 08 §4.5; P2 `notes/04` §7 (I6) | none |
| X15 | Record which rival each added job rules out, beyond line 409. | audit 08 §3.4; P1 `review/04` §1 | none |
| X16 | Require a mechanistic justification for what Θ supplies. | audit 08 §3.4; P1 `review/04` §2 | none |
| X17 | Synthesise cluster E (notes 22, 23, 27) into chapters, matrix, report and agenda, under ADR-0006. | audit 08 §3.3, §5 recs 6.1–6.5; P1 `review/07` §6 | none (evidential layers) |
| X18 | Decide whether any package reference enters `bibliography/references.bib` through the normal pipeline, after settling key clashes and removing review DOIs. | audit 08 §3.4, §4.1; P1 `supplementary/references.bib`; P2 `references/references.bib` | none |
| X19 | Check claims resting on package 1's books (for example interactive reasoning and post-hoc reasons from *The Enigma of Reason*) against the books before any use. | audit 08 §3.2–§3.4, §4.5; P1 `review/04` §4; P2 `notes/04` §7 (I4) | none |
| X20 | Take up the review's consolidated formal amendment as a milestone, and name it so as not to clash with audit 07. | audit 08 §3.2, §5 row M; P1 `review/07`, "Suggested single next milestone" | B1, B2 |

## 8. The revision begun on 2026-12-10: pointers and five decisions (not yet worked up)

This section was added after the independent check described in the front matter and was
not checked in that way. It points to material and approves nothing.

- **Stock-take.** `semantics/audit/09_revision_stocktake/` holds twelve reports, one reader
  each, on what the ledger and audits, the code, the notation probe, the first review,
  research clusters E and F and the book behind much of the theory show and do not show
  about the baseline.
- **Register of gaps.** `semantics/audit/10_revision_gap_register.md`. Eight entries
  survived a sceptic (G-01 to G-08, its section 3). Sixteen places where the baseline is
  deliberate and the book or the research notes would go elsewhere are kept as choices of
  theory (T-01 to T-16, its section 4). Its section 5 says what the readers add to items
  A2 to A6, A8, A10, A11, B1, B4, C8, X7, X8, X9 and X14 above. The entries are not repeated here.
- **A later text.** `semantics/claude_fable_semantics_later_text.md` is a later text of the
  semantics that the owner supplied on 2026-12-10;
  `semantics/audit/11_later_text_comparison.md` compares it with the baseline. On
  2026-12-10 the owner chose it as the text the revision starts from. That choice does not
  make it the baseline, and it approves none of the positions the later text takes.
- **Audit of the later text.** `semantics/audit/12_later_text_audit/` (start with
  `00_index.md`). Four auditors checked the later text and a sceptic tried to refute each
  finding rated serious. Fifty-nine findings; of the twelve rated serious, one stands as
  serious, seven stand with a correction, one turns on the owner's intent and three do not
  stand as defects of the text. Forty-seven findings were not put to a sceptic. The index
  groups the findings into twelve groups and says what each needs from the owner.

| Id | Decision in one plain sentence | Source | Touches |
|---|---|---|---|
| Y1 | Decide whether, and when, the later text or a revision made from it replaces `semantics/claude_fable_semantics.md` as the baseline; until then every spec, audit, kernel rule and test cites the baseline by line. | audit 11 §1; `docs/superpowers/plans/2026-12-10-cfs-revision.md` | B2, X20, every document keyed to baseline lines |
| Y2 | Confirm or reject, item by item, the positions the later text takes on decisions left open above: A3, A4, A7, A11, A12, B1 (CFS-S02 to CFS-S06 and parts of S08 and S09 carried in some form, S07 replaced, S01, S10, S11 and S12 omitted), B3, B6, B7, B8, B9 (Part IV only), B10, X1 to X4, X7, X8, X12 and X16. | audit 11 §3 and §7 | the items named |
| Y3 | Decide which of G-01 to G-08 to close, and by which of the ways the register lists; six of the eight need the owner's intent. | audit 10 §3 | per entry |
| Y4 | Decide, for each of T-01 to T-16, whether the theory stays where it is or moves toward the book or the research notes. | audit 10 §4 | per entry |
| Y5 | Have the thirteen problems the comparer saw in the later text checked, and decide how each confirmed one is repaired. | audit 11 §8 | Parts 0, II to VI, X to XII, XIV and XVI of the later text |

Added on 2026-12-10, after the audit of the later text. It approves nothing.

- **Y5 is now specific.** The thirteen problems were checked: seven confirmed (1, 3, 4,
  5, 6, 9, 12) and six corrected (2, 7, 8, 10, 11, 13). What remains of Y5 is to decide,
  group by group, how the defects the audit found are repaired; section 3 of the audit's
  index names the twelve groups and what only the owner can decide in each.
- **Y2 should be read with section 4 of the audit's index.** For most of the twenty
  positions the auditors found that the later text takes the position but does not do
  everything the ledger's option describes. One position breaks a result: with option 3
  of A7 (background in the fidelity check of a single component), Derivation 1's
  corollary fails on a two-port case (finding A-01, which stands as serious). The
  baseline's bare check does not have this failure.
- **X4.** The later text replaces CFS-S07 by a test of substantive question construction.
  By its own clauses the test does not separate padding from a genuine new contrast
  (A-04), and whether a contrast the query never reads is padding turns on the owner's
  intent (C-01). Whether Build already rejects padding is still untested.
- **G-04.** The audit corrects the register's status for G-04 in the later text from
  partly closed to open (report 03, section 8).

### Decisions the owner has taken (from 2026-12-10)

Each entry gives the owner's words and then the orchestrating session's reading of what
they settle. The reading is a reading: the owner corrects it if it is wrong. Only what is
listed here is decided.

**Decision 1, 2026-12-10: the role of a single reasoner.** The owner was told what the
audit found the later text to say: one reasoner may propose, criticise itself, own its
work and create explanatory knowledge alone; help from others has to be recorded and
credited to the setting it happened in, but nothing requires it; and the text takes no
side on whether criticism by others is necessary. Asked what a single reasoner can and
cannot do alone, the owner answered:

> Your position on a single reasoner in the previous reply is correct. The only difference
> is knowledge creation, beyond natural selection, is partially institutional. But upon
> reconsideration, that does not need to go into the semantics.

Reading:

- The role the later text gives a single reasoner is the one the owner intends. The
  revision does not change what the theory claims there.
- The owner holds that the creation of knowledge, other than by natural selection, is
  partly institutional, and has decided that this is not to be written into the semantics.
- For Y4: the theory stays where it is on T-02 (no critic independent of the criticised
  history is required), and nothing is added for T-08 (traditions of criticism and
  institutions). T-06 (objectivity) was not addressed by name. The other thirteen choices
  of theory are untouched.
- For groups 9 and 10 of the audit's index: the social clauses the later text already has
  are repaired as they stand (undefined names, the rules for recording contributions, the
  setting index), and no new social or institutional requirement is added. Three questions
  in those groups still need the owner's word when the groups are reached: whether a
  license is a status a lone system can hold (C-11), whether deployment and newness are
  relative to the setting (C-05), and what the exception for groups licenses (C-13).
- Y1, Y2, Y3 and Y5 are untouched.

**Decision 2, 2026-12-10: the way to revise.** The owner was offered three ways: an
amendment list with one amendment per finding; repair by group in four batches, in the
order the theory depends on the groups, with the owner asked only the questions that
change what the theory claims; and a fresh restatement. The owner answered:

> 2 for now. I don't mind the reading.

Reading:

- The later text is repaired group by group, in four batches. This settles the way Y5 is
  carried out; it settles no repair.
- "For now" leaves a later restatement, or a move in the theory, open.
- The design is `docs/superpowers/specs/2026-12-10-cfs-revision-design.md`. It is a draft
  until the owner approves it, and it contains calls the owner has not made (its section
  14): among them that the fourteen undecided choices of theory default to "the theory
  stays", that the register's gaps are taken up inside the batches, and that the draft
  becomes the baseline only at a final approval (Y1).

**Decision 3, 2026-12-11: the design is approved.** The owner was sent the design
(`docs/superpowers/specs/2026-12-10-cfs-revision-design.md`) with a summary of what it says
and of the calls in it that the owner had not made, and was asked: "Do you approve this
design for repairing the later text in four batches, so that I write the plan and start
batch 1?" The owner answered:

> Yup. Go crazy!

Reading:

- The design is approved as written, with the calls listed in its section 14. The owner can
  still overrule any of them.
- The approval covers the way of working. It approves no repair and no answer to a
  question.
- The plan made from the design is `docs/superpowers/plans/2026-12-11-cfs-repair-batches.md`.
  The work is under `semantics/spec/05_revision/` (start with `00_index.md`).

**Decision 4, 2026-12-11: one canonical text, with no version history in it; the owner
reads it when it is done.** While the scripts for the batches were being written, the owner
wrote:

> Can you make this canonical without any versioning history in it.

Before the orchestrating session had answered, the owner added:

> Yeah just do it. I'll read through it when done and hand over my notes

Reading (the orchestrating session's; it was put to the owner in the conversation on
2026-12-11, and the work goes on unless the owner corrects it):

- **One canonical text.** The text that comes out of the revision is to be the one
  canonical text of the Claude Fable Semantics, under the plain name
  `semantics/claude_fable_semantics.md`.
- **No version history in it.** The text says nothing about its own history: no label such
  as "baseline" or "later text", no revision note, no trace of an amendment. The theory
  speaks in its own voice. A statement of what the theory claims and does not claim, as
  Part 0 makes them, is not version history. Checked on 2026-12-11: the wording of the
  theory in both texts already carries none; what there is sits in the import headers and
  in the file name of the later text.
- **What this changes in the batches.** No amendment may write anything about the
  document's history into the text; every drafter's brief says so, and every sceptic
  checks for it. The record of the amendments, the verdicts and the decisions stays in
  separate files (this ledger and `semantics/spec/05_revision/`).
- **The owner reads at the end.** The owner is not asked the questions of each batch
  before it is drafted, and does not approve each batch before the next starts. This
  replaces calls 1 and 7 of the design's section 14 and the two readings per batch of its
  section 9. Each batch's questions are still worked out, with their options, and entered
  in the table below. The recommended answer is the one drafted, and it is recorded as
  "left to the recommendation", which the design allows (its section 7, step 4) and which
  the owner can reverse. Every amendment names the question it rests on, so reversing an
  answer shows which amendments have to be redone.
- **How a recommendation is chosen when the owner is not asked.** The option best
  supported by what the owner's own text says and by the decisions recorded here. Where
  that evidence does not decide, the option that changes least in what the theory claims,
  marked as a default.
- **Y1.** When the four batches and the final check are done, the repaired text is put in
  place as `semantics/claude_fable_semantics.md` with a plain header. The text it replaces
  and the later text are kept in the repository as separate files, because the specs, the
  audits, the kernel and the tests cite them by line; those citations are not re-keyed as
  part of this step. If the final check leaves a serious defect standing, the text is not
  put in place and the owner is told instead.
- **What stays as approved.** The four batches and their order; the analysis before any
  wording; the sceptic and the single repair round; the generated draft; the final check;
  no change to the code; the stop when a batch passes 2 million tokens.
- **Still the owner's to decide, at the reading:** every answer recorded as left to the
  recommendation; whether the texts that were replaced stay in the repository's tree or
  only in its history; and the re-keying of the specs, the kernel and the tests to the
  canonical text, which is separate work (design, section 11).

**Decision 5, 2026-12-15: an account that only restates the answer is excluded by a rule
a machine can check.** The owner was told what the outside test report on the harness shows
about the draft (`semantics/audit/13_harness_audit_package/02_mapping.md`, point H-01): the
draft excludes an account whose answer moves only when it is overwritten, provided the
component that fixes the answer is declared to assign the port the question reads. Where no
component is declared to assign that port, or a component that does not constrain it is,
only the restatement judgment stands in the way. The owner was asked "How should the
tautology trick be excluded?" and offered two ways. The first: "By a rule a machine can
check (my recommendation, given your worry about the verifier): every port a question reads
must be assigned by a component, and a component may assign only ports its relation really
constrains. This adds a well-formedness condition to organizations." The second: "By the
restatement judgment: the text says the judgment decides such cases. This changes least in
the theory, but the exclusion stays uncheckable without a human judgment." The owner
answered:

> A rule change first. Do the change and I'll get an army of LLMs to try to break if again
> and bring you the results for further analysis.

Reading:

- The rule is chosen over the judgment. It goes into the text in the closing batch as
  question R5.1, and into the kernel after that.
- The owner's words do not fix the wording of the rule. The session told the owner the same
  day that the rule as offered has a hole, and how it reads the answer; that reading is
  ruling 1 of the closing batch, below. The owner had said not to wait for a reply.
- "First" is read as: the rule now, and what the attack shows afterwards is a further
  revision. The restatement judgment stays in the text for the cases the rule does not
  decide.
- The owner will have other LLMs attack the result and bring back what they find.

**Decision 6, 2026-12-15: a creative critical episode is a complete critical episode.** The
final check found that the text does not say whether a creative critical episode, which
created knowledge reads, must be a complete critical episode (its finding FR-13). The owner
was asked: "Must a "creative critical episode" be a complete critical episode (recognized
difficulty, prior target, conjectural objection, content-sensitive response) that also
contains new content?" The options were "Yes (my recommendation): it is what the name says
and what batch 4 assumed. Derivation 10 must then state those four parts." and "No: created
knowledge needs only new content connected to the inquiry, and nothing in the theory then
reads the recognized-difficulty judgment." The owner answered:

> And yes to the second question, although it should be relative to what the LLM already
> knows and can verify externally -- which I suppose is already assumed.

Reading:

- Yes. It is question R5.3 of the closing batch.
- "Relative to what the LLM already knows": the draft already says this. Newness is read
  against the reasoner's own repertoire before the episode (draft lines 559 to 565), at the
  claim's setting (the answer recorded for R4.6).
- "And can verify externally": the newness clause does not say this. The session told the
  owner the same day that it takes this to belong with criticism and not with newness. The
  closing batch reports where the draft already makes criticism answer to something outside
  the reasoner, and adds no new condition (ruling 3 of the closing batch). Whether the owner
  means a further condition is open until the owner says so.

In the same message the owner wrote: "Ok start with the gap filling. If you disagree with
anything, please let me know now with an explanation why, then continue with the tautology
patch and any others you've discovered." and "No need to wait for my response or permission
since everything stays local for now." This is read as: the closing batch and the repairs to
the code go ahead without further questions, inside this repository and its branch.

### Questions of the repair batches

One row for each question that changes what the theory claims, entered when its batch's
analysis is done. The options and the reasoning are in the batch's analysis
(`semantics/spec/05_revision/batch_N/01_analysis.md`); this table records what was asked
and what was taken. "Left to the recommendation" means that the owner was not asked
before drafting (Decision 4) and can reverse the answer.

The rows R5.1 to R5.9 belong to the closing batch, which follows the final check and has no
analysis. Their options and reasoning are in the final check
(`semantics/spec/05_revision/final_check/`) and, for R5.1 and R5.2, in section 5 of
`semantics/audit/13_harness_audit_package/02_mapping.md`. The owner answered R5.1 and R5.3
(Decisions 5 and 6). The rows R5.10 to R5.13 were raised by the closing batch's drafter and
answered by rulings 7 to 10 of the closing batch; their options are also in section 9 of
`semantics/spec/05_revision/closing_batch/03_amendments.md`.

| Id | Question in one plain sentence | Options | Answer taken | Whose answer | Settles |
|---|---|---|---|---|---|
| R1.1 | When a role comparison measures an edit against the unedited organization at some boundary, must that unedited pair be in the contract? | A: Every pair a role comparison reads must be in the contract; if the reference pair is missing, the role is not established.; B: The reference pair is read from the interpretation whether or not the contract admits it, as strict mode does.; C: Make a contract that lacks the unedited pair at a boundary it uses ill-formed, as the strengthened mode roughly does. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | D-12 |
| R1.2 | When no comparison in the contract shows that one port depends on another, is the dependence absent, or unknown unless the contract has held every other port? | A: Contract-only: the dependence is absent only when the contract's comparisons exhaust the ways of holding the other ports, and unknown otherwise.; B: Structural: whether a port masks is computed from the relations by holding it hypothetically, even if no admitted edit holds it.; C: Declared maskers: the assessor names candidate masking ports, and the role is unknown when a named one is never held. | Option A, with the strongest of its conditions: the dependence is absent only when the contract's comparisons hold every set of the other ports at every combination of their values. The weaker variant (each other port held singly) was not taken | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | A-09 |
| R1.3 | When a downstream role that an output or observation needs is unknown, is the output or observation unknown too, or settled wherever every resolution of the unknown agrees? | A: A role built from other roles is settled wherever every way of resolving the unknown parts gives the same answer, and unknown otherwise.; B: A role built from other roles is unknown if any part is unknown. | Option A. Batch 2's question on how an unsettled part of the account's verdict combines with a failed one is to be answered the same way, or this one is reopened | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | unchecked item (a): output and observation under an unknown role |
| R1.4 | With subnetwork background joined in the single-component fidelity check, should kinds be read with that background, should the check drop it, or should the claims that fidelity yields kinds be limited to components background does not affect? | A: Drop background from the single-component check, so it compares bare relations as the baseline did.; B: Read each component's signature together with the background that constrains it, so the kind relation compares joined relations.; C: Keep both definitions and claim that fidelity yields kinds only for components on which background makes no difference at any pair. | Option C | Left to the recommendation (default: least change); the owner can reverse it | A-01, A-02, audit 11 problem 1, the reach of Attack C and of the mathematical-error clause for Derivations 1 and 2 |
| R1.5 | Is Derivation 10's extended contract the part of the in-line edits that is closed under exchanging the two things, with the edits that closure drops listed as stated exclusions? | A: The extended contract is the exchange-closed part of the in-line edits, and the in-line edits it drops are listed among the stated exclusions.; B: Keep the full in-line contract and make the twin-kind claim only on its exchange-closed part, saying that the ends of the line separate the two things on the full contract.; C: Drop the twin-kind claim from Derivation 10. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | B-01 |
| R1.6 | Must the edit that the second downstream condition tests set the port w alone and change nothing else? | A: The edit sets w alone and replaces only the components that assign the ports it sets, as the edit of the first condition does.; B: The edit replaces only the components that assign the ports it sets and may set other ports with w, though not u.; C: Leave later line 140 as it is and report the wrong verdict as open. | Option A | Left to the recommendation (ruling 13 below, made in the repair round on the sceptic's suggestion and tested against option B by search); the owner can reverse it | A-09 (the second condition of downstream) |
| R2.1 | When one condition of an account, a role or a standard depends on a missing input, is the whole verdict settled wherever every way of supplying that input gives the same answer? | A: Completion: a verdict is settled when every joint way of supplying the missing inputs gives the same verdict, and is unsettled otherwise. This applies to accounts, roles, standards and Part VI.; B: Strong Kleene, condition by condition: any false condition makes the whole false, all true conditions make it true, and anything else is unsettled.; C: Weak Kleene: any unsettled condition makes the whole verdict unsettled. | Option A | Left to the recommendation (evidence of the owner's intent in the text at later line 714; it also agrees with the answer recorded for R1.3, which was itself left to the recommendation); the owner can reverse it | A-08; audit 11, problem 8; what remains of D-02 in the text; ledger item A4 |
| R2.2 | For a query whose answer is not one value per solution, such as a statement about a whole family or a fibre, what does reading that query through the map mean? | A: Only a query whose answer is the set of values it reads from the in-scope solutions is read through the map.; B: A query is a reading of each solution, combined by an operation on sets that carries over unchanged to the model; the per-valuation condition applies to the reading, pair by pair.; C: Set-level factorization: pairs whose in-scope solution sets have the same image must have the same answer. | Option B | Left to the recommendation (evidence of the owner's intent: later lines 348, 374 and 467); the owner can reverse it | A-06 (how the query read through the map is typed); ledger item A12 |
| R2.3 | Is a violation a wrong expectation at a pair, or any failure of fidelity at that pair? | A: A violation is a wrong expectation at a pair of the declared contract. Once the pairs of the history are said to be coupled pairs, the claim that violations inside the history are designed error or malfunction follows.; B: A violation is any failure of fidelity at the pair, as in the baseline, and the reference to the query is dropped.; C: A violation is a failure of whole-system fidelity at the pair, with no reference to the query. | Option A. The repair round found that the option's second sentence does not hold without a limit: the claim about violations inside the history is made only within the limit that R2.11 records | Left to the recommendation (evidence of the owner's intent: later lines 236 and 320, and Derivation 10); the owner can reverse it | B-07, B-14; with determined repair W2.2, ledger item B9 |
| R2.4 | Is the declared interpretation in the representation clause separate from the transport's own translation, and if it is, must the two agree? | A: The interpretation is simply the transport's translation on the carrier contract, not a separate datum.; B: The interpretation is declared, must agree with the transport's translation on the carrier contract, and is listed among the declared inputs.; C: Keep the interpretation as a reading aid that enters no formal clause. | Option B | Left to the recommendation (evidence of the owner's intent: later lines 297, 299 and 305); it adds a condition to the representation clause (R); the owner can reverse it | B-06; audit 11, problem 5; ledger item B6 |
| R2.5 | When a contract leaves out admitted changes and no scope is stated, is the account unsettled, or does it fail because the exclusion is silent? | A: A missing scope means the target's admitted changes were not supplied, so the account is unsettled. Where they were supplied and some are left out without a stated scope, the exclusion is silent and the account fails non-vacuity.; B: No stated scope always leaves the account unsettled.; C: No stated scope means the claim covers every admitted change, so any omission fails, and the claim is refused when the admitted changes are unknown. | Option A | Left to the recommendation (evidence of the owner's intent: later lines 65 and 372; it is also the option this ledger recommends for item A3); the owner can reverse it | A-03; the text side of D-09; ledger item A3 |
| R2.6 | When a claim states an exclusion but gives no reason for it, does the account hold with the defect on record, stay unsettled, or fail? | A: The account holds at its stated scope. Whether the restriction is appropriate is a separate claim, unsettled until a reason is given and never certified by the semantics.; B: The account stays unsettled until a reason is supplied.; C: An exclusion without a reason makes the account fail. | Option A | Left to the recommendation (default: least change; the text's evidence points both ways); the owner can reverse it | A-05; the rest of D-09's text side; audit 11, problem 9 |
| R2.7 | Under a declared standard, when a pair fails and no contrast class contains it, is the standard met with the failure reported, failed, or unsettled? | A: The standard is met or not, class by class, as defined. Uncovered failures are reported and may never be cited as covered.; B: Any failure in the uncovered region fails the standard.; C: A failure in the uncovered region leaves the standard unsettled. | Option A | Left to the recommendation (evidence of the owner's intent: the definition at later line 388; the later text follows this ledger's recommendation on item B3, which the owner has not answered); the owner can reverse it | D-11 (its text side); ledger item B3 |
| R2.8 | Is the component that assigns each port part of an organization's data, may one component assign several ports, and may an edit read by a role comparison replace a component that assigns a port the edit does not set? | A: Assignment is part of the organization's data. Each port has at most one assigning component, and a component may assign several ports. Role comparisons read only edits that set every port assigned by each component they replace.; B: Each component assigns at most one port.; C: Leave the word undefined and claim no roles where a component assigns several ports. | Option A. As corrected in the repair round (rulings 1 and 2 of batch 2 below): the rule does not reach the definition of an input, and a role condition whose only edits it leaves unread is unknown, not failed | Left to the recommendation (evidence of the owner's intent: later lines 123 and 834); the owner can reverse it | N2-03 (the undefined word "assigns"; carried from batch 1) |
| R2.9 | Must the edit that witnesses non-circular dependence leave untouched the component that assigns the queried port, or need it only avoid setting that port? | A: The witnessing edit replaces no component that assigns a queried port.; B: Keep the current words, so only an edit that sets the queried port is excluded.; C: The witnessing edit replaces no component that touches a queried port at all. | Option A | Left to the recommendation (evidence of the owner's intent: later lines 370 and 727); the owner can reverse it | N2-01 (the block witness after batch 1's definition of setting a port; carried from batch 1) |
| R2.10 | Is structural non-restatement decided by a stated relational criterion, by a judgment read through the text's examples, or by the kernel's rule? | A: State a relational test for restatement, for example a clamp test limited to components that touch the queried port.; B: Make structural non-restatement a criticizable judgment read through the text's examples, and narrow the claim that every condition is relational so that it covers only the other conditions.; C: Adopt the kernel's strengthened rule as the meaning of the clause. | Option B | Left to the recommendation (default: least change; the evidence does not choose); it narrows the sentence that every condition of the account is relational; the owner can reverse it | D-04; ledger items A2, A5 and A6 |
| R2.11 | Is the expectation read on the simulation organization as a whole, as later line 319 says, or on its assembled active organization, so that every violation inside the history is designed error or malfunction? | A: Keep the expectation on the simulation organization as a whole, and claim that a violation inside the history is designed error or malfunction only for an organization with no component outside its active set and its background; such a violation is never surprise.; B: Read the expectation on the assembled active organization, which changes later line 319, so that the claim holds without the limit.; C: Keep later line 319 and require the selected transport's simulation organization to have no component outside its active set and its background. | Option A | Left to the recommendation (evidence of the owner's intent: later line 319; the owner's sentence at later line 323 points the other way, and option A changes least); raised in the repair round (ruling 4 of batch 2 below); the owner can reverse it | B-14, with R2.3 |
| R3.1 | For a claim that attributes an algorithm or organization to a physical system, are the decomposition and the admissible map class supplied by the physical module, declared by the claim, or split between the two? | A: Both are declared inputs of the claim; the physical module supplies only the physical facts a declared restriction may cite.; B: Both are supplied by the physical module for a mechanistic claim, and the claim may declare only a further restriction, before the verdict and equally for controls.; C: The decomposition is supplied as part of the physical organization, and the map class is declared by the claim, bounded by physical facts. | Option B, without a new outcome: a decomposition or class that the physical module has not supplied is a missing input, so the verdict is unsettled where it depends on it (ruling 1 of batch 3 below) | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | C-09, N3-05, X8 in part, X16 in part |
| R3.2 | When a second transport starts from the assembled source, do its subnetwork checks include the first target's assembly background, or does the assembled source keep the first target's background partition? | A: The second transport's checks on the assembled source include both background sets, so background compatibility does the work the text gives it, rejecting composites that would not be faithful.; B: The assembled source keeps the first target's partition, so background compatibility always holds and every pair of faithful transports composes, with an identity at every object. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | B-03, the identity clause of W3.3 (B-04), audit 11 problem 10 (notation), audit 11 problem 11 (identity) |
| R3.3 | Is a population stated or changed after the unseen result barred only when changed to obtain a verdict, or does it make a new claim at a new index, or must it be fixed before the result? | A: Keep the rule as it stands: the population is fixed when the claim is made, and the ban on changing it after the result turns on its purpose.; B: A rule of record: a population stated or changed after the unseen result makes a new claim at a new index, and the motive clause goes.; C: An underdetermination claim whose population was not fixed before the unseen result is unsettled. | Option B | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | B-11, B8, the timing half of expected question 2 |
| R3.4 | When a failure lies inside a transport's normal conditions but outside the physical organization's operating conditions, is it a malfunction, a limit, or each relative to its own subject? | A: Index each verdict by its subject: the transport's tracking failure is classified by its normal conditions and the physical organization's failure by its operating conditions.; B: The physical conditions take priority: a failure outside them is a limit whatever the transport's history.; C: The transport's conditions take priority for tracking failures, and the physical rule is confined to failures of physical tasks. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | B-09, C-08, audit 11 problem 7, expected question 3 |
| R3.5 | Should the theory state how a value tolerance measures closeness between relations and what bound composites meet, or treat this as part of a declared standard with no composition result beyond a declared modulus? | A: Develop a measure between relations, a rule across groupings and a composition bound like the one for graded standards.; B: The metric, the measure between relations and the rule across groupings belong to the declared standard, and no composition result is claimed beyond a declared modulus. | Option B | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | G-01 |
| R3.6 | Where members of a lineage design variants or retain them by criticism that represents the practice, is the lineage's provenance recorded layer by layer, made constructed, or left outside the lineage clause? | A: Layer by layer: designed variants are constructed for their designers, unrepresented retention is selection at the lineage, and represented retention is a construction owned by the critic.; B: Any represented critical retention makes the retained practice constructed and owned.; C: Leave it: the lineage clause covers only lineages without designed variants or represented retention, and the text says so. | Option A for designed variants and for retention that no member represents; for retention by represented criticism the text says only what Part IV's clauses give (ruling 8 of batch 3 below) | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | G-05, the remainder of B7 |
| R3.7 | In the two-layer episode, does the representation clause apply to a transport from the constructed simulation's organization to its content, which the derivation must then state, or to the existing transport from the primitive layer into the simulation, with the clause's arrow read the other way? | A: Keep the representation clause as it is; the episode names a transport from the simulation's organization to an organization of the two things, anchored in its persistence components, and the existing transport serves for the query and for accuracy.; B: Read the clause's transport from the represented organization to the carrier, so that the existing transport is the one named.; C: Take the content to be the simulation's own organization with the identity transport, letting directedness carry the link to the world. | Option A, with the finite check it needs: the transport it adds is stated and checked in the drafting, and if the check fails the closing claim is marked as not derived (ruling 2 of batch 3 below) | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | N3-04 point (b), whether the episode's closing claim is derived, with W3.7 |
| R4.1 | When a claim says a social factor matters, is that factor part of the question's target, so that a change to it is an admitted change in the contract? | A: The factor is a component or port of the target, a change to it is an edit in the contract, and a factor held fixed is declared background; the setting stays an index elsewhere.; B: The setting stays an index only, and a factor's mattering is shown by comparing the claim at two declared settings.; C: Leave it, and say the text does not decide where a setting's factors sit. | Option A; a port factor held fixed is marked as ruling 9 of batch 4 below says | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | A-12, the setting and the target, reach of the first disjunct of the social attack |
| R4.2 | Is the judgment that a component does not merely restate the answer a declared input of an account claim, so that an account missing it is unsettled exactly when its verdict depends on it? | A: List the judgment among the declared inputs and place it in the dependence order, so the completion rule reaches it; every positive account verdict in the text states it.; B: Keep the judgment outside the inputs, narrow the derivation that every predicate is defined, and say an account without the judgment has no verdict.; C: Reverse the earlier answer and decide restatement with a relational test like the strengthened mode's rule. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | N4-01, the judged clause, the entry for the account condition in the dependence order |
| R4.3 | When a participant keeps, by criticism that represents it, a candidate someone else prepared, does that retention give the item a provenance of its own? | A: A bare choice or retention gives no provenance: the item keeps what its preparation gave it, and is accidental where nothing prepared it, which the text says plainly.; B: Retention by represented criticism counts as preparing, so the chooser constructs and owns the item.; C: Leave the clauses and say the semantics does not class such an item. | Option A, drafted with its reach stated exactly (rulings 2 and 6 of batch 4 below) | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | N4-04, point on retention by criticism, register entry on a chosen contract |
| R4.4 | Should the license, scope and premise relations of standing, and the result and production-via relations of created knowledge, be defined, declared as inputs, or left undefined? | A: Define production-via as production whose active route passes through deployment of the account, and result as the contents the change's history produced; declare the four standing relations as inputs.; B: Declare all six as inputs.; C: Leave all six undefined and narrow the derivation that every predicate is defined. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | C-02, the undefined names, register entry on these names, ledger item on standing's names |
| R4.5 | Should receipts that share an upstream source be counted once by a rule, or should the text say that no verdict counts receipts? | A: Add a rule that leaves sharing an origin count once wherever a claim counts receipts.; B: Say that no verdict counts receipts and that shared origin is recorded for criticism. | Option B; the text names where it does require independence of origin (ruling 8 of batch 4 below) | Left to the recommendation (default: least change); the owner can reverse it | C-10, counting part, ledger item on shared origin |
| R4.6 | Is the repertoire that newness reads made of what the system could deploy at the claim's own setting? | A: Deployment, the repertoire and newness are read at the claim's declared setting, so a content used before only with outside help can be new when the system builds it alone.; B: The repertoire covers every setting, so such a content is not new. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | C-05, newness part |
| R4.7 | Is an added contrast that changes solutions but not the answer substantive, while a renamed duplicate and a pair that changes nothing are inert? | A: A removed difference counts only if it changes which candidates satisfy fidelity and the question; duplicates and no-op pairs are inert, invariance contrasts are substantive.; B: As A, and invariance contrasts are also inert.; C: Read the clause literally, so every addition is substantive. | Option A; the description of inert pairs is a sufficient condition only, it asks that the readings agree solution by solution, and no converse is claimed (rulings 5 and 12 of batch 4 below) | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | A-04, the undefined inert addition, C-01, invariance contrasts, padding exclusion of the question-finding attack, ledger item on the build check and padding |
| R4.8 | Must a constructed contract differ substantively from every prior contract available to the episode, rather than from one chosen as closest? | A: Test against each prior in the system's repertoire before the episode.; B: Closest means fewest differing pairs, with each tie tested.; C: The prior is a declared input of the witness. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | C-04, the closest prior |
| R4.9 | Are access to evidence, interpretation, responsibility, retrieval and correction extra conditions of created knowledge for an institution, or what its record must show? | A: They are what the record of the attribution must show; a record missing one leaves the verdict unsettled where it depends on it.; B: They are five further defined conjuncts for institutions.; C: Leave them and say they are named, not defined. | Option A as ruling 4 of batch 4 below reads it: the five organizations are stated with the boundary declaration and are not further conditions, because the option could not be drafted as worded | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | C-06, the institutional conditions |
| R4.10 | Should the text represent a question whose constraints are still open, or leave that open and say so? | A: Represent it as a contract-organization with several solutions, so closing a constraint can be a construction.; B: Say question-finding is represented once contract and query are fixed. | Option B | Left to the recommendation (default: least change); the owner can reverse it | register entry on open-constraint questions |
| R4.11 | Should problem-directed activity and recognized difficulty be tied to a question's obligations, or left in their ordinary sense and said to be so? | A: Tie them to addressing some question's obligations.; B: Say the words are read in their ordinary sense. | Option B, with the two judgments it leaves in ordinary words made declared inputs (ruling 3 of batch 4 below) | Left to the recommendation (default: least change); the owner can reverse it | register entry on the word problem |
| R4.12 | Should enabling be defined as usability under enabling conditions, with executions counted among the physical module's admitted processes? | A: Close it as the text's own reading of enabling conditions gives it.; B: Leave it and narrow the derivation that every predicate is defined. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | register entry on enabling and execution |
| R4.13 | Should the opening part's claim that question-finding is at least half of creativity be replaced by the body's structural claim? | A: Replace the quantity by the claim that finding and answering a question are on one footing.; B: Keep it and say it is not a measure. | Option A | Left to the recommendation (evidence of the owner's intent); the owner can reverse it | register entry on the quantity |
| R5.1 | How is an account whose answer moves only when it is overwritten to fail non-circular dependence when the overwritten component is not declared to assign the port the question reads? | 1: The restatement judgment decides such a case, so a checker answers unsettled until the judgment is stated.; 2: A rule a machine can check: every port a question reads must be assigned by a component, and a component may assign only ports its relation really constrains.; 3: Make the witness clause semantic: the witnessing edit replaces no component whose relation constrains a read port, whatever the assignment says. | Option 2, in the owner's words "A rule change first", as ruling 1 of the closing batch reads it | The owner (Decision 5) | H-01 of `semantics/audit/13_harness_audit_package/02_mapping.md`; FC-08; cases F01 to F03 of the outside test report |
| R5.2 | Against which pair is the change of answer under the witnessing edit measured, and must that pair be in the contract? | 1: Against the unedited pair at the same boundary, which must be in the contract.; 2: Against the unedited pair at the same boundary, in the contract or not.; 3: Against any pair of the contract at the same boundary. | Option 1 | Left to the recommendation (evidence of the owner's intent: the answer recorded for R1.1 reads role comparisons this way); the owner can reverse it | H-02 of the same report |
| R5.3 | Must a creative critical episode, which created knowledge reads, be a complete critical episode that also contains new content? | Yes: it has a recognized difficulty, a target available before its criticism, a conjectural objection and a content-sensitive response, and Derivation 10 states them.; No: created knowledge needs only new content connected to the inquiry, and no claim then reads the recognized-difficulty judgment. | Yes, in the owner's words "And yes to the second question", with the owner's qualification read as ruling 3 of the closing batch says | The owner (Decision 6) | FR-13; the part of FC-15 and of Derivation 10 that waited on it |
| R5.4 | What is the base of Attempt, the clause that a content is used to address a question, on which Derivation 6 rests? | A: A fact about the history, placed in the dependence order: the content is used on an active route of the episode in addressing the question, and nothing more is meant.; B: A declared input of the claim.; C: More than a fact of the history is meant, for example an aim the reasoner represents, and it gets a definition. | Option A | Left to the recommendation (default: least change; the final check's sceptic found that Derivation 6 holds on this reading); the owner can reverse it | FC-12; Derivation 6 |
| R5.5 | Where Parts IX and X speak of a represented input, objection, connection, organization or target, is the representation relation (R) meant, or the operational sense in which a represented target is carried as input to another process? | A: The operational sense wherever the text makes no claim under (R), said phrase by phrase, so that no phrase gains a dependence on declared map classes or interpretations.; B: (R) throughout, so that reason use and Build read declared map classes and interpretations. | Option A | Left to the recommendation (default: least change; the final check found that every representation claim the text makes is already bound to (R), and that Derivation 6 holds on the operational reading); the owner can reverse it | FR-08; the second half of the sceptic's verdict on Derivation 6 |
| R5.6 | Does the repertoire that newness reads consist of what the reasoner could deploy before the episode, so that a verdict of newness reads the inputs deployment needs for prior contents, and what makes a use respect nontrivial? | A: State what follows from the text as it stands: the repertoire is what the reasoner could deploy before the episode at the claim's setting, a verdict of newness is unsettled where it depends on a deployment input of a prior content that is not stated, and a nontrivial use respect is said by what the text already requires of a use task.; B: Read the repertoire without deployment: every content the reasoner held before the episode counts.; C: Make the repertoire a declared input of the claim. | Option A | Left to the recommendation (evidence: the answer recorded for R4.6 reads the repertoire as what the system could deploy at the claim's setting, and the owner's words in Decision 6, "relative to what the LLM already knows"); the owner can reverse it | FR-11 |
| R5.7 | The word usable is said of an argument's application, of a receipt and of a task: what makes a receipt usable, and does (K2) govern receipts? | A: Keep the three uses apart in the wording, leave a receipt's usability as the text now gives it, by what it excludes, and do not extend (K2) to receipts.; B: Extend (K2) to receipts.; C: Give receipts a positive condition of usability of their own. | Option A | Left to the recommendation (default: least change; no derivation reads the difference); the owner can reverse it | FR-10 |
| R5.8 | Must Part 0 itself say that some claims take stated inputs that are neither primitives, indices nor derived (the three declared judgments), or is Part 0 read with Part XIV's list? | A: Part 0 says it, in the theory's own voice.; B: Part 0 stays as it is and is read with Part XIV's list of declared inputs. | Option A | Left to the recommendation (it changes no claim of the body and removes a sentence that a reader of Part 0 alone would take to be false; it reverses the part of ruling 3 of batch 4 that kept draft lines 51 and 710 as they were); the owner can reverse it | FR-01 |
| R5.9 | Must Part 0's sentence that the semantics represents the finding of a question carry the limit Derivation 5 states, that a question whose constraints are still open is not represented? | A: Part 0 states the limit.; B: Part 0 stays as it is (ruling 11 of batch 4). | Option A | Left to the recommendation (it changes no claim of the body; it reverses the part of ruling 11 of batch 4 that left the sentence); the owner can reverse it | FR-03 |
| R5.10 | Must a pair that witnesses non-circular dependence leave the assembled candidate with solutions? | 1: Yes, the solutions at the witnessing pair are nonempty; a contrast whose whole point is that no solution remains is then no witness.; 2: No, and the declared judgment decides such cases; an edit that replaces a component by the empty relation then passes every checkable condition. | Option 1 | Left to the recommendation (the owner's Decision 5 asks for a rule a machine can check; ruling 7 of the closing batch); the owner can reverse it | The edit to the empty relation that the closing batch's drafter found against the rule of R5.1 |
| R5.11 | What connects an instance of origination (G) to the inquiry of the episode that contains it? | a: Its content is in the result of the episode's change.; b: The active route of its attempt reaches the episode's content-sensitive response.; c: Both. | Candidate a, unless the repair round finds that it adds a condition to (EK) (ruling 8 of the closing batch) | Left to the recommendation (default: least change; (EK) already requires that the content it names is in the result of the change); the owner can reverse it | FR-13, the part on what "connected to its inquiry" requires |
| R5.12 | Does the creative-episode class of Part XIV read a creative critical episode, as the owner's answer to R5.3 defines one? | Yes: the class then needs a complete critical episode and the stated judgment of a recognized difficulty.; No: the class keeps "an instance of (G) connected to a critical episode", and the name has two senses. | Yes | Left to the recommendation (evidence of the owner's intent: Decision 6; ruling 9 of the closing batch); the owner can reverse it | FR-13, the part on the class at draft line 720 |
| R5.13 | Does item (ii) of the constitutive conjecture of Part 0 name the declared judgment, now that Part 0 says positive account verdicts read stated judgments? | Yes: the conjecture changes.; No: it stays, read as a claim about transports, which the judgments do not check. | No | Left to the recommendation (default: least change; ruling 10 of the closing batch); the owner can reverse it | The sentence at draft line 37, raised by the closing batch's drafter |

### Batch 1: rulings made in the owner's place

The sceptic of a batch leaves some choices open, and a repair round cannot wait for the
owner (Decision 4). The session directing the work ruled on each by one rule: take the
option that the owner's own text and recorded decisions support best and, where they do not
decide, the option that changes least in what the theory claims. The files of batch 1 cite
these rulings by number. Each can be reversed by the owner; the amendment that carries a
ruling out is named, so a reversal shows what to redo.

| No. | Ruling in one plain sentence | Ground | Carried out by |
|---|---|---|---|
| 1 | Deleting a component does not set a port: a target set is a proper subset of the port's domain. | The later text lists deletion and setting as two operations (later line 123), and no recorded answer merges them. | 1.04 |
| 2 | In a role comparison the tested edit, the masker and every holding edit replace only the components that assign the ports they set. | The sceptic's cases show that the answers to R1.2 and the repair W1.2 need it: an edit that also changes a rule proves nothing about direction. | 1.07, 1.08, 1.42 |
| 3 | Only edits count towards an absent dependence; a fixed boundary may show a dependence but never its absence. | It is the reading of R1.2's answer that never reports a false absence. | 1.08 (no change made) |
| 4 | The rule for unknown parts is stated for roles only, and a part whose comparison the contract does not supply is unknown. | Batch 2 decides the wider rule together with later line 219; an earlier drafting note of the session, which asked for one wording for both, overreached and was withdrawn. | 1.09 |
| 5 | Every clause of a correspondence runs both ways, so that the inverse of a correspondence is a correspondence. | The text's own claims at later lines 158 and 170 (inverses, symmetry, a kind as an isomorphism class) must come out true. | 1.10, 1.26, 1.27 |
| 6 | The three displays of Derivation 11 receive the projections in this batch; the rest of that derivation waits for batch 3. | The design requires the draft to agree with itself after every batch. | 1.37 to 1.39 |
| 7 | The definition of the word "constrains" that the drafter added is dropped. | Nothing used it. | 1.14 |
| 8 | Part VI's restriction operation is fixed by its paragraph and is no longer a declared input. | An operation cannot be both fixed by the text and left to declare. | 1.19, 1.36 |
| 9 | Under the answer to R1.4, Derivation 2's kind conclusion needs background to make no difference on the model side only. | Within option C a claim is withdrawn no further than its proof needs. | 1.17, 1.31, 1.32 |
| 10 | The exclusions of Derivation 10 are stated for the extended contract alone, and by their rule, not by a list. | The recorded answer to R1.5 speaks of the extended contract. | 1.34, 1.35 |
| 11 | Derivation 10 says that its transport translates a displacement or velocity edit after the first step into a change of the persistence component's rule. | With the definition of setting a port (ruling 1), the derivation's faithfulness claim fails without it. | 1.40 |
| 12 | Where a repair needs a choice that no recorded answer or ruling covers, it is set out as a new question with options, and the least change is drafted. | Decision 4 asks for recommended answers to be drafted, not parked. | R1.6 |
| 13 | The edit of the second downstream condition sets w alone and replaces only the components that assign the ports it sets. | The same ground as ruling 2 and W1.2; it is question R1.6 in the table above. | 1.41, 1.09 |

One departure from the approved design: the design gives each batch one repair round and has
what still fails reported as open. In batch 1 the re-check found two faults still open in the
role definitions, both of the kind ruling 2 addresses. Because every later batch reads those
definitions and the owner reads only at the end, they were sent back once more, narrowly,
and re-checked once more. The second re-check passed both corrections.
It also found one more opening of the same kind, which neither earlier check had reached and
which was not sent back a third time: the text never says what a composite of two edits
sets, so a composite can still decide a direction verdict. It is listed below as open.

### Batch 1: what the sceptics found against the answers taken

No answer was shown to be wrong. These are the doubts and the consequences that reach
further than the answers say; the owner should weigh them before letting an answer stand.
The detail is in section 5 and the later sections of
`semantics/spec/05_revision/batch_1/04_verdicts.md` and in section 9 of
`semantics/spec/05_revision/batch_1/03_amendments.md`.

- **R1.1 (every pair a comparison reads must be in the contract).** No evidence in the text
  points the other way. One consequence: adding to a contract a single pair that sets w at a
  boundary whose unedited pair is missing turns a settled "downstream" into "unknown", so
  adding pairs can unsettle a role.
- **R1.2 (absence only when the contract has held every other port).** A boundary that fixes
  a masker can show a dependence but never counts towards its absence. Absence cannot be
  reached where another port has an infinite domain, a one-valued domain or no assigning
  component, so in Part VII's real-valued shadow example every dependence that no comparison
  shows is unknown. On the owner's intent, later line 146 speaks of "the masked role", which
  presupposes a known masker and leans towards the structural option B.
- **R1.3 (a role is settled where every way of settling its unknown parts agrees).** No
  evidence against it. It is stated for roles only; batch 2 answers the same question for the
  account's verdict, and R1.3 is reopened if that answer differs.
- **R1.4 (fidelity yields kinds only where declared background makes no difference).** True
  cases fall outside the scoped claims: in the analysis's one-port universe 26 faithful cases
  lie outside Derivation 1's corollary, and Derivation 2 does not cover true cases in which
  model-side background makes a difference. Attack C keeps the two-sided scope and is
  narrower than Derivation 2's claim. The later text's sentence that the background
  discipline is the same on both sides was its hint towards option B and now does no work.
- **R1.5 (the extended contract is closed under the exchange).** Which in-line edits are
  excluded depends on a range of velocities the text does not state; the exclusions are
  therefore named by their rule.
- **R1.6 (the edit of the second downstream condition sets w alone and changes nothing
  else).** Where every edit of a contract that sets w also sets another port or changes a
  rule, w comes out "not downstream", settled, even where it is downstream. That is a
  settled negative verdict reached because a comparison is missing, which the answer to R1.2
  treats as "unknown" for the first condition. The later text's own wording makes the
  second condition fail where the contract has no edit that sets w, which supports the
  settled verdict; an option that nobody drafted would make the condition unknown there.
- **Outside the five questions.** The list of declared inputs is one item shorter (ruling 8).
  A translation that is one-to-one on pairs but sends two edits to one edit is no longer a
  correspondence, and kind claims across it are not made (ruling 5). Derivation 10's
  translation does not send port-setting edits to port-setting edits, which nothing in the
  derivation needs (ruling 11).

### Batch 1: what is open after it

- **Composites of edits (finding A-09, amended in part).** The admitted edits are closed
  under a composition (later line 111), and nothing in the text relates what a composite sets
  or replaces to what its two edits set or replace. The role definitions compare composites
  in the masking comparison and in the condition for an absent dependence. The last re-check
  showed on the words of the draft that a composite which also sets the tested port makes an
  independent port "downstream", and that a composite which drops the setting of the other
  port makes a real dependence "absent", both settled (section 10 of
  `semantics/spec/05_revision/batch_1/04_verdicts.md`). The repair it proposes is small: each
  such composite sets exactly the ports its two edits set and replaces exactly the components
  they replace. Batch 2 is asked to make it. Until then the table of outcomes in
  `batch_1/03_amendments.md`, which calls A-09 amended, and point 6 of its section 9 say more
  than is true; `semantics/spec/05_revision/00_index.md` gives the outcome as it stands.
- **The word "assigns".** The definitions of setting a port, of an input and of an output
  rest on a component assigning a port, which the text never defines. If one component
  assigns two ports, an edit that sets one of them replaces the component and frees the
  other. No search of batch 1 reached such a case. Batch 2 is asked to settle it.
- **Two role clauses that no direction verdict reads.** The observation role reads its edit
  in the admitted edits and not in the contract, and does not require that edit to change
  only the reading; the input role admits an edit that also replaces other components.
  Batch 2 is asked to look at both.
- **Derivation 11.** Its displays carry the projections; its prose after them still names
  the model's solution set and not its projection. Batch 3 re-checks the derivation as a
  whole.

### Batch 2: rulings made in the owner's place

The rule is the one stated for batch 1: take the option that the owner's own text and
recorded decisions support best and, where they do not decide, the option that changes least
in what the theory claims. The files of batch 2 cite rulings 1 to 10 by number. Rulings 11
to 15 were made on the re-check, after the repair round, and no file of the batch cites
them. Each can be reversed by the owner.

| No. | Ruling in one plain sentence | Ground | Carried out by |
|---|---|---|---|
| 1 | The rule of R2.8 that leaves some edits unread applies to role comparisons and not to the definition of an input. | The recorded answer to R2.8 speaks of role comparisons only. | 2.03 |
| 2 | A role condition whose only edits that rule leaves unread is unknown, not failed. | The analysis gave "unknown" as the cost of option A, and the sceptic's cases show a settled wrong verdict otherwise. | 2.03 |
| 3 | The amendment that makes a claim over transports declare its map class stays; Derivation 10 declares the unrestricted class, and the other claims that declare no class are listed for the owner. | Determined repair W2.3, and the later text's own sentence at later line 356 that an undeclared map class leaves the assessment unsettled. | 2.11, 2.30; section 9, point 3 of the amendments file |
| 4 | The claim that a violation inside the history is designed error or malfunction is limited to a simulation organization with no component outside its active set and its background; the definition of the expectation is not changed. | Least change; the choice is question R2.11 in the table above. | 2.15 |
| 5 | The answer to R2.9 stays unless the text itself presents an account whose only witnesses replace the component that assigns a queried port and which cannot be kept by data the text's own words support; Derivation 10 says what its query reads. | Two agents left option A standing, so it is changed only if the owner's own text demands it; the search of the text found no such case. | 2.19, 2.33; section 9, point 5 of the amendments file |
| 6 | The sentence that each condition of an account is relational is narrowed at the head of Part V as it was in the clause itself, the invariance of the judgment is stated as a requirement, and the map class joins what (R) depends on; where the judgment stands among the declared inputs goes to batch 4. | The draft must agree with itself after every batch; group 9 of batch 4 covers the declared inputs and Derivation 6. | 2.20, 2.31, 2.32 |
| 7 | The scope of a contract is missing only when the target's admitted changes have not been supplied; the sentence on silent exclusions stays. | The recorded answer to R2.5. | 2.26 |
| 8 | For a role, "unknown" is one of the verdicts that the completion rule compares. | The words of the completion rule (draft line 714) decide it. | 2.34 |
| 9 | Three points are recorded and not repaired in batch 2: the input role reads the admitted edits and not the contract; what a composite sets outside the role comparisons; who supplies the map class in Part XII. | The first is the later text's own definition; the other two lie in parts that batch 3 re-checks. | section 9, point 9 of the amendments file |
| 10 | A script cited for a status must encode the words of the amendment and nothing stricter, and the table of outcomes gives what the repair round leaves. | A status that rests on a stricter encoding says more than was checked. | sections 4 and 5 of the amendments file; the four scripts named `b2r_` |
| 11 | Batch 2 gets no second correction: the one point that still fails, Derivation 10's closing claim, is carried to batch 3 as a determined repair, with three more points of the same derivation. | The repair is tied to the direction of the transport in (R), which batch 3 settles for the same derivation; a further round would take batch 2 past the stop at 2 million tokens; batch 3 builds on this draft and its sceptic checks the result. | carried to batch 3 |
| 12 | The representation claims of Parts IX to XIII and of Derivation 5 that declare neither a map class nor an interpretation go to batch 4, and the answers to R2.4 and W2.3 stay as recorded. | Group 9 of batch 4 covers the declared inputs. | carried to batch 4 |
| 13 | The four points of record that the re-check found in the amendments file are stated here and in the index, and the file is not edited again. | They change nothing in the draft, and an edit of the record alone would need a further agent run. | "what is open" below; the index |
| 14 | The two senses of the word "settled" go to batch 4. | Batch 4 re-reads Part XIV. | carried to batch 4 |
| 15 | R2.11 is entered as left to the recommendation, with the cost the re-check added to its option A. | Decision 4. | the table above |

Batch 2 had one repair round, as the design says. What its re-check still found failing was
not sent back (ruling 11).

One correction was made outside the repair round. The analysis of batch 2 called the answers
recorded for batch 1 "the owner's answers" and said that the owner had answered two items of
this ledger. Neither was so. The file was corrected before drafting, by thirteen exact
replacements of attributions and nothing else, and the batch script now tells every agent to
call an answer the owner's only where this ledger has the owner's words.

### Batch 2: what the sceptics found against the answers taken

No answer was shown to be wrong by a case that the text itself presents. Two answers cost
more than their analysis said (R2.8 and R2.9). One consequence claimed for R2.3 turned out
false and was limited (R2.11). For R2.5 the sceptic found words of the later text that the
analysis had not weighed. The detail is in sections 5 and 9 of
`semantics/spec/05_revision/batch_2/04_verdicts.md` and in section 9 of
`semantics/spec/05_revision/batch_2/03_amendments.md`.

- **R2.1 (a verdict is settled where every way of supplying the missing inputs agrees).** The
  rule reaches further than the analysis said. Every claim that ranges over transports and
  declares no map class is unsettled wherever its verdict depends on the class, and after
  R2.4 the same holds for a representation claim that states no interpretation. The text
  makes such claims in Parts IX to XIII and in Derivations 5 and 10.
- **R2.2 (a query is a reading of each solution, combined by an operation on sets).** The
  later text's definition of a query (later line 191) lets a query read the target's
  component structure. The answer gives no account of such a query, and the definition is
  evidence that such queries were meant to be asked. The analysis states this cost.
- **R2.3 (a violation is a wrong expectation at a pair of the declared contract).** A
  violation, and so surprise, is undefined wherever the system's query is not the query
  induced through its transport, so a system whose map merges states that the query tells
  apart can never be surprised. The claim that every violation inside the history is designed
  error or malfunction did not follow as the answer said; see R2.11.
- **R2.4 (the interpretation is declared and must agree with the transport's translation).**
  With the agreement required, the interpretation carries no information beyond the
  translation. The answer differs from option A only in listing the interpretation as an
  input and in failing a claim whose interpretation disagrees. Its cost appeared in the
  re-check: a representation claim that states no interpretation is unsettled, and
  Derivation 10 states none.
- **R2.5 (a missing scope leaves the account unsettled only when the admitted changes were
  not supplied).** The analysis said the answer would be shown wrong by a statement of the
  owner's that a scope is a declared input in its own right. The later text lists "the scope
  of a contract and what makes a restriction appropriate (Part III);" among the declared
  inputs (later line 712), and the analysis did not weigh it.
- **R2.6 (an exclusion without a reason leaves the account standing at its stated scope).**
  Once a reason is supplied, the claim that the restriction is appropriate still gets no
  verdict from the semantics, so "unsettled until a reason is given" names no state that
  follows.
- **R2.7 (a standard is met class by class).** A standard may be met while every pair of the
  uncovered region fails. The analysis states this.
- **R2.8 (one component may assign several ports).** No role can be established for a port
  whose assigning component assigns another port, whatever the contract holds: every edit
  that sets such a port alone replaces a component that assigns a port it does not set, so no
  role comparison reads it, and the role is unknown. The analysis had said that such roles
  were unknown only until the contract held more edits. In Derivation 10 this reaches the
  initial-state components, the persistence components of the constructed organization and
  its readout; no claim of the derivation reads a role of a port they assign. Option B of
  R2.8 (one port to a component) would avoid the cost.
- **R2.9 (the witnessing edit replaces no component that assigns a queried port).** An
  account whose only active commitment is the law that assigns the answer, with its input
  declared as assembly background, has no witness and fails non-circular dependence; with the
  same input declared active it passes. The verdict turns on that declaration. No example of
  the text has that form, and the repair round's search of the text found no account that
  the answer cannot keep; the two balances of Part VII (later line 451) keep a witness only
  on data the text supports but does not state. The amendments file sets three wordings side
  by side on six cases (its section 9, point 5). A narrower wording, under which the edit
  neither sets a queried port nor deletes its assigning component, would accept the one-law
  account with a background input. It would also let the restating case of later line 370
  pass the witness, and the bell beside the tide too when its contract holds a changed rule
  of the bell's component, which leaves both to the judgment of R2.10. The table's row for
  the bell says "fails" under the narrower wording; that holds only for a contract without
  such a rule.
- **R2.10 (structural non-restatement is a judgment read through the text's examples).**
  Derivation 6, the sentences that everything else is derived (later lines 53 and 710) and
  the entry for (E) in the dependence order do not yet allow for a judged clause. Where no
  judgment has been made, the account has no verdict, because the judgment is not a declared
  input and the completion rule does not reach it. A judged clause is harder to bring to a
  decision on a new case than a relational test would be. Under the answer to R2.9 the
  judgment decides none of the text's own examples that the witness leaves open. The later
  text's own sentence at later line 362 called every conjunct relational, which leans against
  this answer. Batch 4 takes up the drafter's three options: list the judgment among the
  declared inputs, narrow Derivation 6, or reverse R2.10.
- **R2.11 (the expectation stays on the simulation organization as a whole).** For a
  simulation organization with an idle wrong part, a violation inside the history has no
  classification. No case in the text meets the limit by a stated fact: neither Derivation 4
  nor Derivation 10 says whether its simulation organization has a component outside its
  active set and its background. The later text's own sentence at later line 323 makes the
  claim without a limit, which option B would keep.

### Batch 2: what is open after it

- **Derivation 10's closing claim (still fails).** The re-check could not confirm that
  explanatory knowledge is derived in the episode. Deployment needs a representation, the
  representation clause now requires a declared interpretation that agrees with the
  transport's translation (R2.4), and the derivation states no interpretation, so the
  representation is unsettled under the completion rule. The repair is determined: the
  derivation states that the interpretation of its representation claim is the translation of
  its transport on that transport's contract. It is carried to batch 3 together with three
  points of the same derivation. The representation clause reads a transport from the
  carrier's organization to the content, while the derivation's transport runs the other way,
  and the derivation does not say which transport the clause is applied to. The constructed
  organization now has occupancy ports, so its transport is faithful at the occlusion only if
  it translates an occlusion into the matching edit of the readout, which the derivation does
  not say. And the derivation does not say whether an occlusion hides its cell at every step.
- **Four places where batch 2's amendments file says more than the re-check confirmed
  (ruling 13).** Section 4 of `batch_2/03_amendments.md` says that the closing claim above
  holds. The table of its section 5 gives D-04 and B-14 as "amended"; the outcomes are
  "amended in part" and "amended for the limited case", as the index gives them. Its section
  9, point 3, lists the claims that declare no map class and does not say that the same holds
  for claims that state no interpretation. The table of its section 9, point 5, does not say
  which contract the row for the bell uses (see R2.9 above).
- **Representation claims that declare no map class or no interpretation.** Later lines 508,
  516 to 522, 549, 553, 610, 675 and 802 make or use a representation claim without either.
  Most are definitions, which are relative to what a claim declares; Derivation 5 makes
  specific claims. Carried to batch 4.
- **The judged clause.** See R2.10 above. Carried to batch 4.
- **Composites outside the role comparisons.** What a composite of two edits sets and
  replaces is now fixed for the composites that role comparisons read (amendments 2.04 and
  2.05), which closes finding A-09. Correspondences, the port-setting clause of the kind
  relation, the corollary of Derivation 3 and the compositions in Derivation 10 read
  composites of which nothing is said. Carried to batch 3.
- **Who supplies the map class.** In Part XII "the physical module supplies the decomposition
  and the admissible map class" (later line 638); in the draft's Part IV the claim declares
  it. The difference was already in the later text. Carried to batch 3.
- **Part IV.** Amendment 2.10 removed the words "on the stated scope" from the translation at
  later line 246, in a part that batch 3 re-checks as a whole.
- **The word "settled".** In the role definitions it means "not unknown"; in the completion
  rule a role that is unknown under every way of supplying the inputs has a settled verdict,
  unknown. No verdict differs. Carried to batch 4.
- **The input role.** It reads the admitted edits, as the later text defines it, while every
  role comparison and the observation role read the contract. Left as it is.
- **What became of the points batch 1 left for batch 2.** The composites in role comparisons
  and the word "assigns" are settled (amendments 2.01 to 2.05, question R2.8). The
  observation and input clauses are confined to one component (amendments 2.02 and 2.06).
  Derivation 11 still waits for batch 3.
- **Cost.** Batch 2 used 1,718,688 agent tokens: analysis and code runs 512,418; the
  correction of the analysis 96,459; drafting and the sceptic 530,849; the repair round and
  its re-check 578,962.

### Batch 3: rulings made in the owner's place

The rule is the one stated for batch 1: take the option that the owner's own text and
recorded decisions support best and, where they do not decide, the option that changes least
in what the theory claims. Rulings 1 to 4 were made on the analysis, before the drafting,
and rulings 5 to 16 on the sceptic's verdicts, before the repair round; the files of batch 3
cite them by number. Rulings 17 to 20 were made on the re-check, after the repair round, and
no file of the batch cites them. With rulings 1 to 4, the two-layer episode
(Derivation 10) was added to the derivations that batch 3 re-derives, because the points
carried from batch 2 lie in it. Each ruling can be reversed by the owner.

| No. | Ruling in one plain sentence | Ground | Carried out by |
|---|---|---|---|
| 1 | Option B of R3.1 is drafted without a new outcome: where the physical module has supplied no decomposition or map class for a mechanistic claim, that is a missing input and the verdict is unsettled where it depends on it; the text gains no outcome "no verdict". | The draft already calls an undeclared class a missing input for a mechanistic claim (amendment 2.11, draft line 248), and the completion rule already counts inputs that are supplied and not declared (a component relation, the target's admitted changes; draft line 714). A third outcome would change more in what the theory claims. | 3.14, 3.16 |
| 2 | Option A of R3.7 is drafted only with the finite check it needs: the drafting states the transport from the simulation's organization to an organization of the two things and checks by script that it is faithful on its contract; if the check fails or cannot be made, the amended text says that the episode's closing claim is not derived, and the point stays open. | The analysis left the check unmade and named its failure as what would block the option. | 3.21; the script `b3d_episode_transports.py`, whose check passed |
| 3 | Two points carried from batch 2 get no amendment in batch 3: composites of edits outside the role comparisons, and the translation at later line 246 after amendment 2.10. The part of the first that lies in Part II (the correspondences and the port-setting clause of the kind relation) goes on the watch list of the final check. | The analysis found that every use of a composite in batch 3's parts is a hypothesis or a stated effect, and that the translation is total on the source's values, which fidelity already assumes; it did not re-check Part II. | no amendment; the watch list of the final check |
| 4 | The paragraph on normal conditions stays where it is. | The analysis calls the move optional and says that it changes no statement; moving the paragraph would shift lines for no gain. | no amendment |
| 5 | Part 0's sentence on the category refers to the objects and arrows that Derivation 11 types, and does not restate the restrictions. | Part 0 says that it states nothing the body does not state more exactly; of the sceptic's two corrections this one cannot drift from the body. | 3.01 |
| 6 | The clause that makes claims over transports declare their map class excludes the mechanistic claim in its own words and keeps the representation claim among those that declare; no sentence about the representation claim is added to Part XII. | The answer recorded for R2.1 (amendment 2.11) names the representation claim among the claims that declare their class. | 3.03; section 9, item 4 of the amendments file |
| 7 | The port set of an assembled source is defined after the list of the composite's translations, with a letter of its own. | The sceptic's correction; no choice. | 3.04 |
| 8 | In a mixed lineage the retained practice's provenance is indexed at the lineage, and retention by represented criticism is not called a construction owned by the critic: it is not selection at the lineage, it is constructed only where an episode's construction witness prepares the retained variant, and otherwise the paragraph assigns no provenance that Part IV's clauses do not give. | Part IV's constructed clause needs a construction witness that prepares the transport (draft line 264), and a critic who retains a variant does not prepare it; widening that clause is a change no recorded answer makes. | 3.11; section 9, item 5 of the amendments file |
| 9 | The sentence on controls speaks of the class the claim ranges over. | The sceptic's correction; no choice. | 3.14 |
| 10 | The list of inputs that Derivation 8 transports is marked as examples and names the obligations of a repair. | The sceptic allows either; both together leave nothing that reads as a closed list. | 3.18 |
| 11 | The category part of Derivation 11's proof gains the two short steps the sceptic names. | The sceptic's correction; no choice. | 3.26 |
| 12 | The two-layer episode states how its transport translates a displacement or velocity edit at the first step, checked by script, in the same round. | The derivation claims fidelity on a contract that contains such edits; the repair is of the kind already made for the occlusion. | 3.20; the script `b3r_first_step_translation.py` |
| 13 | The two sentences of Part XIV that place malfunction and limit name the physical organization's verdicts beside the tracking verdicts. | It follows the answer recorded for R3.4 and changes no verdict. | 3.27, 3.28 |
| 14 | Option A of R3.2 stays although the category is smaller than the later text's sentence suggests; the consequences are stated for the owner and no amendment changes. | Later lines 254, 860 and 879 give assembly background a part in composition that only option A lets it play, and later line 862 claims the category for transports that satisfy the conditions. | no amendment; section 9, item 2 of the amendments file |
| 15 | Option A of R3.7 stays as drafted although the transport it adds is close to an isomorphism in the episode. | The fidelity condition of the representation clause is not empty in general; in the episode the link to the primitive layer is carried by directedness and accuracy, as the text has it. | no amendment; section 9, item 1 of the amendments file |
| 16 | The remaining doubts change no amendment: the consequence of R3.3 for lineages is stated for the owner, and the table of outcomes and the list of what is sent back are brought into line. | No recorded answer is contradicted by them. | sections 5 and 9 (items 6 and 8) of the amendments file |
| 17 | The doubt that the re-check raised about ruling 8 changes nothing in batch 3 and goes to batch 4 with the open questions on provenance in a lineage: the sentence gives a designed variant constructed provenance without the construction witness that it requires for retention by represented criticism. | Batch 3 has had its one repair round, and the lineage paragraph lies in Part XI, which batch 4 re-reads. | carried to batch 4 |
| 18 | Two consequences of batch 3's answers that reach parts batch 4 re-reads go to batch 4: the sentence of Part XIV that a sketch's transport factors under the composition conditions (after R3.2), and whether a representation claim is, for Part XII, a claim that attributes an organization to a physical system (after R3.1). | Part XIV and the representation claims of Parts IX to XIII are among batch 4's parts. | carried to batch 4 |
| 19 | The re-check's script that checks the wording of the draft reads the draft of its own round from a working folder that the repository does not hold; it is kept as a record and not changed. | That draft is, byte for byte, the draft as batch 3 leaves it, and a change to the script alone would need a further agent run. | "what is open" below |
| 20 | The two-layer episode (Derivation 10) is added to what batch 4 re-derives, for the steps that read deployment, building, newness, (G), (P) and (EK), wherever batch 4 amends a definition that those steps read. | Batch 3 derived the episode's closing claim on the definitions of Parts X and XI as they stand, and batch 4 re-reads those parts. | carried to batch 4 |

Batch 3 had one repair round, as the design says. Its re-check found every faulted point
repaired and no new fault, so nothing was sent back.

### Batch 3: what the sceptics found against the answers taken

No answer was shown to be wrong by a case that the text itself presents. One answer costs
much more than its analysis said (R3.2). One was narrowed after the sceptic showed that a
clause it leaned on does not hold (R3.6, ruling 8). One adds less than its analysis said
(R3.7). The detail is in sections 5 and 9 of
`semantics/spec/05_revision/batch_3/04_verdicts.md` and in section 9 of
`semantics/spec/05_revision/batch_3/03_amendments.md`.

- **R3.1 (for a mechanistic claim the physical module supplies the decomposition and the map
  class).** A representation claim reads an organization that the physical module supplies
  (later line 313) and still declares the class of its own transports (draft line 248). Part
  XII does not say whether a representation claim is a claim that attributes an algorithm or
  organization to a physical system (draft line 638). If it is one, the two lines place it on
  opposite sides. The difference is older than this answer, but the answer makes the two
  placements opposite. Ruling 6 keeps the representation claim among the claims that declare
  their class and adds no sentence to Part XII. Carried to batch 4 (ruling 18).
- **R3.2 (the checks of a second transport include both background sets of the first
  target).** Four consequences that the analysis did not state.
  - The category needs one more condition on its objects: every port lies in some
    component's footprint. An organization with a port in no footprint has no identity
    transport.
  - Its arrows are only the transports onto all of the target's components outside its
    declared background. A sketch's transport onto fewer components is not an arrow, although
    Derivation 11 still applies to it.
  - Part II names inputs and readouts as the usual assembly background (draft line 127), and
    an organization whose input or readout constrains another of its components is not an
    object. The constructed simulation of Derivation 10 is such an organization, and
    background compatibility fails for the episode's transport into it followed by the
    transport that its representation claim names. Nothing in the episode composes those two,
    so the episode stands, but "a faithful model of a faithful model is a faithful model" is
    not claimed for the text's own two transports.
  - The sentence of Part XIV that a sketch's transport factors under the composition
    conditions (draft line 716) holds only where background compatibility does. Carried to
    batch 4 (ruling 18).

  The first sceptic counts the third consequence as the strongest sign that the owner, who
  built the simulation with a readout in assembly background and states the category without
  condition (later line 862), may have meant option B. Ruling 14 keeps option A, because
  later lines 254, 860 and 879 give assembly background a part in composition that only
  option A lets it play. Under option B, as the analysis describes it, background
  compatibility always holds and every pair of faithful transports composes.
- **R3.3 (a population stated or changed after the unseen result makes a new claim at a new
  index).** Nothing was found against it. One consequence: the population of a lineage is
  almost always stated after the results it explains, so almost every underdetermination
  claim about a lineage is a claim made after the result. The rule bars none of them and
  dates all of them.
- **R3.4 (a verdict of malfunction or limit is indexed by its subject).** Nothing was found
  against it. Two sentences of Part XIV restated the verdicts for one subject only;
  amendments 3.27 and 3.28 now name both (ruling 13).
- **R3.5 (the value tolerance belongs to the declared standard).** Nothing was found.
- **R3.6 (provenance in a mixed lineage is recorded layer by layer).** As the analysis worded
  option A, a variant that one member designs and the lineage retains by comparisons no
  member represents received two provenances in one sentence, against Part IV's rule that a
  transport has exactly one (later line 258). Retention by represented criticism was also
  called a construction owned by the critic, although Part IV's constructed clause needs a
  construction witness that prepares the transport (later line 264), and a critic who retains
  a variant does not prepare it. Ruling 8 narrowed the answer. The practice's selected
  provenance is placed at the lineage, and retention by represented criticism is said only to
  be not selection at the lineage; it is constructed only where an episode's construction
  witness prepares the retained variant. The re-check then raised a doubt about the ruling
  itself: the same sentence gives a designed variant constructed provenance without that
  condition, so designers and critics are held to different conditions unless "design" is
  read as such an episode. Carried to batch 4 (ruling 17).
- **R3.7 (the representation clause stays, and the episode names a second transport, from the
  simulation's organization to an organization of the two things).** As drafted, that
  organization is a copy of the simulation's organization part by part, because explanatory
  knowledge reads the content as holding an account candidate, and the candidate needs the
  occupancy readout. The second transport is then an isomorphism and its fidelity check is
  close to trivial. The answer differs from option C (the simulation's own organization with
  the identity transport) only by a recoding, and the cost the analysis gave for option C
  falls on the answer taken too: for a carrier constructed in this way the fidelity condition
  of the representation clause does no work. The link between the simulation and the
  primitive layer is carried by directedness and by accuracy, as it would be under option C.
  Nothing in the owner's text was found that decides between the two (ruling 15).

### Batch 3: what is open after it

- **Provenance in a lineage.** Four points, all carried to batch 4 (ruling 17). Whether Part
  IV's rule that a transport has exactly one provenance (later line 258) is meant layer by
  layer, so that a designer's constructed provenance of a variant and the lineage's selected
  provenance of the practice can both stand. Whether a designer whose design episode comes
  before the comparisons is a member of the lineage's selection history. Which clause of Part
  IV gives the provenance of a practice that a critic retains by represented criticism
  without preparing it; the draft assigns none beyond what Part IV's clauses give. And the
  re-check's doubt about the designed layer, stated under R3.6 above.
- **Whether a representation claim is a mechanistic claim.** See R3.1 above. Carried to
  batch 4.
- **What the category is.** See R3.2 above. No amendment changes it; the owner may prefer
  option B. The sentence on a sketch's transport (draft line 716) is carried to batch 4.
- **Derivation 10.** Its closing claim is now derived under hypotheses that the text states:
  that the simulation and its second transport were built by an owned subhistory with a
  binding construction that held the primitive layer as a represented target, that the
  content is not in the prior repertoire, and that the stated obligation is repaired while
  the other is protected. The evidence for the two fidelity claims is a finite search and
  not a proof for every admitted change: each of the two transports is faithful at the 1,464
  pairs of the script's contract, of which 691 hold an edit at the first step. The script
  takes velocities from minus one to one, leaves the swap out, and composes at most two
  edits.
- **Derivation 11 and the category.** No proof was checked by machine. The searches cover
  binary ports, small organizations and anchors that expose all their ports; the argument for
  partly exposed anchors is by hand, and so are the two steps that amendment 3.26 adds to the
  proof (one of them agrees with a search of 5,544 transports).
- **A positive test of objectivity (X16).** The draft states the negative test only.
- **Graded composition.** The time index in graded composition (the rest of B1) and the
  measurability of fidelity sets for an uncountable contract were not checked.
- **Composites of edits in Part II outside the role comparisons.** On the watch list of the
  final check (ruling 3).
- **Batch 2's paragraph on missing inputs.** Amendment 3.16 adds one kind of missing input to
  the paragraph that amendment 2.34 wrote (draft line 714) and changes nothing else in it. A
  reader of batch 2's paragraph should read it in its batch 3 form.
- **The record.** The sections of `batch_3/04_verdicts.md` above its section 9 quote the
  draft as first drafted; five of their quotations differ from the draft as it stands, at the
  words the repair round changed. The re-check's script `sk_b3r_recheck_text.py` reads the
  draft of its round from a working folder outside the repository (ruling 19). One row of
  section 5 of the amendments file keeps quotation marks around a single term.
- **What became of the points batch 2 left for batch 3.** Derivation 10's closing claim and
  the three points of the same derivation are repaired (amendments 3.19 to 3.21, question
  R3.7). Who supplies the map class is settled by R3.1 (amendments 3.03, 3.08 and 3.14 to
  3.16). Derivation 11 is repaired (amendments 3.22 to 3.26). The composites outside the role
  comparisons and the translation at later line 246 get no amendment (ruling 3).
- **What the kernel would need.** `semantics/spec/05_revision/batch_3/05_harness_follow_up.md`
  lists seven items. The largest is a handler and a test for the composition of transports
  under the answer recorded for R3.2 (finding D-14); no code covers Derivation 11 today.
- **Cost.** Batch 3 used 1,353,265 agent tokens: analysis and code runs 376,739; drafting and
  the sceptic 520,818; the repair round and its re-check 455,708.

### Batch 4: rulings made in the owner's place

The rule is the one stated for batch 1: take the option that the owner's own text and
recorded decisions support best and, where they do not decide, the option that changes least
in what the theory claims. Rulings 1 and 2 were made on the analysis, before the drafting,
and rulings 3 to 11 on the sceptic's verdicts, before the repair round; the files of batch 4
cite them by number. Rulings 12 to 15 were made on the re-check, after the repair round, and
no file of the batch cites them. Each ruling can be reversed by the owner.

| No. | Ruling in one plain sentence | Ground | Carried out by |
|---|---|---|---|
| 1 | The analysis is taken as it stands although it read neither the stock-take reports, the research notes nor the book: no second analysis is run, the drafter and the sceptic read that material wherever a question or a repair of the batch turns on it, and the sceptic reports for each answer taken what the material shows for it and against it. | The rule of choice reads the owner's text and recorded decisions and then asks which option changes least, so the research and the book cannot choose an option; what they can do is count against an answer, and the owner must see that. A second analysis would cost about as much as the first for a reading the drafter and the sceptic are already told to make. | no amendment; section 9 of the amendments file and section 5 of the verdicts file report, answer by answer, what the research and the book show |
| 2 | Option A of R4.3 is drafted with its reach stated exactly: the amended text says which transport a bare choice or retention leaves without a provenance of its own, it keeps what the lineage paragraph already gives a member whose own episode prepares or reconstructs the variant, and where Part IV's clauses then give a practice kept by criticism that represents it less, at the lineage, than a practice kept by comparisons nobody represents, the drafter reports that consequence in plain words and does not soften it. | The analysis gives the option's cost as the word "accidental" and does not say what follows from it: an accidental transport makes nothing represent (draft line 311), while a selected one can be directed at a target (draft line 292). The owner should see the consequence as the clauses give it. | 4.06, 4.07, 4.08, 4.28, 4.29; section 9, item 1 of the amendments file |
| 3 | The two judgments that the answer to R4.11 leaves in ordinary words, that a representation is integrated into problem-directed activity and that an episode contains a recognized difficulty, become declared inputs of the claims that read them, listed in Part XIV and placed in the dependence order; neither phrase is defined, and Derivation 6 is not narrowed. | The sceptic showed that the definition of deployment kept a conjunct that is neither defined, an index nor a declared input, so that Derivation 6 was false as stated. Derivation 6, Part 0 (draft line 51) and draft line 710 are the owner's statement that everything else is derived, and the choice recorded as T-01 keeps it; narrowing the derivation would withdraw part of that statement, and a definition of the word (option A of R4.11, or the book's, Deutsch 2011, p. 191) changes more. The judgment of an account claim (R4.2) and the names of standing (R4.4) were treated the same way. | 4.20, 4.59, 4.62, 4.64, 4.65; section 9, item 4 of the amendments file |
| 4 | Option A of R4.9 is drafted so that it can apply: knowledge is attributed to an institution only by (EK) with the institution as the system under its declared boundary; the five organizations are stated with that boundary declaration and are not further conditions; an organization that is not stated leaves the attribution unsettled exactly where a conjunct of (EK) depends on it; one stated to be absent defeats the attribution only where a conjunct of (EK) fails without it; and the separate entry for a record in the list of declared inputs is withdrawn. | The sceptic showed that the clause as drafted could never apply, because no verdict read the record. The owner's sentence (later line 612) says the attribution specifies the five and calls them organizations; Decision 1 adds no institutional requirement; and the analysis's own test of the option is that an institution with no mechanism of correction can know when (EK) holds. | 4.31; 4.38 withdrawn; section 9, item 7 of the amendments file; one phrase is corrected by ruling 13 |
| 5 | Inertness stays defined through the candidates; the description by solutions becomes a sufficient condition only, restricted as the sceptic requires; the sentence that every other added pair is not inert is withdrawn, and the text says instead that an unchanged answer alone does not make a pair inert; the last sentence of the paragraph and clauses 3 and 4 are left as they are. | The recorded answer to R4.7 is the reading through candidates. The sceptic's two counterexamples refute the description and not the definition; the converse was not proved for composite edits, and no derivation or attack needs it. | 4.23, 4.53; section 9, items 2 and 3 of the amendments file; the condition is the one ruling 12 records |
| 6 | Where members keep by represented criticism a variant that a process of Part IV's kinds prepared, the practice has, at the lineage, the provenance that Part IV's clauses, read in order under the lineage's boundary, give it from the preparing process; the retention adds nothing; and where the clauses do not decide a case the text says so and assigns nothing. | Ruling 2 asked for the reach of R4.3's answer to be stated exactly, and the sceptic found this case unstated. A transport's provenance is determined by the process that produced it (draft line 258), and amendment 4.08 says a transport keeps the provenance its preparation gave it; the other reading would make a practice whose variants its members constructed represent nothing at the lineage, which no recorded answer says. | 4.29; section 9, item 1 of the amendments file |
| 7 | The list of declared inputs gains the inputs the sceptic found missing and any other that the text itself calls declared for a claim; the sentence that calls the list complete is withdrawn, and in its place the paragraph says that an input another Part names as declared for a claim is read by the completion rule as the listed ones are. | The completion rule (draft line 714) reads the list as closed, so an omitted input would escape it. One missed entry falsifies a claim of completeness, and no derivation needs that claim: Derivation 6 reads the dependence order. | 4.39, 4.64; section 9, item 9 of the amendments file |
| 8 | The sentence on shared origin keeps that no verdict counts receipts and that shared origin is recorded for criticism, loses the words that it changes no verdict, and names the places where the text itself requires independence of origin, the reliability leaf of a received claim among them. | The recorded answer to R4.5 is that nothing counts receipts, which stays true. The drafted clause said more than that answer and contradicted draft line 538. | 4.18, 4.61, 4.63; section 9, item 6 of the amendments file |
| 9 | A setting factor that is a port is held fixed by what Parts II and III already give: the component that assigns it declared as background, or, where no component assigns it, a contract whose stated scope admits no pair that changes it; no new marking is introduced. | Declared background consists of components (draft line 127), so the drafted sentence could not be met for a port. Each port is assigned by at most one component (draft line 111), and the owner's sentence that such a claim must admit a change or mark the factor as fixed background stays. | 4.04; section 9, item 8 of the amendments file |
| 10 | Amendments 4.13, 4.27, 4.32, 4.49 and 4.51 are corrected as the sceptic says; Derivation 10's closing paragraph follows the corrected definition of ProducesVia, and the sentence on a repair produced through use of an account (draft line 595) is tied to ProducesVia by a cross-reference. | The sceptic's corrections; no choice is open. The answer recorded for R4.4 defined ProducesVia from the sentence at draft line 595. | 4.13, 4.27, 4.32, 4.49, 4.51, 4.55, 4.60 |
| 11 | The small faults the sceptic names under amendments that stand (4.34, 4.40, 4.54) are corrected without changing a verdict; amendment 4.50 and Part 0's sentence on finding a question stay as they are; the table of outcomes and the list of what is sent back are brought into line, with the consequences the sceptic reports. | Amendment 4.50 uses the words of the recorded option, and Part 0's sentence already defines a question as its target, scope and query. No recorded answer is contradicted by the rest. | 4.34, 4.40, 4.54; sections 5 and 9 of the amendments file |
| 12 | The description of inert pairs asks that the query's readings at the added pair and at the matched pair agree solution by solution, where ruling 5 asked only that the two answers be equal. | The repair round found a renamed duplicate whose readings differ while its answers agree and which is not inert (case Q' of `b4r_inert_sufficient.py`). The re-check confirmed the case and searched every port map on a port of three values without finding a pair that meets the stronger condition and is not inert. The stronger condition entails the one ruling 5 worded, and the description is a sufficient condition only, so no verdict turns on which pairs it names. | 4.23 as the repair round left it |
| 13 | Two small corrections are made in the closing batch after the final check and not in a second repair round. At draft line 612 the attribution of knowledge to an institution is unsettled exactly where its verdict depends on the organization that is not stated, which are the words of the completion rule; the draft says where a conjunct of (EK) depends on it. At draft line 843 the contract of the carrier that amendment 4.55 renamed is written with the carrier's new letter. | The first phrase is ruling 4's own wording. The re-check showed that it and the completion rule (draft line 714) give different verdicts where one conjunct reads the unstated organization and another conjunct fails: the rule gives a settled negative verdict. Ruling 4 meant the rule of Part XIV and nothing beyond it, and the paragraph cites Part XIV. The second is a slip that the renaming left. The design gives a batch one repair round. | the closing batch after the final check |
| 14 | Five points that the repair round and the re-check name without faulting an amendment go to the final check: the explanatory contents and challenges of draft line 687 are not in the list of declared inputs; draft line 714 lists the kinds of verdict that the completion rule reaches and can be read as closed; Derivation 8 does not say of the two judgments of ruling 3 what draft line 362 says of the restatement judgment; Derivation 10's closing paragraph asserts deployability without naming the use task; and Part 0's sentence on its three inputs can be confused with the normative relation. | Each reads a paragraph that an earlier batch wrote, or that this batch changed only by the words its decision needed, and the final check reads the whole draft. | the watch list of the final check |
| 15 | The scripts of batch 4 that encode a reading the repair round withdrew, or that read the draft of their own round from a working folder that the repository does not hold, are kept as records and not changed. | Each still exits 0, section 4 of the amendments file marks the two superseded claims, and the draft that the repair round's and the re-check's scripts read is, byte for byte, the draft as batch 4 leaves it. A change to a script alone would need a further agent run. | "what is open" below |

Batch 4 had one repair round, as the design says. Its re-check found every faulted point
repaired. It raised one doubt about the wording of ruling 4 and found one slip of notation;
ruling 13 sends both to the closing batch.

### Batch 4: what the sceptics found against the answers taken

No answer was shown to be wrong by a case that the text itself presents. Two recommended
options could not be drafted soundly as the analysis worded them (R4.9 and R4.11). One needed
a stronger condition than its analysis gave (R4.7). One costs more than its analysis said
(R4.3). The first sceptic also read the stock-take reports and the book for each answer, as
ruling 1 asked. The detail is in section 5 of
`semantics/spec/05_revision/batch_4/04_verdicts.md` and in section 9 of
`semantics/spec/05_revision/batch_4/03_amendments.md`. Ids such as F1-7 or E2-11 are the ids
that the reports under `semantics/audit/09_revision_stocktake/` give their findings, and the
bracketed Marr tags are the ones those reports give; the book is Deutsch (2011), cited by
page.

- **R4.1 (a factor that a claim says matters is part of the question's target).** The
  analysis's evidence holds. One consequence it did not state: every account of such a
  question must be faithful to the factor's edits, so a claim that a social factor matters
  cannot be made of a target whose account models the factor coarsely. As drafted, a factor
  that is a port and is held fixed had no marking. Ruling 9 gives it one from Parts II and
  III, and declaring the assigning component background holds fixed every port that
  component assigns, not only the factor.
- **R4.2 (the judgment that a component does not merely restate the answer is a declared
  input).** The appropriateness of a scope is treated the same way (draft lines 213 and
  712). One consequence the analysis did not state: Attack A's defence against a table that
  encodes every response (draft line 727) now rests on a judgment that the claimant states
  and the semantics never checks. A critic who holds that the table's entries restate the
  answer reverses the verdict without any other condition failing.
- **R4.3 (a bare choice or retention gives no provenance).** This answer costs the most. A
  practice that members keep by criticism which represents it is accidental at the lineage in
  two cases: where its retained variants arose by unintended variation, and where they were
  prepared in an episode in which neither the practice nor its target was represented. An
  accidental transport makes nothing represent (draft line 311). A practice kept by
  comparisons that no member represents is selected, and it can represent if its retention
  depended on tracking (draft line 292). So in those two cases the criticized practice gets
  less at the lineage than the uncriticized one. In the other cases it is constructed or
  induced at the lineage (ruling 6), and each member who reconstructs the practice in an
  episode of their own still has constructed provenance. A further consequence: under
  amendment 4.07 a proposer paired with a separately written checker that represents its
  condition is not a selection process, so the programs it keeps have whatever provenance
  their generation gave them, and are accidental if it gave none (F2-15 [Marr:A]). The book counts
  against the answer where it calls a holder's choice of whether to enact an idea a further
  selection process (p. 379), and where it says of a joke created by variation and selection
  that its funniness was the result of human creativity (p. 373). It counts for the answer
  where it says that experiment and observation choose between existing theories and are not
  the source of new ones (p. 32), that the creation of new options is at the heart of
  decision-making (p. 341), and that evolution within one mind is not meme evolution
  (p. 394). F2-12 reports that the dispute between blind and sighted variation is unresolved.
  Option B would give the critic constructed provenance and remove the loss.
- **R4.4 (production through an account and its result are defined; the four relations of
  standing are declared inputs).** Draft line 595 already separates a repair produced through
  use of an account. As drafted, the route had only to pass through the carrier; under
  ruling 10 it runs through the carrier's representation of the content. Whether a license is
  social in constitution is contested (F2-2 [Marr:C]), and the answer leaves either source open
  (amendment 4.16). The owner defined neither Result nor ProducesVia, so both definitions are
  new.
- **R4.5 (no verdict counts receipts).** The drafted sentence said that shared origin changes
  no verdict. Draft line 538 contradicts that: a received leaf is usable only with a
  reliability leaf held independently of the received claim. Ruling 8 withdrew the words and
  had the text name where independence of origin is read. The research counts against
  leaving counting out: combining sources helps only where they are independent (F1-7 [Marr:C]), and
  whether an individual can discharge dependence on testimony is unresolved (F1-8 [Marr:C]). Option A
  would count receipts of one origin once wherever a claim counts receipts. X14 stays open.
- **R4.6 (deployment, the repertoire and newness are read at the claim's declared setting).**
  For it: draft lines 524 and 551, and the finding that a single reasoner can correct itself
  (F1-5 [Marr:A]). Against it: an assigned or imagined critic is weaker than an independent one
  (F1-4 [Marr:A]), and the field may decide what counts as new (F2-14 [Marr:C]), which the text already
  declines. Two consequences. Origin can be credited at a setting for a content first met
  with outside help. And a repertoire read at a setting, and with it newness, can rarely be
  certified for a machine, because novelty can be shown absent but not present (E2-11 [Marr:C]).
- **R4.7 (a difference counts only if it changes which candidates qualify).** The description
  by solutions that the drafter wrote called two pairs inert that are not: a pair that
  changes nothing at a boundary whose unedited pair is not in the contract, and a renamed
  duplicate under a query that reads the pair. Ruling 5 made the description a sufficient
  condition and withdrew its converse. The repair round then showed that equal answers do
  not suffice either, and the condition now asks for equal readings (ruling 12). It rests on
  an argument by hand and on finite searches with single edits. Two consequences the analysis
  did not state. Under the gate, clauses 3 and 4 do work only by changing the candidates, so
  a constructed question that differs from every prior contract only in its inquiry
  obligations or its target coupling is never substantive, although clause 4 names exactly
  those (draft line 570). And the audit's sceptic had read clause 3 literally, as met by any
  added pair; the answer reverses that reading, which is a choice and not a repair.
- **R4.8 (the test is against every prior contract in the repertoire).** Three consequences.
  A prior that already holds the constructed contract together with an inert duplicate
  defeats the construction, which is intended. Where the repertoire holds no contract, the
  test of draft line 565 is met with nothing to compare, and the owner's last sentence of
  draft line 572 names a prior that the test does not read. And a test against every prior
  needs the whole repertoire, which can rarely be certified for a machine (E2-11 [Marr:C]).
- **R4.9 (the five organizations of an institution).** The option could not be drafted as the
  analysis worded it. No conjunct of (EK) reads a record, so a record missing an organization
  could never leave a verdict unsettled. Ruling 4 drafted the option so that it applies.
  Under it an institution that meets (EK) and has no organization for correction is
  attributed knowledge. Against the option: the book says that the institutions of science
  are structured to expose theories to criticism and testing (p. 211); whether a group can
  know apart from its members is contested, and a collective-intelligence factor failed an
  independent replication (F1-16 [Marr:C]); and the baseline grades no capacity for correcting error
  (D4-28). For it: Decision 1. Option B would make the five organizations conditions of the
  attribution, which moves toward T-08, decided to stay.
- **R4.10 (a question whose constraints are still open is not represented).** The research
  identifies ill-defined problems with problems whose constraints are open (E2-2 [Marr:C]) and ties
  problem finding and the weaknesses of machine discovery to formulation (E2-3 [Marr:C], E2-4 [Marr:A]). So the
  case the answer leaves unrepresented is the central one in the research on problem
  finding. Part 0 still says that a question can be found as well as answered and that the
  semantics represents both (draft line 35). Ruling 11 leaves that sentence, because it
  defines a question as its target, scope and query.
- **R4.11 (the words for a problem keep their ordinary sense).** As drafted, the definition
  of deployment kept a conjunct that was neither defined, an index nor a declared input.
  Derivation 6 and Part 0's sentence that everything else is derived were then false as
  stated. Ruling 3 made the two judgments declared inputs. The book defines problems as
  conflicts between ideas (p. 191), and the owner may prefer a definition; it would change
  more of what the theory claims than the judgments do.
- **R4.12 (enabling is usability under enabling conditions).** Nothing was found for or
  against it.
- **R4.13 (Part 0's share of creativity is replaced by a claim of equal footing).** Problem
  finding predicts creativity reliably but weakly in a meta-analysis, and no study measures
  a share (E2-3 [Marr:C]), which agrees with removing the quantity. The answer removes words the owner
  wrote: that question-finding is at least half of creativity (later line 37).

### Batch 4: what is open after it

- **Two corrections for the closing batch.** The phrase at draft line 612 and the letter at
  draft line 843 (ruling 13).
- **Substantive question construction.** The owner's last sentence of draft line 572 and
  clauses 3 and 4 are unchanged (ruling 5). Three points follow. A question that differs from
  every prior only in its inquiry obligations or its target coupling meets no clause. An
  empty repertoire passes the test with nothing to compare. And no recorded answer covers a
  prior that is not in the repertoire, which is the case the owner's last sentence names. The
  sufficient condition for an inert pair is not proved for composite edits or for anchors
  that expose only some of their ports.
- **Provenance at the lineage.** Under the answer recorded for R4.3 a practice kept by
  represented criticism can represent nothing at the lineage in the two cases given above.
  The owner may prefer option B.
- **Institutions.** The text names one conjunct of (EK) that reads one of the five
  organizations: deployment reads the retrieval routes (draft line 652). It asserts no
  other. Correction is therefore no condition of institutional knowledge, which the book and
  two findings of the stock-take count against (R4.9 above).
- **Three judgments are now declared inputs.** That a component does not merely restate the
  answer, that a representation is integrated into problem-directed activity, and that an
  episode contains a recognized difficulty. Each is stated with its ground and can be
  criticized, and the semantics certifies none of them. Derivation 8 does not yet say of the
  second and third what draft line 362 says of the first (ruling 14).
- **The list of declared inputs.** It is no longer called complete. The explanatory contents
  and challenges of draft line 687 are not in it, and draft line 714's list of the kinds of
  verdict that the completion rule reaches can be read as closed (ruling 14).
- **Questions with open constraints.** They are not represented (R4.10).
- **What the batch adds that the owner did not write.** Definitions of Result and ProducesVia
  (R4.4) and of Enable and Exec (R4.12); the three judgments as declared inputs; the reading
  of newness at a setting (R4.6); and the removal of the share of creativity from Part 0
  (R4.13).
- **Shared origin and objectivity.** Whether receipts of one origin count once (X14) and a
  positive test of objectivity (X16) stay open.
- **The record.** The sections of `batch_4/04_verdicts.md` above its section 9 quote the
  draft as first drafted, and the draft as it stands differs from it at the words the repair
  round changed. Two claims in the drafter's scripts (`b4d_inert_prior_amended.py` and
  `b4d_reasoner_amended.py`) encode readings that the repair round withdrew; section 4 of the
  amendments file marks them as superseded by the scripts whose names begin `b4r_`. Three
  scripts read the draft of their own round from a working folder outside the repository
  (`sk_b4_text_checks.py`, `sk_b4r_recheck.py` and `b4r_text_checks.py`; the last takes the
  draft's path as an argument). Ruling 15 keeps all of them as they are.
- **What became of the points batch 3 left for batch 4.** Provenance in a lineage is repaired
  (amendments 4.06 to 4.08, 4.28 and 4.29; question R4.3). Whether a representation claim is
  a mechanistic claim needed no amendment: draft line 248 already places it among the claims
  that are not mechanistic. The sentence on a sketch's transport is made conditional on
  Derivation 11's conditions (amendment 4.40). Derivation 10's closing paragraph follows the
  definitions as batch 4 leaves them (amendments 4.54, 4.55 and 4.65).
- **What the kernel would need.** `semantics/spec/05_revision/batch_4/05_harness_follow_up.md`
  lists ten items. For eight of them the kernel has no code today. The largest is a
  construction witness that records each prior contract in the repertoire, with tests for
  inert and non-inert additions (finding D-13).
- **Cost.** Batch 4 used 1,329,783 agent tokens: the analysis 150,439; drafting and the
  sceptic 586,965; the repair round and its re-check 592,379. The four batches together used
  6,202,294.

### Final check (run on 2026-12-14)

Two readers read the whole draft, and a sceptic then judged what they rated serious. Their
files are in `semantics/spec/05_revision/final_check/`.

- **Derivations.** Derivations 1, 2, 3, 4, 5, 7, 8 and 9 hold. Derivations 6, 10 and 11 hold
  only with a condition the text does not state. The sceptic tried Derivations 2, 3 and 5
  again and confirmed them.
- **Serious and standing after the sceptic.** FC-11: the sufficient condition for an inert
  added pair fails whenever composition ties the added edit to edits already in the contract
  (draft lines 572 and 803). FC-15 and FR-21: Derivation 10's closing paragraph concludes (G)
  and (EK) from hypotheses that omit conjuncts those conclusions need (draft line 843).
  FR-13, which the sceptic raised to serious: the text does not say whether a creative
  critical episode is a complete critical episode. And Derivation 10 as a whole.
- **Other findings.** Sixteen in the formal core (FC-01 to FC-16) and twenty-two in the rest
  and the bookkeeping (FR-01 to FR-22), most of them moderate or minor.
- **Recorded answers.** Thirty-seven were checked. Three are carried out only in part: R4.2,
  R4.9 and R4.11.
- **What follows.** The closing batch that the design provides repairs what stands. Because
  serious points stand, the text is not put in place until that batch has run and its
  sceptic has passed the repairs (Decision 4, item Y1).
- **Cost.** 1,001,498 agent tokens, and 493,174 more for a first run that stopped at a usage
  limit before it wrote anything.

### Closing batch: rulings made in the owner's place, before the drafting

The rule is the one stated for batch 1. The files of the closing batch cite these rulings by
number. Each can be reversed by the owner.

| No. | Ruling in one plain sentence | Ground | Carried out by |
|---|---|---|---|
| 1 | The owner's answer to R5.1 chooses a rule a machine can check and does not fix its wording, so the rule is drafted to meet five requirements: (a) it also excludes the case where the component declared to assign the read port constrains it only weakly and another component fixes the answer, so the exclusion reaches every component that fixes or restricts a port the question reads and not only the declared assigner; (b) "constrains" is defined exactly, and the definition says over which pairs it is taken; (c) where the rule cannot decide a case, for example a component whose relation depends on the read port but removes no solution of the organization, or an answer fixed through a chain of components, the text says so and leaves the case to the restatement judgment, with the verdict unsettled where that judgment is not stated; (d) every example that the text itself calls an account is checked against the rule and stays an account, or the text says what it must declare to be one; (e) the rule is stated so that a check of the kind the kernel now makes, which finds the ports a relation depends on over the pairs of the contract, drops a component whose relation is the full relation and tests again, can decide it on a finite organization, without the text being bent to that code, and each difference between the rule and the code goes to the harness follow-up. | The owner's words in Decision 5. The session's reply to the owner of 2026-12-15 gave (a), (b) and (c) with their reasons, and the owner had said not to wait for an answer. The mapping's point H-01 gives the options. If this reading is wrong, the amendments that rest on R5.1 are redone. | Amendments 5.08, 5.17, 5.21, 5.22, 5.55, 5.56, 5.57, 5.62 and 5.63; the cases are in `closing_batch/scripts/cb_nc_rule.py` |
| 2 | Every point of the final check that needs a choice gets an answer by the rule of choice and a row in the table of questions (R5.2 and R5.4 to R5.9); none is left open for the owner's reading except FC-02, which is a consequence of the answers recorded for R1.2 and R2.8 and is recorded without a change to the text. | Decision 4 as read: each question that changes what the theory claims gets the recommended answer and is recorded with its options, so that the owner can overrule it. This replaces the session's working note of 2026-12-14, which would have left FR-08, FR-10 and FR-11 open. | The table of outcomes in section 5 of the amendments file: 56 rows, 51 amended and 5 that need no change, none left open; FC-02 is recorded there without a change to the text |
| 3 | The owner's qualification to Decision 6 adds no condition to the text in this batch: "relative to what the LLM already knows" is what newness already says (draft lines 559 to 565, R4.6, R5.6); for "can verify externally" the drafter reports where the draft already makes criticism and its response answer to something outside the reasoner and may add a sentence that points there; and if carrying out the owner's words would need a new condition, it is set out as a new question for the owner and not drafted. | The owner wrote "which I suppose is already assumed", which asks for a check and not for a change. A new condition on created knowledge would change what the theory claims with no answer that covers it. | No amendment; point 1 of section 9 of the amendments file lists the places where the draft already makes criticism answer to something outside the reasoner |

### Closing batch: rulings on the sceptic's verdicts, before the repair round

The sceptic let 46 of the drafter's 52 amendments stand, asked for a correction in 6, found that none
does not stand, and could not decide Derivation 10. The numbers continue those above.

| No. | Ruling in one plain sentence | Ground | Carried out by |
|---|---|---|---|
| 4 | The sceptic's verdicts file is taken as the sceptic's result, although its run was cut off by a restart of the machine before it returned; the structured form of its verdicts was extracted from the file by script. | The file was complete (eight sections, a verdict on each of the 52 amendments), its quotations check without a failure against the draft the sceptic built, its script runs, and the run's record shows that its last step was the repeat of the quotation check. If the sceptic meant to change something in its last seconds, that is lost; the re-check looks again at every faulted point. | Sections 1 to 8 of `closing_batch/04_verdicts.md`; nothing in the text |
| 5 | The six corrections the sceptic asks for (amendments 5.08, 5.22, 5.32, 5.40, 5.42 and 5.46) are made as the sceptic states them; for 5.08 the words are made true and a target set is not required to be nonempty, so the empty target set is not a question for the owner. | Each is the correction that changes least. Requiring a nonempty target set would change which edits set a port, and so the kinds of Part II, with no answer that covers it. | Amendments 5.08, 5.22, 5.32, 5.40, 5.42 and 5.46 as corrected in the repair round |
| 6 | In a creative critical episode the instance of (G) may be delimited anywhere within the episode, so that the instance (EK) itself names can be that instance; the drafted pin to the episode's end is withdrawn. | The owner's answer to R5.3 says that a creative critical episode is a complete critical episode and says nothing of where its instance of (G) is delimited. The pin narrowed (EK) with no answer that covers it; the sceptic shows the case. | Amendment 5.32 as corrected |
| 7 | New question R5.10, raised by the drafter: a witness of non-circular dependence must leave the assembled candidate with solutions at the witnessing pair (option 1). | The owner's Decision 5 asks for a rule a machine can check that excludes an answer that moves only when it is overwritten. The drafter found an edit that passes every checkable condition of the drafted rule (it replaces a component that neither assigns nor constrains a read port by the empty relation). Option 1 closes it by a checkable condition; option 2 would leave it to the declared judgment. The cost is that a contrast whose whole point is that no solution remains is no witness. | Amendment 5.56, with the cost named at Attack B by amendment 5.63 |
| 8 | New question R5.11, raised by the drafter: an instance of (G) is connected to an episode's inquiry by the candidate that adds no condition to (EK) beyond the conjuncts (EK) already states; on the session's reading that is candidate (a), that the content of the instance is in the episode's result. | Neither the owner's text nor a recorded answer decides, so the rule of choice takes what changes least in what the theory claims. (EK) already requires of the instance it names that its content is in the result of the change and that the repair is produced through it. The drafter recommended candidate (c), both conditions, for reasons that are not the rule of choice (it is what Derivation 10 shows). The owner may prefer (b) or (c). | Amendment 5.58 |
| 9 | New question R5.12, raised by the drafter: the creative-episode class of Part XIV reads a creative critical episode (yes). | The owner's Decision 6 gives the name one sense: a creative critical episode is a complete critical episode. A class of that name that read something weaker would be a second sense. The cost is that membership then needs a complete episode and the stated judgment that it contains a recognized difficulty. | Amendment 5.61 |
| 10 | New question R5.13, raised by the drafter: the constitutive conjecture of Part 0 (draft line 37) stays as it is. | Changing the conjecture changes what the theory claims, and no answer covers it. The sceptic found that it does not contradict Part 0's new sentence on stated judgments when it is read as a claim about transports, which the judgments do not check. The owner may want its item (ii) to name the judgment. | No amendment; point 5 of section 9 of the amendments file |
| 11 | The drafted rule is accepted where the drafter placed it, in non-circular dependence on the assembled candidate and not as a condition every organization must meet; and it is accepted that the rule decides by exclusion the case of a replaced component whose relation depends on a read port without removing a solution. | The sceptic accepts the placement: it changes less than a condition of well-formedness would, and it leaves the roles of FC-02 untouched. The owner can ask for the other placement. The second point is requirement (a) of ruling 1 carried through with the definition of "constrains" the drafter gave; the example in requirement (c) of ruling 1 was the session's and assumed a different definition. | No amendment; stated as a reading in sections 6 and 9 of the amendments file |
| 12 | The genuine accounts that the new rule fails are named in the text as exposed cases, where the text states what each load-bearing claim is exposed to (Attack B). | Part XV names its exposed cases, and the rule creates new ones: an account whose only contrast also replaces a component that constrains a read port without assigning it, an account that reads a port no component assigns, and an account whose assigner constrains its port at no pair of the contract. Stating them changes no claim. The owner plans to have the rule attacked, and the text should say where the rule is known to refuse a genuine account. | Amendments 5.62 and 5.63 |
| 13 | Derivation 10's closing paragraph states, as hypotheses, the declared contrasts under which each active route it asserts is read and the declared boundary and resource contract under which the constructing subhistory is owned. | The sceptic could not decide Derivation 10: by the final check's own standard for FR-21, a declared input that a conclusion reads and the paragraph does not state leaves (G) and (EK) unsettled. The repair is determined: state the inputs. | Amendment 5.64; the re-check found one hypothesis of it that reads inputs the paragraph does not state (ruling 18) |
| 14 | Five wording repairs the sceptic found are made and change no claim: the sentence that every conjunct of an account is a condition on how supplied relations behave under change names its exceptions exactly (draft lines 330 and 362); Part 0's description of selection agrees with the Selected clause (draft line 33); "represented criticism" outside Parts IX and X is given its sense (draft line 610, and Part XIII where the same word occurs); and the Constructed clause points to the definition of a target (draft line 264), which carries out the determined repair for FC-04. | Each is a restating sentence or a pointer that an amendment of this batch left behind or made inexact. None needs a choice. | Amendments 5.55 and 5.57 (draft lines 330 and 362), 5.53 (draft line 33), 5.59 and 5.60 (draft line 610 and Part XIII) and 5.54 (draft line 264) |
| 15 | After the repair round no row of the closing batch's table of outcomes reads "open: needs the owner": each such point has an answer by a ruling here, and what the owner may want to reverse is listed in one place. | Ruling 2 of the closing batch. The sceptic found four rows left open against it. | The table in section 5 of the amendments file as corrected, and section 9 of that file |
| 16 | The sceptic's doubts about the answers left to the recommendation change no answer; three consequences it found are recorded for the owner: under R5.4 every verdict of origination depends on stated contrasts; under R5.6 a content the reasoner held but could not deploy does not block newness, which the owner's words "what the LLM already knows" may not intend; under R5.7 no verdict of usability reads a receipt's evaluator provenance. | None of the doubts shows an answer to be wrong by the rule of choice. R5.6 follows the answer already recorded for R4.6 and the theory's own sense of knowing as deploying; the other reading (every content the reasoner held before the episode) is option B, and the owner's words bear on it directly, so it is put to the owner in the hand-over. | No amendment; point 8 of section 9 of the amendments file |
| 17 | The repair round models the rule on at least one candidate whose transport is not the identity and on a case where the answer ceases to be determined, since every case the drafter and the sceptic ran was a self-check. | The owner will have the rule attacked. Both the drafter and the sceptic list this as not checked, and the rule is stated on translated pairs. | Amendment 5.17 as corrected and amendment 5.56; the cases with a transport that is not the identity are in `closing_batch/scripts/cb_nc_rule.py` |

### Closing batch: the repair round, its re-check and a ruling after it

The repair round made 21 repairs. It corrected seven amendments (5.08, 5.17, 5.22, 5.32, 5.40,
5.42 and 5.46), added twelve (5.53 to 5.64) and corrected the tables of the amendments file.
The closing batch then has 64 amendments and the draft 232. The re-check found each of the 35
points that went to the repair round repaired, and it found two new faults of wording. The
number continues those above.

| No. | Ruling in one plain sentence | Ground | Carried out by |
|---|---|---|---|
| 18 | The two faults the re-check found stay open with the repairs the re-check gives for them, and there is no second repair round: (a) the closing paragraph of Derivation 10 (draft line 843, amendment 5.64) assumes that no content of the repertoire of the reasoner before the delimiter is a recoding of the new content, which reads the use tasks and integration judgments of earlier contents that the paragraph does not state, and the words "no content that \(s\) held before \(e_c\)" repair it; (b) Attack B (draft line 729, amendment 5.62) says "at no pair of the contract", and "constrains a port the query reads" with no set of pairs, where the rule at draft line 354 reads the translated pairs, and naming the translated pairs repairs it. | The design gives a batch one repair round. The re-check rates the first fault moderate to minor and the second minor, and each has a repair of wording that needs no decision. The owner has said that the rule of R5.1 will be attacked again (Decision 5) and that notes on the text will follow (Decision 4), so the text is revised again in any case, and both repairs are made then. The cost: until then the closing claim of Derivation 10 is unsettled, by the final check's standard for FR-21, where the reasoner already held a content that it could not deploy, and the sentence of Attack B is exact only for a candidate whose transport is the identity. | Not carried out in the text; both repairs are listed below under what is open |

### Closing batch: what the sceptic and the re-check found against the answers taken

No answer was shown to be wrong by a case that the text itself presents. The drafter found a
case against the rule of R5.1 as first drafted, which raised R5.10. The sceptic found
consequences of four answers that the record had not stated. The detail is in section 5 and
section 9 of `semantics/spec/05_revision/closing_batch/04_verdicts.md` and in section 9 of `semantics/spec/05_revision/closing_batch/03_amendments.md`.

- **R5.1 (the rule a machine can check; the owner's Decision 5).** As first drafted, the rule
  was passed by an edit that replaces a component by the empty relation, after which the
  answer "ceases to be determined" because no solution remains. The answer taken for R5.10
  closes that case. The rule has costs, and the text now names them at Attack B (draft line
  729). It refuses a genuine account whose only contrast also replaces a component that
  constrains a port the query reads without assigning it, one whose query reads a port that no
  component assigns, one with a component that assigns a port it constrains at no pair, and one
  whose only contrast leaves no solution. The rule reads each component's own relation. Where a
  replaced component fixes a port from which a read port follows only through other
  components, the rule does not exclude the pair, and the case is left to the judgment of
  structural non-restatement, so the account is unsettled there until the judgment is stated
  (ruling 1 (c)). The rule also reads each candidate's own translation of an edit, so two
  faithful candidates of one target can differ under it. Neither the drafter, the sceptic nor
  the re-check claims that no other construction passes the rule.
- **R5.2 (the change of answer is measured against the unedited pair of the same boundary).**
  Nothing was found against it.
- **R5.3 (a creative critical episode is a complete critical episode; the owner's Decision
  6).** The drafter had pinned the instance of (G) to the end of the episode, which the
  owner's answer does not say; ruling 6 withdrew the pin. Of the owner's qualification,
  "relative to what the LLM already knows" is what newness says, with the doubt recorded under
  R5.6 below. For "can verify externally" no condition was added (ruling 3). Point 1 of section
  9 of the amendments file lists seven places where the draft already makes criticism and its
  response answer to something outside the reasoner, and says that an obligation to check the
  response against something outside the reasoner would be a new condition on created
  knowledge that needs the owner's answer.
- **R5.4 (Attempt reads an active route).** A consequence the record had not stated: an
  active route is read under declared contrasts, so every verdict of (G) depends on stated
  contrasts and is unsettled without them. Derivation 10 now states its contrasts (amendment
  5.64).
- **R5.5 ("represented" has its operational sense in Parts IX and X).** Part XI's
  "represented criticism" and Part XIII's uses lay outside the amended sentence. Amendments
  5.59 and 5.60 give them the same sense.
- **R5.6 (the repertoire that newness reads is what the reasoner could deploy).** The
  sceptic's doubt: under this answer a content that the reasoner held but could not deploy,
  for want of a faithful directed transport, an integration judgment or a nontrivial use task,
  does not block newness, so something the reasoner already knew in the ordinary sense can
  count as new. The owner's words on R5.3, "relative to what the LLM already knows", may sit
  closer to the other option, every content the reasoner held before the episode. The answer
  is unchanged (ruling 16), and the doubt is put to the owner with the text.
- **R5.7 (a receipt is usable unless an exclusion applies).** A consequence not stated before:
  no verdict of usability reads a receipt's evaluator provenance, although it is a declared
  input.
- **R5.8 (Part 0 says that some claims take stated judgments).** The constitutive conjecture
  at draft line 37 still says that transports are checked by change-fidelity alone. On the
  reading that the judgments check accounts and not transports the two agree, and R5.13
  records that reading.
- **R5.9 (Part 0 states the limit of Derivation 5).** Nothing was found against it.
- **R5.10 (a witness leaves the assembled candidate with a solution).** Its cost is that a
  genuine account whose only contrast is a change under which no solution remains fails.
  Attack B names that case. No example that the text calls an account, no derivation and no
  attack needed such a contrast.
- **R5.11 (an instance of (G) is connected to an episode's inquiry when its content is in the
  episode's result).** Wherever the origin that (EK) names lies within the episode, this adds
  nothing to the conjuncts (EK) already states. The drafter had recommended the stronger
  candidate, that the instance's active route also reaches the episode's content-sensitive
  response; Derivation 10 meets every candidate.
- **R5.12 (the creative-episode class reads a creative critical episode).** Its cost is that
  membership of the class needs a complete critical episode and the stated judgment that the
  episode contains a recognized difficulty.
- **R5.13 (the constitutive conjecture stays).** The reading holds: its item (ii) speaks of
  transports, which the stated judgments do not check.

### Closing batch: what is open after it

- **Two faults of wording (ruling 18).** Derivation 10's closing paragraph (draft line 843):
  replace the hypothesis on the repertoire by "no content that \(s\) held before \(e_c\)".
  Attack B (draft line 729): name the translated pairs, as the rule at draft line 354 does.
- **Two points the repair round reports and did not repair.** The chain case of non-circular
  dependence is left to the judgment of structural non-restatement by design, and a replacing
  relation that has not been supplied leaves the verdict unsettled. Derivation 10 does not
  state the states at which the repair and the deployment are read, nor whether the extended
  contract contains the unedited pair of each boundary.
- **The serious points of the final check.** FC-11 (amendments 5.30 and 5.47), FC-15 (5.31,
  5.32, 5.52 and 5.64), FR-21 (5.52 and 5.64), FR-13 (5.32, 5.43, 5.52, 5.58 and 5.61) and
  Derivation 10 (5.50, 5.51, 5.52 and 5.64) are each amended, and the re-check passes each
  repair. Fault (a) of ruling 18 is what remains of Derivation 10.
- **What the owner may want to reverse.** The answers to R5.2 and R5.4 to R5.13 were left to
  the recommendation. Three rulings also read the owner's words: ruling 1 (what the rule must
  do), ruling 3 (no condition is added for "can verify externally") and ruling 11 (the rule is
  a condition of non-circular dependence and not of every organization). Section 9 of the
  amendments file gives each with its options and its cost.
- **The rule is expected to be attacked again.** The owner's Decision 5 says so. The rule's
  cases were modelled by the drafter, the sceptic, the repair round and the re-check; no one
  outside the batch has attacked it as it now stands in the text.
- **The record.** Sections 1 to 8 of the verdicts file quote the draft as first drafted, and
  the draft as it stands differs at the words the repair round changed. The sceptic's script
  `scripts/sceptic/sk_cb_checks.py` still encodes the withdrawn pin of amendment 5.32 and the
  conflict of amendment 5.08 as they stood before the repair round; it is kept as a record.
- **What the kernel would need.** `semantics/spec/05_revision/closing_batch/05_harness_follow_up.md`
  lists seven items. Neither mode of the kernel has the assignment of ports to components, the
  failure for a read port with no assigner, the exclusion of a witness that replaces a
  component constraining a read port, or the unsettled verdict for the chain case.
- **Cost.** The closing batch used 904,486 agent tokens: drafting 324,247; the sceptic
  127,701, whose run was cut off by a restart of the machine after it had written its file;
  the repair round and its re-check 452,538. The four batches, the final check and the closing
  batch together used 8,601,452.

### The canonical text is in place (2026-12-15)

Under Decision 4 (item Y1) the repaired text was put in place on 2026-12-15, after the closing
batch had run and its re-check had passed the repairs.

- **What was done.** The text that `semantics/claude_fable_semantics.md` held was moved,
  bytes unchanged, to `semantics/claude_fable_semantics_first_text.md` (SHA-256 begins
  `5a5bb9878bc4e2eb`). The revision draft
  (`semantics/spec/05_revision/draft/cfs_revision_draft.md`: the owner's later text with the
  232 amendments of batches 1 to 4 and the closing batch) was written to
  `semantics/claude_fable_semantics.md` under a plain header by
  `scripts/place_canonical_text.py`. From line 10 on the two files are the same line for
  line, so a draft line of the closing batch is that line of the canonical text. The text
  carries no history of versions. The later text keeps its path.
- **What "the baseline" means in earlier files.** Every file written before the placing that
  cites `semantics/claude_fable_semantics.md` by line, or calls it the baseline, means the
  first text. Those files are not rewritten. This holds for sections 1 to 7 of this ledger
  and for everything in section 8 above this entry.
- **How the text changes from here.** The canonical file is generated and is not edited by
  hand. The owner's notes on it, and what the attacks on the rule of R5.1 find, become
  amendments under `semantics/spec/05_revision/`, and the draft and the canonical file are
  then rebuilt.
- **What stands open in the text as placed.** The two faults of wording of ruling 18 of the
  closing batch, and the points listed above under "Closing batch: what is open after it".
  Also the findings of a first attack round on the rule of R5.1
  (`semantics/audit/14_rule_attack_round/`), which no third party has checked: two ways to
  pass the conditions a machine can check without a genuine account, two kinds of genuine
  account that the rule refuses and Attack B does not name, two idle clauses and four faults
  of wording.
- **A ruling made in the owner's place.** The findings of the attack round did not hold back
  the placing. The condition of Decision 4 is that the closing batch has run and its re-check
  has passed the repairs, and that is met. The owner's Decision 5 expects the rule to be
  attacked again before it is analysed further, so a second repair of the rule now would be
  made twice. The cost: the canonical text carries a rule that is known to be passable. The
  owner can reverse this, and the first text returns to its path by one move.
- **What does not follow the text yet.** The specs 00 to 04, the kernel and the tests
  implement or cite the first text. What the kernel would need is listed, batch by batch, in
  the `05_harness_follow_up.md` files under `semantics/spec/05_revision/`.

### Harness repairs, first wave: merged (2026-12-15)

The owner's instruction of 2026-12-15 was to fill the gaps the outside test report and the
review of the hardening commits found, without waiting for approval of each step. This entry
records the first wave. Nothing in it is a decision of the owner.

- **What was done.** Nine repairs of
  `semantics/audit/13_harness_audit_package/04_hardening_review.md`, section 6, under the plan
  `docs/superpowers/plans/2026-12-15-harness-gap-repairs.md`: R1 (a solver that cannot decide
  the dependence test gives a time-out and no longer a certified verdict), R2 (every verdict
  names the mode it was computed in; the warning of `strict_baseline` covers the re-check), R4
  (tests for the re-check's paths, and one crash repaired), R7 (the contract history compares
  the stated scope as well as the pairs), R8 (the loader refuses a null candidate, empty
  identifiers and floating-point numbers it cannot read exactly), R9 (an empty active set is
  refused and the verdict names the sets it checked), R11 (a comparison that covers only part
  of its glossary is unsettled), R12 (a reserved prefix for the solver's internal names) and
  R15 (a compiled organization cannot go stale unnoticed). Section 8 of the hardening review
  records, for each claim line of each probe script, whether it still holds and where the
  value comes from.
- **How it was checked.** A second agent audited the plan's spec amendments before coding. An
  independent reviewer read the finished branch: no critical finding, two important, six
  minor. One fix round followed, and the reviewer confirmed it. On the merged tree the harness
  suite gives 2 failed (the two permitted) and 517 passed with no warning, `make validate`
  reports 0 errors, the seven honest accounts stay certified, and the outside package's 21
  controls are confirmed.
- **Spec amendments entered, not individually approved.** Eleven marked blocks, each beginning
  `> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R<n>; entered under
  the owner's general instruction of 2026-12-15, not individually approved).**`: in spec 02 for
  R8 (two), R9 (two) and R7; in spec 03 for R12, R15, R11, R1 (two) and R2. Each is the owner's
  to keep, rewrite or delete; deleting a block reverses it.
- **Rulings made in the owner's place.** Rulings 1 to 11 of the plan, in its section "Rulings
  this plan rests on". After the plan: (a) R10 (irrational values the kernel exports are
  marked) was stopped and stays open, because the plan's design contradicts an existing test
  that expects such a value to be an ordinary real, and the plan forbids changing an existing
  expectation; it goes to the second wave as a design question. (b) Two minor review points
  stay open and go to the second wave: there is no test for the case where the time budget is
  spent before the re-check, and one new test accepts any exception where one kind is meant.
- **What stays open after the wave.** The rule against a restated answer is not in the code:
  the inputs V1 and V2, the chain case and the control C10 are certified as before (R5 and R6,
  the second wave). The stand-alone check still certifies what the full check refuses (V5), and
  the exception for identification questions stands (V6): both were moved to the second wave by
  ruling 8, to be decided once against the text's rule. R10. The two situations of ruling 10 in
  which the dual comparison compares less than its glossary names. R13 (the outside report's
  wrapper script, which is not code of this repository). R14, the owner's items B1 and A13 of
  this ledger. The outside package's own 59 tests of desired behaviour fail in the same 12
  places before and after the wave: the wave repaired variants that the review found. Which
  of those 12 the second wave closes, and why the others stay, is for its plan to state.
- **Cost, on the harness measure.** Plan 334,453; audit of the amendments 241,220; coding,
  with the fix round, 319,524; review, with the re-review, 278,815; together 1,174,012.

### Harness repairs, second wave: the text's rule in the code, merged (2026-12-15)

The owner's Decision 5 of 2026-12-15 asked for a rule change first, to be attacked afterwards.
The canonical text carries the rule (Part V, line 354). This entry records the wave that puts
that rule into the kernel, so that it can be attacked there. Nothing in it is a decision of
the owner.

- **What was done.** The plan `docs/superpowers/plans/2026-12-15-harness-rule-in-code.md`,
  Tasks 1 to 11. The kernel has a third setting, `strengthened_v2`. It is `strengthened_v1`
  in every check except non-circular dependence, which it decides by the text's rule: every
  port the query reads is assigned by a component; each component constrains the ports it
  assigns; and a pair of the contract is a witness, replacing a block of the active part and
  no component that assigns or constrains a read port, with the answer changed. Assignment is
  declared in the input and never inferred (R5). The judgment that no component merely
  restates the answer is a declared input on the claim (R6). An irrational value the kernel
  exports is named beside the verdict as an approximation (R10). The two existing settings
  keep every verdict, and the default is still `strengthened_v1`. Section 9 of
  `semantics/audit/13_harness_audit_package/04_hardening_review.md` holds the measured table
  and one complete input that shows how to call the new setting.
- **What the new setting decides, measured (the plan's table E1; section 9 of the review).**
  The seven honest accounts and the controls that pass today are unsettled until the judgment
  is stated, certified once it is, and refuted when the claimant names a restating component.
  The known tricks are refuted: the control C10, the outside report's F01 to F03, the variants
  V1, V2 and V5. An input that declares no assignment is refuted. Four genuine accounts are
  refuted that the text's own list of refusals (Attack B, line 729) does not name: two whose
  contrast changes the rule of the component that assigns the read port (the default refuses
  these two as well, at another clause), an equilibrium of two components that each constrain
  the read port, and an identification question whose contrast varies the feature through its
  assigner (the default certifies these two). Some inputs are certified once a judgment is stated
  although the present default refuses them or they restate: the unpadded form of V6, the
  background co-replacement of the attack round's case F3, and the restaters of its case F1.
  For those the verdict rests on the stated judgment alone, which the kernel does not assess.
- **How it was checked.** A second agent audited the plan's spec amendments and its code
  for the rule against the text before coding: two amendments stood and six were corrected. An
  independent reviewer read the finished branch: no critical finding, none important, six
  minor. One fix round followed (below), and a second reviewer confirmed it. On the merged
  tree: the harness suite gives 2 failed (the two permitted) and 585 passed with no
  warning; `tests/revision` gives 55 passed; `make validate` reports 0 errors; the
  seven honest accounts stay certified under the default; the outside package's 21 controls
  are confirmed; and its own regression tests fail in the same 12 places, by name, as before
  the wave.
- **Spec amendments entered, not individually approved.** Nine marked blocks, each beginning
  `> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R<n>`: in spec 02
  for R5 (three: the opening of section 2, section 2.4, section 2.7), R6 (section 2.6) and R10
  (section 2.7); in spec 03, section 4.3, for R5 (three, one of them from the fix round) and
  R6. Eight name the owner's Decision 5 and one (R10) the general instruction of 2026-12-15.
  Each is the owner's to keep, rewrite or delete; deleting a block reverses it.
- **Rulings made in the owner's place.** Rulings 1 to 9 of the plan, in its section "Rulings
  this plan rests on", and its section "Readings taken". The ones that carry most: (a) the
  rule lives in a third setting and the default does not change; (b) assignment is declared,
  and a read port with no declared assigner fails; (c) no certified verdict in the new setting
  without a stated judgment, which follows line 362 where lines 354 and 362 disagree on when
  the judgment is needed; (d) a witness may also replace background components, because no
  words of the text forbid it; (e) R10 marks the value beside it and not in it, because an
  existing test requires the value to stay an ordinary real. After the review: (f) a pair
  whose unedited pair has no solution is not a witness, because the text compares with "its
  value at (1,b)" and the reading that certifies less was taken; (g) the changed handles
  (below) are recorded and not repaired in this wave.
- **Decisions waiting for the owner.** (1) The default: keep `strengthened_v1`, under which
  the known tricks are still certified, or switch to the new setting, which changes 10
  existing tests and refuses every input that declares no assignment. (2) The four genuine
  accounts the rule refuses: accept them and name them in Attack B, or narrow the exclusion in
  the text. (3) The judgment is trusted as stated: keep it a declared input, or require
  someone other than the claimant to state it. (4) Whether a witness may replace background
  components with the block. (5) Whether the mark on an approximated value belongs inside the
  value, as the outside package's own test expects, which would change an existing test.
  (6) The content-addressed handle of every organization changed, also for inputs that declare
  nothing new and in the two existing settings, because the canonical form now carries the
  empty new fields; no verdict changed and nothing in the repository looks a handle up, but a
  handle recorded before the wave no longer matches. Leaving empty values out of the canonical
  form would restore the old handles.
- **What stays open after the wave.** Under the default setting everything the first wave
  left open on the rule is unchanged: V1, V2, the chain case and C10 are certified, the
  stand-alone check certifies what the full check refuses (V5), and the exception for
  identification questions stands (V6). The wave closes none of the outside package's 12
  failing regression tests: by the plan's reading eleven fail in the package's own wrapper
  and one expects the mark inside the value. The attack round's case F2 (a query that reads
  the edit) cannot be written in the kernel's input form. One minor point of the second
  review (a test asserts the failed clause in the details and not on the defect). R13, R14,
  the owner's items B1 and A13, and the two situations of the first wave's ruling 10.
- **Cost, on the harness measure.** Plan 346,936; audit of the amendments and the rule
  315,140; coding 194,602 and 169,830, and the fix round 131,698; review 283,488 and the
  re-review 132,521; together 1,574,215.

### Audit of the construction side: questions for the owner (2026-12-15)

The owner asked for an audit of what is already built or working on the construction side of
the semantics: everything that concerns how a question, a conjecture or an account is
produced, as distinct from checked. The audit is `semantics/audit/15_construction_side/`;
start with `00_summary.md`. Nothing in it is a decision of the owner, and it changes no text,
spec or code.

- **What it found.** Almost nothing on the construction side is built. The canonical text
  states what a finished history must show for something to count as constructed, new, owned
  or originative, and gives no procedure for producing anything. No code proposes or revises
  a candidate. The protocol through which a language model would drive the harness exists as
  message formats only. The checker works, and a refusal says where a candidate failed, which
  is enough for a local repair. The checks that would judge a claim of construction are
  specified and not built. The one experiment (the notation probe) did not test a model as a
  proposer.
- **How it was checked.** Three readers worked apart; a fourth agent checked 38 of their
  claims against the evidence (33 hold, 5 hold in part, none fails) and wrote the summary,
  which lists three corrections and what the audit does not show.
- **The questions, in the order in which the answers are needed** (the summary's section 8
  gives the options and, where the evidence favours one, a recommendation): (1) what the
  conjecture side is for: histories credited as the machine's own construction, a useful
  source of candidates whatever their provenance, or both as separate claims; (2) what
  "blind" means in the thought that a language model cannot be a blind proposer; (3) where
  the boundary of the system lies and whether the tag may default; (4) whether a critic
  inside the preparing episode makes a generator's output constructed (line 264 against line
  270); (5) whether questions with open terms, and problems, are to be represented; (6) which
  design a specification should build on; (7) whether the evaluators of Part X must come
  first; (8) whether refusals should say more; (9) whether proposer experiments come before
  or after the specification; (10) what the "symbolic dictionary" is meant to be.
- **Cost, on the harness measure.** Readers 195,086, 279,068 and 307,134; the check and
  summary 197,575; together 978,863.
- **Answered by the owner on 2026-12-15 (question 10).** Asked whether the "symbolic
  dictionary" means a representation language for conjectures that a proposer writes in, or
  the machine's own internal repertoire that it builds and reorganises itself, the owner
  answered: "The first one". The other nine questions are open.

### Proposal for a constructor above the checker: decisions for the owner (2026-12-16)

The owner chose the layer above the checker as the next thing to work on ("The harder one to
build lol"), and on 2026-12-16 asked for "a strong theory that builds the bridge between the
semantics and an actual constructor" with "clear buildable milestones" that an agent can in fact build, and then for revision and
audit cycles "until the revisions become pedantic". The proposal is `semantics/spec/06_constructor_bridge/`; start with its
`00_index.md`. Nothing in it is a decision of the owner, and it changes no text, spec or code.

- **What it says.** The canonical text is a theory of acceptance and states no procedure for
  producing a candidate. A constructor above the checker has six parts: a statement language
  (the owner's "symbolic dictionary"), a language model used as a semantic parser, a stated
  family of operators that vary a candidate without reading how it fares, retention by the
  text's own hard-to-vary relation and by a separate relation over runs, an append-only record
  that can be replayed and varied (the owner's "traversal space"), and a person who states the
  inputs. Recombining stated parts does not make a part nobody stated; how such a part comes to
  be stated is not known. Ten milestones, M1 to M10, lead from a fixture for the machinery to
  a measured run on a sealed problem.
- **How it was checked.** Seven rounds of readings by agents who had not seen the proposal,
  two of them attempts to build the first milestones from the document alone. Findings that
  change a claim or a build, by round: 29, 39, 14, 32, 23, 15, 5 (the last on the changed
  passages only). The fourth round's build passed the tests then stated for M1 and M5 and was
  re-run with identical cells; the clauses added to those milestones since have not been built.
- **The decisions, in the order of the theory's section 9:** (1) what the constructor is for:
  a source of candidates, or credited construction, which needs the Part X evaluators first;
  (2) who states the inputs, and where the boundary lies; (3) the first case: the proposal
  offers the gene-level worlds as a fixture for machinery only and a sealed invented problem
  for content, and the owner has chosen neither; (4) whether the candidates S-1 (worlds that
  differ in components), S-2 (a starting object, a problem), S-3 (the provenance of what the
  constructor makes and keeps) and S-5 (when the family of variations is fixed) become
  amendments, stay above the text, or neither; (5) whether a change of transport alone makes a
  member of the family of variants (line 419 against line 330); (6) the rule for
  \(\operatorname{Pres}\) where a cell is unsettled or timed out, and whether it is built in
  the kernel (W4-04) or on the constructor's side; (7) which mode the constructor's checker
  cells use, and four requests to the checker; (8) what "blind" means; (9) four questions the
  proposal answers by default, to confirm or overrule (audit 15's questions 6, 8 and 9, and
  what a proposer is shown between rounds); (10) whether a join made by the layer counts as
  produced, whether the layer may propose a grain, and whether a machine may add variants by a
  rule; (11) how a claim that does not apply in a world is counted; (12) what a world is where
  targets are observed, and the tolerance. Items 1, 2, 4, 8 and 9 take up questions 1 to 9 of
  the audit of the construction side (previous subsection), which stay open.
- **A step that needs the owner's word before M1.** The fixtures live outside the tracked
  repository; the table "What has to be brought in first" of `02_milestones.md` lists them
  with their hashes.
- **Cost, on the harness measure.** Drafting and seven revisions, fifteen readers and builders
  and the one build session that preceded them: 4,984,744 together. The figure for the
  drafting agent adds a reading of its context at each revision and is not a meter of what was
  billed; the orchestrating session's own use is not in it.
- **Answered by the owner on 2026-12-17 (items 1 and 3).** On the first case: "Natural
  selection is the first case, although I will add more detail soon." On what the constructor
  is for: "A construction is for candidates. Construction can come later." So the constructor
  is built as a source of candidates, and credit as construction (the Part X evaluators, S-3)
  is deferred. The further detail on the first case has not yet been given.
- **Asked back by the owner on 2026-12-17 (item 2, open).** On who states the inputs the owner
  asked what "inputs" covers: "Are you talking about a sentence from a language we haven't
  created yet? The evidence and test cases? Or something else?" The owner also put a design
  point as a question: where the layer below gives two rival accounts the same verdict,
  "shouldn't the constructor be tasked with searching for more distinctive variations until
  the bottom half can give a different verdict? Especially since the constructor is the actual
  creative interface?" The proposal as it stands has no milestone for such a search: its M6
  detects that two accounts come apart on a stated world and reports how many variants tie,
  and its section 4.3 leaves the worlds to a person. Not yet worked into the proposal.
- **Worked into the proposal on 2026-12-17, at the owner's instruction.** Two changes were put
  to the owner in reply: a search by the constructor for a world that separates two accounts
  that tie, and a narrower rule on inputs (the machine or the model may propose any input,
  worlds included; the record says who wrote each; each is fixed before the run that reads it;
  only the admission of a world as evidence is kept outside the machine). The owner said: "Work
  those two changes into the proposal now". They are in the theory's sections 4.3 and 4.4a and
  in a new milestone, M6b, placed after M6 (the milestones are now eleven). The owner has not
  reviewed the wording, and M6b has not been built in trial. Two readings in it are the
  proposal's and not the owner's, and are marked so in the text: the owner's "more distinctive
  variations" is taken as a search over worlds, and variation of the accounts themselves that
  reads whether two verdicts differ is left open (section 9, item 8); the owner's "background
  knowledge" is taken as the statement language, not the background stated for a target.
  Section 9's items 1 and 3 are marked answered; item 2 is the owner's to confirm.
- **Clarified by the owner on 2026-12-17 (the second of the two readings).** Asked whether
  "background" meant the statement language or what is stated about the target, the owner
  answered: "I meant the background stated for the target. Distinctions are discovered through
  criticism, and criticism cannot happen without the content to operate on. However, the
  language also plays a role. If a distinction can't be expressed, then the language is flawed."
  So a tie has these reasons, kept apart: the search over the stated contents was not
  exhaustive; the contents are missing (the background stated for the target lacks what the
  distinction turns on); the language cannot express the distinction, which is a flaw of the
  language to repair; or the two accounts are one. The proposal's section 4.4a still takes
  "background" as the language and marks that as its own reading; it is to be corrected in the
  next revision. The first reading (whether "more distinctive variations" means the test
  worlds, the accounts, or both) is not yet answered.
- **Answered by the owner on 2026-12-17 (the first of the two readings), with an instruction.**
  Asked whether "more distinctive variations" meant varying the test worlds, the accounts
  themselves, or both, the owner answered: "Both. But only if the verifiers output can be used
  as evidence or refuting competing explanations. Anyway, if this requires revision, do it.
  Then finish milestone one. Then report back". So variation of accounts with the verdicts in
  view is wanted as well as the search over worlds, on the condition the owner states. The
  proposal is revised for this and for the clarification above. "Finish milestone one" is read
  as the owner's word to build M1 of `02_milestones.md` as fixture code under
  `tests/fable_constructor/`, and so to copy in, unchanged and with their hashes asserted, the
  files that milestone's rows of the table "What has to be brought in first" list; the files
  listed for other milestones are not brought in.
- **Worked into the proposal on 2026-12-17 (tenth and eleventh revisions).** A tie now has four
  reasons, kept apart: the search was not exhaustive; contents are missing from the background
  stated for the target; the language cannot express the distinction; the two accounts are one.
  The first three are the owner's and the fourth is the proposal's. On the first case the
  record points to missing contents: in the sweep of 285 one-locus worlds the organism-level
  account fails in 130, none of them with fair passing and every failure resting on the line
  that lets a variant be passed on unfairly, and that kind of line was written by a session
  holding the gene-level theory. Operators on accounts are recorded as blind or directed.
  **Open, for the owner (theory section 9, item 8):** the condition can be read as (A) a
  verdict may steer variation only where it can stand as evidence, or (B) only verdicts that
  tell rival accounts apart may steer it; and whether the search for worlds, which reads
  verdicts on worlds not yet admitted, falls under the condition. No directed operator is built
  until this is settled.
- **Milestone M1 built on 2026-12-17, at the owner's instruction.** It is a test fixture under
  `tests/fable_constructor/`; nothing under `src/` and no test of the checker was changed. The 21
  files M1's rows list were copied in unchanged, with their hashes asserted by a test. The
  specification it was built from is `semantics/spec/06_constructor_bridge/04_m1_fixture_specification.md`
  (eighteen decisions M1's text leaves open, the building agent's, not reviewed by the owner). A
  second agent re-ran the build with identical cells and reviewed it; its findings were put right
  and the orchestrating session re-ran the test (51 tests, 3,431 comparisons, 862 calls to the
  checker, no timeout). The result: the checker as it stands reproduces the first case in both
  compiles; the gene-level account is certified in every job; the organism-level account fails
  at a world's own state in the four worlds with unfair passing (W2, W3, W4, Wt) and holds in
  the four without, in agreement with the runner on the six worlds it also ran. The build found
  one sentence of the evidence file wrong (section 6b: the positivity bound does change four
  variants' witnesses, though no verdict); it is to be corrected in the next revision. No world
  of the fixture is admitted as evidence, so nothing here settles the open question above. The
  index of the proposal, section 2a, gives the detail.
- **Answered in part by the owner on 2026-12-17 (theory section 9, item 8).** Asked which
  reading of the condition was meant, the owner answered: "B sounds closer. But what do you
  mean "by an observation"? What's doing the observing here? A verdict can only tell two
  accounts apart if it adds detail currently missing. And if it can be used to criticize." So
  reading (B) is the nearer one, with the owner's two marks of a verdict that tells accounts
  apart: it adds detail that is missing, and it can be used to criticise. On "an observation
  on file" (theory sections 4.3 and 9, item 2): nothing in the machine observes; the phrase
  meant a record of a measurement of the real thing that a person files, which no part of the
  proposal builds. The owner then said: "If that functionality is missing, don't add it. Just
  leave as is." So nothing that observes, and no step that admits a world from a filed
  measurement, is added to the proposal or the milestones. Not yet worked into the proposal's
  text: section 4.4 still sets out both readings as open.
- **Instruction from the owner on 2026-12-17: continue without revising.** Told that a verdict
  on a made-up world can show where two accounts disagree but cannot say which is false, the
  owner answered: "Which is false because the world in this situation is like a conjecture? If
  so, that's fine. And the point is for me to eventually not be the one to tell the
  difference. But that's a future problem. Continue without revising. See what happens". So a
  world a search or a model writes is itself a conjecture; taking the person out of the step
  that tells which account is false is wanted in the end and is not built now; and the
  milestones go on in order from M2 with the proposal's text left as it stands. Where a
  milestone's text and the owner's answers above differ (reading (B); nothing that observes),
  the builder is told the answers and the milestone's own specification records which it
  followed.
- **Milestone M2 written and audited on 2026-12-17.** The specification of the constructor's
  statement language and of its record is
  `semantics/spec/06_constructor_bridge/05_m2_language_and_record_specification.md`, with a parse
  script and test under `tests/fable_constructor/` (16 tests; no change under `src/` or to the
  checker's tests). Two agents audited it working apart and reported 35 points that change what
  gets built; each has a recorded answer in its section 9. Where a point is the owner's by the
  theory's section 9 the specification states the choice it is written under and marks it as its
  own: no default boundary tag; a family of variants fixed before any check that reads it;
  refusals with a reason and no repair hint; admission of a world written only by a person;
  worlds written by a search or a model marked as conjectures. None of these is approved. The
  index of the proposal, section 2b, gives the detail.
- **Instruction from the owner on 2026-12-17: finish the build.** Told that M2 was done, that M3
  had begun, and that M3's code was going into a new folder `src/fable_constructor/` that the
  owner had not confirmed, the owner answered: "That's fine. Keep going. No need to consult me.
  Finish build first, look at what's missing, ask good questions, then start again." So the
  folder stands; the milestones are built in order to the last without stopping for the
  owner; each specification states the choices it is written under where a choice is the
  owner's, and marks them as its own; and at the end the orchestrating session looks at what is
  missing and puts its questions to the owner before a second pass. Nothing built this way is
  approved by being built.
- **Milestone M3 built, re-run and reviewed (2026-12-17).** The record, with replay and vary, is
  the new package `src/fable_constructor/`, with `tests/fable_constructor/test_m3.py` and
  `semantics/spec/06_constructor_bridge/06_m3_record_as_built.md`. Nothing under
  `src/fable_harness/` or the checker's tests was changed. A second agent re-ran it with the
  same result and found eight points where it was weaker than its specification; they are
  fixed. Two findings against the M2 specification are recorded in the as-built file. The index
  of the proposal, section 2c, keeps the state of each later milestone; from here the ledger
  gets one entry when the build is finished, with the questions for the owner.

### The constructor's first build is finished: what is missing, and the questions for the owner (2026-12-18)

The milestones M1 to M10 of `semantics/spec/06_constructor_bridge/` are built, each re-run and read by a
second agent and fixed; the index's section 2c has a paragraph on each with what stands against it. This
entry is the one the owner asked for at the end of the build ("Finish build first, look at what's missing,
ask good questions, then start again"). Nothing built is approved by being built, and the proposal's files
01, 02 and 03 are as the owner left them ("Continue without revising").

- **What exists.** A language for stating accounts, worlds, families of variants and claims; a record of
  every source, statement, check and result that can be replayed; two critics on one statement (the runner
  and the checker); retention relations over a family of worlds; six operators that vary filed accounts
  without reading how they fare; a search for a world that separates two accounts; a route from a model's
  prose to statements; world lines for a sexed organism; and one measured run on a world that was sealed
  until the accounts were filed.
- **What the build showed about conjecturing.** The operators recombine parts already in the pool. On the
  first case they gave 110 outputs of which 46 fall in nine groups that no world on file tells apart, and
  in the measured run none of their 80 outputs was kept. Every account that was kept came from a model
  session writing in its own words and a second model session turning the words into statements. No part
  of the machine forms a question, and nothing reads a refutation back to shape the next proposal or the
  next test. So the conjecturing, as built, is done by the model, and the machine is a record and two
  critics around it.
- **What it showed about criticism.** In the first case the outcome of every search for a separating world
  was fixed beforehand by how the sets were built. In the measured run the three retention criteria did
  not decide among the survivors, which state one mechanism with different numbers, and in the main arm
  the rule for further records refused every request for a later year. The checker's "certified" for the gene-level
  account is a comparison with a target line that is that account's own update; for a coarse part that
  answers for several fine parts it does not settle, and the earlier bench's "certified" there was a
  relation compared with its copy. The mark for a pass that only repeats the world's own lines is decided
  by the text of the claim and changes with its spelling.
- **What it showed about the language and the worlds.** The language's words carry the gene-level form: a
  reader handed the sheet wrote the runner's own quantity character for character, and every gene-level
  account a reader wrote was the runner's step. The line for unfair passing was written by agents who knew
  the answer. Every world is a model's or a specification writer's; none is admitted, and nothing observes
  (as the owner decided). The measured run's hidden world turned out to be the example world printed on
  the sealing sheet and on every reader's sheet with two things added; only one of its three mechanism
  parts was on no sheet, and proposers stated that part first in every survivor. Every session in that run
  is of one model family except the proposers of the outside arm.
- **What it showed about the build itself.** The record enforces less than its specifications say (audit
  17: 69 of 97 leads stand, none changing a reported figure); guards that keep an operator or a search from
  reading a verdict were got past twice inside one process; some checker cells move between a timeout and a
  settled outcome with the machine's load, and one test of M7 failed for that reason in a whole-folder run
  and is being run again alone. The canonical text has three weighty leads from audit 16 waiting for the
  owner's reading of the text.
- **Question 1: where the conjecturing should live in the second pass.** Three ways are open: (a) operators
  that read a refutation (the failed condition, the pair, the witness) and build the next variant from it,
  which the owner's answer of 2026-12-17 allows where the verdict adds missing detail and can be used to
  criticise; (b) the model as the standing proposer, with the machine as record and critics, as the
  measured run was; (c) a way for an account to introduce a term of its own, so that a new part can be made
  and not only recombined. If not told otherwise the second pass builds (a) and (c) on the first case and
  keeps (b) beside them as the comparison. A job on (a) was given to two outside agents at the owner's
  request; what they return is judged here and enters the repository only as a checked lead.
- **Question 2: what the language's words may carry.** With `share` and the passing line in the language,
  the gene-level account is one line that an enumeration reaches, so the first case cannot show a new kind
  of account being made. If not told otherwise the second pass states the first case again in a language
  without those words, in which the gene-level quantity has to be defined by the account that uses it, and
  takes whatever further detail on the case the owner gives ("although I will add more detail soon").
- **Question 3: when a pass counts.** The owner's marks are that a verdict adds detail that was missing and
  can be used to criticise. Three tests are possible for a pass that adds nothing: by the claim's text (as
  built), by its structure, or by whether some stated world or stated rival exists on which the same check
  fails. If not told otherwise the second pass uses the third and reports a pass with no such world or
  rival as a repetition of the world.
- **Question 4: who writes the hidden world.** A measured run can only fail if the hidden world is written
  apart from every sheet and by something other than the proposers' kind. If not told otherwise the next
  run has no example world on any sheet, several hidden worlds, and neighbours of the same mechanism with
  other numbers in the table; a writer of another model family needs the owner's word on spending, which
  is asked in conversation and not here.
- **Question 5: numbers fitted from the first records.** An account whose words give no numbers has them
  fitted from the first record set. If not told otherwise the second pass judges retention on the
  mechanism, reports fitted numbers with their spread and not as kept or refused, and counts a number as
  part of the account only where the account's words or parts give it.
- **Decided by the orchestrating session for the second pass, and reversible.** Operators and searches
  written by a model run in a process of their own that is handed statements only; the record's rules
  become a schema with a checker in place of tests by example, with audit 17's list fixed; the corrections
  collected against the proposal's text are made when the owner lifts "continue without revising", and
  not before.
- **Words of the owner that the proposal quotes and the ledger had not recorded.** On blindness: "Can you
  explain why the selection has to be blind? We already know there are mechanical constraints that apply
  to any variation given the hard to vary property. Blind just means random variation.." On the model's
  role: "That requires human input. And exploration of multiple different semantic interpretations. This
  is exactly the role I envisioned an LLM to have. A semantic parser." On a tie between two accounts:
  "You've already stated the language can distinguish, so it's either the contents that are missing, or
  the search that wasn't exhaustive enough. Which is it?" The M8 and M10 specifications also rest on five
  remarks of the owner's on writing for a model reader: authoritative wording tends to bring early
  agreement; filling a form can use up a model's reasoning; asking a model to generalise can bring
  confabulation and loops; asking for ten ranked answers can bring divergence; and the mention of a
  checker, a grader or an answer sheet can set a model searching for it. Three specifications had put in
  quotation marks, as the owner's, a sentence that was this session's reading of the owner's answer of
  2026-12-17; they were corrected in M9's fix round. The proposal's phrase "a testing rule the owner
  accepts" has no acceptance on record: the tolerance and retention rules in the milestones are the
  specifications' own.
- **Cost, on the harness measure.** The sub-agents of the proposal, its rounds and the build together:
  about 22.9 million tokens, a floor, not counting the orchestrating session.
