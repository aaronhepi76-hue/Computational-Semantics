---
title: "Gap 2 & Gap 5 Normative Specification: Z3 5.5.0 / Clingo 5.8.3 Verification Kernel, Complexity Envelope, and Golden Witness / Refutation Workbench"
created: 2026-12-05
status: verified
method: "LLM-assisted algorithmic and test-suite specification; see ADR-0005"
sources:
  - CLAUDE.md
  - docs/decisions/ADR-0005-semantics-and-harness-mission.md
  - semantics/claude_fable_semantics.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/03_repo_crosswalk.md
  - semantics/research/01_cfs_ir_and_llm_protocol.md
  - semantics/research/02_solver_algorithms_z3_clingo.md
  - semantics/research/03_witnesses_and_part_xv_workbench.md
  - semantics/spec/01_cfs_strengthening_proposals.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
layer: semantics (normative specification; see ADR-0005)
---

# Gap 2 & Gap 5 Normative Specification: Z3 5.5.0 / Clingo 5.8.3 Verification Kernel, Complexity Envelope, and Golden Witness / Refutation Workbench

## 1. Purpose, Runtime Target, Guardrails, and Cross-Spec Mapping

This specification defines the normative **Gap 2 verification kernel** and **Gap 5 golden witness / Part XV refutation workbench** for the *Claude Fable Semantics* (**CFS**, [`claude_fable_semantics.md`](../claude_fable_semantics.md)) under [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md). It consumes typed `CFS-IR` v1.0 payloads specified in [`02_cfs_ir_and_driver_protocol_spec.md`](02_cfs_ir_and_driver_protocol_spec.md) and implements both semantic evaluation modes corresponding to the 12 canonical proposals (`CFS-S01`–`CFS-S12`) in [`01_cfs_strengthening_proposals.md`](01_cfs_strengthening_proposals.md).

### 1.1 Binding Target Runtime & Guardrails

1. **Single-Runtime Verification Core (Slice 1):**
   - `python` `3.12.16`
   - `z3-solver` `5.5.0.0` (`Z3 5.5.0`)
   - `clingo` `5.8.3`
   - `pydantic` `2.14.4` & `jsonschema` `4.26.0` (ingress validation defined in `02_`)
   - `pytest` `9.2.0` & `hypothesis` `6.170.29` (Gap 5 verification runner)
2. **Pre-Audit Zero-Code & Baseline Integrity Guardrails:**
   - **Zero repository production code prior to human audit:** No `src/` or production `.py` package files exist in the repository until `00_`–`03_` pass human review.
   - **Immutable CFS baseline:** [`claude_fable_semantics.md`](../claude_fable_semantics.md) remains byte-for-byte unchanged.
   - **Zero `eval()` / `exec()`:** Compilation from `CFS-IR` (`OrganizationIR`, `ExprDAG`, `RelationSpec`, `TransportIR`, `QuestionIR`) to Z3 ASTs and Clingo ground facts MUST proceed exclusively by closed structural dispatch—never Python `eval()`, `exec()`, or raw SMT-LIB string interpolation.
   - **Strict Marr / Grain Separation:** Computational complexity (`[Marr:C]`) and solver/workbench algorithms (`[Marr:A]`) MUST NOT be conflated with CFS part–whole grain index $\ell$.
   - **External Primitives $\Theta$ and $\mathcal{N}$ (`"unsettled"` Propagation):** The kernel NEVER invents physical occurrence interpretations $\operatorname{Org}_{\ell,\beta}(o)$, histories $(h, \prec_h)$, provenance witnesses, retention records `(CT1)`, active routes, or normative tuples $\mathcal{N}$. Whenever required $\Theta$, $\mathcal{N}$, or declared inputs (`O`, `P`, `scope_exclusions`, `normal_conditions`, graded standard) are missing, `VerdictEnvelope.status` MUST be `"unsettled"` with explicit `unsettled_reasons`.
   - **Semantic Mode Switch (`cfs_semantics_mode`):** Every verification entrypoint accepts `cfs_semantics_mode: Literal["strengthened_v1", "strict_baseline"]` (default `"strengthened_v1"`). Verdicts MUST record active mode and external dependencies in `VerdictEnvelope.given: list[GivenDependency]`.

### 1.2 Kernel-to-MCP & Proposal Crosswalk

| Kernel Module / Function | Caller MCP Tool(s) (`02_`) | Governing Proposals (`01_`) | Core CFS Target |
|---|---|---|---|
| `CompiledOrg` + `validate_static_and_algebra` | `define_organization`, `pose_question` | `CFS-S04`, `CFS-S11` | Part II `(O)`, partial monoid $A$, `PortSet` cylinders, `ScopeLedger` |
| `derive_roles` | `derive_roles`, `define_organization` | `CFS-S04` | Part II `IsInput`, `IsDownstream`, `IsOutput`, `IsObservation` |
| `verify_f1_portfolio` + `extract_minimal_failing_subset` | `check_account`, `check_support` | `CFS-S03`, `CFS-S10`, `CFS-S12` | Part IV $\partial\lambda$, Part V `(F1)` across $\varnothing \neq U \subseteq \Gamma$ |
| `check_f2_and_tau` + `check_query_pullback_and_A` + `QRange` | `check_account`, `pose_question`, `compose_transports` | `CFS-S03`, `CFS-S05`, `CFS-S10` | Part V `(F2)`, $\tau$ hom, `(A)`, `QRange_C(t)` |
| `eval_noncircular` (`NC++` / `strict_baseline`) + `eval_nonvacuous` | `check_account`, `submit_criticism` | `CFS-S01`, `CFS-S04`, `CFS-S07` | Part V `NonCircular`, `NonVacuous`, `(E)`, `(K1)` |
| `strip_labels` + `find_kind_correspondence` + `check_equiv_ell` | `check_account`, `record_construction_witness` | `CFS-S02`, `CFS-S06`, `CFS-S09` | Part II `(K)`, Deriv. 1/8, Part X `(New)`, `RepSet_{<e}`, relay test |
| `clingo_support_engine` + `evaluate_fs` + `TrajectoryBoundT2` | `check_support`, `compose_transports` | `CFS-S03`, `CFS-S08`, `CFS-S09` | Part V `(FS)`/`(FC)`, Part VI `(S)`/`(B)`/`(D)`/`Pres(F)`, `(T2)` |
| `clingo_receipts_k2_k3` | `submit_criticism`, `record_construction_witness` | `CFS-S01`, `CFS-S08` | Part IX open-world receipts, `(K2)`, `(K3)` |
| `GoldenWitnessSuites` (`W1`–`W6`) | Offline `pytest` / CI harness suite | `CFS-S01`–`CFS-S12` | Deriv. 1–11, Parts V–XV, Attacks A–E, 300-trial relabelling |

---

## 2. Deterministic Z3 5.5.0 Compilation, Static Validation, and Role Derivation (`Gap 2`)

### 2.1 Deterministic Multi-Sorted `OrganizationIR` Compilation (`CompiledOrg`)

`CompiledOrg(org: OrganizationIR)` maps every declared port `PortDecl(port_id, sort)` deterministically to typed Z3 constants without dynamic string evaluation (`[Marr:A]`):

| `PortSort` Variant | Static Precondition | Z3 Sort Mapping | Domain Guard `domain_constraint_for_port(v)` |
|---|---|---|---|
| `BoolSort(kind="bool")` | — | `z3.Bool(name)` | `z3.BoolVal(True)` |
| `EnumSort(kind="enum", symbols)` | `len(symbols) >= 1`, unique symbols | `z3_es, consts = z3.EnumSort(f"Sort_{name}", symbols)`; `z3.Const(name, z3_es)` | `z3.BoolVal(True)` (exhaustiveness enforced by Z3 `EnumSort`) |
| `IntRangeSort(kind="int_range", lo, hi)` | `lo <= hi` (cardinality $\ge 1$) | `z3.Int(name)` | `z3.And(v >= lo, v <= hi)` (exact integer arithmetic; avoids BitVec wraparound) |
| `FiniteSetSort(kind="finite_set", universe_size)` | `1 <= universe_size <= 64` | `z3.BitVec(name, universe_size)` | `z3.BoolVal(True)` (every $2^N$ bitmask is a valid subset) |
| `IntSort(kind="int", lower_bound, upper_bound)` | If both bounds non-null: `lower_bound <= upper_bound` | `z3.Int(name)` | Conjunction of `v >= lower_bound` and `v <= upper_bound` (if non-null) |
| `RealSort(kind="real", nonnegative, strictly_positive)` | — | `z3.Real(name)` | `v > 0` if `strictly_positive`, else `v >= 0` if `nonnegative`, else `True` |
| `TupleSort(kind="tuple", field_sorts)` | `len(field_sorts) >= 1` (`ScalarPortSort` items) | Flattened scalar sub-variables `["{port_id}__f0", ..., "{port_id}__f{m-1}"]` | Conjunction of scalar domain guards across `field_sorts` |

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R12; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> Solver names beginning with `__` are reserved for the kernel's own selectors, trackers and fresh copies. A port whose id begins with `__` is given a generated solver name, so no port can denote the same solver constant as an internal name.

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R15; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `CompiledOrg` compiles a private copy of the organization it is given, so later changes to the caller's object do not reach it; a change to the copy itself (`CompiledOrg.org`) is detected by a fingerprint when the object next enters `ensure_shared_context`, `check_identifiability` or `compute_effective_component_ports`, and is refused there with `StaleCompiledOrgError`.

**Normative Flattening Rule for `TupleSort`:** `TupleSort` ports MUST be flattened into scalar Z3 variables `{port_id}__f{idx}` rather than `z3.Datatype` tuples so that `QF_LRA`, `QF_NRA`, and pure-conjunctive `Tactic("qe")` operate directly on arithmetic/boolean scalars without datatype quantifier overhead.

**Zero-`eval()` `ExprDAG` Compilation (`compile_expr`):**
Given `dag: ExprDAG` (validated by Pydantic for `root_idx < len(nodes)` and topological backward references `child_idx < node_idx`), `compile_expr(dag, allowed_ports, env, bound_ints)` evaluates `dag.nodes[0..n-1]` bottom-up into Z3 expressions:
1. **`ExprVar(port_id)`:** If `port_id in bound_ints`, return bound integer `z3.IntVal(c)`. Otherwise verify `port_id in allowed_ports`; if absent, raise `FootprintViolationError` (Part II footprint containment). Return scalar Z3 variable or scalar list (if `TupleSort`).
2. **`ExprConst(val)`:** Dispatch on `GroundVal`: `GroundBool -> BoolVal`, `GroundInt -> IntVal`, `GroundReal(num, den) -> RatVal(num, den)` (`den >= 1`, exact rational arithmetic with zero float drift), `GroundBitSet(elements) -> sum(1 << e)`, `GroundEnum(value) -> ("__enum_lit__", value)` resolved against the sibling operand's `EnumSort` constructor map.
3. **`ExprUnOp` & `ExprBinOp`:**
   - `unop`: `not` (`z3.Not`), `neg` (`-a`), `bv_not` (`~a`).
   - `binop`: Boolean (`and`, `or`, `implies`, `xor`, `iff`), comparison (`eq`, `neq`, `lt`, `le`, `gt`, `ge`; tuple equality/inequality expands elementwise), arithmetic (`add`, `sub`, `mul`, `mod`), bitset (`bv_and`: `l & r`, `bv_or`: `l | r`, `bv_diff`: `l & (~r)`), and membership `in_set(elem, bitvec)`: if `elem` compiles to constant integer `idx`, return `z3.Extract(idx, idx, r) == BitVecVal(1, 1)`; otherwise emit disjunction `Or_{c=0..N-1}(And(elem == c, Extract(c, c, r) == BitVecVal(1, 1)))`.
4. **`ExprIte(cond, then_idx, else_idx)`:** `z3.If(...)`.
5. **`ExprTupleProj(tuple_idx, field_index)`:** `tup[field_index]` (statically range-checked `0 <= field_index < len(field_sorts)`).
6. **`ExprFiniteForAll(bound_var, lo, hi, body_nodes, body_root)`:** Statically bounded ($1 \le \text{hi} - \text{lo} + 1 \le 64$). Unroll at compile time into `z3.And(*[eval(body, bound_ints | {bound_var: IntVal(c)}) for c in range(lo, hi + 1)])`, producing strictly quantifier-free Z3 formulas for downstream `QF_BV`/`SymFiniteRel` solving (verified to compile Derivation 10's $5.01 \times 10^{13}$-tuple sensor space into 5 top-level `ExprDAG` nodes and solve in `411.87 ms` vs infeasible `ExtRel`).

**Effective Relation Compilation & Transcendental Fragment Honesty (`CFS-S11`):**
- `get_effective_rel_spec(comp_id, edit_id, boundary_id)`:
  - If `comp_id not in edits[edit_id].repl`, inherit baseline `(comp_id, identity_edit, boundary_id)` (CFS Part II).
  - Else if `(comp_id, edit_id, boundary_id)` is explicitly defined in `relations`, return it.
  - Else (`comp_id in repl` without explicit override relation, including `EditCompDeleteTag`), return `FullRel` (compiles to `z3.BoolVal(True)` under port domain guards, imposing $\prod_{v \in V_j} X_v$).
- `ExtRel(rows)`: If `rows == []`, return `z3.BoolVal(False)`; else return `Or_{row in rows} And_{pid, gv} eq_port_val(pid, gv)`.
- `SMTRel(fragment, expr)`: Enforce `fragment ∈ {"QF_LIA", "QF_LRA", "QF_NRA", "QF_BV"}`. Transcendental operators (`cot`, `sin`, `cos`, `exp`, `log`) are NOT members of `FlatExprNode`; any claim involving transcendental geometry (e.g., Part VII `s = h cot θ` on `h > 0, 0 < θ < π/2`) MUST supply an explicit order-isomorphic `AlgebraicReparamDecl` (`c = cot θ > 0, s = h * c` in `QF_NRA` `nlsat`) or declare itself outside the exact slice under `(FS)`/`(T2)` approximation (`CFS-S11`).

### 2.2 Static & Algebraic Pre-Solve Verification (`validate_static_and_algebra`)

Before registering an `OrganizationIR` (`define_organization`) or evaluating any downstream query:
1. **Domain Nonemptiness ($X_v \neq \varnothing$):** For every `p in org.ports`, run `s = z3.Solver(); s.add(domain_constraint_for_port(p.port_id)); assert s.check() == z3.sat`. Any `unsat` domain rejects the organization immediately.
2. **Partial Monoid Axioms (`identity_edit` & `compose_table`):**
   - Enforce `edits[identity_edit].repl == []`.
   - Enforce `1 ∘ a = a` and `a ∘ 1 = a` whenever present in `compose_table` (and implicitly defined otherwise).
   - Exhaustively check **Kleene partial associativity** across all triples `(a3, a2, a1) ∈ A^3`: whenever `c32 := comp(a3, a2)` and `c21 := comp(a2, a1)` are both defined, `comp(c32, a1)` MUST be defined iff `comp(a3, c21)` is defined, and when defined they MUST be equal.
3. **`EditPortSetTag` Pure-Cylinder Z3 Check (`CFS-S04`):**
   For every edit `e` with `isinstance(e.edit_tag, EditPortSetTag)` (and each `EditPortSetTag` sub-tag inside `EditCompositeTag` checking single-component assignment compatibility):
   - For standalone `EditPortSetTag(port_id=v, assigned_comp_id=j, target_values=S_v)`: verify `e.repl == [j]` and `v ∈ V_j`.
   - For every `b ∈ org.boundaries`, prove in Z3 that $L_j(e, b)$ is a **pure cylinder over `v`** (it replaces `j` rather than conjoining an equation onto incompatible constraints over $V_j \setminus \{v\}$):
     $$\text{fp\_dom}(V_j) \land \bigl(L_j(e, b) \neq \bigvee_{tv \in S_v} (v = tv)\bigr) \quad \text{is } \mathbf{unsat}.$$
4. **Boundary-Baseline Closure (`CFS-S04`):** Under `cfs_semantics_mode = "strengthened_v1"`, validate for any contract $C$ passed to `derive_roles`, `pose_question`, or `check_account` that $\forall (a, b) \in C,\ (1, b) \in C$. Under `"strict_baseline"`, if $(1, b) \notin C$ for some $(a, b) \in C$, emit warning `NON_CONTRACT_BASELINE_READ` and evaluate baseline comparisons against `D` at $(1, b)$.

### 2.3 Interventional `derive_roles` Engine (`CFS-S04`)

`derive_roles(co: CompiledOrg, contract_pairs, masking_mode=...)` computes all four Part II predicates purely from `OrganizationIR` and `C` without human role tags:

**Projection Equivalence Primitive `projections_equal(co, ports, phi1, phi2, extra_slice=None, max_qf_proj_enum=64)`:**
1. Let `p1 = And(phi1, extra_slice)` (if provided) and `p2 = And(phi2, extra_slice)`.
2. Run bidirectional quantifier-free AllSAT projection containment (`qf_subset(src, dst)`): iteratively query `s_src.check()`, extract model values `vals` on `proj_vars(ports)`, test `And(dst, proj_vars == vals)` for `sat` (returning `False` immediately on mismatch), and add blocking clause `Not(proj_vars == vals)` up to `max_qf_proj_enum = 64` distinct points.
3. If both directions exhaust $\le 64$ distinct points and agree, return `True`. Otherwise (continuous `QF_LRA`/`QF_NRA` or large discrete sets), execute exact bidirectional Z3 `ForAll` check over fresh target variables `env1`, `env2`.

**Exact Predicates:**
1. **`IsInput(v, A)`:** `True` iff $\exists e \in A$ with `EditPortSetTag` setting `v` alone (`e.repl == [assigned_comp_id]`).
2. **`IsDownstream(w, u, C)`:** (`w ≠ u`)
   - *Clause 2:* $C$ contains at least one `(a_w, b)` setting `w` without setting `u` (`w ∈ edit_sets_ports(a_w) ∧ u ∉ edit_sets_ports(a_w)`), AND for every such `(a_w, b) ∈ C`, `projections_equal(co, [u], sol(a_w, b), sol(1, b))` is `True`.
   - *Clause 1 (unmasked):* Some `(a_u, b) ∈ C` setting **`u` alone** (`isinstance(a_u.edit_tag, EditPortSetTag)` with `port_id == u` — composite multi-port edits `{u, u'}` MUST NOT trigger unmasked Clause 1) satisfies `not projections_equal(co, [w], sol(a_u, b), sol(1, b))`.
   - *Clause 1 (masking proviso — `cfs_semantics_mode` switch):*
     - In **`strengthened_v1`** (default `masking_mode="interventional"`): if unmasked Clause 1 fails, search for a single-port masking edit `(a_m, b) ∈ C` setting `m ∉ {u, w}` such that: (i) `projections_equal(co, [m], sol(a_u, b), sol(1, b))` holds (leaving `m`'s marginal values unchanged); (ii) `comp_edit := compose(a_u, a_m)` (or `compose(a_m, a_u)`) is defined and `(comp_edit, b) ∈ C`; and (iii) `not projections_equal(co, [w], sol(comp_edit, b), sol(a_m, b))`. Because intervening via `a_m` cuts incoming causal edges into `m`, this avoids Berkson-paradox collider bias (verified on XOR Gate `w = u ⊕ u'` and Collider Trap `u' = u ⊕ v, w = v`).
     - In **`strict_baseline`** (`masking_mode="slice"`, selectable explicitly for ablation): search port `m ∉ {u, w}` with unchanged marginal `projections_equal(co, [m], sol(a_u, b), sol(1, b))`, sample `c` from `sol(1, b)`, and test `not projections_equal(co, [w], sol(a_u, b), sol(1, b), extra_slice=(m == c))`, emitting `OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK` (admits collider false positives when `m` is downstream of `u`).
   - *Diagnostic Output:* Also return `downstream_clause1_only` recording pairs `(w, u)` passing Clause 1 where `C` contains no `PortSet` edit for `w` (e.g., `(occ_2, p1_0)` in Derivation 10 Variant A, Audit 01 `M12`).
3. **`IsOutput(w, j, C)`:** `assigns(j, w)` (witnessed by `EditPortSetTag(port_id=w, assigned_comp_id=j)` with `Repl == [j]`), `|V_j| >= 2`, and `∀ u ∈ V_j \ {w}, IsDownstream(w, u, C)`.
4. **`IsObservation(v, u, C, A)`:** `IsDownstream(v, u, C)` AND $\exists a_r \in A$ (`EditReportingTag` with `reported_port_id == v`, `source_port_id == u`) and $b \in B$ such that `projections_equal(co, [u], sol(a_r, b), sol(1, b))` and `not projections_equal(co, [v], sol(a_r, b), sol(1, b))`.

---

## 3. 4-Stage Hybrid `(F1)` Solver Portfolio & Counterexample Extraction (`Gap 2`)

### 3.1 Exposure Completeness Gate (`check_exposure_completeness`, `CFS-S03`)

Prior to any `(F1)` check on candidate `(E, p, t, Γ)`:
1. Verify every active anchor is nonempty: `∀ k ∈ Γ, len(lam[k]) >= 1` (`CFS-S03`).
2. Verify every target port `w ∈ V_k` reads only ports exposed by `k`'s anchor: `src(w) ⊆ ∂λ(k)`.
3. Verify anchor boundary closure: every port of $D$ shared between `λ(k)` and `J_D \ λ(k)` lies in `∂λ(k)`.

Failure of (1)–(3) immediately halts evaluation with `VerdictEnvelope(status="refuted", counterexample=ExposureDefect(kind="exposure_defect", model_comp=..., target_port=..., offending_source_ports=..., reason=...))`.

### 3.2 Background Scoping (`subnetwork_background` vs `assembly_background`) & Connected-Cluster Factorization (`Lemma 1`, `Theorem 1`, `CFS-S03`, `CFS-S12`)

To resolve background scoping soundly across both internal `E|U` couplings (`W4-08` `bg_cex`) and unanchored assembly context/input/readout background (`W1-04a` `S1_2comp_bg`, `W4-02`, `W4-03`, `W6-T12` `t12_deriv11_and_bg`), `CandidateAccountIR` partitions background components disjointly into:

1. **`subnetwork_background` ($B_{\text{sub}} \subseteq J_E \setminus \Gamma$):** Internal background constraints fixed inside **subset** joins `Sol_{E|U}` whenever $V_U \cap V_{\text{sub}} \neq \varnothing$ (e.g., $L_{\text{bg}}(w_1, w_2) \equiv (w_1 = w_2)$ in `W4-08` `bg_cex`):
   - Under `cfs_semantics_mode = "strengthened_v1"`: every component in $B_{\text{sub}}$ whose footprint intersects $V_U$ is enforced inside `Sol_{E|U}` for every $\varnothing \neq U \subseteq \Gamma$ (including singletons). Whenever $B_{\text{sub}}$ touches $V_\Gamma$ (`has_subnetwork_background_coupling`), Stage 1's folded forward check across all $\varnothing \neq U \subseteq \Gamma$ is **mandatory** (`CFS-S03`), preventing multi-port coupling $L_{\text{bg}}(w_1, w_2)$ from breaking singleton-to-subset forward soundness as in `bg_cex`.
   - Under `cfs_semantics_mode = "strict_baseline"`: singletons evaluate $L_k$ per CFS Part V line 307 (`include_bg_on_singleton=False`), while Stage 1 folded forward check runs across $|U| \ge 2$ and exposes `bg_cex` on pairs.
2. **`assembly_background` ($B_{\text{asm}} \subseteq J_E \setminus \Gamma$, disjoint from $B_{\text{sub}}$):** Unanchored context, initial-state, or sensor-readout components held fixed at the full assembly `E|Γ` (for `(F2)`, `(A)`, and `NC-bg`, as in `S1_2comp_bg`'s `s_init_*`/`s_occ_mask`/`k_sens_*`, `W4-02`/`W4-03`'s `kx`, and `W6-T12`'s `k_bg`), and **omitted** from subset `(F1)` joins `Sol_{E|U}`. Thus `(F1)` evaluates `Sol^{pure}_{E|U}` joined only with intersecting $B_{\text{sub}}$ components, while `compose_transports` explicitly enforces Derivation 11 background compatibility $\operatorname{Sol}_{(E|\Gamma)|\lambda'(U)} = \operatorname{Sol}_{E|\lambda'(U)}$ on $\partial\lambda'(U)$ (`CFS-S03`).

- **Cluster Dependency Graph $G_\Gamma$ (`Theorem 1`, `CFS-S12`):** Construct undirected graph $G_\Gamma = (\Gamma, E_\Gamma)$ with edge $(k_1, k_2) \in E_\Gamma$ whenever any of the following four conditions holds:
  1. $V_{k_1} \cap V_{k_2} \neq \varnothing$ (shared model ports in $E$);
  2. $\lambda(k_1) \cap \lambda(k_2) \neq \varnothing$ (overlapping anchor components in $D$);
  3. $V_{\lambda(k_1)} \cap V_{\lambda(k_2)} \neq \varnothing$ (shared target ports inside anchors);
  4. A `subnetwork_background` component $k_{\text{sub}} \in B_{\text{sub}}$ has footprint intersecting both $V_{k_1}$ and $V_{k_2}$. (Note: `assembly_background` $B_{\text{asm}}$ does not join `(F1)` subsets and therefore adds no coupling edges in $G_\Gamma$.)
- **Empty-Solution Masking Prevention:** By **Theorem 1**, `(F1)` holds for all $\varnothing \neq U \subseteq \Gamma$ iff it holds for every $\varnothing \neq U_r \subseteq C_r$ inside each connected cluster $C_r$ of $G_\Gamma$. The kernel MUST check each cluster $C_r$ independently and MUST NEVER collapse disjoint clusters into a single cross-cluster equality test (because $\varnothing \times P_{U_2} = \varnothing = \varnothing \times Q_{U_2}$ would mask failure on $C_2$, as verified in `empty_mask_edge_case`).

### 3.3 Normative 4-Stage Hybrid `(F1)` Solver Portfolio (`verify_f1_portfolio`)

All four stages share configurable budget defaults `per_call_timeout_ms = 3000` and `per_loop_timeout_ms = 5000`. Any `z3.unknown` result or remaining-budget exhaustion $\le 0$ MUST terminate cleanly and emit `VerdictEnvelope(status="timeout")`.

For each pair $(a, b) \in C$:

1. **Stage 1 — Quantifier-Free Folded Forward Inclusion Sweep (`_check_all_forward_folded`):**
   - Construct one quantifier-free Z3 formula over $z \in X_D$ and Boolean selectors $\{s_k\}_{k \in \Gamma}$ asserting (with $L'_{\text{sub}}$ ranging over $B_{\text{sub}}$ only):
     $$\bigvee_{k \in \Gamma} s_k \;\land\; \operatorname{dom}_D(z) \;\land\; \bigwedge_{k \in \Gamma}\Bigl(s_k \Rightarrow \bigwedge_{j \in \lambda(k)} L_j(z, a, b)\Bigr) \;\land\; \Bigl(\neg \operatorname{dom}_E(\pi(z)) \;\lor\; \bigvee_{k \in \Gamma} (s_k \land \neg L'_k(\pi(z), \tau(a), \sigma(b))) \;\lor\; (\text{sub\_bg\_active} \land \neg L'_{\text{sub}}(\pi(z), \tau(a), \sigma(b)))\Bigr).$$
   - Run `Solver.check()` with `timeout = min(per_call_timeout_ms, remaining_ms)`.
   - On `sat`, extract `u_fwd = [k for k in gamma if is_true(m[s_k])]` and `z` witness, call `extract_minimal_failing_subset`, and return `VerdictEnvelope(status="refuted", counterexample=F1Counterexample(kind="f1_counterexample", subset_U=U*, raw_subset=u_fwd, edit_id=a, boundary_id=b, direction="forward", y_witness=..., z_witness=...))`.
   - On `unsat`, forward inclusion $P_U(a, b) \subseteq Q_U(a, b)$ is certified for **all** $2^{|\Gamma|}-1$ subsets simultaneously; subsequent stages skip forward checks and test **backward liftability only**.

2. **Stage 2 — Connected-Cluster Decomposition (`connected_clusters`):**
   - Partition $\Gamma = C_1 \sqcup \dots \sqcup C_m$ using $G_\Gamma$. For decoupled workloads (`|C_r| <= 2` across 5 clusters at `|Γ|=10`), Stage 2 + Stage 3 resolves exact `(F1)` in `~136 ms` (vs `>5043 ms` unfactored).

3. **Stage 3 — Deterministic Breadth-First `|U_r| <= 2` Sweep:**
   - Within each cluster $C_r$ (sorted lexicographically), iterate `size in (1, 2)` and every combination $U_r \subseteq C_r$ of cardinality `size` in deterministic lexicographic order, calling `check_f1_single_subset` (backward check only since Stage 1 passed).
   - Dispatch per-subset backward solver by domain fragment:
     - **Finite (`Bool`, `Enum`, `IntRange`, `FiniteSet`):** `z3.Solver()` with `sb.set("mbqi", True)` over `Exists y in Sol_{E|U_r}, ForAll z_lam: Sol_{lam(U_r)} => phi_U(z) != y`.
     - **Continuous linear (`QF_LRA`):** Pure-conjunctive existential projection `g = Goal(); g.add(Exists(z_lam, And(sol_d, phi_eq))); proj_formula = Or(*[And(*sg) for sg in Tactic("qe")(g)])`, followed by QF `Solver()` checking `And(sol_e, Not(proj_formula))`. Boolean selectors MUST remain absent from `Tactic("qe")`.
     - **`QF_LIA` / `QF_NRA`:** `sb = z3.Solver()` (`nlsat`/Presburger) with `ForAll` under `timeout = rem_ms`, returning `"timeout"` on `unknown`.
   - Stage 3 deterministically catches small multi-component failures such as `{k0, k1}` in `<120 ms` up to `|Γ|=10` (`finite_coupled_fail`: `119.962 ms`, `qf_lra_coupled_fail`: `103.111 ms`), eliminating unguided `cegar_qe` outer-model search variance (`218.210 ms / 8 iters` vs `>5007 ms / 233 iters`).

4. **Stage 4 — Domain-Dispatched Exact Certification for Clusters with `|C_r| >= 3`:**
   After Stage 3 clears all subsets of size $\le 2$, dispatch each remaining cluster $C_r$ (`|C_r| >= 3`) by domain:
   - **Coupled Finite Clusters (`|C_r| >= 3`):** Execute selector-folded `alg_selector_folded(mode="mbqi")` with cardinality lower bound `PbGe([(s[k], 1) for k in C_r], 3)` (`smt.mbqi=True`, `timeout = min(per_call_timeout_ms, rem_ms)`). Verified fast up to `|Γ|=8` (`1067.207 ms` vs `>5010 ms` per-subset). *Never* invoke `folded_qe` (`Then("qe", "smt")` on selector-guarded formulas), which chokes on modular/Presburger arithmetic by `|Γ|=3` (`TIMEOUT(>3006ms)`).
   - **Coupled `QF_LRA` Clusters (`|C_r| >= 3`):** Execute pure-conjunctive `per_subset_qe` (`|C_r| <= 6`, `1136.160 ms`) or **Maximal-Grow `cegar_qe`** (`domain_kind="lra"`):
     1. Outer quantifier-free `Solver` proposes `(U*, y*)` satisfying active `L'_k` and `PbGe(s, 3)`.
     2. When `subnetwork_background` is empty (`b_sub_fn is None`), greedily grow `U*` to maximal satisfied set `U_max(y*)` by testing `L'_k(y*)` per `k ∈ C_r \ U*`.
     3. Inner quantifier-free `Solver` tests $\exists z_{\lambda(U^*)},\ \operatorname{Sol}_{\lambda(U^*)}(a,b) \land \phi_{U^*}(z) = y^*|_{V_{U^*}}$. On `unsat`, extract minimal subset via Stage 3/4 shrinking and return `Refuted`.
     4. On `sat`, run **pure-conjunctive** `Tactic("qe")` on `Exists(z_lam, And(sol_lam_U*, phi_U*(z) == y))` to obtain exact polyhedron $P_{U^*}(y)$ (keeping all selectors `s_k` outside `qe`!) and add blocking clause $\bigl(\bigvee_{k \in C_r \setminus U^*} s_k\bigr) \lor \neg P_{U^*}(y)$ to the outer solver.
   - **Coupled `QF_LIA` / `QF_NRA` Clusters (`|C_r| >= 3`):** Execute breadth-first `per_subset` under `per_loop_timeout_ms`, cleanly emitting `"timeout"` if exhausted.

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R11; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `check_dual_metamorphic` (an `(F1)` cross-check of two formalisations through a glossary) compares only the components its glossary names. When a component of either organization is not named, the result is `"unsettled"`, with one `unsettled_reasons` entry per such component; every result lists in `details_json` the glossary's component pairs (`compared_components`), the components the glossary does not name (`uncompared_components`, those of the first organization then those of the second) and the contract pairs (`compared_pairs`).

### 3.4 Cardinality-Minimal Counterexample Extraction (`extract_minimal_failing_subset`)

Whenever any stage surfaces a failing subset `U_raw` (for direction `"forward"` or `"backward"`):
1. **Greedy drop pass:** Iteratively drop one element `cur[:idx] + cur[idx+1:]` and test `check_f1_single_subset` until no single removal still fails.
2. **Exact cardinality-minimality pass:** For `size in range(1, len(cur))` in increasing cardinality, test combinations of `U_raw` of size `size`; the first failing combination is returned as cardinality-minimal `U*` inside `F1Counterexample(kind="f1_counterexample", subset_U=U*, raw_subset=U_raw, edit_id=a, boundary_id=b, direction=dir, y_witness=..., z_witness=...)`.

---

## 4. `(F2)` + Partial-Monoid `τ`, `(A)` Pullback Check, Unified `NC++`, and `NonVacuous`

### 4.1 Global Fidelity `(F2)` and Partial-Monoid `τ` Homomorphism (`check_f2_and_tau`)

1. **Identity Preservation:** Verify `tau[D.identity_edit] == E.identity_edit` (failure yields `F2TauCounterexample(kind="f2_tau_counterexample", defect_kind="tau_identity", ...)`).
2. **Partial Monoid Homomorphism:** For every pair `(a2, a1)` in `D.compose_table` such that `a2 ∈ A_C`, `a1 ∈ A_C`, and `comp := D.compose[(a2, a1)] ∈ A_C`:
   - Require `(tau[a2], tau[a1])` to be defined in `E.compose_table` (`E.identity_edit` handled implicitly), AND `E.compose[(tau[a2], tau[a1])] == tau[comp]` (Part V `(F2)` & Audit 01 `M8`). Failure yields `F2TauCounterexample(kind="f2_tau_counterexample", defect_kind="tau_homomorphism", edit_id=a2, second_edit_id=a1, boundary_id="", witness_vals=[])`.
3. **Whole-Target Bidirectional Equality ($\pi[\operatorname{Sol}_D(a,b)] = \operatorname{Sol}_{E|\Gamma}(\tau(a),\sigma(b))$):**
   For every `(a, b) ∈ C`:
   - Assemble `sol_d` over **all** `j ∈ J_D` (explicitly including unanchored components $J_D \setminus \lambda(\Gamma)$!) and `sol_e` over **all** `k ∈ Γ ∪ subnetwork_background ∪ assembly_background` in `E`.
   - *Forward:* Assert `And(sol_d, Not(sol_e_under_pi))` (`timeout = per_call_timeout_ms`); `sat` returns `F2TauCounterexample(kind="f2_tau_counterexample", defect_kind="f2_forward", edit_id=a, boundary_id=b, second_edit_id=None, witness_vals=...)`.
   - *Backward:* Assert `And(sol_e, ForAll(all_d_vars, Implies(sol_d, Not(And_{w ∈ V_E} y_w == pi_w(z)))))` (`mbqi=True` or `Tactic("qe")` on `QF_LRA`); `sat` returns `F2TauCounterexample(kind="f2_tau_counterexample", defect_kind="f2_backward", edit_id=a, boundary_id=b, second_edit_id=None, witness_vals=...)`.

### 4.2 Question Fidelity `(A)` Pullback Factorization (`ker π ⊆ ker ψ_Q`) & `QRange_C(t)` (`CFS-S05`)

For question $p = (D, C, b_0, \mathcal{Q}, O_p, \rho_p)$ with closed 5-variant `QueryAST` (`QProd`, `QId`, `QObs`, `QRule`, `QPurposeAR`):
1. **Respect Validation (`infer_respect`):** Confirm `query` matches `C` (e.g., `QProd` rejects contracts lacking upstream/mechanism variation on `D`, catching Part V's reversed shadow `QProd(["h"])` on `C_id` as `respect="misposed"` with `QueryPushforwardCounterexample(kind="query_pushforward_cex", defect_kind="misposed_respect", ...)`).
2. **Pullback Factorization Gate (`ker π ⊆ ker ψ_Q`, `CFS-S05`):**
   Let $\psi_{\mathcal{Q}} : X_D \to Y_{\text{obs}}$ be the state observable or quotient partition evaluated by $\mathcal{Q}$ (identity on `target_ports` for unquotiented `QProd`, `partition_map` quotient label, `feature_expr` / observation fibre indicator for `QId`, step reachability endpoints/invariant for `QObs`, `(state_ports, status_ports)` for `QRule`, `(act, ctx, goal_pred)` for `QPurposeAR`).
   - Under `cfs_semantics_mode = "strengthened_v1"`: check in Z3 (or finite lookup when `PortMapEntry.value_map` is finite) that
     $$\forall z, z' \in X_D,\quad \pi(z) = \pi(z') \implies \psi_{\mathcal{Q}}(z) = \psi_{\mathcal{Q}}(z'),$$
     i.e., `And(dom_D(z), dom_D(z'), pi(z) == pi(z'), psi_Q(z) != psi_Q(z'))` is **`unsat`** (requiring port-wise injectivity of $\pi$ on queried raw ports, while permitting coarsenings on quotient-measurable partitions). Violation returns `VerdictEnvelope(status="refuted", counterexample=QueryPushforwardCounterexample(kind="query_pushforward_cex", defect_kind="factorization_collapse", edit_id=None, boundary_id=None, z1_witness=..., z2_witness=..., pi_val=..., psi_z1=..., psi_z2=...))`.
   - Under `cfs_semantics_mode = "strict_baseline"`: for raw port queries without `partition_map`, require port-wise correspondence on queried ports; for partitioned queries, induce $\psi_{\mathcal{Q}_E}$ when $\ker \pi \subseteq \ker \psi_{\mathcal{Q}}$ holds and flag collapse explicitly otherwise.
3. **Contract-Wide Answer Equality (`(A)`):** Using the uniquely induced $\mathcal{Q}_E$ (with $\psi_{\mathcal{Q}} = \psi_{\mathcal{Q}_E} \circ \pi$), evaluate $\operatorname{Ans}_{E|\Gamma}(\tau(a), \sigma(b))$ and verify exact equality with $\operatorname{Ans}_p(a, b)$ across every $(a, b) \in C$ (mismatch emits `QueryPushforwardCounterexample(kind="query_pushforward_cex", defect_kind="answer_mismatch", ...)`).
4. **`QRange_C(t)` Computation:** Given a finite partition lattice over `D`'s queried port domain (e.g., all $B_3 = 5$ set partitions of $\{0,1,2\}$), `compute_qrange(D, E, t, C, lattice)` returns the subset of queries passing both $\ker \pi \subseteq \ker \psi_{\mathcal{Q}}$ and `(A)` across $C$.

### 4.3 Unified `NC++` (`NonCircular`) & `NonVacuous` (`CFS-S01`, `CFS-S04`, `CFS-S07`)

`eval_noncircular(cand: CandidateAccountIR, mode: Literal["strengthened_v1", "strict_baseline"])` evaluates every subquery factor $(V_{\mathcal{Q}, i}, \mathcal{Q}_i)$ of $\mathcal{Q}$ (handling multi-port conjunctions like `(q, bell)` factor-by-factor so a genuine factor cannot shield a circular factor):

**Factor attribution rule (`NC-F`).** The clauses below use the following definitions. *Query factor:* a connected part of $E|\Gamma$ (components of $\Gamma$, `subnetwork_background` and `assembly_background` that share ports, directly or through other components) that contains at least one queried port; an "independent query factor" $(V_{\mathcal{Q}, i}, \mathcal{Q}_i)$ is a query factor in this sense. *Factor-restricted edit:* when the check examines factor $i$ under an edit, the components of factor $i$ take the relations the edit gives them, and every other component keeps the relation it has under the identity edit. *Answer change (clauses `NC-2b'` and `NC-3`):* factor $i$ counts as changing the answer under $(a, b)$ when the answer to the whole question on the model under the factor-restricted edit differs from the answer on the unedited model at the same boundary; this is what $\operatorname{Ans}_{E|\Gamma, i}(\tau(a), \sigma(b)) \neq \operatorname{Ans}_{E|\Gamma, i}(\tau(1), \sigma(b))$ means below. *Restating component (`Clamp`):* component $k$ of factor $i$ restates the answer when the whole question, asked of the model in which factor $i$ is replaced by $k$ alone (with the `subnetwork_background` components connected to $k$ through shared ports, directly or through other `subnetwork_background` components) and everything outside factor $i$ is kept, already gives the target's baseline answer. Everything else in this section (`NC-1`, `NC-2a`, the auxiliary-port clause, the upstream port-set clause, the definition of `touches_only_clamps`, and `"strict_baseline"`) is unchanged. Limit: "restating" is judged against the target's baseline answer, so on a model that already fails question fidelity `(A)` at the baseline a standalone `eval_noncircular` call can miss a restating component; the complete account check still refutes such a model through `(A)` and `(F2)`. Amended 2026-12-08 (rule `NC-F`, approved by the owner on 2026-12-08; the background of a restating component was corrected to the connected reading on 2026-12-08 after review).

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R1; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> **Semantic re-check (`check_semantic_noncircularity`).** This describes code added in commits `d5ce748` and `d775163`. After `eval_noncircular` has certified in `"strengthened_v1"`, `check_account` asks, for every component of $\Gamma$, `subnetwork_background` and `assembly_background`, which ports of its footprint its relation depends on: port $p$ is *effective* when, at some pair of $P$ = the images of the contract pairs under $(\tau, \sigma)$ together with the model's identity pair at $\sigma(b_0)$, two valuations of the footprint within the port domains that differ only at $p$ are such that one satisfies the relation and the other does not. A component with no effective port whose relation is the full relation at every pair of $P$ is *tautological*. Tautological components are removed (from the model, $\Gamma$, both backgrounds and $\lambda$); a component with at least one effective port has its footprint cut to its effective ports and its relations projected onto them, except as stated in the next sentence; a component with no effective port that is not tautological is left as it is. *Exception for identification queries (in the code at `d775163`; whether it stays is open under repair R3):* for a `QId` question, a component keeps the feature ports of its declared footprint when its effective ports are all observation-only ports of $E$ (ports whose $\pi$-sources include an observation port and no free variable of the feature expression), no $\tau(a)$ with $a \neq 1$ and $(a, b) \in C$ replaces it, its footprint contains a feature port of $E$ (a port whose $\pi$-sources include a free variable of the feature expression), and its relation at every pair of $P$ equals its relation at the identity pair (at `d775163` a comparison the solver does not decide counted as unequal; from repair R1 it gives the timeout described below). The only repository test known to depend on this exception (measured 2026-12-15) is the `d_univ` case of `test_t1_2b_qid_identified_bool_f04_regression`, an identification account whose constant observation channel is padded with the feature. Edits are adapted (a removed component leaves $\operatorname{Repl}$, an edit left replacing nothing becomes a no-op, a port-setting or reporting tag whose port was cut becomes a relation replacement). If nothing was removed or cut, the first verdict stands. If every component of $\Gamma$ was removed, `NonCircular` is refuted at `NC-2b` with `factor_comps` $= \Gamma$ and `clamping_comps` the removed components of $\Gamma$ (at `d775163` this branch raised a validation error; repair R4 fixes it). Otherwise `eval_noncircular` runs again on the trimmed model, in `"strengthened_v1"`, and its verdict replaces the first when it is not `"certified"`. From repair R1: when the solver cannot decide whether a port is effective, whether a component is tautological, or the comparison of the exception for identification queries (an `unknown` result, including the per-call time limit), the re-check returns `"timeout"` with `TimeoutDiagnostic.stage = "nc_semantic_recheck"`; it never keeps the untrimmed footprint and certifies. When a component's relation is unstated at a pair of $P$, the re-check returns `"unsettled"` and lists the unstated triples.

- **Mode `"strengthened_v1"` (`NC++`, merging `R2-S2` + `S-NC1` -> `CFS-S01`):**
  1. **`NC-bg` + `NC-1` (Query-Connected Subnetwork Isolation Including Declared Background):** Build the port-incidence graph over `Γ ∪ subnetwork_background ∪ assembly_background` (`NC-bg`) in `E`. Let `(comp_net_i, ports_net_i)` be the union of connected components whose ports intersect $V_{\mathcal{Q}, i}$, and let $\Gamma_{\mathcal{Q}, i} = \text{comp\_net}_i \cap \Gamma$. Require $\Gamma_{\mathcal{Q}, i} \neq \varnothing$ (`NonCircularityDefect(kind="non_circularity_defect", failed_clause="NC-1", ...)`). (Isolates disconnected decoys like `k_bell` in `"bell beside tide"`, while keeping `assembly_background`/`subnetwork_background` components such as `k_sens`/`s_init` visible on the mediation path!)
  2. **`NC-2a` (No Unanalysed Boundary Copy):** Verify `V_{Q,i} ∩ set(cand.boundary_ans_ports_e) == set()` (no queried port reads directly off an unanalysed boundary slot fixed by $\sigma(b)$; failure yields `NonCircularityDefect(failed_clause="NC-2a", ...)`).
  3. **`NC-2b'` (Upstream Non-Clamping Mediation & Non-Constant Non-Queried Port; maps to `NonCircularityDefect(failed_clause="NC-2b", ...)` in `02_`):**
     - Compute baseline answer $\operatorname{Ans}_{\text{base}, i} = \operatorname{Ans}_{p, i}(1, b_0)$ and identify standalone answer-clamping components evaluated via the induced query $\mathcal{Q}_{E, i}$:
       $$\operatorname{Clamp}(\Gamma_{\mathcal{Q}, i}) = \bigl\{k \in \Gamma_{\mathcal{Q}, i} : \operatorname{Ans}_{E|\{k\}, i}(\tau(1), \sigma(b_0)) = \operatorname{Ans}_{\text{base}, i}\bigr\}.$$
     - Let $V_{\text{aux}, i} = \text{ports\_net}_i \setminus V_{\mathcal{Q}, i}$. Require $V_{\text{aux}, i} \neq \varnothing$ AND require via Z3 that at least one non-queried port $p \in V_{\text{aux}, i}$ takes at least two distinct values across `(a, b) ∈ C` in `Sol_{E|Γ}` (`proj_p(Sol_{E|Γ})` varies across `C`, blocking `Cand_dummy_port_lump` where constant `de = 0`).
     - Require at least one pair `(a, b) ∈ C` with `(1, b) ∈ C` (where `a` does not set $V_{\mathcal{Q}, D}$ and `τ(a)` does not set $V_{\mathcal{Q}, i}$) such that $\operatorname{Ans}_{E|\Gamma, i}(\tau(a), \sigma(b)) \neq \operatorname{Ans}_{E|\Gamma, i}(\tau(1), \sigma(b))$ (as defined by `NC-F`) AND `not touches_only_clamps(τ(a))`, where `touches_only_clamps` holds when $\operatorname{Repl}(\tau(a)) \cap \Gamma_{\mathcal{Q}, i} \neq \varnothing$, $\operatorname{Repl}(\tau(a)) \cap \Gamma_{\mathcal{Q}, i} \subseteq \operatorname{Clamp}(\Gamma_{\mathcal{Q}, i})$, and `τ(a)` does not act via an upstream `EditPortSetTag` on any non-queried port (`port_set` is `None` or sets only ports in $V_{\mathcal{Q}, i}$).
     - Enforce that no upstream `EditPortSetTag` on $D$ in $C$ is mapped by $\tau$ solely to replacing queried-only components (`footprint ⊆ V_{Q, i}`) without acting on any non-queried component in `comp_net_i` (including declared `assembly_background`/`subnetwork_background`) (`Cand_1port_1_1` & `Cand_dummy_port_lump` immunity).
  4. **`NC-3` (Interventional Block-Removal Witness Inside $\Gamma_{\mathcal{Q}, i}$):** Require $\exists (a, b) \in C$ with $(1, b) \in C$ such that $\operatorname{Repl}(\tau(a)) \cap \Gamma_{\mathcal{Q}, i} \neq \varnothing$, `τ(a)` does not set $V_{\mathcal{Q}, i}$, `a` does not set $V_{\mathcal{Q}, D}$, and $\operatorname{Ans}_{E|\Gamma, i}(\tau(a), \sigma(b)) \neq \operatorname{Ans}_{E|\Gamma, i}(\tau(1), \sigma(b))$ (as defined by `NC-F`) (`NonCircularityDefect(failed_clause="NC-3", ...)`).

- **Mode `"strict_baseline"`:** Evaluates only `NC-2a`, naive `len(V_aux) > 0`, and global Clause 2 `NC-3` across $\Gamma$ (`BlockRemovalOnly`), emitting diagnostic warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` whenever `NC++` would reject the candidate (documenting `Theorem NC-1`: naive block removal passes `"p because p"` with `del_law`, `Cand_dummy_port_lump`, and `"bell beside tide"`).

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R2; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> In `"strict_baseline"` the warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` is emitted whenever the strengthened check would refute, the semantic re-check included; the strict verdict itself is unchanged, except that a re-check that cannot decide makes it `"timeout"` (§7.3). Every verdict of `eval_noncircular`, `eval_nonvacuous`, `check_query_fidelity` and `check_account` records the mode it was computed in under the `details_json` key `cfs_semantics_mode`.

**`NonVacuous` Verifier (`eval_nonvacuous`) & Contract Question-Finding Gate (`CFS-S07`):**
1. `(1, b_0) ∈ C` and Z3 confirms `Sol_D(1, b_0) ≠ ∅`.
2. Every admitted edit $a \in A_D \setminus A_C$ (or pair `(a, b) ∈ (A_D × B_D) \ C`) has a non-empty `ScopeExclusion` recorded **prior to any failure** in `ScopeAndNormalLedger`; any post-failure narrowing reusing the same `contract_id` fails with `NonVacuityDefect(kind="non_vacuity_defect", defect_kind="post_failure_narrowing", ...)` (`NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING`).
3. `A_C` is not exclusively `EditIdentityTag` / relabelling-only edits (`∃ (a, b) ∈ C` with `a ≠ 1`, `not is_relabel_only`, and affecting active commitments or `Sol_D`).
4. **Originative Contract Gate (`CFS-S07`):** When evaluating `(G)` (`Origin(s, c, p, h, e)`) for a constructed contract/query content `c = (C', Q')` (via `record_construction_witness`), `"strengthened_v1"` requires `eval_nonvacuous` and non-trivial contrast sensitivity of `Q'` across `C'` on the resulting question `p'`; `"strict_baseline"` evaluates `(Attempt ∧ New ∧ Build)` on `D_C` and emits `ATTACK_E_VACUOUS_CONTRACT_WARNING` if `p'` fails `NonVacuous`.


> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** In mode `"strengthened_v2"` (a value the `mode` of the signature above also takes), `eval_noncircular` (and so `check_account`) decides non-circular dependence by the rule of the canonical text, Part V, the paragraph that opens "**Non-circular dependence.** The answer follows by evaluating the assembled candidate" (line 354), with the definitions of Part II, "Organizations": **assigned** (line 111) and **constrains** (line 121: "\(L_j(a,b)\) contains a valuation of \(V_j\) and omits another that differs from it at \(v\) alone"). Neither the factor rule `NC-F` nor the re-check `check_semantic_noncircularity` runs in this mode, and identification queries get no exception. The read ports are the ports that the query reads through π, as (A) reads them; a read port in no component of the assembled candidate has no assigner there and fails (i). In order: (0) no read port: `refuted`, `NC-1`; a read port in `boundary_ans_ports_e`: `refuted`, `NC-2a`. (i) A read port that no component of the assembled candidate assigns: `refuted`, `NC-1`, naming the port. (ii) For each component of the assembled candidate, the ports it constrains on the translated pairs \((\tau(a'),\sigma(b'))\), \((a',b')\in C\), are decided by `compute_effective_component_ports` over those pairs only; a component that assigns a port it constrains at none of them: `refuted`, `NC-2b`, naming the component and the port. A solver that cannot decide: `timeout`, stage `nc_rule_constrains`. A component whose relation is unstated at a translated pair is not checked; if no checked component fails (ii), the verdict is `unsettled`. The witness clause and the judgment follow (the next two amendments of this section).


> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** The witness clause of the canonical text, Part V, the paragraph that opens "**Non-circular dependence.** The answer follows by evaluating the assembled candidate" (line 354: "There exists \((a,b)\in C\), with the unedited pair \((1,b)\) of the same boundary also in \(C\), that removes or replaces a nonempty block of \(\Gamma\) ..."), in mode `"strengthened_v2"`, after (i) and (ii) hold. The excluded components are the assigners of the read ports together with every component that constrains a read port on the translated pairs (both halves of the text's exclusion; the first is contained in the second once (ii) holds). The pairs of C other than the unedited ones are examined in contract order; each gets the first status that applies: `unedited_pair_not_in_C`; `replaces_no_block_of_gamma` (\(\operatorname{Repl}(\tau(a))\) does not meet Γ); `replaces_excluded:<components>`; `no_solution` (the assembled candidate has no solution at \((\tau(a),\sigma(b))\)); `answer_unchanged` (the answer, as (A) reads it through π, equals that at \((\tau(1),\sigma(b))\); for a query read port by port, the answer is the set of read-port values over the solutions); otherwise `witness`, and the search stops. Background components replaced with the block are allowed, as the text allows them. Comparing sets makes an answer that "ceases to be determined in the claimed way" (one value becoming several) a change. No witness: `refuted`, `NC-3`. An undecided solver call: `timeout`, stage `nc_rule_witness`. A component that fixes a port from which a read port follows only through other components is not excluded (line 354, "These requirements read each component's own relation"); whether it merely restates is the judgment (next amendment).

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5, fix round of its review; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** In mode `"strengthened_v2"`, a pair \((a,b)\) of C is a block witness only if the assembled candidate also has a solution at the translated unedited pair \((\tau(1),\sigma(b))\). The status `unedited_pair_no_solution` is added to those of the block above; it applies after `no_solution` and before `answer_unchanged`, and a pair that gets it is not a witness. The canonical text compares the answer under the edit with "its value at \((1,b)\)" (line 354); where the assembled candidate has no solution there, there is no such value, and this reading certifies no more than the alternative. An undecided solver call gives `timeout`, stage `nc_rule_witness`.


> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R6; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** The judgment of structural non-restatement, in mode `"strengthened_v2"` (canonical text, Part V, line 354, "whether that component merely restates the answer is the judgment of structural non-restatement, so that the account is unsettled there until that judgment is stated"; line 362, the paragraph that opens "Every conjunct is a condition on how supplied relations behave"; line 370, "\"\(p\) because \(p\)\" fails non-circular dependence"). Line 354 names one case in which the judgment is needed; this mode reads line 362, under which every account that reaches the judgment depends on it, and so asks for it whatever pair is the witness. It is read only when (i), (ii) and the witness clause hold, so any computable failure gives `refuted` whatever the judgment says. Then: no judgment stated: `unsettled`, reason `restatement_judgment_not_stated`; judgment `"component_restates"`: `refuted`, `NC-2a`, naming the components; judgment `"no_component_restates"`: `certified`, and the judgment is in `details_json`. The kernel does not assess the judgment. The same rule applies to every query kind, identification included, and to `eval_noncircular` called alone, which in this mode returns the verdict `check_account` gives for non-circular dependence.

---

## 5. Label-Stripped `(K)` Search, Invertible Recoding `≡_ℓ`, `RepSet_{<e}`, and Relay-vs-Reconstruction

### 5.1 Bijectivity of $g_v$ (`Theorem K-1`, `CFS-S02`) & `strip_labels` Canonicalization

Per **Theorem K-1** (`02_solver_algorithms_z3_clingo.md` §4.1), if value translations $g_v: X_v \to X'_{f(v)}$ were allowed to be non-bijective, `(K)`-equivalence would fail symmetry (e.g., mapping $\{0, 1\} \mapsto \{a\}$ on $1 < 2$ elements prevents any reverse mapping). Therefore, **every $g_v: X_v \leftrightarrow X'_{f(v)}$ MUST be a bijection (`CFS-S02`)**. Furthermore, matching Derivation 1's Corollary (`CFS-S02`) requires full value-domain bijection $X_v \leftrightarrow X'_{f(v)}$, boundary completeness $\partial\lambda(k) = V_j$, component-replacement alignment $j \in \operatorname{Repl}(a) \Leftrightarrow k \in \operatorname{Repl}(\tau(a))$, and `PortSet` target-value alignment.

**`strip_labels` Canonical Integerization (`StrippedOrgContract`):**
Before running `(K)` or `≡_ℓ`, `strip_labels` removes **all** string identifiers (`V`, `J`, `A_C`, `B_C`, and `EnumSort` value symbols), assigning contiguous integer IDs `0..n-1` with edit `0` pinned strictly to `identity_edit`. When running metamorphic tests, `strip_labels` accepts a seeded `random.Random` to permute all non-identity indices and domain codes uniformly.

### 5.2 Partition-Refined `(f, g_v)`-First + 3-Round 1-WL Algorithm (`find_kind_correspondence`)

Given `StrippedOrgContract` inputs `(s1, j1)` and `(s2, j2)`:
1. **O(1) / O(|C|) Invariant Pre-Filters:** Reject immediately if `n_edits`, `n_bnds`, `|pairs|`, `|comp_table|`, footprint arity, sorted footprint domain cardinalities, or sorted relation-size multisets `sorted(|L_j(a, b)|)` differ.
2. **3-Round 1-WL Color Refinement:**
   - Initialize edit color `e_col[a]` from `(is_id, j in repl[a], port_set_sig, in_deg, out_l, out_r, b_cnt, card_sig_multiset)`.
   - Run 3 iterations of 1-WL color refinement along `(a2, a1) -> res` edges in `comp_table`, densely relabelling color tuples. Reject if `sorted(e_col1) != sorted(e_col2)`.
   - Compute boundary colors `b_col[b]` from `sorted((e_col[a], |L_j(a, b)|))` and port signatures `p_sig[p]` from `(domain_size, port_set_edit_colors)`. Reject if multisets disagree.
3. **Relation-Multiset-Pruned `(f, g_v)`-First Search (Fast Path for `arity <= 4` and `max |X_v| <= 5`):**
   - Iterate footprint bijections `f: fp1 <-> fp2` matching `p_sig` and value-translation bijections `g_v: X_v <-> X'_{f(v)}`.
   - Compute translated relations `trans_rels[(a1, b1)]` under `(f, g_v)`.
   - **O(|C|) Rejection:** Immediately skip `(f, g_v)` if `Counter(trans_rels.values()) != s2_multiset` or the `identity_edit` (`0`) slice disagrees with `s2_edit_slices[0]`. (This eliminates even cardinality-identical anti-diagonal non-matches in `13.078 ms` at `|J|=10, |C|=20` vs `19!` factorial blowup.)
   - Filter candidate targets `cand_a2[a1]` using color buckets, exact translated `a`-slices, and `PortSet` target alignment (`f[p], g[S_v]`).
   - Backtrack over `(alpha_A, alpha_B)` ordered by smallest `cand_a2` bucket, checking partial composition definedness/equality at each step and exact pair relation equality on completion.
4. **Large-Arity / Symbolic Fallback (`arity > 4` or `max |X_v| > 5`):** Delegate to Z3 finite-domain `(K)` solver (`find_kind_correspondence_z3` using `z3.Distinct` over `alpha_a`, `alpha_b`, `f_map`, `g_vars`, partial composition constraints, `PortSet` alignment, and `(is_port_set, in_Repl, |L_j|)` bucket pre-filtering) under `per_call_timeout_ms`, emitting `"timeout"` if exceeded.

### 5.3 Invertible Grain-Bound Recoding `≡_ℓ`, `(CT1)`-Gated `RepSet_{<e}`, and Relay Test

1. **`check_invertible_recoding_equiv(s1, grain1, beta1, s2, grain2, beta2)` (`≡_ℓ`):**
   - Reject immediately if `grain1 != grain2` (`Grain mismatch`) or `beta1 != beta2` (`Boundary shift rejected`, CFS Part VIII / Derivation 8).
   - Reject if `n_ports`, `|J|`, `n_edits`, `n_bnds`, `|pairs|`, `|comp_table|`, sorted port domain cardinalities, or component signature multisets differ (strictly blocking coarsenings and merged events).
   - Search component bijection `ι_J`: test component `0` via `find_kind_correspondence` to obtain candidate `(α_A, α_B)` and port/value maps `(f_0, g_0)`, verify `Repl` alignment across all `j ∈ J`, and recursively extend `(ι_V, (g_v)_{v ∈ V})` across remaining components `j = 1..|J|-1`, checking exact relation equality on every `(a, b) ∈ C`.
2. **`RepSet_{<e}(s, h)` Derivation (`(New)`):**
   - Compute transitive predecessors $\{\xi \in \text{events}(h) : \xi \prec_h e\}$ via DFS/topological order on `HistoryRecord.precedes` (acyclic DAG validated on ingress).
   - Populate `RepSet_{<e}` **exclusively** from `ThetaInterface.deployments` where `system_id == s`, `state_xi ≺_h e`, `retained_under_CT1 == True`, `exec_nonempty_on_all_legitimate_inputs == True`, AND (under `strengthened_v1` `CFS-S09`) `domain_nonempty == True` (`(CT1)` deadlock & `dom T != empty` rejection).
   - Certify `New(s, c, h, e)` iff `c` fails `check_invertible_recoding_equiv` against every `c' ∈ RepSet_{<e}` at declared `(ℓ, β)`. If `ThetaInterface` lacks prior deployments or history ordering for `e`, return `status="unsettled"`.
3. **Relay-vs-Reconstruction Z3 Test (`check_relay_vs_reconstruction`):**
   - Given source `co_src`, acquired `co_acq`, `encoded_pairs`, and `unencoded_pairs`:
   - Compare projected solution sets on queried ports using `projections_equal` / Z3 `Solver` across arbitrary finite `PortSort`s (generalizing `r1_ir_experiments.py`'s `IntRangeSort` prototype to `BoolSort`, `EnumSort`, `IntRangeSort`, `FiniteSetSort`, `TupleSort`).
   - Classify `"divergent"` if any `(a, b) ∈ encoded_pairs` disagrees; `"relay"` if `co_acq` remains frozen to its encoded baseline across all `unencoded_pairs` while `co_src` varies; `"reconstruction"` if `co_acq` tracks `co_src` on `unencoded_pairs` and varies from baseline (Part X).

---

## 6. Clingo 5.8.3 Non-Monotonic `(S)`, `(B)`, `(D)`, `Pres(F)` & Open-World `(K2)/(K3)` Engine

### 6.1 Subset `(F1)` Memoization & Downward Failure Pruning (`Lemma S-1`, `CFS-S03`)

To evaluate $\mathsf{S}_{E,p} = \{W \subseteq \Gamma : \operatorname{Account}(E|W, p, t|_W, W)\}$ across $W \subseteq \Gamma$ when `subnetwork_background` is fixed independently of $W$ (`CFS-S03`):
- Maintain `f1_cache: dict[frozenset[str], bool]` keyed solely by subset `U` (and `(a, b)`) plus `failed_supersets: list[frozenset[str]]`.
- **Rule 1 (Memoization):** Evaluate `(F1)` on each `U` at most once across all candidate supports `W ⊇ U` (joining $U$ with intersecting `subnetwork_background` only; `assembly_background` is held fixed at assembly level for `(F2)`, `(A)`, and `NC-bg`).
- **Rule 2 (Downward Failure Pruning, Lemma S-1):** If `(F1)` fails on `U`, immediately prune all `W' ⊇ U` from $\mathsf{S}_{E,p}$ without calling Z3.
- **Non-Monotonic Remaining Conjuncts:** For every `W` passing all subset `(F1)` checks, re-evaluate `(F2)` + `τ`, `(A)`, `NC++`/`NonCircular`, and `NonVacuous` directly on `E|W` (with `W ∪ subnetwork_background ∪ assembly_background`, because `(F2)`, `(A)`, and `NC` are non-monotonic under interference). Benchmarks confirm **79.5%–95.1%** Z3 call elimination and **4.73x–19.61x** speedup for $|\Gamma| \in \{4, 6, 8\}$.

### 6.2 Multi-Shot `clingo.Control` Support Lattice, 3-Hypothesis Guard, `(B)`, `(D)`, `Pres(F)`, and `(FS)`/`(T2)`

1. **Multi-Shot Support Program (`clingo 5.8.3`):**
   - Ground `comp(k).` (`k ∈ Γ`), `#external in_w(k).`, `#project in_w/1.`, and Z3-discovered failed-subset / failed-account nogoods `:- in_w(k_i)..., not in_w(k_j)...`.
   - Toggle `ctl.assign_external(clingo.Function("in_w", [clingo.Function(k)]), k in W)` across subsets $W$ (bounded by `max_gamma_for_exact_support = 12`) to collect exact $\mathsf{S}_{E,p}$.
2. **Mandatory 3-Hypothesis Theorem Guard (`CFS-S08`):**
   Before applying CFS Part VI's Finite Monotone Theorem or Block Theorem hitting-set dualization, Clingo/Python MUST verify all three hypotheses:
   - **`(H1)`** `Γ` is finite (`len(Γ) <= max_gamma_for_exact_support`);
   - **`(H2)`** `Γ ∈ S_{E,p}`;
   - **`(H3)`** Upward closure: `∀ W ∈ S_{E,p}, ∀ k ∈ Γ, (W ∪ {k}) ∈ S_{E,p}` (zero interference witnesses).
   - **If `(H1) ∧ (H2) ∧ (H3)` hold:** Run Clingo hitting-set solver (`{ hit(K) : comp(K) }.`, `hit_ms(I) :- hit(K), ms(I, K).`, `:- not hit_ms(I).`) over `min S_{E,p}` to compute exact minimal critical blocks of `Γ`, `critical_singletons = ⋃ min S`, and `globally_indispensable = ⋂ min S`.
   - **If any hypothesis fails (interference case):** Disable hitting-set dualization (`monotone_theorems_applicable = False`), record explicit `interference_witnesses`, and compute `CriticalBlock(K; W, p)` directly via `W ∈ S_{E,p} ∧ (W \ K) ∉ S_{E,p}` for each written support $W$.
3. **`Boundary_{E,p}` and Hard-to-Vary `Pres(F)`:**
   Ground `variant(v).`, `job(p).`, `in_f(p).`, `in_fp(p).`, and verified `acc(v, p).` verdicts in Clingo:
   - `boundary(U, V) :- variant(U), variant(V), acc(U, P), not acc(V, P).` (and symmetric rule)
   - `fail_f(V) :- variant(V), in_f(P), not acc(V, P). pres_f(V) :- variant(V), not fail_f(V).`
   Verify monotonic inclusion `Pres(F') ⊆ Pres(F)` whenever `F ⊆ F'`.
4. **Graded `(FS)`, `(T2)`/`(FC)`, `(I2)`, and `(CT1)/(CT2)` Preconditions (`CFS-S08`, `CFS-S09`):**
   - `evaluate_fs_per_class`: Compute $\operatorname{Err}_w(t; K) = w(K \setminus \operatorname{Fid}(t)) / w(K) \le \varepsilon$ separately for **every** $K \in \mathcal{K}$ ($w(K) > 0$), NEVER passing an aggregate error average alone. Under `strengthened_v1` (`CFS-S08`), unconditionally compute and emit `FSAssessment.uncovered_measure_fraction = w(C \ ⋃K) / w(C)` and `uncovered_pairs` in `ScopeAndNormalLedger` / `VerdictEnvelope` (rejecting when `GradedStandardFS.require_full_coverage == True` and `uncovered_measure_fraction > 0`).
   - `TrajectoryBoundT2` & Reactive `D^(n)`: Enforce `lipschitz_lambda >= 0` (`CFS-S09`, with $0^0 := 1$ at $n = 0$), `step_defect_eps >= 0`, `initial_error_e0 >= 0`, `steps_n >= 0`, metric triangle inequality, evaluating $e_n \le \Lambda^n e_0 + \varepsilon \sum_{k < n} \Lambda^k$. When `SelectionThetaRecord.feedback_reactive == True`, `"strengthened_v1"` requires non-null `time_index` and step-indexed `(D^(n), C^(n), τ_n, σ_n, Λ_n, ε_n)` across `(FC)`/`(T2)` via `TrajectoryBoundT2.reactive_step_index` (`"strict_baseline"` emits a diagnostic warning).
   - `(I2)` & `(CT1)/(CT2)` Edge Guards (`CFS-S09`): Evaluate `(I2)` factorization $\bar{f}: g[Z] \to Y'$ strictly over attainable readings $g[Z] \subseteq Y$ (avoiding vacuous failure when $Z = \varnothing, Y' = \varnothing, Y \neq \varnothing$); reject `(CT1)/(CT2)` `RetReal` claims when $\operatorname{dom} T = \varnothing$ (`domain_nonempty == False`) or $\operatorname{Exec} = \varnothing$ under `"strengthened_v1"` (emitting a vacuity warning under `"strict_baseline"`).

### 6.3 Open-World 3-Valued Clingo 5.8.3 Receipts, `(K2)`, and `(K3)` Engine

To obey Part IX (*"missing evidence stays missing"*) and prevent both closed-world negation-as-failure falsification and infinite grounding over nested `neg(neg(...))`, formulas compile to flat bounded-polarity pairs `lit(pos, Claim)` / `lit(neg, Claim)` with `flip(pos, neg). flip(neg, pos).` inside `RECEIPTS_ASP_CORE`:

1. **Acyclicity & Anti-Circularity:**
   - Transitive derivation closure: `dep(R, C) :- derived_from(R, _, _, C, _).` and `dep(R, C) :- dep(R, M), dep(M, C).`
   - Reject self-supporting/circular or conclusion-reconstructed receipts: `cyclic(R) :- dep(R, R).`, `bad_receipt(R, Phi) :- cyclic(R), ...`, `bad_receipt(R, Phi) :- reconstructed_from(R, Phi).`, `bad_receipt(R, Phi) :- dep(R, C), bad_receipt(C, Phi).`
2. **Independent Source-Reliability Guard:**
   - `rel_tainted(R_rel, Phi, R_test)` fires if `R_rel` depends on `R_test` or is `reconstructed_from(R_rel, Phi)`.
   - `received_leaf(R, S, Src, DomKind, Phi, Scope)` promotes to `base_pos` iff there exists an untainted `base_pos(S, R_rel, lit(pos, reliable(Src, DomKind)), _, _)` with `R_rel != R`.
3. **Bounded Negation Duality & Open-World 3-Valued Standing:**
   - `usable_pos(S, R, Phi, Scope, Kind) :- base_pos(...)` and `usable_pos(S, dual(R), lit(P2, C), Scope, Kind) :- base_neg(S, R, lit(P1, C), Scope, Kind), flip(P1, P2).` (and symmetric `usable_neg`).
   - Claims lacking any usable positive or negative receipt remain absent from **both** `usable_pos` and `usable_neg` (never falsified by `not`).
4. **Strict Scope Disjointness:**
   - `pair_certified(S, A, B) :- usable_pos(S, R, _, pair(A, B), test).`
   - `contract_certified(S, C) :- usable_pos(S, R, _, contract(C), derivation).`
   - A `test` receipt NEVER fires `contract_certified`, and a `derivation` receipt outside tested pairs NEVER fabricates `pair_certified`.
5. **`(K2)` Argument Standing Without Falsification:**
   - `missing_or_dead_prem(S, U) :- lic(S, U), prem(U, Psi), not live(S, Psi, U).`
   - `usable_arg(S, U) :- lic(S, U), scope_ok(S, U), not missing_or_dead_prem(S, U).`
   - Withdrawing `live(S, Psi, U)` retracts `usable_arg(S, U)` (`[]`) while `skeptical_usable_neg` remains empty (`[]`).
6. **`(K3)` Disjunctive Blame Nogoods:**
   - Duhem–Quine refutation: `refuted_conj3(T, B, I) :- implication3(T, B, I, O), usable_neg(S, _, O, _, _).` with `1 { blame(T); blame(B); blame(I) } 3 :- refuted_conj3(T, B, I).` (yielding $2^3 - 1 = 7$ answer sets and empty `skeptical_blame` until `confirmed(X)` rules out factors: `:- blame(X), confirmed(X).`).
   - Trusted-source contradiction: `refuted_conj2(reliable(Src, DomKind), Phi)` triggers `1 { blame(A); blame(C) } 2` (yielding $3$ models and empty `skeptical_blame` unless one conjunct is confirmed).

---

## 7. Explicit Complexity Envelope, Treewidth Refutation, and Resource Caps (`CFS-S12`)

### 7.1 Worst-Case Complexity Envelope (`Theorem C-1`, `[Marr:C]`)

| CFS Verification Problem (Finite Fragment, $d \ge 2$) | Worst-Case Complexity | Reduction / Source Basis |
|---|---|---|
| `(O)` Consistency / single-pair `(F1)` forward check | **NP-complete** | SAT / finite CSP |
| `(F1)` Refutation / Deciding `(F1)` and `(F2)` | **$\Sigma_2^P$-complete** / **$\Pi_2^P$-complete** | $\Sigma_2\text{SAT}$ reduction even at $|\Gamma|=1, |C|=1, d=2$, arity $\le 3$ |
| `(A)` Pushforward & `NonCircular` block search | **$\Sigma_2^P$** (`coNP`/`NP` at fixed `(a,b)`) | Projection equivalence & witness search |
| `(K)` Component signature & `≡_ℓ` recoding | **GI-hard** / **NP-hard** (`NP` explicit, `Σ_2^P` implicit) | Relational subgraph isomorphism over $(A_C, B_C, V_j, X_v)$ |
| `(S)` Full support lattice & `(B)` critical blocks | **$\Sigma_2^P\text{-oracle} \times 2^{|\Gamma|}$** | Non-monotonic interference blocks dualization |
| `(K2)` Standing / `(K3)` Disjunctive blame | **P** (fixed ground `(K2)`) / **NP** (`(K3)` choice blame) | Stratified ground ASP / disjunctive answer sets |

### 7.2 Refutation of Separator-Injectivity Shortcut & Joint-Treewidth FPT Envelope (`Theorems C-2, C-3`)

- **Refutation of Separator-Injectivity on $E$ Alone (`Theorem C-2`):** The Google Doc (`symbolic_languages_for_fable_harness.md` §3.3) conjectured that separator-port injectivity on a tree decomposition of $E$ guarantees global fidelity from local bag fidelity. **This conjecture is false.** In `separator_injectivity_refutation`, $E$ is a 2-bag tree $(\{k_1\}, \{k_2\})$ with separator $\{w\}$, $\pi$ is the **identity bijection** on every port of $E$, exposure completeness holds, and both local bags $\{k_1\}, \{k_2\}$ pass `(F1)`, yet $\{k_1, k_2\}$ fails backward `(F1)` (`w=0, w1=1, w2=0`) across a shared hidden anchor port $h \in \partial\lambda(k_1) \cap \partial\lambda(k_2)$ ($j_1: h=u_1$, $j_2: h=u_2$).
- **Exact Joint-Treewidth FPT Envelope (`Theorem C-3`, `CFS-S12`):**
  1. `tw(D) = 0` alone leaves `(F1)` **co-NP-hard** whenever $|\partial\lambda(U)|$ is unbounded (verified via `tw0_3sat_tautology_passes` and `tw0_unbounded_boundary` parity checks `m=4..16`), and cross-wiring $\pi$ across `tw(D)=1, tw(E)=1` can induce $\mathrm{tw}(D \cup E \cup \pi) = \Omega(\sqrt{n})$.
  2. Local-to-global bag gluing holds **only** when: (a) tree decomposition spans the **joint primal graph** $G_{D \cup E \cup \pi}$; (b) every cross-bag shared anchor port $p \in \partial\lambda(U_1) \cap \partial\lambda(U_2)$ lies in the bag separator; and (c) the **joint** separator map is injective on $\partial\lambda(U_1) \cap \partial\lambda(U_2)$.
  3. Parameterized by $(|\Gamma|, |C|, w = \mathrm{tw}(D \cup E \cup \pi), d)$, deciding `(F1)` runs in FPT time $O\bigl(|C| \cdot \sum_r 2^{|C_r|} \cdot |V_D \cup V_E| \cdot 2^{O(d^{w+1})}\bigr)$ (single-exponential $O^*(|C| \cdot \sum_r 2^{|C_r|} \cdot d^{w+1})$ when joint separator is injective).
- **SCM Causal Abstraction Separation (`Theorem CA-1..CA-3`, `CFS-S10`):** Power-set `(F1)` strictly separates CFS from whole-model exact $(\tau, \omega)$-transformation / constructive causal abstraction (`Theorem CA-2`: `causal_abstraction_separation` passes `(F2)`, `τ`, and all singletons while failing `{k0, k1}` `(F1)`), while CFS natively supports undirected cyclic relations and empty solution sets $\operatorname{Sol}_D(a,b) = \varnothing$ (`Theorem CA-3`).

### 7.3 Configurable Resource Caps & Clean `"timeout"` Contract

```python
# Normative configuration contract (not repo code)
KernelResourceCaps = {
    "per_call_timeout_ms": 3000,           # Single Z3 check budget (Stages 1, 3, 4, F2)
    "per_loop_timeout_ms": 5000,           # Per-cluster / per-CEGAR loop budget
    "clingo_solve_timeout_ms": 5000,       # Clingo multi-shot / hitting-set / receipt budget
    "max_gamma_for_exact_support": 12,     # Hard cap on full 2^|Gamma| support lattice
    "max_qf_proj_enum": 64,                # QF AllSAT projection cap before ForAll fallback
    "max_finite_forall_universe": 64,      # Max [lo, hi] / FiniteSetSort universe size
    "max_k_fast_arity": 4,                 # Max footprint arity for (f, g_v)-first fast path
    "max_k_fast_dom": 5,                   # Max domain size for (f, g_v)-first fast path
    "random_relabelling_trials": 100,      # Metamorphic invariance gate count
}
```

**Normative Timeout / Cap Semantics:** Whenever any Z3 solver returns `z3.unknown`, any Z3 tactic raises timeout exception, any elapsed timer exceeds `per_loop_timeout_ms` or `clingo_solve_timeout_ms`, or `len(Γ) > max_gamma_for_exact_support` during full-lattice `(S)` enumeration:
- The kernel MUST return `VerdictEnvelope(status="timeout", counterexample=TimeoutDiagnostic(kind="timeout_diagnostic", stage=..., elapsed_ms=..., limit_ms=..., partial_subset_checked=...))`.
- A `"timeout"` MUST NEVER be coerced into `"certified"` or `"refuted"`.

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R1; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> The dependence and tautology tests of the semantic re-check (§4.3) are solver calls under this contract: an undecided test gives `"timeout"` with stage `"nc_semantic_recheck"`, never a verdict computed on the untrimmed footprint.

---

## 8. Normative Golden Witness Suite & Part XV Refutation Workbench (`Gap 5`)

Every production implementation of the Gap 2 kernel MUST pass **Suites W1–W6** (`100%` deterministic exact match on verdicts, minimal counterexamples, and runtime SLAs verified against the scratch reference suite `r1_ir_experiments.py`, `r2_*.py`, `r3_*.py`).

### 8.1 Suite W1 — Derivation 10 Bounded `{0..5}` End-to-End Episode & Stress Extensions

| Test ID | Witness / Scenario | Key Inputs | Expected Verdicts & Outputs | Min CEX / Diagnostic | Runtime SLA (Verified) |
|---|---|---|---|---|---|
| `W1-01` | Bounded `{0..5}` line `P` vs hard-wall clamp vs mod-6 ring (`m6`) | `P_bounded_6cell` (`SymFiniteRel` `BitVec(6)` `sens` + 3 `ExprFiniteForAll`); edits `1`, `displace(1,5)`, `displace(1,0)∘set_vel(1,0,-1)`, `occlude(2)`, `occlude(2)∘set_vel(1,1,0)` | `1`: `[[1,5],[2,5],[3,5]]`; `occlude(2)`: `[[1,5],[5],[3,5]]`; `occlude_o_vel1_0`: `[[1,5],[5],[5]]`; `displace(1,5)` bounded Z3 `unsat` (`scope_exclusions`) vs clamp `[5,5,5]` vs mod6 `[5,0,1]` | `scope_exclusions` explicit for all 6 out-of-bounds edits (`CFS-S06`) | `<= 1,000 ms` (`411.87 ms` compile+solve; `355.82 ms` compile+validate) |
| `W1-02a` | Derivation 10 derived roles — **Variant A** (strict edit list, `M12`) | `varA = [(1,b0), (displace_1_0,b0), (occlude_2,b0), (occlude_3,b0)]` (no `set_occ`) | `inputs`: `6` (`p1_0,p2_0,v1_0,v1_1,v2_0,v2_1`); `downstream`: `[('v1_1','v1_0'),('v2_1','v2_0')]`; `outputs`: `[('v1_1','vel_step_1'),('v2_1','vel_step_2')]`; `observations`: `[]` | `downstream_clause1_only` contains `22` pairs including `('occ_2','p1_0')` | `<= 500 ms` |
| `W1-02b` | Derivation 10 derived roles — **Variant B** (`+ set_occ(2, (5,))`) | `varB = varA + [(set_occ2_empty,b0)]` | `inputs`: `7` (`+occ_2`); `downstream`: `8` (`+6 occ_2` pairs); `observations`: `6` (`occ_2` observes `p1_0,p2_0,v1_0,v1_1,v2_0,v2_1`) | Strict `IsDownstream` and `IsObservation` satisfied | `<= 500 ms` |
| `W1-03a` | `S_0` faithfulness on `H0_const` & Surprise (Deriv. 4) | `g(occ_0, occ_1) -> occ_2` on unoccluded `H0_const`; evaluate `occlude(2) ∉ H_0` | `S0_faithful_on_H0_const = True` (`sat`); `S0_surprise_at_occlude2 = True` (`S0` predicts `(5,) ≠ (3,5)`) | Violation at `(occlude(2), b0) ∈ C \ H_0` | `<= 250 ms` |
| `W1-03b` | `T_occ` occupancy-only predictor UNSAT (Deriv. 3 caveat, `M7`) | Extend `H_0` with `occlude(2)` & `occlude_o_vel1_0` | `T_occ_pure_unsat_z3 = "unsat"`, `T_occ_vis_unsat_z3 = "unsat"` | Classified as selection-population failure (NOT `(K1)`); richer population could repair | `<= 250 ms` |
| `W1-03c` | Explicit separate `(K1)` criticism `κ = (S_0, δ, g, p_δ, ℰ_κ)` | `D_delta` (`latent_diff, pop_reads_latent, defect_holds`), `E_kappa`, `t_kappa`, `enrich_population` | `Account(E_kappa) = True` (`F1=F2=A=NC=NV=True`), `Bearing(κ, S_0, p_δ) = True`; under `enrich_population`: `defect_holds = [0]` | Certifies richer-population caveat via `E_kappa` | `<= 500 ms` |
| `W1-04a` | `S1_2comp_bg` (`Γ = {k1, k2}` + background `sens` & `init`) | `S1_2comp_bg`, `q_ext` on `C_ext`, `assembly_background = comps \ {k1,k2}`, `subnetwork_background = []` | `Account = True`, `ExposureComplete = True`, `F1 = F2 = A = NonCircular = NonVacuous = True`; selector `(F1)` on `C_sens` = `True` | `assembly_background` excluded from `(F1)` subsets yet visible to `NC-bg`/`NC-1` (`CFS-S01`, `CFS-S03`) | `<= 5,000 ms` |
| `W1-04b` | `S1_3comp` (`Γ = {k1, k2, k_sens_2}`, `M8`) | `S1_3comp`, `q_ext` on `C_ext`, `assembly_background` for `s_init_*`, `s_occ_mask`, `k_sens_0/1` | `Account = True` (all 7 subsets pass, `F2` + `τ` hom pass); symbolic `BitVec(6)` `ForAll` returns `"unsat"` | Explicit `k_sens_2` anchor `λ(k_sens_2)={sens_2}` | `<= 10,000 ms` |
| `W1-05a` | `(K)` Twin symmetry — **factored** continuity (`k1 ~ k2`) | `S1_3comp` on `C_k` (label-scrambled) | `K_factored_twins = True` (`α_A` swaps `1↔2` edits, `b0↔b0`, `f: mp1_* ↔ mp2_*, mv1_* ↔ mv2_*`) | Label-stripped `(f, g_v)`-first (`2.127–7.657 ms`) & Z3 | `<= 500 ms` |
| `W1-05b` | `(K)` Twin symmetry — **lumped** under single `b0` (`CFS-S06`) | `2comp_lumped` (`init_i` merged into `k_i` at `(1,1)` vs `(5,0)`) | `K_lumped_twins_under_single_b0 = False`; `K_persistence_vs_sens = False` | Proves factoring `init_i` from `k_i` required (`CFS-S06`) | `<= 500 ms` |
| `W1-06a/b` | `t_1` vs `t_swap` on sensory contract `C_sens` | `C_sens = {1, occlude(2), swap}`, `Q_last`, `t_1` and `t_swap` | **Both** `Account = False` (`F1=F2=A=True`, **`NonCircular=False`**, **`NonVacuous=False`**) | Indistinguishable on `C_sens`; neither is an account | `<= 500 ms` |
| `W1-06c` | `t_swap` (`τ` fixed) on extended contract `C_ext` | `C_ext`, `t_swap` (`k1 → thing 2`, `τ` unswapped) | `Account = False` (**`F1=False`**, **`F2=False`**, **`A=False`**, `NC=NV=True`) | `displace(1,0)` separates `t_swap` from `t_1` | `<= 10,000 ms` |
| `W1-06d` | Recoded `t_1'` (`τ` also swaps `1 ↔ 2` edits, Deriv. 8) | `C_ext`, `t1_recoded` | `Account = True` (`F1=F2=A=NC=NV=True`) | Derivation 8 equivariance preserved 100% | `<= 10,000 ms` |
| `W1-07a` | Conditional `(G)`, `(P)`, `(EK)` with full $\Theta$ (`C3`) | All 7 $\Theta$ booleans `True`; `O = ["possess deployable account of re-emergence after occlusion"]`, `P = ["predict displacements correctly"]` | `status = "conditional_certified"`, `G = True`, `P_repair = True`, `EK = True`, `given` lists all 7 dependencies | Explicit `(O, P)` and conditional certification | `<= 50 ms` |
| `W1-07b` | Conditional `(G)`, `(P)`, `(EK)` with omitted $\Theta$ (`C3`) | `prior_repertoire_excludes_S1 = None`, `retained_deploy_CT1 = None` | `status = "unsettled"`, `G = "unsettled"`, `P = "unsettled"`, `EK = "unsettled"` | `missing_theta = ["prior_repertoire_excludes_S1", "retained_deploy_CT1"]` | `<= 50 ms` |
| `W1-08` | Multi-object capacity, tunnel effect, `RepSet_{<e}`, & relay test | 4 objects vs 3 slots / 2+2 chunks; hidden feature change at `ℓ_0` vs `ℓ_1`; `S_deadlock`; `src/rec/rel` | `four_things_three_slots_z3 = "unsat"`, `chunked_two_by_two_z3 = "sat"`; `tunnel_grain_l0 = "sat"`, `tunnel_grain_l1_conflict = "unsat"`; `RepSet_{<e2} = ["S_0"]`; `rec="reconstruction"`, `rel="relay"` | `S_deadlock` excluded by `(CT1)` `exec_nonempty=False`; total `W1` brute-force SLA `<= 25 s` (`16.834–17.672 s` in `r3`), hybrid kernel `<= 2 s` | `<= 25,000 ms` (brute) / `<= 2,000 ms` (hybrid) |

### 8.2 Suite W2 — Part V Grouping Counterexample, Derivation 11, and `B_3 = 5` `QRange` Lattice

| Test ID | Witness / Scenario | Key Inputs | Expected Verdicts & Outputs | Min CEX / Diagnostic | Runtime SLA |
|---|---|---|---|---|---|
| `W2-01` | Part V 3-component grouping counterexample | `D_3comp` (`u ∈ {0,1,2}`, `j1:{0,1}`, `j2:{1,2}`, `j3:{1}`), `E_coarse` (`w ∈ {a,b}`, `π(0)=π(2)=a, π(1)=b`) on `(1, b0)` | Singletons `{k1},{k2},{k3}` `(F1)=True`; whole `{k1,k2,k3}` `(F1)=True, (F2)=True`; **`{k1,k2}` `(F1)=False`** | `U* = ['k1', 'k2']` (`lhs={b} ≠ {a,b}=rhs`; Z3 selector returns `['k1', 'k2']`) | `<= 100 ms` |
| `W2-02` | Derivation 11 `t' ∘ t` composition failure | Compose `t: D_3comp -> E_coarse` with `t': E_coarse -> F_merged` (`m12 -> {k1,k2}`, `m3 -> {k3}`, `w ↦ {p,q}`) | `t'` passes `(F1)=True, (F2)=True`; **`t' ∘ t` fails singleton `(F1)` on `['m12']`** | `U* = ['m12']`, `backward_only = [('p',)]` | `<= 100 ms` |
| `W2-03` | Derivation 11 faithful composition failing `Account` | `D2 -> E2 -> F2` coarsening `{0,2} ↦ even, 1 ↦ odd` with fine query `QProd(["y"])` on `D2` | `t_d2f2`: **`F1=True, F2=True`**, **`A=False`**, **`NonCircular=False`**, `NonVacuous=True`, **`Account=False`** | Demonstrates `(F1) ∧ (F2)` composition does not preserve `(A)`/`Account` | `<= 100 ms` |
| `W2-04` | `B_3 = 5` `QRange_C(t)` partition lattice (`CFS-S05`) | All $B_3 = 5$ partitions of `{0,1,2}` tested against `t_fine` vs `t_coarse` on `C_base=[(1,b0)]` and `C_del=[(1,b0),(del3,b0)]` | On `C_base`: `|QRange(t_fine)| = 5`, `|QRange(t_coarse)| = 2` (`sep1_{{0,2},{1}}`, `trivial_{{0,1,2}}`); 3 finer partitions fail `ker π ⊆ ker ψ_Q`; on `C_del`: `sep1` factorizable (`True`) yet `(A)=False` at `(del3,b0)` | `defect_kind="factorization_collapse"` on the 3 fine partitions; `answer_mismatch` (`{'1'} != {'1','02'}`) at `del3` | `<= 250 ms` |

### 8.3 Suite W3 — All Part V Classic Non-Accounts & `NC++` / `NonVacuous` Discriminators

| Test ID | Witness / Scenario | Key Inputs | `F1` | `F2` | `A` | `NC` (`strict` / `NC++`) | `NV` | `Account` (`NC++`) | Min CEX / Separating Mechanism | SLA |
|---|---|---|---|---|---|---|---|---|---|---|
| `W3-01a` | `1a` Observed-answers table (static `(0,0)`) | `D_binary_causal` (`x→y`), `E_obs_table` ignoring `set_x1` | `False` | `False` | `False` | `True` / `False` | `True` | **`False`** | Fails `(F1)`, `(F2)`, `(A)` on intervention `set_x1` (`NC++` also flags constant `xe=0` clamp) | `<= 100 ms` |
| `W3-01b` | `1b` Intervention-complete response table | `E_resp_table` (`kx + k_resp`) / `genuine_response_table` | `True` | `True` | `True` | `True` / `True` | `True` | **`True`** | Valid account (`kx` upstream intervention mediates `ye`) | `<= 100 ms` |
| `W3-02a` | `2a` Reversed `h = s/c` on `C_prod` (`QF_NRA` + discrete) | `D_shad_prod` vs `E_rev_on_prod` (`ks` in bg ignores `set_h_3`); Z3 `c=2,s=6,h=4,h*c=s` | **`False`** | **`False`** (`unsat` in `QF_NRA`) | **`False`** | `False` / **`False`** | `True` | **`False`** | `ks` ignores `set_h_3`; `QF_NRA` `unsat` | `<= 100 ms` |
| `W3-02b` | `2b` Reversed `h = s/c` on `C_id` (`QF_NRA` + discrete) | `D_shad_id` vs `E_rev_on_id` (`obs_s_3, obs_c_2, alt_rule`); Z3 `s=10,c=2` | `True` | `True` | `True` | `True` / `True` | `True` | **`True`** | Valid on identification contract; Z3 solves `h = 5` in `QF_NRA` | `<= 100 ms` |
| `W3-03a` | `3a` `"p because p"` (static + with `del_law` deletion) | `E_p_because_p` (`k_law` on `ye`) & `p_because_p_with_law_deletion` (`del_law`) | `True` | `True` | `True` | `True` (`del_law`) / **`False`** | `True` | **`False`** | `NC++` rejects via **`NC-2b'`** (`['k_law']` zero-input clamp) even when `BlockRemovalOnly` false-passes | `<= 100 ms` |
| `W3-03a'` | `3a'` Dummy-port-padded `"p because p"` (`CFS-S01`) | `Cand_dummy_port_lump` & `dummy_port_padded_p_because_p` (`k_law(q, d)` with inert `d=0`) | `True` | `True` | `True` | `True` (naive) / **`False`** | `True` | **`False`** | Inert port `d` does not vary & `τ(upstream)` overwrites `k_law`; blocked by **`NC-2b'`** | `<= 100 ms` |
| `W3-03b` | `3b` `"bell beside tide"` (single `q` w/ `del_tide` & joint `(q, bell)` w/o `del_tide`) | `E_bell_beside_tide` (`k_tide` + genuine `k_bell`), both single & joint query | `True` | `True` | `True` | `True` (`strict`) / **`False`** | `True` | **`False`** | **`NC-1`** isolates `['k_tide']`; **`NC-2b'`** fails independently of `k_bell` | `<= 100 ms` |
| `W3-03c` | Boundary-copy tautology | `boundary_copy_tautology` (`q` in `boundary_ans_ports_e`) | — | — | — | `False` / **`False`** | — | **`False`** | Blocked by **`NC-2a`** (`{'q'}` in unanalysed boundary slot) | `<= 50 ms` |
| `W3-04a` | `4a` Silently narrowed contract (`M9`) | `silently_narrowed_relabelling` (`C={(1,b0)}`, `scope={}`), `nonvacuous_silent_exclusion` | `True` | `True` | `True` | **`False`** | **`False`** | **`False`** | Missing `ScopeExclusion` (`['del_rel']`) + fails `NC-3` | `<= 50 ms` |
| `W3-04b` | `4b` Relabelling-only & post-failure narrowing (`M9`) | `nonvacuous_relabelling_only` (`relab`), `ScopeAndNormalLedger` (`L0 -> L1` post-failure) | — | — | — | — | **`False`** | **`False`** | `NonVacuous=False` (relabelling-only); ledger emits `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` | `<= 50 ms` |

### 8.4 Suite W4 — Derivation 9, Part VI Supports/Interference, Role Masking, Receipts, CA & Scaling Benchmarks

| Test ID | Witness / Scenario | Key Inputs | Expected Verdicts & Outputs | Min CEX / Empirical Benchmark Target | SLA |
|---|---|---|---|---|---|
| `W4-01` | Derivation 9 parallel vs priority OR-wiring | `y_par = u1 ∨ u2` vs `y_pri = u1 ∨ (x2 ∧ ¬x1)` in Z3 + `hold(u1=0)` | `deriv9_io_equal_z3 = "unsat"`; under `hold(u1=0)` at `(x1=True, x2=True)`: `par = True`, `pri = False` | Same I/O table separated by internal intervention | `<= 100 ms` |
| `W4-02` | Part VI redundant routes (`S_{E,p}` monotone + Clingo dualization) | `Γ = {k1, k2}` (`assembly_background=['kx']` in `r3`) and `Γ = {k1, k2, k3}` (`r2`, `S` size 6) | `upward_closed = True`, `gamma_in_S = True`, `monotone_theorems_applicable = True`; on `{k1,k2}`: `min_S=[['k1'],['k2']]`, `critical_singletons=['k1','k2']`, `globally_indispensable=[]`, `critical_blocks_Gamma=[['k1','k2']]`; on `{k1,k2,k3}`: Clingo `min_hitting_sets_equals_min_critical_blocks = True` | Multi-component critical block `['k1','k2']` with zero globally indispensable singletons (`assembly_background` omitted from `(F1)` subsets) | `<= 250 ms` |
| `W4-03` | Part VI interference & 3-hypothesis theorem guard (`CFS-S08`) | `Γ = {k1, k2}`, `assembly_background=['kx']`, `S = {{k1}}` (`k2` conflicts on `set_x0`) | `h2_gamma_in_S = False`, `h3_upward_closed = False`, `monotone_theorems_applicable = False`, `min_S = [['k1']]`, `exact_critical_blocks = {'k1': [['k1']]}` | `interference_witnesses = [(['k1'], ['k1','k2'])]`; guard blocks invalid hitting-set dualization | `<= 250 ms` |
| `W4-04` | Part VI `Boundary_{E,p}` & `Pres(F)` (`m12`) | `V = {v0..v3}`, `F = {p1}`, `F' = {p1, p2}`, `acc(v0,p1), acc(v1,p1), acc(v0,p2)` in Clingo | `boundary_p1`: 8 differing pairs (`{v0,v1} × {v2,v3}` symmetric); `pres_F = ['v0','v1']`, `pres_F_prime = ['v0']`, `pres_inclusion_holds = True` | Enforces `Pres(F') ⊆ Pres(F)` | `<= 150 ms` |
| `W4-05` | Part IX Open-World `(K2)`/`(K3)` Clingo Receipts (`Tests A–D`) | **A:** `obs_a` test leaf + circular `claim_x` + unverified `claim_y`; **B:** withdraw `live(p1)`; **C:** `implication3(thy,bg,setup,obs_o)` open vs `confirmed(bg,setup)`; **D:** `held(claim_h)` vs trusted `src1` | **A:** `obs_a` & dual `lit(neg, obs_a)` usable, `pair_certified=[pair_certified(agent,a1,b0)]`, `contract_certified=[]`, `claim_x/y` excluded; **B:** `usable_arg` retracts `['usable_arg(agent,arg1)'] -> []`, `skeptical_usable_neg=[]`; **C:** open = `7` models, `skeptical_blame=[]`, confirmed = `1` model `['blame(thy)']`; **D:** `3` models, `skeptical_refuted_conj=['refuted_conj2(reliable(src1,physics),lit(pos,claim_h))']`, `skeptical_blame=[]` | Exact Clingo 5.8.3 open-world 3-valued enforcement | `<= 500 ms` |
| `W4-06` | XOR Gate & Collider-Trap `derive_roles` (`CFS-S04`) | `xor_masker` (`w = u ⊕ u'`) and `collider_trap` (`u' = u ⊕ v, w = v`) under `none`, `slice`, `interventional` | `XOR`: `none=[]`, `slice=[('u','up'),('up','u'),('w','u'),('w','up')]` (2 false pos), `interventional=[('w','u'),('w','up')]`; `Collider`: `none=[]`, `slice=[('up','u'),('w','u')]` (false pos `w<-u`!), `interventional=[]` | Proves interventional conditioning `a_u ∘ a_m` vs `a_m` required | `<= 250 ms` |
| `W4-07` | `Theorem CA-2` SCM Causal Abstraction Separation (`CFS-S10`) | `build_finite_coupled_fail(3)` on `C=[(1, b0)]` (`|Sol_D|=4` over exogenous `(a_0, a_1) ∈ {0,1}^2`, unique `(u, a_2)=(1,0) ↦ (w, b_2)=(1,0)`) | `f2_and_tau_pass = True`, `all_singletons_pass = {k0: True, k1: True, k2: True}`, **`f1_power_set_pass = False`** | `f1_minimal_counterexample = ['k0', 'k1']` (`backward` at `w=0`) | `<= 200 ms` |
| `W4-08` | `bg_cex`, `empty_mask_edge_case`, `separator_injectivity_refutation`, `(FS)`, `(T2)` | `prob_bg` (`subnetwork_background`, `L_bg: w1=w2`), `prob_empty`, `prob_sep_cex`, rare contrast `K_rare` (`w=0.05`), `T2(Λ=1.5, ε=0.1, e0=0.2, n=3)` | `bg_cex`: singletons `True` (even projected!), pair `False` forward `(u1=0,u2=1)`; `empty_mask`: `k1=True, k2=False` backward `(w2=1)`, `k1∪k2=True`; `sep_cex`: bags `True`, global `False` backward `(w=0,w1=1,w2=0)`; `(FS)`: `agg_err=0.05<=0.10` yet `passes_FS=False`; `(T2)`: `1.1500` | Enforces Stage 1 mandatory forward under `subnetwork_background`, per-cluster check, joint `tw(D∪E∪π)`, per-class `(FS)` + `uncovered_measure_fraction` | `<= 500 ms` |
| `W4-09` | Scaling & Caching SLAs (`(F1)`, `(S)` Cache, `(K)`, `≡_ℓ`) | `|Γ| ∈ {2..10}` `(F1)` suites; `|Γ| ∈ {4,6,8}` `(S)` cache; `|J|=10, |C|=20` `(K)`; `≡_ℓ` coarsening/boundary/grain shifts | `(F1)` decoupled `|Γ|=10`: `<= 300 ms` (`135.998 ms`); coupled finite `|Γ|=8`: `<= 2,000 ms` (`1067.207 ms`); `qf_lra` fail `|Γ|=10`: `<= 250 ms` (`103.111 ms` deterministic); `qf_lra` pass `|Γ|=6`: `<= 2,000 ms` (`1135.855–1136.160 ms`); `(S)` cache: `79.5%–95.1%` Z3 calls saved (`4.73x–19.61x`, `1208.28 ms` at `n=8`); `(K)` `|J|=10,|C|=20`: `<= 25 ms` (`9.645 ms` match / `13.078 ms` non-match); `≡_ℓ`: `valid=True`, coarsening/boundary/grain all `False` | All non-timeout algorithms 100% agree; `folded_qe` and `folded_mbqi` on continuous `QF_LRA >= 4` excluded per §3.3 | See per-suite SLAs |

### 8.5 Suite W5 — All 6 Part VII Exact Constructions

| Test ID | Construction (Part VII) | Z3 Fragment & Inputs | Expected Verdicts & Outputs | Runtime SLA |
|---|---|---|---|---|
| `W5-01` | Two-balance linear kernel + `(I4)` | `QF_LRA` over `z = (x, b_A, b_B) >= 0`, `M = [[1,1,0],[1,0,1]]` | `two_balance_diff_id_z3 = "unsat"` (`b_B - b_A` identified); `two_balance_x_not_id_z3 = "sat"` (`x` unidentifiable); `I4_repeat_row = "sat"`, `I4_independent_cal = "unsat"` | `<= 100 ms` |
| `W5-02` | Mod-3 23-token obstruction `(O1)` vs divisible contrast | `QF_LIA` 1-token transfers over `Z_{>=0}^3`, `I(z) = (z0+z1+z2) mod 3`, `sum=23`; vs `QF_LRA` `Q_{>=0}^3` | `mod3_invariant_preserved = "unsat"`, `mod3_23_tokens_unreachable = "unsat"`, `mod3_divisible_contrast = "sat"` (`23/3`) | `<= 100 ms` |
| `W5-03` | Eliminative explanation: zeroed couplings vs deletion | `D_elim` (`k_rival: m = kappa * x`, `kappa=0` baseline blocker, `switch_on` contrast): `E_zero_coupling` vs `E_deleted_comp` | `eliminative_zeroed_coupling`: `Account = True` (`F1=F2=A=NC=NV=True`); `eliminative_deleted_component`: `Account = False` (`F1=F2=A=NC=False, NV=True`) | `<= 100 ms` |
| `W5-04` | `3 × 3` skew-symmetric formal contract | `QF_NRA` 6-term Leibniz `det3` under `skew3`, `I_3`, `2×2` skew, nonzero witness `[[0,1,0],[-1,0,0],[0,0,0]]`; + 4-edit formal `D_skew_formal` | `skew3_leibniz_always_singular_z3 = "unsat"`; `I_3` `det=1` (`sat`); `2×2` `det=1` (`sat`); nonzero witness `sat`; `skew3_formal_account`: `Account = True` (`F1=F2=A=NC=NV=True`) | `<= 150 ms` |
| `W5-05` | Constitutive `Rule ⊆ Z × Σ` | `D_constitutive_rule` (`world_1`, `rule_flip`) | `world_edit_invariant = True`, `rule_edit_variable = True` (separated from causal signature under `(K)`) | `<= 50 ms` |
| `W5-06` | Shadow production vs identification (`s = h * c`) | Reparameterized `c = cot θ > 0` in `QF_NRA` (`shadow_qfnra`) + discrete `D_shadow` | `inputs = ['c','h','s']`, `downstream = [('s','c'),('s','h')]`, `outputs = [('s','comp_shadow')]`, `observations = []`; `infer_respect(QProd(['h']), C_id) == 'misposed'` | `<= 100 ms` |

### 8.6 Suite W6 — Part XV Refutation Workbench: 12 Theorems, Hypothesis Drops, Attacks A–E & Metamorphic Suite

#### 8.6.1 All 12 Part XV Theorem Checks & Minimal Hypothesis-Drop Regressions (`SLA <= 2,000 ms` total; verified `0.754–1.017 s`)

| Test ID | Part XV Theorem / Derivation | Full-Hypothesis Check | Hypothesis Dropped -> Exact Minimal Counterexample | Edge-Case / Proposal Verification |
|---|---|---|---|---|
| `W6-T01` | Finite monotone theorem (Part VI) | Exhaustive `26` monotone families (`n=1..3`) + Z3 `n=4` universal `"unsat"` | Drop upward closure (keep `Γ ∈ S`): `Γ={0,1,2}, S={{0},{0,1,2}}` -> `critical_singletons=[1,2] ≠ [0]=union_min_S` | Confirms finiteness + `Γ ∈ S` + upward closure (`CFS-S08`) |
| `W6-T02` | Block theorem (Part VI) | Exhaustive `26` monotone families (`n=1..3`) | Drop upward closure: `Γ={0,1,2}, S={{0},{0,1,2}}` -> `K=[1]` misses `min_S=[[0]]` yet is a critical block | `∅ ∉ S` enforced by `NonCircular` |
| `W6-T03` | `(I2)` Feature factorization (Part VII) | Exhaustive `729` finite `(g, f)` maps (`\|Z\|=\|Y\|=\|Y'\|=3`) | Drop single-valued fibre: `g(0)=g(1)=0, f(0)=0, f(1)=1` (`"unsat"` for `f_bar`) | Verifies `CFS-S09` `S-I2`: `f_bar` typed on attainable `g[Z] -> Y'` |
| `W6-T04` | `(I3)` Linear kernel criterion (Part VII) | Z3 `QF_LRA` `M z1 = M z2 => u^T z1 = u^T z2` | Drop kernel inclusion on $\mathbb{R}_{\ge 0}^3$: `z1=(1,0,0), z2=(0,1,1)` (`"sat"`) | Bounded `Z={0,1}^2` `M=[[1,2]], u=[1,0]` has `ker M ⊈ ker u^T` yet `z_1` identified (`"unsat"`) |
| `W6-T05` | `(O1)` Step-invariant obstruction (Part VII) | Z3 universal 3-step invariance on 4-node graphs (`"unsat"`) | Drop step invariance on edge `0→1` (`"sat"` reachability across `I`) | Invariance on disconnected components does not certify reachability |
| `W6-T06` | `(T2)` Trajectory Lipschitz bound (Part VIII) | Z3 `QF_LRA` universal induction `n=0..4` (`"unsat"`) | Drop $\Lambda=1$ via `T(y)=2y` (`e0=1, eps=0, e1=2 > 1`, `"sat"`) | Enforces `Λ >= 0` & metric triangle inequality (`CFS-S09`) |
| `W6-T07` | `(CT2)` Retention fixed point (Part XII) | `300` diverse finite nondeterministic `Exec` systems (`RetReal ⇔ C ⊆ Φ(C)`, union = GFP) | Drop `Exec ≠ ∅`: deadlocked `z0` (`Exec(0,0)=[]`) falsely passes `Phi_deadlock({0})` | Enforces `dom T ≠ ∅` & `Exec ≠ ∅` (`CFS-S09`) |
| `W6-T08` | `(FC)` Graded composition bound (Part V) | Z3 `QF_LRA` universal over finite `C, C'`, arbitrary `w >= 0`, `f: C → C'` (`"unsat"`) | Drop pushforward `w'_K` (uniform `w'=(1,1)` with `w=(9,1)`): `err_comp = 0.9 > 0.5 = bound` | Strict inequality witness `0.5 < 0.5 + 0.5` |
| `W6-T09` | Derivation 1 + Corollary (Part XVI) | `(F1)` implies translated signatures unconditionally (`True`) | Drop `Repl` alignment (`t09_deriv1` `noop_repl_j` vs `no_repl_k`): **`F1=True` yet `K=False`** | Enforces `CFS-S02` Corollary `Repl`/`PortSet` + full domain bijection |
| `W6-T10` | Derivation 2 (Part XVI) | Matched `(F1),(F2),(A)` agree on `Ans` and `D` (`True`) | Drop matched anchors (`k1` vs `k_all`): agrees on `C`, `kind_diff = True` (`(K)=False`) | Inherits `CFS-S02` `Repl` alignment |
| `W6-T11` | Derivation 3 + Corollary (Part XVI) | Aspect-locked `r^{-1}[r[H]]` Z3 `"unsat"` | Drop aspect-factoring (`"sat"`); drop *"under a fixed boundary"* (`b1 ≠ b0`, `"sat"`) | Tightness of fixed-boundary hypothesis verified |
| `W6-T12` | Derivation 11 composition (Part XVI) | Intermediate subsets `(F1)` without bg leakage -> composite `(F1)=True` | Drop `{k1, k2}` `(F1)` -> `m12` `(F1)=False`; drop bg compatibility (`t12_deriv11_and_bg` `k_bg ∈ assembly_background` touching `∂λ'(m1)`) -> `t` passes `(F1)` (`Sol^{pure}_{E|{k1}}`) and `(F2)` yet **`t' ∘ t` fails `(F1)`** (`forward_only=[[1]]`) | Enforces `CFS-S03` background compatibility $\operatorname{Sol}_{(E|\Gamma)|\lambda'(U)} = \operatorname{Sol}_{E|\lambda'(U)}$, `λ ≠ ∅`, `(τ×σ)[C_D] ⊆ C_E` |

#### 8.6.2 Bounded Attack A–E Probes & 300-Trial Metamorphic Gate

| Test ID | Probe / Gate | Execution Scope | Expected Result & Regression Invariant | SLA |
|---|---|---|---|---|
| `W6-AttA` | Attack A Bounded Candidate Enumerator | `12` small 1-/2-/3-component candidates over `D: x -> y` | `Cand_1port_1_1` passes `(F1)∧(F2)∧(A)∧Clause2∧NonVacuous` and is blocked **only** by Clause 1; `Cand_dummy_port_lump` fools naive `len(V_aux)>0` and is **blocked by `NC++`** (`dummy_port_blocked_by_strengthened_clause1=True`); decoy port `k_decoy` rejected by `(F1)`; padded `Cand_decomp_padded_dup` passes `(E)` with `min_supports=[['k_law_dup','kx'],['klaw','kx']]` | `<= 300 ms` |
| `W6-AttB` | Attack B Eliminative vs Global Parity | `D_parity_absence` deletion vs `E_zero_coupling` | Deleting `j_par` blows relation size `2 -> 8`, violating `(F1)/(F2)` by `(O)`; absence lacking local coupling slot forces `\|Γ\|=1` global anchor | `<= 50 ms` |
| `W6-AttC` | Attack C Label-Relabelling Enumerator | `9` labelings `(0,1)/(1,0)/("L","R") × (0,1)/(1,0)/("off","on")` | `9/9` return `(Account=True, K_iso=True)`; zero label sensitivity | `<= 150 ms` |
| `W6-AttD` | Attack D Selection-History Ambiguity | `16` Boolean transports on `C={0..3}, H={0..1}` | `T_all` leaves `4` survivors on `C \ H`; `T_aspect` (`r(i)=i%2`) leaves `1` survivor; encoding target/defect inside `H` violates Part IV non-representation | `<= 50 ms` |
| `W6-AttE` | Attack E Question-Finding (`D_C`) | `D_C_sens -> D_C_ext` closure organization | `C_sens -> C_ext` produces distinct `Sol_D` (`attack_E_D_C_sens_to_ext_distinct=True`); vacuous/relabelling-only mutation blocked by `CFS-S07` (`New(D_C) ∧ NonVacuous`) | `<= 50 ms` |
| `W6-Meta` | Metamorphic Random-Relabelling Gate (Deriv. 8) | `100` random structure-preserving relabellings each (`seed=42`) on Derivation 10 `P`, `xor_masker`, and `shadow_qfnra` | **`300 / 300 PASS`**: 100% exact isomorphism of `inputs`, `downstream`, `outputs`, `observations`, and `Account` verdicts under arbitrary permutation of `V, J, A, B` and `EnumSort` symbols | `<= 60,000 ms` (`45,583.6 ms` verified across `300` trials) |
