---
title: "CFS revision, batch 1 (the base): what the kernel returns on the cases the questions turn on"
created: 2026-12-11
status: draft
method: "LLM-assisted. A coding agent ran the existing kernel, unchanged, in its two modes on the cases listed in the hand-off of the batch's analysis, with one script for each run, and recorded what each mode returned against what the analysis expected. Not run: the background cases that exist only as local functions inside test modules (K1.6), a (K) kinds check and any Part VI support, because the kernel has no code for the last two. Neither mode implements the later text, so a result shows what the code does today and nothing about what a repair requires. No file under src/ or tests/ was changed. The repository owner has not reviewed it."
analysis: "semantics/spec/05_revision/batch_1/01_analysis.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 1 (the base): what the kernel returns on the cases the questions turn on

Nothing here edits the baseline, the later text, the specs, the kernel or the tests, and nothing here is approved. The runs show what the code returns; this file does not say what a result means for the theory or which option the owner should choose.

## 1. What was run and how to run it again

Eleven runs of section 12 of `semantics/spec/05_revision/batch_1/01_analysis.md` (K1.1 to K1.11; K1.3 and K1.3b share one script). Each script is in `semantics/spec/05_revision/batch_1/scripts/code_runs/`, imports the harness and the existing witness builders, puts the repository root and `src/` on `sys.path` itself, builds its case, calls the named kernel function in both modes (`strengthened_v1` and `strict_baseline`) and prints the whole result (verdict status, the `details_json`, the counterexample, the roles lists). A shared helper, `cr_common.py` in the same folder, only sets the path and prints.

Every script runs from the repository root with:

```
.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/NAME.py
```

| Script | Run | Exit status | Time |
|---|---|---|---|
| `run_K1_1_two_port_background.py` | K1.1 | 0 | under 3 s |
| `run_K1_2_two_candidates_account.py` | K1.2 | 0 | under 3 s |
| `run_K1_3_collider_boundary.py` | K1.3, K1.3b | 0 | under 3 s |
| `run_K1_4_masking_proviso.py` | K1.4 | 0 | under 3 s |
| `run_K1_5_initial_states_placement.py` | K1.5 | 0 | about 2 s |
| `run_K1_6_chained_vs_full_join.py` | K1.6 | 0 | about 1 s |
| `run_K1_7_collider_and_xor.py` | K1.7 | 0 | under 3 s |
| `run_K1_8_independent_ports.py` | K1.8 | 0 | under 3 s |
| `run_K1_9_propagation_outputs.py` | K1.9 | 0 | under 3 s |
| `run_K1_10_assembly_background.py` | K1.10 | 0 | under 3 s |
| `run_K1_11_f2_projection.py` | K1.11 | 0 | under 3 s |

No run came near the ten-minute limit. An exit status of 0 means only that the script finished; the scripts assert nothing, so it does not mean a result was the expected one. The default solver timeouts of the kernel were used throughout (3000 ms for a role comparison or a single check, the kernel's default caps for the portfolio and Account); no run returned a timeout or an unsettled verdict.

To confirm how two builders behave I ran two existing test selections: `.venv/bin/python -m pytest tests/fable_harness/test_w4_kernel.py -q -p no:cacheprovider -k w4_08` (1 passed; it covers `build_bg_cex`) and `.venv/bin/python -m pytest tests/fable_harness/test_w1_deriv10.py -q -p no:cacheprovider -k "w4_06 or w1_04a"` (2 passed; the Collider Trap, the XOR witness and the W1-04a builder). The whole suite was not run.

In the role results, a pair `(w, u)` in `downstream` means that w is downstream of u. `downstream_clause1_only` holds pairs found by the first downstream bullet only. `outputs` holds pairs `(port, component)`. The `inputs` list is printed as the kernel returns it.

## 2. Results

"Single" is `check_f1_single_subset`; "portfolio" is `verify_f1_portfolio`; "Account" is `check_account`. Where I ran a variant because the case as stated could not be built or could not reach the question, the row gives the variant's result and section 3 gives the literal one.

| Run | Bears on | strengthened_v1 returned | strict_baseline returned | The analysis expected | Agreement |
|---|---|---|---|---|---|
| K1.1 | R1.4 | Single on {k} with subnetwork background kbg: pass. Portfolio: certified. Without the background declared: refuted, backward. Target-side nearest case (anchors j and a background-like jb): pass. | Single: refuted, backward (y witness w = 1). Portfolio: refuted. Without the background declared: refuted, backward. Target-side nearest case: pass. | Strengthened passes the singleton, strict refutes it; the target-side variant cannot be built, the nearest case passes. | agrees |
| K1.2 | R1.4, W1.7 | Account on the variant with an input component: both candidates certified. Literal case: both refuted (non-circularity, NC-2b). | Variant: candidate with background refuted (F1 false, backward on {k}); candidate without background certified. Literal case: both refuted (candidate with background on F1; candidate without on NC-3). | Both certified in strengthened mode; in strict mode the background candidate fails its singleton check; no kinds checker exists. | agrees on the variant; the literal case differs |
| K1.3 | R1.1, R1.2 | downstream: up on u only. | downstream: up on u and w on u (the artefact); `v` on `u` clause 1 only; warning OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK. | Both report up downstream of u; strict also reports the w artefact. | agrees |
| K1.3b | R1.1 | Raised BoundaryBaselineClosureError (missing (1, b1)). | Warning NON_CONTRACT_BASELINE_READ; downstream: up on u and w on u. | Strengthened raises the closure error; strict warns and reports up downstream of u. | agrees |
| K1.4 | D-08 | downstream: up on u, w on up. w is not downstream of u. | Same lists. w is not downstream of u. | Strengthened reports w not downstream of u (its proviso skips u'). | agrees |
| K1.5 | W1.8, R1.4 | As built: all 22 pairs pass for k1 and for k2. Initial states as subnetwork background: 0 of 22 pass for each (refuted, forward). Joined relations: k1 one row, k2 one row, the rows differ; bare relations equal. | As built: all 22 pairs pass for each. Initial states as subnetwork background: all 22 pass for each. | As built both singletons pass; with the initial states as subnetwork background the joined relations of the two components differ. | agrees on the stated parts; the check's verdict under the second placement was not stated |
| K1.6 | D-06, C7 | `build_bg_cex` is the only suite builder that returns background; chained equals full on all 3 subsets. In the nc_factor_models cases (94 cases, 63 with subnetwork background), the chained join is smaller than the full list for some subset in 21 cases; in none is a component of the difference empty at any contract-image pair or at any edit and boundary of the model organization. | The same function is used by both modes; no mode difference arises. | No builder has an emptied disconnected component, so no verdict should differ. | agrees |
| K1.7 | R1.2, D-03 | Collider Trap: no downstream pair. XOR: w on u and w on up; output (w, cw). | Collider Trap: up on u and w on u (and `v` on `u` clause 1 only). XOR: w on u, w on up, and also u on up and up on u; output (w, cw). | Collider: strict reports up and w downstream, strengthened neither. XOR: both report w downstream. Neither reports unknown. | agrees |
| K1.8 | W1.2 | Case A: no downstream pair, `inputs` empty. | Case A: no downstream pair, `inputs` empty. | Both modes report w not downstream of u. | agrees |
| K1.9 | R1.3 | downstream: y on w only; outputs: (y, k) only; observations empty (no reporting edit in the case). j's output (w, j) is not reported. | downstream: w on u, y on u, y on w (and `v` on `u` clause 1 only); outputs: (y, k) only; observations empty. (w, j) is not reported. | Neither mode can report unknown; record what each reports for j's output. | agrees |
| K1.10 | W1.6 | Account on the variant: certified with the assembly background listed; refuted (F2 false, backward) with it unlisted and with it deleted from E. | Same three results. | Certified with it; refuted without. | agrees |
| K1.11 | W1.10 | check_f2_and_tau: certified in all four variants (ze in no component; ze in a declared but unlisted component; ze covered; no ze). | Same. | Expected to project and so to pass; if not, to fail for want of a common space. | agrees |

## 3. Each run

### K1.1: the A-01 two-port case, both modes

Case as built (script `run_K1_1_two_port_background.py`). Target D has port `u` in {0,1} and component `j` with the relation {0}. Model E has port `w` in {0,1}, a component `k` with {0,1} and a component `kbg` with {0}. The anchor map sends k to j, the port map sends w to u, the contract is {(1, b0)}, the transport maps edit 1 to edit 1 and boundary b0 to b0. The objects are built with the public constructors in the shape of `build_bg_cex` (`tests/fable_harness/m2_witness_builders.py`, line 2204), which I did not call because its case has different relations.

Departures and readings. I read "two-port" as the two ports `u` and `w`, one on each side, each with two values. The contract holds the identity pair only, as in `build_bg_cex`. The "whole" of the portfolio call is {k}, since E has one active component, so the singleton and the portfolio check the same set; the portfolio call is still made and reported. The hand-off says the target-side variant cannot be built (D-05); I ran its nearest case: D has `j` ({0,1}) and `jb` ({0}), E has `k` ({0}), and the anchor map sends k to both j and jb, with no subnetwork background. As controls I ran the same objects with the background not declared, and the nearest case with only j anchored.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_1_two_port_background.py`; exit status 0.

Lines that carry the result:

```
Case 1 (hand-off): ... gamma=['k']; subnetwork_background=['kbg']
  [strengthened_v1 single] ok=True status='pass'
  [strengthened_v1 portfolio] status=certified   (stages_used: stage0_finite_rel_join)
  [strict_baseline single] ok=False status='backward'
  [strict_baseline single] counterexample=... "direction":"backward","y_witness":[{"port_id":"w","value":{"kind":"int","value":1}}]
  [strict_baseline portfolio] status=refuted
Case 1 control (no subnetwork background declared): both modes, single ok=False 'backward'; portfolio refuted.
Case 2 (anchors {j, jb}): both modes, single ok=True 'pass'; portfolio certified.
Case 2 control (only j anchored): both modes, single ok=False 'forward'; portfolio refuted.
```

Foreseen outcome that occurred: strengthened mode passes the singleton (it joins the background), strict mode refutes it; the nearest target-side case passes. Nothing unforeseen. The run used the identity edit only, so it says nothing about a signature at other edits.

### K1.2: A-02 case 2, two candidates through check_account

Case as built (script `run_K1_2_two_candidates_account.py`). Literal case, from `case_derivation2` of `semantics/audit/12_later_text_audit/scripts/scratch_audit_A/audit_a_cases.py`: target D has port `u` and component `j` with {0} at the identity and at `set0` (set u to 0). Candidate with background: port `w`, `k` with {0,1} at the identity and {0} at `set0`, subnetwork background `kbg` {0}. Candidate without: port `w`, `k2` with {0} at both edits. Same anchor {j}, same port map, contract {(1,b0), (set0,b0)}, question a production query on u.

Departure and why. The literal case returned refuted for both candidates in both modes, for a reason unconnected to background: the answer never moves under `set0` (it sets u to 0 where u is already 0), so non-circularity fails. To reach the question the analysis asks (does background matter to Account), I ran a variant in the same script with an input: D has `x` in {0,1} and `u` in {0,1,2}, an input component `jx` (full), a component `j` on (x, u) with u = x, an edit `set_x1`, and a production query on u (baseline answer {0,1}, a strict subset of the codomain). Candidate with background: `kx` (full), `k` on (xe, w) with all six rows, subnetwork background `kbg` with w = xe, active Gamma {kx, k}. Candidate without: `kx2` (full), `k2` on (xe, w) with w = xe, Gamma {kx2, k2}. The joined relation of k with kbg is the relation of j; k alone is not.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_2_two_candidates_account.py`; exit status 0.

Lines that carry the result:

```
LITERAL case, strengthened_v1: cand_bg status=refuted ... "F1": true, "F2": true, "NonCircular": false, "nc_failed_clause": "NC-2b"
                               cand_nb status=refuted ... "NonCircular": false, "nc_failed_clause": "NC-2b"
LITERAL case, strict_baseline: cand_bg status=refuted ... "F1": false (f1_counterexample, direction backward)
                               cand_nb status=refuted ... "F1": true, "nc_failed_clause": "NC-3"
INPUT VARIANT, strengthened_v1: cand_bg_i status=certified ("Account": true)
                                cand_nb_i status=certified ("Account": true)
INPUT VARIANT, strict_baseline: cand_bg_i status=refuted ("F1": false, "F2": true, "NonCircular": true);
                                counterexample f1_counterexample subset_U ["k"], edit "1", direction "backward"
                                cand_nb_i status=certified ("Account": true)
```

Foreseen outcome that occurred: on the variant, both candidates are certified in strengthened mode and, in strict mode, the background candidate fails the F1 check on the singleton {k} while the candidate without background is certified. The literal case's result (refuted for non-circularity) is one the hand-off did not foresee. As the hand-off says, no kinds checker exists, so the script cannot show whether k and k2 are "of one kind".

### K1.3 and K1.3b: the Collider Trap with a boundary fixing v

Case as built (script `run_K1_3_collider_boundary.py`). The organization returned by `build_collider_trap` (inputs u and v, up = u xor v, w = v; edits set u to 1, set up to 0, set w to 0 and the composite of the first two) is copied into a new `OrganizationIR` with a second boundary `b1`. At `b1` every relation entry of `b0` is repeated, except that the component `cv` has the relation v = 0 at the identity edit. Contract for K1.3: the builder's five `b0` pairs plus (1, b1) and (set_u_1, b1). Contract for K1.3b: the same without (1, b1). The default masking switch was used (interventional masking in strengthened mode, observational slice in strict mode).

Departures and readings. The hand-off names only (1, b1) and (set u to 1, b1) as the added pairs, and I used exactly those. As a second reading I also ran a contract in which every `b0` pair is repeated at `b1` (K1.3c). As an extra, not asked, I called `derive_roles` in strict mode with `masking_mode_override` set to "interventional" and to "none" (a public argument; nothing was patched), to see whether strict mode's default slice path is what reports w.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_3_collider_boundary.py`; exit status 0.

Lines that carry the result:

```
K1.3  strengthened_v1: masking_mode=interventional  downstream=[('up', 'u')]  warnings=[]
K1.3  strict_baseline: masking_mode=slice  downstream=[('up', 'u'), ('w', 'u')]  downstream_clause1_only=[('v', 'u')]
                       warnings=['OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK']
K1.3b strengthened_v1: RAISED BoundaryBaselineClosureError: ... contract is missing baseline pair(s) [('1', 'b1')]
K1.3b strict_baseline: masking_mode=slice  downstream=[('up', 'u'), ('w', 'u')]
                       warnings=['NON_CONTRACT_BASELINE_READ', 'OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK']
K1.3c (all b0 pairs repeated at b1): both modes return the same lists as K1.3.
EXTRA strict_baseline, masking_mode_override="interventional": downstream=[('up', 'u')] (K1.3 and K1.3b); override "none": downstream=[('up', 'u')]
```

Foreseen outcomes that occurred: for K1.3, both modes report up downstream of u and strict mode also reports w (the artefact); for K1.3b, strengthened mode raises the boundary-baseline closure error and strict mode warns and reports up downstream of u. Two readings of the strict result are on the record: with the override to interventional masking, strict mode reports up only, so the w pair in the default strict run comes from the slice path. Nothing unforeseen.

### K1.4: the masking proviso (Report 04 run 3, D-08)

Case as built (script `run_K1_4_masking_proviso.py`). Boolean ports `u`, `up`, `w`. Components `cu` on u (full), `cup` on (u, up) with up equal to u, `cw` on (u, up, w) with w equal to u xor up. Edits: `set_u_1` (replaces cu; u = 1), `set_up_0` (replaces cup; up = 0), their composite `set_u1_up0`, and `set_w_0` (replaces cw; w = 0), with the compose-table entries for the composite. Contract: the identity and the four edits at b0.

Departure. None beyond encoding choices: the hand-off does not give the footprints, and a copy of u needs u in its footprint, so `cup` has footprint (u, up). Extra runs with the masking switch off are in the script.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_4_masking_proviso.py`; exit status 0.

Lines that carry the result:

```
strengthened_v1: masking_mode=interventional  downstream=[('up', 'u'), ('w', 'up')]  outputs=[('up', 'cup')]  warnings=[]
strict_baseline: masking_mode=slice           downstream=[('up', 'u'), ('w', 'up')]  outputs=[('up', 'cup')]
                 warnings=['OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK']
masking switch off, both modes: downstream=[('up', 'u'), ('w', 'up')]
```

Foreseen outcome that occurred: strengthened mode reports w not downstream of u. Strict mode returns the same lists. The hand-off did not state strict mode's result; it too reports w not downstream of u.

### K1.5: the initial states as assembly or subnetwork background (Report 04 run 4, D-07)

Case as built (script `run_K1_5_initial_states_placement.py`). The W1-04a builder, `build_derivation10_S1_variant("2comp_bg")` in `tests/fable_harness/m2_witness_builders.py`, with its extended contract `q_ext` (22 pairs) and Gamma {k1, k2}. The persistence components are k1 and k2. Placement A (as built): the four initial-state components `s_init_pos_1`, `s_init_vel_1`, `s_init_pos_2`, `s_init_vel_2` are in the assembly-background list; `check_f1_single_subset` takes only a subnetwork-background list, so none is passed. Placement B: those four components are passed as `subnetwork_background`. The occlusion mask and the sensor components stay out. Placement B' (the second reading, cheap to run): each persistence component gets only its own two initial states. `check_f1_single_subset` was called for each of k1 and k2 at each of the 22 pairs, in both modes, with the transport's edit and boundary images.

No (K) checker exists, so the script also computes, through `CompiledOrg.sol_formula` and z3 enumeration at the identity edit, the solution set of each persistence component alone and joined with its own initial states, projected on its footprint.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_5_initial_states_placement.py`; exit status 0.

Lines that carry the result:

```
Placement A:  strengthened_v1 k1: 22/22 pairs pass; k2: 22/22 pass.   strict_baseline k1: 22/22; k2: 22/22
Placement B:  strengthened_v1 k1: 0/22 pairs pass; non-passing=[('1','forward'), ('displace(1,0)','forward'), ...] (count 22); k2: 0/22
              strict_baseline k1: 22/22 pairs pass; k2: 22/22
Placement B': strengthened_v1 k1 (sub_bg s_init_pos_1, s_init_vel_1): 0/22, forward; k2 (s_init_pos_2, s_init_vel_2): 0/22
              strict_baseline k1: 22/22; k2: 22/22
k1: alone 14 rows; joined with own initial states 1 rows   (row 1,2,3,1,1)
k2: alone 14 rows; joined with own initial states 1 rows   (row 5,5,5,0,0)
joined relations of k1 and k2 (footprint order, same port values) equal: False
bare relations of k1 and k2 (footprint order) equal: True
```

Foreseen outcomes that occurred: as built both singletons pass (in both modes), and with the initial states joined the relations of the two components differ (one row each, different rows; the bare relations are equal). The hand-off did not say what the singleton check returns when the initial states are passed as subnetwork background. It returned a forward refutation in strengthened mode at every pair and a pass in strict mode; the existing test comment at `tests/fable_harness/test_track1_m2_f1.py` line 1415 ("BUG-05: |Gamma| == 1 with sub_bg under strict_baseline -> certified") records that strict mode exempts a singleton from subnetwork background, which matches the strict result. The target side of each check has no initial-state background (D-05), which is the setting in which the strengthened refutation arises; I did not build a target-side variant.

### K1.6: chained against full subnetwork-background join on every suite builder

Case as built (script `run_K1_6_chained_vs_full_join.py`). The script calls every public `build_*` function of `tests/fable_harness/witness_builders.py` and `tests/fable_harness/m2_witness_builders.py` that needs no arguments (35 were called), collects every `CandidateAccountIR` they return and every tuple of the shape of `build_bg_cex`, and then scans the cases of `tests/fable_harness/nc_factor_models.py` (`all_fixed_cases`, `background_cases`, `orphan_port_cases` and `random_bg_case(0..59)`, the seeds the suite uses; 94 cases). For each case with a non-empty subnetwork-background list, it takes every non-empty subset of Gamma (all subsets up to eight components) and compares `kernel.f1_portfolio._intersecting_subnetwork_bg` with the full list. Where they differ, it asks through `CompiledOrg.sol_formula` and z3 whether the image of any contract pair (the transport's edit and boundary images) empties a component of the difference, and, as a wider reading, whether any edit at any boundary of the model organization does. It also compares the f1_portfolio function with the copy `finite_eval._intersecting_sub_bg` as sets.

Departures. Three builders need an argument (`build_finite_coupled_pass`, `build_finite_decoupled_pass`, `build_lra_coupled_pass`); they return no background list and were not called. Background cases that exist only as local functions inside test modules (for example in `tests/fable_harness/test_track1_m2_f1.py`, including its disconnected-background case) cannot be imported and were not scanned.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_6_chained_vs_full_join.py`; exit status 0.

Lines that carry the result:

```
- m2_witness_builders.build_bg_cex[tuple]: gamma=['k1', 'k2'] sub_bg=['k_bg']; subsets tested=3; subsets where chained != full: 0
builders called: 35; not called: [... build_finite_coupled_pass, build_finite_decoupled_pass, build_lra_coupled_pass (needs arguments)]
nc_factor_models: cases scanned=94; with subnetwork background=63; with some subset where chained != full=21;
   (difference component, emptied at a contract-image pair) count=0
f1_portfolio._intersecting_subnetwork_bg against finite_eval._intersecting_sub_bg: calls=94, disagreements=0
```

In the 21 nc_factor_models cases where the chained join is smaller for some subset (all random background cases), the difference component is one that shares no port with the subset, and each printed line reads "emptied at contract-image pairs []; at any pair of the model org []". Of the suite builders, only `build_bg_cex` returns a subnetwork-background list among those called.

Foreseen outcome that occurred: no builder has a disconnected component that an admitted edit empties, so no verdict differs. Nothing unforeseen.

### K1.7: the unmodified Collider Trap and the XOR witness

Case as built (script `run_K1_7_collider_and_xor.py`). `build_collider_trap()` and `build_xor_masker()` of `tests/fable_harness/witness_builders.py` with the contracts they return (identity, set u to 1, set up to 0, set w to 0, the composite), through `derive_roles` in both modes with the default masking switch, and with the switch off (as W4-06 does).

Departure. None.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_7_collider_and_xor.py`; exit status 0.

Lines that carry the result:

```
Collider Trap, strengthened_v1 (interventional): downstream=[]  outputs=[]  warnings=[]
Collider Trap, strict_baseline (slice): downstream=[('up', 'u'), ('w', 'u')]  downstream_clause1_only=[('v', 'u')]
                                        warnings=['OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK']
XOR witness, strengthened_v1: downstream=[('w', 'u'), ('w', 'up')]  outputs=[('w', 'cw')]  warnings=[]
XOR witness, strict_baseline: downstream=[('u', 'up'), ('up', 'u'), ('w', 'u'), ('w', 'up')]  outputs=[('w', 'cw')]
masking off, both modes, both organizations: downstream=[]
```

Foreseen outcomes that occurred: on the Collider Trap strict mode reports up and w downstream of u and strengthened mode neither; on the XOR witness both modes report w downstream of u (strict mode also reports the pairs between u and up). Neither mode reports an unknown role, since the result type has no field for one.

### K1.8: the A-09 second-half case

Case as built (script `run_K1_8_independent_ports.py`). Boolean ports `u` and `w`, independent; components `cu` on u (full) and `cw` on w (full). One edit that sets both, `set_u1_w0` (replaces cu and cw; u = 1, w = 0). Case A, as the hand-off states it: contract {(1, b0), (set_u1_w0, b0)}, so no edit sets u alone. Case B, a control: the single edits `set_u_1` and `set_w_0` and their compose-table entries are also in the contract.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_8_independent_ports.py`; exit status 0.

Lines that carry the result:

```
Case A, both modes, default and masking off: inputs=[]  downstream=[]  downstream_clause1_only=[]  outputs=[]
Case B, both modes, default and masking off: inputs=['u', 'w']  downstream=[]  downstream_clause1_only=[]  outputs=[]
```

Foreseen outcome that occurred: both modes report w not downstream of u; with the joint edit alone they also report no input. Nothing unforeseen.

### K1.9: outputs and observations in the propagation case

Case as built (script `run_K1_9_propagation_outputs.py`). Boolean ports u, v, w, y. Components `cu` on u (full), `cv` on v (full), `j` on (u, v, y, w) with w equal to u xor v and y free, `k` on (w, y) with y equal to w. Edits `set_u_1` (replaces cu), `set_w_0` (replaces j), `set_y_0` (replaces k). Contract: the identity and the three edits at b0. The footprint of j includes y, as in the analysis's own script `scripts/b1_roles_cases.py`, because the hand-off's wording ("w the exclusive-or of u and v in one component") leaves the footprint open and that script is the case the analysis describes (w on y false).

Departure and a variant. This case holds no reporting edit, so its observations list is empty by construction. Variant V2 adds a reporting edit `blind_y` (reported port y, source port w, reporting component k, relation y = 0) to the organization and the contract, to see what the observations list returns when a reporting edit exists. Runs with the masking switch off are in the script.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_9_propagation_outputs.py`; exit status 0.

Lines that carry the result:

```
V1 strengthened_v1: downstream=[('y', 'w')]  outputs=[('y', 'k')]  observations=[]
V1 strict_baseline: downstream=[('w', 'u'), ('y', 'u'), ('y', 'w')]  downstream_clause1_only=[('v', 'u')]  outputs=[('y', 'k')]  observations=[]
V1 masking off, both modes: downstream=[('y', 'w')]  outputs=[('y', 'k')]
V2 strengthened_v1: downstream=[('y', 'w')]  outputs=[('y', 'k')]  observations=[('y', 'w')]
V2 strict_baseline: observations=[('y', 'u'), ('y', 'w')]  (other lists as V1)
```

In no run does `outputs` hold `(w, j)`: the pair (w, v) is not downstream in either mode (no edit sets v), and (w, y) is not downstream in either mode. Strict mode's default slice path does report (w, u) downstream; strengthened mode does not.

Foreseen outcome that occurred: neither mode can report unknown, and both report j's output w as absent. V2's observations were not described in the hand-off.

### K1.10: A-07's case 3 through check_account

Case as built (script `run_K1_10_assembly_background.py`). The kernel has no Part VI support function, so this is the nearest run. The audit's case 3 (`case_part6`, `semantics/audit/12_later_text_audit/scripts/scratch_audit_A/audit_a_cases.py`) has an active component k allowing {0,1}, an assembly background component a allowing {0}, an anchored target component j allowing {0,1} and an unanchored target input i allowing {0}. As in K1.2, that case has no edit that moves the answer, so I added an input to let Account be certified: target D with `x` in {0,1} and `u` in {0,1,2}, `jx` (x full), `j` on (x, u) (all six rows, anchored), `i` on (x, u) with u = x (unanchored); model E with `xe` and `w`, `kx` (full), `k` on (xe, w) (all six rows, active), `a` on (xe, w) with w = xe (assembly background); edit `set_x1`; contract {(1, b0), (set_x1, b0)}; a production query on u. Three runs: (1) `a` listed in the assembly list; (2) `a` declared in E but not listed in any group of the candidate; (3) `a` deleted from E.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_10_assembly_background.py`; exit status 0.

Lines that carry the result:

```
(1) a listed:   both modes status=certified  ("A": true, "F1": true, "F2": true, "NonCircular": true, "Account": true)
(2) a unlisted: both modes status=refuted    ("F1": true, "F2": false, "A": false, "NonCircular": false)
                counterexample f2_tau_counterexample defect_kind "f2_backward", edit "1", witness w=0, xe=1
(3) a deleted:  both modes status=refuted    (same details and counterexample as (2))
```

Foreseen outcome that occurred: certified with the assembly background, refuted without it (F2 fails backward). The non-circularity and (A) flags are also false in runs (2) and (3); the failing nc clause is NC-2b in strengthened mode and NC-3 in strict mode. Nothing unforeseen.

### K1.11: N1-01's projection in the global fidelity check

Case as built (script `run_K1_11_f2_projection.py`). Target D: ports u and z in {0,1}; components `j` on u and `jz` on z (both full). Model E: ports `w` and `ze` in {0,1}; component `k` on w (full, active, anchored to j). The port map sends w to u and ze to z. The model port `ze` is in no active, subnetwork-background or assembly-background component. `check_f2_and_tau` is called with active Gamma {k}, contract {(1, b0)}, in both modes. Variants: V1, E has no component on ze; V2, E has a component `kz` on ze that is declared but listed in no group; V3, a control in which `kz` is listed as assembly background; V4, a control with no z and no ze; V5, as V1 but D's `jz` allows only z = 0, so that a comparison on (w, ze) against w alone could not hold without a projection.

Departure. The case does not say how `ze` is reached by the transport other than "by the port map"; I gave the port map an entry for ze in V1, V2, V3 and V5.

Command: `.venv/bin/python semantics/spec/05_revision/batch_1/scripts/code_runs/run_K1_11_f2_projection.py`; exit status 0.

Lines that carry the result:

```
V1, V2, V3, V4, V5, both modes: status=certified  details={"f2_passed": true, "pairs_checked": 1, "tau_ok": true}  counterexample=None
```

Foreseen outcome that occurred: the kernel passes. The run does not show how the kernel arrives at the pass (a projection onto the model's ports, or no comparison on ze); V5 shows only that it does not fail when the target's solutions restricted to the ze side are a proper subset.

## 4. Where the code cannot speak

- **Unknown role.** `DerivedRolesResult` has no field for an unknown role, so K1.3, K1.7 and K1.9 cannot show any role as unknown; an untested dependence is returned as absent. K1.9 cannot test either reading of R1.3 for that reason.
- **Kinds.** No (K) checker and no five-clause relation exist. K1.2 cannot show whether the two candidates' components are of one kind, and K1.5 can show only the relations that a kind check would compare, not a kind verdict.
- **Part VI.** The kernel computes no supports, so K1.10 is the nearest run (Account with and without the assembly background) and says nothing about which restriction a support uses.
- **A target's own background.** `OrganizationIR` has no background partition (D-05), so the target-side variant of K1.1 and any target-side placement in K1.5 could not be built as background; K1.1's nearest case anchors a background-like target component instead.
- **The later text.** Neither mode implements the later text. Every result is what the code does today.
- **Which resolution of an unknown comparison a mode takes** (K1.3b): the closure error and the warning are the two behaviours the code has; the code has no third reading, such as reporting the comparison as not supplied.
- **How check_f2_and_tau treats an unconnected model port** (K1.11): the verdict is returned without a report of the comparison it made.

## 5. What was not run

- Background cases that exist only as local functions inside test modules, such as those in `tests/fable_harness/test_track1_m2_f1.py`, were not scanned in K1.6; they cannot be imported as functions. The three builders needing an argument were not called (they return no background list).
- K1.1 used the identity edit only; no edit at which the signatures differ was added.
- K1.2 and K1.10 literal cases did not reach the question (non-circularity failed first), so variants with an input were run instead; the literal results are reported.
- No (K) kinds check, no Part VI support, and no run with an unknown role was possible (section 4).
- The whole test suite was not run, by instruction.
- `strict_baseline` with `masking_mode_override` was run only in K1.3 and K1.3b; the override was not used in the other role runs except as the masking-off switch.

## 6. State of the tree

Output of `git status --short src tests`, run at the end:

```
(nothing printed)
```

The only untracked path in the repository status is the batch folder `semantics/spec/05_revision/batch_1/` (this file and the scripts, which sit beside the analysis and its earlier scripts). No file under `src/` or `tests/` was edited, and no kernel code path was replaced or patched.
