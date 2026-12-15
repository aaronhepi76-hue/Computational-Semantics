---
title: "Harness gap repairs after the outside test report: implementation plan, first wave"
date: 2026-12-15
status: "carried out on 2026-12-15, except Tasks 3, 4 and 12; not reviewed or approved by the repository owner"
method: "LLM-assisted plan. The repairs come from semantics/audit/13_harness_audit_package/04_hardening_review.md, section 6, and from probes run against commit d775163 on 2026-12-15. When it was written, nothing in it had been executed. It was carried out on 2026-12-15, except Tasks 3, 4 and 12; the result is recorded in semantics/spec/04_decision_brief.md, end of section 8. The repository owner has not reviewed it."
---

# Harness Gap Repairs, First Wave: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the gaps of the review's section 6 that do not wait for the text's revision (repairs R1 to R4, R7 to R12 and R15), each by a test-first change that a reviewer can accept or reverse on its own. By ruling 8, R3 and the part of R2 that puts the re-check inside `eval_noncircular` (Tasks 3 and 4) are not executed in this wave.

**Architecture:** Changes stay inside the existing modules of `src/fable_harness/`; no new package and no new dependency. The non-circularity work changes the re-check that the hardening added (`check_semantic_noncircularity` and its helpers in `kernel/f2_a_nc_nv.py`) and, for identification queries, the factor rule `NC-F` (Task 4, not executed in this wave by ruling 8); the other repairs each touch one validator, one builder, one decoder or one comparison. Every new test is in one new file, `tests/fable_harness/test_harness_gap_repairs.py`.

**Tech Stack:** Python 3.12, z3-solver, pydantic 2, pytest (all pinned in `constraints-harness.txt`); the interpreter is `.venv/bin/python`.

**Spec:** `semantics/spec/03_verification_kernel_and_witness_spec.md` §2.1, §3.3, §4.3 and §7.3; `semantics/spec/02_cfs_ir_and_driver_protocol_spec.md` §2.1, §2.5, §2.6, §2.7.2 and §2.7.6; repairs R1, R2, R3, R4, R7, R8, R9, R10, R11, R12 and R15, and the variant inputs V1 to V15, of `semantics/audit/13_harness_audit_package/04_hardening_review.md` (sections 3 and 6). Executors read those sections; they do not need the rest of the review.

Terms used throughout. "The review" is `semantics/audit/13_harness_audit_package/04_hardening_review.md`. "The re-check" is `check_semantic_noncircularity` with its helpers `compute_effective_component_ports` and `_adapt_edit_for_trim`. "The kernel file" is `src/fable_harness/kernel/f2_a_nc_nv.py`; line numbers are those at commit `296d5cb`, which has the same `src/` and `tests/` as `d775163`. "The new test file" is `tests/fable_harness/test_harness_gap_repairs.py`. "The probe scripts" are the eight files `hr_*.py` in `semantics/audit/13_harness_audit_package/scripts/`. "F01" is the compact input given in Task 1, step 2. A "marked amendment" is a block of spec text that begins with the line given in ruling 5 below.

## Global Constraints

- Never edit `semantics/claude_fable_semantics.md`, `semantics/claude_fable_semantics_later_text.md`, or anything under `semantics/spec/05_revision/`; never read or touch `semantics/spec/05_revision/closing_batch/`.
- Never edit `tests/fable_harness/test_validate_repo.py`. Its two tests `test_current_repo_passes_default_and_strict_notes` and `test_cli_require_bib_and_require_synthesis_flags` fail before and after; they are the only failures allowed.
- No test is skipped, marked xfail or deleted. No existing test expectation is changed, except in Task 3, and only if Decision D1 is answered yes; Task 3 is not executed in this wave (ruling 8).
- No new dependency.
- Spec 03 §7.3: "A `"timeout"` MUST NEVER be coerced into `"certified"` or `"refuted"`."
- The verdict envelope keeps its shape (spec 02 §2.7.6): the fields of `VerdictEnvelope`, of `NonCircularityDefect` (`failed_clause` in `NC-1`, `NC-2a`, `NC-2b`, `NC-3`, `Clause1`, `Clause2`; `factor_comps`; `clamping_comps`; `reason`), of `NonVacuityDefect` (its five `defect_kind` values) and of `TimeoutDiagnostic` do not change. Only keys may be added to `details_json`; the keys this plan adds are `cfs_semantics_mode`, `active_gamma`, `subnetwork_background`, `assembly_background`, `compared_components`, `uncompared_components` and `compared_pairs`. The one new value type is `GroundRealApprox` (Task 12), which appears only in exported witnesses.
- The string `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` stays at exactly one place in the kernel file (`test_nc_factor_rule.py::test_each_refutation_is_produced_in_one_place` counts it).
- Full suite (about two and a half minutes; today `2 failed, 488 passed`): `FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness -q`.
- One test: `PYTHONPATH=src .venv/bin/python -m pytest "tests/fable_harness/test_harness_gap_repairs.py::TEST_NAME" -q`.
- Repository checks: `make validate` reports 0 errors.
- Honest-accounts check (ruling 6), run after every task: `PYTHONHASHSEED=0 .venv/bin/python semantics/audit/13_harness_audit_package/scripts/hr_reverse_honest_accounts.py` exits 0; and the package's controls: copy `semantics/imports/2026-12-14_fable_harness_audit_84e1880/` to a new folder outside the repository, replace its `source/src` and `source/tests` with copies of the repository's `src` and `tests` (without `__pycache__`), run `PYTHONHASHSEED=0 FABLE_SLA_SCALE=2.0 <repo>/.venv/bin/python run.py --regressions` in that folder, and check that all 21 `test_controls[...]` lines pass. Nothing is written into the repository by this check.
- The probe scripts are records: never edit them. They are expected to exit non-zero once their gap is repaired.
- No model names or versions in any file or commit message. New markdown files carry front matter; provenance says "LLM-assisted".
- One commit per task, on the current branch, after the task's verification step passes. The coding agent is told separately which trailer lines to add.
- Spec text is entered exactly as written in this plan, as the first step of the task that needs it, after a second agent has audited all amendment texts of this plan (see ruling 5).
- If a step's expected result does not appear, stop and report with the output. Do not adjust a test, a probe script or the kernel to force agreement.

## Rulings this plan rests on

These rulings were made by the orchestrating session in the owner's place, under the owner's general instruction of 2026-12-15 to go ahead without waiting. None is a decision of the owner. Each can be reversed; the cost of reversing is stated.

1. **R1: an undecided dependence test is a timeout.** When the solver cannot decide which ports a component's relation depends on, the re-check returns `timeout` with the stage `nc_semantic_recheck`, as spec 03 §3.3 and §7.3 require for an undecided solver call; it never certifies on the untrimmed model. A relation unstated at a pair gives `unsettled` instead, because that is a missing declared input (spec 02 §2.7.6, status 4), not a solver limit; this branch cannot be reached from `check_account`, whose first non-circularity run is already unsettled for such a pair (review, section 4.3). Reversing: Task 1 is reverted, and V3 is certified again.
2. **R2: the mode is reported, and `strict_baseline` warns about what the re-check would refuse.** `strict_baseline` keeps its verdicts; its warning now also fires when the re-check would refute. The mode is in every verdict's details. The ruling also asks that no entry point certify what `check_account` refuses in the same mode; this plan found that this part cannot be done without changing six existing test expectations, so it is Decision D1 and Task 3 is conditional (see "Decision needed" below). Reversing Task 2: the warning goes back to the factor rule alone, and the details lose the key.
3. **R3: same relations, footprints differing only by unconstrained ports, same verdict, for every query kind.** The experiment the ruling asks for was run on 2026-12-15 in a scratch copy outside the repository: with the identification-query exception of the re-check disabled, exactly one repository test fails, `test_track1_m3_f2_nc_queries.py::test_t1_2b_qid_identified_bool_f04_regression`, at its `d_univ` case (`check_account(co_du, co_du, q_univ_var, cand_univ)` gives refuted, expected certified). That input is the protected one: an identification question (observation port `o`, feature `x`) whose observation channel `co` is constant (`o = 1` whatever `x`) and whose footprint is padded with `x`, and whose feature is varied by a contrast edit (`flip_cx`). It has exactly the shape of V6, so no condition on the input can keep it certified while giving V6 the verdict refuted. What separates its padded and unpadded forms is the factor rule: without the padding, the observation port and the feature port fall into two query factors, and the factor holding only `co` fails `NC-2b`. The identification answer is a joint function of the observation ports and the feature, so it does not split into independent factors. The plan therefore removes the exception and, for identification queries only, joins all query factors into one (Task 4). Measured in the scratch copy: with this change and without the exception, the whole suite passes (365 of 365 kernel tests), the protected test keeps certified, and V6 and its unpadded form are both certified, so V6 gets the verdict of its unpadded form. The cost: an unpadded input of V6's shape, refuted today at `NC-2b`, becomes certified; that is the verdict its padded form already gets at `d775163`. Reversing: Task 4 is reverted; V6 is again certified against refuted.
4. **R7: a change of the stated index after a failure is a new index.** This follows the direction of the owner's own commit (`classify_ledger_transition` already treats any dropped pair under the same contract id as requiring a new id) and of the draft as the mapping reads it. Ledger item A13 stays the owner's to confirm; the amendment of spec 02 §2.7.2 says so. Reversing: Task 6 is reverted, and V10 and V11 are certified again.
5. **Spec text.** Every spec change is a marked block that begins with the line `> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R<n>; entered under the owner's general instruction of 2026-12-15, not individually approved).**`. A second agent audits all amendment texts in this plan before the coding agent starts; the coding agent enters each text unchanged as the first step of its task. Where the code of `d5ce748` and `d775163` already does something its spec does not describe (the re-check, the ledger rule), the amendment describes it. Reversing an amendment: delete its block.
6. **Honest accounts stay accounts.** After every task the seven accounts of `hr_reverse_honest_accounts.py` stay certified and the package's 21 controls keep their status. A repair that would change one of them stops and is reported. C10 changes only under R5, which is not in this plan.
7. **The probe scripts are records.** They stay as they are; each documents a gap at `d775163`. This plan's tests go in `tests/fable_harness/`. The close-out task records, for each claim line, whether it still holds.

8. **Tasks 3 and 4 are not executed in this wave; they move to the second plan.** Both change what rule `NC-F` decides on an input it decides today: Task 3 changes six existing expectations and the reference evaluator, and Task 4 turns one verdict from refuted to certified. The second plan (R5 and R6) rewrites `eval_noncircular`, the reference evaluator and spec 03 §4.3 for the rule the text's revision fixes, so these two changes are decided there, once, against that rule, and not twice. This wave therefore changes no verdict of `NonCircular` on a decided input except that an undecided re-check becomes a timeout (Task 1). Cost: the review's V5 (the stand-alone check) and V6 (identification questions) stay open until the second wave, and the close-out says so. The texts of Tasks 3 and 4 and the measurements below stay in this plan as the record the second plan starts from. Reversing: execute the two tasks as written, Task 3 with D1 answered yes.

9. **An undecided comparison inside the identification exception is a timeout too (the audit's first point, option (a)).** The exception stays in this wave (ruling 8), and its comparison of a component's relation across the pairs of $P$ today counts a solver `unknown` as unequal, which can end in `refuted`. Spec 03 §7.3 forbids that, and it is the same fault R1 repairs. Task 1 therefore also returns the timeout of its interface when that comparison is undecided. If this changes any existing test, the coding agent leaves this part out, keeps the rest of Task 1 and reports it; the amendment sentence then goes back to the audit's wording. Reversing: remove the part; an undecided comparison counts as unequal again.
10. **Task 9 stays as written (the audit's second point, option (b)).** The two further situations in which `check_dual_metamorphic` compares less than its glossary names (`active_gamma_obf` narrower than the glossary; a subnetwork background with both directions requested) go beyond the review's smallest failing test, and their effect on the suite was not measured. The amendment is accurate about what the lists are. The close-out records the two situations as an open gap. Reversing: a later task makes them unsettled or reports them.
11. **Task 2, no caps left before the re-check.** Where `_rem_nc_caps()` has nothing left when the strict path reaches the re-check, the coding agent does what the same function already does for `_run_nc_pp` in that situation and names it in its report. Nothing new is decided here.

### D1, the re-check inside `eval_noncircular`: moved to the second wave by ruling 8

Measured on 2026-12-15 in a scratch copy: when `eval_noncircular` itself applies the re-check (so that the standalone call cannot certify F01, V5), exactly six existing tests change, all in `tests/fable_harness/test_nc_factor_rule.py`: `test_background_cases_agree_on_both_paths[B-chain-frees]`, `[B-asm-only]`, `test_reference_finite_and_z3_agree_on_random_background_models[15]`, `[21]`, `[45]`, and `test_reference_finite_and_z3_agree_on_random_models[21]`. Each compares `eval_noncircular` with the brute-force reference of rule `NC-F` (`tests/fable_harness/nc_reference.py`), which reads declared footprints. In `B-asm-only` and `B-chain-frees` the model's component `b3` has footprint `{e, f}` and the relation "e = 1", so `f` is constrained by nothing; `f` is the only non-queried port that varies, and the clause `NC-2b` passes only because of it. Trimmed, the kernel gives `refuted`, `NC-2b`, factor `["k_tide"]`, clamps `[]`. This is the cause of F02 (a verdict that turns on a port no relation constrains), so ruling 3's statement already implies the new verdict; but the global constraints forbid changing an expectation to fit, so the plan does not decide it.

- **If yes** (recommended): Task 3 is executed. It changes the two hand-derived expectations and makes the reference evaluator trim footprints as the kernel does, so the four random cases are recomputed by the reference and not copied from the kernel.
- **If no:** Task 3 is skipped. `eval_noncircular` keeps reading declared footprints, the review's V5 stays open, and the close-out records it.

## Review Focus

Five inputs the repairs imply that no task's test would otherwise exercise, and that the next attackers are most likely to try. Each has a test in the task named. Item 2 belongs to Task 4 and moves with it to the second plan (ruling 8); the other four are tested in this wave.

1. The re-check undecided for one component and decided for another in the same model: the verdict is `timeout`, and the diagnostic lists the components decided before the undecided one (Task 1, `test_r1_timeout_names_stage_and_decided_components`).
2. `strict_baseline` on V6 (identification query, padded channel): no exception, and the verdict and warning equal those of its unpadded form (Task 4, `test_r3_strict_baseline_padding_invariance`; not in this wave, ruling 8).
3. A post-failure ledger entry that keeps the pairs and the exclusion ids but changes only the rationale's text: refused under the same contract id, accepted under a new one (Task 6, `test_r7_rationale_change_needs_new_index`).
4. A float at the edge of the digit rule: `0.1` and `0.25` are accepted (exactly `1/10` and `1/4`), and `0.30000000000000004` is refused (Task 7, `test_r8_float_digit_boundary`).
5. A tuple-sorted port with a real field fixed by `x*x == 2`: the exported witness marks the field, and nothing in the kernel raises when it meets the marked value (Task 12, `test_r10_tuple_field_marked`).

---

## What this plan does, in plain terms

What was measured. On 2026-12-15 the harness at commit `d775163` was attacked again with variants of the outside test report's cases (the review, sections 3 and 4). Fifteen variants got a wrong result, or an input that should be refused was accepted. Five of them belong to the family where an account restates its own answer: the check added by the hardening is passed by a solver that gives up, by the mode `strict_baseline`, by calling one check on its own, by identification questions, and by a dependence that is real but excludes nothing. That last one, and the case of a chain, wait for the rule the text's revision is drafting; they are not in this plan.

What each group of tasks stops.

- Tasks 1, 2 and 5 (the restating-answer family): a solver that gives up now yields "timeout" instead of a pass; the mode is written into every verdict, and `strict_baseline` warns when the stricter check would refuse; the untested paths of the new check get tests, and one of them, which crashes today, is fixed. Tasks 3 and 4 (the stand-alone check made to agree with the full account check, and the removal of the special exception for identification questions) are written out below but not executed in this wave (ruling 8).
- Task 6 (the contract history): changing the stated scope after a failure, or certifying under a contract id whose recorded history says otherwise, is refused.
- Task 7 (the input reader): a missing candidate written as `null`, a decimal number that lost digits, an empty mode or question name, and a value table that gives one number two labels are refused instead of being silently repaired.
- Task 8 (what was checked): an empty active set is refused, the verdict names the active set and backgrounds actually used, and the reader notes when it changed the active set it was given.
- Tasks 9 to 12: a comparison of two models that covers only part of them no longer passes; the solver's internal names can no longer coincide with a port's name; an irrational number in a counterexample is marked as approximate; a compiled model can no longer silently disagree with its source.

What stays open after this wave: the rule that a component assigning a port the question reads cannot be the contrast (R5), and the declared judgment that nothing merely restates the answer (R6), which both wait for the text; the outside report's own checker script (R13); your decisions on the closure rule (ledger item B1) and the contract-history rule (A13), which this plan describes but does not decide; and, by ruling 8, the stand-alone check (V5) and the identification exception (V6), which go to the second plan with Tasks 3 and 4 and decision D1.

## File map

| File | Change | Task |
|---|---|---|
| `semantics/spec/03_verification_kernel_and_witness_spec.md` | marked amendments in §4.3 (R1, R2), §7.3 (R1), §3.3 (R11), §2.1 (R12, R15) | 1, 2, 9, 10, 11 |
| `semantics/spec/02_cfs_ir_and_driver_protocol_spec.md` | marked amendments in §2.7.2 (R7), §2.1 and §2.5 (R8), §2.6 and §2.7.6 (R9), §2.1 and §2.7.6 (R10) | 6, 7, 8, 12 |
| `src/fable_harness/kernel/f2_a_nc_nv.py` | re-check outcomes and timeout; mode in details; strict warning; all-tautological branch fixed; ledger check; dual coverage; account details | 1, 2, 5, 6, 8, 9 |
| `src/fable_harness/kernel/z3_compiler.py` | reserved internal prefix; algebraic values marked; source snapshot and freshness check | 10, 11, 12 |
| `src/fable_harness/kernel/f1_portfolio.py` | freshness check in `ensure_shared_context` | 11 |
| `src/fable_harness/kernel/__init__.py` | export `EffectivePortsResult` | 1 |
| `src/fable_harness/ir/primitives.py` | `classify_ledger_transition` compares the stated scope after a failure; `scope_exclusion_key` | 6 |
| `src/fable_harness/ir/formula_parser.py` | loader refusals; float digit rule; `builder_notices` | 7, 8 |
| `src/fable_harness/ir/question.py` | `QProd` partition keys normalized | 7 |
| `src/fable_harness/ir/builders.py` | empty `active_gamma` refused | 8 |
| `src/fable_harness/ir/sorts.py`, `src/fable_harness/ir/verdicts.py`, `src/fable_harness/ir/__init__.py` | `GroundRealApprox`, `GroundTupleApprox`; `PortValueBinding.value` widened | 12 |
| `src/fable_harness/ir/errors.py` | `StaleCompiledOrgError` | 11 |
| `tests/fable_harness/test_harness_gap_repairs.py` | new: every test of the executed tasks | 1, 2, 5 to 12 |
| `tests/fable_harness/nc_reference.py`, `tests/fable_harness/nc_factor_models.py` | not changed in this wave (Task 3, ruling 8) | none |
| `semantics/audit/13_harness_audit_package/04_hardening_review.md` | new section 8 at the end | 13 |
| `CHANGELOG.md` | entry | 13 |

---

### Task 1: R1, an undecided dependence test is a timeout

**Files:** modify the kernel file: `compute_effective_component_ports` (lines 5375–5441), `check_semantic_noncircularity` (lines 5539–5766); modify `src/fable_harness/kernel/__init__.py` (export list, lines 34–35 and 75–76); create the new test file; modify spec 03 §4.3 and §7.3.

**Interfaces.** Today: `compute_effective_component_ports(co, comp_id, active_pairs, timeout_ms=3000) -> tuple[set[str] | None, bool]`, where `None` means "no pairs", "unstated" or "solver unknown" without saying which. After:

```python
@dataclass(frozen=True)
class EffectivePortsResult:
    outcome: Literal["decided", "undecided", "unstated"]
    ports: frozenset[str]          # effective ports; empty unless outcome == "decided"
    tautology: bool                # full relation at every pair; False unless decided
    unstated: tuple[tuple[str, str, str], ...]   # (comp_id, edit_id, boundary_id) when outcome == "unstated"

def compute_effective_component_ports(
    co: CompiledOrg | OrganizationIR, comp_id: str,
    active_pairs: Sequence[tuple[str, str]], timeout_ms: int = 3000,
) -> EffectivePortsResult
```

An empty `active_pairs` raises `CFSIRError` (the re-check always passes the identity pair, so this is a caller error). `check_semantic_noncircularity` keeps its signature and its `VerdictEnvelope | None` result. On the first `undecided` component it returns `status="timeout"` with `TimeoutDiagnostic(kind="timeout_diagnostic", stage="nc_semantic_recheck", elapsed_ms=..., limit_ms=float(caps.per_call_timeout_ms), partial_subset_checked=[components decided so far, in the order examined])`; on an `unstated` component it returns `status="unsettled"` with `unsettled_reasons` listing the triples as `"comp_id@edit_id@boundary_id"`. `check_account` needs no change: it already passes a re-check timeout to `_timeout_account_verdict(..., "NonCircular", ...)`. **Ruling 9:** the helper `_is_invariant_across_e_pairs` (lines 5602–5622) reports an undecided solver call to its caller instead of answering "not invariant", and `check_semantic_noncircularity` then returns the same `timeout` verdict (same stage, `partial_subset_checked` as for an undecided component). Test `test_r1_undecided_identification_comparison_is_timeout`: an identification question whose padded observation channel meets the exception's conditions, with the helper's solver call monkeypatched to answer `unknown`; assert `status == "timeout"` and the stage. Expected today: `refuted` or `certified`, not `timeout`; record which.

- [ ] **Step 1: Enter the spec amendments.** In spec 03, insert after the paragraph that begins "**Factor attribution rule (`NC-F`).**" (§4.3):

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R1; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> **Semantic re-check (`check_semantic_noncircularity`).** This describes code added in commits `d5ce748` and `d775163`. After `eval_noncircular` has certified in `"strengthened_v1"`, `check_account` asks, for every component of $\Gamma$, `subnetwork_background` and `assembly_background`, which ports of its footprint its relation depends on: port $p$ is *effective* when, at some pair of $P$ = the images of the contract pairs under $(\tau, \sigma)$ together with the model's identity pair at $\sigma(b_0)$, two valuations of the footprint within the port domains that differ only at $p$ are such that one satisfies the relation and the other does not. A component with no effective port whose relation is the full relation at every pair of $P$ is *tautological*. Tautological components are removed (from the model, $\Gamma$, both backgrounds and $\lambda$); a component with at least one effective port has its footprint cut to its effective ports and its relations projected onto them, except as stated in the next sentence; a component with no effective port that is not tautological is left as it is. *Exception for identification queries (in the code at `d775163`; whether it stays is open under repair R3):* for a `QId` question, a component keeps the feature ports of its declared footprint when its effective ports are all observation-only ports of $E$ (ports whose $\pi$-sources include an observation port and no free variable of the feature expression), no $\tau(a)$ with $a \neq 1$ and $(a, b) \in C$ replaces it, its footprint contains a feature port of $E$ (a port whose $\pi$-sources include a free variable of the feature expression), and its relation at every pair of $P$ equals its relation at the identity pair (at `d775163` a comparison the solver does not decide counted as unequal; from repair R1 it gives the timeout described below). The only repository test known to depend on this exception (measured 2026-12-15) is the `d_univ` case of `test_t1_2b_qid_identified_bool_f04_regression`, an identification account whose constant observation channel is padded with the feature. Edits are adapted (a removed component leaves $\operatorname{Repl}$, an edit left replacing nothing becomes a no-op, a port-setting or reporting tag whose port was cut becomes a relation replacement). If nothing was removed or cut, the first verdict stands. If every component of $\Gamma$ was removed, `NonCircular` is refuted at `NC-2b` with `factor_comps` $= \Gamma$ and `clamping_comps` the removed components of $\Gamma$ (at `d775163` this branch raised a validation error; repair R4 fixes it). Otherwise `eval_noncircular` runs again on the trimmed model, in `"strengthened_v1"`, and its verdict replaces the first when it is not `"certified"`. From repair R1: when the solver cannot decide whether a port is effective, whether a component is tautological, or the comparison of the exception for identification queries (an `unknown` result, including the per-call time limit), the re-check returns `"timeout"` with `TimeoutDiagnostic.stage = "nc_semantic_recheck"`; it never keeps the untrimmed footprint and certifies. When a component's relation is unstated at a pair of $P$, the re-check returns `"unsettled"` and lists the unstated triples.
```

In spec 03 §7.3, insert after the line "- A `"timeout"` MUST NEVER be coerced into `"certified"` or `"refuted"`.":

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R1; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> The dependence and tautology tests of the semantic re-check (§4.3) are solver calls under this contract: an undecided test gives `"timeout"` with stage `"nc_semantic_recheck"`, never a verdict computed on the untrimmed footprint.
```

- [ ] **Step 2: Write the failing tests.** Create the new test file with this header and shared helpers (later tasks append to the file and reuse them):

```python
"""Tests of plan 2026-12-15-harness-gap-repairs (LLM-assisted). Inputs from the review's sections 3 and 6."""
from __future__ import annotations

import copy
import json

import pytest

import fable_harness.kernel.f2_a_nc_nv as f2_mod
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import KernelResourceCaps, check_account, eval_noncircular

CAPS = KernelResourceCaps(per_call_timeout_ms=4000, per_loop_timeout_ms=15000)

F01 = {"target_org": {"org_id": "two_switches", "ports": {"x": "bool", "y": "bool"},
       "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}],
       "relations": {"Coin": "not x", "Coin@flip": "x",
                     "Answer": "not y and (x or not x)", "Answer@flip": "y and (x or not x)"}},
       "question": {"query": ["y"]}}


def switch_lamp(edits=None, org_id="switch_lamp_target"):
    """The switch-relay-bulb target (package control C01) in compact form."""
    knob = {"comp_id": "K_sw", "port_id": "sw", "baseline": [False]}
    knob.update({"edits": edits} if edits else {"edit_id": "toggle", "values": [True]})
    return {"org_id": org_id, "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
            "knobs": [knob], "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}}


def account(spec, caps=CAPS, **kw):
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate,
                      indices=b.indices, ledger=b.ledger, new_ledger_entry=b.new_ledger_entry,
                      caps=caps, **kw)
    return b, v


def details(v):
    return json.loads(v.details_json)
```

Then the R1 tests:

```python
SOS = ("((a1*a2*a3 - a4*a5*a6 + 1)**2 + (a1*a4 - a2*a5 + a3*a6 - 1)**2"
       " + (a1+a2+a3+a4+a5+a6)**2*(a1*a6-a2*a5)**2 >= 0)")


def v3_spec():
    s = copy.deepcopy(F01)
    org = s["target_org"]
    org["ports"].update({f"a{i}": "real" for i in range(1, 7)})
    org["relations"]["Answer"] += f" and {SOS}"
    org["relations"]["Answer@flip"] += f" and {SOS}"
    return s


def test_r1_v3_is_not_certified():
    _, v = account(v3_spec())
    assert v.status != "certified"


def test_r1_undecided_dependence_gives_timeout(monkeypatch):
    real = f2_mod.compute_effective_component_ports

    def fake(co, comp_id, pairs, timeout_ms=3000):
        if comp_id == "Answer":
            return f2_mod.EffectivePortsResult("undecided", frozenset(), False, ())
        return real(co, comp_id, pairs, timeout_ms=timeout_ms)

    monkeypatch.setattr(f2_mod, "compute_effective_component_ports", fake)
    _, v = account(F01)
    assert v.status == "timeout"
    assert v.counterexample.stage == "nc_semantic_recheck"


def test_r1_timeout_names_stage_and_decided_components(monkeypatch):
    # Review Focus 1: Coin is examined before Answer and is decided.
    real = f2_mod.compute_effective_component_ports

    def fake(co, comp_id, pairs, timeout_ms=3000):
        if comp_id == "Answer":
            return f2_mod.EffectivePortsResult("undecided", frozenset(), False, ())
        return real(co, comp_id, pairs, timeout_ms=timeout_ms)

    monkeypatch.setattr(f2_mod, "compute_effective_component_ports", fake)
    b = load_compact_spec(F01)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert v.status == "timeout" and v.counterexample.stage == "nc_semantic_recheck"
    assert "Answer" not in v.counterexample.partial_subset_checked


def test_r1_unstated_gives_unsettled(monkeypatch):
    def fake(co, comp_id, pairs, timeout_ms=3000):
        return f2_mod.EffectivePortsResult("unstated", frozenset(), False, ((comp_id, "flip", "b0"),))

    monkeypatch.setattr(f2_mod, "compute_effective_component_ports", fake)
    b = load_compact_spec(F01)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert v.status == "unsettled" and v.unsettled_reasons
```

Run: `PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness/test_harness_gap_repairs.py -q -k r1`. Expected today: `test_r1_v3_is_not_certified` fails with `assert 'certified' != 'certified'` (about 9 s; on a faster machine the solver may decide the conjunct, and the test then passes today; the monkeypatched tests carry the repair either way); the other three fail with `AttributeError: module 'fable_harness.kernel.f2_a_nc_nv' has no attribute 'EffectivePortsResult'`.

- [ ] **Step 3: Implement.** Add `EffectivePortsResult` above `compute_effective_component_ports` and return it on every path: `unstated` (listing every unstated pair of the component, not only the first), `undecided` on any `z3.unknown` in either solver loop, `decided` otherwise. In `check_semantic_noncircularity`, replace `if eff_ports is None: continue` (line 5613) by the two returns described under Interfaces; measure `elapsed_ms` from the start of the re-check with `time.perf_counter()`. Add `"EffectivePortsResult"` to the kernel file's `__all__` and to `kernel/__init__.py`.

- [ ] **Step 4: Verify.** The four R1 tests pass. Full suite: `2 failed, 492 passed` (the two allowed failures). Honest-accounts check passes. Expected new behaviour: `hr_tautology_solver_unknown.py` exits 1 (its V3 claim no longer holds).

- [ ] **Step 5: Commit.** `git add src/fable_harness/kernel/f2_a_nc_nv.py src/fable_harness/kernel/__init__.py tests/fable_harness/test_harness_gap_repairs.py semantics/spec/03_verification_kernel_and_witness_spec.md`; subject: `Harness R1: an undecided dependence test in the re-check is a timeout`.

### Task 2: R2, the mode in every verdict, and the strict warning covers the re-check

**Files:** modify the kernel file: `_make_verdict` (lines 209–236), `_run_nc_strict` (lines 4585–4669); test file; spec 03 §4.3.

**Interfaces.** `_make_verdict(...)` keeps its signature and adds `"cfs_semantics_mode": cfs_semantics_mode` to `details` when the key is absent; this covers every verdict built in the kernel file, `check_account`'s included. `_run_nc_strict(oracle)` keeps its signature; after its own `NC-3` witness has been found and `_run_nc_pp` has returned `certified`, it calls `check_semantic_noncircularity(co_d, co_e, question, cand, "strengthened_v1", caps=<remaining caps from _rem_nc_caps()>, indices=active_indices, claim_name=claim_name)` and treats a `refuted` result like a refuted `_run_nc_pp`: the existing single `warnings.append(...)` line emits the warning (the condition becomes `ncpp_res.status == "refuted" or sem_refutes`). A `timeout` from the re-check is returned as the strict verdict, as a `timeout` of `_run_nc_pp` already is; an `unsettled` re-check adds no warning.

- [ ] **Step 1: Enter the spec amendment.** In spec 03 §4.3, insert after the bullet that begins "- **Mode `"strict_baseline"`:**":

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R2; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> In `"strict_baseline"` the warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` is emitted whenever the strengthened check would refute, the semantic re-check included; the strict verdict itself is unchanged, except that a re-check that cannot decide makes it `"timeout"` (§7.3). Every verdict of `eval_noncircular`, `eval_nonvacuous`, `check_query_fidelity` and `check_account` records the mode it was computed in under the `details_json` key `cfs_semantics_mode`.
```

- [ ] **Step 2: Write the failing tests.**

```python
def test_r2_mode_in_details():
    _, v = account(F01)
    assert details(v)["cfs_semantics_mode"] == "strengthened_v1"


def test_r2_strict_baseline_warns_on_f01():
    s = copy.deepcopy(F01)
    s["question"]["cfs_semantics_mode"] = "strict_baseline"
    _, v = account(s)
    assert v.status == "certified"
    d = details(v)
    assert d["cfs_semantics_mode"] == "strict_baseline"
    assert "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK" in d["warnings"]
```

Expected today: both fail, the first with `KeyError: 'cfs_semantics_mode'`, the second with `KeyError` as well (and, once the key exists, with the warning absent: `d["warnings"] == []`).

- [ ] **Step 3: Implement** as described under Interfaces. Keep the warning literal at one place.

- [ ] **Step 4: Verify.** The two tests pass; full suite `2 failed, 494 passed`; honest-accounts check passes. Measured in the scratch copy: in the whole suite the re-check never refutes a `strict_baseline` model that the factor rule passes, so no existing strict expectation changes. `hr_tautology_mode_and_entry_points.py` exits 1.

- [ ] **Step 5: Commit** the kernel file, the test file and spec 03; subject: `Harness R2: mode in verdict details; strict warning includes the re-check`.

### Task 3: R2, the re-check inside `eval_noncircular` (execute only if Decision D1 is answered yes)

> **Not executed in this wave (ruling 8).** The coding agent skips this task and enters none of its spec text. It is kept as the record for the second plan.

**Files:** modify the kernel file: `eval_noncircular` (line 3275), `check_semantic_noncircularity` (its call at line 5756), `check_account` (lines 6072–6093); modify `tests/fable_harness/nc_reference.py` and `tests/fable_harness/nc_factor_models.py` (the `B-chain-frees` and `B-asm-only` entries, lines 388–391); test file; spec 03 §4.3.

**Interfaces.** The present body of `eval_noncircular` becomes the private `_eval_noncircular_declared(...)` with the same parameters. The public `eval_noncircular(...)` keeps its signature: it calls `_eval_noncircular_declared`, and in `"strengthened_v1"`, when that is `certified`, it runs `check_semantic_noncircularity` and returns its verdict when it is not `None`. `check_semantic_noncircularity` calls `_eval_noncircular_declared` for its second run. `check_account` drops its own re-check block (lines 6072–6093) because `eval_noncircular` now does it. In the reference, `reference_noncircular(case)` first trims the case's model as spec 03 §4.3 (Task 1's amendment) describes, by brute force over the finite tables, and then applies `NC-F`.

- [ ] **Step 1: Enter the spec amendment.** In spec 03 §4.3, append to the R1 amendment block a new block:

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R2; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `eval_noncircular` applies the semantic re-check itself in `"strengthened_v1"`, so every entry point that reports `NonCircular` gives the verdict `check_account` gives.
```

- [ ] **Step 2: Write the failing test.**

```python
def test_r2_eval_noncircular_alone_refutes_f01():
    b = load_compact_spec(F01)
    v = eval_noncircular(b.target_org, b.candidate.model_org, b.question, b.candidate, caps=CAPS)
    assert v.status == "refuted" and details(v)["failed_clause"] == "NC-2b"
```

Expected today: fails with `assert 'certified' == 'refuted'`.

- [ ] **Step 3: Implement** the split. Then change the reference: a port of a component's footprint is kept when two rows of the full domain that differ only at that port disagree on membership at some pair of the re-check's pair set; a component with no kept port and a full table at every such pair is removed. Then set the expectations of `B-chain-frees` and `B-asm-only` to `("refuted", "NC-2b")` with expected factor `(["k_tide"], [])`, after confirming them by hand: in both models the only non-queried port that varies in the trimmed model is none (`d = e = 1`), so `NC-2b` fails on constant auxiliary ports with no clamp.

- [ ] **Step 4: Verify.** The new test passes; the six tests named under D1 pass with the reference recomputing the random cases; full suite `2 failed, 495 passed`; honest-accounts check passes. If any other test changes, stop.

- [ ] **Step 5: Commit** the kernel file, the two test-tree helpers, the test file and spec 03; subject: `Harness R2: eval_noncircular applies the semantic re-check (decision D1)`.

### Task 4: R3, no footprint exception for identification queries; identification queries form one factor

> **Not executed in this wave (ruling 8).** The coding agent skips this task and enters none of its spec text. It is kept as the record for the second plan.

**Files:** modify the kernel file: `check_semantic_noncircularity` (lines 5577–5600 compute `feat_e_ports`, `obs_only_e_ports`, `edited_e_comps`; lines 5602–5622 `_is_invariant_across_e_pairs`; lines 5616–5624 the exception), and `eval_noncircular` after the factor list is built (lines 3455–3469); test file; spec 03 §4.3.

**Interfaces.** No signature changes. In `check_semantic_noncircularity`, delete the identification-specific variables, the helper `_is_invariant_across_e_pairs` and the condition that re-adds feature ports; a component's footprint is cut to its effective ports for every query kind. In `eval_noncircular`, after `factors` is complete: when `isinstance(question.query, QId)` and there is more than one factor, replace them by one factor whose components, ports and queried ports are the unions of the factors' (queried ports in first-seen order, components and ports sorted).

- [ ] **Step 1: Enter the spec amendment.** In spec 03 §4.3, insert after the R1 block:

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R3; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> **Identification queries form one query factor.** For a `QId` question the answer is a joint function of the observation ports and the feature, so the query factors of `NC-F` that contain an observation port or a feature port are joined into one factor before the clauses are evaluated. The semantic re-check cuts footprints for every query kind alike; the exception for identification queries in commits `d5ce748` and `d775163` is removed. Consequence: two organizations whose relations agree and whose footprints differ only by ports those relations do not depend on get the same verdict, and an identification account whose observation channel is constant is judged as its padded form was judged at `d775163`.
```

- [ ] **Step 2: Write the failing tests.**

```python
def v6_spec(co, fp, mode=None):
    q = {"question_id": "qq", "contract_pairs": ["id", "flip_s"],
         "query": {"kind": "identification", "obs_ports": ["o"], "feature": "x"}}
    if mode:
        q["cfs_semantics_mode"] = mode
    return {"target_org": {"org_id": "q", "ports": {"s": "bool", "x": "bool", "o": "bool"},
            "edits": [{"edit_id": "flip_s", "kind": "rel_replace", "repl": ["cs"]}],
            "relations": {"cs": "s", "cs@flip_s": "s or not s", "cx": "x == s", "co": co},
            "components": {"cs": ["s"], "cx": ["x", "s"], "co": fp}}, "question": q}


@pytest.mark.parametrize("padded", [("o and (x or not x)", ["o", "x"]), ("o and (o or x)", ["o", "x"])])
def test_r3_padding_invariance(padded):
    _, v_pad = account(v6_spec(*padded))
    _, v_plain = account(v6_spec("o", ["o"]))
    assert (v_pad.status, details(v_pad)["nc_failed_clause"]) == \
           (v_plain.status, details(v_plain)["nc_failed_clause"])


def test_r3_strict_baseline_padding_invariance():
    # Review Focus 2.
    _, v_pad = account(v6_spec("o and (x or not x)", ["o", "x"], "strict_baseline"))
    _, v_plain = account(v6_spec("o", ["o"], "strict_baseline"))
    assert v_pad.status == v_plain.status
    assert details(v_pad)["warnings"] == details(v_plain)["warnings"]
```

Expected today: `test_r3_padding_invariance` fails for both parameters with `('certified', None) == ('refuted', 'NC-2b')`. `test_r3_strict_baseline_padding_invariance` fails at its last assertion: both forms are certified, but the padded form has warnings `[]` and the unpadded form `['BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK']` (measured 2026-12-15). After Tasks 2 and 4 both forms are certified, with the same warnings.

- [ ] **Step 3: Implement** as described under Interfaces.

- [ ] **Step 4: Verify.** The R3 tests pass (both forms certified). `test_track1_m3_f2_nc_queries.py::test_t1_2b_qid_identified_bool_f04_regression` and `test_four_structural_changes.py::test_audit_remediation_m2_semantic_noncircularity_and_tautology_clamps` pass unchanged (measured in the scratch copy: no kernel test changes). Full suite `2 failed, 498 passed` (one fewer, 497, if Task 3 was skipped). Honest-accounts check passes. `hr_tautology_chain_and_identification.py` exits 1.

- [ ] **Step 5: Commit** the kernel file, the test file and spec 03; subject: `Harness R3: identification queries form one factor; footprint exception removed`.

### Task 5: R4, tests for the re-check's untested paths, and the crash they find

**Files:** modify the kernel file: the all-tautological branch of `check_semantic_noncircularity` (lines 5632–5672); test file.

**Interfaces.** Today the branch at line 5634 builds `NonCircularityDefect(..., witness_components=...)` without `factor_comps` and `clamping_comps`; pydantic rejects it, so a direct call on such a model raises `ValidationError` (measured on 2026-12-15 with the input below). After: `NonCircularityDefect(kind="non_circularity_defect", failed_clause="NC-2b", factor_comps=list(cand.active_gamma), clamping_comps=sorted(dropped_taut & set(cand.active_gamma)), reason=...)`. The second branch (lines 5655–5672, "All components are semantically tautological") is unreachable, because `kept_comps` is non-empty whenever `sem_gamma` is; delete it. `_adapt_edit_for_trim(ed, dropped_comps, trimmed_fp_by_comp) -> tuple[EditDecl, bool]` keeps its signature; its branches get unit tests.

- [ ] **Step 1: Write the tests.**

```python
from fable_harness.ir import (EditCompDeleteTag, EditCompositeTag, EditDecl, EditNoOpTag,
                              EditPortSetTag, EditRelationReplaceTag, EditReportingTag, bool_val)

ALL_TAUT = {"target_org": {"org_id": "taut", "ports": {"x": "bool", "y": "bool"},
            "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["K", "T"]}],
            "relations": {"K": "not x", "K@flip": "x", "T": "y or not y", "T@flip": "y or not y"},
            "components": {"K": ["x"], "T": ["x", "y"]}},
            "question": {"query": ["y"]},
            "candidate": {"active_gamma": ["T"], "subnetwork_background": [], "assembly_background": ["K"]}}


def test_r4_f01_recheck_replaces_verdict():
    _, v = account(F01)
    assert v.status == "refuted" and details(v)["nc_failed_clause"] == "NC-2b"


def test_r4_all_active_tautological_is_refuted():
    b = load_compact_spec(ALL_TAUT)
    v = f2_mod.check_semantic_noncircularity(b.target_org, b.candidate.model_org, b.question,
                                             b.candidate, "strengthened_v1", caps=CAPS)
    assert v.status == "refuted"
    assert v.counterexample.failed_clause == "NC-2b"
    assert v.counterexample.factor_comps == ["T"] and v.counterexample.clamping_comps == ["T"]


def test_r4_adapt_edit_branches():
    adapt = f2_mod._adapt_edit_for_trim
    rep = EditDecl(edit_id="r", repl=["R"], edit_tag=EditReportingTag(
        kind="reporting_edit", reporting_comp_id="R", reported_port_id="p", source_port_id="s"))
    new, noop = adapt(rep, set(), {"R": ["q"]})
    assert not noop and isinstance(new.edit_tag, EditRelationReplaceTag)
    dele = EditDecl(edit_id="d", repl=["A"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["A"]))
    new, noop = adapt(dele, {"A"}, {})
    assert noop and isinstance(new.edit_tag, EditNoOpTag) and new.repl == []
    ps = EditPortSetTag(kind="port_set", port_id="p", assigned_comp_id="A", target_values=[bool_val(True)])
    comp = EditDecl(edit_id="c", repl=["A", "B"], edit_tag=EditCompositeTag(
        kind="composite", sub_tags=[ps, EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["B"])]))
    new, noop = adapt(comp, {"B"}, {"A": ["q"]})
    assert not noop and new.repl == ["A"] and isinstance(new.edit_tag, EditRelationReplaceTag)
```

The fields of `EditReportingTag` are `kind`, `reported_port_id`, `source_port_id` and `reporting_comp_id`; its `kind` is `"reporting_edit"` (`src/fable_harness/ir/organization.py` line 100); the assertions do not change. Expected today: `test_r4_f01_recheck_replaces_verdict` passes (it is the regression test the review asks for); `test_r4_all_active_tautological_is_refuted` fails with `pydantic_core.ValidationError: 3 validation errors for NonCircularityDefect`; `test_r4_adapt_edit_branches` passes or fails on the composite case. If it fails, record the output in the commit message and stop: the expected value follows spec 03 §4.3 as amended in Task 1 ("a port-setting or reporting tag whose port was cut becomes a relation replacement"), and a disagreement is a finding for the reviewer, not a reason to change the assertion.

- [ ] **Step 2: Implement** the fixed defect and the deletion.

- [ ] **Step 3: Verify.** The three tests pass; full suite `2 failed, 497 passed` (three more than after Task 2; Tasks 3 and 4 add none); honest-accounts check passes. Run the eight test files that call `check_account` under `python -m trace --count --missing` in a scratch folder outside the repository and confirm that the lines of `check_account` where the re-check's verdict replaces the first (today 6084–6093) now run; record the result in the commit message.

- [ ] **Step 4: Commit** the kernel file and the test file; subject: `Harness R4: tests for the re-check's paths; fix the all-tautological refutation`.

### Task 6: R7, the contract history compares the whole stated index

**Files:** modify `src/fable_harness/ir/primitives.py`: `classify_ledger_transition` (lines 373–383), new `scope_exclusion_key`; modify the kernel file: `eval_nonvacuous` ledger guard (lines 5107–5174); test file; spec 02 §2.7.2.

**Interfaces.** New `scope_exclusion_key(exclusions: Sequence[ScopeExclusion]) -> tuple[tuple[str, str, str], ...]`, the sorted `(edit_id, reason_kind, rationale)` triples. `classify_ledger_transition(prior, new) -> LedgerTransitionStatus` keeps its signature and its present rule (any dropped pair under the same contract id requires a new id); it adds: when `new.failure_events_preceding` is non-empty and `new.indices.contract_id == prior.indices.contract_id` and `scope_exclusion_key(new.scope_exclusions) != scope_exclusion_key(prior.scope_exclusions)`, return `"NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"`. `normal_conditions_desc` is not compared (R7 does not list it). In `eval_nonvacuous`, whenever `ledger is not None` (with or without a new entry), build `ScopeLedgerEntry(entry_id="__question__", timestamp_event="__question__", indices=active_indices, contract_pairs=list(question.contract_pairs), scope_exclusions=list(question.scope_exclusions), normal_conditions_desc="", failure_events_preceding=<sorted union of the failure events of every ledger entry whose contract_id is active_indices.contract_id>)` and refute with `NonVacuityDefect(defect_kind="post_failure_narrowing", missing_edits=[], reason="The question's contract or stated scope differs from the ledger's history under contract_id <id>; assign a new contract_id.")` when `ledger.evaluate_append(...)` returns `"NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING"`. The `defect_kind` stays `post_failure_narrowing` because spec 02 §2.7.6 has no other fitting value; the mislabel of a duplicate entry id is not changed (see "Not in this plan").

- [ ] **Step 1: Enter the spec amendment.** In spec 02 §2.7.2, insert after the line "- Otherwise `CONSISTENT`.":

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R7; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> This describes the code of commits `d5ce748` and `d775163` and extends it; ledger item A13 (whether a change of the stated index needs a new index) remains the owner's to decide, and this block is to be rewritten to the owner's answer. Where it differs from the bullets above, they record the earlier text and this block the code. (1) Any `contract_pairs` dropped from `prior` under the same `contract_id` is classified `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING`, with or without failure events (the code's present rule). (2) When `new.failure_events_preceding` is non-empty and the stated scope differs, that is, the sorted triples `(edit_id, reason_kind, rationale)` of `scope_exclusions` differ, under the same `contract_id`, the result is also `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING`. (3) Whenever a ledger is supplied to `eval_nonvacuous` or `check_account`, the question's own pairs and exclusions, under the active `contract_id` and with the failure events the ledger records under that id, are classified against every ledger entry as if appended; `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` refutes `NonVacuous` with `defect_kind="post_failure_narrowing"`, whether or not a new entry is supplied.
```

- [ ] **Step 2: Write the failing tests.** Use the inputs of `hr_binding_and_ledger_variants.py` (lines 64–100):

```python
IDX = {"grain_l": "l_default", "boundary_beta": "b0", "continuity_omega": "Omega_default",
       "contract_id": "htv_q_lamp", "standard_or_metric": None}
EX_A = [{"edit_id": "old", "reason_kind": "formal_scope", "rationale": "A: only upward transitions"}]
EX_B = [{"edit_id": "old", "reason_kind": "physical_scope", "rationale": "B: another stated scope"}]
PAIRS = [["id", "b0"], ["toggle", "b0"]]


def entry(eid, pairs, excl, fails, contract_id="htv_q_lamp"):
    return {"entry_id": eid, "timestamp_event": eid, "indices": {**IDX, "contract_id": contract_id},
            "contract_pairs": pairs, "scope_exclusions": excl,
            "normal_conditions_desc": "ordinary operation", "failure_events_preceding": fails}


def ledger_spec(q_excl, ledger, contract_id="htv_q_lamp"):
    return {"target_org": switch_lamp(edits={"toggle": [True], "old": [False]}),
            "question": {"question_id": "q_lamp", "query": ["lamp"], "scope_exclusions": q_excl},
            "indices": {**IDX, "contract_id": contract_id}, "ledger": ledger}


def test_r7_v11_scope_change_after_failure_is_refused():
    _, v = account(ledger_spec(EX_B, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                                      "new_entry": entry("e2", PAIRS, EX_B, ["failed_once"])}))
    assert v.status == "refuted" and details(v)["nv_defect_kind"] == "post_failure_narrowing"


def test_r7_v10_disagreeing_history_without_new_entry_is_refused():
    _, v = account(ledger_spec(EX_A, {"prior_entries": [entry("e1", [["id", "b0"], ["old", "b0"]], [], ["failed_old"])]}))
    assert v.status == "refuted" and details(v)["nv_defect_kind"] == "post_failure_narrowing"


def test_r7_rationale_change_needs_new_index():
    # Review Focus 3.
    ex_a2 = [{**EX_A[0], "rationale": "A, reworded"}]
    _, v_same = account(ledger_spec(ex_a2, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                                           "new_entry": entry("e2", PAIRS, ex_a2, ["f"])}))
    assert v_same.status == "refuted"
    _, v_new = account(ledger_spec(ex_a2, {"prior_entries": [entry("e1", PAIRS, EX_A, [])],
                                          "new_entry": entry("e2", PAIRS, ex_a2, ["f"], "htv_q_lamp_v2")},
                                   contract_id="htv_q_lamp_v2"))
    assert v_new.status == "certified"
```

Expected today: the first two fail with `assert 'certified' == 'refuted'`; in the third, the first assertion fails the same way.

- [ ] **Step 3: Implement** as described under Interfaces.

- [ ] **Step 4: Verify.** The three tests pass. `test_ir_and_algebra.py` (the ledger test near line 977) and `test_four_structural_changes.py::test_audit_remediation_m3_ledger_binding_dual_and_ident_f33` pass unchanged. Full suite `2 failed, 500 passed`; honest-accounts check passes. `hr_binding_and_ledger_variants.py` exits 1.

- [ ] **Step 5: Commit** `primitives.py`, the kernel file, the test file and spec 02; subject: `Harness R7: the contract history compares pairs and stated scope`.

### Task 7: R8, the loader refuses what it now defaults

**Files:** modify `src/fable_harness/ir/formula_parser.py`: `coerce_ground_val_for_sort` (float branch, lines 401–403), `load_compact_spec` (question at lines 2686–2688, candidate at lines 2709–2712 and 2784), `load_compact_organization` (`org_id` at line 2233, `identity_edit` at line 1895); modify `src/fable_harness/ir/question.py`: `QProd._validate_partition_map_consistency` (lines 46–60); test file; spec 02 §2.1 and §2.5.

**Interfaces.** Signatures unchanged. (1) `"candidate": null` present in the spec mapping raises `CFSIRError("'candidate' is null; omit the key for a self-check or give a candidate")`; an absent key stays a self-check. (2) The keys `question_id` and `cfs_semantics_mode` of the question, `candidate_id` and `cfs_semantics_mode` of the candidate, `transport_id` of the candidate's `transport` mapping, and `org_id` and `identity_edit` of an organization raise `CFSIRError` when present with the value `""` or `None`; when absent, the defaults stay. (3) A Python `float` for a real port is accepted only when its shortest representation `repr(val)` has at most 15 significant digits (`sys.float_info.dig`); otherwise `FragmentViolationError` naming the port and suggesting a string such as `"n/d"` or a `Decimal`. (4) The `QProd` validator keys each value by `canonical_ground_val_key` semantics without importing the kernel: `GroundReal` by `Fraction(num, den)`, `GroundBitSet` by the sorted set of its elements, `GroundTuple` item by item under the same rule, every other value by `model_dump_json()`.

- [ ] **Step 1: Enter the spec amendments.** In spec 02 §2.1, insert after the line that begins "- `GroundVal = Union[":

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R8; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> The compact loader (`load_compact_spec`, `load_compact_organization`, `coerce_ground_val_for_sort`) refuses the following inputs instead of repairing them. A binary floating-point number is accepted for a real port only if its shortest decimal form has at most 15 significant digits, and it then denotes that decimal exactly; otherwise it is refused, and the value must be given as a string (`"n/d"` or a decimal) or a `Decimal`. A key given with an empty string or null for `question_id`, `cfs_semantics_mode`, `candidate_id`, `transport_id`, `org_id` or `identity_edit`, or `"candidate": null`, is refused; a default applies only when the key is absent. Digits lost before the loader receives a value (for example by a JSON reader that parses numbers as binary floats) cannot be detected here.
```

In spec 02 §2.5, insert after the table row of `QProd`'s table (after the table that contains the `QProd` row):

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R8; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `QProd.partition_map` is a function: two keys that denote the same values (for reals, the same rational after normalization, so `1/2` and `2/4` are one key) may not carry different labels, whether the question is built by the loader or directly.
```

- [ ] **Step 2: Write the failing tests.**

```python
from fractions import Fraction

from fable_harness.ir import CFSIRError, FragmentViolationError, GroundReal, QProd, coerce_ground_val_for_sort, real_sort

C01 = {"target_org": switch_lamp(), "question": {"question_id": "q_lamp", "query": ["lamp"]}}


def test_r8_null_candidate_refused():
    with pytest.raises(CFSIRError):
        load_compact_spec({**C01, "candidate": None})


@pytest.mark.parametrize("key", ["cfs_semantics_mode", "question_id"])
def test_r8_empty_strings_refused(key):
    with pytest.raises(CFSIRError):
        load_compact_spec({**C01, "question": {**C01["question"], key: ""}})


def test_r8_long_float_refused():
    with pytest.raises(FragmentViolationError):
        coerce_ground_val_for_sort(0.1234567890123456789012347, real_sort())


def test_r8_float_digit_boundary():
    # Review Focus 4.
    v = coerce_ground_val_for_sort(0.1, real_sort())
    assert Fraction(v.num, v.den) == Fraction(1, 10)
    v = coerce_ground_val_for_sort(0.25, real_sort())
    assert Fraction(v.num, v.den) == Fraction(1, 4)
    with pytest.raises(FragmentViolationError):
        coerce_ground_val_for_sort(0.30000000000000004, real_sort())


def test_r8_partition_map_normalized():
    with pytest.raises(Exception):
        QProd(kind="production", target_ports=["w"],
              partition_map=[([GroundReal(kind="real", num=1, den=2)], "low"),
                             ([GroundReal(kind="real", num=2, den=4)], "high")])
```

Check the export names (`FragmentViolationError`, `real_sort`, `GroundReal`) against `src/fable_harness/ir/__init__.py` and import from the defining module if one is not exported. Expected today: every test above fails with `Failed: DID NOT RAISE`, except `test_r8_float_digit_boundary`, which fails only at its last `pytest.raises`.

- [ ] **Step 3: Implement** as described under Interfaces; one private helper `_present_nonempty(mapping, key, default, context)` in `formula_parser.py` serves every key of (2).

- [ ] **Step 4: Verify.** The tests pass; `test_four_structural_changes.py` passes unchanged (it uses the floats 0.25, 0.5 and 2.5, all accepted); full suite `2 failed, 506 passed`; honest-accounts check passes. `hr_input_layer_variants.py` exits 1.

- [ ] **Step 5: Commit** `formula_parser.py`, `question.py`, the test file and spec 02; subject: `Harness R8: the loader refuses null candidates, empty keys, long floats; QProd keys normalized`.

### Task 8: R9, the active set: empty refused, used set reported

**Files:** modify `src/fable_harness/ir/builders.py`: `make_candidate_account` (line 1612; the `else` branch at line 1791); modify `src/fable_harness/ir/formula_parser.py`: `CompactVerificationSpec` (lines 1536–1547) and `load_compact_spec` (after line 2794); modify the kernel file: `check_account` final details (the three `details` dicts at lines 6195, 6230 and 6260); test file; spec 02 §2.6 and §2.7.6.

**Interfaces.** `make_candidate_account(...)` keeps its signature; `active_gamma=[]` (given and empty) raises `CFSIRError("active_gamma was given empty; omit it to let the builder choose, or name at least one component")`. `CompactVerificationSpec` gains a last field `builder_notices: tuple[str, ...] = ()`; `load_compact_spec` adds the notice `"active_gamma supplied as [...] was checked as [...]; subnetwork_background [...]; assembly_background [...]"` when the candidate mapping had an `active_gamma` key and the built candidate's `active_gamma` differs from the supplied list with duplicates removed. `check_account`'s details gain `active_gamma`, `subnetwork_background` and `assembly_background` (the candidate's lists as checked); the mode is there since Task 2. The builder's rewriting of a non-empty supplied active set is reported, not refused: measured in the scratch copy, refusing it changes two existing tests (`test_post_m4_high_level_question_transport_account_builders_and_transcendental_hint` and `test_audit_remediation_m2_semantic_noncircularity_and_tautology_clamps`, both in `test_four_structural_changes.py`). Content fingerprints are not added: V9 does not need them.

- [ ] **Step 1: Enter the spec amendments.** In spec 02 §2.6, insert after the bullet that begins "- **Ownership Gate":

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R9; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `make_candidate_account` refuses an `active_gamma` that is given and empty. When it is given and the candidate the builder returns has a different `active_gamma` (duplicates removed), the compact loader records the change in `CompactVerificationSpec.builder_notices`.
```

In spec 02 §2.7.6, insert after item 5 of "Normative `VerdictEnvelope.status` Semantics":

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R9; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> The `details_json` of a `check_account` verdict reached after all its conjuncts have run (`"certified"`, `"refuted"` or `"unsettled"`, not an early exposure refutation or a `"timeout"`) names what was checked: `active_gamma`, `subnetwork_background` and `assembly_background` as used, and `cfs_semantics_mode`.
```

- [ ] **Step 2: Write the failing tests.**

```python
def test_r9_empty_active_gamma_refused():
    with pytest.raises(CFSIRError):
        load_compact_spec({**C01, "candidate": {"active_gamma": []}})


def test_r9_used_sets_reported():
    b, v = account({**C01, "candidate": {"active_gamma": ["Bulb"]}})
    d = details(v)
    assert d["active_gamma"] == b.candidate.active_gamma
    assert d["assembly_background"] == b.candidate.assembly_background
    assert bool(b.builder_notices) == (b.candidate.active_gamma != ["Bulb"])
```

Expected today: the first fails with `Failed: DID NOT RAISE`; the second with `KeyError: 'active_gamma'`.

- [ ] **Step 3: Implement** as described under Interfaces.

- [ ] **Step 4: Verify.** Tests pass; full suite `2 failed, 508 passed`; honest-accounts check passes.

- [ ] **Step 5: Commit** `builders.py`, `formula_parser.py`, the kernel file, the test file and spec 02; subject: `Harness R9: empty active set refused; verdict names the sets checked`.

### Task 9: R11, a dual comparison that compares less says so

**Files:** modify the kernel file: `check_dual_metamorphic` (lines 6565–6665); test file; spec 03 §3.3.

**Interfaces.** Signature unchanged. `comp_glossary` maps canonical component ids to obfuscated ones (`build_glossary_bijection_transport`, `ir/builders.py` line 2329). Compute `uncompared = sorted(canon components not in comp_glossary keys) + sorted(obf components not in comp_glossary values)`. If it is non-empty, return `_make_verdict(claim_name, "unsettled", indices or _default_indices(), cfs_semantics_mode, ..., None, details, unsettled_reasons=[f"uncompared_component:{c}" for c in uncompared])` before any solver call. Every verdict of the function (unsettled, and the forward or reverse verdict returned today) carries `compared_components` (the glossary's pairs), `uncompared_components` and `compared_pairs` in its details; for the verdicts of `verify_f1_portfolio`, rebuild the envelope with `model_copy(update={"details_json": ...})` that merges the keys.

- [ ] **Step 1: Enter the spec amendment.** In spec 03 §3.3, append at the end of the section:

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R11; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `check_dual_metamorphic` (an `(F1)` cross-check of two formalisations through a glossary) compares only the components its glossary names. When a component of either organization is not named, the result is `"unsettled"`, with one `unsettled_reasons` entry per such component; every result lists in `details_json` the glossary's component pairs (`compared_components`), the components the glossary does not name (`uncompared_components`, those of the first organization then those of the second) and the contract pairs (`compared_pairs`).
```

- [ ] **Step 2: Write the failing test.**

```python
from fable_harness.ir import load_compact_organization
from fable_harness.kernel import check_dual_metamorphic


def test_r11_partial_glossary_is_unsettled():
    canon = {"org_id": "canon", "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
             "knobs": [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle", "values": [True], "baseline": [False]}],
             "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"}}
    obf = copy.deepcopy(canon)
    obf["org_id"] = "obf"
    obf["relations"]["Bulb"] = "lamp != mid"
    oc, oo = load_compact_organization(canon), load_compact_organization(obf)
    pg = {"sw": "sw", "mid": "mid", "lamp": "lamp"}
    v = check_dual_metamorphic(oc, oo, port_glossary=pg, comp_glossary={"K_sw": "K_sw"},
                               contract_pairs=[("id", "b0")], check_both_directions=True)
    assert v.status == "unsettled"
    assert details(v)["uncompared_components"] == ["Bulb", "Relay", "Bulb", "Relay"]
```

Expected today: fails with `assert 'certified' == 'unsettled'`.

- [ ] **Step 3: Implement.** **Step 4: Verify** (the three existing calls in `test_four_structural_changes.py` use full glossaries and keep their verdicts; measured in the scratch copy; full suite `2 failed, 509 passed`; honest-accounts check). `hr_exports_and_comparisons.py` exits 1. **Step 5: Commit** the kernel file, the test file and spec 03; subject: `Harness R11: dual comparison with an incomplete glossary is unsettled`.

### Task 10: R12, internal solver names cannot equal a port's

**Files:** modify `src/fable_harness/kernel/z3_compiler.py`: `CompiledOrg._init_port` (scalar branch lines 272–286, tuple branch lines 243–268); test file; spec 03 §2.1.

**Interfaces.** New module constant `INTERNAL_SYMBOL_PREFIX = "__"`. Every name the kernel creates for itself already begins with it (selectors `__f1s1_<k>`, `__f2pf_<i>` and the others in `f1_portfolio.py` lines 1233–2768 and the kernel file lines 712 and 735; fresh environments `__eff_u`, `__nc_*`, `__qa_*` and the others). Rule: a port whose `port_id` begins with `INTERNAL_SYMBOL_PREFIX` never uses its id as its solver symbol; it takes the fallback symbol `f"{var_prefix}p{index}__{slug}"` already used for ports that are not clean ASCII (and likewise for tuple fields). A port id that does not begin with `__` keeps its id.

- [ ] **Step 1: Enter the spec amendment.** In spec 03 §2.1, insert after the sort table:

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R12; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> Solver names beginning with `__` are reserved for the kernel's own selectors, trackers and fresh copies. A port whose id begins with `__` is given a generated solver name, so no port can denote the same solver constant as an internal name.
```

- [ ] **Step 2: Write the failing test.**

```python
from fable_harness.kernel import CompiledOrg


def test_r12_port_cannot_take_selector_name():
    org = load_compact_organization({**switch_lamp(), "ports": {"__f1s1_Relay": "bool", "mid": "bool", "lamp": "bool"},
                                     "knobs": [{"comp_id": "K_sw", "port_id": "__f1s1_Relay", "edit_id": "toggle",
                                                "values": [True], "baseline": [False]}],
                                     "relations": {"Relay": "mid == __f1s1_Relay", "Bulb": "lamp == mid"}})
    name = CompiledOrg(org).port_vars["__f1s1_Relay"][0].decl().name()
    assert not name.startswith("__")
```

Expected today: fails with `AssertionError` (the name is `__f1s1_Relay`).

- [ ] **Step 3: Implement.** **Step 4: Verify**: the test passes; the collision tests of `test_track1_m1_ir_solver.py` (`test_z3_compiler_tuple_sort_collision_matrix_and_fresh_env`, `test_r2_4_roles_r1_qe_symbol_collision_isolation`, `test_roles_r6_prune_dead_real_cond_ite_and_soundness`, `test_r10_elim_term_ite_skolem_collision_and_nlqsat_alternating`), which use ports beginning with `__`, pass unchanged (measured in the scratch copy); full suite `2 failed, 510 passed`; honest-accounts check. **Step 5: Commit** `z3_compiler.py`, the test file and spec 03; subject: `Harness R12: reserved prefix for internal solver names`.

### Task 11: R15, compiled objects cannot go stale

**Files:** modify `src/fable_harness/kernel/z3_compiler.py`: `CompiledOrg.__init__` (line 148); modify `src/fable_harness/kernel/f1_portfolio.py`: `ensure_shared_context` (lines 78–105); modify the kernel file: `check_identifiability` (line 6307) and `compute_effective_component_ports` where they accept a `CompiledOrg`; modify `src/fable_harness/ir/errors.py`; test file; spec 03 §2.1.

**Interfaces.** `CompiledOrg.__init__` stores `self.org = org.model_copy(deep=True)` and compiles from that copy, and stores `self.source_fingerprint: str`, the SHA-256 of `self.org.model_dump_json()`. New `CompiledOrg.assert_fresh() -> None` raises `StaleCompiledOrgError(CFSIRError)` when the fingerprint of `self.org` differs. `ensure_shared_context` calls `assert_fresh()` on both inputs that are `CompiledOrg`, and so do `check_identifiability` and `compute_effective_component_ports`. The shared-context cache keyed by `id(co_e)` is safe because `co_e.org` can no longer change unnoticed.

- [ ] **Step 1: Enter the spec amendment.** In spec 03 §2.1, after the R12 block:

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R15; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `CompiledOrg` compiles a private copy of the organization it is given, so later changes to the caller's object do not reach it; a change to the copy itself (`CompiledOrg.org`) is detected by a fingerprint when the object next enters `ensure_shared_context`, `check_identifiability` or `compute_effective_component_ports`, and is refused there with `StaleCompiledOrgError`.
```

- [ ] **Step 2: Write the failing tests** (the package's probe A05, `audit/api.py` lines 152–170, in repository form):

```python
from fable_harness.kernel import check_identifiability, validate_static_and_algebra


def test_r15_caller_mutation_does_not_reach_compiled():
    d = load_compact_organization(switch_lamp())
    co = validate_static_and_algebra(d)
    before = check_identifiability(co, ["lamp"], "sw", obs_values=[True]).status
    d.relations[:] = [r for r in d.relations if r.comp_id != "Bulb"]
    assert co.org != d
    assert check_identifiability(co, ["lamp"], "sw", obs_values=[True]).status == before


def test_r15_mutating_compiled_copy_is_refused():
    co = validate_static_and_algebra(load_compact_organization(switch_lamp()))
    co.org.relations.pop()
    with pytest.raises(CFSIRError):
        check_identifiability(co, ["lamp"], "sw", obs_values=[True])
```

Expected today: the first fails at `assert co.org != d` (they are the same object); the second fails with `Failed: DID NOT RAISE`.

- [ ] **Step 3: Implement.** **Step 4: Verify** (measured in the scratch copy: the private copy changes no existing test; full suite `2 failed, 512 passed`; honest-accounts check). **Step 5: Commit** the four source files, the test file and spec 03; subject: `Harness R15: compiled organizations snapshot their source and refuse staleness`.

### Task 12: R10, exported values exact or marked

**Files:** modify `src/fable_harness/ir/sorts.py` (after `GroundVal`, line 203); `src/fable_harness/ir/verdicts.py` (`PortValueBinding`, line 234); `src/fable_harness/ir/__init__.py` (exports); `src/fable_harness/kernel/z3_compiler.py`: `_decode_scalar_val` (line 1553; the algebraic branch at lines 1582–1584) and the tuple branch of `decode_port_val` (lines 1598–1624); test file; spec 02 §2.1 and §2.7.6.

**Interfaces.** New models in `sorts.py`, not members of `GroundVal`, so no input path accepts them:

```python
class GroundRealApprox(StrictModel):
    kind: Literal["real_approx"]
    num: int
    den: Annotated[int, Field(ge=1)]
    algebraic: str      # the solver's exact text of the algebraic number, e.g. "root-obj(x^2 - 2, 2)"

class GroundTupleApprox(StrictModel):
    kind: Literal["tuple_approx"]
    items: list[ScalarGroundVal | GroundRealApprox]

ExportGroundVal = Union[GroundVal, GroundRealApprox, GroundTupleApprox]
```

`PortValueBinding.value: ExportGroundVal`. `_decode_scalar_val` returns `GroundRealApprox(num, den, algebraic=mv.sexpr())` for a `z3.AlgebraicNumRef` (the rational is `mv.approx(20)` as today); `decode_port_val` returns `GroundTupleApprox` for a tuple port when any field decoded to `GroundRealApprox`, and `GroundTuple` otherwise. Rational solver values are exported exactly as today. `check_identifiability` keeps its `approximate_witness_ports` details key.

- [ ] **Step 1: Enter the spec amendments.** In spec 02 §2.1, after the R8 block:

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R10; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> Values the kernel exports in witnesses and counterexamples are exact or marked. An irrational algebraic value is exported as `GroundRealApprox(kind="real_approx", num, den, algebraic)`: `num/den` is a rational approximation and `algebraic` is the solver's exact description; a tuple with such a field is exported as `GroundTupleApprox(kind="tuple_approx", items)`. Neither is a `GroundVal`, so neither is accepted as input.
```

In spec 02 §2.7.6, in the code block, the line `    value: GroundVal` of `PortValueBinding` stays; insert after the code block:

```markdown
> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R10; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `PortValueBinding.value` is `GroundVal | GroundRealApprox | GroundTupleApprox` (see §2.1): exported witnesses may carry the two marked kinds.
```

- [ ] **Step 2: Write the failing tests.**

```python
def sq(org_id, y):
    return {"org_id": org_id, "ports": {"x": "real", "y": "real", "s": "bool"},
            "knobs": [{"comp_id": "K", "port_id": "s", "edit_id": "t", "values": [True], "baseline": [False]}],
            "relations": {"Sq": f"x*x == 2 and y == {y}"}}


def test_r10_v7_irrational_witness_marked():
    _, v = account({"target_org": sq("d", 0), "question": {"query": ["y"]}, "candidate": {"model_org": sq("e", 1)}})
    assert v.status == "refuted"
    ce = v.counterexample.model_dump(mode="json")
    xv = next(w["value"] for w in ce["y_witness"] if w["port_id"] == "x")
    assert xv["kind"] == "real_approx" or xv["num"] ** 2 == 2 * xv["den"] ** 2


def test_r10_tuple_field_marked():
    # Review Focus 5. Write a tuple-sorted port p = (x: real, f: bool) with relation "p.0 * p.0 == 2"
    # in the IR form used by test_track1_m1_ir_solver.py::test_z3_compiler_tuple_sort_collision_matrix_and_fresh_env,
    # in target and model, the model differing in one Boolean port as in V7; assert the refuted verdict's
    # witness for p has kind "tuple_approx" and its first item kind "real_approx", and that no exception is raised.
    ...
```

The coding agent writes the body of `test_r10_tuple_field_marked` to the comment, from the tuple-port builders of the named test. Expected today: `test_r10_v7_irrational_witness_marked` fails at the last assertion (kind `real`, and the square of the exported number is not 2); the tuple test fails at the kind assertion.

- [ ] **Step 3: Implement.** **Step 4: Verify**: both tests pass; `test_four_structural_changes.py::test_audit_remediation_m1_identifiers_precision_and_irrational_flag` passes unchanged; full suite `2 failed, 514 passed`; honest-accounts check. If any kernel path raises on a `GroundRealApprox` (for example by calling `canonical_ground_val_key` on a decoded witness), stop and report the trace: the decoder is meant to be export-only, and a path that feeds witnesses back is a finding. `hr_exports_and_comparisons.py` exits 1. **Step 5: Commit** the five source files, the test file and spec 02; subject: `Harness R10: irrational exported values carry a mark`.

### Task 13: Close-out

**Files:** modify `semantics/audit/13_harness_audit_package/04_hardening_review.md` (append only) and `CHANGELOG.md`.

- [ ] **Step 1: Full suite.** `FABLE_SLA_SCALE=2.0 PYTHONPATH=src .venv/bin/python -m pytest tests/fable_harness -q`: only the two allowed failures, `2 failed, 514 passed` if every executed task added the tests written here. Record the counts.
- [ ] **Step 2:** `make validate`: 0 errors.
- [ ] **Step 3: Probe scripts.** Run each of the eight with `PYTHONHASHSEED=0 .venv/bin/python <script>` from the repository root, and once more at `d775163` (check out `src/` of that commit into a folder outside the repository and run the scripts with `PYTHONPATH` pointing there, or take the "before" column from the review's section 3, which records it). Edit none of them. Expected after this wave: `hr_tautology_redundant_component.py` and `hr_tautology_chain_and_identification.py` still exit 0 (R5, R6 and, by ruling 8, R3 are not repaired); `hr_tautology_mode_and_entry_points.py` exits 1 for its `strict_baseline` claim while its claim on `eval_noncircular` alone (V5) still holds.
- [ ] **Step 4: Honest accounts and controls** as in the Global Constraints.
- [ ] **Step 5: Write section 8** at the end of the review, headed `## 8. After the first wave of repairs (added by the coding agent)`: one table with the columns script, claim line (the label and the first words of the text), holds before, holds after; then one sentence per repair saying whether its smallest failing test now passes; then the suite counts, the statement that Tasks 3 and 4 were not executed (ruling 8) so V5 and V6 stay open, and anything that stopped a task. Tag each substantive paragraph `[Marr:I]`. Do not edit sections 1 to 7.
- [ ] **Step 6: Changelog.** Add under `## 2026-12-15` an entry `### Harness: first wave of gap repairs (plan 2026-12-15-harness-gap-repairs)` listing the repairs made, the spec sections amended (marked blocks), that decision D1 and Tasks 3 and 4 moved to the second plan (ruling 8), and the suite result.
- [ ] **Step 7: Commit** the two files; subject: `Harness gap repairs, first wave: close-out and probe results`.

---

## Not in this plan

- **R5 and R6** (an assignment field in the IR and the witness clause that reads it; the restatement judgment as a declared input) wait for the rule the closing batch of the text's revision is drafting. V1, V2, the chain case and C10 are unchanged by this plan. A second plan follows.
- **Tasks 3 and 4: decision D1, R3, and the part of R2 that puts the re-check inside `eval_noncircular`** (ruling 8). The review's V5 (the stand-alone check certifies F01) and V6 (the identification exception) stay open. The two tasks and their measurements stay above as the record the second plan starts from.
- **R13** (the outside report's wrapper script, cause groups G17 to G19 and the JSON-reading half of G10): the script is not code of this repository.
- **R14** (the closure rule, ledger item B1 and candidate `CFS-S04`; the contract-history rule, ledger item A13): the owner's to decide. This plan changes neither rule's direction; Task 6's amendment describes the code of the hardening and names A13 as open. The refusal of the closure precondition by an exception, which the wrapper reports as a refutation, is unchanged.
- **The duplicate ledger entry id reported as `post_failure_narrowing`** (review, section 5): a correct label needs a new `defect_kind` value in spec 02 §2.7.6, which changes the envelope's shape.
- **The budget of the re-check** (review, section 5: it reuses the caps of the first run without deducting the time spent): a conjecture from reading, not measured.
- **Port names that collide with keywords** (limit A10, `true` as a port name) and fingerprints of every object in the verdict (the larger form of R9).

## After this plan

1. The second plan, for R5 and R6, once the closing batch has fixed the wording of ruling 1 (a) and (b); it amends spec 02 (`CompDecl`, `OrganizationIR`, transport) and spec 03 §4.3 (`NC-2b'`, `NC-3`), and changes C10's expectation with it. It also decides Tasks 3 and 4 of this plan (D1, V5, V6) against that rule (ruling 8).
2. The owner's answers on B1 and A13 (and on D1, if the second plan asks for it); each marked amendment of this plan is then kept, rewritten or deleted.
3. The wrapper's faults go back to the outside report's author, or the repository ships its own command-line checker (R13).
4. Another round of attacks on the repaired harness, as the owner intends.

## Audit of the amendment texts (added by the auditing agent, 2026-12-15)

LLM-assisted check of the thirteen marked amendments of the executed tasks against spec 03 §2.1, §3.3, §4.3 and §7.3, spec 02 §2.1, §2.5, §2.6, §2.7.2 and §2.7.6, the functions the tasks name, and the review's sections 3, 4.3 and 6, under the rulings of the audit brief (Tasks 3 and 4 not executed). Every anchor line the plan names for an insertion occurs exactly once in its spec. Corrections were made in place; the rest of the plan was brought into line with ruling 8 (Goal, Review Focus, plain-terms section, file map, suite counts from Task 5 on, Task 13, "Not in this plan", "After this plan").

| Task | Repair | Spec section | Result | What was wrong |
|---|---|---|---|---|
| 1 | R1 | 03 §4.3 | corrected | It said every footprint is cut alike, which holds only with Task 4; it now describes the identification exception as the code has it, says that a component with no effective port that is not tautological is left uncut, says that the all-tautological refutation raises at `d775163` until R4, and names the tautology test as well as the dependence test as a source of timeout. |
| 1 | R1 | 03 §7.3 | corrected | It named only the dependence test, while Task 1 also turns an undecided tautology test into a timeout. |
| 2 | R2 | 03 §4.3 | corrected | It said the strict verdict is unchanged, but the task returns a re-check timeout as the strict verdict. |
| 6 | R7 | 02 §2.7.2 | corrected | It stood beside the two bullets on strict subsets, which it contradicts, without saying which governs; one sentence now says the bullets are the earlier text and the block the code. |
| 7 | R8 | 02 §2.1 | corrected | "Never repairs an input silently" is wider than R8 and stays false after the task (for example an empty `author_boundary_tag` is still defaulted); it now introduces the listed refusals only. |
| 7 | R8 | 02 §2.5 | stands | The amendment was right; the task's gloss of `canonical_ground_val_key` was corrected instead, because keying bit sets and tuples by their JSON would not make equal values one key. |
| 8 | R9 | 02 §2.6 | corrected | It named only the background partition, but the builder also promotes components that a contrast edit replaces, and the task's notice fires on any difference. |
| 8 | R9 | 02 §2.7.6 | corrected | It claimed the keys for every `check_account` verdict, but the task adds them only to the certified, refuted and unsettled verdicts at the end, not to the early exposure refutation or a timeout. |
| 9 | R11 | 03 §3.3 | corrected | It said the lists are what was compared, but `compared_components` is the glossary's pairs, which overstate the comparison when `active_gamma_obf` is narrower or the reverse direction is skipped (see "For a ruling"). |
| 10 | R12 | 03 §2.1 | stands | Every fixed internal name in the kernel modules begins with `__`, and the scalar and tuple branches of `_init_port` agree with the text. |
| 11 | R15 | 03 §2.1 | corrected | "At the next kernel entry" is false for entries that take a `CompiledOrg` without passing through the three checks the task adds (for example `derive_roles` and `check_exposure_completeness`); the three are now named. |
| 12 | R10 | 02 §2.1 | stands | It agrees with the task's models and decoder; every export path found goes through `decode_port_val`. |
| 12 | R10 | 02 §2.7.6 | stands | It agrees with the task's widened `PortValueBinding.value`. |

For a ruling:

1. In the identification exception that stays in this wave, the invariance comparison treats a solver `unknown` as "not invariant", so the feature ports are cut and an undecided call can end in `"refuted"`, against spec 03 §7.3. The amendment of Task 1 now says so. Option (a): Task 1 also returns `"timeout"` with stage `nc_semantic_recheck` on an `unknown` there; this costs a few lines in a function Task 1 already changes and one monkeypatched test, and its effect on the suite has not been measured. Option (b): leave it, and accept a known §7.3 inconsistency until Task 4 removes the exception in the second wave.
2. `check_dual_metamorphic` also compares less than it reports when `active_gamma_obf` names fewer components than the glossary, and when `subnetwork_background_obf` is non-empty with `check_both_directions=True` (the reverse direction is then skipped without notice). Option (a): extend Task 9 so that these cases give `"unsettled"` or are reported; this adds code and tests beyond the review's smallest failing test. Option (b): leave Task 9 as written; the amendment is now accurate about what it lists, and the close-out records the remaining gap.

What became of the two points (added by the orchestrating session): point 1 is ruling 9 (option (a)); point 2 is ruling 10 (option (b)). The open item in Task 2 is ruling 11.

Not checked: no test, probe or measurement of the plan was rerun (the baseline `2 failed, 488 passed`, the scratch-copy results and the "expected today" failures are taken as the plan states them), and the counts from Task 5 on are computed from the tests the plan writes. The test bodies were compared with the amendments only for names, statuses, stage strings and `details_json` keys, not run. Spec 03 §2.1's flattening rule (`{port_id}__f{idx}`) was read as naming the variable, not its solver symbol, which the code already overrides for ports that are not clean identifiers.
