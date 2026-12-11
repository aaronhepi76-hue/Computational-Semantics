---
title: "CFS revision, batch 3 (transports): what the kernel returns on the cases the questions turn on"
created: 2026-12-11
status: draft
method: "LLM-assisted. A coding agent ran the existing kernel, unchanged, in its two modes on the cases listed in the hand-off of the batch's analysis, with one script for each run, and recorded what each mode returned against what the analysis expected. Five of the six runs call no kernel mode, because the hand-off names only analysis scripts for them and no kernel function covers their cases; nothing the hand-off lists was left unrun. Neither mode implements the later text, so a result shows what the code does today and nothing about what a repair requires. No file under src/ or tests/ was changed. The repository owner has not reviewed it."
analysis: "semantics/spec/05_revision/batch_3/01_analysis.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 3 (transports): what the kernel returns on the cases the questions turn on

Nothing in this file edits the later text, the baseline, a spec, the kernel or the tests, and nothing in it is approved. It reports what was returned. It does not say what a result means for the theory or which option the owner should choose.

## 1. What was run and how to run it again

The hand-off (section 12 of `semantics/spec/05_revision/batch_3/01_analysis.md`) lists six runs: four analysis scripts (one of them twice, plain and with `--full`) and one kernel-side case, K3.1. The hand-off itself says that no kernel code covers composition, the kinds of transport, (R), the map class or populations. So only K3.1 calls code under `src/`. The other five runs execute the research agent's own finite scripts, unchanged, from a wrapper in `semantics/spec/05_revision/batch_3/scripts/code_runs/`.

The hand-off gives K3.1 its number. The five other runs have no number in the hand-off; this file numbers them K3.2 to K3.6 in the hand-off's order. These numbers are this file's own.

Each wrapper puts the repository root on `sys.path`, and runs from the repository root with the command shown. Each wrapper for an analysis script also lists the public names in `fable_harness.kernel` and `fable_harness.ir` that mention composition, transport, occlusion, relabelling, population or map class. The list has 19 entries, all classes (types), none a function. These are `TransportIR`, `ComposeTransportsInput`, `ComposeEntry`, `EditCompositeTag` and `RelabellingInvarianceError`, imported or re-exported under several module paths. No kernel function with such a name exists. This agrees with the audit's report that `compose_transports` has a schema and no handler (`semantics/audit/12_later_text_audit/04_code_and_specs.md`, and `semantics/audit/09_revision_stocktake/02_code.md`, CD-3).

| Run | Script | Command (from the repository root) | Exit | Time |
|---|---|---|---|---|
| K3.1 | `run_K3_1_t2_zero_lipschitz.py` | `.venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_1_t2_zero_lipschitz.py` | 0 | under 1 s |
| K3.2 | `run_K3_2_composition_readings.py` | same, with this file name | 0 | 53 s |
| K3.3 | `run_K3_3_composition_readings_full.py` | same, with this file name | 0 | 119 s |
| K3.4 | `run_K3_4_occlusion_runs.py` | same, with this file name | 0 | under 5 s |
| K3.5 | `run_K3_5_population_bounds.py` | same, with this file name | 0 | under 15 s |
| K3.6 | `run_K3_6_relabel_class.py` | same, with this file name | 0 | under 5 s |

No run reached the ten-minute limit. No setting was changed from the script's default, except that K3.3 passes the script's own `--full` flag. No test was run. I installed nothing.

State of the analysis scripts at the time of the runs: `semantics/spec/05_revision/batch_3/scripts/b3_composition_readings.py` carries an uncommitted change that was present before these runs began (four lines, a relabelling of "R3.1" to "R3.2" in comments and claim labels). The output quoted below shows the "R3.2" labels. I did not touch the file.

## 2. Results

"Not called" means that the run calls neither kernel mode: its code is the analysis script, which encodes its finite cases itself.

| Run | Bears on | strengthened_v1 returned | strict_baseline returned | The analysis expected | Agreement |
|---|---|---|---|---|---|
| K3.1 (`TrajectoryBoundT2`, Lambda 0, defect 1, e0 0, n 1) | W3.6 first part; B-13 | `compute_bound()` = 1.0 (the method has no mode argument, and no kernel function reads the record, so both modes receive the same value) | same: 1.0 | 1.0 (convention 0^0 = 1 at every zero exponent in the sum); 0.0 would have meant the IR places the convention as the text's words do | agrees; the foreseen outcome of 1.0 occurred |
| K3.2 (`b3_composition_readings.py`, plain) | B-02, B-03, B-04, D-14, R3.2, W3.1 to W3.3, carried items 1 to 3 | not called | not called | 12 claims hold, exit 0; identity fails under reading R3 and holds under R1; no counterexample to Derivation 11 on 3,059 first transports | agrees (script re-run: 12 of 12 HOLDS, exit 0) |
| K3.3 (same, `--full`) | same | not called | not called | same 12 claims hold on 6,546 first transports; no counterexample | agrees (12 of 12 HOLDS, exit 0) |
| K3.4 (`b3_occlusion_runs.py`) | Derivation 10, carried item 4, W3.7, R3.7 | not called | not called | 7 claims hold, exit 0 | agrees (7 of 7 HOLDS, exit 0) |
| K3.5 (`b3_population_bounds.py`) | B-05, W3.4; B-13, W3.6 | not called | not called | 7 claims hold, exit 0 | agrees (7 of 7 HOLDS, exit 0) |
| K3.6 (`b3_relabel_class.py`) | B-10, W3.5 | not called | not called | 5 claims hold, exit 0 | agrees (5 of 5 HOLDS, exit 0) |

For K3.2 to K3.6 the agreement is between the re-run of the script and the analysis's record of what the script prints. It is not a result about either kernel mode. The kernel cannot speak on these cases (section 4).

## 3. Each run

### K3.1: the IR's (T2) bound at Lipschitz constant 0

Case as built. `TrajectoryBoundT2(metric_name="d", lipschitz_lambda=0.0, step_defect_eps=1.0, initial_error_e0=0.0, steps_n=1, reactive_step_index=None)`, built with the public constructor of `fable_harness.ir`, then `compute_bound()`. This is exactly the hand-off's case.

Departure from the hand-off. None for the case. The script also prints nearby cases, to show where the convention enters: constant 0 and defect 1 with initial error 0 or 1 and steps 0 to 3, and the same case with `reactive_step_index=1`. It also lists the files under `src/` that mention the record. `compute_bound` takes no mode, and `TrajectoryBoundT2` is mentioned only in `src/fable_harness/ir/verdicts.py`, `ir/__init__.py` and `ir/mcp_schemas.py`, so neither kernel mode reads it. Both modes would receive the same return value, and I report it once.

Command: `.venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_1_t2_zero_lipschitz.py`. Exit status 0.

Lines that carry the result:

```
K3.1 case: {'metric_name': 'd', 'lipschitz_lambda': 0.0, 'step_defect_eps': 1.0, 'initial_error_e0': 0.0, 'steps_n': 1, 'reactive_step_index': None}
K3.1 compute_bound() = 1.0
fields of the record: ['metric_name', 'lipschitz_lambda', 'step_defect_eps', 'initial_error_e0', 'steps_n', 'reactive_step_index']
  e0=0.0 n=0 -> 0.0
  e0=0.0 n=1 -> 1.0
  e0=0.0 n=2 -> 1.0
  e0=0.0 n=3 -> 1.0
  e0=1.0 n=0 -> 1.0
  e0=1.0 n=1 -> 1.0
  ...
same case with reactive_step_index=1 -> 1.0
```

Which foreseen outcome occurred: the first, 1.0. The record's fields are one Lipschitz constant, one step defect, one initial error, a step count and an optional reactive step index, which is what the analysis says in section 13. The source of `compute_bound` (`src/fable_harness/ir/verdicts.py`, read, not changed) sets the exponent-0 term of the sum to 1.0 explicitly (`1.0 if k == 0 else lam ** k`).

### K3.2: composition readings, plain run

Case as built. The analysis script `semantics/spec/05_revision/batch_3/scripts/b3_composition_readings.py`, run unchanged with no argument, through the wrapper. Its encoding: binary ports, a single unedited contract pair, port-by-port maps, anchors whose exposed ports are all their ports, and three readings of the restriction of the assembled source (R1 keep, R2 plain, R3 assembled). Its finite case is the one the analysis states: D has port u and active components j1 (u free) and j2 (u = 0); E has port w, active k (w free) and assembly background g (w = 0); t anchors k to {j1} and computes w as u.

Departure from the hand-off. None. No kernel mode is called, because the kernel has no composition function. The wrapper's name list shows only types.

Command: `.venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_2_composition_readings.py`. Exit status 0 (wrapper and script). Time 53 s.

Lines that carry the result (all 12 lines begin with HOLDS):

```
HOLDS finite case: t (k anchored to j1, w = u) is faithful from D to E
HOLDS an anchor in background is excluded by the active-anchor rule (W3.1), and lambda(g) is undefined
HOLDS R3.2 option A (reading R3): the identity at E is not faithful as a second transport and condition 3 fails for (t, identity)
HOLDS R3.2 option B (reading R1): the identity at E is faithful and condition 3 holds for (t, identity)
HOLDS reading R1: identity after t is faithful and has t's anchors and maps
HOLDS reading R3: the identity exists at an object whose assembly background makes no difference to its active ports
HOLDS search (reduced family): 3059 faithful first transports enumerated
HOLDS reading R1: no counterexample to Derivation 11 (116590 pairs meet all conditions, 116590 faithful second transports)
HOLDS reading R2: no counterexample to Derivation 11 (66906 pairs meet all conditions, 105438 faithful second transports)
HOLDS reading R3: no counterexample to Derivation 11 (113664 pairs meet all conditions, 117432 faithful second transports)
HOLDS reading R1: condition 3 holds for every faithful second transport, so faithful transports always compose
HOLDS reading R3: some faithful second transports fail condition 3 and their composite is not faithful (1684 cases)
```

Which outcome occurred: the one the analysis records (every claim holds, exit 0). The hand-off names no alternative outcome for this run. The counts match the analysis's "3,059 faithful first transports and about 340,000 pairs" (116,590 + 105,438 + 117,432 = 339,460 faithful second transports over the three readings).

### K3.3: composition readings, `--full`

Case as built. The same script with the argument `--full`, through the wrapper (the wrapper passes `--full` on). Same encoding, wider family of first organizations.

Departure from the hand-off. None.

Command: `.venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_3_composition_readings_full.py`. Exit status 0. Time 119 s (the analysis records 1 minute 43 seconds for the script alone; the wrapper's kernel-name probe and process start add the difference, and I did not time them apart).

Lines that carry the result (the first six claim lines are identical to K3.2; the others differ in counts):

```
HOLDS search (full family): 6546 faithful first transports enumerated
HOLDS reading R1: no counterexample to Derivation 11 (246220 pairs meet all conditions, 246220 faithful second transports)
HOLDS reading R2: no counterexample to Derivation 11 (141948 pairs meet all conditions, 222732 faithful second transports)
HOLDS reading R3: no counterexample to Derivation 11 (234864 pairs meet all conditions, 245888 faithful second transports)
HOLDS reading R1: condition 3 holds for every faithful second transport, so faithful transports always compose
HOLDS reading R3: some faithful second transports fail condition 3 and their composite is not faithful (5000 cases)
```

Which outcome occurred: the one the analysis records. The faithful second transports sum to 714,840 over the three readings, which matches "about 715,000". The "5000 cases" figure under R3 is a count the script prints at that value; I did not check whether it is a cap on the script's collection of cases or the full count, and the script's source was not read for that.

### K3.4: occlusion steps and readout translation

Case as built. `semantics/spec/05_revision/batch_3/scripts/b3_occlusion_runs.py`, unchanged, through the wrapper. A bounded line of cells 0 to 5, three steps, first thing at cell 1 with velocity 1, second thing resting at cell 5. The script's claims cover the two runs stated at draft line 841 and the readout of S_1.

Departure from the hand-off. None. No kernel mode is called.

Command: `.venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_4_occlusion_runs.py`. Exit status 0.

Lines that carry the result:

```
HOLDS unedited run is {1,5},{2,5},{3,5}
HOLDS occlusion of cell 2 at step 2 only gives the first stated run
HOLDS occlusion of cell 2 at step 2 only does not give the second stated run (it gives [[1, 5], [5], [2, 5]])
HOLDS occlusion of cell 2 at every step gives both stated runs
HOLDS the two stated runs agree up to step 2 and differ at step 3
HOLDS S_1's unedited readout disagrees with P's occupancy at the composite occlusion pair
HOLDS S_1's readout with the matching edit (cell 2 shown empty at every step) agrees with P's occupancy at both occlusion pairs
```

Which outcome occurred: the one the analysis records. The hand-off does not state a foreseen alternative for this run.

### K3.5: population combining rule, zero-to-the-zero convention, step-indexed bound

Case as built. `semantics/spec/05_revision/batch_3/scripts/b3_population_bounds.py`, unchanged, through the wrapper. Its B-05 part checks all 19,683 combining rules over values 0 to 2; its B-13 part checks the (T2) bound with and without the convention and the product-and-sum bound on 20,000 random step-indexed trajectories.

Departure from the hand-off. None. The script computes the (T2) bound itself, on its own formula. It does not call the IR's `TrajectoryBoundT2`; that is K3.1.

Command: `.venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_5_population_bounds.py`. Exit status 0.

Lines that carry the result:

```
HOLDS B-05: with one combining rule common to the population (all 19683 rules over values 0..2), members that agree on H agree at composites of edits in H, up to three factors
HOLDS B-05: under a common rule, members that agree on H can still differ at a composite whose decomposition is new to H
HOLDS B-05: with a rule per member, two members agree on H = {a1, a2} and differ at the composite (one takes the first factor, the other the second)
HOLDS B-13: with Lambda = 0 and one-step defect 1, e_1 = 1 meets the bound only with 0^0 = 1 in the sum (bound 1.0 with it, 0.0 without)
HOLDS B-13: on 20000 random step-indexed trajectories the product-and-sum bound holds at the last step
HOLDS B-13: the product-and-sum bound is never larger than the bound with the suprema of Lambda_n and epsilon_n
HOLDS B-13: and it is strictly smaller on some trajectories
```

Which outcome occurred: the one the analysis records. The script's value for the same Lipschitz-0, defect-1, one-step case (bound 1.0 with the convention, 0.0 without) is the value K3.1 returned from the IR with the convention.

### K3.6: map class under relabelling

Case as built. `semantics/spec/05_revision/batch_3/scripts/b3_relabel_class.py`, unchanged, through the wrapper. One port valued 0 to 3 on each side, pi the identity, the declared class the monotone maps, the target relabelled by the non-monotone bijection that swaps 0 and 1.

Departure from the hand-off. None. No kernel mode is called. The IR has a type named `RelabellingInvarianceError`, but no function that relabels a map class, and the script does not use it.

Command: `.venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_6_relabel_class.py`. Exit status 0.

Lines that carry the result:

```
HOLDS pi (the identity) is in the declared monotone class
HOLDS g is a bijection of the target's values and is not monotone
HOLDS the transported map g o pi is outside the untransported monotone class
HOLDS the transported map g o pi is inside the class transported along g
HOLDS the transported class has as many maps as the declared one (35)
```

Which outcome occurred: the one the analysis records.

## 4. Where the code cannot speak

- Composition of transports, its three conditions, the identity law and the three readings of the assembled source (K3.2, K3.3). The kernel has types for a transport and a composition request but no function that composes, so neither mode returns anything on composition. The wrapper lists no function with a matching name. The only evidence on these cases is the analysis script's own finite model, which is not the kernel.
- The occlusion episode and the readout translation (K3.4). The kernel's Derivation 10 witnesses (W1-01, W1-03, W1-06) are not these cases: they do not encode the composed occlusion runs of draft line 841 or the direction of (R). I did not run or compare them.
- The combining rule of a population and the step-indexed bound (K3.5). The IR has no record of a population or of a step-indexed (T2) target; `TrajectoryBoundT2` holds one constant and one defect, so the step-indexed target of W3.6 cannot be recorded in it.
- The map class under relabelling (K3.6). The IR could not be shown to express a declared map class that is restricted by description and carried across a relabelling. I did not build the case in the IR, and I make no claim that it cannot be built. The nearest case the hand-off names is the script's own, which was run.
- K3.1 was run but is not a verdict by either mode, because the method takes no mode.

## 5. What was not run

- Nothing the hand-off lists was left unrun.
- The finite check that the hand-off says would strengthen R3.7's recommendation (whether a transport from S_1's organization to an organization of the two things, anchored in S_1's persistence components, is faithful on S_1's side of Derivation 10's extended contract) is not listed as a run. The hand-off leaves it for the drafting step and I did not run or build it.
- No kernel test and no test file was run. I did not run the suite.
- I did not read the bodies of the analysis scripts beyond their headers and did not check their claims independently. The runs reproduce what each script prints.

## 6. State of the tree

Command: `git status --short src tests`

Output: nothing (empty).

Outside those two directories, `git status --short` shows the modified `semantics/spec/05_revision/batch_3/scripts/b3_composition_readings.py` (present before these runs, see section 1), the untracked `semantics/spec/05_revision/batch_3/01_analysis.md`, and the files this task added: `semantics/spec/05_revision/batch_3/02_code_runs.md` and `semantics/spec/05_revision/batch_3/scripts/code_runs/`.
