---
title: "CFS revision, batch 2 (the account): what the kernel returns on the cases the questions turn on"
created: 2026-12-11
status: draft
method: "LLM-assisted. A coding agent ran the existing kernel, unchanged, in its two modes on the cases listed in the hand-off of the batch's analysis, with one script for each run, and recorded what each mode returned against what the analysis expected. Every run of the hand-off was made; the other three runs of report 04 section 8 (D-03, D-08, D-07) belong to other batches and were not run, and the whole test suite was not run. Neither mode implements the later text, so a result shows what the code does today and nothing about what a repair requires. No file under src/ or tests/ was changed. The repository owner has not reviewed it."
analysis: "semantics/spec/05_revision/batch_2/01_analysis.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 2 (the account): what the kernel returns on the cases the questions turn on

Nothing in this file edits the baseline, the later text, a spec, the kernel or the tests, and nothing in it is approved. It reports what the code returned. It does not say what a result means for the theory or which option the owner should choose.

## 1. What was run and how to run it again

Ten scripts, one for each run K2.1 to K2.10 of section 12 of `semantics/spec/05_revision/batch_2/01_analysis.md`, are in `semantics/spec/05_revision/batch_2/scripts/code_runs/`. A small shared helper, `k2_common.py`, puts the repository root and `src/` on `sys.path` and prints a verdict envelope in full. Each script is run from the repository root:

```
.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/NAME.py
```

| Run | Script | Exit status | Wall time |
|---|---|---|---|
| K2.1 | `run_K2_1_qrange_faithful_coarse.py` | 0 | 0.4 s |
| K2.2 | `run_K2_2_missing_relation_entry.py` | 0 | 0.5 s |
| K2.3 | `run_K2_3_fs_standard_uncovered_zero.py` | 0 | 0.2 s |
| K2.4 | `run_K2_4_timeout_after_refutation.py` | 0 | 7.4 s |
| K2.5 | `run_K2_5_p_because_p.py` | 0 | 0.4 s |
| K2.6 | `run_K2_6_bell_beside_tide.py` | 0 | 0.6 s |
| K2.7 | `run_K2_7_relabelling_only.py` | 0 | 0.4 s |
| K2.8 | `run_K2_8_silent_narrowing.py` | 0 | 0.4 s |
| K2.9 | `run_K2_9_roles_composite.py` | 0 | 0.5 s |
| K2.10 | `run_K2_10_roles_two_ports_one_component.py` | 0 | 0.4 s |

No run came near the ten-minute limit. An exit status of 0 means the script finished, not that the result matched the expectation. The existing test file `tests/fable_harness/test_w2_grouping.py` was run once to confirm how `build_part_v_3comp_and_deriv11` and `compute_qrange` behave (`.venv/bin/python -m pytest tests/fable_harness/test_w2_grouping.py -q -p no:cacheprovider`: 4 passed).

Conventions. The two modes are `strengthened_v1` and `strict_baseline`, passed as `cfs_semantics_mode`. The kernel lists a role as the pair `(w, u)` for "w is downstream of u". `evaluate_fs_standard` has no mode parameter. Nothing under `src/` or `tests/` was edited, and no kernel function was patched or replaced; where a case needed a variant, the object a builder returns was copied with `model_copy` or rebuilt through `model_validate`, or a public constructor was used.

## 2. Results

| Run | Bears on | strengthened_v1 returned | strict_baseline returned | The analysis expected | Agreement |
|---|---|---|---|---|---|
| K2.1 | D-01 (code only), R2.2 | Coarse witness: 2 of 5 partition queries kept with `c_base`, 1 of 5 with the deletion contract `c_del`; identity: 5 of 5 both times. Faithful example: coarse 2 of 5, identity 5 of 5; (F1) and (F2) certified. With the target's solutions cut to {0,1}: coarse still 2 of 5. | The same, query for query. | Whole-domain factorization in both modes; faithful example 2 of 5 against 5. | agrees |
| K2.2 | R2.1 | Removed model entry (k_resp, break_law): resolved to `FullRel`; `check_account` refuted at (F1) and (F2). Same for a removed target entry. Never `unsettled`. Removing the entry of a port-setting edit: `validate_static_and_algebra` raised `PortSetCylinderError`, no verdict. | The same. | The full relation is used for the missing entry; never unsettled. | agrees for the rel_replace edits; the port-setting case raised an error the hand-off did not mention |
| K2.3 | R2.7 | Pair outside every class: `passes_fs` True, `uncovered_pairs` [out], uncovered fraction 0.2; with `require_full_coverage=True`, `passes_fs` False. Every weight zero: `PairWeight(weight=0.0)` refused; with `model_construct`, `ZeroDivisionError` in every run. | No mode parameter; one function, one result. | A pass with the uncovered pair listed; zero shares with no refusal. | agrees for the first half; differs for the second |
| K2.4 | R2.1 | Case refuted by (F1): status `timeout`, `timed_out_stage` A or NonCircular, with `F1` False recorded; the counterexample slot holds the timeout diagnostic. | The same on W3-01a. | "timeout" overall, which is option C of R2.1 for timeouts. | agrees (timing-dependent) |
| K2.5 | R2.9, R2.10 | `eval_noncircular` refuted, clause NC-2b, clamping component k_law, in both cases. | `eval_noncircular` certified in both cases, with warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK`. | Strict certifies through a deletion witness; strengthened refutes through NC-F. | agrees on the verdicts; the output does not name the witness |
| K2.6 | R2.10 | Refuted, NC-2b, clamping component k_tide, in both cases. | Certified, with the same warning, in both cases. | Strict certifies; strengthened refutes. | agrees |
| K2.7 | D-15 (code only) | Refuted; `NonVacuous` False with `nv_defect_kind` `relabelling_only`; `NonCircular` also False (NC-2b). | Refuted; `NonVacuous` False, `relabelling_only`; `NonCircular` True. | Refuted under non-vacuity with defect `relabelling_only`. | agrees (strengthened mode also fails non-circularity) |
| K2.8 | R2.5 | Refuted; `NonVacuous` False, `silent_exclusions`, missing edits break_law and set_x1; `NonCircular` also False (NC-2b). | The same, with `NonCircular` False by NC-3. | Refuted under non-vacuity in both modes. | agrees |
| K2.9 | W2.4 | Composite that also sets w: (w,u) and (w,v) listed downstream. Composite setting exactly the union of the two edits: nothing listed. | Nothing listed in either case. | The kernel reads the union of the sub-edits, so it should give W2.4's verdict, not the draft's words. | differs in strengthened mode on the case as stated; strict agrees |
| K2.10 | R2.8 | (w,u) listed downstream, with or without the second edit; no unknown list exists. | The same. | w reported downstream of u. | agrees |

## 3. Each run

### K2.1 (Report 04 run 1, D-01): the query range of the coarse witness and of the faithful coarse example

Case as built. Part A: `build_part_v_3comp_and_deriv11` returns the target (three components, u in {0,1,2}), the coarse model (three components, w in {a,b}), `t_coarse` (0 and 2 map to a, 1 to b), the identity transport `t_fine`, and the contracts `c_base = [(1,b0)]` and `c_del = [(1,b0), (del3,b0)]`. The five partition queries are from `build_b3_partition_queries`. `compute_qrange` was called on the coarse and on the identity transport with both contracts and both modes. Part B, built with public constructors: the faithful coarse example, one target component j over u in {0,1,2} with the full relation, one model component k over w in {a,b} with the full relation, the same map, contract `[(1,b0)]`. (F1) (`verify_f1_portfolio`) and (F2) (`check_f2_and_tau`) were run on it first. Part C (extra): the same example with the target's relation cut to u in {0,1}, so that 2 is not a solution; this shows whether factorization reads the in-scope solutions or the whole domain.

Departure from the hand-off. None for A and B. "Its deletion contract" was read as `c_del`; `c_base` was run too. The audit's variant (a deletion edit that deletes all three target and all three model components, with factorization restricted to in-scope solutions) was not built; no mode restricts factorization to in-scope solutions, so that variant could not be run (section 4).

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_1_qrange_faithful_coarse.py`, exit status 0.

Lines that carry the result (both modes printed the same; the first block is `strengthened_v1`):

```
coarse t_coarse,           c_base: kept 2 of 5: ['sep1_{{0,2},{1}}', 'trivial_{{0,1,2}}']
coarse t_coarse,           c_del: kept 1 of 5: ['trivial_{{0,1,2}}']
    sep1_{{0,2},{1}}           factorizes=True  passes_a=False status=refuted   cex=('answer_mismatch', 'del3')
fine   identity transport, c_del: kept 5 of 5
(F1) on the faithful coarse example: status: certified
(F2) and tau on the faithful coarse example: status: certified
identity transport, contract [(1,b0)]: kept 5 of 5
faithful coarse,    contract [(1,b0)]: kept 2 of 5: ['sep1_{{0,2},{1}}', 'trivial_{{0,1,2}}']
coarse map,         solutions {0,1}: kept 2 of 5: ['sep1_{{0,2},{1}}', 'trivial_{{0,1,2}}']
```

The three queries that separate 0 from 2 (discrete, sep0, sep2) are refuted with `factorization_collapse` on the coarse transport in every coarse run, including Part C, where 2 is not a solution. Under `c_del` the coarse transport also loses `sep1` at (A) with `answer_mismatch` at del3, although it factorizes. The two modes gave identical kept sets and verdicts in every run.

Which foreseen outcome occurred. The foreseen one: whole-domain factorization in both modes, and on the faithful example 2 of 5 against 5.

### K2.2 (Report 04 run 5, D-02): what happens to a missing relation entry in the account check

Case as built. `build_w3_01b_resp_table` returns the target D_binary_causal, the model E_resp_table (components kx and k_resp), the question and the candidate. The hand-off says "one relation entry of a replacing edit" without naming it, so five variants were run, each by rebuilding the organization through `model_validate` with the entry dropped:

- V0, unmodified (control).
- V1, model entry (k_resp, break_law, b0) removed (the main reading; break_law is a `rel_replace` edit).
- V2, model entry (kx, set_x1, b0) removed (a port-setting edit).
- V3, target entry (claw, break_law, b0) removed.
- V4, V1 with the entry replaced by an explicit `FullRel`.

`check_account` was called in both modes; the kernel's resolved relation for the removed entry (`get_effective_rel_spec`) was printed.

Departure from the hand-off. None; the choice of entry is mine and all choices that are cheap were run.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_2_missing_relation_entry.py`, exit status 0.

Lines that carry the result:

```
V0: status: certified (both modes)   details: F1 true, F2 true, A true, NonCircular true, NonVacuous true
V1: [strengthened_v1] resolved relation for ('k_resp', 'break_law') at b0: FullRel(kind='full_rel')
    status: refuted   details: A false, F1 false, F2 false, NonCircular true, NonVacuous true
    counterexample: f1_counterexample, edit_id break_law, direction backward, subset_U ['k_resp']
    (strict_baseline: the same lines)
V2: [both modes] validate_static_and_algebra RAISED PortSetCylinderError: PortSet edit 'set_x1' on component 'kx' at
    boundary 'b0' is NOT a pure cylinder over 'xe' (conjoins/restricts []; Z3=sat).
V3: resolved relation for ('claw', 'break_law') at b0: FullRel; status: refuted; F1 counterexample direction forward
V4: resolved relation FullRel; status: refuted; the same details and counterexample as V1
```

The status was `certified` or `refuted` in every run that reached a verdict. `unsettled` was never returned, `unsettled_reasons` was empty, and the `given` list held one generic entry. The explicit `FullRel` (V4) and the silent default (V1) gave identical results in both modes. For a port-setting edit (V2) the kernel stopped before any verdict, with an exception.

Which foreseen outcome occurred. The foreseen one for the `rel_replace` edits (V1, V3): the full relation was used for the missing entry and the verdict was never unsettled. The error for V2 is an outcome the hand-off did not mention.

### K2.3 (Report 04 run 6, D-11): the standard helper with an uncovered failure and with zero weights

Case as built. `evaluate_fs_standard(fid_pairs, std, contract_pairs)` has no mode parameter and is not called by `check_account`, so there is one run. The only switch is `std.require_full_coverage`, which was run both ways. Case 1: contract pairs c1, c2, out with weights 0.5, 0.3, 0.2; one contrast class K = {c1, c2}; epsilon 0.1; the pairs the model reproduces are c1 and c2, so `out` fails and lies in no class. Case 2: the same pairs and class with every weight 0. Case 3 (extra): every weight 0 and a class {out} only. Case 4 (extra): only `out` has weight 0, c1 and c2 keep 0.5 and 0.3.

Departure from the hand-off. `PairWeight` refuses a weight of 0 (field constraint greater than 0), so the zero-weight pairs for cases 2 to 4 were built with `PairWeight.model_construct`, which skips that validator. That is not the public constructor path; the plain constructor was run too, to show its refusal. The hand-off's "in both modes" does not apply, since the function has no mode.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_3_fs_standard_uncovered_zero.py`, exit status 0.

Lines that carry the result:

```
Case 1, require_full_coverage=False: passes_fs True; per_class_errors [K: class_weight 0.8, error_fraction 0.0, passes True];
    aggregate_error 0.2; uncovered_measure_fraction 0.2; uncovered_pairs [['out', 'b0']]
Case 1, require_full_coverage=True:  passes_fs False; the same errors and uncovered pair
Case 2: PairWeight(weight=0.0) via the public constructor: RAISED ValidationError
Case 2 (model_construct, all four combinations of require_full_coverage and fid): RAISED ZeroDivisionError: float division by zero
Case 3 (both values of require_full_coverage): RAISED ZeroDivisionError: float division by zero
Case 4, require_full_coverage=False: passes_fs True; aggregate_error 0.0; uncovered_measure_fraction 0.0; uncovered_pairs [['out', 'b0']]
Case 4, require_full_coverage=True:  passes_fs False; the same
```

So an uncovered failing pair is listed and does not stop a pass unless full coverage is required. With every weight zero the function did not return zero shares: it raised `ZeroDivisionError` in every run, because `GradedStandardFS` requires at least one contrast class and the class weight is the divisor. The zero-share result occurred only in case 4, where the total weight is positive and only the uncovered pair has weight 0.

Which foreseen outcome occurred. The first half as foreseen: a pass with the uncovered pair listed. The second half, zero shares with no refusal, was not what occurred for a contract of measure zero: a crash with an untyped exception, not zero shares. That outcome was not foreseen.

### K2.4: whether a timeout overrides an earlier refutation

Case as built. Two builders whose accounts are refuted by (F1) when uncapped: `build_w3_01a_obs_table` (W3-01a) and `build_w3_02a_rev_on_prod` (W3-02a). `check_account` was called with `KernelResourceCaps(per_call_timeout_ms=PC, per_loop_timeout_ms=PL)` and the other fields at their defaults, in both modes, 15 trials per setting. The timeouts are wall clock, so the stage that times out depends on machine speed. Settings that are too small time out at (F1) itself and record no refutation; the settings used were found by a sweep (not part of the script; the script repeats a coarse sweep when the environment variable `SWEEP=1` is set).

Departure from the hand-off. None. The hand-off does not name the case; W3-01a and W3-02a were chosen because the existing builders make them and (F1) refutes them.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_4_timeout_after_refutation.py`, exit status 0.

Lines that carry the result. Uncapped, both cases and both modes: `status: refuted`, `F1` false, counterexample of kind `f1_counterexample`, 1 to 2 ms. With caps (final run; tally of `(status, timed_out_stage, F1, A, Account): count`):

```
W3-01a [strengthened_v1] per_call=100, per_loop=5:  ('timeout','A',False,None,None): 15
W3-01a [strengthened_v1] per_call=30,  per_loop=8:  ('timeout','A',False,None,None): 14 ; ('timeout','F1',None,None,None): 1
W3-01a [strict_baseline] per_call=100, per_loop=5:  ('timeout','A',False,None,None): 14 ; ('timeout','F1',...): 1
W3-01a [strict_baseline] per_call=30,  per_loop=8:  ('timeout','A',False,None,None): 15
W3-02a [strengthened_v1] per_call=12,  per_loop=12: ('timeout','NonCircular',False,False,None): 14 ; ('timeout','F1',...): 1
W3-02a [strengthened_v1] per_call=100, per_loop=12: ('timeout','NonCircular',False,False,None): 13 ; ('timeout','F1',...): 2
W3-02a [strict_baseline] per_call=12,  per_loop=12: ('refuted',None,False,False,False): 9 ; ('timeout','F1',...): 6
W3-02a [strict_baseline] per_call=100, per_loop=12: ('timeout','F1',None,None,None): 15
```

One later-stage timeout envelope in full (W3-01a, `strengthened_v1`, per_loop 5 ms): `status: timeout`; details `F1` false, `F2` false, `A` null, `Account` null, `timed_out_stage` "A"; the `counterexample` is `{"kind": "timeout_diagnostic", "limit_ms": 5.0, "stage": "query_answer_equality", ...}`. The (F1) counterexample that an uncapped run returns is not in that envelope; the earlier refutation survives only as `F1: false` in the details. A first run of the same script gave other counts (for example W3-02a `strict_baseline` per_call 100, per_loop 12: 13 refuted and 2 timeouts at A, against 15 timeouts at F1 in the final run), so the counts above are one sample.

Which foreseen outcome occurred. The foreseen one: the overall status is `timeout` after an earlier (F1) refutation, in both modes, in most trials of the first six settings above. In the final run the two `strict_baseline` settings on W3-02a showed no later-stage timeout (9 of 15 refuted and 6 timeouts at (F1); 15 timeouts at (F1)). Which later stage times out (A or NonCircular) and whether the run times out at (F1) first varies from trial to trial.

### K2.5: 'p because p' in both modes

Case as built. `build_w3_03a_p_because_p` returns two cases: case 1, the plain account (target components cx and claw; one model component k_law; contract (1), (set_x1), (break_law), where set_x1 and break_law are `rel_replace` edits replacing k_law); case 2, 'p because p with law deletion' (target j_sys; model k_law; contract (1), (del_law), where del_law is a `comp_delete` edit). `eval_noncircular` and `check_account` were called on each in both modes.

Departure from the hand-off. None. Extra: because the output does not name the witness edit, the contract was varied through the public `QuestionIR` constructor (`model_copy` with `contract_pairs`) to the identity pair plus one other pair at a time.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_5_p_because_p.py`, exit status 0.

Lines that carry the result (the same for both cases except the queried factor):

```
eval_noncircular [strengthened_v1]: status refuted; details {"clamping_comps": ["k_law"], "failed_clause": "NC-2b", "noncircular": false}
    counterexample non_circularity_defect, factor_comps ["k_law"]: "Query factor ['ye'] (['k_law']) has no non-queried auxiliary/upstream ports."
eval_noncircular [strict_baseline]: status certified; details {"noncircular": true, "warnings": ["BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK"]}
check_account [strengthened_v1]: refuted; A true, F1 true, F2 true, NonCircular false, NonVacuous true
check_account [strict_baseline]:  certified; every conjunct true; the same warning
Extra, case 1, identity + (set_x1,b0) alone and identity + (break_law,b0) alone: strict_baseline certified; strengthened_v1 refuted (NC-2b)
Extra, case 2, identity + (del_law,b0): strict_baseline certified; strengthened_v1 refuted (NC-2b)
```

The strict mode's output does not name the edit that is its block witness. The extra runs show that in case 1 a single `rel_replace` edit of k_law (either set_x1 or break_law) is enough for strict mode to certify, and in case 2 the deletion del_law is.

Which foreseen outcome occurred. Strict mode certified and strengthened mode refuted, as foreseen. "Through a deletion witness" holds for case 2, where the only non-identity pair is a deletion; in case 1 the pairs that suffice are replacements of the component by a relation, not deletions.

### K2.6: the bell beside the tide in both modes

Case as built. `build_w3_03b_bell_beside_tide` returns two cases: case 1, the single question on y (target cx, claw, cbx, cbell; model k_tide, k_bx, k_bell; contract (1), (set_x1), (ring_bell)); case 2, the joint question on (q, bell) (target j_tide, j_rope, j_bell; model k_tide, k_rope, k_bell; contract (1), (pull_0); the edit del_tide is declared but not in the contract). `eval_noncircular` and `check_account` were called in both modes; the extra one-pair contract variation was run as in K2.5.

Departure from the hand-off. None.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_6_bell_beside_tide.py`, exit status 0.

Lines that carry the result (both cases):

```
eval_noncircular [strengthened_v1]: status refuted; {"clamping_comps": ["k_tide"], "failed_clause": "NC-2b", "noncircular": false}
eval_noncircular [strict_baseline]: status certified; warnings ["BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK"]
check_account [strengthened_v1]: refuted (A true, F1 true, F2 true, NonCircular false); [strict_baseline]: certified
Extra, case 1: identity + (set_x1,b0): strict certified; identity + (ring_bell,b0) alone: strict refuted, NC-3 ("No contract edit replaces a block of Gamma while altering the query answer.")
Extra, case 2: identity + (pull_0,b0): strict certified
```

Which foreseen outcome occurred. The foreseen one: strict certifies, strengthened refutes, in both cases. The extra runs show that the edit strict mode rests on is set_x1 (which replaces k_tide) in case 1 and pull_0 (which replaces k_rope) in case 2.

### K2.7: which condition the kernel says a relabelling-only contract fails

Case as built. `build_w3_04b_relabelling_and_ledger` returns six items; the first four were used: target D_relab_only (identity and the reporting edit `relab` on claw), model E_resp_table, the question with contract [(1,b0), (relab,b0)] and no scope exclusions, and the candidate. The ledger and ledger entry (the post-failure narrowing case) were not used. `check_account` and `eval_nonvacuous` were called in both modes, with `relabelling_edits` left empty and with `relabelling_edits=["relab"]`.

Departure from the hand-off. None; the two forms of `relabelling_edits` were both run because the hand-off does not say which.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_7_relabelling_only.py`, exit status 0.

Lines that carry the result (the same with and without the declaration):

```
check_account [strengthened_v1]: refuted; details A true, F1 true, F2 true, NonCircular false, NonVacuous false,
    nc_failed_clause "NC-2b", nv_defect_kind "relabelling_only"
    counterexample: non_circularity_defect NC-2b, "Non-queried ports ['xe'] in query-connected subnetwork ['k_resp', 'kx'] remain constant across all contract pairs in C."
check_account [strict_baseline]: refuted; NonCircular true, NonVacuous false, nv_defect_kind "relabelling_only"
    counterexample: non_vacuity_defect relabelling_only, "Contract C contains only identity or relabelling/reporting edits."
eval_nonvacuous alone, both modes: refuted, defect_kind relabelling_only
```

The defect is reported under non-vacuity in both modes. In `strengthened_v1` the account also fails non-circularity by a different clause (NC-2b, a non-queried port constant across the contract), and because `check_account` shows the first refuting stage's counterexample, the one it displays there is the non-circularity defect while `nv_defect_kind` carries `relabelling_only`.

Which foreseen outcome occurred. The foreseen one: refuted under non-vacuity with defect `relabelling_only`. That the strengthened mode also fails non-circularity on this case is an addition the hand-off did not state.

### K2.8: the silent narrowing witness in both modes

Case as built. `build_w3_04a_silent_narrowing`: the W3-01b target and model, a question whose contract is [(1,b0)] with no scope exclusions (the target also has set_x1 and break_law). `check_account` and `eval_nonvacuous` were called in both modes with the default `require_scope_exclusions=True` and, as a contrast, with `False`.

Departure from the hand-off. None.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_8_silent_narrowing.py`, exit status 0.

Lines that carry the result (`require_scope_exclusions=True`):

```
check_account [strengthened_v1]: refuted; F1 true, F2 true, A true, NonCircular false (NC-2b), NonVacuous false, nv_defect_kind "silent_exclusions"
check_account [strict_baseline]: refuted; F1 true, F2 true, A true, NonCircular false (NC-3), NonVacuous false, nv_defect_kind "silent_exclusions"
eval_nonvacuous alone, both modes: refuted; defect_kind silent_exclusions; missing_edits ["break_law", "set_x1"];
    "Admitted edit(s) ['break_law', 'set_x1'] excluded from C without stated ScopeExclusion."
```

With `require_scope_exclusions=False` both modes still refuted, `NonVacuous` false, but with `nv_defect_kind` `relabelling_only` (the contract holds only the identity pair). In `check_account` the counterexample shown is the non-circularity defect in both modes, not the non-vacuity defect.

Which foreseen outcome occurred. The foreseen one: refuted under non-vacuity in both modes. Non-circularity also fails in both modes, which the hand-off did not state.

### K2.9: roles under a composite edit

Case as built. Script claim K1a of `semantics/spec/05_revision/batch_2/scripts/b2_roles_composites_assigns.py`, rebuilt with the IR: Boolean ports u, v, w; components cu, cv (free) and cw (w = 0 only); edits a_u (u=1), a_m (v=0), s_w (w=0), and `k_comp`, an `EditCompositeTag` whose sub-tags set u=1, v=0 and w=1 and which replaces cu, cv and cw; the compose table sends a_u with a_m (both orders) to `k_comp`; contract {1, a_u, a_m, s_w, k_comp} at one boundary. This is Run A. Run B (extra): the same, with a composite that sets exactly u=1 and v=0 (the union of the two edits it is composed from). Run C (extra): K1c, a contract of every holding (a_u, a_u0, a_m, a_m1), s_w and the four union composites. `derive_roles` was called in both modes.

Departure from the hand-off. None for Run A. The hand-off's "kernel reads the union of the sub-edits" was not tested as a statement about the code; only the two composites above were run. The IR has no unknown role, so the draft's "unknown" cannot be returned (section 4).

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_9_roles_composite.py`, exit status 0.

Lines that carry the result (`DerivedRolesResult`, `downstream` field; the pair (w,u) means w downstream of u):

```
Run A [strengthened_v1]: 'downstream': [['w', 'u'], ['w', 'v']]  -> w downstream of u: True   (masking_mode interventional)
Run A [strict_baseline]: 'downstream': []                        -> w downstream of u: False  (masking_mode slice, warning OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK)
Run B [both modes]:      'downstream': []                        -> w downstream of u: False
Run C [both modes]:      'downstream': []                        -> w downstream of u: False
```

In every run `inputs` was ['u','v','w'] and `outputs`, `observations` and `downstream_clause1_only` were empty.

Which foreseen outcome occurred. Not the foreseen one in strengthened mode on the case as stated: with a composite whose own tag sets w, the kernel listed w downstream of u (the draft's verdict, settled), and it also listed w downstream of v. In strict mode, and in both modes when the composite sets exactly the union (Run B) or the contract holds union composites (Run C), w was not listed. The kernel returned no unknown for either, so a verdict of "unknown" and a verdict of "absent" cannot be told apart in its output.

### K2.10: roles when one component assigns two ports

Case as built. Organization J from claim A1 of the same script: Boolean ports u, x, w; component j with footprint (u, x) and relation u=0, x=0; component k with footprint (x, w) and relation w = x. Edits: j_u (port_set u=1, assigned_comp_id j), j_x (port_set x=1, assigned_comp_id j), k_w (port_set w=0, assigned_comp_id k). One boundary. Run A: contract {1, j_u, j_x, k_w} (the two port-setting edits naming j). Run B (extra, the script's A1 case): contract {1, j_u, k_w}. `derive_roles` in both modes.

Departure from the hand-off. None. The hand-off does not say which value the second edit sets or whether k_w is in the contract; x=1 and w=0 were chosen, as in the script.

Command: `.venv/bin/python semantics/spec/05_revision/batch_2/scripts/code_runs/run_K2_10_roles_two_ports_one_component.py`, exit status 0.

Lines that carry the result:

```
Run A [strengthened_v1]: inputs ['u','w','x']; downstream [['w','u'], ['w','x']]; outputs [['w','k']]   -> ('w','u') listed: True
Run A [strict_baseline]: the same lists                                                                 -> ('w','u') listed: True
Run B [both modes]:      inputs ['u','w','x']; downstream [['w','u']]; downstream_clause1_only [['x','u']]; outputs []  -> ('w','u') listed: True
```

Which foreseen outcome occurred. The foreseen one: w is reported downstream of u in both modes, with and without the second edit, and the result has no unknown list.

## 4. Where the code cannot speak

- Unsettled and unknown. No kernel path returns `unsettled`, and `DerivedRolesResult` has no field for an unknown role. So the kernel cannot show whether an account or a role would be unsettled or unknown under any option of R2.1, R2.8 or W2.4. Section 3 records only what was returned: certified or refuted verdicts (K2.2), and presence or absence in role lists (K2.9, K2.10).
- Factorization on the in-scope solutions. K2.1 Part C shows the kernel's factorization check ranges over the whole value space, and neither mode has a switch for in-scope solutions. The audit's variant of run 1 (a single deletion edit for all components, with factorization restricted to in-scope solutions) therefore could not be run.
- Zero total weight in `evaluate_fs_standard`. The function's own branch for a total weight of zero was not reached in any run: a standard needs at least one class with at least one pair, so a zero total weight makes a class weight zero, and that raises before the branch is reached (K2.3). Zero-weight pairs also cannot be built with the public `PairWeight` constructor.
- Which edit is the strict block witness. The verdict envelope of `eval_noncircular` does not name it; K2.5 and K2.6 found it only by re-running with one-pair contracts, which is a different question object.
- The option each mode follows in R2.1 and R2.9. Neither mode implements the later text, so the runs show which verdicts each mode returns on the cases; they do not show an option of the questions.

## 5. What was not run

- The other three runs of report 04 section 8 (D-03, D-08, D-07), which belong to other batches.
- The audit's own form of run 1, with one deletion edit removing all three target and all three model components (K2.1 uses the builder's `del3` contract and a faithful example without a deletion edit).
- A computation of the faithful coarse example with a deletion contract.
- The whole test suite. One test file, `tests/fable_harness/test_w2_grouping.py`, was run (4 passed).
- K2.4 was run at a handful of settings only; the later stage that times out varies with timing, and the counts in section 3 are one sample from a second run of the script.

## 6. State of the tree

The output of `git status --short src tests` after all runs:

```
(no output)
```

`src/` and `tests/` are unchanged. The scripts and this file are new files under `semantics/spec/05_revision/batch_2/`.
