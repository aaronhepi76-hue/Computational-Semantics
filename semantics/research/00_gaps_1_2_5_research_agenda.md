---
title: "Gaps 1, 2, and 5 Research Agenda: CFS-IR & Driver Protocol, Verification Kernel, and Witness / Refutation Workbench"
created: 2026-12-05
status: verified
method: >-
  LLM-assisted research design; see ADR-0005
tools:
  - python3 (3.12.16)
  - z3-solver (5.5.0.0)
  - clingo (5.8.3)
  - pydantic (2.14.4)
  - jsonschema (4.26.0)
  - hypothesis (6.170.29)
  - pytest (9.2.0)
  - make validate
sources:
  - semantics/claude_fable_semantics.md
  - semantics/research/symbolic_languages_for_fable_harness.md
  - semantics/audit/00_audit_summary.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/02_citations_and_tool_claims.md
  - semantics/audit/03_repo_crosswalk.md
  - docs/decisions/ADR-0005-semantics-and-harness-mission.md
  - docs/decisions/ADR-0004-semantics-area.md
  - semantics/README.md
layer: semantics (see ADR-0005 and semantics/README.md)
---

# Gaps 1, 2, and 5 Research Agenda: CFS-IR & Driver Protocol, Verification Kernel, and Witness / Refutation Workbench

> [!IMPORTANT]
> **Research-First & Baseline-Integrity Guardrails:** Under [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md) (which clarifies the twin mission of the repository and supersedes [ADR-0004](../../docs/decisions/ADR-0004-semantics-area.md)'s gag firewall with evidential hygiene), this agenda pursues **two coupled objectives**: (a) formally stress-testing, sharpening, and proposing candidate refinements to the *Claude Fable Semantics* ([`claude_fable_semantics.md`](../claude_fable_semantics.md)), and (b) specifying an auditable symbolic harness for LLMs to drive. Two strict engineering rules govern Slice 1:
> 1. **Zero production code prior to human spec audit:** No `src/` directory or committed `.py` modules inside the repository until the Build Proposal passes human review. All prototypes, benchmarks, and property tests live strictly in the scratch lab (`.../scratch/gaps_research/`).
> 2. **Non-mutation of the CFS baseline:** [`claude_fable_semantics.md`](../claude_fable_semantics.md) stays unchanged as the versioned theoretical baseline during Slice 1; candidate refinements uncovered by formalization or Part XV refutation tests are logged separately for author approval.

---

## 1. Purpose, Scope, and Non-Goals

### 1.1 Twin Mission Under ADR-0005

Under [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md), the cognitive-science literature corpus, formal audits, and harness specifications serve **two inseparable goals**:

1. **Stress-Testing & Strengthening CFS:** Translating prose definitions from [`claude_fable_semantics.md`](../claude_fable_semantics.md) into machine-checkable logic exposes hidden edge cases, implicit preconditions, and points of comparison with the wider literature—such as formalizing both clauses of Part V `NonCircular`, pinning down how query $\mathcal{Q}$ pushes forward through $\pi$ for `(A)`, proving exact separations and inclusions between CFS `(F1)`/`(F2)`/$\tau$ and structural causal model (SCM) causal abstraction, verifying hypothesis tightness across all Part XV theorems, and running Part XV Attacks A–E to surface concrete candidate strengthenings for the author.
2. **Specifying an Auditable Gap 1/2/5 Harness for LLMs to Drive:** Grounding tool selection, structured-output interfaces, solver algorithms, and test episodes in verified cognitive-science and neurosymbolic findings via **evidential hygiene**—freely cross-referencing findings across `research_notes/`, `review/`, `reports/`, and `semantics/` while maintaining [ADR-0002](../../docs/decisions/ADR-0002-layered-provenance-and-citation-verification.md)/`bibliography/` citation separation so unverified external web links do not pollute `bibliography/references.bib`.

### 1.2 Why Naive Coding from `symbolic_languages_for_fable_harness.md` Would Fail

The owner-supplied survey [`symbolic_languages_for_fable_harness.md`](symbolic_languages_for_fable_harness.md) ("the doc") identifies viable solver technologies, but three independent audits ([`01_fidelity_to_semantics.md`](../audit/01_fidelity_to_semantics.md), [`02_citations_and_tool_claims.md`](../audit/02_citations_and_tool_claims.md), and [`03_repo_crosswalk.md`](../audit/03_repo_crosswalk.md), synthesized in [`00_audit_summary.md`](../audit/00_audit_summary.md)) prove that coding directly from it would violate CFS, misimplement core relations, and target broken APIs:

1. **Critical Semantic Omissions and False Attributions (Audit 01: 3 critical, 12 major, 15 minor):**
   - **Provenance omitted (`C1`):** Neither the formal requirements nor the stack table represents `Sel / Con / Ind / Dec / Acc` (applied strictly in Part IV order), selection data $(\mathcal{T}, \mu, H, \rho)$, construction witnesses, `Dir(t,c,D)`, contract provenance $\rho_p$, ownership under a declared boundary $\beta$, or the relay-versus-reconstruction test. Consequently, generate-and-filter solver loops collapse into `Selected`, external LLM or human hints bypass ownership, and `(CreateEK)` is falsely awarded to Stack A and archetype 3.
   - **Account truncated to fidelity (`C2`):** Only `(F1)` and `(F2)` are modeled, omitting three of the five conjuncts of `Account` (`(E)` in Part V): question tuple $p = (D, C, b_0, \mathcal{Q}, O_p, \rho_p)$ and `(A)` query fidelity, `NonCircular` (both structural non-restatement and interventional block-removal witnesses), and `NonVacuous` ($\operatorname{Sol}_D(1, b_0) \neq \varnothing$, explicit scope reasons per $a \in A \setminus C$, rejection of relabelling-only contracts).
   - **Unconditional `(EK)` certification (`C3`):** Trace step 6 asserts Clingo certifies `(EK)` for $S_1$, whereas Derivation 10 makes `(G)`, `(P)`, and `(EK)` conditional on physical history facts supplied only by $\Theta$ (owned subhistory, nontrivial binding construction, prior repertoire, active route, retention under `(CT1)`) and declared obligations $(O, P)$.
   - **Primitives, Index Hygiene, and Part XV Defeaters (`M1`, `M9`, `M10`):** The doc mislists the normative primitive $\mathcal{N}$ as a declared input, omits `(Q)` from Part XIV's dependence base, fails to establish $\Theta$ as the sole external source for physical attributions, omits $b_0, O_p, \rho_p, \Omega$, declared standards, pre-failure normal-condition timestamps, and non-vacuity ledgers from type indices, and calls CFS "axioms" rather than a defeasible constitutive conjecture subject to Part XV Attacks A–E.
   - **Incorrectly Computed Mathematical Relations (`M3`–`M8`, `M11`–`M12`, `m1`–`m15`):** Kinds `(K)` are mapped to wiring-diagram automorphisms rather than label-stripped edit-signature correspondences $(\alpha, f)$ (**M3**); admitted edits are mapped to DPO graph rewrites rather than `Repl(a)` relation replacement over fixed $(V, J, (V_j))$ with deletion = full relation (**M4**); `(New)` reduces to isomorphism against $S_0$ rather than `RepSet_{<e}` derived from `Deploy`, while $\equiv_\ell$ is mapped to equational saturation and univalence which permit coarsenings and erase carrier-grain distinctions (**M5**); `(RC)` is conflated with Maude/Racket harness reflection (**M6**); trace steps 4–5 conflate selection failure with `(K1)` criticism, omit the richer-population caveat, invent `k_sens` without flagging it, skip `(F2)` and $\tau$ homomorphism checks, and misstate per-pair counts (**M7**, **M8**); Derivation 11 is misattributed to operadic gluing `oapply` rather than transport composition $t' \circ t$ with exposure completeness on $\partial\lambda(k)$ (**M11**); trace step 2's `downstream` claim for `occ[2]` lacks an occupancy-setting edit on the bare contract (flagged as arguable rather than settled per verifier #8, **M12**); and `m1`–`m15` omit finiteness scope boundaries, theorem hypotheses ($\Gamma$ finite, $\Gamma \in \mathsf{S}$), bounded-line vs ring semantics in Derivation 10, Part IX receipt constraints beyond standard ATMS, background assumptions in singleton forward inclusion, an unproved treewidth conjecture, Part VII constructions, Part VI `Boundary`/`Pres(F)`, Part IV tracking/malfunction concepts, and time-indexed fidelity under target feedback.
2. **Concrete Library, Version, and Benchmark Errors (Audit 02: 10 corrected, 11 unsupported across #1–#126):**
   - Naive implementation against the doc's 8-ecosystem polyglot blueprint would hit concrete non-existent or incompatible APIs: `GATlab.jl` v0.2.4 ships no e-graph engine; `AlgebraicRelations.jl` does not expose `oapply`; `CSetAutomorphisms.jl` v0.1.4 is pinned to `Catlab 0.14` / `Julia 1.6` and cannot co-install with `Catlab 0.17.7` / `AlgebraicRewriting 0.5.1`; Topos `catlog` does not implement DOTS; `MiniZinc` `assume`/`%%%mzn-core` landed in `2.10.0+` (not `2.9.7`); `clingo-lpx` lacks `!=` and body constraints altogether; Rosette `synthesize` forbids quantifiers in `pre`/`post`; Z3/Rosette `unsat_core()` is non-minimal without explicit minimization or MARCO/Hitman; and `NNsight 0.8 + vLLM` raises `NotImplementedError` on `.backward()`/`.grad`, refuses full CUDA graphs with `taps`, and edits post-mask *logits* rather than hidden activations (`v0.8.2`). Benchmark claims also contain misattributions (`ITPEval` #117, `TreeThink` #28 cross-model confound, CMU QE #26/#69 VS-only mode, `{Kanren}` #81 vs #1).
3. **Unmitigated Neurosymbolic & Equivariance Gaps (Audit 03: 80 verified/corrected keys across areas A–F):**
   - Verified literature evidence demonstrates that CFG-constrained decoding guarantees syntax without solving semantic mistranslation (`zuo2025planetarium`: 96.1% parseable / 94.4% solvable vs 24.8% semantically correct, `verified/supported` in `11_p2`, Audit 03 `A2`; `pan2023logiclm`, `verified/supported` in `11_p2`, `A1`), LLMs break relabelling equivariance (Derivation 8) unless enforced by random-relabelling metamorphic checks (`valmeekam2023planning`: Mystery Blocksworld 0.16% vs 34.6%, `verified/partially` in `11_p1` and `verified/supported` in `09_p5`, `F1`), and unconstrained DAS/IIA cannot certify $\operatorname{Org}_\ell$ or `(FS)` (`B2`–`B3`, `C2`).

### 1.3 Strict Focus of Slice 1 (Gaps 1, 2, and 5)

Instead of premature polyglot integration, Slice 1 selects a **single-runtime verification core** (`Python 3.12.16` + `z3-solver 5.5.0.0` + `clingo 5.8.3` + `pydantic 2.14.4` + `jsonschema 4.26.0`, paired with `hypothesis 6.170.29` and `pytest 9.2.0`) to resolve three foundational research gaps simultaneously along both ADR-0005 axes (harness specification and CFS stress-testing):

* **Gap 1 — Track R1 (`CFS-IR` Formal Grammar, Type Discipline & LLM Driver Protocol):** Design a multi-sorted, zero-`eval()` intermediate representation (`CFS-IR`—explicitly tagged as a *harness* representation rather than a CFS construct per Audit 01 `m5`) together with constrained-output and tool-calling interfaces, while resolving exact formalizations of Part II derived roles/partial edits, Part III/V $\mathcal{Q}$-evaluation through $\pi$, and Part XIV provenance/index stratification.
* **Gap 2 — Track R2 (Solver Algorithms, Encodings & Parameterized Complexity in `Python + Z3 + Clingo`):** Build and benchmark exact decision algorithms for `(O)`, `(K)`, `(F1)`/`(F2)` + $\tau$ homomorphism, `NonCircular` + `NonVacuous`, $\equiv_\ell$, non-monotonic `(S)`/`(B)`/`(D)`, and open-world 3-valued `(K2)`/`(K3)`/receipts, while formally proving exact comparisons against SCM causal abstraction and testing treewidth/projection complexity boundaries.
* **Gap 5 — Track R3 (Executable Witness Suite & Part XV Refutation Workbench):** Formalize all canonical CFS witnesses (Derivations 9–11, Part V counterexamples & non-accounts, Part VI support phenomena, all Part VII constructions) and build an automated model-checking and candidate-enumeration workbench to test hypothesis tightness on Part XV theorems and probe Attacks A–E.

### 1.4 Explicit Non-Goals for Slice 1

1. **Gaps 3 and 4 Deferred to Slice 2:**
   - **Gap 3 (Dependent Index Proof Gatekeeper & Reflective Meta-Tower):** Lean 4 (`Pantograph`/`LeanInteract`, `coinductive` `(CT2)`/`(T1)` proofs, static `(E, p, t, Γ, ℓ, β, Ω, standard)` proof-carrying typing) and Part XIII `(RC)` evaluation / reflective rewriting (`Maude 3.5.1`, `Racket`) are deferred to Slice 2. Slice 1 enforces index hygiene and pre-failure scope ledgers in the Python/Pydantic specification.
   - **Gap 4 (Neural Substrate Probing & Physical-Module Estimation):** Live PyTorch/vLLM instrumentation (`pyvene` DAS/IIA, `NNsight 0.8`), Note 12's 9-criterion checklist, and estimating $\operatorname{Org}_{\ell,\beta}(o)$ from neural activations are deferred to Slice 2.
2. **External Interfaces for $\Theta$ and $\mathcal{N}$ (Never Solver-Inferred):** Per CFS Part XIV and Derivation 6, $\Theta$ (`Org_{ℓ,β}(o)`, physical histories, provenance tuples, ownership under $\beta$, active routes, `(CT1)` retention, `Deploy`) and $\mathcal{N}$ (`(N)` over $\mathrm{Act} \times K \times \mathrm{Rsn} \times \mathcal{V}_A$) are **strictly external typed inputs** tagged `"theta_given"`, `"normative_given"`, or `"stipulated"`. Missing inputs yield `"unsettled"`, never silent defaults.
3. **Zero Production Code Before Human Spec Audit:** No `src/` or repository Python library code is created in Slice 1.
4. **Marr Levels vs. Grain $\ell$:** Per Audit 03 `§G`, `[Marr:C|A|I]` levels and CFS part–whole grain $\ell$ remain strictly separated.

---

## 2. Track R1 — `CFS-IR` Formal Grammar, Type Discipline & LLM Driver Protocol (Gap 1)

### RQ1.1: Multi-Sorted Decidable Relation/Expression AST vs. Explicit Tuple Tables

* **Harness Objective:** Represent component relations $L_j(a, b) \subseteq \prod_{v \in V_j} X_v$ across both finite combinatorial models (like Derivation 10's 6-cell occupancy $\wp(\{0..5\})$ with $2^6 = 64$ states per step, $64^3 = 262,144$ triples before joining positions and velocities) and continuous/arithmetic models (Part VII's $s = h \cot \theta$ on $h > 0, 0 < \theta < \pi/2$, $\mathbb{R}_{\ge 0}^3$ two-balance kernel, $3 \times 3$ matrices) with **zero `eval()`**.
* **CFS Stress-Test Objective:** Clarify exact decidability boundaries implicit in CFS Part II (*"Values of ports may be paths, functions, fields, proofs or histories"*) vs. Part V/VI computable fragments (Audit 01 `m2`), identifying which exact relational fragments admit complete decision vs. bounded approximation.
* **Research Questions:**
  1. **Multi-Sorted AST Partition:** What minimal typed grammar distinguishes (i) `ExtRel` (explicit tuple tables for tiny finite arities), (ii) `SymFiniteRel` (typed Boolean/bitset/bounded-integer constraint ASTs—encoding $\operatorname{occ}[t] \subseteq \{0..5\}$ as a 6-bit vector `BitVec(6)` / `Bool[6]` predicate $c \in \operatorname{occ}[t] \iff (p_1[t]=c \lor p_2[t]=c) \land \neg m_{\text{occ}}[t,c]$ without tuple blowup), and (iii) `SMTRel` (`QF_LIA`, `QF_LRA`, bounded `QF_NRA` for Part VII polynomials) compiling cleanly into Z3 5.5.0 sorts and (where finite-domain) Clingo 5.8.3 ground facts?
  2. **Transcendental / Continuous Boundary:** How should $s = h \cot \theta$ ($h > 0, 0 < \theta < \pi/2$) be encoded in Slice 1—comparing algebraic reparameterization ($c = \cot \theta > 0,\ s = h \cdot c$ in `QF_NRA` / Z3 `nlsat`) vs. interval abstraction or declared external real-QE delegation?
  3. **Domain Nonemptiness & Sort Hygiene:** How does the IR statically verify $X_v \neq \varnothing$ (Part II) and forbid ill-typed port joins before solver invocation?
* **Deliverables & Candidate Refinement Output:** Typed `CFS-IR` sort/expression grammar in Pydantic v2 + Z3/Clingo compiler specification, noting any finite-fragment restrictions explicitly as scope flags rather than hidden CFS assumptions.

### RQ1.2: Partial Edit Algebra $A$, `Repl(a)`, and Exact Decidability of All 4 Part II Derived Role Predicates

* **Harness Objective:** Replace Audit 01 `M4`/`m1`'s flawed DPO/port-only approximations with exact data structures for fixed $(V, J, (V_j))$, partial edit composition, `Repl(a)`, component deletion = full relation, and all 4 derived role predicates.
* **CFS Stress-Test Objective:** Expose and resolve subtle formal ambiguities in Part II's prose definitions of *input*, *downstream*, *output*, *observation*, and *port-setting edits*—recording any disambiguation needed as candidate CFS refinements.
* **Research Questions:**
  1. **Partial Associative Monoid $A$:** How should `CFS-IR` represent $A$ with identity $1$, partial composition table `compose(a2, a1) -> EditId | Undefined` (checked for identity and partial associativity on all defined composites), `Repl(a) \subseteq J` ($\operatorname{Repl}(1) = \varnothing$), baseline inheritance $L_j(a, b) = L_j(1, b)$ for $j \notin \operatorname{Repl}(a)$, and component deletion ($j \in \operatorname{Repl}(a)$ with $L_j(a,b) = \prod_{v \in V_j} X_v$)?
  2. **Structural Definitions of Port-Setting vs. Reporting-Relation Edits:**
     - Since Part II `(K)` requires correspondences $\alpha$ to send *port-setting edits to port-setting edits* and preserve target port values, and Part II defines *input* via *"an edit that sets $v$ alone, replacing the component that assigns it"*, how should `CFS-IR` encode `assigning_component: PortId -> CompId` (when multiple components share $v$ in their footprints) and explicit `EditKind` tags (`Identity | PortSet(port, target_set, replaced_comp) | RelationReplace | CompDelete | Composite`)?
     - What solver check validates that a declared `PortSet` edit actually constrains only the assigning component to fix $v$ to `target_set` rather than adding an equation beside an incompatible constraint?
     - How are **reporting-relation edits** (for `observation`) distinguished structurally from `PortSet` edits (altering the sensor/reporting component $L_r$ assigning $v$ without modifying the upstream port $u$'s assigning component or value projection)?
  3. **Exact Formalization of All 4 Part II Derived Roles & Ambiguity Audit:**
     - `IsInput(v, A)`: $\exists a \in A$ setting $v$ alone and replacing the component assigning $v$ (independent of $C$ and solution comparisons).
     - `IsDownstream(w, u, C)`: Test both clauses—(i) $\exists (a_u, b) \in C$ setting $u$ such that $\operatorname{proj}_w \operatorname{Sol}_D(a_u, b) \neq \operatorname{proj}_w \operatorname{Sol}_D(1, b)$, and (ii) $\exists (a_w, b) \in C$ setting $w$ without setting $u$, and for all such $(a_w, b) \in C$, $\operatorname{proj}_u \operatorname{Sol}_D(a_w, b) = \operatorname{proj}_u \operatorname{Sol}_D(1, b)$. **CFS Stress-Test Question:** When comparing $(a_u, b)$ with $(1, b)$, what happens if $(a_u, b) \in C$ while $(1, b) \notin C$ (for $b \neq b_0$)? Should CFS require $(1, b) \in C$ for every boundary $b$ occurring in $C$, or compare at $b_0$?
     - **XOR Masking Proviso:** When a third port $u'$ masks dependence (e.g., $w = u \oplus u'$), formalize holding $u'$ fixed at $c \in X_{u'}$ (`proj_w(Sol_D(a_u, b) ∩ {z_{u'} = c}) ≠ proj_w(Sol_D(1, b) ∩ {z_{u'} = c})`) under the exact proviso that the compared edits leave $\operatorname{proj}_{u'} \operatorname{Sol}_D$ unchanged—and test whether conditioning requires an explicit $u'$-setting edit in $C$ or direct solution slicing (candidate CFS clarification).
     - `IsOutput(w, j, C)` & `IsObservation(v, u, C, A)`: Formalize both and document the Audit 01 `M12` / verifier #8 nuance on Derivation 10 (`occ[2]` under bare `occlude(c)` vs added `set_occ`).
* **Deliverables & Candidate Refinement Output:** Decidable Z3 role-derivation algorithms verified on XOR masking, Part VII `s = h cot θ`, and Derivation 10; explicit refinement notes on $(1,b) \in C$ pairing and masking-edit vs slice conditioning.

### RQ1.3: Closed Typed Query Algebra $\mathcal{Q}$, `(A)` Evaluation Through $\pi$, and `QRange_C(t)`

* **Harness Objective:** Implement $p = (D, C, b_0, \mathcal{Q}, O_p, \rho_p)$ and `(A)` ($\operatorname{Ans}_{E|\Gamma}(\tau(a), \sigma(b)) = \operatorname{Ans}_p(a, b)$) missing in Audit 01 `C2`.
* **CFS Stress-Test Objective:** Formally nail down a critical underspecified link in Part V: what does *"The query $\mathcal{Q}$ is held fixed and read on $E|\Gamma$ through $\pi$"* require mathematically when $\pi: X_D \to X_E$ coarsens ports or transforms value domains?
* **Research Questions:**
  1. **Closed Query Combinators Covering All 5 CFS Respects:** Type `QueryAST` with explicit codomain $Y_p$:
     - *Production:* $\mathcal{Q}_{\text{prod}}(W) \mapsto \operatorname{proj}_W \operatorname{Sol}(a,b)$ (coupled with upstream port interventions in $C$);
     - *Identification (`(I1)`–`(I3)`):* $\mathcal{Q}_{\text{id}}(g, f, y) \mapsto$ fibre $Z_y = g^{-1}(y)$, feature set $f[Z_y]$, or boolean $Z_y \neq \varnothing \land |f[Z_y]| = 1$ (coupled with observation/calibration edits in $C$);
     - *Obstruction (`(O1)`):* $\mathcal{Q}_{\text{obs}}(z_0, S_{\text{goal}}, \to) \mapsto \mathrm{Bool}$ reachability under step relation at $(a, b)$;
     - *Rule-status (Part VII):* $\mathcal{Q}_{\text{rule}}(\mathrm{Rule}, z) \mapsto \{ \sigma \in \Sigma : (z, \sigma) \in \mathrm{Rule}(a, b) \}$ (coupled with rule vs world edits in $C$);
     - *Purpose-achievement (`(AR)`, Part XI):* $\mathcal{Q}_{\text{AR}}(\mathcal{R}, G, \text{act}, k) \mapsto (\mathcal{R}[a,b;\text{act},k] \neq \varnothing \land \mathcal{R}[a,b;\text{act},k] \subseteq G[k])$ (strictly separate from $\mathcal{N}$).
  2. **Type-Based Respect Classifier:** Define `infer_respect(Q, C) -> Respect | MisposedQuestion`, checking structural alignment between `type(Q)` and the edit classes present in $C$ (Part III: *"The respect is the query"*).
  3. **Formalizing $\mathcal{Q}$-Pushforward Along $\pi$ for `(A)`:** Analyze the two cases when $\pi = (\pi_w)_{w \in V_E} : X_D \to X_E$ maps $D$ onto $E$: (i) $\mathcal{Q}$ targets ports $W_{\mathcal{Q}}$ whose values map bijectively/compatibly onto queried ports of $E|\Gamma$ via $\pi_{W_{\mathcal{Q}}}$ (so $\mathcal{Q}_E$ pulls back cleanly and literal equality $\operatorname{Ans}_{E|\Gamma} = \operatorname{Ans}_p$ or $\pi_{\mathcal{Q}}[\operatorname{Ans}_p] = \operatorname{Ans}_{E|\Gamma}$ holds), vs. (ii) $\pi$ merges distinctions that $\mathcal{Q}$ asks about (e.g., Part V's 3-component example collapsing $\{0, 2\} \mapsto a$), causing `(A)` to fail on fine $\mathcal{Q}$ while passing on coarse $\mathcal{Q}$! Formulate an exact **Candidate CFS Refinement** clarifying $\mathcal{Q}$-transportability along $\pi$ so `(A)` never depends on accidental port naming.
  4. **`QRange_C(t)` Computation:** Define a canonical finite query lattice over `(D, C)` to compute and compare `QRange_C(t) = { Q : (A) holds for Q on C }` across coarse vs. fine transports (Part V).
* **Deliverables & Candidate Refinement Output:** Closed typed `QueryAST`, respect checker, formal $\mathcal{Q}$-along-$\pi$ pushforward lemma/refinement candidate, and `QRange_C(t)` comparison test.

### RQ1.4: Complete Representation of $\Theta$, $\mathcal{N}$, Declared Indices, Declared Inputs, Provenance, Construction Witnesses, `Dir`, `RepSet_{<e}`, `(FS)`, and `(T2)`

* **Harness Objective:** Implement Part XIV's complete architecture so no downstream attribution rests on unflagged assumptions (Audit 01 `C1`, `C3`, `M1`, `M2`, `M5`, `M9`, `m14`, `m15`).
* **CFS Stress-Test Objective:** Check Part XIV's dependence order for hidden cycles or missing edge cases (e.g., whether `(FS)` contrast classes require disjointness or finite coverings, how `RepSet_{<e}` interacts with withdrawn/malfunctioning deployments under `(CT1)`, and how time-indexed fidelity under target feedback composes in `(FC)`).
* **Research Questions:**
  1. **Disjoint Part XIV Stratification in `CFS-IR`:**
     - `ThetaInterface` ($\Theta$): `Org_{ℓ,β}(o)` (including physical state equivalence classes), physical occurrence histories $(h, \prec_h)$, selection tuples $(\mathcal{T}, \mu, H, \rho)$ (with `feedback_reactive: bool` requiring time-indexed fidelity per Part XII `m15`), construction episode events, builders $N(e_o)$, boundaries $\beta$ & resource budgets, `active_routes`, `Exec(Π, z, i; χ)`/`RetReal`, and `Deploy`. Missing fields propagate `"unsettled"`.
     - `NormativeInterface` ($\mathcal{N}$): `(Act, K, Rsn, V_A, N)` per Part XI `(N)`, decoupled from `(AR)` and `(O, P)`.
     - **Declared Indices & Timestamped Scope Ledger:** `(ℓ, β, Ω, C, standard_or_metric)` plus an append-only `ScopeAndNormalLedger` recording creation timestamps of $C$ and `normal_conditions` relative to failure events (`e_fail`), flagging post-failure narrowing as a new index claim rather than retroactive rescue (Part III, Derivation 7, Audit 01 `M9`).
     - **Declared Inputs:** `O`, `P` (with covered occasions), `scope_exclusions` (mapping every $a \in A \setminus C$ to a stated reason), `normal_conditions`, `restriction_op` (including held background), `organization_edits` $\mathcal{V}$, `omission_restriction`, `state_measure`, and `artifact_intended_production`.
  2. **Ordered Provenance (`Sel → Con → Ind → Dec → Acc`) & Relay-vs-Reconstruction:**
     - Encode the strict Part IV precedence evaluator so generate-and-filter / hill-climbers resolve to `Selected` unless a represented target is passed to an independent critic (`Constructed`), `Induced` inherits `N`'s kind (`Selected`/`Constructed`) and appends $e_o$ to normal conditions, and `Declared` blocks `(G)`/`(EK)`.
     - Formalize `ConstructionWitness(controlled_processes, incoming_carriers, bindings_constructed, resulting_representation, non_transfer_witness)` plus a concrete **relay-vs-reconstruction decision test** (Part X: checking whether the acquired organization's answers across source/target edits factor strictly through `incoming_carriers` vs. tracking unencoded source constraint edits, and rejecting trivial format-filling bindings).
  3. **`Dir(t,c,D)`, `(R)`, `RepSet_{<e}`, `(FS)`/`(FC)`, and `(T2)`:**
     - Implement `Dir(t, c, D)` (counterfactual retention sensitivity on $H$ for `Sel/Sel-Ind` vs. represented target for `Con/Con-Ind`), `(R)` evaluated on `Prod(o, t)`'s *production-time* organization, and derived `Accurate`, `DesignedError`, `Malfunction`, and `Limit` predicates (Part IV).
     - Derive `RepSet_{<e}(s, h)` strictly from `Deploy` across $\xi \prec_h e$ (`M5`), encode `(FS)` strictly per contrast class $K \in \mathcal{K}$ ($w(K) > 0$, `M2`) with pushforward measures $w'_K$ for `(FC)`, and represent `(T2)` trajectory bounds $(d, \Lambda, \varepsilon)$.
* **Deliverables & Candidate Refinement Output:** Full Part XIV Pydantic schema + `"unsettled"` propagation rules + provenance/relay checks + explicit refinement proposals if `Deploy`/feedback edge cases surface.

### RQ1.5: LLM Structured-Output & Tool-Calling Constraints

* **Harness Objective:** Enable LLMs to drive `CFS-IR` reliably via constrained decoding and MCP tool calls without falling into Audit 03's syntax-vs-semantics trap (`zuo2025planetarium`: 96.1% parseable vs. 24.8% semantically correct, `verified/supported` in `11_p2`) or label-sensitivity trap (`valmeekam2023planning`, `verified/supported` in `09_p5`, `F1`).
* **Research Questions:**
  1. **JSON Schema / Pydantic v2 / MCP / `llguidance` / `XGrammar 2` Constraints:** Test how Pydantic v2 (`2.14.4`) `model_json_schema()` maps `CFS-IR` into the strict JSON Schema subset accepted by MCP tool schemas, `llguidance`, and `XGrammar 2` (Audit 02 `#21, #22, #118`):
     - Replace arbitrary `dict[str, V]` maps (which generate `additionalProperties` schemas rejected or slowed by CFG compilers) with canonical **key-value entry lists** (`list[{key, value}]` with uniqueness validation);
     - Bound or eliminate deep recursive `$defs`/`$ref` cycles in expression ASTs (analyzing finite-depth AST unrolling vs. CFG stack limits in `llguidance` and `XGrammar 2`);
     - Enforce `additionalProperties: false` and explicit literal tag discriminators (`TagDispatch` compatibility) everywhere.
  2. **Two-Phase Deliberation & Semantic Verification Gate:** Specify an unconstrained deliberation scratchpad followed by strict tool/schema emission (avoiding mid-reasoning token degradation noted in Audit 02 `#119`), coupled to deterministic **semantic checks**:
     - Random-relabelling metamorphic invariance test (Derivation 8 / Audit 03 `F1`): permute all string IDs (`V, J, A, B`) on LLM-emitted payloads and assert 100% identical Z3/Clingo verdicts;
     - Baseline sanity echo (returning `Sol_D(1, b_0)` projections, inferred `Respect`, and derived roles back to the driver for semantic mismatch detection).
  3. **Stateful Handle vs. Full-Payload Ergonomics:** Benchmark stateless full-payload tool calls (immutable, auditable, high token cost) vs. content-addressed handle registries (`org_hash`, `contract_hash` with compact structural diffs), ensuring external LLM repairs carry `outside_boundary` provenance tags unless the LLM itself is inside $\beta$.
  4. **Structured Counterexample Feedback:** Design canonical error/witness payloads (`F1Counterexample(U*, a, b, y_witness, missing_x)`, `CircularityDefect`, `NonVacuityMissingScopes`, `RelabellingInvarianceError`) to guide iterative LLM conjecture/criticism cleanly.
* **Deliverables:** Schema compatibility audit (`jsonschema 4.26.0` + `pydantic 2.14.4` tests in scratch), MCP tool protocol draft, and metamorphic equivariance harness design.

---

## 3. Track R2 — Solver Algorithms, Encodings & Parameterized Complexity in `Python + Z3 + Clingo` (Gap 2)

### RQ2.1: Deciding Power-Set `(F1)` and `(F2)` + $\tau$ Homomorphism in Z3

* **Harness Objective:** Replace brute-force $2^{|\Gamma|}-1$ subset loops with fast, sound, and complete Z3 `5.5.0` decision procedures for `(F1)`, `(F2)`, and $\tau$ homomorphism (`Audit 01 M8, m10`).
* **CFS Stress-Test Objective:** Formally verify (or expose missing preconditions in) the doc's §3 reduction lemmas—especially fixed-background interactions in `(F1)` forward inclusion (`m10`) and anchor-disjointness factorization under empty solutions.
* **Research Questions:**
  1. **Background-Aware Singleton Forward Inclusion:** Prove and property-test the exact theorem: when $E|U$ introduces no extra fixed background constraint beyond $\bigwedge_{k \in U} L_k$, singleton `(F1)` for all $k \in \Gamma$ implies forward inclusion $\phi_U[\operatorname{proj}_{\partial\lambda(U)} \operatorname{Sol}_{\lambda(U)}(a,b)] \subseteq \operatorname{Sol}_{E|U}(\tau(a),\sigma(b))$ for all nonempty $U \subseteq \Gamma$; construct explicit counterexamples showing failure when a background constraint interacts with $V_U$ (`Audit 01 m10`), forcing explicit forward checks whenever `has_background(E, U)` holds.
  2. **Anchor-Disjointness Factorization Theorem Check:** Formalize and test cluster decomposition $U = U_1 \sqcup U_2$ when $\lambda(U_1) \cap \lambda(U_2) = \varnothing$, $\partial\lambda(U_1) \cap \partial\lambda(U_2) = \varnothing$, and $V_{U_1} \cap V_{U_2} = \varnothing$: check edge cases where one cluster has $\operatorname{Sol} = \varnothing$ (confirming singleton checks prevent masking via $\varnothing \times B = \varnothing$).
  3. **Selector-Folded $\exists(s,y)\,\forall z$ (`MBQI` / `qe`) vs. Two-Solver CEGAR Across $|\Gamma| = 2..10$:** Benchmark both exact algorithms in `z3-solver 5.5.0.0`:
     - *Method A (Single Selector-Folded Quantified Query):* Z3 `ForAll` over $z \in X_D$ (comparing `smt.mbqi=true` vs. `Tactic('qe')` / `qe2`) across finite enum, BitVec, and Int/Real domains;
     - *Method B (Quantifier-Free Two-Solver CEGAR):* Outer `QF` solver chooses $(s^*, y^*)$ satisfying active $L_k$; inner `QF` solver tests $\exists z$ satisfying $\lambda(U^*)$ with $\phi_{U^*}(z) = y^*|_{V_{U^*}}$. On `UNSAT`, minimize $U^*$ via `Optimize()`/UNSAT-core minimization; on `SAT` with witness $z^*$, add generalized blocking clauses over `(s, y*)`.
     - Record runtime, memory, timeout rates, and CEGAR iterations across $|\Gamma| = 2..10$ on sparse, dense/cyclic, and multi-solution testbeds.
  4. **Minimal Counterexample Extraction & Separate `(F2)` / $\tau$ Homomorphism:** Implement cardinality-minimal failing subset $U^*$ extraction (`Optimize()` soft assertions) alongside exact `(F2)` verification (including unanchored components $J_D \setminus \lambda(\Gamma)$) and partial edit-monoid homomorphism ($\tau(1)=1$, definedness & composition preservation on $C$).
* **Deliverables:** Reproducible Z3 5.5.0 benchmark suite and proved/tested factorization theorems in `scratch/gaps_research/`.

### RQ2.2: Formalizing Both Clauses of Part V `NonCircular` and `NonVacuous`

* **Harness Objective:** Implement exact decision checks for the two conjuncts omitted in Audit 01 `C2`.
* **CFS Stress-Test Objective:** Because Part V states `NonCircular` largely in prose—explicitly rejecting `"p because p"`, `"bell beside tide"`, and *"moving an assertion from an input slot into a component named 'law'"* even when overwriting that component changes the answer—formalizing both clauses is a direct **theoretical strengthening test of CFS**!
* **Research Questions:**
  1. **Clause 1 — Structural Non-Restatement:** Formalize and stress-test structural discriminants separating genuine minimal mechanisms (e.g., Part V's intervention-complete response table, Part VII's constitutive rule, Derivation 10's persistence components) from circular restatements:
     - *Boundary/edit tautology:* $\operatorname{Ans}_{E|\Gamma}(\tau(a), \sigma(b))$ projects directly from an unanalysed boundary slot $\sigma(b)$ or is forced directly by $\tau(a)$ setting the queried port;
     - *Answer-restating zero-input component ("law" slot) & "Bell beside tide":* Partition $E|\Gamma$ into blocks contributing to $V_{\mathcal{Q}}$; test whether the subnetwork determining $\operatorname{Ans}_{E|\Gamma}$ is invariant under every upstream/non-queried port intervention in $C$ (merely storing a per-pair constant/answer lookup on $V_{\mathcal{Q}}$ rather than mediating independent dependencies), even if a separate irrelevant block (`bell`) responds to unrelated edits! Formulate candidate formal precision rules as a **Candidate CFS Refinement** and test them against Attack A in Track R3.
  2. **Clause 2 — Interventional Block-Removal Witness:** Search $(a, b) \in C$ in Z3/Clingo for a witness where (i) $\operatorname{Repl}(\tau(a)) \cap \Gamma \neq \varnothing$, (ii) $\tau(a)$ does not set the queried port(s), (iii) other boundary conditions match $(1, b)$ (preserving boundaries rather than switching $b$), and (iv) $\operatorname{Ans}_{E|\Gamma}(\tau(a), \sigma(b)) \neq \operatorname{Ans}_{E|\Gamma}(\tau(1), \sigma(b))$ (changed, multi-valued, or undetermined). Confirm $\varnothing \notin \mathsf{S}_{E,p}$ follows immediately.
  3. **`NonVacuous` Decision Procedure:** Verify $\operatorname{Sol}_D(1, b_0) \neq \varnothing$ in Z3, validate pre-failure stated scope reasons for every $a \in A \setminus C$, and detect degenerate relabelling-only contracts where no $(a,b) \in C$ lets active commitments affect $\mathcal{Q}$.
* **Deliverables:** Exact `NonCircular` + `NonVacuous` verifier + candidate CFS precision specification tested against all Part V non-accounts and Attack A probes.

### RQ2.3: Exact Search for Label-Stripped Edit-Signature Correspondences `(K)` and Invertible Recoding Equivalence $\equiv_\ell$

* **Harness Objective:** Replace invalid wiring-automorphism (`M3`) and equational-saturation (`M5`) mappings with exact signature and recoding solvers.
* **CFS Stress-Test Objective:** Verify whether value translations $g_v: X_v \to X'_{f(v)}$ in Part II `(K)` must be bijections everywhere (to guarantee `(K)` is an equivalence relation) and verify boundary/event-identity preservation in $\equiv_\ell$ (Derivation 8).
* **Research Questions:**
  1. **Label-Stripped `(K)` Search:** Strip all string labels and encode exact search for $(\alpha_A, \alpha_B, f, (g_v)_{v \in V_j})$ over $(j, C, j', C')$ enforcing: $\alpha = (\alpha_A, \alpha_B): C \leftrightarrow C'$ bijection preserving $1 \mapsto 1'$, partial composition definedness & value, and `is_port_setting`; footprint bijection $f: V_j \leftrightarrow V'_{j'}$ and value bijections $g_v: X_v \leftrightarrow X'_{f(v)}$; replacement and port-setting value alignment; and pointwise $f_g[L_j(a,b)] = L'_{j'}(\alpha_A(a), \alpha_B(b))$ for every $(a,b) \in C$.
  2. **Partition-Refinement Pruning:** Compare naive CSP/Clingo/Z3 search against algebraic + cardinality partition refinement (bucketing edits by partial-composition in/out-degree, `is_port_setting`, and $|C_a|$; bucketing components by signature cardinality multisets $|L_j(a,b)|$) on Derivation 10 twins and synthetic multi-component contracts up to $|J|=10, |C|=20$.
  3. **Invertible Grain-Bound Recoding Equivalence ($\equiv_\ell$):** Encode full-organization recoding isomorphism preserving $(V, J, B, A, (X_v))$, footprints, partial composition, port-setting edits, and $L_j(a,b)$ at fixed grain $\ell$—explicitly rejecting coarsenings, boundary shifts $\beta \neq \beta'$, and merged events—to decide `(New)` cleanly against `RepSet_{<e}`.
* **Deliverables:** Label-stripped `(K)` and $\equiv_\ell$ algorithms passing renaming-invariance and coarsening-rejection suites.

### RQ2.4: Z3 + Clingo 5.8 Integration for Non-Monotonic Support $\mathsf{S}_{E,p}$ and Open-World 3-Valued `(K2)`/`(K3)`/Receipts

* **Harness Objective:** Combine Z3 relational checks with Clingo `5.8.3` incremental ASP for Part VI supports/blocks/boundaries and Part IX open-world truth maintenance (`Audit 01 m3, m9, m12`).
* **Research Questions:**
  1. **Part VI Support Lattice & Theorem Guard:**
     - Memoize subset-level `(F1)` pass/fail results across $U \subseteq \Gamma$ so checking $\operatorname{Account}(E|W, p, t|_W, W)$ across $W \subseteq \Gamma$ avoids redundant `(F1)` work when background constraints are fixed;
     - Explicitly verify **all three hypotheses** ($\Gamma$ finite, $\Gamma \in \mathsf{S}_{E,p}$, and upward closure $\forall W \subsetneq W',\ W \in \mathsf{S}_{E,p} \Rightarrow W' \in \mathsf{S}_{E,p}$) via Clingo/Z3 interference search *before* applying Finite Monotone or Block Theorem hitting-set dualization (`Audit 01 m3`);
     - Under interference, use Clingo 5.8 `#external` toggles + `#project` (and `asprin`-style subset preferences where applicable) to enumerate written supports $W \in \mathsf{S}_{E,p}$, compute `CriticalBlock(K; W, p)`, map `Boundary_{E,p}` across $\mathcal{V}^2$, and check `Pres(F') ⊆ Pres(F)`.
  2. **Open-World 3-Valued Clingo Encoding for Part IX (`(K2)`, `(K3)`, `R^+_s`, `R^-_s`):**
     - Prevent ASP closed-world negation-as-failure from turning "missing evidence" into refutation by encoding explicit dual support predicates (`receipt_pos`, `receipt_neg`, leaving neither = missing);
     - Enforce receipt-tree acyclicity (rejecting self-supporting/target-reconstructed records), negation duality ($R^+_s(\neg \varphi) \leftrightarrow R^-_s(\varphi)$), distinct `test` vs `derivation` scope boundaries, and independent `source_reliability` leaves for testimony;
     - Implement `(K2)` standing (`Usable_s(u) ⇔ Lic_s(u) ∧ Scope_s(u) ∧ ∀ψ ∈ Prem(u), Live_s(ψ; u)`) with explicit retraction of usability without inferring conclusion falsity, plus `(K3)` disjunctive nogoods (`T ∧ B ∧ I ⇒ O` + `refuted(O)` forbidding single-conjunct blame narrowing).
* **Deliverables:** Integrated Python + Z3 + Clingo prototype verified on Part VI interference/redundant-route cases and Part IX Duhem–Quine/testimony tests.

### RQ2.5: Worst-Case and Parameterized (FPT) Complexity Bounds, and SCM Causal Abstraction Equivalence/Separation

* **Harness Objective:** Establish rigorous worst-case and FPT complexity guarantees (`Audit 03 E1`, `Audit 01 m10`) for the Gap 2 kernel.
* **CFS Stress-Test Objective:** Resolve **Audit 03 `C1`'s open theoretical question**: establish formally whether CFS `(F1)`/`(F2)`/`\tau` is strictly stronger than, equivalent to, or orthogonal to prior SCM causal-abstraction frameworks (`rubenstein2017causal`, `verified/partially` `12_p4`; `beckers2019abstracting`, `verified/partially` `12_p1`; `rischel2021compositional`, `verified/supported` `12_p3`; `geiger2025causala`, `verified/supported` `12_p2`), and prove or refute the Google Doc's unproved treewidth/separator-injectivity claim (`Audit 01 m10`).
* **Research Questions:**
  1. **Worst-Case & FPT Complexity Classification:** Classify exact complexity of `(F1)` refutation across all $2^{|\Gamma|}-1$ subsets (testing completeness at $\Sigma_2^P$, analogous to logic-based abduction `eiter1995complexity`, `verified/supported` `18_p2`) and identify FPT kernels parameterized by $(|\Gamma|, |C|, tw(D), d = \max_v |X_v|, |\partial\lambda(U)|, \max_k |V_k|)$. Pinpoint exactly where $\forall\exists$ projection across unbounded exposed boundaries $|\partial\lambda(U)|$ breaks naive $O^*(d^{tw(D)+1})$ treewidth tractability (`fellows2012parameterized`, `verified/supported` `18_p2`; `vanrooij2008tractable`, `verified/supported` `18_p6`).
  2. **Testing the Doc's Separator-Injectivity Conjecture (`Audit 01 m10`):** Either construct an explicit small counterexample to *"whenever $\pi_w$ is injective on separator ports, local bag fidelity implies global subset fidelity"* or prove the exact additional hypotheses (background absence, anchor-bag alignment, non-shared internal constraints) required for it to hold.
  3. **Exact Comparison Against SCM Causal Abstraction (`Audit 03 C1`):** Formally translate cyclic/multi-solution undirected organizations $D$ vs directed SCMs, testing whether power-set `(F1)` strictly separates models that pass global/interventional `exact transformation` (`rubenstein2017causal`), `constructive abstraction` (`beckers2019abstracting`), or `compositional abstraction` (`rischel2021compositional`) checks (using Part V's 3-component witness and cyclic relations as candidate separation proofs!).
* **Deliverables:** Complexity theorem/counterexample report + formal CFS-vs-SCM comparison note (`semantics/research/` report for Track R2).

---

## 4. Track R3 — Canonical Witness Formalization & Part XV Refutation Workbench (Gap 5)

### RQ3.1: Complete Mathematical & Solver-Verified Specification of Derivation 10

* **Harness Objective & CFS Stress-Test Objective:** Turn Derivation 10 into an executable, end-to-end gold-standard test suite fixing all 7 issues flagged in Audit 01 (`C3`, `M3`, `M5`, `M7`, `M8`, `M12`, `m6`, `m7`, `m8`), while checking whether any implicit boundary/edit assumptions need explicit statement in CFS.
* **Specification & Research Checklist:**
  1. **Bounded 6-Cell Line `P` (`m6`):** Model cells $\{0, 1, 2, 3, 4, 5\}$ (explicitly **bounded line**, no modulo-6 wraparound), steps $t \in \{0,1,2\}$, two things $i \in \{1,2\}$ with positions $p_i[0..2] \in \{0..5\}$, velocities $v_i[0..2] \in \{-1,0,1\}$, continuity components $c_1, c_2$, occlusion masks $m_{\text{occ}}[t] \subseteq \{0..5\}$, and `sens` computing $\operatorname{occ}[t] = \{p_1[t], p_2[t]\} \setminus m_{\text{occ}}[t]$ (unedited: $\{1,5\}, \{2,5\}, \{3,5\}$).
  2. **Partial / Scoped Edits (`M4`, `m6`):** Encode `displace(i, x)`, `set_vel(i, t, v)`, `occlude(c)`, `swap`, and compositions (`occlude(2) ∘ set_vel(1, 1, 0)`), excluding out-of-bounds transitions ($p_i[t] + v_i[t] \notin \{0..5\}$) via explicit `scope_exclusions` and defining partial composition undefinedness on conflicting edits.
  3. **Derived Roles & M12 Caveat (`M12`, verifier #8):** Run `RQ1.2` role checks on both **Variant A** (strict Derivation 10 edit list: `sens` exhibits `IsObservation`, while documenting the arguable status of `IsDownstream(occ[2], p1[0])` without an occupancy-setting edit) and **Variant B** (explicitly augmented with `set_occ(t, S)`).
  4. **$S_0$ Surprise, Selection-Population UNSAT, and Optional `(K1)` (`M7`, `m7`):** Stipulate $\operatorname{Sel}(t_0; \mathcal{T}_{\text{occ}}, \mu, H_0, \rho)$ via $\Theta$, verify **Surprise** (Derivation 4) at `occlude(2) ∉ H_0`, prove Z3 UNSAT for *any* occupancy-only predictor matching both $\{1,5\},\{5\},\{3,5\}$ and $\{1,5\},\{5\},\{5\}$, classify as **selection-population structural failure** (Derivation 3) with the **richer-population repair caveat** (`M7`), and optionally test a separate explicit `(K1)` object $(\kappa, p_\delta, \mathcal{E}_\kappa)$.
  5. **$S_1$, Explicit `k_sens`, `(K)` Twins, `t_swap` vs. Recoded `t_1`, and Conditional `(G)/(P)/(EK)` (`C3`, `M3`, `M5`, `M8`, `m8`):** Anchor $k_1 \mapsto \{c_1\}$, $k_2 \mapsto \{c_2\}$, explicitly tag `k_sens` $\mapsto \{\text{sens}\}$ (`M8`), verify all 7 `(F1)` subsets + separate `(F2)` + $\tau$ homomorphism, verify $k_1 \sim k_2$ under label-stripped `(K)` separate from Derivation 1's anchor-signature objecthood (`m8`), separate `t_1` from `t_swap` on $C_{\text{ext}}$ (`displace(1, 0)`) while showing agreement/circularity failure on $C_{\text{sens}}$ and `(E)`-invariance on recoded `t_1` (Derivation 8), and certify `(G)/(P)/(EK)` **strictly conditional** on stipulated $\Theta$ history facts and declared $(O, P)$ (`C3`).
  6. **Cognitive Test Parallels via Evidential Hygiene (`Audit 03 D1–D3`):** Note empirical parallels in object-file capacity/tunneling (`stavans2019catastrophic`, `verified/supported` `05_p6`/`16_p5`) and object-segmented vs flat baselines (`piloto2022intuitive`, `verified/partially` `16_p5`) strictly for future multi-object test design in Slice 2, keeping Derivation 10's formal witness status decoupled from empirical infant-VOE replication caveats (`D3`).
* **Deliverables:** Executable Derivation 10 `pytest` suite in scratch with explicit Variant A/B and conditional `(EK)` transcripts.

### RQ3.2: Part V Counterexamples, Non-Accounts, Derivation 9, and Part VI Phenomena

* **Research Checklist:** Encode and solver-verify:
  1. **Part V 3-Component Counterexample & Derivation 11 Composition Failure:** $D$ on $u \in \{0,1,2\}$ ($u\in\{0,1\}, u\in\{1,2\}, u\in\{1\}$) and $E$ on $w \in \{a,b\}$ ($\pi(0)=\pi(2)=a, \pi(1)=b$; $k_1, k_2 \mapsto \{a,b\}, k_3 \mapsto \{b\}$); verify singletons + whole pass while $U=\{k_1,k_2\}$ fails `(F1)`, verify composition with a faithful coarsening $t': E \to F$ breaks singleton `(F1)` (Derivation 11 Consequence), and construct a faithful composition $t' \circ t$ failing `Account` via `(A)`/`NonCircular`/`NonVacuous`.
  2. **All 4 Part V Classic Non-Accounts:** (i) *Observed-answer table* (fails `(F1)`) vs. *intervention-complete response table* (passes `(E)`); (ii) *Reversed calculation* (`h = s tan θ` fails `(F2)` on production contract, passes on identification contract); (iii) *`"p because p"` & `"bell beside tide"`* (fails `NonCircular`); (iv) *Silently narrowed / relabelling-only contract* (fails `NonVacuous`/`NonCircular`).
  3. **Derivation 9 (Parallel vs. Priority OR-Wiring):** $M_0$ ($u_1=x_1, u_2=x_2$) vs. $M_1$ ($u_1=x_1, u_2=x_2 \land \neg x_1$), $y = u_1 \lor u_2$; verify identical I/O tables and separation under `hold(u_1 = 0)` on $(x_1=1, x_2=1)$.
  4. **Part VI Redundant Routes vs. Interference:** Encode redundant routes ($\mathsf{S}_{E,p} = \{\{k_1\}, \{k_2\}, \{k_1,k_2\}\}$), interference ($\mathsf{S}_{E,p} = \{\{k_1\}\}$, $\varnothing \notin \mathsf{S}$, $\{k_1,k_2\} \notin \mathsf{S}$), and a multi-component critical block with no critical singleton.
* **Deliverables:** Complete canonical witness test suite in `scratch/gaps_research/`.

### RQ3.3: All 5 Part VII Exact Constructions (plus Shadow Production vs. Identification)

* **Research Checklist:** Formalize and verify in Z3 (`QF_LRA`, `QF_LIA`, `QF_NRA`) and Clingo:
  1. **Two-Balance Linear Kernel ($\mathbb{R}_{\ge 0}^3$):** $M = \begin{pmatrix}1&1&0\\1&0&1\end{pmatrix}$ on $(x, b_A, b_B) \in \mathbb{R}_{\ge 0}^3$; verify $(Z-Z) \cap \ker M = \operatorname{span}\{(1,-1,-1)\}$ identifies $b_B - b_A$ (`(I3)`) and not $x$, reject `"set b_B=0"` circularity, and check `(I4)` row repetition vs. independent calibration.
  2. **Mod-3 Token Obstruction (`(O1)`):** 23 indivisible tokens under allowed transfers; verify step-invariant $I(z) = \sum z_i \bmod 3 = 2 \neq 0$ blocks equal 3-way split, contrasting divisible contracts.
  3. **Eliminative Explanation (Zeroed Couplings vs. Deletion):** Verify anchoring a rival to present-but-zeroed couplings $\kappa_{\text{rival}} = 0$ (with blocker-removal + switch-on edits in $C$) passes `(E)`, whereas deleting the subnetwork imposes the full relation by `(O)` and fails `(F1)`/`(F2)`.
  4. **$3 \times 3$ Skew-Symmetric Formal Contract:** Encode $3 \times 3$ Leibniz expansion over baseline (skew + odd) and contrasts (drop skewness $\to I_3$ witness; drop oddness $\to \begin{pmatrix}0&1\\-1&0\end{pmatrix}$ witness; drop both); verify `(F1)`, `(F2)`, `(A)`, `NonCircular`, and `NonVacuous` (nonzero $3\times 3$ skew matrix).
  5. **Constitutive Rule (`Rule ⊆ Z × Σ`):** Verify fibre query `(Q)`, world-intervention invariance vs. rule-edit variance under `(K)`.
  6. **Shadow Production vs. Identification (`s = h cot θ`):** Verify algebraic reformulation ($c = \cot \theta > 0, s = h \cdot c$) derives `IsDownstream(s, h)` and `IsDownstream(s, θ)` and separates forward vs. reversed calculations across production vs. identification contracts.
* **Deliverables:** Verified Part VII Z3/Clingo test suite.

### RQ3.4: Small-Scope Automated Model-Checking of Part XV Theorems + Hypothesis-Drop Counterexamples

* **CFS Stress-Test Objective:** Exhaustively test **hypothesis tightness** across all 12 mathematical results listed in Part XV (*"A mathematical error"*), verifying zero counterexamples when every stated hypothesis holds and synthesizing minimal counterexamples whenever *any* single hypothesis is dropped (`Audit 01 M10, m3`):
  1. *Finite monotone theorem* (Part VI) — drop upward closure or $\Gamma \in \mathsf{S}$;
  2. *Block theorem* (Part VI) — drop upward closure;
  3. *`(I2)`* (Part VII) — drop single-valuedness on a fibre;
  4. *`(I3)`* (Part VII) — bounded $Z \subsetneq \mathbb{R}^n$ check + drop $(Z-Z) \cap \ker M \subseteq \ker u^\top$;
  5. *`(O1)`* (Part VII) — drop step invariance at one edge;
  6. *`(T2)`* (Part VIII) — drop Lipschitz bound $\Lambda$;
  7. *`(CT2)`* (Part XII) — drop nonempty/total `Exec` (allow deadlock);
  8. *`(FC)`* (Part V) — test equality vs. strict inequality + drop pushforward measure $w'_K$;
  9. *Derivation 1* (Part XVI) — drop subset `(F1)` or correspondence monoid preservation;
  10. *Derivation 2* (Part XVI) — drop matched anchors;
  11. *Derivation 3 + Corollary* (Part XVI) — drop aspect-factoring $r(a,b)$ or factor-composability;
  12. *Derivation 11* (Part XVI) — drop intermediate subset `(F1)` via Part V counterexample.
* **Deliverables:** Automated `pytest` + `hypothesis` suite confirming 12/12 theorems under full hypotheses and 12/12 minimal hypothesis-drop counterexamples (plus any discovered hidden preconditions logged as Candidate CFS Refinements).

### RQ3.5: Concrete Enumeration & Property-Testing Designs for Part XV Attacks A–E

* **CFS Stress-Test Objective:** Build bounded enumerators and `hypothesis` property generators that surface anomalous, mathematically valid candidates for human philosophical inspection—stress-testing CFS against its own stated defeaters:
  1. **Attack A (Sufficiency of `(E)`):** Enumerate small finite `(D, E, p, t, Γ)` ($|V|\le 4, |J|\le 4, d\le 3, |C|\le 4$) with non-declared $t$ passing all 5 conjuncts of `(E)` while maximizing suspicious metrics (e.g., dense lookup-like relations passing `NonCircular`, disconnected subnetworks, borderline non-vacuous contracts). Surface top candidates to test whether `(E)` (or our `RQ2.2` `NonCircular` formalization) admits vacuous loopholes requiring a CFS refinement.
  2. **Attack B (Necessity of `(E)` / Transport):** Probe complex eliminative explanations (interlocking absences, global non-local obstructions, role-restricted omissions) to search for genuine explanations whose dependency structure resists finite-anchor `(F1)` factorization.
  3. **Attack C (Reinstatement of Kinds):** Generate twin candidates $(E_1, t_1), (E_2, t_2)$ sharing anchors and identical `(K)` edit-signatures yet varying labels/domain interpretations, checking whether any explanatory difference can appear without a distinguishing edit in $C$.
  4. **Attack D (Genesis / Provenance & `(R)`):** (i) Search finite $(\mathcal{T}, \mu, H, \rho, C)$ for unexpected population couplings fixing unseen pairs outside `Corollary` aspect rules; (ii) test candidate encodings attempting to compile small constructive critic episodes into selection populations, auditing where Part IV's *"no member of the history represents $t, H, \rho$"* clause fails; (iii) test accidental-duplicate vs. coupled-regulator boundary cases for `(R)`.
  5. **Attack E (Question-Finding):** Encode contracts $C$ as organizations $D_C$ per Derivation 5 and evaluate `(G)` over contract-modification episodes to detect trivial contract-mutation false positives (which would trivialize question-finding) vs. genuine shifts like $C_{\text{sens}} \to C_{\text{ext}}$.
* **Deliverables:** Ranked Attack A–E candidate dossiers and Candidate CFS Refinements log for author and human philosophical review.

---

## 5. Methodology, Verification Protocol & Spec-Readiness Gates

### 5.1 Literature & Official-Docs Verification (`semantics/research/verification/`)

Under [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md)'s evidential hygiene:
- Cognitive-science and neurosymbolic findings drawn from `research_notes/` / `review/` / `reports/` retain and display their verified `bibliography/` status (`ADR-0002`).
- Tool, software, and formal-methods documentation verified for Gaps 1, 2, and 5 is recorded in `semantics/research/verification/0{1,2,3}_*.json` (never merged into `bibliography/references.bib`), using the schema enforced by `scripts/validate_repo.py` (`key`, `authors`, `year`, `title`, `status: verified|corrected|unverifiable|not_found`, plus `entry_type`, `venue`, `url`/`doi`, `claim_fidelity`, `evidence_url`, `note`):
  * **`semantics/research/verification/01_r1_cfs_ir_protocol.json`:** Verification of Pydantic `2.14.4` JSON Schema output semantics, MCP tool-schema constraints, `llguidance` / `XGrammar 2` recursion & `additionalProperties` rules (`Audit 02 #21, #22, #118`), plus reused verified keys (`pan2023logiclm`, `zuo2025planetarium`, `valmeekam2023planning`, `kambhampati2024position`).
  * **`semantics/research/verification/02_r2_solver_complexity.json`:** Verification of Z3 `5.5.0` (`MBQI`, `qe`, `Optimize`, `unsat_core`), Clingo `5.8.3` (`#external`, `#project`, `asprin`, multi-shot Python control), ATMS/MARCO/Hitman sources (`Audit 02 #33, #39, #40, #42, #44`), and complexity / SCM causal-abstraction references (`eiter1995complexity`, `eiter1992complexity`, `fellows2012parameterized`, `vanrooij2008tractable`, `rubenstein2017causal`, `beckers2019abstracting`, `rischel2021compositional`, `geiger2025causala`).
  * **`semantics/research/verification/03_r3_witnesses_partxv.json`:** Verification of cognitive diagnostics and empirical episode parallels (`jin2023cladder`, `vafa2024evaluating`, `stavans2019catastrophic`, `piloto2022intuitive`), keeping Derivation 10's formal witness status distinct from empirical VOE caveats.

### 5.2 Reproducible Scratch Experiments & Candidate CFS Refinements Log

All empirical experiments execute inside `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/` against the pinned virtual environment (`env_versions.txt`: `python=3.12.16`, `z3-solver=5.5.0.0`, `clingo=5.8.3`, `pydantic=2.14.4`, `jsonschema=4.26.0`, `hypothesis=6.170.29`, `pytest=9.2.0`):
* **Track R1 Lab:** Pydantic v2 `CFS-IR` prototype schemas, `jsonschema` validation, zero-`eval` Z3/Clingo compilation checks, and 100-trial random-relabelling metamorphic invariance tests.
* **Track R2 Lab:** Head-to-head `(F1)` `MBQI` vs. `qe` vs. CEGAR timing curves for $|\Gamma|=2..10$; `NonCircular` Clause 1/2 stress tests; label-stripped `(K)` & $\equiv_\ell$ solvers; Z3+Clingo `(S)`/`(B)` and 3-valued `(K2)`/`(K3)`/receipts tests.
* **Track R3 Lab:** Executable Derivation 10 (`Variant A/B`, conditional `(EK)`), Part V–VII witness suites, 12/12 Part XV theorem & hypothesis-drop checks, and Attack A–E candidate enumerators.
* **Candidate CFS Refinements Log:** Every formal ambiguity, implicit theorem precondition, SCM separation theorem, or Attack A–E vulnerability discovered in Tracks R1–R3 is logged explicitly in Track R1–R3 research reports (`semantics/research/`) with (`target_part`, `observed_gap`, `candidate_refinement`, `empirical_or_proof_evidence`) for author approval—without mutating `semantics/claude_fable_semantics.md`.

### 5.3 Spec-Readiness Gates (Prerequisites Before Drafting the Build Proposal)

Before drafting `semantics/spec/` Build Proposals or writing any repository production code (`src/`), an **independent adversarial verifier** must confirm all four gates:

| Gate | Requirement | Quantitative / Structural Exit Criterion |
|---|---|---|
| **G1: Semantic Fidelity & CFS Strengthening** | `CFS-IR` and R2–R3 algorithms faithfully implement `claude_fable_semantics.md` Parts II–XVI, resolve Audit 01 `C1–C3`, `M1–M12` (with `M12` caveat), `m1–m15`, and document Candidate CFS Refinements cleanly without mutating the baseline. | 0 invented CFS labels; 100% Part XIV stratification; $\Theta$ & $\mathcal{N}$ strictly external (`"unsettled"` on omission); conditional `(EK)` in Derivation 10; explicit formal resolution of `NonCircular` Clause 1, $\mathcal{Q}$-along-$\pi$, and SCM causal-abstraction comparison. |
| **G2: Schema & Equivariance** | `CFS-IR` compiles cleanly for constrained decoding / MCP tool calling and enforces relabelling equivariance. | 100% pass under `pydantic 2.14.4` & `jsonschema 4.26.0` (`additionalProperties: false`, bounded recursion depth, zero `eval()`); 100% verdict invariance across 100 random relabellings per canonical witness. |
| **G3: Solver, Witness & Refutation Completeness** | R2 solvers and R3 witnesses/refutation checks run deterministically in `scratch/gaps_research/`. | 100% pass on Derivation 10, Part V counterexamples & 4 non-accounts, Derivation 9, Part VI support phenomena, all 5+1 Part VII constructions, 12/12 Part XV theorems + hypothesis drops; empirical $|\Gamma|=2..10$ curves logged; Attack A–E anomaly dossiers surfaced. |
| **G4: Verification & Repo Hygiene** | Adversarial citation/tool verification and repository validation integrity. | 0 `not_found` or unverified technical claims in `semantics/research/verification/0{1,2,3}_*.json`; `make validate` exits `0` with `0` errors; zero production code in the git repo; zero LLM model names in provenance. |
