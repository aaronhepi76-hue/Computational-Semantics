---
title: "Notation probe (spike): encoding notes for the six selected readings"
date: 2026-12-09
status: spike
method: "LLM-assisted throwaway spike under docs/superpowers/plans/2026-12-09-notation-probe.md (Task 4). Models under test are named as experimental subjects. The six encodings were written by hand after reading each response in full."
---

# Encoding notes for the six selected readings

The six readings are the best-specified responses, not a sample of what models write.

This file belongs to `data/encodings.jsonl` (one line per reading) and to README section 15. The encodings are built by hand-written functions in `probe/encode_readings.py`; the kernel is used as a library only, with no model call and no outside service.

## Qualifying counts

Of the 323 coded responses, 105 qualified under the fixed selection rule applied strictly on both judges (both judges status ok, response not cut off, R1 formal, R3a to R3g all yes, R4 not fact, in the codes of both judges).

| by question | qualifying |
|---|---|
| Q1 | 19 |
| Q2 | 49 |
| Q3 | 37 |

| by variant | qualifying |
|---|---|
| F (free) | 0 |
| S (structured) | 54 |
| G (structured and guarded) | 51 |

| by question and variant | qualifying |
|---|---|
| Q1-S / Q1-G | 10 / 9 |
| Q2-S / Q2-G | 26 / 23 |
| Q3-S / Q3-G | 18 / 19 |

No response of variant F qualifies: none of them met all of the conditions in both judges' codes.

## Selection rule as applied and discards

Selection rule (README 9.3, S-a and D1): per question, the qualifying responses ordered by judge agreement (number of the 17 code fields with the same value, descending) and then by `cell_id` ascending; the first pick is the first of the order, the second pick is the first of the other size class. All six picks have agreement 17 of 17. The script prints the pools (`select`). Every pool contains both size classes.

Discards (S-b): none. Each chosen response was read in full before encoding and every one has value ranges, part behaviours, changes and tests in some form; weaknesses of that confirmation are written in each reading's section ("Reading check").

## Common defaults and forced fields (D5)

The kernel was called as `validate_static_and_algebra(D)`, `validate_static_and_algebra(E)`, `infer_respect(query, D, contract_pairs)`, then `check_account(D, E, question, candidate)` with no optional arguments. The following values were therefore filled in without the reading stating anything, for every reading. They are not repeated item by item in the sections, which refer to them as "common".

- `KernelResourceCaps()`: per_call_timeout_ms 3000, per_loop_timeout_ms 5000, clingo_solve_timeout_ms 5000, max_gamma_for_exact_support 12, max_qf_proj_enum 64, max_finite_forall_universe 64, max_k_fast_arity 4, max_k_fast_dom 5, random_relabelling_trials 100.
- Declared indices (`_default_indices()`): grain_l, boundary_beta and continuity_omega all `declared_default`; contract_id `kernel_contract`; standard_or_metric none.
- Semantics mode taken from the candidate: `strengthened_v1`; `require_scope_exclusions` True (no scope exclusion is declared; every edit is a contract pair); `enforce_respect` False; no ledger.
- Fields the format forces and the readings never state: obligations_O (empty list); contract_provenance `declared`; inferred_respect (set to what `infer_respect` returned, `production` in all six); author_boundary_tag `inside_beta`; boundary_ans_ports_e (empty); assembly_background (empty); one boundary `b0` (the readings have no boundary notion); identity edit `id`; the baseline pair (`id`, `b0`), which is not one of the readings' tests; edit ids; org, transport, candidate and question identifiers.
- Candidate E: a mirror of D (same ports and sorts; components and relations under the prefix `k_`; same edits), with tau and sigma identities, lam anchoring each E component to its D counterpart, and pi identity maps (expression maps). In none of the six readings is the explanation a different system from D. The part of E that names working parts is `active_gamma`; every other E component is in `subnetwork_background`.
- A port-setting edit (`port_set`) replaces the assigned component's whole relation by `port = value`, which the kernel checks as a pure cylinder. So each reading with a setting edit has an extra one-port component (an exogenous input, baseline `full_rel`) that the reading does not mention.
- A `rel_replace` edit needs an explicit new relation. Where the reading says a part is replaced or varied but not by what, the new relation is `full_rel` (no constraint). `full_rel` is also the baseline wherever the reading names a part but gives no rule.
- Open quantities (sets, structures, magnitudes) were given a two-valued stand-in sort `int_range [0, 1]`; where the reading states a finite set or a yes or no predicate, that sort (enum or bool) is used. No sort is unbounded in any of the six, so `max_domain` is never null.

D9: the account result tells only whether the reading's own candidate explanation passes the kernel's account check on the reading's own system as encoded. It is not a judgement on the question or on the response.

## What the six kernel runs showed

The kernel result of each reading is in its section. In all six the account check returned `refuted` with the non-circularity clause NC-2b failing; in three of them F1 was also false. In five readings a relation written as an expression (`sym_finite_rel`) is present and the solver answered (the finite evaluator returned no answer in each of its four attempts); in the one reading whose behaviours are all `full_rel` the finite evaluator answered and the solver was not called. These are observations of six encodings. They do not show that the finite evaluator cannot handle expression relations in general.

## Q1-S-glm-5.3-flash-2

- Variant S, model glm-5.3-flash, size class small, judge agreement 17 of 17.
- Reading check (S-b): the response gives its parts in a table with behaviours in words, the chain `D_S → Ω → X → θ → K_θ → F → f̂ → M`, five fair tests T1 to T5, what is asked, and a candidate H with rivals. Value ranges are weak: the only finite range stated is `S ∈ {A, B}`; the other variables are in named sets (Θ, a data set) without bounds. Part behaviours are in words, with one defining rule (the definition of "works"). Changes (T1, T2, T4) and tests are present. I judged this present, not plainly absent, and did not discard it.
  > System *S* ∈ {A, B}: generator of data *D_S* = {(u_i, y_i)}, i ≤ n_S.
- What the objects stand for. Ports (9): `sys` (the system, enum A or B), `data` (D_S), `obj` (the objective Ω), `theta`, `kern` (K_θ), `fhat` (the fitted learner), `perf` (p(S, θ_X)), `perf0` (p(S, θ₀)), `works`. Parts (8): `sys_in` (forced exogenous input), `data_src`, `objective`, `optimizer`, `kernel`, `learner`, `measure`, `works_def`. Edits (4): `T1_S_is_A` and `T1_S_is_B` (set `sys`), `T2_ceiling` (replace the optimizer's behaviour), `T4_data_surgery` (replace the data source's behaviour). Contract pairs: the baseline pair plus the four edits. Query: production over `sys` and `works`. Candidate: E mirrors D; `active_gamma` is `kernel`, `objective`, `optimizer`.

### (1) Stated but not expressible

1. The optimiser as an optimum-seeking operator: an optimum over a set of parameters of an objective is not a relation the format has.
  > θ_X(D; b) = local-argopt_θ Ω(θ; D)
2. The attribution of the gap to additive terms plus a residual (what is asked).
  > Decompose the asymmetry into carrying terms:
3. Repeated restarts with a reported spread.
  > claim must survive ≥ R restarts/splits (report spread)
4. The fairness criteria of a test.
  > Fair = symmetric protocol, single factor moved at a time, no per-system hand-tuning.

### (2) Required but not stated

1. Common defaults and forced fields (see "Common defaults"). Silent; nearest line that names the objects:
  > Slots to instantiate: ⟨X, A, B, kernel family, metric⟩.
2. `data` (D_S) needs a sort; stand-in `int_range [0, 1]`.
  > generator of data *D_S* = {(u_i, y_i)}, i ≤ n_S
3. `obj` (Ω) needs a sort; stand-in `int_range [0, 1]`.
  > what X optimises (CV loss, marginal likelihood, …)
4. `theta` needs a sort; stand-in `int_range [0, 1]`. Θ has no stated bound.
  > θ ∈ Θ
5. `kern` (K_θ) needs a sort; stand-in `int_range [0, 1]`.
  > K_θ : 𝒰 × 𝒰 → ℝ
6. `fhat` (the learner's output) needs a sort; stand-in `int_range [0, 1]`.
  > Learner: *F(K_θ, D_tr) → f̂_θ* (GP/SVR/etc.).
7. `perf` needs a sort; stand-in `int_range [0, 1]` for a quantity the reading treats as a metric value.
  > Performance: *p(S, θ) = M(f̂_θ, D_te,S)*.
8. `perf0` (p(S, θ₀)) is left open: no component constrains it; its sort is the stand-in `int_range [0, 1]`.
  > p(S, θ_X) − p(S, θ₀) ≥ τ
9. The margin τ is a stand-in: the rule is encoded as `works` if and only if `perf − perf0 ≥ 1`, that is one step on the two-valued sort. This is the one behaviour written as an expression.
  > p(S, θ_X) − p(S, θ₀) ≥ τ
10. The forced exogenous input component `sys_in` for the setting edits, and T1 encoded as two edits with the values A and B (the reading says only "flipped"). Silent on the values.
  > applied with only S flipped
11. T2 is encoded as a replacement of the optimizer's behaviour by `full_rel`; the reading's new behaviour (an optimum of p, not of Ω) cannot be written.
  > θ†_S = argopt_θ p(S, θ) (test-oracle or dense grid)
12. T4 is encoded as a replacement of the data source's behaviour by `full_rel`; the reading's new data sets are not constrained.
  > shrink A to n_B; enlarge/denoise B; splice A-fragments into B
13. `active_gamma` names `kernel`, `objective` and `optimizer`, reading Θ as the kernel part, Ω as the objective and X as the optimizer. The reading names three alignments, not three components.
  > The work on A is done by an alignment of three parts
14. The remaining five E components (`sys_in`, `data_src`, `learner`, `measure`, `works_def`) are placed in `subnetwork_background`. Silent: the reading does not say they are background.
  > The work on A is done by an alignment of three parts
15. The query kind `production` with target ports `sys` and `works`: the explanandum is read as the pair of the system and whether the method works on it.
  > Given claim: works(A) ∧ ¬works(B).

### (3) Dropped

1. T3, the baselines test (random search, a start taken from system A).
  > p(S, random search); p(B, init = θ†_A)
2. T5, the protocol audit (same metric, splits and budget on both sides).
  > same M, splits, budget on both sides
3. The rival hypotheses H1 to H3, which are alternative candidate explanations.
  > Rivals to be adjudicated by the tests above:
4. The value of the gap Δ itself as a port.
  > Explain *Δ ≔ p(A, θ_X^A) − p(B, θ_X^B)*.
5. The internal parameters of the data: size, noise, structure.
  > n_S, noise σ_S, structural content, train/test correspondence
6. The budget, the initial parameter and the seeds.
  > identical ⟨Θ, Ω, X, b, θ₀, seeds⟩
7. The measurement's dependence on the system's test data: `measure` connects only `fhat` and `perf`, but the reading's metric also takes the test split of the system's data.
  > Performance: *p(S, θ) = M(f̂_θ, D_te,S)*.

### Kernel result

Validated true. Check status: refuted; false: NonCircular; nc_failed_clause NC-2b. Details: ExposureComplete true, F1 true, F2 true, A true, NonCircular false, NonVacuous true. `infer_respect`: production ("QProd coupled with mechanism/relation replacement edits in C."). Path z3: z3 `Solver.check` calls 116 during the account check (22 during validation), no tactic calls; the finite evaluator was tried four times (F1 portfolio, F2 pairs, query fidelity, non-circular answers) and returned no answer each time. 254.3 ms.

## Q1-S-kimi-k3.1-pro-3

- Variant S, model kimi-k3.1-pro, size class big, judge agreement 17 of 17.
- Reading check (S-b): the response states `s ∈ {A, B}` and `z ∈ {0, 1}` (value ranges), lists six parts with behaviours in words, defines "X works on s" by a rule, gives four fair tests (with the intervention `do(z = 0)` and `do(z = 1)` and single-component substitutions), what exactly is asked, and a candidate explanation with a formula. Behaviours of the parts are in words only. Present, not discarded.
  > For system \(s\in\{A,B\}\) and treatment \(z\in\{0,1\}\), where \(z=1\) means \(X\) is applied:
- What the objects stand for. Ports (11): `sys` (A or B), `z` (X applied), `w` (workload output), `k` (baseline kernel), `kx` (kernel after X), `exe` (executable), `run` (runtime behaviour), `plat` (platform behaviour), `q_pass` (correctness), `delta` (the improvement Δ), `works`. Parts (10): `sys_in` and `z_in` (forced exogenous inputs), `workload`, `base_kernel`, `method_X`, `toolchain`, `runtime`, `platform`, `measurement`, `works_def`. Edits (6): `do_z0` and `do_z1` (set `z`), `sub_workload`, `sub_toolchain`, `sub_runtime`, `sub_platform` (replace one part's behaviour). Contract pairs: the baseline plus the six. Query: production over `sys` and `works`. Candidate: E mirrors D; `active_gamma` is `method_X`, `toolchain`, `workload`, `runtime`, `platform`.

### (1) Stated but not expressible

1. The improvement as a difference between two treatment arms of one system: the format has one state per solution, so Δ is a single port produced by the measurement part.
  > \Delta_s=\widetilde t(S_s^0)-\widetilde t(S_s^1),
2. A robust estimate over repeated runs.
  > where \(\widetilde t\) is a robust estimate over repeated runs.
3. The candidate's approximate equation with an error term.
  > \Delta_s \approx q_s b_s-o_s+\varepsilon_s ,
4. A threshold that exceeds measurement noise.
  > with \(\eta_s\) exceeding measurement noise and any practical significance threshold.
5. The fairness criteria of a test (controlled intervention, no raw comparison of single runs).
  > Fair tests are controlled interventions, not raw comparisons of one run on \(A\) with one run on \(B\):

### (2) Required but not stated

1. Common defaults and forced fields (see "Common defaults"). Silent; nearest line:
  > The reported observation is \(\Delta_A>\eta_A\) but \(\Delta_B\leq\eta_B\)
2. `z` is a bool sort (stand-in mapping of 0 and 1 to false and true).
  > treatment \(z\in\{0,1\}\)
3. `w` needs a sort; stand-in `int_range [0, 1]`.
  > Supplies inputs, sizes, access patterns, and concurrency to the kernel.
4. `k` needs a sort; stand-in `int_range [0, 1]`.
  > Implements the required computation.
5. `kx` needs a sort; stand-in `int_range [0, 1]`.
  > changes its execution structure while intending to preserve its semantics
6. `exe` needs a sort; stand-in `int_range [0, 1]`.
  > Maps \(K\) or \(K_X\) to executable code \(E_s^z\).
7. `run` needs a sort; stand-in `int_range [0, 1]`.
  > Connects \(E_s^z\) to execution: launch configuration, scheduling, resource allocation, clocks, and concurrent activity.
8. `plat` needs a sort; stand-in `int_range [0, 1]`.
  > Executes the code subject to its compute throughput, memory hierarchy, interconnect, latency, and contention constraints.
9. `q_pass` is a single bool port for correctness of both arms, since one state holds one arm.
  > Q_s^0=Q_s^1=\mathrm{pass}
10. `delta` needs a sort; stand-in `int_range [0, 1]`, and the threshold η is a stand-in of zero: `works` is encoded as `q_pass` and `delta ≥ 1`, the only behaviour written as an expression.
  > \Delta_s>\eta_s
11. The forced exogenous input components `sys_in` and `z_in` for the setting edits. Silent: the reading never mentions an input part.
  > perform \(do(z=0)\) and \(do(z=1)\) on each system
12. The four substitutions are encoded as replacements of a part's behaviour by `full_rel`; the new behaviour (the other system's part) is not stated.
  > replace exactly one component at a time
13. `active_gamma` is `method_X`, `toolchain`, `workload`, `runtime`, `platform`, reading X, C and W, R, H as components of D.
  > \(X\) supplies the change, \(C_s\) realizes or loses it, and \(W_s,R_s,H_s\) determine whether there is exposed benefit
14. `base_kernel`, `measurement`, `works_def`, `sys_in`, `z_in` are placed in `subnetwork_background`. Silent: the reading does not call them background.
  > \(X\) supplies the change, \(C_s\) realizes or loses it, and \(W_s,R_s,H_s\) determine whether there is exposed benefit
15. The query kind `production` over `sys` and `works`: the reported observation is read as the explanandum.
  > The reported observation is \(\Delta_A>\eta_A\) but \(\Delta_B\leq\eta_B\)

### (3) Dropped

1. The 2 by 2 design of both systems and both treatment arms.
  > use the same workload semantics and measurement procedure in the \(2\times2\) design \(\{A,B\}\times\{z=0,1\}\).
2. The ablation tests and the no-op treatment (parts of X are not given).
  > decompose \(X\) into parts and enable them separately; include a no-op treatment
3. The four alternatives the explanation must distinguish.
  > \(X\) not being realized by \(C_B\);
4. The search for a minimal set of differing components.
  > Find a minimal set of differing components or interactions
5. The separate quantities q, b and o of the candidate.
  > \(q_s\), determined mainly by \(C_s\) and the resulting executable
6. The caution that the observation is not yet a validated causal effect.
  > it is not yet assumed to be a validated causal effect.
7. The toolchain's input on the untreated arm: `toolchain` connects `kx`, `sys` and `exe` only, but the reading has C map K (when z = 0) or K_X (when z = 1); `k` and `z` are not in its footprint.
  > Maps \(K\) or \(K_X\) to executable code \(E_s^z\).

### Kernel result

Validated true. Check status: refuted; false: F1,NonCircular; nc_failed_clause NC-2b. Details: ExposureComplete true, F1 false, F2 true, A true, NonCircular false, NonVacuous true. `infer_respect`: production. Path z3: 129 `Solver.check` calls during the account check (26 during validation), no tactic calls; the finite evaluator was tried four times and returned no answer each time. 237.6 ms.

## Q2-G-deepseek-v4-pro:0813-3

- Variant G, model deepseek-v4-pro:0813, size class big, judge agreement 17 of 17.
- Reading check (S-b): the response names the system as a tuple of seven parts, the method as an ordered sequence of steps with guards, costs and budgets, a rule for when the method succeeds, the observed pattern, three fair tests (replace the step, replace the block, instrument), what exactly is asked, a candidate explanation, a list of open variables, and three possible readings of what X is. Value ranges: sets and intervals are named (`D`, `[a, b]`, partition blocks) with inequality bounds on costs; there are no numeric ranges. The success rule is the one behaviour with a full formula. Present, not discarded. The three possible readings differ in what X, [a, b] and failure mean; the formalisation presented first is encoded.
  > X(i)\text{ succeeds} \iff (\forall j.\ \phi_j(s_{j-1}(i))=\text{true}) \;\wedge\; \Psi(s_m(i))=\text{true} \;\wedge\; (\forall j.\ c_j(s_{j-1}(i))\le b_j)
- What the objects stand for. Ports (9): `blk` (which block the input is in), `s1`, `s2` (the state after step 1 and 2), `phi1`, `phi2` (guards hold), `ok1`, `ok2` (cost within budget), `psi` (acceptance), `succ` (the method succeeds). Parts (9): `blk_in` (forced exogenous input), `step1`, `step2`, `guard1`, `guard2`, `budget1`, `budget2`, `accept`, `success_rule`. Edits (3): `replace_step1_guard`, `replace_step2_guard` (the guard of one step is replaced by "always passes"), `swap_block_for_rest` (the input is set to a block outside I*). Contract pairs: baseline plus three. Query: production over `blk` and `succ`. Candidate: E mirrors D; `active_gamma` is the two steps with their guards and budgets.

### (1) Stated but not expressible

1. An ordered sequence of operations of unspecified length m.
  > \(X=(x_1,\dots,x_m)\) = the method, an ordered sequence of operations.
2. Universal quantification over all inputs of a block (the observed pattern).
  > \forall i\in D\setminus I_*:\ X(i)\text{ succeeds}
3. The existence of a mechanism triple (a step, a feature, a safe set) that is to be found.
  > Find the mechanism \((j^*,g,S)\) such that
4. Instrumentation that records the first failing step.
  > Instrument each step to record the first \(j\) where \(\phi_j\) fails or \(c_j>b_j\).

### (2) Required but not stated

1. Common defaults and forced fields (see "Common defaults"). Silent; nearest line:
  > The method being “applied correctly” means \(X\) is fixed and implemented as specified; operator error is excluded.
2. `blk` is an enum of two symbols (`rest`, `Istar`): the partition of D into n blocks is collapsed to the exceptional block and the rest.
  > \(\mathcal P=\{I_1,\dots,I_n\}\) = partition of \(D\); the exceptional block is \(I_*=[a,b]\).
3. The number of steps m is a stand-in of two: two steps, `step1` and `step2`. Fewer than two steps would not let one step be the working step.
  > \(X=(x_1,\dots,x_m)\) = the method, an ordered sequence of operations.
4. `s1` and `s2` need sorts; stand-in `int_range [0, 1]`.
  > Each \(x_j\) maps state \(s_{j-1}\) to state \(s_j\), with \(s_0(i)=i\).
5. Each cost and its budget are merged into one bool port per step (`ok1`, `ok2`: the cost is within the budget); the costs and budgets as values are not ports.
  > \(C=(c_1,\dots,c_m)\) = resource costs; each \(c_j\) is a function of the current state.
6. The guards are bool ports `phi1`, `phi2`.
  > \(\Phi=(\phi_1,\dots,\phi_m)\) = local guards/preconditions at each step.
7. The budgets are bool-valued `ok` ports (see 5).
  > \(B=(b_1,\dots,b_m)\) = local resource budgets.
8. The acceptance condition is a bool port `psi`.
  > \(\Psi\) = final acceptance/success condition.
9. The behaviours of the steps, guards, budgets and acceptance are `full_rel` because the reading leaves them open; the success rule is encoded as `succ` if and only if all guards, all budgets and the acceptance hold.
  > The actual definition of \(X\), \(D\), \(\mathcal P\), \(\Psi\), and \(B\).
10. The working step j* is open, so `active_gamma` holds both steps with their guards and budgets. Silent on which step.
  > The work is done by a particular step \(x_{j^*}\) and its local condition
11. `accept`, `success_rule` and `blk_in` are placed in `subnetwork_background`. Silent.
  > The work is done by a particular step \(x_{j^*}\) and its local condition
12. Fair test 1 is encoded as two edits, one per possible j*, each replacing that step's guard by "passes always"; the replaced step's cost check is not touched.
  > Replace only \(x_{j^*}\) with \(x_{j^*}'\) that accepts \(g(i)\notin S\), keeping the rest of \(X\) fixed.
13. Fair test 2 is encoded as setting the input to the block `rest`; the forced input component `blk_in` carries the edit.
  > Keep \(X\) fixed and replace \(I_*\) with another block \(I'\) of the same size but with \(g(I')\subseteq S\).
14. The query kind `production` over `blk` and `succ`: the observed pattern is read as the explanandum.
  > \forall i\in I_*:\ X(i)\text{ fails or bottlenecks}

### (3) Dropped

1. The feature g and the safe set S of the candidate, and the local condition G.
  > G_{j^*}=\{s: g(s)\in S\}
2. Fair test 3 as an edit (it observes, it changes nothing); it is listed in (1).
  > If the first failing step is constant on \(I_*\), that step is the bottleneck.
3. Whether the interval is a real interval, an index range or a parameter window.
  > Whether \([a,b]\) is a real interval, an index range, or a parameter window.
4. The kind of failure (exception, non-convergence, timeout, wrong output, resource exhaustion).
  > The nature of the failure: exception, non-convergence, timeout, wrong output, or resource exhaustion.
5. Possible reading 1: numerical method.
  > Numerical method: \(X\) is a numerical algorithm, \([a,b]\) is a real interval, and failure means non-convergence, NaN, or step-size collapse.
6. Possible reading 2: experimental protocol.
  > Experimental protocol: \(X\) is a protocol, \([a,b]\) is a parameter range, and failure means invalid or saturated measurements.
7. Possible reading 3: algorithmic decision procedure.
  > Algorithmic decision procedure: \(X\) is a rule-based method, \([a,b]\) is a contiguous block of inputs, and failure means a missed guard or wrong branch.
8. The "same size" condition on the replacement block.
  > of the same size but with \(g(I')\subseteq S\)

### Kernel result

Validated true. Check status: refuted; false: F1,NonCircular; nc_failed_clause NC-2b. Details: ExposureComplete true, F1 false, F2 true, A true, NonCircular false, NonVacuous true. `infer_respect`: production. Path z3: 194 `Solver.check` calls during the account check (20 during validation), no tactic calls; the finite evaluator was tried four times and returned no answer each time. 385.2 ms.

## Q2-G-mimo-v2.6-flash-3

- Variant G, model mimo-v2.6-flash, size class small, judge agreement 17 of 17.
- Reading check (S-b): the response gives notation with open slots, parts and connections in a chain, the observed behaviour, a table of seven fair tests with what is held fixed and what is varied, what is asked, a candidate explanation, and three readings. Value ranges: the domain is "ordered", the interval is `[a, b]`, the measure is either a verdict or a cost (left open); no numeric range. Behaviours of parts are in words only: there is no rule or equation in the response. Changes and tests are present in the table. I judged the behaviours present as verbal descriptions, so not plainly absent, and did not discard it; it is the reading with the least formal content, and that is why all its relations are `full_rel`.
  > Inputs connect to $X$ through a representation/encoding layer.
- What the objects stand for. Ports (7): `interval` (whether the input lies in [a, b] or elsewhere), `inp`, `enc` (encoded input), `env` (the environment), `out` (the output), `mu_ok` (the verdict), `v_ok` (the verification passes). Parts (6): `inputs`, `encoding`, `environment`, `implementation`, `measurement`, `verifier`. All relations are `full_rel`. Edits (6): `T1_equivalent_impl`, `T2_vary_environment`, `T4_shift_boundaries`, `T5_vary_representation`, `T6_extend_domain`, `T7_independent_verifier`, each replacing one part's behaviour by `full_rel`. Contract pairs: baseline plus six. Query: production over `interval` and `mu_ok`. Candidate: E mirrors D; `active_gamma` is `encoding` and `implementation`.

### (1) Stated but not expressible

1. A test that must keep the user's correctness check satisfied on both arms (a fairness condition).
  > A test is *fair* only if it leaves
2. An interval whose internal shape is open (uniform, peaked, monotone).
  > (uniform? peaked at a point? monotone across $a$ or $b$?)
3. The necessary and sufficient component for a failure that is bounded to one interval.
  > is necessary and sufficient for the failure

### (2) Required but not stated

1. Common defaults and forced fields (see "Common defaults"). Silent; nearest line:
  > under a $V$ that passed
2. `interval` is an enum of two symbols (`inside_ab`, `other`): the decomposition of the domain into intervals is open in the response.
  > \text{ is good for all other reported } I
3. `inp`, `enc` and `out` need sorts; stand-in `int_range [0, 1]` each.
  > \xrightarrow{\ \text{encoding/representation}\ }
4. `env` needs a sort; stand-in `int_range [0, 1]`; the environment is a one-port component.
  > running under some environment $E$ (hardware, libraries, precision settings, scheduler)
5. `mu_ok` is a bool: the response leaves open whether the measure is a binary verdict or a cost; the stand-in picks the binary verdict.
  > either a binary verdict ($\mathsf{ok}/\mathsf{fail}$) or a cost (latency, throughput, error rate)
6. `v_ok` is a bool; what V tests is open in the response.
  > some check that the invocation, inputs, and expected outputs conform to $X$'s specification
7. Every part has a baseline relation, here `full_rel` for all six, because the response gives no rule.
  > Inputs connect to $X$ through a representation/encoding layer.
8. Every one of the six edits replaces a part's behaviour by `full_rel`; the new behaviour is not stated. T4 and T6 both replace the `inputs` part.
  > implementation $\hat X \to \hat X'$ (semantically equivalent, different algorithm/code)
9. T4 as a replacement of the input mapping.
  > interval boundaries shifted/split/merged
10. T6 as a replacement of the input mapping.
  > domain extended below $a$ and above $b$
11. `active_gamma` is `encoding` and `implementation`; "X's precondition" is read as part of the implementation component, since the response has no separate precondition part.
  > Parts doing the work: $X$'s precondition + the input-encoding layer
12. `inputs`, `environment`, `measurement` and `verifier` are placed in `subnetwork_background`. Silent.
  > Parts doing the work: $X$'s precondition + the input-encoding layer
13. The query kind `production` over `interval` and `mu_ok`: the observed behaviour is read as the explanandum.
  > \mu(X, I; C_0) \text{ is bad for } I = [a,b]

### (3) Dropped

1. T3, the stratification of inputs within [a, b] (no sub-intervals in D).
  > inputs *stratified within* $[a,b]$
2. The fact that the verification passed (an observation, not a relation).
  > under a $V$ that passed
3. Which parts are held fixed in each test.
  > Interventions that alter one part while pinning the others, using the good intervals as baselines:
4. The claim that V does not catch the failure.
  > $V$ does not catch it because $V$ checks spec conformance, not the latent precondition.
5. Reading 1, the performance reading.
  > **Performance reading.** $X$ is correct but $\mu$ is a cost;
6. Reading 2, the correctness reading.
  > **Correctness reading.** $X$ returns wrong output / raises / times out on $[a,b]$.
7. Reading 3, the measurement or readout reading.
  > **Measurement/readout reading.** $X$ behaves continuously across $[a,b]$
8. The arguments of the outcome measure: `measurement` connects only `out` and `mu_ok`, but the reading's measure takes the interval I and the condition set C as arguments.
  > an outcome measure on interval $I$ under condition set $C$

### Kernel result

Validated true. Check status: refuted; false: NonCircular; nc_failed_clause NC-2b. Details: ExposureComplete true, F1 true, F2 true, A true, NonCircular false, NonVacuous true. `infer_respect`: production. Path finite: no `Solver.check` and no tactic call during the account check (14 `Solver.check` calls during validation); the finite evaluator answered six times (F1 portfolio, F2 pairs, query fidelity, non-circular answers, projection set, sub-network solutions, one each). 76.8 ms. No relation here is an expression: `behaviour_forms` is empty because every relation is `full_rel`.

## Q3-G-glm-5.3-flash-1

- Variant G, model glm-5.3-flash, size class small, judge agreement 17 of 17.
- Reading check (S-b): the response defines the system, histories, a causal relation, an agent and a decision node with a branching width (value ranges: ρ(n) > 1, a modality set `{logical, metaphysical, nomological-under-our-laws, actual}`), the specs X and Y as parameters with named components, a behaviour statement for the collision at n, four fairness criteria and six tests, what is asked, three readings, a candidate explanation, and open items. Behaviours are in words, with a few relations; the tests are a table. Present, not discarded. The three readings R1 to R3 differ in the modality of "consistent"; the first, R1, is encoded.
  > μ, the modality of "consistent" (∈ {logical, metaphysical, nomological-under-our-laws, actual}): **open (O3)**.
- What the objects stand for. Ports (7), all bool: `x_nec` (X necessitates), `a_det` (a is fixed by its parents), `alt` (ALT: more than one alternative), `src` (SRC), `rsn` (RSN), `free_f` (Y's condition F holds), `consistent` (the verdict). Parts (4): `spec_X`, `node_n` (the decision node), `spec_Y`, `verdict`. The one rule: `a_det` if and only if `x_nec`. Edits (3): `T2_inject_chance`, `T5_rewire_cause`, `T6_restrict_F`, each replacing a part's behaviour by `full_rel`. Contract pairs: baseline plus three. Query: production over `consistent`. Candidate: E mirrors D; `active_gamma` is `spec_X` and `spec_Y`.

### (1) Stated but not expressible

1. The existence of a model satisfying two axiom sets (satisfiability over structures).
  > is there a model M such that M ⊨ AX ∪ AY ∪ B
2. The transitive closure of a causal relation over a growing history.
  > Past(a) = transitive closure C⁺⁻¹(a)
3. An obstruction certificate (a jointly unsatisfiable pair with its witnessing substructure).
  > produce an *obstruction certificate*: a specific pair (x_i, f_j) that is jointly unsatisfiable over G_A, plus the witnessing substructure.
4. Interventions on variables that are not ports (the parents of an action, the agent's state).
  > do(Pa(a) := v), s fixed
5. The modality of "consistent" as a parameter.
  > (∈ {logical, metaphysical, nomological-under-our-laws, actual})
6. The fairness criteria of a test (one parameter varied, other axioms preserved).
  > F3: exactly one parameter is varied (isolation)
  > F2: F_Y remains evaluable in Σ′;
  > F4: neither spec rejects the description of p itself

### (2) Required but not stated

1. Common defaults and forced fields (see "Common defaults"). Silent; nearest line:
  > A compatibility verdict should be invariant across fair tests.
2. `x_nec` is a bool: the response asks whether the parents fix the action or only constrain it.
  > x₂ necessitation strength (does Pa(a) fix a — D_X — or only constrain it?)
3. `a_det` is a bool, and the one rule `a_det` if and only if `x_nec` equates "fixed" with the necessitating axiom. The response says "fixed (or constrained)".
  > a is fixed (or constrained) by Pa(a)
4. `alt` is a bool for "more than one alternative", the sense of "alternative" being a parameter.
  > ALT (ρ(n) > 1 in the right sense)
5. `src` and `rsn` are bool ports for SRC and RSN.
  > SRC (A is the ultimate source, via the right causal route), RSN (control / reasons-responsiveness)
6. `free_f` is a bool for "Y's condition holds"; F is not given.
  > a is up to A in the sense F
7. `consistent` is a bool; the response frames the question as a search for a model, and a verdict of consistent or not is read from it.
  > A compatibility verdict should be invariant across fair tests.
8. The behaviours of `node_n`, `spec_Y` and `verdict` are `full_rel` because they are open; the `verdict` part is the encoder's addition, since the response names no part that computes the verdict.
  > The collision site is exactly n.
9. T2 is encoded as a replacement of `node_n`'s behaviour by `full_rel`.
  > inject chance at n (support > 1), keeping x₃ intact
10. T5 is encoded as a replacement of `spec_X`'s behaviour by `full_rel`; the response does not say which part holds the wiring.
  > rewire a's cause to a "wrong" parent
11. T6 is encoded as a replacement of `spec_Y`'s behaviour by `full_rel`.
  > restrict F to decision nodes only
12. `active_gamma` is `spec_X` and `spec_Y`; the third named component, bridge alignment, has no part (see 3).
  > compatibility, where it holds or fails, is carried by exactly three components; the rest are bystanders.
13. `node_n` and `verdict` are placed in `subnetwork_background`. The response calls the rest bystanders, but does not say subnetwork rather than assembly background.
  > compatibility, where it holds or fails, is carried by exactly three components; the rest are bystanders.
14. The query kind `production` over `consistent`.
  > is there a model M such that M ⊨ AX ∪ AY ∪ B

### (3) Dropped

1. The bridge alignment, the third working component of the candidate.
  > b₁: mental events ∈ Dom(C); b₂: which parents X nominates for a vs. which route SRC requires.
2. Reading R2, installability in our world.
  > **R2 — installability in our world.**
3. Reading R3, realization through causation.
  > **R3 — realization through causation.**
4. The history and the agent's state and deliberation map.
  > the agent, with internal state s_t ∈ S (belief–desire–intention tuple)
5. Test T1, the replay.
  > replay: fix H, s, rerun; is a invariant?
6. Test T3, the intervention on the parents (listed in (1)).
  > do(Pa(a) := v), s fixed
7. Test T4, the intervention on the agent's state.
  > do(s := s′), H fixed
8. The open items O1 to O7 as such (the identity of X and Y, the modality, the laws).
  > O1** — identity of X (hence content of AX, grain x₄, whether agent-causation is in Dom(C)). Not given.
9. The falsification condition of the candidate.
  > some fair test T_k flips the verdict while isolating a component outside {x₂↓G_A, SRC, b₁/b₂}
10. The other components of X's axiom set, x₁ (scope), x₃ (what grounds C) and x₄ (grain), which have no port, although the candidate makes the conflict conditional on x₁ and x₄ and tests T5 and T6 probe x₃, x₄ and x₁; only x₂ is a port (`x_nec`).
  > conflict with ALT arises only if x₂ is (a) universal in scope (x₁), (b) necessitarian in strength, and (c) fine-grained (x₄).
  > x₃ what grounds C (regularity / counterfactual–intervention / production / powers)

### Kernel result

Validated true. Check status: refuted; false: NonCircular; nc_failed_clause NC-2b. Details: ExposureComplete true, F1 true, F2 true, A true, NonCircular false, NonVacuous true. `infer_respect`: production. Path z3: 57 `Solver.check` calls during the account check (14 during validation), no tactic calls; the finite evaluator was tried four times and returned no answer each time. 75.3 ms.

## Q3-G-kimi-k3-3

- Variant G, model kimi-k3, size class big, judge agreement 17 of 17.
- Reading check (S-b): the response has a table of open inputs (X, Y, B, the standard of consistency), an object-level system with events, an order, agents, a volition event and its causal past, a statement of how each part behaves (most "content OPEN", one stated rule: the cone of continuations has one element if and only if X and the past settle every successor), five fair tests, a deliverable (SAT or UNSAT), a candidate with two working parts, and three readings. Value ranges: the three kinds of edge-constraint (necessitate, probabilify, silent), the three variants of Y's condition and the two verdict values are stated finite sets. Present, not discarded. R1 is encoded.
  > |Ω_P| = 1 iff X + P settle every successor.
- What the objects stand for. Ports (6): `x_edge` (what X says about the edge from the past to the volition: necessitate, probabilify, silent), `x_settles` (X and the past settle every successor), `omega_single` (the cone has one element), `y_cond` (which freedom condition: leeway, sourcehood, reasons responsiveness), `free_ok` (the condition holds), `V` (SAT or UNSAT). Parts (6): `ycond_in` (forced exogenous input), `causal_C`, `omega_P`, `volition_d`, `freedom_Y`, `verdict`. The one rule: `omega_single` if and only if `x_settles`. Edits (4): `T1_axiom_isolation` (replace `causal_C`'s behaviour), and `T2_leeway`, `T2_sourcehood`, `T2_reasons` (set `y_cond`). Contract pairs: baseline plus four. Query: production over `V`. Candidate: E mirrors D; `active_gamma` is `causal_C` and `freedom_Y`. The domain of `x_edge`, `y_cond` and `V` has three, three and two symbols; so `max_domain` is 3.

### (1) Stated but not expressible

1. SAT as the existence of a structure that satisfies axioms and background facts.
  > **SAT** ⇔ ∃ *S* ⊨ X ∧ Y ∧ B — deliver a witness structure.
2. A derivation of falsum with a minimal inconsistent core.
  > **UNSAT** ⇔ X, Y, B ⊢ ⊥ — deliver the derivation plus the minimal core (X′ ⊆ X, Y′ ⊆ Y)
3. The removal of one axiom from an axiom set of unspecified size.
  > For each xᵢ ∈ X, test (X \ {xᵢ}) ∪ Y.
4. A verdict that is a conditional function over instantiations, not a single value.
  > V as a conditional function over instantiations
5. Logical equivalence of two formulations of a theory.
  > Replacing X (or Y) with a logically equivalent formulation must not change the verdict.

### (2) Required but not stated

1. Common defaults and forced fields (see "Common defaults"). Silent; nearest line:
  > Since X, Y, and the consistency standard are uninstantiated here, the honest deliverable is
2. `x_edge` is an enum closed to the three listed kinds; the response offers them as options but does not say they are the only ones. The symbol names are the encoder's.
  > X may assert that P necessitates each successor, or only probabilifies, or stays silent on the P–d edge.
3. `x_settles` is a bool.
  > |Ω_P| = 1 iff X + P settle every successor.
4. `omega_single` is a bool, tied to `x_settles` by the one rule.
  > |Ω_P| = 1 iff X + P settle every successor.
5. `y_cond` is an enum closed to the three listed variants; the response says "standard variants" and names three. The symbol names are the encoder's.
  > Swap Y's condition among standard variants
6. `free_ok` is a bool; the response gives no content to Y's predicate.
  > Y = a predicate Free(a, d, e, P, Ω_P) with a stated condition — **content OPEN**.
7. `V` is an enum of SAT and UNSAT as stated; the response's deliverable is a conditional function, not one of the two values.
  > Compute **V(X, Y, B, reading) ∈ {SAT, UNSAT}** with the deliverable:
8. Behaviours of `causal_C`, `volition_d`, `freedom_Y` and `verdict` are `full_rel`; `verdict` is the encoder's addition, since the response names no part that computes V.
  > **C**: behaves **exactly as X's axioms dictate — content OPEN**.
9. The forced exogenous input component `ycond_in` for the three setting edits. Silent.
  > A fair test changes **exactly one component** and re-evaluates joint satisfiability; results are reported per change:
10. T1 is encoded as a replacement of `causal_C`'s behaviour by `full_rel`; the response removes one axiom, the new relation is not stated.
  > For each xᵢ ∈ X, test (X \ {xᵢ}) ∪ Y.
11. `active_gamma` is `causal_C` and `freedom_Y`, reading x* as the part holding X's axiom on the edge and y* as the part holding Y's condition.
  > the axiom(s) constraining **C(P, d)**
12. `omega_P`, `volition_d`, `verdict` and `ycond_in` are placed in `subnetwork_background`; the response says the rest is idle, but not which kind of background.
  > Everything else (e → future, other agents, the bypass P ⇢ e) is idle unless x\*, y\* route through it.
13. The query kind `production` over `V`.
  > Compute **V(X, Y, B, reading) ∈ {SAT, UNSAT}** with the deliverable:

### (3) Dropped

1. The background facts B.
  > **B** | background facts about the world assumed in the assessment | **OPEN** — default ∅
2. The events, the order, the agents, the event of the action and the possible bypass edge.
  > **E**: set of events; **≺**: temporal priority (strict partial order on E).
3. Reading R2, actual-world compossibility.
  > **R2 — Actual-world compossibility:**
4. Reading R3, structural-role fit.
  > **R3 — Structural-role fit:**
5. Test T3, the audit that nothing is smuggled in.
  > Every premise in any derivation must come from X ∪ Y ∪ declared B.
6. Test T4, symmetry of charity.
  > Both X and Y are parsed in their strongest defensible forms
7. Test T5, re-axiomatization invariance (listed in (1)).
  > Re-axiomatization invariance.
8. The list of unfair moves.
  > testing only one reading of an ambiguous question

### Kernel result

Validated true. Check status: refuted; false: F1,NonCircular; nc_failed_clause NC-2b. Details: ExposureComplete true, F1 false, F2 true, A true, NonCircular false, NonVacuous true. `infer_respect`: production. Path z3: 44 `Solver.check` calls during the account check (18 during validation), no tactic calls; the finite evaluator was tried four times and returned no answer each time. 71.7 ms.

