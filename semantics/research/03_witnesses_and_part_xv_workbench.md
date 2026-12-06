---
title: "Track R3: Executable Witness Suite and Part XV Refutation Workbench"
created: 2026-12-05
status: verified
method: >-
  LLM-assisted formalization, Z3 solver encoding, and bounded Part XV
  model-checking/enumeration in the scratch research lab; see ADR-0005
tools:
  - python3 (3.12.16)
  - z3-solver (5.5.0.0)
  - make validate
sources:
  - semantics/claude_fable_semantics.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/03_repo_crosswalk.md
  - semantics/research/00_gaps_1_2_5_research_agenda.md
  - semantics/research/verification/03_witnesses_and_part_xv_workbench.json
  - research_notes/Symbolic cognition across minds and machines/05_infant_core_knowledge.md
  - research_notes/Symbolic cognition across minds and machines/16_object_files_discrete_indexes.md
  - docs/decisions/ADR-0005-semantics-and-harness-mission.md
layer: semantics (see ADR-0005 and semantics/README.md)
---

# Track R3: Executable Witness Suite and Part XV Refutation Workbench

> [!IMPORTANT]
> **Baseline Integrity & Zero-Code Guardrails (`ADR-0005`):** All executable encodings, Z3 proofs, bounded model checks, and Attack A–E enumerators live exclusively in the scratch lab (`/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r3_*.py`). Zero production Python code is added inside the git repository, and [`claude_fable_semantics.md`](../claude_fable_semantics.md) remains byte-for-byte unchanged as the versioned baseline; all proposed formal precisions are collected in **Section 7** for author review.

---

## 1. Executive Summary & Reproducible Scratch Lab

Track R3 answers **RQ3.1–RQ3.5** from [`00_gaps_1_2_5_research_agenda.md`](00_gaps_1_2_5_research_agenda.md) by compiling every canonical witness, construction, theorem, hypothesis-drop counterexample, and bounded Part XV attack probe of the *Claude Fable Semantics* (CFS) into deterministic Python 3.12 + Z3 5.5.0 (`z3-solver`) [@demoura2008z3] scripts. `[Marr:A]`

| Module (Scratch Lab) | Scope Covered | Runtime (s) | Verification Status |
|---|---|---|---|
| `r3_core.py` | Organizations `(O)`, partial associative monoid `A`, `Repl(a)`, derived roles, Z3 `(K)` signature solver, selector-folded `(F1)`, `(F2)` + `τ` hom, `(A)`, `NonCircular` (Clauses 1 & 2), `NonVacuous`, `(S)`/`(B)` | — (shared kernel) | Verified by all downstream suites |
| `r3_deriv10.py` | **RQ3.1:** Bounded `{0..5}` Derivation 10 (`m6`), Variant A/B roles (`M12`), `S_0` surprise/UNSAT + explicit `(K1)` criticism, `S_1` (`2comp_bg` vs `3comp`, `M8`, `BitVec(6)` `(F1)`), `(K)` twin symmetry, `t_swap` vs `t_1'`, conditional `(EK)` (`C3`), multi-object & tunnel-effect sketches (`D1–D3`) | `17.672` | All assertions pass |
| `r3_part567.py` | **RQ3.2 & RQ3.3:** Part V 3-component witness, Derivation 11 composition failure & faithful-composition non-Account, 4 classic Part V non-accounts, Derivation 9 OR-wirings, Part VI redundant routes / interference / non-singleton critical block, all 5+1 Part VII constructions (`QF_LRA`, `LIA`, `QF_NRA`, `(O)` zeroed couplings, `Rule`) | `0.268` | All assertions pass |
| `r3_part15_workbench.py` | **RQ3.4 & RQ3.5:** Exhaustive/Z3 model-checks for all 12 Part XV theorems, minimal hypothesis-drop counterexamples, edge-case hypothesis probes, and bounded Attack A–E enumerators | `1.017` | All assertions pass |
| `r3_witnesses_and_part_xv.py` | Master runner emitting reproducible JSON (`r3_results.json`) and console summary | **`18.957` total** | Exits `0`; 100% deterministic |

**Headline formal discoveries (strengthening CFS under `ADR-0005`):**
1. **Derivation 10 `(K)` twin-object factoring sensitivity:** If a persistence component `k_i` lumps contingent initial states (`(1, 1)` vs `(5, 0)`) into $L_{k_i}(1, b_0)$ under a single asymmetric boundary $b_0$, Z3 proves `k_1` and `k_2` are **not** of one kind under `(K)` (`K_lumped_twins_under_single_b0 = False`), whereas factoring initial-state assignment (`init_i`) from the continuity/persistence law (`k_i`, carrying position forward by velocity) yields an exact `(K)` witness (`K_factored_twins = True`).
2. **Derivation 1 Corollary implicit `Repl`/`PortSet` alignment gap:** Z3 constructs a minimal 1-port witness (`t09_deriv1`) where `(F1)`, single-component anchoring, port-by-port bijection, and contract correspondence `(1, composition, PortSet)` all hold, yet literal Part II `(K)` fails because `(a)` performs a no-op replacement on `j` (`j ∈ Repl(a)`) while `k ∉ Repl(τ(a))`.
3. **Derivation 11 declared-background interaction (`m10`):** Z3 constructs a 2-component witness (`t12_deriv11_and_bg`) where `t` satisfies `(F1)` (on `E|U` without background) and `(F2)` (on `E|Γ` with background `k_bg`), and `t': E|Γ → F` satisfies `(F1)/(F2)` relative to `E|Γ`, yet `t' ∘ t` fails `(F1)` because `k_bg` touched `∂λ'(U)` without appearing in `λ(λ'(U))`.
4. **Part V `NonCircular` Attack A loopholes:** Bounded enumeration surfaces both `Cand_1port_1_1` (passing `(F1) ∧ (F2) ∧ (A) ∧ Clause2 ∧ NonVacuous`, blocked only by Clause 1) and `Cand_dummy_port_lump` (a constant dummy port `de = 0` that fools a naive *"component touches any non-queried port"* Clause 1 test), motivating a strengthened structural-mediation condition.

---

## 2. RQ3.1: Exact Formalization & Verification of Derivation 10

### 2.1 Bounded 6-Cell `{0..5}` Line vs. Clamping vs. Modulo-6 Ring (`m6`, `M4`)

Derivation 10 stipulates *"a line of six cells, numbered 0 to 5, watched over three steps"* (`p_i[t] ∈ {0..5}`, `t ∈ {0,1,2}`, `v_i[t] ∈ {-1, 0, 1}`). Rather than wrapping modulo 6 (Audit 01 `m6`), each thing's continuity component enforces `p_{i,t+1} = p_{i,t} + v_{i,t}` inside `{0..5}` with explicit `scope_exclusions` for out-of-bounds transitions (`displace(1,4)`, `displace(1,5)`, `set_vel(1,0,-1)`, `set_vel(1,1,-1)`, `set_vel(2,0,1)`, `set_vel(2,1,1)`). Z3 confirms the three boundary policies diverge concretely: `[Marr:A]`

| Edit from baseline `b0` (`p1=1,v1=1`; `p2=5,v2=0`) | Bounded `{0..5}` (`r3_deriv10.py`) | Hard-wall clamp | Modulo-6 ring (`m6`) |
|---|---|---|---|
| `displace(1, 5)` | `None` / Z3 `unsat` (scope-excluded) | `[5, 5, 5]` | `[5, 0, 1]` |
| `displace(1, 0) ∘ set_vel(1, 0, -1)` | `None` / scope-excluded | `[0, 0, 0]` | `[0, 5, 4]` |

All admitted edits (`1`, `displace(i, x)`, `set_vel(i, t, v)`, `occlude(c)`, `swap`, `occlude(2) ∘ set_vel(i, 1, 0)`, `sensor_blind_2`) act via `Repl(a) ⊆ J_P` over fixed `(V_P, J_P, (V_j))` (`M4`), with partial composition checked for identity and associativity on every defined triple. Unedited, `P` yields occupancy `((1, 5), (2, 5), (3, 5))`; `occlude(2)` yields `((1, 5), (5,), (3, 5))`; `occlude(2) ∘ set_vel(1, 1, 0)` yields `((1, 5), (5,), (5,))`.

### 2.2 Derived Roles: Variant A vs. Variant B (`M12` + Verifier #8)

Applying Part II's exact role predicates (`check_derived_roles` in `r3_core.py`) settles Audit 01 `M12` alongside verifier caveat #8:

- **Variant A (strict Derivation 10 edit list without `set_occ`):** `IsInput` holds for `{p1_0, p2_0, v1_0, v1_1, v2_0, v2_1}`; `IsDownstream(v1_1, v1_0)` and `IsDownstream(v2_1, v2_0)` hold; `IsOutput(v1_1, vel_step_1)` and `IsOutput(v2_1, vel_step_2)` hold. Crucially, `(occ_2, p1_0)` and `(occ_2, v1_1)` satisfy **Clause 1** of `IsDownstream` (`downstream_clause1_only = True`: displacing `p1_0` or changing `v1_1` moves `occ_2`), while **Clause 2** fails because `A` contains no port-setting edit fixing `occ_2` alone (`occlude(2)` modifies the occlusion mask / reporting relation rather than setting `occ_2`). Consequently `IsObservation(occ_2, p1_0)` is empty in strict Variant A (`observations = []`), even though `sens_t` exhibits a measurement signature under `(K)` (invariant under `displace`/`set_vel`, variable under `sensor_blind_2`).
- **Variant B (augmented with explicit `set_occ(2, (5,))` replacing `sens_2`):** `IsInput(occ_2)` becomes `True`, `IsDownstream(occ_2, p1_0)` and `IsDownstream(occ_2, v1_1)` (plus thing-2 counterparts) become `True`, and `IsObservation(occ_2, p1_0)` (and `v1_0, v1_1, p2_0, v2_0, v2_1`) all derive cleanly (`observations` length `6`).

### 2.3 $S_0$ Surprise, Selection-Population UNSAT, and Explicit `(K1)` Criticism (`M7`, `m7`)

1. **Selected $S_0$ & Surprise (Derivation 4):** Stipulating $\operatorname{Sel}(t_0; \mathcal{T}_{\text{occ}}, \mu, H_0, \rho)$ via $\Theta$, Z3 confirms a deterministic occupancy predictor $g(\operatorname{occ}_0, \operatorname{occ}_1) \to \operatorname{occ}_2$ exists and is faithful across unoccluded $H_0$ (`S0_faithful_on_H0_const = True`). Because `occlude(2) ∉ H_0` and cell 2 vanishes at step 1 (`occ_1 = (5,)`), an inertial visible-cell predictor yields `(5,) ≠ (3, 5)` at step 2, satisfying **Surprise** (`S0_surprise_at_occlude2 = True`, `m7`).
2. **Selection-Population UNSAT (`T_occ`):** Extending $H_0$ with `occlude(2)` (`((1,5), (5,), (3,5))`) and `occlude(2) ∘ set_vel(1,1,0)` (`((1,5), (5,), (5,))`), Z3 returns **`unsat`** for both a pure occupancy-history function $g(\operatorname{occ}_0, \operatorname{occ}_1)$ (`T_occ_pure_unsat_z3 = unsat`) and a visible-cell-anchored predictor $g_{\text{vis}}(\operatorname{occ}_0, \operatorname{occ}_1, \text{vis\_edit})$ (`T_occ_vis_unsat_z3 = unsat`). Per Derivation 3's qualification (`M7`), this is a **selection-population structural failure**, not a `(K1)` criticism: if $\mathcal{T}$ were enriched to add latent persistence components, selection could repair it.
3. **Explicit Separate `(K1)` Criticism:** To model criticism cleanly (`M7`), `check_S0_surprise_unsat_and_K1` builds $\kappa = (S_0, \delta, g, p_\delta, \mathcal{E}_\kappa)$ over target organization $D_\delta$ (`ports = {latent_diff, pop_reads_latent, defect_holds}`) contrasting `(occlude(2), occlude_o_vel1_0)` against `enrich_population`. Z3 verifies `Account(E_kappa) = True` (all 5 conjuncts pass), certifying `Bearing(κ, S_0, p_δ)` via `(K1)` while showing `defect_holds = 0` under `enrich_population`.

### 2.4 $S_1$ Variants, `(K)` Twin Symmetry, `t_swap` vs. `t_1'`, and Conditional `(EK)` (`C3`, `M3`, `M5`, `M8`)

| Check in `r3_deriv10.py` | `Account` | `(F1)` | `(F2)` | `(A)` | `NonCircular` | `NonVacuous` | Key Diagnostic |
|---|---|---|---|---|---|---|---|
| `S1_2comp_bg` (`Γ={k1, k2}` + bg sensory) | `True` | `True` | `True` | `True` | `True` | `True` | Also passes Z3 selector `(F1)` on `C_sens`; `k_sens` stays in declared background |
| `S1_3comp` (`Γ={k1, k2, k_sens_2}`) | `True` | `True` | `True` | `True` | `True` | `True` | Trace step 5 variant (`M8`): all 7 subsets pass + Z3 `BitVec(6)` `ForAll` returns `unsat` |
| `C_sens` (`{1, occlude(2), swap}`, `Q_last`), `t_1` | `False` | `True` | `True` | `True` | **`False`** | **`False`** | Last occupancy `{3,5}` invariant across all 3 edits; Derivation 2 agrees |
| `C_sens` (`{1, occlude(2), swap}`, `Q_last`), `t_swap` | `False` | `True` | `True` | `True` | **`False`** | **`False`** | Indistinguishable from `t_1` on `C_sens`; neither is an account |
| `C_ext` (`displace(1,0)` etc.), `t_swap` (`τ` fixed) | `False` | **`False`** | **`False`** | **`False`** | `True` | `True` | Moving thing 1 moves model thing tied to thing 2: `(F1)`, `(F2)`, `(A)` fail |
| `C_ext`, recoded `t_1'` (`τ` also swaps `1↔2`) | **`True`** | `True` | `True` | `True` | `True` | `True` | Derivation 8 equivariance preserved 100% |

- **`(K)` twin-object symmetry (`M3`, `m8`):** Label-stripped Z3 correspondence search (`find_kind_correspondence_z3`) finds the exact bijection `α_A` exchanging thing-1 and thing-2 edits, `f` mapping `mp1_* ↔ mp2_*`, `mv1_* ↔ mv2_*`, and `b0 ↔ b0`, certifying `k1 ~ k2` (`K_factored_twins = True`), while separating `k1` from `k_sens_2` (`K_persistence_vs_sens = False`). Crucially, when `init_1` (`p1_0=1, v1_0=1`) and `init_2` (`p2_0=5, v2_0=0`) are lumped inside `k1, k2` under a single boundary `b0`, Z3 proves `k1 ~ k2` is **`False`** (`K_lumped_twins_under_single_b0 = False`), showing that `k1, k2` must represent the symmetric continuity/persistence laws distinct from contingent initial-state assignments (see Section 7, Strengthening `S-D10`).
- **Conditional `(G)`, `(P)`, `(EK)` (`C3`):** `eval_conditional_EK` declares `O = ["possess deployable account of re-emergence after occlusion"]` and `P = ["predict displacements correctly"]`. Supplying all 7 $\Theta$ history booleans yields `status = "conditional_certified"` (`G=True, P_repair=True, EK=True`); omitting `prior_repertoire_excludes_S1` or `retained_deploy_CT1` immediately returns `"unsettled"`.

### 2.5 Multi-Object and Tunnel-Effect Stress Extensions (`Notes 05 & 16`, `D1–D3`)

Informed by Notes 05 and 16 (`03_repo_crosswalk.md` `D1–D3`), `run_multiobject_and_tunnel_stress` encodes two compact stress extensions strictly as future Slice 2 test templates—never conflating formal Derivation 10 witness consistency with empirical infant VOE caveats [@margoni2024violation]:
1. **Capacity-limited tracking (`>2` objects) & chunking:** `[Marr:A]` Mirroring the ~3-item infant object-file limit and catastrophic 1-vs-4 breakdown [@leslie1998indexing; @feigenson2003tracking; @feigenson2005limits] (and two-system individuation breakdowns [@stavans2019catastrophic]), Z3 proves `unsat` when a 3-slot tracker $S_{\le 3}$ attempts to match 4 distinct occupied cells (`four_things_three_slots_z3 = unsat`), whereas hierarchical `2 + 2` chunking [@feigenson2004infants] restores `sat` (`chunked_two_by_two_z3 = sat`). Likewise, PLATO's reliance on supplied object segmentation masks [@piloto2022intuitive] mirrors stipulating `Org_ℓ` / `λ` rather than deriving them without provenance.
2. **Tunnel effect (`feat ∈ {lemon, kiwi}`):** `[Marr:A]` Mirroring dynamic trajectory priority over feature changes [@flombaum2004dynamic; @kibbe2011infants], an explicit feature-port extension (`change_feat_hidden` during occlusion) verifies `sat` at trajectory-only grain $\ell_0$ (`tunnel_grain_l0_trajectory_only = sat`) and `unsat` if a trajectory-only persistence component asserts feature constancy at feature-bound grain $\ell_1$ (`tunnel_grain_l1_feature_constancy_conflict = unsat`).

---

## 3. RQ3.2: Part V, Part VI, Derivation 9, and Derivation 11 Witnesses

### 3.1 Part V 3-Component Counterexample & Derivation 11 Composition Failures

- **3-component grouping counterexample (`run_part_v_and_deriv11`):** With $D$ on $u \in \{0, 1, 2\}$ (`j1: {0,1}`, `j2: {1,2}`, `j3: {1}`) and $E$ on $w \in \{a, b\}$ ($\pi(0)=\pi(2)=a, \pi(1)=b$; `k1: {a,b}`, `k2: {a,b}`, `k3: {b}`), all three singletons `k1, k2, k3` pass `(F1)`, the whole `{k1, k2, k3}` passes `(F1)` and `(F2)` at baseline, yet `{k1, k2}` fails `(F1)` (`lhs = {b} ≠ {a, b} = rhs`), and Z3's selector-folded query independently extracts `U_z3_witness = ['k1', 'k2']`.
- **Derivation 11 composition failure (`t' ∘ t`):** Composing $t: D \to E$ with faithful coarsening $t': E \to F$ (`m12 -> {k1, k2}`, `m3 -> {k3}`, $w \mapsto z \in \{p, q\}$) passes `(F1)` on every subset of $F$ and `(F2)` on $t'$, yet $t' \circ t: D \to F$ fails **singleton `(F1)`** on `U = ['m12']` (`backward_only = [('p',)]`).
- **Faithful composition failing `Account`:** Composing two individually faithful transports $D_2 \to E_2 \to F_2$ (where $F_2$ coarsens $y \in \{0, 2\} \mapsto \text{even}$, $1 \mapsto \text{odd}$) yields a composite $t_{D_2 \to F_2}$ passing `(F1)` and `(F2)` (`F1=True, F2=True`), yet **failing `Account`** via `(A)` (mismatching the fine query on $D_2$) and `NonCircular`.

### 3.2 All Four Part V Classic Non-Accounts

| Classic Attempt (`run_part_v_four_non_accounts`) | `(F1)` | `(F2)` | `(A)` | `NonCircular` | `NonVacuous` | `Account` | Separating Mechanism |
|---|---|---|---|---|---|---|---|
| 1a. Observed-answers table (static `(0,0)`) | `False` | `False` | `False` | `True` | `True` | **`False`** | Fails on intervention `set_x1` |
| 1b. Intervention-complete response table | `True` | `True` | `True` | `True` | `True` | **`True`** | Valid account (`kx` + `k_resp`) |
| 2a. Reversed `h = s/c` on `C_prod` (`check_account` + `QF_NRA`) | **`False`** | **`False`** (`unsat` in `QF_NRA`) | **`False`** | **`False`** | `True` | **`False`** | `ks` in bg ignores `set_h_3`; `h=4, c=2, s=6` `unsat` in `QF_NRA` |
| 2b. Reversed `h = s/c` on `C_id` (`check_account` + `QF_NRA`) | `True` | `True` | `True` | `True` | `True` | **`True`** | All 5 conjuncts pass on `C_id`; `s=10, c=2` yields `h=5` in `QF_NRA` |
| 3a. `"p because p"` (zero-input `k_law` on `ye`) | `True` | `True` | `True` | **`False`** | `True` | **`False`** | Blocked by `NonCircular` Clause 1 |
| 3b. `"bell beside tide"` (`k_tide` + genuine `k_bell`) | `True` | `True` | `True` | **`False`** | `True` | **`False`** | `k_bell` decoupled from `ye`; Clause 1 fails |
| 4. Silently narrowed / relabelling-only `C={1}` | `True` | `True` | `True` | **`False`** | **`False`** | **`False`** | Fails Clause 2 and `scope_exclusions` |

### 3.3 Derivation 9 & Part VI Support Phenomena

- **Derivation 9 (`M0` parallel vs. `M1` priority OR-wiring):** Z3 proves $y_{M_0}(x_1, x_2) = y_{M_1}(x_1, x_2)$ across all `(x1, x2) ∈ Bool^2` (`deriv9_io_equal_z3 = unsat` for disagreement), while `hold(u1 = 0)` at `(x1=True, x2=True)` yields `M0 = True` vs. `M1 = False`.
- **Part VI Redundant routes:** `Γ = {k1, k2}` with parallel faithful `k1`, `k2` yields $\mathsf{S}_{E,p} = \{\{k_1\}, \{k_2\}, \{k_1, k_2\}\}$, `upward_closed = True`, `min_S = [['k1'], ['k2']]`, `critical_singletons = ['k1', 'k2']`, `globally_indispensable = []`, and non-singleton critical block `['k1', 'k2'] ∈ critical_blocks_Gamma` (with neither singleton critical inside `{k1, k2}`).
- **Part VI Interference:** `Γ = {k1, k2}` where `k2` conflicts on `set_x0` yields $\mathsf{S}_{E,p} = \{\{k_1\}\}$, `upward_closed = False`, `gamma_in_S = False`, and `∅ ∉ S` (by `NonCircular`).

---

## 4. RQ3.3: All 5+1 Part VII Exact Constructions in Z3

1. **Two-balance linear kernel (`QF_LRA` over $\mathbb{R}_{\ge 0}^3$ + `(I4)`):** With $M = \begin{pmatrix}1 & 1 & 0\\ 1 & 0 & 1\end{pmatrix}$ over $z = (x, b_A, b_B) \ge 0$, Z3 proves $(b_B - b_A)$ is uniquely identified across all matching readings (`two_balance_diff_id_z3 = unsat` for difference) while $x$ is unidentified (`two_balance_x_not_id_z3 = sat`). Under `(I4)`, repeating row 1 still yields `sat` for $x_1 \neq x_2$ (`two_balance_I4_repeat_row = sat`), whereas adding an independent calibration measuring $b_B$ yields `unsat` (`two_balance_I4_independent_cal = unsat`).
2. **Mod-3 23-token obstruction (`(O1)` in Z3 `LIA` + divisible contrast):** Z3 proves every allowed 1-token transfer preserves $I(z) = (z_0 + z_1 + z_2) \bmod 3$ (`mod3_invariant_preserved = unsat` for change) and $z_0 + z_1 + z_2 = 23$ (`I=2`) cannot satisfy $z_0 = z_1 = z_2$ (`I=0`) (`mod3_23_tokens_unreachable = unsat`). Over $\mathbb{Q}_{\ge 0}^3$ (`mod3_divisible_contrast`), $r_0 = r_1 = r_2 = 23/3$ is `sat`.
3. **Eliminative explanation (zeroed couplings vs. component deletion — Attack B test):** Anchoring rival mechanism `k_rival: m = kappa * x` with baseline blocker holding `kappa = 0` and switch-on contrast `switch_on` passes all 5 conjuncts of `Account` (`eliminative_zeroed_coupling: Account = True`). Deleting `k_rival` imposes the full relation by `(O)`, allowing `m = 1` at baseline and failing `(F1)`, `(F2)`, `(A)`, and `NonCircular` (`eliminative_deleted_component: Account = False`).
4. **$3 \times 3$ skew-symmetric formal contract (`QF_NRA` + finite `Account`):** Z3 `QF_NRA` symbolically verifies the full 6-term Leibniz determinant vanishes on every $3 \times 3$ real skew-symmetric matrix (`skew3_leibniz_always_singular_z3 = unsat` for `det != 0`), constructs `NonCircular` witness `I_3` under `remove_skewness` (`det = 1`), `[[0, 1], [-1, 0]]` under `remove_oddness` (`det = 1`), `I_2` under `remove_both`, and nonzero odd skew `NonVacuous` witness `[[0, 1, 0], [-1, 0, 0], [0, 0, 0]]`. The 4-edit formal contract passes `(F1)`, `(F2)`, `(A)`, `NonCircular`, and `NonVacuous` (`skew3_formal_account: Account = True`).
5. **Constitutive `Rule ⊆ Z × Σ`:** Verified invariant under `world_edit` (`world_edit_invariant = True`) and variable under `rule_edit` (`rule_edit_variable = True`), separating rules from causal assignments by `(K)` signature.
6. **Shadow production vs. identification (`s = h * c`, $c = \cot \theta > 0$):** `check_derived_roles` derives `inputs = ['c', 'h', 's']`, `downstream = [('s', 'c'), ('s', 'h')]` (asymmetric), and `outputs = [('s', 'comp_shadow')]`.

---

## 5. RQ3.4: Part XV Theorem Model-Checking & Hypothesis-Drop Counterexamples

All 12 mathematical results listed in Part XV (*"A mathematical error"*) were model-checked under full hypotheses and tested via Z3 minimal counterexample synthesis when each stated hypothesis is dropped (`r3_part15_workbench.py`):

| # | Part XV Result | Model-Check Under Stated Hypotheses | Hypothesis Dropped $\to$ Minimal Witness | Edge-Case / Precision Observation |
|---|---|---|---|---|
| 1 | **Finite monotone theorem** (Part VI) | Exhaustive `26` monotone families (`n=1..3`) + Z3 `n=4` universal `unsat` | Drop upward closure (keep `Γ ∈ S`): `Γ={0,1,2}, S={{0},{0,1,2}}` $\to$ `1,2` critical yet `⋃ min S = {0}` | Drop finiteness $\to$ Part VI cofinite/$\|x\|\le 1/n$ case has `min S = ∅` |
| 2 | **Block theorem** (Part VI) | Exhaustive `26` monotone families (`n=1..3`) | Drop upward closure: same `S={{0},{0,1,2}}` $\to$ `K={1}` misses `min S` yet is a critical block | If `∅ ∈ S` (excluded by `NonCircular`), holds vacuously |
| 3 | **`(I2)`** (Part VII) | Exhaustive `729` finite `(g, f)` maps (`|Z|=|Y|=|Y'|=3`) | Drop single-valued fibre: `g(0)=g(1)=0, f(0)=0, f(1)=1` (`unsat` for $\bar{f}$) | **Edge case (`S-I2`):** If `Z=∅, Y'=∅, Y≠∅`, total $\bar{f}: Y \to Y'$ fails; requires $\bar{f}: g[Z] \to Y'$ |
| 4 | **`(I3)`** (Part VII) | Z3 `QF_LRA` check on `M z1 = M z2 => u^T z1 = u^T z2` | Drop kernel inclusion on $\mathbb{R}_{\ge 0}^3$: `z1=(1,0,0), z2=(0,1,1)` (`sat`) | **Bounded `Z={0,1}^2`:** `M=[[1,2]], u=[1,0]` has `ker M ⊈ ker u^T`, yet `(Z-Z) ∩ ker M = {0}` identifies `z_1` (`unsat`) |
| 5 | **`(O1)`** (Part VII) | Z3 universal 3-step invariance on arbitrary 4-node graphs (`unsat`) | Drop step invariance at 1 edge `0→1` (`sat` reachability across `I`) | Invariance on disconnected components does not imply reachability |
| 6 | **`(T2)`** (Part VIII) | Z3 `QF_LRA` universal induction `n=0..4` (`unsat` for bound violation) | Drop Lipschitz bound $\Lambda=1$ via `T(y)=2y` (`e0=1, eps=0, e1=2 > 1`, `sat`) | Implicitly requires $\Lambda \ge 0$, metric triangle inequality, and $0^0=1$ at $n=0$ |
| 7 | **`(CT2)`** (Part XII) | `300` diverse finite nondeterministic `Exec` systems (monotone, `C⊆Φ(C)⇔RetReal`, union=GFP) | Drop `Exec ≠ ∅` (allow deadlock): deadlocked `z0` falsely satisfies `Φ_no_nonempty({z0})` | **Edge case (`S-CT2`):** Requires `dom T ≠ ∅` for nontriviality |
| 8 | **`(FC)`** (Part V) | Z3 `QF_LRA` universal check over finite `C, C'`, arbitrary `w≥0`, `f: C→C'` (`unsat`) | Drop pushforward `w'_K = f_*(w\|_K)` (use uniform `w'` on `C'` with `w=(9,1)`): `0.9 > 0.5` | Strict inequality witness: overlapping failure gives `0.5 < 0.5 + 0.5` |
| 9 | **Derivation 1 + Corollary** (Part XVI) | Claim (`(F1)` $\Rightarrow$ translated signatures) holds unconditionally | Drop `(F1)` $\to$ signature mismatch; **Gap (`S-D1`):** drop `Repl` alignment in Corollary $\to$ `(F1)` holds yet `(K)` fails (`deriv1_corollary_without_Repl_alignment_K = False`) | **Candidate Strengthening:** Corollary must require $j \in \operatorname{Repl}(a) \Leftrightarrow k \in \operatorname{Repl}(\tau(a))$, `PortSet` target alignment, $\partial\lambda(k)=V_j$, and value-domain bijectivity |
| 10 | **Derivation 2** (Part XVI) | Matched `(F1),(F2),(A)` agree on `Ans` and `D` | Drop matched anchors (`k1` vs `k_all` on 2-port causal): agrees on `C`, fails `(K)` (`kind_diff = True`) | Also inherits Derivation 1's `Repl` alignment condition for `(K)` |
| 11 | **Derivation 3 + Corollary** (Part XVI) | Z3 `unsat` on aspect-locked `r^{-1}[r[H]]` | Drop aspect-factoring `r(a,b)` (`sat`); drop **"under fixed boundary"** (`sat` divergence at `b1 ≠ b0`) | Confirms "under a fixed boundary" in Corollary is tight |
| 12 | **Derivation 11** (Part XVI) | Holds when intermediate subsets pass `(F1)` without background leakage | Drop intermediate `{k1, k2}` `(F1)` $\to$ `t' ∘ t` fails singleton `(F1)` on `m12`; **Gap (`S-D11`):** background `k_bg` in `E\|Γ` touching `∂λ'(U)` breaks `t' ∘ t` `(F1)` (`deriv11_bg_interference_comp_F1 = False`) | **Candidate Strengthening:** Require background compatibility (`Sol_{(E\|Γ)\|λ'(U)} = Sol_{E\|λ'(U)}`), $\lambda'(m)\neq\varnothing$, and $(\tau \times \sigma)[C_D] \subseteq C_E$ |

---

## 6. RQ3.5: Bounded Attack A–E Enumerators & Philosophical Dossier

1. **Attack A Enumerator (`run_attack_a_enumerator`, 12 candidate architectures against toy causal $D: x \to y$):**
   - **Loophole 1 — Clause-2-Only Single-Port Answer Echo (`Cand_1port_1_1`):** Collapses $x$, keeps only `ye`, and updates `k1` under `τ(set_x1)` and `τ(break_law)`. Passes `(F1) ∧ (F2) ∧ (A) ∧ Clause2 ∧ NonVacuous`; **blocked solely by Clause 1 of `NonCircular`**, proving Clause 1 cannot be omitted.
   - **Loophole 2 — Constant Dummy Port (`Cand_dummy_port_lump`):** Adds an idle port `de ∈ {0, 1}` fixed at `pi_de(x, y) = 0`. Passes `(F1) ∧ (F2) ∧ (A) ∧ Clause2 ∧ NonVacuous` AND **fools a naive structural Clause 1 test** (`len(q_sub_ports - queried_e_ports) > 0`), because `{de} ≠ ∅`! Applying a **strengthened Clause 1** (`nonq_varies` across `C` and upstream `port_set` edits act on non-queried ports rather than overwriting `q_comps` directly) blocks it (`dummy_port_blocked_by_strengthened_clause1 = True`; see Strengthening `S-NC1`).
   - **Philosophical Candidate — Padded Duplicate Account (`Cand_decomp_padded_dup`):** Adds duplicate `k_law_dup` on `(xe, ye)` anchored to `{claw}` alongside `{kx, klaw}`. Passes **all 5 conjuncts of `(E)`** (`min_supports = [['k_law_dup', 'kx'], ['klaw', 'kx']]`). Notably, an alternative decoy `k_decoy` placed on a separate port `de` (also anchored to `cx`) was **automatically rejected by `(F1)`** on `{k_decoy, klaw}` because port decoupling lost the constraint `de = xe`. Thus `(F1)` blocks decoy-port splits, whereas non-minimal redundant/idle padding passes `(E)` deliberately (allowing Part VI redundant routes) and is isolated only by Part VI $\min \mathsf{S}_{E,p}$.
2. **Attack B Probe:** Local zeroed couplings satisfy `(E)` cleanly, whereas component deletion causes a `2 → 8` relation blowup (`attack_B_parity_deletion_blowup`) on global parity constraints; any non-local absence lacking an explicit coupling slot in $D$ forces coarse `|Γ|=1` global anchoring.
3. **Attack C Enumerator:** Across `9` distinct port/value-labelings (`(0,1)`, `(1,0)`, `("L","R")` × `(0,1)`, `(1,0)`, `("off","on")`), every `Account` and `(K)` equivalence verdict remained `100%` invariant (`attack_C_9_relabel_twins_all_invariant = True`), surfacing zero Attack C counterexamples.
4. **Attack D & E Probes:** Over 16 boolean transports on `C={0..3}, H={0..1}`, unconstrained `T_all` leaves `4` survivors diverging on `C \ H`, while aspect-restricted `T_r` leaves `1` (`attack_D_T_aspect_survivors = 1`), and encoding a `(K1)` target representation inside `H` violates Part IV's non-representation clause. Under Derivation 5 (`D_C`), shifting `C_sens → C_ext` produces distinct closure solutions (`attack_E_D_C_sens_to_ext_distinct = True`), while surfacing a warning that trivial syntactic additions (adding an unexercised/relabelling-only edit to `C`) satisfy `New(D_C)` unless gated by `Attempt` and `NonVacuous` on the resulting question `p'`.

---

## 7. Candidate Strengthenings & Hypothesis Clarifications for CFS

In accordance with [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md), these proposals leave [`claude_fable_semantics.md`](../claude_fable_semantics.md) untouched and are surfaced as explicit formal amendments for author review:

| ID | Target CFS Locus | Observed Formal Gap / Edge Case | Proposed Candidate Strengthening / Clarification | Evidence in Scratch Lab |
|---|---|---|---|---|
| **S-NC1** | Part V, `Non-circular dependence` (Clause 1) | Naive *"component touches a non-queried port"* admits `Cand_dummy_port_lump` (constant dummy port `de=0` where `τ(port_set(x))` overwrites `q_comp`). Also, `E_background` components reading active ports (as in `S1_2comp_bg`) must be visible to the query-mediation path. | Formalize Clause 1 over active + declared-background subnetwork $E\|\Gamma$: (i) the subnetwork computing $V_{\mathcal{Q}}$ connects to at least one non-queried port whose value varies across $C$ under upstream interventions, and (ii) no upstream port-setting edit in $C$ is mapped by $\tau$ solely to a direct rewrite of a queried-port-only component. | `r3_part15_workbench.py` (`Cand_dummy_port_lump`), `r3_deriv10.py` (`S1_2comp_bg`) |
| **S-D1** | Part XVI, `Derivation 1` (Corollary) | `(F1)` + single-component anchor + port-by-port bijection + contract correspondence `(1, composition, PortSet)` does **not** entail `j ∈ Repl(a) ⇔ k ∈ Repl(τ(a))` or matching `PortSet` target sets when no-op replacements or partial value maps occur. | Add explicit Corollary hypotheses: $\partial\lambda(k) = V_j$, $\phi_k$ induces bijections on both footprints $V_j \leftrightarrow V_k$ and full value domains $X_v \leftrightarrow X'_{f(v)}$, and $\alpha = (\tau, \sigma)$ preserves component replacement ($j \in \operatorname{Repl}(a) \Leftrightarrow k \in \operatorname{Repl}(\tau(a))$) and `PortSet` target sets. | `r3_part15_workbench.py` (`t09_deriv1`) |
| **S-D11** | Part IV/XVI, `Derivation 11` & Part V `E\|Γ` | If `E\|Γ` holds a declared background component `k_bg ∉ Γ` touching $\partial\lambda'(U)$, `t: D → E` can satisfy `(F1)` (without `k_bg`) and `(F2)` (with `k_bg`), while `t' ∘ t` fails `(F1)`. Empty anchors $\lambda'(m) = \varnothing$ or mismatched scopes $(\tau \times \sigma)[C_D] \not\subseteq C_E$ likewise break composition. | State explicitly in Derivation 11: (i) every active anchor is nonempty ($\lambda(k) \neq \varnothing$); (ii) any declared background in $E\|\Gamma$ affecting $V_U$ is either absent (`Sol_{(E\|\Gamma)\|U} = Sol_{E\|U}`) or explicitly factored into $\lambda(\lambda'(U))$; and (iii) category morphisms `(D, C_D) → (E, C_E)` require $(\tau \times \sigma)[C_D] \subseteq C_E$. | `r3_part15_workbench.py` (`t12_deriv11_and_bg`) |
| **S-D10** | Part XVI, `Derivation 10` (`(K)` twins & bounded `{0..5}`) | Lumping initial states `(1,1)` vs `(5,0)` inside `k_1, k_2` under a single boundary `b0` destroys `k1 ~ k2` under `(K)` (and bounded `{0..5}` yields unequal in-bounds displacement counts `4 ≠ 6`). | Clarify in Derivation 10 that persistence components `k_1, k_2` encode the symmetric continuity/inertial laws (with contingent initial states in separate `init_i` components or symmetric boundary conditions), and list out-of-bounds transitions explicitly under `NonVacuous` `scope_exclusions`. | `r3_deriv10.py` (`K_lumped_twins_under_single_b0 = False`, `K_factored_twins = True`, `boundary_m6`) |
| **S-I2 / S-CT2** | Part VII `(I2)`, Part VIII `(T2)`, Part XII `(CT2)` | Minor edge-case domain preconditions: `(I2)` total $\bar{f}: Y \to Y'$ fails if `Z=∅, Y'=∅, Y≠∅`; `(CT2)` vacuously passes deadlocked/no-input degenerate tasks if `dom T = ∅`; `(T2)` implicitly assumes $\Lambda \ge 0$ and $0^0 = 1$ at $n=0$. | Restrict $\bar{f}$ in `(I2)` to attainable readings $g[Z] \to Y'$ (or assume $Z \neq \varnothing$); note nontriviality $\operatorname{dom} T \neq \varnothing$ in `(CT1)/(CT2)`; and flag $\Lambda \ge 0$ explicitly in `(T2)`. | `r3_part15_workbench.py` (`t03_I2`, `t06_T2`, `t07_CT2`) |
| **S-AttE** | Part XVI, `Derivation 5` (Attack E) | Trivial syntactic mutations of a contract (e.g., adding a vacuous/relabelling-only edit) alter $D_C$ under $\equiv_\ell$ without posing a non-vacuous question. | Clarify that originative question-finding `(G)` on $D_C$ requires both `New(D_C)` and `NonVacuous` / substantive contrast sensitivity in the constructed target question `p'`. | `r3_part15_workbench.py` (`attack_BCDE_probes`) |

---

## 8. Sources & Verification Reference

All repository inputs (`semantics/claude_fable_semantics.md`, `semantics/audit/01_fidelity_to_semantics.md`, `semantics/audit/03_repo_crosswalk.md`, `research_notes/.../05_infant_core_knowledge.md`, `16_object_files_discrete_indexes.md`) are cited directly. All external scholarly references cited here (`demoura2008z3`, `leslie1998indexing`, `feigenson2003tracking`, `feigenson2004infants`, `feigenson2005limits`, `flombaum2004dynamic`, `kibbe2011infants`, `stavans2019catastrophic`, `piloto2022intuitive`, `margoni2024violation`) have verified Crossref records in [`03_witnesses_and_part_xv_workbench.json`](verification/03_witnesses_and_part_xv_workbench.json).
