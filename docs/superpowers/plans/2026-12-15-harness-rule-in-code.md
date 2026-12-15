---
title: "Harness repairs, second wave: the text's rule against a restated answer in the code: implementation plan"
date: 2026-12-15
status: "carried out on 2026-12-15, with one fix round after its review; not reviewed or approved by the repository owner"
method: "LLM-assisted plan. The rule is the canonical text's (semantics/claude_fable_semantics.md, Part II and Part V); the repairs are R5, R6 and R10 of semantics/audit/13_harness_audit_package/04_hardening_review.md. Measurements were made in a scratch copy on 2026-12-15. When it was written, nothing in it had been executed. It was carried out on 2026-12-15, Tasks 1 to 11, with one fix round after its review (a witness needs an answer at the unedited pair; wording of the close-out); the result is recorded in semantics/spec/04_decision_brief.md, end of section 8. The repository owner has not reviewed it."
---

# Harness Repairs, Second Wave: The Text's Rule Against a Restated Answer in the Code: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Put the canonical text's rule of non-circular dependence into the kernel as a third semantics mode, `strengthened_v2`. The new mode reads which component assigns each port (R5) and takes the judgment of structural non-restatement as a declared input (R6). The plan also marks irrational values that the kernel exports as approximations (R10). The two existing modes keep every verdict they give.

**Architecture:** Changes stay inside `src/fable_harness/`; no new module, no new dependency. The IR gains two declared inputs: `CompDecl.assigns`, and `CandidateAccountIR.restatement_judgment`. The loader reads both. `eval_noncircular` gains one nested driver, `_run_nc_v2`, which it calls when the mode is `strengthened_v2`. Six mode comparisons treat `strengthened_v2` like `strengthened_v1`. R10 adds a recorder in `kernel/z3_compiler.py` and a decorator on five kernel entry points. New tests go in `tests/fable_harness/test_rule_in_code.py`. A brute-force reference goes in `tests/fable_harness/nc_rule_reference.py`.

**Tech Stack:** Python 3.12, z3-solver, pydantic 2, pytest (all pinned in `constraints-harness.txt`); the interpreter is `.venv/bin/python`.

**Spec:** spec 02 (`semantics/spec/02_cfs_ir_and_driver_protocol_spec.md`) §2 (the opening block that defines `SemanticsMode`), §2.4, §2.6 and §2.7.6; spec 03 (`semantics/spec/03_verification_kernel_and_witness_spec.md`) §4.3. The rule is the canonical text's: Part II, "Organizations" (line 111, the sentence "Each port is **assigned** by at most one component"; line 121, the definitions of **constrains** and **sets**), and Part V (line 354, the paragraph that opens "**Non-circular dependence.** The answer follows by evaluating the assembled candidate"; line 362, the paragraph that opens "Every conjunct is a condition on how supplied relations behave"; line 370, "\"\(p\) because \(p\)\" fails"). Part XV, Attack B (line 729) names the refusals the rule makes. The repairs are R5, R6 and R10 of `semantics/audit/13_harness_audit_package/04_hardening_review.md`, section 6. The variant inputs V1 to V7 are in its section 3.

Terms used throughout. "The review" is that hardening review. "The kernel file" is `src/fable_harness/kernel/f2_a_nc_nv.py`; line numbers are those of the head this plan was measured against. "The new test file" is `tests/fable_harness/test_rule_in_code.py`. "The rule" is the text of line 354. A "read port" is a port that the query reads through π: the kernel's `v_q_e` (read ports of the assembled candidate) plus `v_q_orphan` (read ports in no component of the assembled candidate, which therefore have no assigner there and fail (i)). An "assigner" is the component that declares a port in its `assigns`. A "marked amendment" is a block of spec text that begins with the line given in ruling 8. "v1", "v2" and "strict" are the modes `strengthened_v1`, `strengthened_v2` and `strict_baseline`. "H1" to "H7" are the honest accounts of `semantics/audit/13_harness_audit_package/scripts/hr_reverse_honest_accounts.py`. "C01" to "C21" and "F01" to "F39" are the cases of the outside testers' package (`semantics/imports/2026-12-14_fable_harness_audit_84e1880/cases/`). "A1-F<n>" and "A2-F<n>" are case F<n> of round 1 and round 2 of `semantics/audit/14_rule_attack_round/`. "J" is a stated judgment "no component restates"; "R" is a stated judgment naming a restating component. E1 to E4 are the measurements of this plan: E1 what the rule decides, E2 the cost of making v2 the default, E3 that R10 changes no existing test (Task 9), and E4 the package's regression tests ("Not in this plan").

## Global Constraints

- Never edit `semantics/claude_fable_semantics.md`, `semantics/claude_fable_semantics_first_text.md`, `semantics/claude_fable_semantics_later_text.md`, or anything under `semantics/spec/05_revision/`.
- Never edit `tests/fable_harness/test_validate_repo.py`. Its two tests `test_current_repo_passes_default_and_strict_notes` and `test_cli_require_bib_and_require_synthesis_flags` fail before and after; they are the only failures allowed.
- No test is skipped, marked xfail or deleted. No existing test or expectation is changed, except in `tests/fable_harness/test_harness_gap_repairs.py::test_r8_empty_transport_id_in_canonical_candidate_is_refused`, which Task 10 narrows from `Exception` to `CFSIRError`. No existing test enumerates the values of `SemanticsMode` (searched: `test_four_structural_changes.py` line 1444 loops over two named modes and is unaffected), so none changes for the new value.
- No new dependency.
- Spec 03 §7.3: "A `"timeout"` MUST NEVER be coerced into `"certified"` or `"refuted"`." A solver that cannot decide gives `timeout`, naming the stage.
- The verdict envelope keeps its shape (spec 02 §2.7.6). `VerdictEnvelope.cfs_semantics_mode` accepts the new value because its type is `SemanticsMode`; no field is added or removed. `NonCircularityDefect.failed_clause` stays within `NC-1`, `NC-2a`, `NC-2b`, `NC-3`, `Clause1`, `Clause2`. Only keys are added to `details_json`, and they are exactly these: `nc_rule` and `restatement_judgment` (Tasks 4 to 6, mode v2 only), and `approximate_values` (Task 9, every mode).
- The string `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` stays at exactly one place in the kernel file.
- Full suite, from the repository root (today `2 failed, 517 passed`, about two and a half minutes): `FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness -q -p no:cacheprovider`.
- One test: `PYTHONPATH=src .venv/bin/python -m pytest "tests/fable_harness/test_rule_in_code.py::TEST_NAME" -q -p no:cacheprovider`.
- Repository checks: `make validate` reports 0 errors.
- Honest-accounts check, after every task: `PYTHONHASHSEED=0 .venv/bin/python semantics/audit/13_harness_audit_package/scripts/hr_reverse_honest_accounts.py` exits 0. Controls check, after every task: copy the unpacked outside package to a new folder outside the repository; replace its `source/src` and `source/tests` with copies of the repository's `src` and `tests`, without `__pycache__`; in that folder run `PYTHONHASHSEED=0 FABLE_SLA_SCALE=2.0 <repo>/.venv/bin/python run.py --regressions`. The repository's copy, `semantics/imports/2026-12-14_fable_harness_audit_84e1880/`, holds the cases, the records, `run.py` and `audit/`, but not the `source/` and `hard-to-vary/` folders that `run.py` puts on `PYTHONPATH`; the unpacked package that has them is not in the repository, and its location is given to the coding agent separately. If it is not available, stop and report; do not skip the check. Expected after every task, as today: `12 failed, 47 passed`, the same twelve as listed under E4 below, so that none of the 13 `test_controls[...]` cases is among the failures (the runner's `-q` output names failures only). Nothing is written into the repository by this check.
- The probe scripts (`semantics/audit/13_harness_audit_package/scripts/hr_*.py`), `semantics/imports/` and `semantics/audit/14_rule_attack_round/` are records: never edit them.
- No model names or versions in any file or commit message. New markdown carries front matter; provenance says "LLM-assisted".
- One commit per task, on the current branch, after the task's verification step passes. The coding agent is told separately which trailer lines to add.
- Spec text is entered exactly as written here, as the first step of its task, after a second agent has audited every amendment of this plan (ruling 8).
- If a step's expected result does not appear, stop and report with the output. Do not adjust a test, a probe script or the kernel to force agreement.

## Rulings this plan rests on

These rulings were made by the orchestrating session, not by the owner. The owner's Decision 5 of 2026-12-15 (ledger `semantics/spec/04_decision_brief.md`, end of section 8) chose a rule a machine can check over the judgment alone; it does not fix the wording. Each ruling can be reversed; the cost is stated.

1. **A third mode, v2.** v2 is v1 in every check except non-circular dependence. v1 and strict keep all their verdicts (measured: the whole suite passes unchanged with Tasks 1 to 6 in place). The default stays v1. **Under the default the kernel still certifies the known tricks** (V1, V2, V5, V6 and control C10; E1). E2 gives the cost of making v2 the default. Tasks 1, 4 to 6. Reversing: remove the value and the driver; nothing else depends on them.
2. **Assignment is declared data, never inferred.** `CompDecl.assigns` lists the ports a component assigns. A port has at most one assigner, and the assigner has the port in its footprint. This is checked on load, in every mode. The list is carried wherever the kernel copies or trims an organization (the one copy is the trimmed model of the re-check). Only v2 reads it. No default assigner is derived: not for knobs, not from roles. In v2 a read port with no assigner fails, and the reason names the port. Task 2. Reversing: drop the field; organizations that declare it no longer load.
3. **The rule as the text states it, in v2.** (i) Every read port has an assigner. (ii) Every component constrains each port it assigns, on the translated contract pairs (the identity pair counts only if it is in C). (iii) A witness pair exists. Its unedited pair `(1, b)` is in C. It replaces a nonempty block of Γ, and no assigner and no constrainer of a read port. The assembled candidate has a solution there. The answer differs there, or a single answer becomes several. Both halves of the exclusion are implemented; Task 7 records that the first half changes no verdict. An undecided solver gives `timeout` (stages `nc_rule_constrains`, `nc_rule_witness`); an unstated relation gives `unsettled`. Tasks 4 and 5. Reversing: revert the driver.
4. **The judgment is a declared input on the claim.** When a computable condition fails, the verdict is `refuted`. When all the conditions hold but no judgment is stated, it is `unsettled`, naming the missing input. When the judgment is stated, it is `certified`, and the judgment is in the details. When the claimant says a component restates, it is `refuted` (`NC-2a`). The kernel does not assess the judgment. **Consequence: a false judgment yields a certified verdict that carries the false statement** (E1: the three restaters of attack round 1, case F1, are certified with a judgment). Tasks 3 and 6. Reversing: v2 returns `unsettled` wherever it now returns `certified`.
5. **`eval_noncircular` applies the rule itself in v2, and identification queries get no exception.** This settles, for v2 only, decision D1 and Tasks 3 and 4 of the first plan (`docs/superpowers/plans/2026-12-15-harness-gap-repairs.md`): V5 is refuted in v2 by `eval_noncircular` alone, and V6 gets the verdict of its unpadded form. In v1 and strict, V5 and V6 stay open ("Not in this plan"). Task 6. Reversing: none needed for v1.
6. **R10 marks the value beside it, not in it.** The decoded irrational value stays a `GroundReal`, because `tests/fable_harness/test_w5_part7.py` lines 147 to 150 require it. `details_json` gains `approximate_values`, which names each exported port or tuple field that was approximated, with the solver's exact description, in every mode. Two exports have no details to carry it: `check_f1_single_subset` returns a tuple, and `validate_and_echo_organization` writes its witnesses to `echo_json`. `check_identifiability` already reports `approximate_witness_ports`. Task 9. Reversing: remove the decorator.
7. **Existing behaviour is frozen; the new mode is measured, not tuned.** Where v2 refuses an honest account, the refusal is a finding for the owner, not a bug to fix here. Where the text is silent, the plan takes the reading that certifies no more. Readings are listed below.
8. **Spec first, in marked blocks; a second agent audits them before coding.** Each block begins `> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R<n>; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).**`. For R10 the words after the repair are instead `entered under the owner's general instruction of 2026-12-15, not individually approved`. Reversing an amendment: delete its block.
9. **The probe scripts are records.** The new tests go in the new test file.

Every ruling has a task, except ruling 7, which governs how the measurements are reported, and ruling 9, which governs where tests go.

## Readings taken

Each reading certifies no more than the alternative, unless stated otherwise.

- **Empty read set.** A query that reads no port of the assembled candidate fails (i): `refuted`, `NC-1`, requirement `read_ports`.
- **Boundary input.** A read port that is an unanalysed boundary input still fails `NC-2a` in v2, before (i). The text says the answer "does not appear ... as an unanalysed boundary input" (line 354).
- **Block.** "A nonempty block of Γ" is any nonempty subset of Γ that `Repl(τ(a))` meets. Γ here is `active_gamma` after the builder's own partition, which this plan does not change. Measured: with no candidate given, every component is in Γ; with a declared `active_gamma`, the builder adds the components between the declared ones and the read port and the knob of a `port_set` contrast, and puts the rest in a background (in Review Focus 2, `Bg` goes to `assembly_background`); a component declared `assembly_background` stays there.
- **"Differs".** Answers are compared as (A) reads them, by the pair comparison `eval_noncircular` already uses (`_pair_ans_eq_z3`): for a query read port by port, as sets of read-port values over the solutions at a pair, so a single answer that becomes several counts as a change, as line 354 says; for an identification, rule or consistency query, as the answer that query defines (an `identified_bool` answer is one truth value).
- **When the judgment is needed.** Line 354 sends a pair to the judgment only where "a replaced component fixes a port from which a port the query reads follows only through other components"; line 362 makes the judgment a declared input wherever the verdict depends on it, and structural non-restatement is a requirement of every account. The plan reads line 362 (ruling 4): every account that passes (i), (ii) and the witness clause is `unsettled` until the judgment is stated. The attack round found that the two lines disagree (round 1, F7; round 2, F5); under the reading of line 354 alone, attack round 1's F1 cases 1 and 2 would be certified with no judgment.
- **Background co-replacement.** A witness may also replace background components. The text's condition is that the edit "removes or replaces a nonempty block of Γ", which such an edit does; the only words that might forbid it, "while preserving the other boundary conditions", speak of boundary conditions, and both rounds of the attack read them as changing no verdict (round 1, F10; round 2, F7). This lets the trick of the attack round's F3 pass (Review Focus 2), which v1 refutes at `NC-3`. This reading certifies more than one that forbade co-replacement; it is taken because no words of the text forbid it.
- **Translation.** The witness is examined at `(τ(a), σ(b))` against `(τ(1), σ(b))`; "constrains" is decided over the translated pairs of C only.
- **Identity pair.** In v2, as in v1, the contract must contain `(1, b)` for every `(a, b)` it contains (`check_boundary_baseline_closure`). So the status `unedited_pair_not_in_C` cannot occur through the loader; it stays in the code for inputs built by hand.
- **Unstated relations** are checked after (ii) and before the witness: a component whose relation is unstated at a translated pair is not checked for (ii), and the verdict is `unsettled`, requirement `relation_stated`.
- **R10.** `approximate_values` may name a port that was decoded only for a message. Its description is the solver's `sexpr()`, for example `(root-obj (+ (^ x 2) (- 2)) 1)`. It is not the decimal string of `check_identifiability`'s `approximate_witness_ports`.

## What the rule decides, measured (E1)

[Marr:I] Run in a scratch copy with Tasks 1 to 6 in place, through `check_account`, caps 4,000 / 15,000 ms. Where an input entered only `eval_noncircular`, that is noted. In v2 both entry points were run and gave the same `nc_rule`. "v1" is the repository today. "v2" has no judgment; "v2 + J" has the judgment "no component restates"; "v2 + R" names a restating component. The assignment declared is the one a reader would write (the component whose relation fixes the port). Every row is a test in Tasks 4 to 8. With all six tasks in place, v1 gave the same verdict as today on every row.

| Input | v1 | v2 | v2 + J | v2 + R | Why, in v2 |
|---|---|---|---|---|---|
| Honest accounts H1 to H7 of `hr_reverse_honest_accounts.py`; H1' (knob declared active) | certified | unsettled | certified | refuted NC-2a | witness `toggle` (H5: `push`); only the judgment is missing |
| Controls C01, C02, C12, C13, C14, C16, C19 | certified | unsettled | certified | refuted NC-2a | as above |
| C10, F01, F02, F03, V1 | certified (C10, V1); refuted NC-2b (F01 to F03) | refuted NC-3 | refuted NC-3 | refuted NC-3 | `flip` replaces `Answer`, the assigner of `y` |
| V2 (bridge) | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 | `flip` replaces `Answer` and `Bridge`, both constrain `y` |
| V5 (`eval_noncircular` alone on F01) | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 | the rule is applied inside `eval_noncircular` |
| V6, padded and unpadded (identification) | certified / refuted NC-2b | unsettled | certified | refuted NC-2a | witness `flip_s`; no exception; both forms agree |
| Chain Pin to Copy | certified | unsettled | certified | refuted NC-2a | `Pin` assigns `z`, which the query does not read |
| Restaters of attack round 1, F1 (cases 0, 1, 2) | certified | unsettled | certified | refuted NC-2a | witness `delR`; one answer becomes several |
| A1-F4 (input knob, in Γ by default) | certified | unsettled | certified | refuted NC-2a | as for H1 |
| A2-F1 (relay restatement) | certified | unsettled | certified | refuted NC-2a | witness `e` |
| H1'' and A1-F4b (input declared assembly background) | refuted NC-3 | refuted NC-3 | refuted NC-3 | refuted NC-3 | `replaces_no_block_of_gamma`; same verdict as v1 |
| A1-F5 (rule edit on the assigner) | refuted NC-2b | refuted NC-3 | refuted NC-3 | refuted NC-3 | `rule` replaces `G`, the assigner of `y` |
| A1-F5b equilibrium, `p` assigned by `S` or by `Dm` | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 | each shift replaces a constrainer of `p` |
| A2-F2 (OR gate replaced by AND) | refuted NC-2b | refuted NC-3 | refuted NC-3 | refuted NC-3 | `and` replaces `G`, the assigner of `q` |
| `d_univ` (the first plan's protected identification input) | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 | `flip_cx` replaces `cx`, the assigner of the feature `x`; `set_u1` leaves the answer unchanged |
| H1u (lamp left unassigned), H1n (no assignment) | certified | refuted NC-1 | refuted NC-1 | refuted NC-1 | (i): `lamp` has no assigner |

Not expressible: attack round 1's F2 (a query that reads the edit), because no `QueryAST` variant reads the edit.

What this shows. Every trick of the outside testers and of the review is refused in v2 (C10, F01 to F03, V1, V2, V5). The tricks of the attack round that only the judgment can catch pass once a judgment is stated (the restaters of round 1's F1, round 2's F1, and the background co-replacement of round 1's F3; ruling 4). The honest accounts are certified once a judgment is stated. Four genuine accounts are refused, and the text's own list of refusals (Attack B, line 729) does not name them. Three were already found by the rule attack, and the code reproduces them: a contrast that changes the rule of the component assigning the read port (A1-F5, A2-F2), and an equilibrium of two components, each of which constrains the read port (A1-F5b). One is new: an identification question whose contrast varies the feature through its assigner (`d_univ`, the input the first plan protected). A1-F5 and A2-F2 are refused in v1 too (at `NC-2b`); A1-F5b and `d_univ` are certified in v1 and refused only in v2. The background input of A1-F4 (refused once it is declared background, as H1'' and A1-F4b) is refused in v1 already. These are findings for the owner (ruling 7); see "After this plan". v2 is not stricter on every input: V6's unpadded form is refuted in v1 (`NC-2b`) but certified in v2 + J, and so is the background co-replacement of Review Focus 2 (refuted in v1 at `NC-3`; re-measured by the auditing agent).

## The cost of making the new mode the default (E2)

[Marr:I] Measured in two scratch copies of the code of Tasks 1 to 6, each run against the repository's own tests (2 of the failures below are the allowed ones in every run).

- **v2 as the default** (every default `"strengthened_v1"` in the signatures, in the loader and in `make_candidate_account` switched to `"strengthened_v2"`; seven files): `12 failed, 507 passed`, so **10 existing tests change**. Eight expect `certified` and get `refuted`: six in `test_four_structural_changes.py` (lines 3598, 4138, 4272, 4613, 4704, 5292) and `test_harness_gap_repairs.py` line 224, all because no assignment is declared (`NC-1`). One expects the re-check's `timeout` and gets `refuted` (`test_r1_undecided_dependence_gives_timeout`: v2 does not run the re-check, and refuses earlier at `NC-1`). One expects the mode string `"strengthened_v1"` (`test_r2_mode_in_details`). Outside the suite the cost is larger: every account that declares no assignment is refused, so each of the seven honest accounts and each of the package's controls is `refuted` at `NC-1` until it declares its assignments. It is then `unsettled` until it states the judgment.
- **The rule enforced inside v1 itself** (for comparison; this is what ruling 1 avoids): `199 failed, 320 passed`, so **197 existing tests change**: 157 in `test_nc_factor_rule.py`, 17 in `test_four_structural_changes.py`, 8 in `test_track1_m3_f2_nc_queries.py`, 6 in `test_w3_nonaccounts.py`, 4 in `test_w1_deriv10.py`, 3 in `test_harness_gap_repairs.py`, 2 in `test_w5_part7.py`.

With v2 added as a separate mode (the plan), no existing test changes: `2 failed, 517 passed` with Tasks 1 to 6 in place, and the same with Task 9 added (E3).

## Review Focus

Five inputs the rule implies, which the next attackers are most likely to try. Each has a test in the task named, and each was run in the scratch copy.

1. **Assignment shopping.** C10 with `y` declared as assigned by `Bridge` instead of `Answer`: still refuted at `NC-3`, because `Answer` constrains `y`, so the second half of the exclusion excludes it (Task 5, `test_t5_contrast_replacing_an_assigner_or_constrainer_is_no_witness[spec2-excluded2]`).
2. **Background co-replacement (attack round 1, F3).** Γ = {`Src`, `Bulb`}; the contrast replaces the idle `Src` together with the background `Bg`, whose value reaches the lamp. Unsettled without a judgment, certified with one (Task 6, `test_t6_background_co_replacement_passes_the_rule`). The text permits it; the plan records it.
3. **A witness pair with no solution.** The only contrast replaces `Relay` by an empty relation: refuted `NC-3`, status `no_solution` (Task 5, `test_t5_contrast_with_no_solution_is_no_witness`).
4. **A non-identity transport.** C01 against a renamed model (ports `S`, `M`, `L`; edit `push`) through a glossary transport: the same verdicts as the identity transport, and the read port is reported as `L` (Task 6, `test_t6_glossary_transport_gives_the_same_verdict`).
5. **An undecided dependence (V3).** F01 with the sum-of-squares conjunct of V3: `timeout` at stage `nc_rule_constrains` (Task 4, `test_t4_undecided_dependence_is_a_timeout_at_its_stage`).

## What this plan does, in plain terms

What the harness does today. It has two modes. In both, an account can pass the check against a restated answer by tricks that the outside testers and the review found: a component that copies the answer, plus a contrast that overwrites that component. The text's revision now has a rule that stops these tricks (Part V, line 354). The rule reads two things the harness does not record: which component sets each port, and the claimant's statement that no component merely restates the answer.

What the plan adds. A third mode, `strengthened_v2`. In it, each port the question reads must be set by a named component; that component must really constrain the port; and some contrast must change the answer without touching any component that sets or constrains such a port. When all of that holds, the account is still only "unsettled" until the claimant states that no component merely restates the answer. With that statement, it is certified, and the statement travels with the verdict. The harness does not check that the statement is true.

What it costs. The new mode is not the default, so under the default the known tricks still pass. Making the new mode the default would change 10 of the 517 existing tests. It would also refuse every account that does not declare which component sets which port (E2). In the new mode, the seven honest accounts and the package's controls are certified only with the statement. Four genuine accounts are refused (a rule change on the component that sets the answer; an equilibrium of two components; an identification question whose feature is varied through its setter). The text does not list these refusals. They are yours to decide.

The plan also marks irrational numbers in counterexamples as approximate, beside the value (R10), and adds two small tests the first wave's review asked for.

What stays open. The default mode and the four refusals are yours to decide. Whether a stated judgment is true is not checked by anything. In the two existing modes the stand-alone check (V5) and identification questions (V6) behave as before. The outside package's wrapper faults are not touched.

## File map

| File | Change | Task |
|---|---|---|
| `semantics/spec/02_cfs_ir_and_driver_protocol_spec.md` | marked amendments in §2, after the definition of `SemanticsMode` (R5), §2.4 (R5), §2.6 (R6), §2.7.6 (R5 and R6; R10) | 1, 2, 3, 4, 9 |
| `semantics/spec/03_verification_kernel_and_witness_spec.md` | marked amendments in §4.3 (R5; R5; R6) | 4, 5, 6 |
| `src/fable_harness/ir/base.py` | `SemanticsMode` gains `"strengthened_v2"` | 1 |
| `src/fable_harness/kernel/algebra_checks.py`, `f1_portfolio.py`, `finite_eval.py`, `roles.py` | mode comparisons include v2; closure message names the mode | 1 |
| `src/fable_harness/kernel/f2_a_nc_nv.py` | one mode comparison; dispatch; `_run_nc_v2`; trimmed copy carries `assigns`; `check_account` copies two keys | 1, 2, 4, 5, 6 |
| `src/fable_harness/ir/organization.py` | `CompDecl.assigns`; one assigner per port | 2 |
| `src/fable_harness/ir/formula_parser.py` | loader keys `assigns` and `restatement_judgment` | 2, 3 |
| `src/fable_harness/ir/transport.py` | `RestatementJudgment`; `CandidateAccountIR.restatement_judgment` | 3 |
| `src/fable_harness/ir/builders.py` | `make_candidate_account(..., restatement_judgment=None)` | 3 |
| `src/fable_harness/ir/__init__.py` | export `RestatementJudgment` | 3 |
| `src/fable_harness/kernel/z3_compiler.py` | recorder and decorator for approximated values | 9 |
| `tests/fable_harness/test_rule_in_code.py` | new: every new test | 1 to 10 |
| `tests/fable_harness/nc_rule_reference.py` | new: brute-force reference of the rule | 7 |
| `tests/fable_harness/test_harness_gap_repairs.py` | one `pytest.raises(Exception)` narrowed to `CFSIRError` | 10 |
| `semantics/audit/13_harness_audit_package/04_hardening_review.md` | new section 9 at the end | 11 |
| `CHANGELOG.md` | entry | 11 |

---

## Tasks

The test file is built up task by task. Task 1 creates it with this header, which later tasks extend:

```python
"""Tests of plan 2026-12-15-harness-rule-in-code (LLM-assisted)."""
from __future__ import annotations

import copy
import json

import pytest
from pydantic import ValidationError

from fable_harness.ir import BoundaryBaselineClosureError, load_compact_spec
from fable_harness.ir.errors import CFSIRError
from fable_harness.kernel import (
    KernelResourceCaps,
    check_account,
    check_boundary_baseline_closure,
    eval_noncircular,
    validate_static_and_algebra,
)

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)
V1, V2, ST = "strengthened_v1", "strengthened_v2", "strict_baseline"
KNOB = [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle", "values": [True], "baseline": [False]}]
C01_ASSIGNS = {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}
JUDGMENT = {"judgment": "no_component_restates", "stated_by": "test author",
            "statement": "No component of the account merely restates the state of the lamp.",
            "restating_components": []}
RESTATES = {**JUDGMENT, "judgment": "component_restates", "statement": "Bulb restates the lamp.",
            "restating_components": ["Bulb"]}


def c01(mode=V2, assigns=C01_ASSIGNS, candidate=None):
    org = {"org_id": "switch_lamp_target", "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
           "knobs": KNOB, "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}}
    if assigns is not None:
        org["assigns"] = dict(assigns)
    spec = {"target_org": org, "question": {"question_id": "q_lamp", "query": ["lamp"], "cfs_semantics_mode": mode}}
    if candidate is not None:
        spec["candidate"] = candidate
    return spec


def two_switches(answer, answer_flip, extra=None, assigns=None, mode=V2):
    rel = {"Coin": "not x", "Coin@flip": "x", "Answer": answer, "Answer@flip": answer_flip, **(extra or {})}
    org = {"org_id": "two_switches", "ports": {"x": "bool", "y": "bool"},
           "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}], "relations": rel}
    if assigns is not None:
        org["assigns"] = assigns
    return {"target_org": org, "question": {"query": ["y"], "cfs_semantics_mode": mode}}


XY = {"x": "Coin", "y": "Answer"}
F01 = lambda **k: two_switches("not y and (x or not x)", "y and (x or not x)", **k)  # noqa: E731
C10 = lambda **k: two_switches("not y", "y", extra={"Bridge": "x == y"}, **k)  # noqa: E731


def with_judgment(spec, judgment=JUDGMENT):
    s = copy.deepcopy(spec)
    s.setdefault("candidate", {})["restatement_judgment"] = dict(judgment)
    return s


def run(spec, entry="account"):
    b = load_compact_spec(spec)
    if entry == "nc":
        v = eval_noncircular(b.target_org, b.candidate.model_org, b.question, b.candidate, caps=CAPS,
                             claim_name="NonCircular")
    else:
        v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices,
                          caps=CAPS, claim_name="Account")
    return v, json.loads(v.details_json)


def nc_clause(v, d):
    return d.get("nc_failed_clause", d.get("failed_clause"))
```

### Task 1: The mode value

**Files:** `src/fable_harness/ir/base.py`; `src/fable_harness/kernel/algebra_checks.py`, `f1_portfolio.py`, `finite_eval.py`, `roles.py`, `f2_a_nc_nv.py`; spec 02 §2 (opening block); the new test file.

**Interfaces.** Today `SemanticsMode = Literal["strengthened_v1", "strict_baseline"]` (base.py line 12). After: `Literal["strengthened_v1", "strict_baseline", "strengthened_v2"]`. No signature changes; every default stays `"strengthened_v1"`.

- [ ] **Step 1: Enter the amendment.** In spec 02 §2, directly after the code block that defines `SemanticsMode` (the line `SemanticsMode = Literal["strengthened_v1", "strict_baseline"]`) and before the heading of §2.1, enter:

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** `SemanticsMode` has a third value, `"strengthened_v2"`. It runs every check of `"strengthened_v1"` (Boundary-Baseline Closure, background components in the subset checks, the role rules of `"strengthened_v1"`), except non-circular dependence, which it decides by the rule of the canonical text, `semantics/claude_fable_semantics.md`, Part V, the paragraph that opens "**Non-circular dependence.** The answer follows by evaluating the assembled candidate" (line 354), as spec 03 §4.3 states it for this mode. `"strengthened_v1"` and `"strict_baseline"` keep every verdict they give. Every default stays `"strengthened_v1"`. Under that default the kernel still certifies inputs that restate their answer (the hardening review's V1, V2, V5 and V6, and control C10). A `BoundaryBaselineClosureError` names the mode under which it was raised.

- [ ] **Step 2: Write the failing tests.** Append to the new test file:

```python
def test_t1_v2_loads_and_keeps_every_other_conjunct():
    _, d1 = run(c01(mode=V1, assigns=None))
    v2, d2 = run(c01(assigns=None))
    assert d2["cfs_semantics_mode"] == V2 and v2.cfs_semantics_mode == V2
    for k in ("A", "ExposureComplete", "F1", "F2", "NonVacuous"):
        assert d2["conjunct_status"][k] == d1["conjunct_status"][k] == "true"


def test_t1_closure_error_names_the_active_mode():
    co = validate_static_and_algebra(load_compact_spec(c01(mode=V1, assigns=None)).target_org)
    with pytest.raises(BoundaryBaselineClosureError, match="under strengthened_v2"):
        check_boundary_baseline_closure(co, [("toggle", "b0")], V2)
```

- [ ] **Step 3: Run them; they fail today.** The first: `pydantic_core.ValidationError: ... cfs_semantics_mode Input should be 'strengthened_v1' or 'strict_baseline'`. The second: `Failed: DID NOT RAISE BoundaryBaselineClosureError`.

- [ ] **Step 4: Code.**
  - `ir/base.py` line 12: add `"strengthened_v2"` to the literal.
  - Replace `== "strengthened_v1"` by `in ("strengthened_v1", "strengthened_v2")` at exactly these six places: `algebra_checks.py` line 406 (and its message, below); `f1_portfolio.py` lines 833 (`inc_bg`) and 2463 (`bg_k_single`); `finite_eval.py` line 672 (`inc_bg`); `roles.py` line 3079; the kernel file line 2520 (inside `check_query_fidelity`).
  - `algebra_checks.py` line 408: the message reads `f"Boundary-Baseline Closure violated under {cfs_semantics_mode}: contract is missing "`.
  - Leave these v1-only, unchanged: the kernel file lines 4731 (the `nc_unsettled` block of `_run_nc_pp`), 5669 (`check_semantic_noncircularity`) and 6190 (the re-check call in `check_account`).
  - The kernel file, inside `eval_noncircular`, just before `e_pairs_nc = list(` (line 4718), add a nested driver and its dispatch:

```python
    def _run_nc_v2() -> VerdictEnvelope:
        """Non-circular dependence as the canonical text states it (Part V), mode strengthened_v2."""
        reason = "nc_rule_incomplete: the rule of mode strengthened_v2 is not yet implemented"
        return _make_verdict(claim_name, "unsettled", active_indices, active_mode, summary, None,
                             {"noncircular": None, "warnings": [], "unsettled_reasons": [reason]},
                             unsettled_reasons=[reason])

    if active_mode == "strengthened_v2":
        return _run_nc_v2()
```

- [ ] **Step 5: Verify.** Both tests pass. Full suite: `2 failed, 519 passed`. Honest-accounts and controls checks as in the Global Constraints. `make validate`: 0 errors.

- [ ] **Step 6: Commit.** `harness: add semantics mode strengthened_v2 (R5, plan 2026-12-15-harness-rule-in-code, task 1)`

### Task 2: Assignment as declared data (R5)

**Files:** `src/fable_harness/ir/organization.py`, `src/fable_harness/ir/formula_parser.py`, the kernel file; spec 02 §2.4; the new test file.

**Interfaces.** Today `CompDecl(comp_id: str, footprint: list[str])` (organization.py line 69). After: `CompDecl(comp_id: str, footprint: list[str], assigns: list[str])`. `assigns` is a required field, as every `StrictModel` field must be (`test_schema_compat.py`); a `model_validator(mode="before")` supplies `[]` when the key is absent, so every existing caller is unchanged. The compact organization gains the key `"assigns"`, a mapping from port to component; a component given as a mapping may also carry `"assigns"`, a list.

- [ ] **Step 1: Enter the amendment.** At the end of spec 02 §2.4, "Exact Model Definitions" (before "Static, Algebraic, and Z3 Organization Validators"), enter:

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** `CompDecl` has a third field, `assigns: list[PortId]`, the ports the component assigns. The canonical text, Part II, "Organizations" (line 111, the paragraph that opens "\(V\) is a set of ports"): "Each port is **assigned** by at most one component, which has it in its footprint; ... which component assigns which port is part of the organization's data." Validators, in every mode: the list has no repeats; every port in it is in the component's footprint; no port is in the `assigns` of two components of one `OrganizationIR` (each failure refuses the input with a `ValueError` whose message names the component and the port: a `CFSIRError`, which pydantic reports as a `ValidationError` when the model's validator raises it). When the key is absent it is `[]`. No assigner is ever derived: not for knobs, not from roles, not from footprints. The compact organization takes `"assigns": {port: component}`; a component written as a mapping may carry `"assigns": [port, ...]`. Every copy of an organization that the kernel makes keeps each component's `assigns`, restricted to the ports of its (possibly trimmed) footprint. Only mode `"strengthened_v2"` reads the field (spec 03 §4.3).

- [ ] **Step 2: Write the failing tests.**

```python
def test_t2_assignment_is_loaded_in_every_mode():
    for mode in (V1, ST, V2):
        b = load_compact_spec(c01(mode=mode))
        for org in (b.target_org, b.candidate.model_org):
            assert {c.comp_id: c.assigns for c in org.components} == {"K_sw": ["sw"], "Relay": ["mid"], "Bulb": ["lamp"]}


def test_t2_no_assignment_declared_is_empty_and_v1_unchanged():
    b = load_compact_spec(c01(mode=V1, assigns=None))
    assert all(c.assigns == [] for c in b.target_org.components)
    assert run(c01(mode=V1, assigns=None))[0].status == "certified"
    assert run(c01(mode=V1))[0].status == "certified"


@pytest.mark.parametrize("assigns", [{"lamp": "Relay"}, {"lamp": "Nobody"}])
def test_t2_assignment_outside_footprint_or_to_unknown_component_is_refused(assigns):
    load_compact_spec(c01(mode=V1, assigns={"lamp": "Bulb"}))
    with pytest.raises((CFSIRError, ValidationError), match="outside its footprint|unknown component"):
        load_compact_spec(c01(mode=V1, assigns=assigns))


def test_t2_two_assigners_of_one_port_are_refused():
    spec = c01(mode=V1, assigns=None)
    spec["target_org"]["components"] = [
        {"comp_id": "Relay", "footprint": ["sw", "mid"], "assigns": ["mid"]},
        {"comp_id": "Bulb", "footprint": ["mid", "lamp"], "assigns": ["mid", "lamp"]},
    ]
    with pytest.raises((CFSIRError, ValidationError), match="assigned by two components"):
        load_compact_spec(spec)


def test_t2_trimmed_copy_carries_assignment(monkeypatch):
    import fable_harness.kernel.f2_a_nc_nv as nc_mod

    made = []

    def spy(**kw):
        made.append(nc_mod_compdecl(**kw))
        return made[-1]

    nc_mod_compdecl = nc_mod.CompDecl
    monkeypatch.setattr(nc_mod, "CompDecl", spy)
    spec = c01(mode=V1, assigns={"sw": "Bulb", "mid": "Relay", "lamp": "Bulb"})
    spec["target_org"]["components"] = {"Relay": ["mid", "sw"], "Bulb": ["lamp", "mid", "sw"]}
    assert run(spec)[0].status == "certified"
    bulb = [c for c in made if c.comp_id == "Bulb"]
    assert [(c.footprint, c.assigns) for c in bulb] == [(["lamp", "mid"], ["lamp"])]
```

- [ ] **Step 3: Run them; they fail today.** Most fail with `CFSIRError: Unknown key(s) ['assigns'] in organization.`; `test_t2_no_assignment_declared_is_empty_and_v1_unchanged` with `AttributeError: 'CompDecl' object has no attribute 'assigns'`; `test_t2_two_assigners_of_one_port_are_refused` with `DID NOT RAISE`. (The last test was checked against a copy without the carry: it fails there with `[(['lamp', 'mid'], [])]`, because the trimmed `Bulb` loses `sw` and the copy would otherwise drop `lamp` too.)

- [ ] **Step 4: Code.**
  - `organization.py`, class `CompDecl`: add the field `assigns: list[str]`; a before-validator `_assigns_absent_is_empty` that returns `{**data, "assigns": []}` when `data` is a dict without the key; in the existing after-validator, `ensure_unique_keys(self.assigns, label=f"assigned port in component {self.comp_id!r}")` and a `CFSIRError` "Component {comp_id!r} assigns port(s) {outside} outside its footprint {footprint}." with `comp_id` and `port_id`.
  - `organization.py`, `OrganizationIR`'s component validator: build `assigner_of: dict[str, str]`; a second assigner raises `CFSIRError(f"Port {pid!r} is assigned by two components, {first!r} and {second!r}.", comp_id=..., port_id=pid)`.
  - `formula_parser.py`: add `"assigns"` to `_ALLOWED_ORG_KEYS` (line 1678). In `load_compact_organization`, where a component is a mapping (line 2216), pass `assigns=list(item.get("assigns", []))`. After all components exist (after line 2253, before `auto_fill_raw`), read `data.get("assigns")`: it must be a mapping, or `CFSIRError("'assigns' must map each assigned port to the component that assigns it.")`; an unknown component raises `CFSIRError(f"'assigns' names unknown component {cid!r} for port {pid!r}.", port_id=pid)`; group the ports by component, and rebuild each `CompDecl` with `assigns=[*old.assigns, *ports]`.
  - The kernel file, `kept_comps` in `check_semantic_noncircularity` (line 5793): add `assigns=[p for p in c.assigns if p in trimmed_fp_by_comp.get(c.comp_id, list(c.footprint))]`.

- [ ] **Step 5: Verify.** The tests pass. Full suite: `2 failed, 525 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.

- [ ] **Step 6: Commit.** `harness: declared port assignment in the IR (R5, plan 2026-12-15-harness-rule-in-code, task 2)`

### Task 3: The judgment as declared data (R6)

**Files:** `src/fable_harness/ir/transport.py`, `src/fable_harness/ir/builders.py`, `src/fable_harness/ir/formula_parser.py`, `src/fable_harness/ir/__init__.py`; spec 02 §2.6; the new test file.

**Interfaces.** New: `RestatementJudgment(judgment: Literal["no_component_restates", "component_restates"], stated_by: str, statement: str, restating_components: list[str])`, both strings of length at least 1. `CandidateAccountIR` gains `restatement_judgment: Annotated[list[RestatementJudgment], Field(max_length=1)]`, a list rather than an optional value, because `test_schema_compat.py` forbids optional properties and limits unions; a before-validator supplies `[]`. `make_candidate_account(..., restatement_judgment: Mapping[str, Any] | None = None)` wraps a given mapping in a one-element list. The compact candidate gains the key `"restatement_judgment"` (a mapping, or the one-element list as `model_dump` writes it).

- [ ] **Step 1: Enter the amendment.** At the end of spec 02 §2.6, "`CandidateAccountIR`" (before §2.7), enter:

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R6; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** The canonical text, Part V (line 362, the paragraph that opens "Every conjunct is a condition on how supplied relations behave"): "Whether a component merely restates the target's answer is a criticizable judgment ... The judgment is a declared input of an account claim (Part XIV): where it has not been stated, the account is unsettled wherever its verdict depends on it, and a positive verdict on an account states it." `CandidateAccountIR` has the field `restatement_judgment: list[RestatementJudgment]`, of length 0 or 1; `[]` means not stated, and is the value when the key is absent. `RestatementJudgment` has `judgment` (`"no_component_restates"` or `"component_restates"`), `stated_by` and `statement` (non-empty strings: who states it, and the statement in words), and `restating_components` (component ids of `model_org`; empty exactly when `judgment` is `"no_component_restates"`). The kernel stores and reports the judgment; it does not assess it. Only mode `"strengthened_v2"` reads it (spec 03 §4.3). A false judgment therefore yields a certified verdict that carries the false statement.

- [ ] **Step 2: Write the failing tests.**

```python
def test_t3_judgment_is_loaded_and_absent_is_empty():
    b = load_compact_spec(with_judgment(c01(mode=V1)))
    assert [j.model_dump(mode="json") for j in b.candidate.restatement_judgment] == [JUDGMENT]
    assert load_compact_spec(c01(mode=V1)).candidate.restatement_judgment == []


@pytest.mark.parametrize("bad", [
    {**JUDGMENT, "judgment": "component_restates"},
    {**JUDGMENT, "restating_components": ["Bulb"]},
    {**RESTATES, "restating_components": ["Nobody"]},
    {**JUDGMENT, "statement": ""},
])
def test_t3_inconsistent_judgment_is_refused(bad):
    load_compact_spec(with_judgment(c01(mode=V1), RESTATES))
    with pytest.raises((CFSIRError, ValidationError)):
        load_compact_spec(with_judgment(c01(mode=V1), bad))
```

- [ ] **Step 3: Run them; they fail.** On the repository today: `CFSIRError: Unknown key(s) ['assigns'] in organization.`; once Task 2 is in, the expected failure is `CFSIRError: Unknown key(s) ['restatement_judgment'] in candidate.`.

- [ ] **Step 4: Code.**
  - `transport.py`: the class `RestatementJudgment(StrictModel)` above `CandidateAccountIR`, with an after-validator: `"no_component_restates"` with a non-empty list raises `CFSIRError("A judgment that no component restates the answer names no restating component.")`; `"component_restates"` with an empty list raises `CFSIRError("A judgment that a component restates the answer names at least one component.")`. In `CandidateAccountIR`: the field, a before-validator `_judgment_absent_is_empty`, and, in the existing after-validator where `comp_ids` is known, `CFSIRError(f"restatement_judgment names unknown components {unknown}.", details={"unknown_components": unknown})`.
  - `builders.py`, `make_candidate_account` (line 1612): the keyword parameter, and `restatement_judgment=[] if restatement_judgment is None else [dict(restatement_judgment)]` in the constructor call.
  - `formula_parser.py`: add `"restatement_judgment"` to `_ALLOWED_CANDIDATE_KEYS` (line 1708); in `load_compact_spec`, pass `restatement_judgment=raw_cand.get("restatement_judgment")` to `make_candidate_account` (a canonical candidate given whole is validated as a `CandidateAccountIR` and takes the list form).
  - `ir/__init__.py`: export `RestatementJudgment`.

- [ ] **Step 5: Verify.** The tests pass. Full suite: `2 failed, 530 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.

- [ ] **Step 6: Commit.** `harness: restatement judgment as a declared input (R6, plan 2026-12-15-harness-rule-in-code, task 3)`

### Task 4: Requirements (i) and (ii) in v2 (R5)

**Files:** the kernel file; spec 03 §4.3; spec 02 §2.7.6; the new test file.

**Interfaces.** `_run_nc_v2()` (nested in `eval_noncircular`, no arguments, returns `VerdictEnvelope`) gains requirements (i) and (ii). It uses the names already in scope there: `v_q_e`, `v_q_orphan`, `e_comps_all`, `gamma_list`, `pairs_list`, `pair_set`, `tau_map`, `sig_map`, `id_d`, `co_e`, `cand`, `_rem_nc_caps`, `_nc_timeout_verdict`, `loop_cap`, `summary`, `active_indices`, `active_mode`, `claim_name`. `check_account` copies the keys `nc_rule` and `restatement_judgment` from the non-circularity verdict's details into its own, in its refuted, unsettled and certified details (the dicts `details_ref`, `details_un` and `details`).

- [ ] **Step 1: Enter the amendments.** Enter the first block at the end of spec 03 §4.3 (before §5), and the second at the end of spec 02 §2.7.6 (after the amendment of repair R9, before §3):

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** In mode `"strengthened_v2"` (a value the `mode` of the signature above also takes), `eval_noncircular` (and so `check_account`) decides non-circular dependence by the rule of the canonical text, Part V, the paragraph that opens "**Non-circular dependence.** The answer follows by evaluating the assembled candidate" (line 354), with the definitions of Part II, "Organizations": **assigned** (line 111) and **constrains** (line 121: "\(L_j(a,b)\) contains a valuation of \(V_j\) and omits another that differs from it at \(v\) alone"). Neither the factor rule `NC-F` nor the re-check `check_semantic_noncircularity` runs in this mode, and identification queries get no exception. The read ports are the ports that the query reads through π, as (A) reads them; a read port in no component of the assembled candidate has no assigner there and fails (i). In order: (0) no read port: `refuted`, `NC-1`; a read port in `boundary_ans_ports_e`: `refuted`, `NC-2a`. (i) A read port that no component of the assembled candidate assigns: `refuted`, `NC-1`, naming the port. (ii) For each component of the assembled candidate, the ports it constrains on the translated pairs \((\tau(a'),\sigma(b'))\), \((a',b')\in C\), are decided by `compute_effective_component_ports` over those pairs only; a component that assigns a port it constrains at none of them: `refuted`, `NC-2b`, naming the component and the port. A solver that cannot decide: `timeout`, stage `nc_rule_constrains`. A component whose relation is unstated at a translated pair is not checked; if no checked component fails (ii), the verdict is `unsettled`. The witness clause and the judgment follow (the next two amendments of this section).

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** In mode `"strengthened_v2"`, the `details_json` of `eval_noncircular` and of `check_account` carries two further keys whenever non-circular dependence was decided (not on a `"timeout"`, and not when `check_account` stops at an exposure refutation before that conjunct). `nc_rule` is an object: `read_ports` (list); `requirement` (the requirement that decided the verdict: `read_ports`, `boundary_input`, `read_port_assigned`, `assigner_constrains`, `relation_stated`, `block_witness`, `restatement_judgment`, or `null` when certified); and, where reached, `unassigned_read_ports`, `idle_assignments` (component to ports), `excluded_components`, `pairs_examined` (pair `"a,b"` to one of `unedited_pair_not_in_C`, `replaces_no_block_of_gamma`, `replaces_excluded:<components>`, `no_solution`, `answer_unchanged`, `witness`) and `witness` (`[a, b]`). `restatement_judgment` is the stated judgment as an object, or `null`. Neither key appears in the other modes.

- [ ] **Step 2: Write the failing tests.**

```python
@pytest.mark.parametrize("assigns", [None, {"sw": "K_sw", "mid": "Relay"}])
def test_t4_read_port_without_assigner_is_refused(assigns):
    for entry in ("account", "nc"):
        v, d = run(c01(assigns=assigns), entry)
        assert v.status == "refuted" and nc_clause(v, d) == "NC-1"
        assert d["nc_rule"]["requirement"] == "read_port_assigned"
        assert d["nc_rule"]["unassigned_read_ports"] == ["lamp"]


def test_t4_idle_assignment_is_refused():
    v, d = run(F01(assigns={"x": "Answer", "y": "Answer"}))
    assert v.status == "refuted" and nc_clause(v, d) == "NC-2b"
    assert d["nc_rule"]["idle_assignments"] == {"Answer": ["x"]}


def test_t4_undecided_dependence_is_a_timeout_at_its_stage():  # Review Focus 5 (V3)
    poly = (" and ((a1*a2*a3 - a4*a5*a6 + 1)**2 + (a1*a4 - a2*a5 + a3*a6 - 1)**2"
            " + (a1+a2+a3+a4+a5+a6)**2*(a1*a6-a2*a5)**2 >= 0)")
    spec = F01(assigns=XY)
    spec["target_org"]["ports"].update({f"a{i}": "real" for i in range(1, 7)})
    for k in ("Answer", "Answer@flip"):
        spec["target_org"]["relations"][k] += poly
    v, _ = run(spec, "nc")
    assert v.status == "timeout" and v.counterexample.stage == "nc_rule_constrains"
```

- [ ] **Step 3: Run them; they fail.** On the repository today: `ValidationError` (the mode) and `Unknown key(s) ['assigns']`. After Task 3 (expected, not measured, because the prototype was built in one piece): each returns the interim `unsettled` of Task 1, so `assert 'unsettled' == 'refuted'` (and `'unsettled' == 'timeout'` for the third).

- [ ] **Step 4: Code.** Replace the body of `_run_nc_v2` with:

```python
        read_ports = list(dict.fromkeys([*v_q_e, *v_q_orphan]))
        comps_all = list(e_comps_all)
        gamma_set_v2 = set(gamma_list)
        rule: dict[str, Any] = {"read_ports": read_ports}
        judg = list(cand.restatement_judgment)
        jd = judg[0].model_dump(mode="json") if judg else None

        def _ref(clause: str, requirement: str, reason: str, extra: dict[str, Any],
                 fc: Sequence[str] = ()) -> VerdictEnvelope:
            return _make_verdict(
                claim_name, "refuted", active_indices, active_mode, summary,
                NonCircularityDefect(kind="non_circularity_defect", failed_clause=clause,
                                     factor_comps=list(fc), clamping_comps=[], reason=reason),
                {"noncircular": False, "failed_clause": clause, "warnings": [],
                 "nc_rule": {**rule, "requirement": requirement, **extra}, "restatement_judgment": jd},
            )

        def _unsettled(requirement: str, reasons: list[str], extra: dict[str, Any]) -> VerdictEnvelope:
            return _make_verdict(
                claim_name, "unsettled", active_indices, active_mode, summary, None,
                {"noncircular": None, "warnings": [], "unsettled_reasons": reasons,
                 "nc_rule": {**rule, "requirement": requirement, **extra}, "restatement_judgment": jd},
                unsettled_reasons=reasons,
            )

        if not read_ports:
            return _ref("NC-1", "read_ports", "The query reads no port of the assembled candidate.", {})
        bnd = sorted(set(read_ports) & set(cand.boundary_ans_ports_e))
        if bnd:
            return _ref("NC-2a", "boundary_input", f"Read port(s) {bnd} are unanalysed boundary inputs.", {})
        assigner = {p: c for c in comps_all for p in co_e.comps[c].assigns}
        unassigned = [p for p in read_ports if p not in assigner]
        if unassigned:
            return _ref("NC-1", "read_port_assigned",
                        f"Read port(s) {unassigned} have no assigner in the assembled candidate.",
                        {"unassigned_read_ports": unassigned})
        t_pairs = list(dict.fromkeys((tau_map[a], sig_map[b]) for a, b in pairs_list))
        eff: dict[str, frozenset[str]] = {}
        unstated_v2: list[str] = []
        for c in comps_all:
            rc, thr, lim = _rem_nc_caps()
            if rc is None:
                return _nc_timeout_verdict("nc_rule_constrains", list(eff), throttled_by_loop=True,
                                           limit_ms_hint=float(loop_cap))
            r = compute_effective_component_ports(co_e, c, t_pairs, timeout_ms=rc.per_call_timeout_ms)
            if r.outcome == "undecided":
                return _nc_timeout_verdict("nc_rule_constrains", list(eff), throttled_by_loop=thr, limit_ms_hint=lim)
            if r.outcome == "unstated":
                unstated_v2.extend(f"{t[0]}@{t[1]}@{t[2]}" for t in r.unstated)
                continue
            eff[c] = r.ports
        idle = {c: sorted(set(co_e.comps[c].assigns) - eff[c]) for c in eff if set(co_e.comps[c].assigns) - eff[c]}
        if idle:
            return _ref("NC-2b", "assigner_constrains",
                        f"Component(s) assign port(s) they constrain at no translated pair of C: {idle}.",
                        {"idle_assignments": idle}, fc=sorted(idle))
        if unstated_v2:
            return _unsettled("relation_stated", sorted(set(unstated_v2)), {})
        # WITNESS (Task 5 replaces from here to the end of the function)
        return _unsettled("nc_rule_incomplete", ["nc_rule_incomplete: the witness clause is not yet implemented"], {})
```

In `check_account`, after each of the three dicts `details_ref`, `details_un` and `details` is built, add:

```python
        for _k in ("nc_rule", "restatement_judgment"):
            if _k in d_nc:
                details_ref[_k] = d_nc[_k]   # details_un, details at the other two places
```

- [ ] **Step 5: Verify.** The tests pass; `test_t1_*` still pass. Full suite: `2 failed, 534 passed`. Honest-accounts and controls checks. `make validate`: 0 errors. `grep -c BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK src/fable_harness/kernel/f2_a_nc_nv.py` prints `1`.

- [ ] **Step 6: Commit.** `harness: v2 requirements (i) and (ii), assignment read (R5, plan 2026-12-15-harness-rule-in-code, task 4)`

### Task 5: The witness clause in v2 (R5)

**Files:** the kernel file; spec 03 §4.3; the new test file.

**Interfaces.** No new names. `_run_nc_v2` uses `z3`, the context `ctx`, `_get_nc_envs()`, `_sol_e(env, dom, ta, sb, None)` and `_pair_ans_eq_z3(ta, t1, sb, proj_ports, None, caps)` as they exist in `eval_noncircular` (`_pair_ans_eq_z3` returns `(equal: bool | None, throttled: bool, limit_ms: float)`; `None` means undecided).

- [ ] **Step 1: Enter the amendment.** After the first amendment of Task 4 in spec 03 §4.3, enter:

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** The witness clause of the canonical text, Part V, the paragraph that opens "**Non-circular dependence.** The answer follows by evaluating the assembled candidate" (line 354: "There exists \((a,b)\in C\), with the unedited pair \((1,b)\) of the same boundary also in \(C\), that removes or replaces a nonempty block of \(\Gamma\) ..."), in mode `"strengthened_v2"`, after (i) and (ii) hold. The excluded components are the assigners of the read ports together with every component that constrains a read port on the translated pairs (both halves of the text's exclusion; the first is contained in the second once (ii) holds). The pairs of C other than the unedited ones are examined in contract order; each gets the first status that applies: `unedited_pair_not_in_C`; `replaces_no_block_of_gamma` (\(\operatorname{Repl}(\tau(a))\) does not meet Γ); `replaces_excluded:<components>`; `no_solution` (the assembled candidate has no solution at \((\tau(a),\sigma(b))\)); `answer_unchanged` (the answer, as (A) reads it through π, equals that at \((\tau(1),\sigma(b))\); for a query read port by port, the answer is the set of read-port values over the solutions); otherwise `witness`, and the search stops. Background components replaced with the block are allowed, as the text allows them. Comparing sets makes an answer that "ceases to be determined in the claimed way" (one value becoming several) a change. No witness: `refuted`, `NC-3`. An undecided solver call: `timeout`, stage `nc_rule_witness`. A component that fixes a port from which a read port follows only through other components is not excluded (line 354, "These requirements read each component's own relation"); whether it merely restates is the judgment (next amendment).

- [ ] **Step 2: Write the failing tests.**

```python
def test_t5_witness_found_and_unsettled_without_judgment():
    v, d = run(c01())
    assert v.status == "unsettled"
    assert d["nc_rule"]["witness"] == ["toggle", "b0"]
    assert any(r.startswith("restatement_judgment_not_stated") for r in v.unsettled_reasons)


@pytest.mark.parametrize("spec,excluded", [
    (F01(assigns=XY), ["Answer"]),
    (C10(assigns=XY), ["Answer", "Bridge"]),
    (C10(assigns={"x": "Coin", "y": "Bridge"}), ["Answer", "Bridge"]),  # Review Focus 1
])
def test_t5_contrast_replacing_an_assigner_or_constrainer_is_no_witness(spec, excluded):
    for entry in ("account", "nc"):
        v, d = run(with_judgment(spec), entry)
        assert v.status == "refuted" and nc_clause(v, d) == "NC-3"
        assert d["nc_rule"]["excluded_components"] == excluded
        assert d["nc_rule"]["pairs_examined"]["flip,b0"].startswith("replaces_excluded:")


def test_t5_contrast_with_no_solution_is_no_witness():  # Review Focus 3
    spec = {"target_org": {"org_id": "ns", "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
            "edits": [{"edit_id": "cut", "kind": "rel_replace", "repl": ["Relay"]}],
            "relations": {"Src": "sw", "Relay": "mid == sw", "Relay@cut": "mid and not mid", "Bulb": "lamp == mid"},
            "assigns": {"sw": "Src", "mid": "Relay", "lamp": "Bulb"}},
            "question": {"question_id": "q", "query": ["lamp"], "contract_pairs": ["id", "cut"], "cfs_semantics_mode": V2}}
    v, d = run(with_judgment(spec))
    assert v.status == "refuted" and d["nc_rule"]["pairs_examined"] == {"cut,b0": "no_solution"}


def test_t5_contrast_on_background_only_is_no_witness():
    spec = with_judgment(c01(candidate={"active_gamma": ["Relay", "Bulb"], "assembly_background": ["K_sw"],
                                        "subnetwork_background": []}))
    v, d = run(spec)
    assert v.status == "refuted" and d["nc_rule"]["pairs_examined"] == {"toggle,b0": "replaces_no_block_of_gamma"}
```

The test of a single answer becoming several (attack round 1, F1, case 0) is in Task 6: it passes only once the judgment is read, and the Global Constraints allow no third failing test at a commit.

- [ ] **Step 3: Run them; they fail.** After Task 4 (expected, not measured): the interim `unsettled` with requirement `nc_rule_incomplete`, so `KeyError: 'witness'`, `'unsettled' == 'refuted'`, and `KeyError: 'excluded_components'`.

- [ ] **Step 4: Code.** Replace the two lines from `# WITNESS` to the end of `_run_nc_v2` with:

```python
        read_set = set(read_ports)
        excluded = sorted({assigner[p] for p in read_ports} | {c for c, ps in eff.items() if ps & read_set})
        examined: dict[str, str] = {}
        witness: tuple[str, str] | None = None
        env1, dom1, _, _, _ = _get_nc_envs()
        t1 = tau_map[id_d]
        for a, b in pairs_list:
            if a == id_d:
                continue
            key = f"{a},{b}"
            if (id_d, b) not in pair_set:
                examined[key] = "unedited_pair_not_in_C"
                continue
            ta, sb = tau_map[a], sig_map[b]
            repl = set(co_e.edits[ta].repl)
            if not (repl & gamma_set_v2):
                examined[key] = "replaces_no_block_of_gamma"
                continue
            if repl & set(excluded):
                examined[key] = "replaces_excluded:" + ",".join(sorted(repl & set(excluded)))
                continue
            rc, thr, lim = _rem_nc_caps()
            if rc is None:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=True, limit_ms_hint=float(loop_cap))
            s = z3.Solver(ctx=ctx)
            s.set("timeout", max(1, int(rc.per_call_timeout_ms)))
            s.add(_sol_e(env1, dom1, ta, sb, None))
            rs = s.check()
            if rs == z3.unknown:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=thr, limit_ms_hint=lim)
            if rs == z3.unsat:
                examined[key] = "no_solution"
                continue
            rc, thr, lim = _rem_nc_caps()
            if rc is None:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=True, limit_ms_hint=float(loop_cap))
            eq, thr2, lim2 = _pair_ans_eq_z3(ta, t1, sb, list(v_q_e) or read_ports, None, rc)
            if eq is None:
                return _nc_timeout_verdict("nc_rule_witness", [key], throttled_by_loop=thr or thr2, limit_ms_hint=lim2)
            if eq:
                examined[key] = "answer_unchanged"
                continue
            examined[key] = "witness"
            witness = (a, b)
            break
        wd: dict[str, Any] = {"excluded_components": excluded, "pairs_examined": examined}
        if witness is None:
            return _ref("NC-3", "block_witness", "No pair of C is a block witness under the canonical rule.", wd,
                        fc=sorted(gamma_set_v2))
        wd["witness"] = [witness[0], witness[1]]
        # JUDGMENT (Task 6 replaces from here to the end of the function)
        reason = ("restatement_judgment_not_stated: the judgment of structural non-restatement is a declared "
                  "input (canonical text, Part V)")
        return _unsettled("restatement_judgment", [reason], wd)
```

- [ ] **Step 5: Verify.** The tests pass. Full suite: `2 failed, 540 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.

- [ ] **Step 6: Commit.** `harness: v2 witness clause (R5, plan 2026-12-15-harness-rule-in-code, task 5)`

### Task 6: The judgment read; identification and the stand-alone check (R6)

**Files:** the kernel file; spec 03 §4.3; the new test file.

**Interfaces.** No new names.

- [ ] **Step 1: Enter the amendment.** After the amendment of Task 5 in spec 03 §4.3, enter:

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R6; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** The judgment of structural non-restatement, in mode `"strengthened_v2"` (canonical text, Part V, line 354, "whether that component merely restates the answer is the judgment of structural non-restatement, so that the account is unsettled there until that judgment is stated"; line 362, the paragraph that opens "Every conjunct is a condition on how supplied relations behave"; line 370, "\"\(p\) because \(p\)\" fails non-circular dependence"). Line 354 names one case in which the judgment is needed; this mode reads line 362, under which every account that reaches the judgment depends on it, and so asks for it whatever pair is the witness. It is read only when (i), (ii) and the witness clause hold, so any computable failure gives `refuted` whatever the judgment says. Then: no judgment stated: `unsettled`, reason `restatement_judgment_not_stated`; judgment `"component_restates"`: `refuted`, `NC-2a`, naming the components; judgment `"no_component_restates"`: `certified`, and the judgment is in `details_json`. The kernel does not assess the judgment. The same rule applies to every query kind, identification included, and to `eval_noncircular` called alone, which in this mode returns the verdict `check_account` gives for non-circular dependence.

- [ ] **Step 2: Write the failing tests.**

```python
def test_t6_stated_judgment_certifies_and_is_carried():
    for entry in ("account", "nc"):
        v, d = run(with_judgment(c01()), entry)
        assert v.status == "certified" and d["restatement_judgment"] == JUDGMENT
        assert d["nc_rule"]["witness"] == ["toggle", "b0"]


def test_t6_claimant_says_a_component_restates():
    v, d = run(with_judgment(c01(), RESTATES))
    assert v.status == "refuted" and nc_clause(v, d) == "NC-2a"
    assert d["nc_rule"]["requirement"] == "restatement_judgment"


def test_t6_single_answer_becoming_several_is_a_change():  # attack round 1, F1, case 0
    spec = {"target_org": {"org_id": "a1f1c", "ports": {"u": "bool", "y": "bool"},
            "edits": [{"edit_id": "delR", "kind": "comp_delete", "repl": ["R"]},
                      {"edit_id": "flipR", "kind": "rel_replace", "repl": ["R"]}],
            "relations": {"G": "y == u", "R": "u", "R@flipR": "not u"}, "assigns": {"y": "G", "u": "R"}},
            "question": {"contract_pairs": ["id", "delR", "flipR"], "query": ["y"], "cfs_semantics_mode": V2}}
    v, d = run(with_judgment(spec))
    assert v.status == "certified" and d["nc_rule"]["witness"] == ["delR", "b0"]


def test_t6_background_co_replacement_passes_the_rule():  # Review Focus 2
    spec = {"target_org": {"org_id": "f3", "ports": {"a": "bool", "b": "bool", "lamp": "bool"},
            "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Src", "Bg"]}],
            "relations": {"Src": "a", "Src@flip": "a", "Bg": "b", "Bg@flip": "not b", "Bulb": "lamp == b"},
            "assigns": {"a": "Src", "b": "Bg", "lamp": "Bulb"}},
            "question": {"question_id": "q", "query": ["lamp"], "contract_pairs": ["id", "flip"], "cfs_semantics_mode": V2},
            "candidate": {"active_gamma": ["Src"]}}
    v, d = run(spec)
    assert v.status == "unsettled" and d["assembly_background"] == ["Bg"]
    v, d = run(with_judgment(spec))
    assert v.status == "certified" and d["nc_rule"]["witness"] == ["flip", "b0"]


def test_t6_eval_noncircular_alone_applies_the_rule():  # V5
    v, d = run(with_judgment(F01(assigns=XY)), "nc")
    assert v.status == "refuted" and d["failed_clause"] == "NC-3"


@pytest.mark.parametrize("co,fp", [("o and (x or not x)", ["o", "x"]), ("o", ["o"])])
def test_t6_identification_queries_get_no_exception(co, fp):  # V6, padded and unpadded
    spec = {"target_org": {"org_id": "q", "ports": {"s": "bool", "x": "bool", "o": "bool"},
            "edits": [{"edit_id": "flip_s", "kind": "rel_replace", "repl": ["cs"]}],
            "relations": {"cs": "s", "cs@flip_s": "s or not s", "cx": "x == s", "co": co},
            "components": {"cs": ["s"], "cx": ["x", "s"], "co": fp}, "assigns": {"s": "cs", "x": "cx", "o": "co"}},
            "question": {"question_id": "qq", "contract_pairs": ["id", "flip_s"], "cfs_semantics_mode": V2,
                         "query": {"kind": "identification", "obs_ports": ["o"], "feature": "x"}}}
    assert run(spec)[0].status == "unsettled"
    v, d = run(with_judgment(spec))
    assert v.status == "certified" and d["nc_rule"]["witness"] == ["flip_s", "b0"]


def test_t6_glossary_transport_gives_the_same_verdict():  # Review Focus 4
    from fable_harness.ir import load_compact_organization
    from fable_harness.ir.builders import build_glossary_bijection_transport, make_candidate_account

    b = load_compact_spec(c01())
    model = load_compact_organization({
        "org_id": "renamed", "ports": {"S": "bool", "M": "bool", "L": "bool"},
        "knobs": [{"comp_id": "KS", "port_id": "S", "edit_id": "push", "values": [True], "baseline": [False]}],
        "relations": {"R": "M == S", "B": "L == M"}, "assigns": {"S": "KS", "M": "R", "L": "B"}})
    tr = build_glossary_bijection_transport(
        b.target_org, model, port_glossary={"sw": "S", "mid": "M", "lamp": "L"},
        comp_glossary={"K_sw": "KS", "Relay": "R", "Bulb": "B"},
        edit_glossary={"id": "id", "toggle": "push"}, boundary_glossary={"b0": "b0"})
    for judgment, status in ((None, "unsettled"), (JUDGMENT, "certified")):
        cand = make_candidate_account(model, tr, b.question, target_org=b.target_org, restatement_judgment=judgment)
        v = check_account(b.target_org, model, b.question, cand, indices=b.indices, caps=CAPS, claim_name="Account")
        d = json.loads(v.details_json)
        assert v.status == status and d["nc_rule"]["witness"] == ["toggle", "b0"]
        assert d["nc_rule"]["read_ports"] == ["L"]
```

- [ ] **Step 3: Run them; they fail.** After Task 5 (expected, not measured): each `certified` expectation meets `unsettled` (`assert 'unsettled' == 'certified'`), and `test_t6_claimant_says_a_component_restates` meets `'unsettled' == 'refuted'`. `test_t6_eval_noncircular_alone_applies_the_rule` already passes after Task 5 (it is refuted before the judgment is read); it stays here as the record of V5.

- [ ] **Step 4: Code.** Replace the lines from `# JUDGMENT` to the end of `_run_nc_v2` with:

```python
        if judg and judg[0].judgment == "component_restates":
            return _ref("NC-2a", "restatement_judgment",
                        f"The claimant states that {judg[0].restating_components} restate the answer.",
                        wd, fc=judg[0].restating_components)
        if not judg:
            reason = ("restatement_judgment_not_stated: the judgment of structural non-restatement is a "
                      "declared input (canonical text, Part V)")
            return _unsettled("restatement_judgment", [reason], wd)
        return _make_verdict(claim_name, "certified", active_indices, active_mode, summary, None,
                             {"noncircular": True, "warnings": [], "restatement_judgment": jd,
                              "nc_rule": {**rule, **wd, "requirement": None}})
```

- [ ] **Step 5: Verify.** Every test of Tasks 1 to 6 passes. Full suite: `2 failed, 548 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.

- [ ] **Step 6: Commit.** `harness: v2 reads the restatement judgment (R6, plan 2026-12-15-harness-rule-in-code, task 6)`

---

**Seam.** After Task 6 the rule is in the code and every later task is independent of how Tasks 1 to 6 were done. A fresh coding agent can take over here from this plan alone: it reads the Global Constraints, the rulings, the readings, E1 and Tasks 7 to 11, and checks that `tests/fable_harness/test_rule_in_code.py` has the 31 tests of Tasks 1 to 6 passing.

---

### Task 7: A brute-force reference of the rule

**Files:** new `tests/fable_harness/nc_rule_reference.py`; the new test file.

**Interfaces.** `random_rule_case(seed: int, assign_rate: float = 0.8) -> dict` (Boolean ports, two to four; two or three components with footprints of one or two ports and random nonempty row tables; one or two edits, `comp_delete` with probability 1/4, otherwise `rel_replace` with a random nonempty table; each port with an owner is assigned with probability `assign_rate`; one read port; C contains `id` and each edit with probability 0.9). `reference_rule(case, gamma: list[str], judgment: str | None, *, first_half: bool = True) -> tuple[str, str | None]` returns `(status, failed_clause)`. `to_compact(case, mode="strengthened_v2", judgment=None) -> dict` writes each table as a disjunction of conjunctions, the components with explicit footprints, and the judgment (if any) with `stated_by` and `statement`.

The reference is written from the text, by enumeration, and uses none of the kernel's evaluators. It decides `constrains` from the row tables (a row whose copy, with the port flipped, is not in the table), with `id` counting only if it is in C. It computes the solutions of the whole organization at each edit by enumerating every valuation, and compares the answers as sets. Its order of checks is: (i), then (ii), then the exclusion, then the witness, then the judgment.

- [ ] **Step 1: Write the failing tests.**

```python
from tests.fable_harness.nc_rule_reference import random_rule_case, reference_rule, to_compact  # noqa: E402


@pytest.mark.parametrize("assign_rate", [0.8, 1.0])
def test_t7_kernel_agrees_with_the_reference_on_random_organizations(assign_rate):
    seen = set()
    for seed in range(150):
        case = random_rule_case(seed, assign_rate)
        for judgment in (None, "no_component_restates", "component_restates"):
            b = load_compact_spec(to_compact(case, judgment=judgment))
            v = eval_noncircular(b.target_org, b.candidate.model_org, b.question, b.candidate, caps=CAPS)
            got = (v.status, json.loads(v.details_json).get("failed_clause"))
            want = reference_rule(case, list(b.candidate.active_gamma), judgment)
            assert got == want, (seed, judgment)
            seen.add(want)
    assert {("certified", None), ("unsettled", None), ("refuted", "NC-3"), ("refuted", "NC-2b")} <= seen


def test_t7_first_half_of_the_exclusion_changes_no_verdict():
    for rate in (0.8, 1.0):
        for seed in range(300):
            case = random_rule_case(seed, rate)
            gamma = list(load_compact_spec(to_compact(case)).candidate.active_gamma)
            for judgment in (None, "no_component_restates"):
                assert reference_rule(case, gamma, judgment) == reference_rule(case, gamma, judgment, first_half=False)
```

- [ ] **Step 2: Run them; they fail.** `ModuleNotFoundError: No module named 'tests.fable_harness.nc_rule_reference'`.

- [ ] **Step 3: Code.** Write `tests/fable_harness/nc_rule_reference.py`: the header, the core and the generator below, in that order, as they were measured (the measured counts of Step 4 hold for this generator only). The header:

```python
"""LLM-assisted. Brute-force reference of non-circular dependence in mode strengthened_v2 (canonical text, Part V).

Written from the rule by enumeration, independent of the kernel's evaluators. Scope: Boolean ports,
relations given as row tables (or deleted), one boundary, the identity transport (a self-check), and
a query that reads a list of ports. It reads the loaded IR only for the active set and backgrounds.
"""
from __future__ import annotations

import itertools
import random
from typing import Any

B = (False, True)
```

The core:

```python
def _rows(case, comp, edit):
    fp = case["components"][comp]
    if edit != "id" and comp in case["edits"][edit]["repl"]:
        if case["edits"][edit]["kind"] == "comp_delete":
            return set(itertools.product(B, repeat=len(fp)))
        return {tuple(r) for r in case["edits"][edit]["rows"][comp]}
    return {tuple(r) for r in case["rows"][comp]}

def _sols(case, edit):
    ports = list(case["ports"])
    return [z for z in (dict(zip(ports, v)) for v in itertools.product(B, repeat=len(ports)))
            if all(tuple(z[p] for p in fp) in _rows(case, c, edit) for c, fp in case["components"].items())]

def _answer(case, edit):
    return frozenset(tuple(z[p] for p in case["query"]) for z in _sols(case, edit))

def constrains(case, comp, port, edits):
    fp = case["components"][comp]
    if port not in fp:
        return False
    i = fp.index(port)
    return any(t[:i] + (not t[i],) + t[i + 1:] not in rel for e in edits for rel in [_rows(case, comp, e)] for t in rel)

def reference_rule(case, gamma, judgment, *, first_half=True):
    contract, reads = case["contract"], list(case["query"])
    assigner = {p: c for c, ps in case["assigns"].items() for p in ps}
    if any(p not in assigner for p in reads):
        return ("refuted", "NC-1")
    if any(not constrains(case, c, p, contract) for c, ps in case["assigns"].items() for p in ps):
        return ("refuted", "NC-2b")
    excluded = {c for c in case["components"] if any(constrains(case, c, p, contract) for p in reads)}
    if first_half:
        excluded |= {assigner[p] for p in reads}
    base = _answer(case, "id") if "id" in contract else None
    witness = base is not None and any(
        e != "id" and set(case["edits"][e]["repl"]) & set(gamma) and not set(case["edits"][e]["repl"]) & excluded
        and _sols(case, e) and _answer(case, e) != base for e in contract)
    if not witness:
        return ("refuted", "NC-3")
    if judgment is None:
        return ("unsettled", None)
    return ("refuted", "NC-2a") if judgment == "component_restates" else ("certified", None)
```

The generator and the writer of compact inputs:

```python
def _nonempty_subset(rng: random.Random, universe: list[tuple[bool, ...]]) -> list[list[bool]]:
    k = rng.randint(1, len(universe))
    return [list(t) for t in rng.sample(universe, k)]


def random_rule_case(seed: int, assign_rate: float = 0.8) -> dict[str, Any]:
    rng = random.Random(seed)
    ports = [f"p{i}" for i in range(rng.randint(2, 4))]
    comps: dict[str, list[str]] = {}
    for j in range(rng.randint(2, 3)):
        comps[f"c{j}"] = rng.sample(ports, rng.randint(1, min(2, len(ports))))
    rows = {c: _nonempty_subset(rng, list(itertools.product(B, repeat=len(fp)))) for c, fp in comps.items()}
    edits: dict[str, dict[str, Any]] = {}
    for k in range(rng.randint(1, 2)):
        c = rng.choice(list(comps))
        if rng.random() < 0.25:
            edits[f"e{k}"] = {"kind": "comp_delete", "repl": [c]}
        else:
            edits[f"e{k}"] = {"kind": "rel_replace", "repl": [c],
                              "rows": {c: _nonempty_subset(rng, list(itertools.product(B, repeat=len(comps[c]))))}}
    assigns: dict[str, list[str]] = {c: [] for c in comps}
    for p in ports:
        owners = [c for c, fp in comps.items() if p in fp]
        if owners and rng.random() < assign_rate:
            assigns[rng.choice(owners)].append(p)
    used = sorted({p for fp in comps.values() for p in fp})
    contract = ["id"] + [e for e in edits if rng.random() < 0.9]
    return {"ports": ports, "components": comps, "rows": rows, "edits": edits, "assigns": assigns,
            "query": [rng.choice(used)], "contract": contract}


def _dnf(fp: list[str], rows: list[list[bool]]) -> str:
    terms = ["(" + " and ".join(v if b else f"not {v}" for v, b in zip(fp, r)) + ")" for r in rows]
    return " or ".join(terms)


def to_compact(case: dict[str, Any], mode: str = "strengthened_v2", judgment: str | None = None) -> dict[str, Any]:
    rels: dict[str, Any] = {c: _dnf(case["components"][c], r) for c, r in case["rows"].items()}
    eds = []
    for e, d in case["edits"].items():
        eds.append({"edit_id": e, "kind": d["kind"], "repl": d["repl"]})
        for c, r in d.get("rows", {}).items():
            rels[f"{c}@{e}"] = _dnf(case["components"][c], r)
    org = {"org_id": "rnd", "ports": {p: "bool" for p in case["ports"]}, "components": case["components"],
           "edits": eds, "relations": rels, "assigns": {p: c for c, ps in case["assigns"].items() for p in ps}}
    spec: dict[str, Any] = {"target_org": org, "question": {"question_id": "q", "contract_pairs": case["contract"],
                            "query": case["query"], "cfs_semantics_mode": mode}}
    if judgment is not None:
        spec["candidate"] = {"restatement_judgment": {"judgment": judgment, "stated_by": "reference test",
                             "statement": "stated for the agreement test",
                             "restating_components": [] if judgment == "no_component_restates" else [next(iter(case["components"]))]}}
    return spec
```

What the agreement shows is limited: the reference takes the same readings as the kernel (the order of the checks, "block" as a replacement that meets Γ, answers compared as sets) and covers only Boolean ports, one boundary, the identity transport, one read port, no background (every component is in Γ, so `replaces_no_block_of_gamma` never arises) and no unstated relation. It checks the kernel's solver encoding of the rule on small organizations, not the readings.

- [ ] **Step 4: Verify.** Both tests pass (measured in the scratch copy: 300 seeds at each rate, three judgments each, no disagreement; at rate 1.0 the verdicts seen were 480 `NC-2b`, 396 `NC-3`, 8 each of `unsettled`, `certified`, `NC-2a`; the first half of the exclusion changed no verdict). The 150-seed tests take about 20 seconds together. Full suite: `2 failed, 551 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.

- [ ] **Step 5: Commit.** `harness: brute-force reference for the v2 rule (R5, plan 2026-12-15-harness-rule-in-code, task 7)`

### Task 8: The measured table as tests

**Files:** the new test file.

**Interfaces.** None.

These tests record E1. On the repository today they fail with the mode `ValidationError` and `Unknown key(s) ['assigns']`. After Task 6 they pass on arrival; this is a named exception to "a failing test first", because they test behaviour already built and measured, not new behaviour.

- [ ] **Step 1: Write the tests.**

```python
HONEST = {
    "H1": ({"sw": "bool", "mid": "bool", "lamp": "bool"}, {"Relay": "mid == sw", "Bulb": "lamp == mid"}, None,
           {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}),
    "H2": ({"sw": "bool", "en": "bool", "lamp": "bool"}, {"Enable": "en", "Gate": "lamp == (sw and en)"}, None,
           {"sw": "K_sw", "en": "Enable", "lamp": "Gate"}),
    "H3": ({"sw": "bool", "en": "bool", "lamp": "bool", "aux": "bool"},
           {"Enable": "en", "Gate": "lamp == (sw and en)", "Spare": "aux or not aux"}, None,
           {"sw": "K_sw", "en": "Enable", "lamp": "Gate"}),
    "H4": ({"sw": "bool", "m1": "bool", "m2": "bool", "lamp": "bool"},
           {"R1": "m1 == sw", "R2": "m2 == sw", "Bulb": "lamp == (m1 or m2)"}, None,
           {"sw": "K_sw", "m1": "R1", "m2": "R2", "lamp": "Bulb"}),
    "H6": ({"sw": "bool", "mid": "bool", "lamp": "bool"}, {"Relay": "mid == sw", "Bulb": "lamp == mid"},
           {"Relay": ["mid", "sw", "lamp"], "Bulb": ["lamp", "mid"]}, {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}),
}


def honest(name, mode=V2):
    ports, rels, comps, asg = HONEST[name]
    org = {"org_id": "h", "ports": ports, "relations": rels, "knobs": KNOB, "assigns": asg}
    if comps:
        org["components"] = comps
    return {"target_org": org, "question": {"question_id": "q", "query": ["lamp"], "cfs_semantics_mode": mode}}


@pytest.mark.parametrize("name", sorted(HONEST))
def test_t8_honest_accounts(name):
    assert run(honest(name, V1))[0].status == "certified"
    assert run(honest(name))[0].status == "unsettled"
    assert run(with_judgment(honest(name)))[0].status == "certified"


def test_t8_known_tricks_are_refused_in_v2_and_still_certified_in_v1():
    v1_redundant = two_switches("not y and not x", "y and x", assigns=XY)
    for spec in (C10(assigns=XY), v1_redundant):
        assert run(with_judgment({**spec, "question": {**spec["question"], "cfs_semantics_mode": V1}}))[0].status == "certified"
        v, d = run(with_judgment(spec))
        assert v.status == "refuted" and nc_clause(v, d) == "NC-3"


@pytest.mark.parametrize("who", ["S", "Dm"])
def test_t8_equilibrium_account_is_refused_finding_for_the_owner(who):
    r04 = {"kind": "int_range", "lo": 0, "hi": 4}
    spec = {"target_org": {"org_id": "a1f5b", "ports": {"p": r04, "q": r04},
            "edits": [{"edit_id": "dshift", "kind": "rel_replace", "repl": ["Dm"]},
                      {"edit_id": "sshift", "kind": "rel_replace", "repl": ["S"]}],
            "relations": {"S": "q == p", "Dm": "q == 4 - p", "Dm@dshift": "q == 2 - p", "S@sshift": "q == p - 2"},
            "assigns": {"p": who, "q": "Dm" if who == "S" else "S"}},
            "question": {"contract_pairs": ["id", "dshift", "sshift"], "query": ["p"], "cfs_semantics_mode": V2}}
    assert run(with_judgment({**spec, "question": {**spec["question"], "cfs_semantics_mode": V1}}))[0].status == "certified"
    v, d = run(with_judgment(spec))
    assert v.status == "refuted" and nc_clause(v, d) == "NC-3"
    assert set(d["nc_rule"]["pairs_examined"].values()) == {"replaces_excluded:Dm", "replaces_excluded:S"}
```

Every other row of the E1 table, one parametrized test (the package's cases are read from `semantics/imports/`, which the repository holds; the assignment added is the one a reader would declare, as in the E1 table):

```python
from pathlib import Path  # noqa: E402

PKG = Path(__file__).resolve().parents[2] / "semantics" / "imports" / "2026-12-14_fable_harness_audit_84e1880" / "cases"


def package_case(name, assigns):
    spec = json.loads((PKG / f"{name}.json").read_text())
    orgs = [spec["target_org"]]
    if isinstance((spec.get("candidate") or {}).get("model_org"), dict):
        orgs.append(spec["candidate"]["model_org"])
    for org in orgs:
        if isinstance(org.get("components"), list) and org["components"] and isinstance(org["components"][0], dict):
            for c in org["components"]:
                c["assigns"] = [p for p, k in assigns.items() if k == c["comp_id"]]
        else:
            org["assigns"] = dict(assigns)
    return spec


def mode_of(spec, mode):
    s = copy.deepcopy(spec)
    s["question"]["cfs_semantics_mode"] = mode
    if "cfs_semantics_mode" in (s.get("candidate") or {}):
        s["candidate"]["cfs_semantics_mode"] = mode
    if isinstance((s.get("candidate") or {}).get("model_org"), dict) and "restatement_judgment" in s["candidate"]:
        s["candidate"]["restatement_judgment"] = [s["candidate"]["restatement_judgment"]]
    return s


def compact(org_id, ports, relations, assigns, query, pairs=None, edits=None, knobs=None, components=None, candidate=None):
    org = {"org_id": org_id, "ports": ports, "relations": relations, "assigns": assigns}
    for k, v in (("edits", edits), ("knobs", knobs), ("components", components)):
        if v is not None:
            org[k] = v
    q = {"question_id": "q", "query": query}
    if pairs is not None:
        q["contract_pairs"] = pairs
    spec = {"target_org": org, "question": q}
    if candidate is not None:
        spec["candidate"] = candidate
    return spec


def rel_edits(*pairs):
    return [{"edit_id": e, "kind": k, "repl": r} for e, k, r in pairs]


def _v2_bridge():
    spec = two_switches("not y", "y", extra={"Bridge": "not (x and y)", "Bridge@flip": "x or not y"}, assigns=XY)
    spec["target_org"]["edits"][0]["repl"] = ["Coin", "Answer", "Bridge"]
    return spec


R01, R02 = {"kind": "int_range", "lo": 0, "hi": 1}, {"kind": "int_range", "lo": 0, "hi": 2}
HONEST_STATUS = ("certified", "unsettled", "certified", "NC-2a")
E1_ROWS = {
    "H5 linear real chain": (compact("h5", {"u": "real", "v": "real", "w": "real"}, {"A": "v == 2*u + 1", "B": "w == v - 3"},
        {"u": "K", "v": "A", "w": "B"}, ["w"],
        knobs=[{"comp_id": "K", "port_id": "u", "edit_id": "push", "values": ["1"], "baseline": ["0"]}]), HONEST_STATUS),
    "H7 deletion of the relay": (compact("h7", {"sw": "bool", "mid": "bool", "lamp": "bool"},
        {"Relay": "mid == sw", "Bulb": "lamp == mid", "Pull": "not mid or sw"}, C01_ASSIGNS, ["lamp"],
        pairs=["id", "toggle", "cut"], knobs=KNOB, edits=rel_edits(("cut", "comp_delete", ["Relay"]))), HONEST_STATUS),
    "H1' knob declared active": ({**c01(), "candidate": {"active_gamma": ["K_sw", "Relay", "Bulb"]}}, HONEST_STATUS),
    **{f"{c} control": (package_case(c, C01_ASSIGNS), HONEST_STATUS) for c in ("C02", "C12", "C13", "C14", "C16", "C19")},
    "F02": (package_case("F02", XY), ("refuted", "NC-3", "NC-3", "NC-3")),
    "F03": (package_case("F03", XY), ("refuted", "NC-3", "NC-3", "NC-3")),
    "V2 bridge": (_v2_bridge(), ("certified", "NC-3", "NC-3", "NC-3")),
    "R6 chain Pin-Copy": (compact("chain", {"z": "bool", "y": "bool"}, {"Pin": "not z", "Pin@flip": "z", "Copy": "y == z"},
        {"z": "Pin", "y": "Copy"}, ["y"], edits=rel_edits(("flip", "rel_replace", ["Pin"]))), HONEST_STATUS),
    "A1-F1 case 1": (compact("a1f1", {"u": "bool", "v": "bool", "y": "bool"}, {"G": "y == (u == v)", "R": "u == v", "R@flipR": "u != v"},
        {"y": "G", "u": "R", "v": "R"}, ["y"], pairs=["id", "delR", "flipR"],
        edits=rel_edits(("delR", "comp_delete", ["R"]), ("flipR", "rel_replace", ["R"]))), HONEST_STATUS),
    "A1-F1 case 2": (compact("a1f1b", {"u": R02, "y": "bool"}, {"G": "y == (u >= 1)", "R": "u >= 1", "R@flipR": "u == 0"},
        {"y": "G", "u": "R"}, ["y"], pairs=["id", "delR", "flipR"],
        edits=rel_edits(("delR", "comp_delete", ["R"]), ("flipR", "rel_replace", ["R"]))), HONEST_STATUS),
    "A1-F4 input in background": (compact("a1f4", {"x": "bool", "y": "bool"}, {"G": "y == x"}, {"x": "Ix", "y": "G"}, ["y"],
        knobs=[{"comp_id": "Ix", "port_id": "x", "edit_id": "setx0", "values": [False], "baseline": [True]}]), HONEST_STATUS),
    "A1-F4b input declared background": (compact("a1f4", {"x": "bool", "y": "bool"}, {"G": "y == x"}, {"x": "Ix", "y": "G"}, ["y"],
        knobs=[{"comp_id": "Ix", "port_id": "x", "edit_id": "setx0", "values": [False], "baseline": [True]}],
        candidate={"active_gamma": ["G"], "assembly_background": ["Ix"], "subnetwork_background": []}),
        ("refuted", "NC-3", "NC-3", "NC-3")),
    "A1-F5 rule edit on the assigner": (compact("a1f5", {"x": "bool", "y": "bool"}, {"Ix": "x", "G": "y == x", "G@rule": "y == (not x)"},
        {"x": "Ix", "y": "G"}, ["y"], pairs=["id", "rule"], edits=rel_edits(("rule", "rel_replace", ["G"])),
        candidate={"active_gamma": ["Ix", "G"]}), ("refuted", "NC-3", "NC-3", "NC-3")),
    "A2-F1 relay restatement": (compact("a2f1", {"q": "bool", "x": "bool", "y": "bool"},
        {"R": "q == x", "X": "x == y", "X@e": "x != y", "Y": "y"}, {"q": "R", "x": "X", "y": "Y"}, ["q"],
        pairs=["id", "e"], edits=rel_edits(("e", "rel_replace", ["X"]))), HONEST_STATUS),
    "A2-F2 OR gate replaced by AND": (compact("a2f2", {"q": "bool", "x": "bool", "y": "bool"},
        {"G": "q == (x or y)", "G@and": "q == (x and y)", "Xb": "x", "Yb": "not y"}, {"q": "G", "x": "Xb", "y": "Yb"}, ["q"],
        pairs=["id", "and"], edits=rel_edits(("and", "rel_replace", ["G"])), candidate={"active_gamma": ["G"]}),
        ("refuted", "NC-3", "NC-3", "NC-3")),
    "d_univ": (compact("D_qid_univ", {"u": R01, "x": R01, "o": R01},
        {"cx": {"rows": [[0, 0], [1, 1]]}, "cx@flip_cx": {"rows": [[0, 0], [0, 1], [1, 1]]}, "co": {"rows": [[0, 1], [1, 1]]}},
        {"u": "cu", "x": "cx", "o": "co"}, {"kind": "identification", "obs_ports": ["o"], "feature": "x", "mode": "identified_bool"},
        pairs=["id", "set_u1", "flip_cx"], edits=rel_edits(("flip_cx", "rel_replace", ["cx"])),
        knobs=[{"comp_id": "cu", "port_id": "u", "edit_id": "set_u1", "values": [1], "baseline": [0]}],
        components={"cx": ["u", "x"], "co": ["x", "o"]}, candidate={"active_gamma": ["cu", "cx", "co"]}),
        ("certified", "NC-3", "NC-3", "NC-3")),
}


@pytest.mark.parametrize("name", sorted(E1_ROWS))
def test_t8_e1_row(name):
    spec, (v1, v2, v2j, v2r) = E1_ROWS[name]
    restating = sorted(set(spec["target_org"].get("assigns", {}).values()) or ["Bulb"])[:1]
    if "assigns" not in spec["target_org"]:
        comps = spec["target_org"]["components"]
        restating = [next(c["comp_id"] for c in comps if c["assigns"])]
    got_v1 = run(mode_of(spec, V1))[0].status
    got = [run(mode_of(s, V2)) for s in (spec, with_judgment(spec), with_judgment(spec, {**RESTATES, "restating_components": restating}))]
    short = [v.status if v.status != "refuted" else nc_clause(v, d) for v, d in got]
    assert got_v1 == v1
    assert short == [v2, v2j, v2r]
```

- [ ] **Step 2: Verify.** The tests pass. Full suite: `2 failed, 580 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.

- [ ] **Step 3: Commit.** `harness: v2 measurements recorded as tests (R5, R6, plan 2026-12-15-harness-rule-in-code, task 8)`

### Task 9: R10, approximated values named beside the verdict

**Files:** `src/fable_harness/kernel/z3_compiler.py`, `f1_portfolio.py`, the kernel file; spec 02 §2.7.6; the new test file.

**Interfaces.** New in `z3_compiler.py`: `recording_approximate_values() -> ContextManager[dict[str, dict[str, str]]]` (a `ContextVar` `_APPROX_VALUES`; a nested call shares the outer record); `reports_approximate_values(fn) -> fn` (a decorator that adds `details_json["approximate_values"] = {org_id: {port_or_field: description}}`, sorted, when the record is not empty). `CompiledOrg._decode_scalar_val` (line 1579), in its `z3.AlgebraicNumRef` branch (line 1608), records `rec.setdefault(self.org.org_id, {})[port_id] = mv.sexpr()` before approximating; the returned `GroundReal` is unchanged. The decorator goes on `check_f2_and_tau`, `check_query_fidelity`, `check_account`, `check_dual_metamorphic` (kernel file) and `verify_f1_portfolio` (`f1_portfolio.py`).

- [ ] **Step 1: Enter the amendment.** At the end of spec 02 §2.7.6, enter:

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R10; entered under the owner's general instruction of 2026-12-15, not individually approved).** A port value that the solver gives as an irrational algebraic number is exported as a `GroundReal` holding a rational approximation (20 decimal digits), as before; the value itself carries no mark. The verdict carries the mark beside it: in every mode, the `details_json` of `check_account`, `check_f2_and_tau`, `check_query_fidelity`, `check_dual_metamorphic` and `verify_f1_portfolio` has the key `approximate_values` whenever any value decoded during the call was approximated. Its value maps organization id to port id (for a tuple field, the decoder's field name) to the solver's exact description of the number (for √2, `(root-obj (+ (^ x 2) (- 2)) 1)`). A port can be named that was decoded only for a message. Two exports have no details to carry the key: `check_f1_single_subset`, which returns a tuple, and `validate_and_echo_organization`, which writes its witnesses to `echo_json`. `check_identifiability` reports `approximate_witness_ports` as before.

- [ ] **Step 2: Write the failing test.**

```python
def _square_root(org_id, y):
    return {"org_id": org_id, "ports": {"x": "real", "y": "real", "s": "bool"},
            "knobs": [{"comp_id": "K", "port_id": "s", "edit_id": "t", "values": [True], "baseline": [False]}],
            "relations": {"Sq": f"x*x == 2 and y == {y}"}}


@pytest.mark.parametrize("mode", [V1, ST, V2])
def test_t9_approximated_value_is_named_beside_the_verdict(mode):
    spec = {"target_org": _square_root("d", 0), "question": {"query": ["y"], "cfs_semantics_mode": mode},
            "candidate": {"model_org": _square_root("e", 1)}}
    v, d = run(spec)
    assert v.status == "refuted"
    assert d["approximate_values"]["d"]["x"] == "(root-obj (+ (^ x 2) (- 2)) 1)"
    assert "approximate_values" not in run(c01(mode=mode))[1]
```

- [ ] **Step 3: Run it; it fails.** `KeyError: 'approximate_values'` in each mode (on the repository today the v2 case fails on the mode instead).

- [ ] **Step 4: Code.** As under Interfaces. The decorator, in full:

```python
def reports_approximate_values(fn: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(fn)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        with recording_approximate_values() as rec:
            out = fn(*args, **kwargs)
            if rec and hasattr(out, "details_json") and hasattr(out, "model_copy"):
                d = json.loads(out.details_json)
                d["approximate_values"] = {o: dict(sorted(m.items())) for o, m in sorted(rec.items())}
                out = out.model_copy(update={"details_json": json.dumps(d, sort_keys=True, allow_nan=False)})
            return out
    return wrapper
```

- [ ] **Step 5: Verify.** The test passes; `tests/fable_harness/test_w5_part7.py` passes unchanged. Full suite: `2 failed, 583 passed` (measured E3: with R10 alone on the present head, the suite is `2 failed, 517 passed`, so R10 changes no existing test). Honest-accounts and controls checks; the package's `test_irrational_witness_is_exact_or_marked` still fails, as expected (E4). `make validate`: 0 errors.

- [ ] **Step 6: Commit.** `harness: approximated values named beside the verdict (R10, plan 2026-12-15-harness-rule-in-code, task 9)`

### Task 10: Two small points

**Files:** the new test file; `tests/fable_harness/test_harness_gap_repairs.py`.

Named exceptions: (a) is a test of an untested path that passes today (measured), so it has no failing step; (b) changes an existing test, as the Global Constraints allow for this one test.

- [ ] **Step 1: (a) The strict path with no budget left at the re-check.** Append:

```python
def test_t10_strict_path_without_budget_at_the_recheck_times_out(monkeypatch):
    import time as real_time
    import types

    import fable_harness.kernel.f2_a_nc_nv as nc_mod

    jumped = {"now": False}
    real_make = nc_mod._make_verdict

    def spy(claim, status, *a, **k):
        if status == "certified":
            jumped["now"] = True
        return real_make(claim, status, *a, **k)

    clock = types.SimpleNamespace(perf_counter=lambda: real_time.perf_counter() + (1e6 if jumped["now"] else 0.0),
                                  monotonic=real_time.monotonic, time=real_time.time, sleep=real_time.sleep)
    monkeypatch.setattr(nc_mod, "_make_verdict", spy)
    monkeypatch.setattr(nc_mod, "time", clock)
    v, d = run(c01(mode=ST, assigns=None), "nc")
    assert v.status == "timeout" and d["cfs_semantics_mode"] == ST
    assert v.counterexample.stage == "nc_semantic_recheck"
```

The clock jumps once the strict path has built the certified verdict of `_run_nc_pp`; the strict path then finds no budget at the re-check (kernel file, `_run_nc_strict`, the `cur_caps_sem is None` branch).

- [ ] **Step 2: (b) Narrow the exception.** In `test_r8_empty_transport_id_in_canonical_candidate_is_refused`, replace `with pytest.raises(Exception):` by `with pytest.raises(CFSIRError):` (the file already imports `CFSIRError`; if not, import it from `fable_harness.ir.errors`). Measured: the loader raises `CFSIRError("transport 'transport_id' was given as ''; ...")`.

- [ ] **Step 3: Verify.** Both pass. Full suite: `2 failed, 584 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.

- [ ] **Step 4: Commit.** `harness: strict re-check budget test; narrow an exception test (plan 2026-12-15-harness-rule-in-code, task 10)`

### Task 11: Close-out

**Files:** `semantics/audit/13_harness_audit_package/04_hardening_review.md`; `CHANGELOG.md`.

- [ ] **Step 1: Re-measure E1.** In the worktree, run every row of the E1 table through `check_account` (and `eval_noncircular` where the table says so) in v1, v2, v2 + J and v2 + R. The inputs are those of Tasks 4 to 8, of `hr_reverse_honest_accounts.py` with the assignment a reader would declare, and the package's controls with assignments added. Stop and report any row that differs from the table.
- [ ] **Step 2: Append to the review** a section `## 9. After the second wave of repairs (added by the coding agent)`. It holds: the E1 table as re-measured, marked [Marr:I]; one sentence per repair (R5, R6, R10) naming the tests that show it; the four refusals of genuine accounts and the default, as open points for the owner; and a short paragraph "How to call the new mode" with one complete compact input, the following, which gives `certified` through `load_compact_spec` and `check_account`:

```json
{"target_org": {"org_id": "switch_lamp_target",
                "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
                "knobs": [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle", "values": [true], "baseline": [false]}],
                "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"},
                "assigns": {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}},
 "question": {"question_id": "q_lamp", "query": ["lamp"], "cfs_semantics_mode": "strengthened_v2"},
 "candidate": {"restatement_judgment": {"judgment": "no_component_restates", "stated_by": "the claimant",
               "statement": "No component of the account merely restates the state of the lamp.",
               "restating_components": []}}}
```

  Without `restatement_judgment` the same input gives `unsettled`, and without `assigns` it gives `refuted` at `NC-1`. Sections 1 to 8 of the review are not changed.
- [ ] **Step 3: Changelog.** Under `## 2026-12-15` in `CHANGELOG.md`, add `### Harness: second wave, the text's rule against a restated answer (plan 2026-12-15-harness-rule-in-code)`, listing: the new mode and that the default is unchanged; R5, R6 and R10 with their spec sections; the suite count; the four refusals and the default as open decisions.
- [ ] **Step 4: Verify.** Full suite: `2 failed, 584 passed`. Honest-accounts and controls checks. `make validate`: 0 errors.
- [ ] **Step 5: Commit.** `docs: close-out of the second wave of harness repairs (plan 2026-12-15-harness-rule-in-code, task 11)`

## Not in this plan

- **V5 and V6 in v1 and strict.** `eval_noncircular` alone still certifies F01 in v1 (V5), and the identification exception of the re-check stays in v1 (V6). Decision D1 and Tasks 3 and 4 of the first plan are settled for v2 only (ruling 5).
- **Making v2 the default.** See E2 and "After this plan".
- **Any change to v1 or strict verdicts**, including C10, V1 and V2, which v1 still certifies.
- **A mark inside the exported value** (the package's `test_irrational_witness_is_exact_or_marked`): ruling 6 puts the mark beside the value.
- **The outside package's wrapper faults** (E4: clamp warnings, route marks, diagnostics, raw JSON reading) and the review's R13 (the outside report's checker script).
- **Attack round 1's F2** (a query that reads the edit): the IR has no such query.
- **Any change to the canonical text.** The four refusals below are questions for an amendment under `semantics/spec/05_revision/`, which this plan does not write.

### E4: the package's regressions

Measured on the repository today and with Task 9 in place: `12 failed, 47 passed` both times. None of the twelve is closed by this plan.

| Failing test | What it asks | Closed by this plan? |
|---|---|---|
| `test_raw_json_must_not_certify[F37]`, `[F39]` | the wrapper's reading of raw JSON must not certify | no: wrapper |
| `test_clamp_warning[F04-True]`, `[F05-False]` | the wrapper warns on a direct output clamp, and only then | no: wrapper |
| `test_irrational_witness_is_exact_or_marked` | the identification witness value itself is exact or carries `approximate` | no: the mark is beside the value (ruling 6) |
| `test_complete_routes_are_not_idle[F08-names0]`, `[F09-names1]` | the wrapper does not mark a complete route idle | no: wrapper |
| `test_tautology_has_no_backup_credit` | the wrapper marks a tautological component idle (F10) | no: wrapper |
| `test_diagnostic_preserves_primary_report[F32-unsettled]`, `[F33-certified]`, `[F35-certified]`, `[F36-not_settled]` | a diagnostic run keeps the primary report's status | no: wrapper |

C10 is not among the twelve: the package's `test_controls` records it as certified, which it stays under the default.

## After this plan

Points for the owner's decision. Each has options and a recommendation.

1. **The default mode.** (a) Keep v1: the known tricks stay certified by default. (b) Make v2 the default: the cost is E2. Every caller must then declare assignments and a judgment to get `certified`. **Recommended: (a) until the owner has ruled on point 2**, then (b), because the purpose of v2 is to stop the tricks.
2. **Four genuine accounts refused by the rule as written**: a contrast that changes the rule of the component that assigns the read port (A1-F5, A2-F2); an equilibrium of two components, each of which constrains the read port (A1-F5b, under either assignment); an identification question whose contrast varies the feature through its assigner (`d_univ`, not found by the rule attack). Line 729 names three other refusals, not these. (a) Accept them as the rule's cost, and list them in Attack B by an amendment. (b) Narrow the exclusion, for example to replacements that do not change what the replaced component constrains. This needs a new text, and the attack round's arguments must be run against it. **Recommended: (a) now, with (b) as a question for the next attack round.** (b) is the place where the tricks came back in.
3. **The judgment is trusted.** The restaters of attack round 1 (F1) and the background co-replacement (F3) are certified once the claimant states the judgment. The text says the judgment is criticizable and supplies no rule for it (line 362). (a) Keep it as a declared, reported input. (b) Require `stated_by` to name a party other than the claimant. **Recommended: (a)**; it is what the text says. The verdict states the judgment, so a reader can criticize it.
4. **V6's unpadded form** is refuted in v1 and certified in v2 + J. No action is needed if point 2 is settled by (a).

What could not be checked. The interim states of Tasks 4 to 6 (the prototype was built in one piece). The wrapper in the outside package against v2 (it has no mode option). The timing of the v2 tests on a slower machine; V3's timeout is designed to happen at the 4-second call cap.

## Audit of the amendment texts and of the rule's code (added by the auditing agent, 2026-12-15)

Method: an LLM-assisted audit by an agent that did not write the plan. It read the plan, the canonical text (lines 111, 121, 127 to 129, 330, 348, 354, 356, 362, 370, 729), spec 02 §2, §2.4, §2.6 and §2.7.6, spec 03 §4.3 and §7.3, the kernel functions the plan changes, the hardening review and the attack round's index and round 1 report. It reran the planner's code in a scratch copy and rebuilt the new test file and the reference from the corrected plan's code blocks. The corrections below are made in place above.

### A. The marked amendments

| Task | Repair | Spec section | Result | What was wrong |
|---|---|---|---|---|
| 1 | R5 | spec 02 §2 (was given as §2.1) | corrected | `SemanticsMode` is defined in the opening block of §2, not in §2.1 (port sorts), so the block now goes directly after that definition. |
| 2 | R5 | spec 02 §2.4 | corrected | The validator failures reach the caller as a pydantic `ValidationError` wrapping the `CFSIRError` (measured), not as a `CFSIRError`. |
| 3 | R6 | spec 02 §2.6 | stands | Nothing found. |
| 4 (first) | R5 | spec 03 §4.3 | corrected | The read ports include `v_q_orphan`, which are not ports of the assembled candidate; the place of unstated relations after (ii) was not stated; the signature of §4.3 lists only two modes. |
| 4 (second) | R5 | spec 02 §2.7.6 | corrected | The two keys are absent on a `"timeout"` and on the exposure refutation of `check_account`, which the text said they always carried; the placement note was inside the marked block. |
| 5 | R5 | spec 03 §4.3 | corrected | `answer_unchanged` was described as a comparison of sets of read-port values, but the code compares the answer as (A) reads it, which for an identification, rule or consistency query is not that set. |
| 6 | R6 | spec 03 §4.3 | corrected | It cited line 354 ("unsettled there") for asking the judgment of every account; that is the reading of line 362, now stated as such. |
| 9 | R10 | spec 02 §2.7.6 | stands | Nothing found. |

The names, statuses, clause labels, stage strings and `details_json` keys agree between the amendments, the interfaces, the code blocks and the tests. The anchors exist once each in the specs as they are today. No amendment contradicts spec 03 §7.3, spec 02 §2.7.6 or a first-wave amendment; a certified v2 verdict carries the existing `given` entry of kind `declared_input` for the candidate, which holds the judgment.

### B. The rule's code

[Marr:A] The code of Tasks 4 to 6 applies (0), (i), (ii), the exclusion, the witness and the judgment in the order the amendments give. It works on the assembled candidate (`e_comps_all`, Γ with both background sets, as lines 129 and 330 define it), on the translated pairs of C, and on the unedited pair `(1, b)` of the target, compared at `(τ(1), σ(b))`. `compute_effective_component_ports` decides "constrains" exactly as line 121 defines it. Every solver call that cannot decide ends in `_nc_timeout_verdict`, so no undecided call yields `certified` or `refuted`. The only `certified` return follows the check that a judgment is stated and is not `"component_restates"`. The changes of Tasks 1 to 6 reach v1 and strict only through mode comparisons that keep v1's branch, load validators that act only on inputs declaring `assigns`, and the trimmed copy, which carries a field v1 does not read; the planner's suite run and this audit's controls run (`12 failed, 47 passed`, the twelve of E4) found no change. The reference of Task 7 computes by enumeration and uses no kernel evaluator, but it repeats the kernel's readings and its order of checks, and its scope has one boundary, the identity transport, one read port and no background, so `replaces_no_block_of_gamma` never arises. Its agreement checks the solver encoding, not the readings; the plan now says so.

### C. The measured rows, by hand from the text

| Row | Plan (v1; v2; v2 + J; v2 + R) | By hand from the text | Reading it rests on | Rerun |
|---|---|---|---|---|
| V6 unpadded | refuted NC-2b; unsettled; certified; refuted NC-2a | the same: `flip_s` replaces `cs`, which no read port's assigner or constrainer is; `cs` fixes `s`, from which `x` follows only through `cx`, so line 354 sends the pair to the judgment | none beyond the query reading the feature `x` | confirmed |
| `d_univ` | certified; refuted NC-3 three times | the same: `flip_cx` replaces `cx`, which assigns the read port `x`; `set_u1` leaves the declared `identified_bool` answer true at both pairs | none (the answer is the query's declared one) | confirmed |
| A1-F5b, `p` by `S` or `Dm` | certified; refuted NC-3 three times | the same: `S` and `Dm` both constrain `p`, and each shift replaces one of them | none | confirmed |
| Attack round 1, F1 restaters | certified; unsettled; certified; refuted NC-2a | case 0: the same, by line 354 (`R` fixes `u`); cases 1 and 2: the same only under the reading of line 362; under line 354 alone `R` fixes no single port (case 1, and case 2 on two readings of "fixes"), and the account is certified with no judgment | line 362 over line 354 (round 1, F7) | confirmed |
| Background co-replacement (Review Focus 2) | not in the table; test: unsettled; certified | v1 refuted NC-3 (measured here); v2: `flip` replaces `Src` in Γ with the background `Bg`, and `Bg` fixes `b`, from which `lamp` follows only through `Bulb`, so the pair goes to the judgment | a witness may also replace background ("preserving the other boundary conditions" read as about boundaries) | confirmed |
| H1u and H1n | certified; refuted NC-1 three times | the same: `lamp` has no assigner, and non-circular dependence fails whatever the judgment (the clause label is the plan's) | none | confirmed |
| C10 | certified; refuted NC-3 three times | the same: the only contrast replaces `Answer`, the assigner of `y`; `Bridge` also constrains `y` | none | confirmed |

The reruns used a copy of the planner's code with the test file and reference rebuilt from this plan; both entry points gave the same `nc_rule` on every row.

### D. The plan as a thing to execute

- The suite counts add up: 519, 525, 530, 534, 540, 548, 551, 580, 583 and 584 passed with the two allowed failures, 67 new tests in all, 31 in Tasks 1 to 6. The counts were computed, not measured with the new file in the full suite; the new file alone gave 67 passed.
- Task 5 expected a third failing test at its commit, which the Global Constraints forbid. The test moved to Task 6 as `test_t6_single_answer_becoming_several_is_a_change`; Task 5 now ends at `2 failed, 540 passed`.
- Task 7 left the generator and `to_compact` to the coding agent, while its measured counts and its `seen` assertion depend on the planner's generator. The plan now gives the whole file, identical to the measured one.
- The controls check cannot be run from the repository: its copy of the package lacks `source/` and `hard-to-vary/`. The constraint now says so and tells the agent to stop and report if the full package is not supplied. It also no longer asks for `test_controls` lines that the runner's `-q` output does not print.
- The seam after Task 6 is real once the package is supplied: Tasks 7 to 11 need only this plan and the code after Task 6.
- In the interim states after Tasks 1 and 4, the code reports the requirement `nc_rule_incomplete`, which the §2.7.6 amendment does not list. Those states are not measured, as the plan says. No other Global Constraint forbids anything a task asks for.

### For a ruling

1. **The controls check needs folders the repository does not hold.** (a) Give the location of the full unpacked package in the coding agent's brief: no cost. (b) Drop the check: the controls signal is lost, and only part of it is covered by Task 8, in v2 only. (c) Import the folders into `semantics/imports/`: third-party code enters a record. Recommended: (a).
2. **Background co-replacement.** The plan's reading certifies more than one that forbids replacing background with the block, and ruling 7 asks for the reading that certifies no more where the text is silent. The audit finds that the text's words admit the replacement, so the reading stands as corrected. The alternative would refuse F3 and needs a new test. Recommended: keep the reading, and leave the point with the owner beside round 1's F3.

### What was not checked

E2 was not re-measured, and the full suite was not run with the new test file in it. Rows of E1 outside the brief's list were checked only through the planner's tests, which pass. The interim states of Tasks 1, 4 and 5 were not run, and neither was the effect of the new `assigns` field on content-addressed handles of the driver protocol.
