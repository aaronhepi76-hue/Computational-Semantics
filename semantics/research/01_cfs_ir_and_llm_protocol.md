---
title: "Track R1: CFS-IR Formal Grammar, Type Discipline, and LLM Driver Protocol (Gap 1 & CFS Strengthening)"
created: 2026-12-05
status: verified
method: "LLM-assisted formal specification, Pydantic/JSON-Schema auditing, Z3 compiler prototyping, and external source verification; see ADR-0005"
tools:
  - python 3.12.16
  - pydantic 2.14.4
  - jsonschema 4.26.0
  - z3-solver 5.5.0
  - curl
  - google_search
  - google:browse
sources:
  - semantics/claude_fable_semantics.md
  - semantics/audit/00_audit_summary.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/02_citations_and_tool_claims.md
  - semantics/audit/03_repo_crosswalk.md
  - semantics/research/00_gaps_1_2_5_research_agenda.md
  - research_notes/Symbolic cognition across minds and machines/11_neurosymbolic_planning.md
  - semantics/research/verification/01_cfs_ir_and_llm_protocol.json
layer: semantics (research specification; see ADR-0005)
---

# Track R1: CFS-IR Formal Grammar, Type Discipline, and LLM Driver Protocol

## 1. Purpose, Mission Alignment, and Audit Guardrails

Under [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md), this research report addresses **Track R1 (Gap 1)** of the [Gaps 1, 2, and 5 Research Agenda](00_gaps_1_2_5_research_agenda.md) with two coupled objectives:

1. **Harness Design (Gap 1):** Specify an unambiguous, zero-`eval()` intermediate representation (`CFS-IR`) and a Model Context Protocol (`MCP`)-compatible LLM driver tool protocol that compiles deterministically into `Z3` (`5.5.0`) and `Clingo` (`5.8.3`) while enforcing strict JSON Schema compatibility across constrained-decoding engines and provider APIs.
2. **CFS Stress-Testing & Strengthening:** Formalize the prose clauses of [`claude_fable_semantics.md`](../claude_fable_semantics.md) (hereafter **CFS**) Parts II–V and IX–XIV into decidable type/logic structures, surfacing edge cases, implicit preconditions, and ambiguity points as explicit **Candidate Strengthenings to CFS** (Section 7) without mutating the versioned baseline.

To avoid repeating the errors diagnosed in [Audit 01](../audit/01_fidelity_to_semantics.md)–[Audit 03](../audit/03_repo_crosswalk.md):

- **`CFS-IR` is a harness engineering construct, not a CFS primitive (Audit 01 `m5`).** Every construct inside `CFS-IR` maps explicitly to CFS's Part XIV dependence hierarchy, keeping the two primitives $\Theta$ and $\mathcal{N}$ strictly external (`"unsettled"` when omitted, Audit 01 `M1`, `C3`).
- **Fixed wiring across admitted edits (Audit 01 `M4`).** Admitted edits $a \in A$ replace component relations over fixed $(V, J, (V_j)_{j \in J})$, with deletion represented as the full relation $\prod_{v \in V_j} X_v$.
- **All five `(E)` conditions and ordered provenance (Audit 01 `C1`–`C2`).** `CFS-IR` models `QueryAST`, `(A)` pushforward through $\pi$, `NonCircular`, `NonVacuous`, and ordered provenance (`Sel → Con → Ind → Dec → Acc`) as first-class typed objects.
- **Syntax compliance is not semantic fidelity (Audit 03 `A1`–`A2`, `F1`).** Grammar-constrained decoding eliminates JSON/syntax errors (`llguidance`, `XGrammar 2`), not semantic mistranslation; therefore the protocol pairs two-phase unconstrained deliberation with deterministic Z3 sanity echoes and 100-trial random-relabelling metamorphic invariance checks (Derivation 8).

All empirical measurements reported below were executed in the reproducible scratch lab [`r1_ir_experiments.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r1_ir_experiments.py) against `python 3.12.16`, `pydantic 2.14.4`, `jsonschema 4.26.0`, and `z3-solver 5.5.0` (zero `eval()`, zero `exec()`, zero repository production code).

---

## 2. RQ1.1 — Multi-Sorted Decidable Relation & Expression AST (`CFS-IR`)

### 2.1 Why a Multi-Sorted Type System and Stratified Fragments?

CFS Part II defines an organization $D = (V, (X_v)_{v \in V}, J, B, A, L)$ where each port domain $X_v$ is nonempty and values *"may be paths, functions, fields, proofs or histories"*. As Audit 01 (`m2`) notes, unrestricted higher-order domains and arbitrary first-order constraints are undecidable. `CFS-IR` therefore explicitly declares its decidable finite- and arithmetic-fragment envelope for Slice 1:

1. **Decidable `PortSort` Algebra:**
   - `BoolSort` (`kind: "bool"`): $\mathbb{B} = \{\bot, \top\}$, cardinality $2 \ge 1$. Compiles to `z3.BoolSort()`.
   - `EnumSort` (`kind: "enum"`, `symbols: list[str]` with `len >= 1` and uniqueness validator): finite labelled domain. Compiles to `z3.EnumSort(sort_id, symbols)`.
   - `IntRangeSort` (`kind: "int_range"`, `lo <= hi` statically validated): bounded integer interval $\{lo, \dots, hi\}$, cardinality $hi - lo + 1 \ge 1$. Compiles to `z3.IntSort()` guarded by `And(v >= lo, v <= hi)` (preserving exact linear arithmetic compatibility without bitvector wraparound bugs).
   - `FiniteSetSort` (`kind: "finite_set"`, `universe_size: int` in `[1, 64]`): powerset $\wp(\{0, \dots, N-1\})$, cardinality $2^N \ge 2$. Compiles to **`z3.BitVecSort(N)`**, representing each subset as a single Z3 bitmask variable rather than an extensional array or $N$ split ports.
   - `IntSort` (`kind: "int"`, optional `lower_bound <= upper_bound`): unbounded/half-bounded $\mathbb{Z}$ (`QF_LIA`), e.g. Part VII's 23-token mod-3 obstruction.
   - `RealSort` (`kind: "real"`, flags `nonnegative`, `strictly_positive`): $\mathbb{R}$, $\mathbb{R}_{\ge 0}$, or $\mathbb{R}_{>0}$ (`QF_LRA`/`QF_NRA`), e.g. Part VII's two-balance kernel ($\mathbb{R}_{\ge 0}^3$) and shadow relation.
   - `TupleSort` (`kind: "tuple"`, `field_sorts: list[ScalarPortSort]` with `len >= 1`): non-recursive finite Cartesian product of scalar sorts (nonempty by product of nonempty sorts), flattened into typed scalar Z3 sub-variables `pid__f0, pid__f1, ...` so `QF_LRA`/`QF_NRA`/`qe` work natively without algebraic-datatype quantifier friction.

2. **Static Safety Checks Prior to Solving:**
   - **Domain nonemptiness ($X_v \neq \varnothing$):** Checked both syntactically (`len(symbols) >= 1`, `lo <= hi`) and semantically via per-port Z3 satisfiability checks before assembling $D$.
   - **Footprint containment (`FootprintViolationError`):** During deterministic compilation (`CompiledOrg.compile_expr`), every `ExprVar(port_id)` occurring in a relation entry for component $j$ is verified to lie in $V_j$ (excluding statically bound `finite_forall` index variables).
   - **Zero `eval()`:** Expressions parse into a closed Pydantic union (`FlatExprNode`) and compile by structural recursion over AST tags—never via Python `eval()` or string interpolation into SMT-LIB.

### 2.2 Explicit Tuple Tables (`ExtRel`) vs. Symbolic ASTs (`SymFiniteRel`, `SMTRel`)

`CFS-IR` provides four tagged `RelationSpec` constructors:

| Constructor | Semantic Meaning | Best-Fit Workload | Failure / Blowup Mode |
|---|---|---|---|
| `ExtRel(rows)` | Finite disjunction of ground tuples $\bigvee_{r \in \text{rows}} \bigwedge_{i} v_i = r_i$ | Small lookup tables (Part V 3-component witness, Derivation 9 gates, Part VII finite constitutive `Rule`) | Exponential blowup on Cartesian/powerset footprints; cannot encode infinite $\mathbb{Z}, \mathbb{R}$ |
| `SymFiniteRel(expr: ExprDAG)` | Quantifier-free Boolean / `IntRange` / `BitVec(N)` DAG with compile-time unrolled `ExprFiniteForAll` (`[lo, hi] <= 64`) | Combinatorial finite presheaves (Derivation 10 continuity & `BitVec(6)` occupancy sensor) | Requires bounded universe size for `ExprFiniteForAll` |
| `SMTRel(fragment, expr: ExprDAG)` | Quantifier-free arithmetic over `QF_LIA`, `QF_LRA`, `QF_NRA`, or `QF_BV` | Part VII two-balance kernel (`QF_LRA`), mod-3 tokens (`QF_LIA`), algebraic shadow (`QF_NRA`) | Transcendentals (`cot`, `sin`, `exp`) fall outside `QF_NRA` |
| `FullRel` | Total footprint relation $\prod_{v \in V_j} X_v$ (`True` under domain guards) | Component deletion in `Repl(a)` and unconstrained exogenous inputs | Cannot filter tuples without replacing `FullRel` |

**Empirical Benchmark (`r1_ir_experiments.py` Exp 2):**
- **Derivation 10 6-Cell Occupancy Sensor (`sens`):** An explicit tuple table (`ExtRel`) over `sens`'s 11-port footprint (`6` cell positions $p_1[0..2], p_2[0..2] \in \{0..5\}$ and `5` subset ports $m_{\text{occ}}[1..2], \operatorname{occ}[0..2] \in \wp(\{0..5\})$) spans a combinatorial universe of $6^6 \times 64^5 = 50,096,498,540,544$ candidate tuples (and even functional valid sensor rows number $6^6 \times 64^2 = 191,102,976$ tuples across `m_occ_1, m_occ_2`), making explicit `ExtRel` generation infeasible for an LLM or solver. Compiled via `SymFiniteRel` using `FiniteSetSort(universe_size=6)` (`z3.BitVec(6)`) and three compile-time unrolled `ExprFiniteForAll(lo=0, hi=5)` nodes (`5` top-level `ExprDAG` nodes total), the full 15-port, 8-component Derivation 10 `P` organization serialized, round-tripped through Pydantic `2.14.4` and `Draft202012Validator`, validated all domain-nonemptiness and cylinder constraints, compiled to Z3, and solved both baseline and `occlude(2)` in **`411.87 ms`** (`355.82 ms` compile+validate), returning exact occupancy sequences `[[1, 5], [2, 5], [3, 5]]` and `[[1, 5], [5], [3, 5]]`.
- **Part VII Witnesses:**
  - *Two-balance kernel (`QF_LRA`, $\mathbb{R}_{\ge 0}^3$):* Z3 verifies $b_B - b_A$ is uniquely identified (`unsat` that differing $b_B - b_A$ share readings) while $x$ is unidentifiable (`sat`).
  - *23-token mod-3 obstruction (`QF_LIA`):* Z3 verifies equal 3-way split of 23 nonnegative integers is `unsat`.
  - *Transcendental Shadow Boundary (`s = h cot θ` on `h > 0, 0 < θ < π/2`):* Because $\cot\theta$ falls outside decidable `QF_NRA`, `CFS-IR` enforces strict fragment honesty: transcendental functions are rejected unless accompanied by a declared order-isomorphic algebraic reparameterization $c = \cot\theta \in (0, \infty)$ turning $s = h \cdot c$ into exact `QF_NRA` (`nlsat`)—or explicitly tagged for external real-QE / graded `(FS)`/`(T2)` approximation. In `Exp 2`, Z3 `QF_NRA` solved the reparameterized shadow organization cleanly and derived `downstream = [('s', 'c'), ('s', 'h')]`, `outputs = [('s', 'law_shadow')]`.

---

## 3. RQ1.2 — Partial Edit Algebra $A$, `Repl(a)`, and Derived Role Decidability

### 3.1 Formalization of Partial Monoid $A$ and Port-Setting Cylinder Check

To respect Audit 01 `M4`, `OrganizationIR` fixes `ports`, `components`, and component `footprint`s across all edits $a \in A$:

- **Identity & Partial Composition:** `identity_edit` ($1$) satisfies $\operatorname{Repl}(1) = \varnothing$. Composition $a_2 \circ a_1$ is represented as a partial table `compose_table` (with implicit identity laws $1 \circ a = a \circ 1 = a$). Static validation verifies **Kleene partial associativity**: whenever $a_3 \circ a_2$ and $a_2 \circ a_1$ are both defined, $(a_3 \circ a_2) \circ a_1$ is defined iff $a_3 \circ (a_2 \circ a_1)$ is defined, and they coincide.
- **Baseline Inheritance & Deletion:** For any $(j, a, b)$, if $j \notin \operatorname{Repl}(a)$, `CompiledOrg.get_effective_rel_spec` inherits $L_j(1, b)$. If $j \in \operatorname{Repl}(a)$ and no explicit override relation is supplied (or `EditCompDeleteTag`), it compiles to `FullRel` ($\prod_{v \in V_j} X_v$).
- **Port-Setting Edits vs. Reporting-Relation Edits:** CFS Part II stipulates: *"An edit that sets a port replaces the component assigning that port; it does not add an equation beside an incompatible one."* Because `CFS-IR` components are undirected relations over footprints $V_j$, a naive edit that merely conjoined $v = c$ to $L_j(1, b)$ would retroactively constrain other ports in $V_j \setminus \{v\}$. Therefore, for every `EditPortSetTag(port_id=v, assigned_comp_id=j, target_values=S_v)`, `CompiledOrg.validate_static_and_algebra()` proves in Z3 for every $b \in B$ that $L_j(a, b)$ is a **pure cylinder set over $v$**:
  $$\forall z \in \prod_{u \in V_j} X_u,\quad z \in L_j(a, b) \iff z_v \in S_v.$$
  Both `displace_1_0` and `set_occ2_empty` in Derivation 10 pass this Z3 cylinder check (`True`). Reporting-relation edits (`EditReportingTag`) replace only the reporting/masking component $j_r$ while leaving the reported source port invariant.

### 3.2 Exact Z3 Decision Procedures for All 4 Derived Roles (and Collider-Bias Discovery!)

Using quantifier-free CEGAR projection blocking (`projections_equal`, falling back to `z3.ForAll` only when $>64$ distinct projected points exist), `derive_roles` decides all four Part II predicates:

1. **`IsInput(v, A)`:** Exists $a \in A$ with `EditPortSetTag` setting $v$ alone.
2. **`IsDownstream(w, u, C)`:**
   - *Clause 2:* $C$ contains at least one edit setting $w$ without setting $u$, and for every such $(a_w, b) \in C$, $\operatorname{proj}_u \operatorname{Sol}_D(a_w, b) = \operatorname{proj}_u \operatorname{Sol}_D(1, b)$.
   - *Clause 1 (unmasked):* Some $(a_u, b) \in C$ setting $u$ **alone** moves $w$: $\operatorname{proj}_w \operatorname{Sol}_D(a_u, b) \neq \operatorname{proj}_w \operatorname{Sol}_D(1, b)$. (Crucial constraint discovered in `r1_ir_experiments.py`: allowing a composite multi-port edit $\{u, u'\}$ in unmasked Clause 1 would falsely blame $u$ when $w$ depends only on $u'$!)
   - *Clause 1 (XOR masking proviso):* Part II says *"make the first comparison with $u'$ held at one of its values, provided the edits being compared leave the values $u'$ takes unchanged."*
3. **`IsOutput(w, j, C)`:** $j$ assigns $w$ (via `EditPortSetTag` replacing $\{j\}$) and $\forall u \in V_j \setminus \{w\},\ \operatorname{IsDownstream}(w, u, C)$ (guarded by $|V_j| \ge 2$).
4. **`IsObservation(v, u, C, A)`:** $\operatorname{IsDownstream}(v, u, C)$ and $\exists a_r \in A$ (`EditReportingTag`) such that $\operatorname{proj}_u \operatorname{Sol}_D(a_r, b) = \operatorname{proj}_u \operatorname{Sol}_D(1, b)$ while $\operatorname{proj}_v \operatorname{Sol}_D(a_r, b) \neq \operatorname{proj}_v \operatorname{Sol}_D(1, b)$.

**Key Live Discovery (`r1_ir_experiments.py` Exp 3): Observational Solution Slicing Fails via Collider Bias!**

We tested three masking modes (`none`, observational `slice` on $\operatorname{Sol}_D \cap \{z_m = c\}$, and `interventional` edit conditioning comparing $a_u \circ a_m$ vs. $a_m$ in $C$) on two Boolean benchmarks:

| Benchmark | `masking_mode="none"` | `masking_mode="slice"` (Observational) | `masking_mode="interventional"` ($a_u \circ a_m$ vs $a_m$) |
|---|---|---|---|
| **XOR Gate** ($w = u \oplus u'$) | `[]` (misses masked dependence) | `[('u','up'), ('up','u'), ('w','u'), ('w','up')]` (**2 false positives!**) | `[('w','u'), ('w','up')]` (**exact**) |
| **Collider Trap** ($u' = u \oplus v,\ w = v$) | `[]` | `[('up','u'), ('w','u')]` (**false positive `w` downstream of `u`!**) | `[]` (**exact**) |

Why did `slice` fail even on the canonical XOR gate? Because under `set(u', 0)`, the marginal projection of the output port $w$ remains $\{0, 1\}$ (unchanged from baseline!), so `slice` treats $w$ as an eligible masking port $m$ and slices on $w=0$, inducing spurious collider correlation between independent inputs $u$ and $u'$. Worse, in the 4-port **Collider Trap** ($u, v$ independent inputs, $u' = u \oplus v$, $w = v$), $u'$ is downstream of $u$ while its marginal $\operatorname{proj}_{u'}\operatorname{Sol}_D = \{0,1\}$ stays **unchanged** under `set(u, 1)`—so the unchanged-marginal proviso fails to block slicing on $u'$, causing Berkson's-paradox correlation between $u$ and $v=w$ and falsely inferring `IsDownstream(w, u)`! By contrast, **interventional edit conditioning** ($a_u \circ a_m$ vs $a_m$) cuts incoming causal edges into $m$ and yields **zero false positives** across both circuits. (This directly motivates **Candidate Strengthening CS3** in Section 7.)

**Derivation 10 `M12` Verification (`Exp 3`):**
- *Variant A (bare edits `1, displace_1_0, occlude_2, occlude_3`):* `downstream = []`, `observations = []` (confirming Audit 01 `M12`: without an occupancy-setting edit, `IsDownstream(occ_2, p1_0)` does not follow formally).
- *Variant B (`+ set_occ2_empty` cylinder on `sens`):* `downstream = [('occ_2', 'p1_0')]`, `observations = [('occ_2', 'p1_0')]` (both `IsDownstream` and `IsObservation` hold rigorously).

### 3.3 Boundary-Baseline Closure Nuance

Part II defines downstream comparisons at $(a_u, b) \in C$ against $\operatorname{Sol}_D(1, b)$, whereas Part III only guarantees $(1, b_0) \in C$. When $b \neq b_0$ appears in $C$ without $(1, b) \in C$, comparing against $(1, b)$ either reads outside the declared contract $C$ or fails if $(1, b)$ is omitted. `CFS-IR` recommends enforcing **Boundary-Baseline Closure** (`(a, b) ∈ C => (1, b) ∈ C`) on interventional contracts (**CS2**).

---

## 4. RQ1.3 — Closed Typed Query Algebra $\mathcal{Q}$, Pushforward Along $\pi$, and `QRange_C(t)`

### 4.1 Closed `QueryAST` Covering All 5 CFS Question Respects

In CFS Part III, a question is $p = (D, C, b_0, \mathcal{Q}, O_p, \rho_p)$ with answer profile $\operatorname{Ans}_p(a, b) = \mathcal{Q}(D, a, b) \in Y_p$, and *"What a question asks... is fixed by the type of $\mathcal{Q}$ and the shape of $C$, not by a label."* `CFS-IR` encodes a closed 5-variant `QueryAST`:

1. **`QProd(target_ports, partition_map)`** (*Production*): Computes $\operatorname{proj}_W \operatorname{Sol}_D(a, b)$ (or quotient partition labels over $W$). Respect classifier `infer_respect` checks that $C$ contains mechanism replacements or port-setting edits outside $W$ that **actually vary $\operatorname{proj}_W \operatorname{Sol}_D$**; in `Exp 4c`, testing `QProd(["h"])` against the shadow identification contract `C_id = {1, set_s_10}` returns `respect="misposed"`, automatically catching Part V's reversed-calculation error!
2. **`QId(obs_ports, feature_expr, obs_value, mode)`** (*Identification `(I1)`–`(I3)`*): Computes observation fibre $Z_y(a,b)$, feature image $f[Z_y(a,b)]$, or singleton identification truth value coupled with reporting/calibration edits (`(I4)`).
3. **`QObs(start_pred, goal_pred, step_comp, invariant_expr)`** (*Obstruction `(O1)`*): Returns reachability truth value (`Bool`), certified `False` in Z3 when `invariant_expr` is conserved across `step_comp` and separates `start_pred` from `goal_pred`.
4. **`QRule(rule_comp, state_ports, status_ports, query_state)`** (*Rule-status*): Evaluates fibre of constitutive relation $\mathrm{Rule} \subseteq Z \times \Sigma$ under world-vs-rule edits.
5. **`QPurposeAR(effect_ports, action_port, context_port, action_val, context_val, goal_pred)`** (*Purpose-achievement `(AR)`*): Evaluates $\mathcal{R}[a, b; \text{act}, k] \neq \varnothing \land \mathcal{R}[a, b; \text{act}, k] \subseteq G[k]$ strictly independently of $\mathcal{N}$.

In `Exp 4d`, all 5 constructors classified deterministically into `['production', 'identification', 'obstruction', 'rule_status', 'purpose_achievement']` and `QPurposeAR` passed Z3 `(AR)` verification (`True`).

### 4.2 Exact Mathematical Rule for Reading $\mathcal{Q}$ on $E|\Gamma$ Through $\pi$ in `(A)`

Part V's Question Fidelity condition `(A)` requires:
$$\operatorname{Ans}_{E|\Gamma}(\tau(a), \sigma(b)) = \operatorname{Ans}_p(a, b) \qquad \forall (a,b) \in C,$$
stating *"The query $\mathcal{Q}$ is held fixed and read on $E|\Gamma$ through $\pi$; an account of a different query is not an account of this one."*

Formalizing this reveals a sharp precision gap in CFS Part V when $V_E \neq V_D$, $X_E \neq X_D$, or $\pi$ is a coarsening (as in Part V's own 3-component counterexample where $u \in \{0,1,2\}$ maps via $\pi(0)=\pi(2)=a, \pi(1)=b$ to $w \in \{a,b\}$):
- If an implementation required raw domain literal equality ($\{1\} = \{b\}$), every relabelled model would fail `(A)`.
- Conversely, if an implementation pushed $\operatorname{Ans}_p(a,b)$ forward under $\pi$ ($\pi[\operatorname{Ans}_p] = \operatorname{Ans}_{E|\Gamma}$) without checking injectivity, **any collapsing coarsening** (even a trivial constant map $\pi(u)=*$) would satisfy `(A)` on fine-grained queries $\mathcal{Q}$, breaking Part V's result that two faithful transports can differ in $\operatorname{QRange}_C(t)$!

**Exact Pushforward / Pullback Factorization Criterion:** Let $\psi_{\mathcal{Q}} : X_D \to Y_{\text{obs}}$ be the state observable or partition evaluated by $\mathcal{Q}$ (e.g., identity on $W_D$ for raw port projection, or partition label $\psi_{\mathcal{Q}}(z|_{W_D})$). Reading $\mathcal{Q}$ on $E|\Gamma$ through $\pi$ is well-defined and satisfies `(A)` iff:
1. **Factorization through $\pi$ ($\ker \pi \subseteq \ker \psi_{\mathcal{Q}}$):** $\forall z, z' \in X_D,\ \pi(z) = \pi(z') \implies \psi_{\mathcal{Q}}(z) = \psi_{\mathcal{Q}}(z')$. Equivalently, there is a unique induced query map $\psi_{\mathcal{Q}_E}$ on $\pi[X_D] \subseteq X_E$ with $\psi_{\mathcal{Q}} = \psi_{\mathcal{Q}_E} \circ \pi$ (requiring port-wise injectivity of $\pi$ on $W_D$ for unquotiented raw port queries).
2. **Contract-Wide Answer Equality:** For every $(a,b) \in C$, evaluating $\mathcal{Q}_E$ (using $\psi_{\mathcal{Q}_E}$) on $\operatorname{Sol}_{E|\Gamma}(\tau(a), \sigma(b))$ yields $\operatorname{Ans}_p(a, b)$.

**Empirical Verification on Part V's 3-Component Lattice (`Exp 4a, 4b, 4e`):**
Testing all $B_3 = 5$ set partitions of $\{0,1,2\}$ on $C_{\text{base}} = [(1, b_0)]$ (where both $t_{\text{fine}} = \mathrm{id}$ and $t_{\text{coarse}}$ satisfy `(F1)` and `(F2)`):
- $t_{\text{fine}}$ satisfies factorization and `(A)` on **all 5 partitions** ($|\operatorname{QRange}_{C_{\text{base}}}(t_{\text{fine}})| = 5$).
- $t_{\text{coarse}}$ ($\pi(0)=\pi(2)=a, \pi(1)=b$) passes `(A)` on **only 2 partitions** (`{{0,2},{1}}` and `{{0,1,2}}`), failing factorization on the 3 partitions separating `0` from `2` (`defect = pi collapses distinct query answers`). Thus $\operatorname{QRange}_{C_{\text{base}}}(t_{\text{coarse}}) \subsetneq \operatorname{QRange}_{C_{\text{base}}}(t_{\text{fine}})$ holds strictly!
- Under `C_del = [(1, b0), (del3, b0)]`, `sep1_{{0,2},{1}}` *is* factorizable through $\pi$ yet fails `(A)` at `(del3, b0)` (`{'1'} != {'1', '02'}`), directly reflecting the `{k1, k2}` `(F1)` failure (`singletons=[True, True, True]`, `whole=True`, `U={k1,k2}=False` in `Exp 4e`).

---

## 5. RQ1.4 — Full CFS Interface Envelope (`Θ`, `𝒩`, Provenance, `RepSet`, `(FS)`, `(T2)`)

`CFS-IR` enforces Part XIV's strict dependence stratification and eliminates Audit 01's `C1`, `C3`, `M1`, `M2`, `M5`, `M9`, `m14`, `m15` defects:

1. **External Primitives ($\Theta$ and $\mathcal{N}$) & `"unsettled"` Propagation (`M1`, `C3`):**
   - `ThetaInterface` carries explicit `provenance_source: Literal["theta_given", "stipulated"]` records for occurrences (`production_org_id` distinct from `current_org_id` for `(R)` vs. `Malfunction`), acyclic causal-precedence `HistoryRecord`s (validated DAG via DFS), `active_routes`, `SelectionThetaRecord`s (with `feedback_reactive` requiring non-null `time_index`, `m15`), `ConstructionWitness`es, `InductionThetaRecord`s, and `DeploymentRecord`s (requiring both `retained_under_CT1` and `exec_nonempty_on_all_legitimate_inputs`, `(CT1)`).
   - `NormativeInterface` encodes $\mathcal{N} \subseteq \mathrm{Act} \times K \times \mathrm{Rsn} \times \mathcal{V}_A$ tagged `"normative_given"` or `"stipulated"`.
   - Whenever $\Theta$, $\mathcal{N}$, or declared inputs (`O`, `P`, `scope_exclusions`, `normal_conditions`) are absent, `VerdictEnvelope.status` returns `"unsettled"` with explicit `unsettled_reasons` rather than guessing inputs from desired verdicts. All non-`"unsettled"` verdicts record every external dependency in `given: list[GivenDependency]`, ensuring `(G)`, `(P)`, `(EK)`, and `(R)` are always explicitly conditional (`C3`).

2. **Ordered Provenance (`Sel → Con → Ind → Dec → Acc`) & Relay-vs-Reconstruction (`C1`):**
   - `evaluate_provenance` applies Part IV clauses strictly in order: an LLM generate-and-filter / repair loop lacking an independently represented target available to a critic (`target_available_to_critic=False` or selection episode without represented $t, H, \rho$) classifies as `Selected`, never `Constructed` (`Exp 5`).
   - `check_relay_vs_reconstruction` checks in Z3 whether an acquired organization $D_{\text{acq}}$ agrees on encoded pairs $C_{\text{enc}}$ **and** tracks the source organization's constraint-change responses on unencoded edits $C_{\text{src}} \setminus C_{\text{enc}}$ (classifying frozen copies as `"relay"` and responsive organizations as `"reconstruction"`, `Exp 5`).

3. **`RepSet_{<e}`, `ScopeAndNormalLedger`, `NonVacuous`, `(FS)`, and `(T2)` (`M2`, `M5`, `M9`):**
   - `RepSet_{<e}` is derived strictly from valid `DeploymentRecord`s prior to event $e$ (`Exp 5` rejects `S_deadlock` with `exec_nonempty=False`, retaining `['S_0']`).
   - `ScopeAndNormalLedger` timestamps every `(indices, contract_pairs, scope_exclusions, normal_conditions)` entry against preceding failure events; narrowing `contract_pairs` after a failure triggers `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` rather than mutating the original claim (`Exp 5`).
   - `check_nonvacuous` verifies $\operatorname{Sol}_D(1, b_0) \neq \varnothing$, verifies every $a \in A \setminus C$ has a `ScopeExclusion`, and rejects identity/relabelling-only contracts (`Exp 5`).
   - `evaluate_fs_per_class` enforces Part V `(FS)` per contrast class $K \in \mathcal{K}$: in `Exp 5`, a detector failing on a $5\%$-weight rare class `K_rare` yields `aggregate_err = 0.05 <= 0.10` (`True`) while failing `(FS)` (`passes_FS = False`).
   - `TrajectoryBoundT2` computes $e_n \le \Lambda^n e_0 + \varepsilon \sum_{k < n} \Lambda^k$ (`1.1500` for $\Lambda=1.5, \varepsilon=0.1, e_0=0.2, n=3$).

---

## 6. RQ1.5 — LLM Structured Output, MCP Tool Protocol, and Empirical Schema Audit

### 6.1 Empirical Pydantic `2.14.4` & Cross-Provider JSON Schema Audit

Official documentation from Pydantic [@pydantic2026jsonschema], JSON Schema Draft `2020-12` [@jsonschema202012], OpenAI [@openai2026structured], Anthropic [@anthropic2026structured], Google Gemini [@gemini2026structured], `llguidance` [@llguidance2025], `XGrammar 2` [@li2026xgrammar2], and the `MCP` 2025-11-25/2026-07-28 specifications [@mcp2026tools], tested live with `pydantic 2.14.4` and `jsonschema 4.26.0` (`Exp 1`), exposes **four concrete Pydantic pitfalls** that break strict constrained decoding if ignored:

1. **`Field(discriminator=...)` emits `oneOf` + `discriminator`:** Pydantic emits `"oneOf"` and `"discriminator"`, which Anthropic explicitly rejects (`"Not supported: oneOf"`), OpenAI rejects, and `llguidance` supports on only `68%` of MaskBench schemas without `coerce_one_of: true`. Using plain `Union[A, B]` with explicit `kind: Literal["tag"]` emits clean `"anyOf"` + `$defs`, passing all providers.
2. **Default values omit fields from `required`:** Declaring `kind: Literal["var"] = "var"` or `x: int | None = None` omits the field from `"required"`, failing OpenAI strict mode and consuming Anthropic's strict budget (`<= 24` optional parameters and `<= 16` union-typed parameters per request). Omitting defaults (using `T | None` as a required nullable field) keeps `optional_properties = 0`.
3. **`dict[str, V]` emits schema-valued `additionalProperties`:** OpenAI and Anthropic require `additionalProperties: false` on every object (`ConfigDict(extra="forbid")`); Anthropic's Python/TS SDKs coerce `dict` to an empty `{}` object allowing zero keys. `CFS-IR` replaces all maps with validated key-value entry lists (`list[Entry]`).
4. **Recursive schemas fail Anthropic:** Anthropic returns HTTP `400` on recursive `$ref` cycles, and OpenAI caps nesting at `10` levels (`<= 5000` properties). Comparing three AST encodings in `Exp 1`:

| Probe Schema (`pydantic 2.14.4`) | JSON Bytes | `$defs` | `oneOf` / `anyOf` | `$ref` Cycle | OpenAI Strict | Anthropic Strict (`transform_schema()`) | `llguidance` / `XGrammar 2` |
|---|---:|---:|---:|---:|---|---|---|
| `DiscUnionProbe(Field(discriminator=...))` | 2,758 | 8 | 1 / 2 | `False` | `False` | `False` | `False` |
| `PlainUnionProbe` (no `discriminator`) | 2,647 | 8 | 0 / 3 | `False` | **`True`** | **`True`** | **`True`** |
| `DictMapProbe(dict[str, int])` | 193 | 0 | 0 / 0 | `False` | `False` | `False` | `False` |
| `EntryListMapProbe(list[Entry])` | 458 | 1 | 0 / 0 | `False` | **`True`** | **`True`** | **`True`** |
| `ExprAST_Recursive` | 691 | 1 | 0 / 2 | `True` | `True` ($\le 10$) | **`False`** | `True` |
| `ExprAST_Depth3_Unrolled` | 1,958 | 4 | 0 / 8 | `False` | `True` (depth $\le 3$) | `True` | `True` |
| **`ExprDAG_FlatSSA`** (chosen) | **5,557** | **14** | **0 / 4** | **`False`** | **`True`** | **`True`** (`raw: False`, 11 bounds) | **`True`** |

`ExprDAG_FlatSSA` eliminates schema recursion completely while supporting arbitrary expression depth and shared subexpressions via Pydantic topological acyclicity validation (`idx < self_idx`). Note that **Anthropic Strict** compliance requires Anthropic's SDK `transform_schema()` preprocessing (`anthropic_sdk_transformed_ok = True`) rather than raw JSON Schema submission (`anthropic_raw_strict_ok = False` on `ExprDAG_FlatSSA` and the five bound-bearing tools below), because `Field(ge=0)` / `Field(min_length=1)` emit `minimum`/`minLength` bounds that `transform_schema()` moves into field descriptions while Pydantic still validates them client-side [@anthropic2026structured].

### 6.2 Twelve-Tool MCP Protocol Specification & Handle-vs-Payload Trade-off

Every tool conforms to MCP Draft `2020-12` (`inputSchema` + `outputSchema` + dual `TextContent` and `structuredContent` + `isError: true` execution feedback, [@mcp2026tools]):

| MCP Tool | Primary Role & Part XIV Layer | `inputSchema` Bytes | Opt / Unions / Bounds | Draft 2020-12 / OAI / Anth (`SDK tx`) / LLG |
|---|---|---:|---:|---|
| `register_theta_inputs` | Ingest external $\Theta$ records (`theta_given`/`stipulated`) | 7,575 | 0 / 1 / 0 | `True` / `True` / `True` (`raw: True`) / `True` |
| `register_normative_relation` | Ingest external $\mathcal{N}$ tuples (`normative_given`/`stipulated`) | 999 | 0 / 0 / 0 | `True` / `True` / `True` (`raw: True`) / `True` |
| `declare_indices` | Append $(\ell, \beta, \Omega, C, \text{std})$ to `ScopeAndNormalLedger` | 2,212 | 0 / 1 / 0 | `True` / `True` / `True` (`raw: True`) / `True` |
| `define_organization` | Register $D = (V, (X_v), J, B, A, L)$; validate & echo $\operatorname{Sol}_D(1,b_0)$ | 14,797 | 0 / 7 / 16 | `True` / `True` / `True` (`raw: False`) / `True` |
| `derive_roles` | Compute `IsInput`, `IsDownstream` (interv.), `IsOutput`, `IsObservation` | 511 | 0 / 0 / 0 | `True` / `True` / `True` (`raw: True`) / `True` |
| `pose_question` | Register $p=(D,C,b_0,\mathcal{Q},O_p,\rho_p)$, `scope_exclusions`, `infer_respect` | 10,806 | 0 / 8 / 11 | `True` / `True` / `True` (`raw: False`) / `True` |
| `propose_account` | Register $(E, p, t, \Gamma)$ + `author_boundary_tag` (`inside_beta`/`outside_beta`) | 17,745 | 0 / 9 / 16 | `True` / `True` / `True` (`raw: False`) / `True` |
| `check_account` | Run `(F1)`, `(F2)`+$\tau$, `(A)` pushforward, `NonCircular`, `NonVacuous`, metamorphic | 366 | 0 / 0 / 2 | `True` / `True` / `True` (`raw: False`) / `True` |
| `check_support` | Evaluate $\mathsf{S}_{E,p}$, upward closure, `(B)`, `(D)` (Track R2 handoff) | 462 | 0 / 0 / 0 | `True` / `True` / `True` (`raw: True`) / `True` |
| `compose_transports` | Compute $t' \circ t$ with $\partial\lambda$ exposure check & `(FC)`/Account audit | 17,673 | 0 / 9 / 16 | `True` / `True` / `True` (`raw: False`) / `True` |
| `record_construction_witness` | Evaluate `Sel→Con→Ind→Dec→Acc`, relay test, `(New)`/`RepSet`, conditional `(G)/(P)/(EK)` | 2,341 | 0 / 0 / 0 | `True` / `True` / `True` (`raw: True`) / `True` |
| `submit_criticism` | Evaluate `(K1)` $\operatorname{Bearing} \iff \operatorname{Account}(\mathcal{E}_\kappa)$ & `(K2)/(K3)` update | 619 | 0 / 0 / 0 | `True` / `True` / `True` (`raw: True`) / `True` |

*(Operational guardrail for Anthropic requests: because Anthropic sums union-typed parameters across all `strict: true` tools in a single turn with a cap of `16`, requests batching multiple heavy schemas—`define_organization` [7 unions] + `pose_question` [8] + `propose_account` [9]—exceed `16` if sent simultaneously with `strict: true` on all tools; therefore the driver exposes only the phase-active tool(s) per turn or sets `strict: true` selectively on the active tool, staying $\le 9 < 16$ per turn, and passes schemas through `transform_schema()` rather than raw JSON Schema submission!)*

**Stateful Content-Addressed Handles vs. Stateless Full Payloads:**
Per MCP's *Stateful Tools* guidance [@mcp2026tools], immutable `sha256:` content-addressed handles (`org_sha256:...`, `q_sha256:...`) prevent silent mid-assessment mutation of frozen $(D, C, \mathcal{Q})$ (Audit 01 `M9`), cut multi-turn LLM payload tokens by an order of magnitude during conjecture–criticism–repair loops, and return actionable `isError: true` recovery messages on unknown/expired handles, while a single deterministic replay log of tool calls preserves full reproducibility.

### 6.3 Literature Grounding, Two-Phase Deliberation, and Repair Feedback

- **Two-phase unconstrained deliberation + CFG masking:** Tam et al. [@tam2024let] show format constraints during reasoning degrade LLM reasoning accuracy, while `JSONSchemaBench` [@geng2025jsonschemabench] documents up to 2x schema-coverage differences across constrained engines. `llguidance` (`~50 µs`/token, [@llguidance2025]) and `XGrammar 2` (`TagDispatch` + cross-grammar cache, [@li2026xgrammar2]) allow unconstrained scratchpad deliberation before triggering strict `CFS-IR` emission.
- **Python-aligned AST builders vs. raw solver strings:** Logic-LM [`pan2023logiclm` `verified/supported` (`11_p2`)] (`79.9%→85.8%` FOLIO, `32.6%→39.8%` AR-LSAT executability), FoVer [@pei2025fover], Lam et al. [@lam2024closer], and ASP-Bench [@szeider2026aspbench] (`58.5%` NL-ASP-200) motivate emitting typed `CFS-IR` JSON / Python builders rather than raw SMT-LIB or AnsProlog.
- **Closing the semantic mistranslation & label-sensitivity gap:** Planetarium [`zuo2025planetarium` `verified/supported` (`11_p2`)] (`96.1%` parseable, `94.4%` solvable, `24.8%` semantically correct), ITPEval [@wu2026itpeval], and Mystery Blocksworld [`valmeekam2023planning` `verified/partially` (`11_p1`), `verified/supported` (`09_p5`)] (`34.6%` vs `0.16%` zero-shot) prove syntax/solvability does not guarantee semantic fidelity or name invariance. Hence `define_organization` returns a **baseline sanity echo** (`Sol_D(1, b_0)` witnesses and derived roles) and `check_account` enforces **metamorphic random-relabelling invariance** (`Exp 5`: **100 random trials across Derivation 10 + XOR + Shadow `QF_NRA` = 300/300 PASS in `45,583.6 ms`**).
- **Actionable Counterexample Repair Feedback:** Stechly et al. [`stechly2025self` `verified/partially` (`11_p1`), `verified/supported` (`20_p4`)] show first-error sound-verifier feedback outperforms binary pass/fail (`87%` vs `60%` on Blocksworld) whereas LLM self-critique lowered accuracy in 3 of 4 domains (rising `40%→55%` in Blocksworld, still well below sound-verifier conditions, with `>95%` false-negative rates on graph colouring and Mystery Blocksworld). Every failing `check_account` returns typed witness feedback (`F1Counterexample(U*, a, b, direction, y_witness)`, `F2TauCounterexample`, `QueryPushforwardCounterexample`, `NonCircularityDefect`, `NonVacuityDefect`, `RelabellingInvarianceError`) rather than opaque `False`.

---

## 7. Candidate Strengthenings to CFS Surfaced by Formalization

Consistent with [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md), [`claude_fable_semantics.md`](../claude_fable_semantics.md) remains unchanged; the following formal clarifications and strengthenings are surfaced for author review:

| ID | Target CFS Part | Observed Formal Gap | Candidate Refinement | Formal / Empirical Evidence |
|---|---|---|---|---|
| **CS1** | Part II (*Organizations*) & Part V | Part II admits arbitrary ports ("paths, functions, fields, proofs") and assumes $X_v \neq \varnothing$, while solver decidability requires finite or algebraic fragments. | Explicitly stratify **semantic definitions** from **decidable fragments** (`Bool`/`Enum`/`IntRange`/`FiniteSet`, `QF_LIA`/`QF_LRA`/`QF_NRA`), requiring explicit algebraic reparameterization or graded approximation for transcendentals (`cot θ`) and explicit $X_v \neq \varnothing$ checks for intensional domains. | `Exp 2`: `BitVec(6)` `SymFiniteRel` compiles $5.0 \times 10^{13}$-tuple space in `411.87 ms`; `s = h·c` (`QF_NRA`) succeeds only after `c = cot θ > 0` reparameterization. |
| **CS2** | Part II (*Roles*) & Part III | Downstream comparisons use $(a_u, b) \in C$ against $\operatorname{Sol}_D(1, b)$, whereas Part III only guarantees $(1, b_0) \in C$. | Require **Boundary-Baseline Closure** $(a, b) \in C \implies (1, b) \in C$ for interventional contracts, or specify explicitly when $\operatorname{Sol}_D(1, b)$ is read outside $C$. | `derive_roles` fails to stay contract-internal if $(1, b) \notin C$ for $b \neq b_0$. |
| **CS3** | Part II (*Roles are derived*) | (i) Composite multi-port edits $\{u, u'\}$ in Clause 1 confound $u$ with $u'$; (ii) *"with $u'$ held at one of its values, provided the edits leave $u'$ unchanged"* is ambiguous between **observational slicing** and **interventional edit conditioning**. | Require unmasked $a_u$ in Clause 1 to set **$u$ alone**, and specify **interventional conditioning** ($a_u \circ a_{u'=c}$ vs $a_{u'=c}$ in $C$, or slicing strictly restricted to non-downstream $u'$). | `Exp 3`: Observational `slice` yields false positives `('u','up'), ('up','u')` on XOR and `('w','u')` on Collider Trap despite unchanged marginals; `interventional` is 100% exact. |
| **CS4** | Part II (*Organizations & Roles*) | Undirected footprints $V_j$ allow multiple components to share port $v$, making *"the component assigning $v$"* under-determined without consulting $A$. | Define `assigns(j, v)` explicitly via single-component port-setting replacements $\operatorname{Repl}(a)=\{j\}$ producing cylinder sets over $v$ (or require an explicit assignment map when $A$ lacks a port-setter for $v$). | Verified via Z3 cylinder-set checker (`Exp 2`) and Derivation 10 Variant A vs B (`Exp 3`). |
| **CS5** | Part III & Part V (`(A)`, `QRange`) | *"$\mathcal{Q}$ is held fixed and read on $E|\Gamma$ through $\pi$"* omits the measurability condition when $V_E \neq V_D$ or $\pi$ is a coarsening; naive $\pi[\operatorname{Ans}_p]$ would allow collapsing quotients to satisfy fine queries. | Require **Pullback Factorization** $\ker \pi \subseteq \ker \psi_{\mathcal{Q}}$ (or port-wise injectivity of $\pi$ on queried ports for unquotiented projections) before comparing $\operatorname{Ans}_{E|\Gamma} = \operatorname{Ans}_p$. | `Exp 4a`: On $B_3=5$ partitions of Part V's 3-comp witness, $t_{\text{fine}}$ answers 5 while $t_{\text{coarse}}$ answers only 2 quotient-measurable queries. |
| **CS6** | Part V (`(FS)`) | Contrast classes $\mathcal{K}$ need not cover $C$; an unflagged partial $\mathcal{K}$ can hide a failing region $C \setminus \bigcup \mathcal{K}$. | Keep per-class scoring `(FS)` and require explicit reporting of uncovered fraction $w(C \setminus \bigcup \mathcal{K}) / w(C)$ in the scope record. | `Exp 5`: Rare-class failure passes aggregate (`0.05 <= 0.10`) while failing `(FS)`. |
| **CS7** | Part V (`(FC)`), Part VIII (`(T2)`), Part XII | Part XII requires time-indexed fidelity under reactive target feedback, while `(FC)` and `(T2)` omit target time indices $D^{(n)}$. | Parameterize reactive targets as $D^{(n)}$ and require step-consistent couplings $(\tau_n, \sigma_n)$ when composing `(FC)`/`(T2)` across interactive/LLM loops. | Directly closes Audit 01 `m15` for multi-turn LLM harness episodes. |

---

## 8. Verification Provenance and Cited Sources

- **Reused repository verification records (`bibliography/verification/*.json`, `ADR-0002`):**
  - `pan2023logiclm` (`verified/supported`, `11_neurosymbolic_planning_p2.json`) — Logic-LM executability vs. semantic error plateau.
  - `zuo2025planetarium` (`verified/supported`, `11_neurosymbolic_planning_p2.json`) — Planetarium 96.1% parseable / 94.4% solvable / 24.8% semantically correct gap.
  - `valmeekam2023planning` (`verified/partially` in `11_p1`, `verified/supported` in `09_p5`) — Blocksworld (34.6%) vs. Mystery Blocksworld (0.16%) obfuscation collapse.
  - `stechly2025self` (`verified/partially` in `11_p1`, `verified/supported` in `20_p4`) — LLM self-critique collapse vs. first-error external sound verifier feedback (87% vs. 60%).
- **External protocol, tooling, and literature records verified for Track R1 in [`semantics/research/verification/01_cfs_ir_and_llm_protocol.json`](verification/01_cfs_ir_and_llm_protocol.json):**
  - `pydantic2026jsonschema` (`verified/supported`) — Pydantic `2.14.4` JSON Schema Draft 2020-12 export, `oneOf` + `discriminator` behavior, `required` rules.
  - `mcp2026tools` (`verified/supported`) — MCP `2025-11-25` / `2026-07-28` tool schema, `structuredContent`, `isError`, and *Stateful Tools* handle rules.
  - `openai2026structured` (`verified/supported`) — OpenAI Structured Outputs schema restrictions.
  - `anthropic2026structured` (`verified/supported`) — Anthropic `output_config.format` and `strict: true` tool schema restrictions and complexity budgets.
  - `gemini2026structured` (`verified/supported`) — Google Gemini Structured Outputs JSON Schema subset and complexity limits.
  - `llguidance2025` (`verified/supported`) — `llguidance` `~50 µs`/token CFG engine and Draft 2020-12 converter behavior.
  - `li2026xgrammar2` (`verified/supported`) — `XGrammar 2` (ACM CAIS 2026, `arXiv:2601.04426v4`) `TagDispatch` and cross-grammar caching.
  - `geng2025jsonschemabench` (`verified/supported`) — `JSONSchemaBench` (`arXiv:2501.10868v3`) cross-engine schema coverage benchmark.
  - `tam2024let` (`verified/supported`) — Tam et al. (EMNLP 2024 Industry, `10.18653/v1/2024.emnlp-industry.91`) format restrictions degrading reasoning.
  - `lam2024closer` (`verified/supported`) — Lam et al. (`arXiv:2406.00284v2`) Python-aligned Z3 APIs vs. raw solver text.
  - `pei2025fover` (`verified/supported`) — FoVer (TACL 2025, `10.1162/TACL.a.41`) Python Z3 builder verification.
  - `szeider2026aspbench` (`verified/supported`) — ASP-Bench (`arXiv:2602.01171v1`) NL-ASP-200 and MCP solver-feedback loops.
  - `wu2026itpeval` (`verified/supported`) — ITPEval (`arXiv:2607.19407v1`) statement-alignment vs. proof-search dissociation.
  - `jsonschema202012` (`verified/supported`) — JSON Schema Draft 2020-12 core specification.
