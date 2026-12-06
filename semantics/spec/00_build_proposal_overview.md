---
title: "Spec 00: Build Proposal Overview — Symbolic Harness for Claude Fable Semantics (Slice 1: Gaps 1, 2, and 5)"
created: 2026-12-05
status: verified
method: >-
  LLM-assisted architectural synthesis and build proposal specification integrating
  Tracks R1–R3 and formal specifications 01_–03_; see ADR-0005.
sources:
  - CLAUDE.md
  - docs/decisions/ADR-0005-semantics-and-harness-mission.md
  - semantics/claude_fable_semantics.md
  - semantics/audit/00_audit_summary.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/02_citations_and_tool_claims.md
  - semantics/audit/03_repo_crosswalk.md
  - semantics/research/00_gaps_1_2_5_research_agenda.md
  - semantics/research/01_cfs_ir_and_llm_protocol.md
  - semantics/research/02_solver_algorithms_z3_clingo.md
  - semantics/research/03_witnesses_and_part_xv_workbench.md
  - semantics/spec/01_cfs_strengthening_proposals.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
layer: semantics (build proposal overview; see ADR-0005)
---

# Spec 00: Build Proposal Overview — Symbolic Harness for Claude Fable Semantics (Slice 1: Gaps 1, 2, and 5)

> [!IMPORTANT]
> **Spec-Before-Code & Baseline-Integrity Guardrails (`ADR-0005`):**
> 1. **Zero production code prior to human audit:** No `src/` directory or production `.py` package files exist inside this repository. All schemas, algorithms, and module layouts described below are normative build specifications awaiting human sign-off (Section 6).
> 2. **Versioned CFS baseline preserved:** [`claude_fable_semantics.md`](../claude_fable_semantics.md) (**CFS**) remains byte-for-byte unchanged. Candidate strengthenings [`CFS-S01`–`CFS-S12`](01_cfs_strengthening_proposals.md) are toggled explicitly via `cfs_semantics_mode: Literal["strengthened_v1", "strict_baseline"]` without mutating the baseline text.
> 3. **Strict Marr vs. Grain Separation:** `[Marr:C|A|I]` levels of analysis and CFS part–whole grain index $\ell$ remain strictly separated throughout (`Audit 03 §G`).

---

## 1. Executive Summary & Architectural Blueprint

### 1.1 Why This Build Proposal Replaces the Google Doc Survey

Under [ADR-0005](../../docs/decisions/ADR-0005-semantics-and-harness-mission.md), this repository executes a twin mission grounded in the symbolic-cognition and neurosymbolic literature corpus: **(1)** strengthening and formally stress-testing CFS (`01_cfs_strengthening_proposals.md`), and **(2)** specifying an auditable symbolic harness for LLMs to drive (`02_cfs_ir_and_driver_protocol_spec.md`, `03_verification_kernel_and_witness_spec.md`).

Three independent verified audits ([`00_audit_summary.md`](../audit/00_audit_summary.md)) established that coding directly from the owner-supplied Google Doc ([`symbolic_languages_for_fable_harness.md`](../research/symbolic_languages_for_fable_harness.md)) would fail semantically, algorithmically, and mechanically:
- **Semantic omissions & wrong computed relations (Audit 01: 3 critical, 12 major, 15 minor):** The survey omitted `Sel/Con/Ind/Dec/Acc` provenance (`C1`), omitted `(A)`, `NonCircular`, and `NonVacuous` (`C2`), unconditionally certified `(EK)` in trace step 6 (`C3`), collapsed $\Theta$ and $\mathcal N$ (`M1`), misattributed `(K)` kinds to wiring automorphisms (`M3`), misattributed fixed-wiring `Repl(a)` edits to DPO graph rewrites (`M4`), misattributed `(New)`/`≡_ℓ` to saturation/univalence (`M5`), conflated checking `(RC)` with having `(RC)` (`M6`), misattributed Derivation 11 to `oapply` (`M11`), and omitted Part XV defeaters (`M10`).
- **Concrete library, API & benchmark errors (Audit 02: 10 corrected, 11 unsupported):** The doc's 8-ecosystem polyglot blueprint targeted non-existent or incompatible APIs (`GATlab.jl` e-graphs, `AlgebraicRelations.jl` `oapply`, `CSetAutomorphisms.jl` pinned to `Catlab 0.14`, `catlog` DOTS, `MiniZinc 2.9.7` `assume`, `clingo-lpx` `!=`, Rosette quantified `pre`/`post`, and `NNsight 0.8 + vLLM` `.backward()`/CUDA-graph/hidden-activation editing).
- **Unmitigated neurosymbolic & equivariance gaps (Audit 03):** Grammar-constrained decoding alone leaves semantic mistranslation unsolved (`zuo2025planetarium`: 96.1% parseable / 94.4% solvable vs. 24.8% semantically correct), and LLMs fail relabelling invariance without deterministic metamorphic verification (`valmeekam2023planning`: Mystery Blocksworld 0.16% vs. 34.6%).

### 1.2 Single-Runtime Slice 1 Architecture (`Python 3.12 + Z3 5.5.0 + Clingo 5.8.3 + Pydantic 2.14.4`)

This build proposal replaces the premature 8-ecosystem polyglot stack with a **unified, auditable single-runtime verification core** (`Python 3.12.16` + `z3-solver 5.5.0.0` + `clingo 5.8.3` + `pydantic 2.14.4` + `jsonschema 4.26.0`, tested with `pytest 9.2.0` and `hypothesis 6.170.29`), backed by 100% reproducible scratch-lab benchmarks in Tracks R1–R3 ([`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md), [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md), [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md)).

```
  Unconstrained LLM Scratchpad (Phase 1)
                 │
                 ▼  (Phase 2: CFG / Strict Schema Emission; <= 9 < 16 unions/turn)
  ┌─────────────────────────────────────────────────────────────────────┐
  │  Gap 1: 12-Tool MCP Driver & CFS-IR v1.0 Gatekeeper (Spec 02)       │
  │  • Pydantic 2.14.4 (extra="forbid", plain Union anyOf, 0 defaults)  │
  │  • Non-recursive ExprDAG_FlatSSA (zero eval()), list[Entry] maps    │
  │  • Immutable sha256: handles + JSONL ReplayLogEntry determinism     │
  │  • Baseline Sanity Echo (define_organization) & First-Error Repair  │
  └──────────────┬─────────────────────────────────────┬────────────────┘
                 │                                     │
   External Primitives (Never Solver-Inferred)         ▼
   • Θ (ThetaInterface): Org_{ℓ,β}, histories,  ┌──────────────────────────────┐
     Sel/Con/Ind, (CT1) Deploy, active routes   │ Gap 2: Verification Kernel   │
   • 𝒩 (NormativeInterface): Act×K×Rsn×V_A     │ (Spec 03; strengthened_v1 /  │
   (Missing Θ/𝒩 -> status: "unsettled")        │  strict_baseline modes)      │
                                                │ • Z3 5.5.0 Compiler & Roles  │
                                                │ • 4-Stage (F1) Portfolio     │
                                                │ • (F2)+τ, (A) ker π⊆ker ψ_Q  │
                                                │ • Unified NC++ & NonVacuous  │
                                                │ • Label-Stripped (K) & ≡_ℓ   │
                                                │ • Clingo 5.8.3 (S)/(B)/(D),  │
                                                │   (H1)–(H3) Guard, (K2)/(K3) │
                                                │ • 100-Trial Relabelling Gate │
                                                └──────────────┬───────────────┘
                                                               │
                                                               ▼
                                                ┌──────────────────────────────┐
                                                │ Gap 5: Witness & Refutation  │
                                                │ Workbench (Suites W1–W6)     │
                                                │ • Deriv. 10, Part V–VII, IX  │
                                                │ • 12 Part XV Theorems+Drops  │
                                                │ • Attacks A–E & W6-Meta      │
                                                └──────────────────────────────┘
```

### 1.3 Scope Boundary: Slice 1 vs. Slice 2 vs. External $\Theta$ / $\mathcal N$

| Boundary Dimension | Included in Slice 1 (`00_–03_`) | Excluded / Deferred from Slice 1 |
|---|---|---|
| **Gaps Addressed** | **Gap 1** (`CFS-IR` v1.0 & 12-tool MCP driver), **Gap 2** (`Z3 5.5.0` + `Clingo 5.8.3` decision kernel & complexity envelope), **Gap 5** (Golden Suites `W1–W6` & Part XV refutation workbench). | **Gap 3** (Lean 4 `Pantograph`/`LeanInteract` dependent proof gatekeeper, `coinductive` `(CT2)`/`(T1)` proofs, Part XIII `(RC)` rewriting in Maude/Racket) and **Gap 4** (live PyTorch/vLLM neural probing via `pyvene` DAS / `NNsight 0.8` + Note 12's 9-criterion checklist) are explicitly **deferred to Slice 2**. |
| **External Primitives ($\Theta$, $\mathcal N$)** | Strictly external typed interfaces (`ThetaInterface`, `NormativeInterface`, plus declared `(O, P)` and `ScopeAndNormalLedger` pre-failure records). Missing external inputs propagate `VerdictEnvelope.status = "unsettled"`; valid `(R)/(G)/(P)/(EK)` evaluations emit `"conditional_certified"`. | The solver **never** infers $\operatorname{Org}_{\ell,\beta}(o)$ from neural weights, never invents history DAGs, never guesses obligations `(O, P)`, and never upgrades stipulated histories to unconditional `"certified"` (`Audit 01 C1, C3, M1`). |
| **CFS Strengthening Mode** | Explicit `cfs_semantics_mode: Literal["strengthened_v1", "strict_baseline"]` encoding all 12 proposals [`CFS-S01`–`CFS-S12`](01_cfs_strengthening_proposals.md). | Silent in-place edits to [`claude_fable_semantics.md`](../claude_fable_semantics.md). |

### 1.4 Proposed Target Package Layout (Post-Audit Coding Only)

> [!WARNING]
> **`[NOT YET BUILT — ZERO REPOSITORY CODE IN SLICE 1]`**
> The directory tree below is the **proposed post-audit target layout** for implementation *after* human audit sign-off on `semantics/spec/00_–03_`. **None of these `.py` files exist inside `/home/antigravity/aaronhepi76-hue/Computational-Semantics` during Slice 1.**

```text
# [PROPOSED TARGET LAYOUT — NOT YET BUILT]
src/fable_harness/
├── __init__.py
├── ir/
│   ├── sorts.py           # PortSort (7 sorts), GroundVal, PortDecl (Spec 02 §2.1)
│   ├── expr_dag.py        # ExprDAG_FlatSSA / FlatExprNode, topological & footprint checks (§2.2)
│   ├── organization.py    # RelationSpec, AlgebraicReparamDecl, OrganizationIR, EditAlgebra (§2.3–2.4)
│   ├── question.py        # QueryAST (5 variants), QuestionIR, infer_respect (§2.5)
│   ├── transport.py       # TransportIR, ∂λ exposure check, CandidateAccountIR (§2.6)
│   ├── primitives.py      # ThetaInterface, NormativeInterface, ScopeAndNormalLedger, Provenance (§2.7.1–2.7.3)
│   ├── criticism.py       # CriticismIR, ReceiptEntry, ArgumentStandingEntry, K3 rules (§2.7.4)
│   └── verdicts.py        # GradedStandardFS, TrajectoryBoundT2, VerdictEnvelope, Counterexamples (§2.7.5–2.7.6)
├── kernel/
│   ├── z3_compiler.py     # CompiledOrg, BitVec(N), TupleSort flattening, zero-eval() ExprDAG (Spec 03 §2.1)
│   ├── algebra_checks.py  # Domain nonemptiness, Kleene associativity, Z3 cylinder & closure (§2.2)
│   ├── roles.py           # projections_equal (64-pt AllSAT + ForAll), interventional derive_roles (§2.3)
│   ├── f1_portfolio.py    # Exposure gate, G_Γ clusters, 4-stage (F1) portfolio, minimal CEX (§3)
│   ├── f2_a_nc_nv.py      # (F2)+τ hom, (A) pullback ker π ⊆ ker ψ_Q, QRange, NC++, NonVacuous (§4)
│   ├── kinds_equiv.py     # strip_labels, 3-round 1-WL + (f, g_v)-first (K), ≡_ℓ, RepSet, relay (§5)
│   ├── clingo_support.py  # Lemma S-1 cache, multi-shot #external, (H1)–(H3) guard, (S)/(B)/(D)/Pres(F), (FS)/(T2) (§6.1–6.2)
│   └── clingo_receipts.py # Bounded-polarity lit(pos/neg, Claim) open-world receipts, (K2)/(K3) (§6.3)
└── mcp/
    ├── server.py          # MCP Draft 2020-12 12-tool server, phase-active filtering, transform_schema() (Spec 02 §3)
    ├── handles.py         # Immutable sha256: registry & deterministic JSONL ReplayLogEntry (§3.2)
    └── metamorphic.py     # relabel_org_and_contract & 100-trial random-relabelling gate (§3.4)

tests/fable_harness/       # [PROPOSED TARGET TESTS — NOT YET BUILT]
├── test_schema_compat.py  # Draft 2020-12, provider strict/transform_schema, and llguidance/XGrammar 2 probes
├── test_w1_deriv10.py     # Suite W1 (W1-01..W1-08)
├── test_w2_grouping.py    # Suite W2 (W2-01..W2-04)
├── test_w3_nonaccounts.py # Suite W3 (W3-01a..W3-04b)
├── test_w4_kernel.py      # Suite W4 (W4-01..W4-09: Deriv 9, Part VI, receipts, roles, CA-2, scaling)
├── test_w5_part7.py       # Suite W5 (W5-01..W5-06)
└── test_w6_part15.py      # Suite W6 (W6-T01..T12, W6-AttA..AttE, W6-Meta 300-trial gate)
```

---

## 2. Cross-Spec Index (`00_–03_`)

| Specification Document | Role & Scope | Key Artifacts Defined |
|---|---|---|
| **`00_build_proposal_overview.md`** *(this document)* | Executive blueprint, cross-spec decision table, M1–M5 build plan, SLAs, and 8-item human audit checklist. | Slice 1 vs. Slice 2 boundary, target package layout (`NOT YET BUILT`), M1–M5 roadmap. |
| [`01_cfs_strengthening_proposals.md`](01_cfs_strengthening_proposals.md) | Reconciles all 18 Track R1–R3 findings into 12 canonical proposals (`CFS-S01`–`CFS-S12`) across Tiers 1–3. | Exact CFS Part/section/line citations, current vs. amended wording, `strengthened_v1` vs. `strict_baseline` mode contracts. |
| [`02_cfs_ir_and_driver_protocol_spec.md`](02_cfs_ir_and_driver_protocol_spec.md) | Normative Gap 1 data model and LLM interface protocol. | `I-01`–`I-08` schema invariants, `CFS-IR` v1.0 types, `VerdictEnvelope`, 12 MCP tool contracts, `sha256:` handles, `ReplayLogEntry`, typed error diagnostics. |
| [`03_verification_kernel_and_witness_spec.md`](03_verification_kernel_and_witness_spec.md) | Normative Gap 2 solver kernel and Gap 5 regression suite. | Z3 compiler, `derive_roles`, 4-stage `(F1)` portfolio, `NC++`, `(K)`/`≡_ℓ`, Clingo `(S)`/`(K2)/(K3)`, complexity envelope, golden Suites `W1–W6`. |

---

## 3. Research-to-Spec Architectural Decision Table

Every major engineering choice in `01_–03_` is anchored to live empirical data or formal proofs verified in [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md), [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md), and [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md):

| Architectural Choice | Spec Locus | Empirical Data / Formal Proof Grounding (`01_–03_`) |
|---|---|---|
| **Single-runtime `Python 3.12 + Z3 5.5.0 + Clingo 5.8.3 + Pydantic 2.14.4`** | `00_` §1.2, `02_` §1.1, `03_` §1.1 | Avoids 8 broken/incompatible polyglot APIs documented in Audit 02 (`GATlab`, `AlgebraicRelations`, `CSetAutomorphisms`, `catlog`, `clingo-lpx`, `NNsight+vLLM`), executing all R1–R3 benchmarks deterministically in one Python runtime. |
| **Multi-sorted `PortSort` (`BitVec(N)` + flattened `TupleSort`) + `SymFiniteRel` + `AlgebraicReparamDecl` (`CFS-S11`)** | `02_` §§2.1–2.3, `03_` §2.1 | `01_` Exp 2: `FiniteSetSort(6)` (`BitVec(6)`) + 3 compile-time unrolled `ExprFiniteForAll(0..5)` nodes encode Derivation 10's $5.01\times 10^{13}$-tuple sensor space in 5 top-level nodes (`411.87 ms` compile+solve, `355.82 ms` compile+validate); `c = cot θ > 0` makes Part VII shadow solvable in Z3 `QF_NRA`. |
| **`ExprDAG_FlatSSA` + plain `Union` (`anyOf`) + `0` defaults + `list[Entry]` + `transform_schema()` + phase filtering (`<= 9 < 16` unions)** | `02_` §§1.2, 3.1, 3.3 | `01_` §6.1–6.2 (`pydantic 2.14.4` + `jsonschema 4.26.0`): `Field(discriminator=...)` (`oneOf`) and `dict[str, V]` fail strict provider & CFG schemas; `ExprAST_Recursive` fails acyclic provider limits (`$ref` cycle); `ExprDAG_FlatSSA` (`5,557 B`, `0` cycles, `11` bounds) + all 12 tools pass Draft `2020-12`, all audited provider targets (`transform_schema()`), `llguidance`, and `XGrammar 2`. |
| **Two-phase scratchpad/CFG + baseline echo (`define_organization`) + `100`-trial metamorphic relabelling + typed first-error feedback** | `02_` §§3.1, 3.4 | Mitigates Tam et al. (2024) format degradation, Planetarium (`96.1%` parse vs. `24.8%` semantic, `zuo2025planetarium`), Mystery Blocksworld (`0.16%` vs. `34.6%`, `valmeekam2023planning`), and LLM self-critique (`stechly2025self`: `87%` vs. `60%`); `01_` Exp 5 passes **`300/300` random relabellings in `45,583.6 ms`**. |
| **Fixed-wiring `OrganizationIR`, `EditPortSetTag` Z3 cylinder checks, Boundary-Baseline Closure & interventional `derive_roles` (`CFS-S04`)** | `02_` §2.4, `03_` §§2.2–2.3 | `01_` Exp 3 (`r1_ir_experiments.py`): Observational `slice` causes **2 false positives** on XOR Gate and **false positive `IsDownstream(w, u)`** on Collider Trap (`u'=u⊕v, w=v`), whereas interventional `a_u ∘ a_m` vs. `a_m` with single-port `a_u` achieves **zero false positives**; distinguishes Derivation 10 Variant A vs. Variant B (`M12`). |
| **4-Stage Hybrid `(F1)` Portfolio (`_check_all_forward_folded` $\to$ `G_Γ` clusters $\to$ BFS `|U_r| <= 2` $\to$ domain-dispatched Stage 4) (`CFS-S03`, `CFS-S12`)** | `03_` §§3.1–3.4 | `02_` §2.2–2.3 (`r2_results.json`): Rejects single-method `folded_qe` (timeouts `>3006 ms` at `|Γ|=3` finite & `|Γ|=2` `QF_LRA`) and continuous `folded_mbqi` (`>3005 ms` at `|Γ|=4`). Hybrid portfolio achieves **`135.998 ms`** at `|Γ|=10` decoupled (vs. `>5043 ms`), **`103.111–119.962 ms`** deterministic failure detection at `|Γ|=10`, **`1067.207 ms`** at `|Γ|=8` coupled finite passing, and **`1135.855 ms`** at `|Γ|=6` `QF_LRA` passing; Stage 1 (`subnetwork_background`) + cluster checks defeat `bg_cex` (`Lemma 1`) and `empty_mask_edge_case` (`Theorem 1`), while `assembly_background` remains isolated at `(F2)`/`(A)`/`NC-bg`. |
| **Pullback factorization $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ for `(A)` & `QRange_C(t)` (`CFS-S05`)** | `02_` §2.5, `03_` §4.2 | `01_` Exp 4a: On all $B_3 = 5$ partitions of Part V's 3-component lattice, separates $t_{\text{fine}}$ (`5` queries answered) from $t_{\text{coarse}}$ (`2` coarsening-measurable queries answered) without allowing trivial constant coarsenings. |
| **Unified `NC++` (`NC-bg` + `NC-1` + `NC-2a` + `NC-2b'` + `NC-3`) (`CFS-S01`)** | `01_` §3, `02_` §2.7.6, `03_` §4.3 | `02_` **Theorem NC-1** (`r2_results.json` lines `446–501`) + `03_` §6 (`Attack A`): Rejects `p_because_p_with_law_deletion`, `dummy_port_padded_p_because_p`, `Cand_dummy_port_lump`, and `bell_beside_tide` (single & joint) that fool `BlockRemovalOnly`, while keeping `S1_2comp_bg` passing via `NC-bg`. |
| **Label-stripped `(K)` with bijective $g_v$, 1-WL + `(f, g_v)`-first pruning & `≡_ℓ` (`CFS-S02`, `CFS-S06`)** | `03_` §5 | `02_` **Theorem K-1** (symmetry requires bijective $g_v$); `03_` `t09_deriv1` (Derivation 1 Corollary needs `Repl`/`PortSet` alignment) & `K_factored_twins` vs. `K_lumped_twins_under_single_b0` (`CFS-S06`). `(f, g_v)`-first solves Derivation 10 twins in `2.127–7.657 ms` and `|J|=10, |C|=20` in `9.645–13.078 ms` (vs. `19!` blowup). |
| **Subset `(F1)` caching + Clingo `5.8.3` `(H1)–(H3)` guard + bounded-polarity open-world receipts (`CFS-S08`)** | `02_` §2.7.4–2.7.5, `03_` §6 | `02_` §5 (`r2_results.json` lines `608–943`): Eliminates **79.5%–95.1%** Z3 calls (**4.73x–19.61x** speedup, `1208.28 ms` at `|Γ|=8`); prevents unsound dualization under interference (`S={{k1}}`); enforces open-world 3-valued receipts, `(K2)` non-falsifying withdrawal, and 7-model `(K3)` Duhem–Quine blame. |
| **SCM separation & joint primal treewidth `tw(D ∪ E ∪ π)` envelope (`CFS-S10`, `CFS-S12`)** | `01_` §§5, `03_` §7 | `02_` **Theorems CA-1..CA-3** (Z3 separation witness `causal_abstraction_separation`), **Theorem C-1** ($\Sigma_2^P/\Pi_2^P$-complete), **Theorem C-2** (`separator_injectivity_refutation` refuting `E`-only treewidth gluing), and **Theorem C-3** (co-NP-hard at `tw(D)=0`, FPT in `tw(D ∪ E ∪ π)`). |

---

## 4. Staged Build Plan (`M1`–`M5`), Dependency Pinning & Verified SLAs

### 4.1 Pinned Dependency Matrix (Verified in Scratch Lab)

| Component | Exact Pinned Version | Role in Production Harness | Verified Grounding |
|---|---|---|---|
| `python` | `3.12.16` | Single-runtime host, `CFS-IR` validation, MCP server | `00_` §5.2, `01_`–`03_` |
| `z3-solver` | `5.5.0.0` (`Z3 5.5.0`) | `CompiledOrg`, `derive_roles`, 4-stage `(F1)`, `(F2)`, `(A)`, `(K)` fallback, Part VII `QF_LIA`/`QF_LRA`/`QF_NRA` | `02_` §2, `03_` §§2–5 |
| `clingo` | `5.8.3` | Multi-shot `#external`/`#project` `(S)`/`(B)`/`(D)`/`Pres(F)`, hitting-set dualization, `RECEIPTS_ASP_CORE` `(K2)/(K3)` | `02_` §5, `03_` §6 |
| `pydantic` | `2.14.4` | `StrictModel` (`extra="forbid"`), zero-default `T | None`, `ExprDAG_FlatSSA`, JSON Schema Draft `2020-12` export | `01_` §6.1, `02_` §1.2 |
| `jsonschema` | `4.26.0` | Draft `2020-12` validation + CI provider-subset compatibility checks | `01_` §6.1, `02_` §1.2 |
| `pytest` / `hypothesis` | `9.2.0` / `6.170.29` | Gap 5 Suites `W1`–`W6`, property-based algebraic/theorem-drop generators | `00_` §5.2, `03_` §8 |

### 4.2 Staged Milestones (`M1`–`M5`) & Exit Gates

| Milestone | Scope Built (Post-Audit) | Normative Exit Gate (`03_` Suites) & Verified Latency SLAs |
|---|---|---|
| **M1: `CFS-IR` v1.0 & Zero-`eval()` Z3 Compiler** | `ir/` package (`PortSort`, `ExprDAG_FlatSSA`, `RelationSpec`, `AlgebraicReparamDecl`, `OrganizationIR`, `EditAlgebra`, `QuestionIR`, `TransportIR`, `CandidateAccountIR`, `ThetaInterface`, `NormativeInterface`, `ScopeAndNormalLedger`, `VerdictEnvelope`); `z3_compiler.py`; `algebra_checks.py`; Draft `2020-12` + `transform_schema()` schema CI gate. | `100%` pass on `I-01`–`I-08` schema probes (`opt=0`, `has_ref_cycle=False`, `unions<=9`, `OAI=True`, `Anth_tx=True`, `LLG=True`); **`W1-01`** (`<= 1,000 ms`, `BitVec(6)` `411.87 ms`) & **`W5-06`** `QF_NRA` reparameterization (`<= 100 ms`). |
| **M2: Verification Kernel Core (`roles`, `(F1)` Portfolio, `(F2)+τ`, `(A)`, `NC++`, `NonVacuous`)** | `roles.py` (interventional `derive_roles` + `strict_baseline` toggle); `f1_portfolio.py` (exposure gate + 4-stage portfolio + `extract_minimal_failing_subset` + configurable `3000ms`/`5000ms` caps); `f2_a_nc_nv.py` (`(F2)+τ`, `(A)` pullback `ker π ⊆ ker ψ_Q`, `QRange_C(t)`, `NC++`, `NonVacuous`). | **`W1-02..04`**, **`W1-06`**, **`W2-01..04`** (`<= 250 ms`), **`W3-01a..04b`** (`<= 100 ms/case`), **`W4-01`** (`<= 100 ms`), **`W4-06..08`** (`<= 500 ms`), **`W4-09`** (`|Γ|=10` decoupled `<= 300 ms`, `|Γ|=10` `qf_lra` fail `<= 250 ms`, `|Γ|=8` finite pass `<= 2,000 ms`, `|Γ|=6` `qf_lra` pass `<= 2,000 ms`), **`W5-01..05`** (`<= 150 ms/case`). |
| **M3: `(K)`, `≡_ℓ`, Clingo `(S)`/`(K2)/(K3)`, Provenance & Conditional `(EK)`** | `kinds_equiv.py` (`strip_labels`, 1-WL + `(f, g_v)`-first, Z3 fallback, `≡_ℓ`, `(CT1)`-gated `RepSet_{<e}`, relay test); `clingo_support.py` (`Lemma S-1` cache, `#external`/`#project`, `(H1)–(H3)` guard, `(FS)`/`(FC)`/`(T2)` reactive $D^{(n)}$); `clingo_receipts.py` (`RECEIPTS_ASP_CORE`); ordered `Sel→Con→Ind→Dec→Acc` + conditional `(G)/(P)/(EK)`. | **`W1-05a/b`** (`<= 500 ms`), **`W1-07a/b`** (`"conditional_certified"` vs. `"unsettled"` `<= 50 ms`), **`W1-08`** (`<= 2,000 ms` hybrid / `<= 25,000 ms` brute), **`W4-02..05`** (`<= 500 ms`; `(S)` cache `>= 4.7x` speedup / `>= 79.5%` calls saved), **`W4-09`** `(K)` `|J|=10,|C|=20` (`<= 25 ms`). |
| **M4: 12-Tool MCP Driver, `sha256:` Handles, Replay & Metamorphic Gate** | `mcp/server.py` (all 12 tools, phase-active tool filtering `<= 9 < 16` unions/turn, `transform_schema()` adapter, two-phase scratchpad + CFG support, baseline sanity echo, typed first-error repair diagnostics); `mcp/handles.py` (`sha256:` registry + `ReplayLogEntry` JSONL); `mcp/metamorphic.py`. | Byte-identical `ReplayLogEntry` replay determinism (`100%` `output_sha256` match); **`W6-Meta`** (`300/300 PASS` across Derivation 10 + XOR + Shadow `QF_NRA` `<= 60,000 ms`, verified `45,583.6 ms`); phase-active union sum `<= 9` across Phases A–E. |
| **M5: Part XV Refutation Workbench & CI Release Gate** | Full offline `pytest` + `hypothesis` regression suite for all 12 Part XV theorems + hypothesis drops (`W6-T01..T12`) and bounded Attack A–E probes (`W6-AttA..AttE`); CI integration alongside `make validate`. | **`W6-T01..T12`** (`12/12` pass + `12/12` hypothesis drops `<= 2,000 ms`), **`W6-AttA..AttE`** (`<= 300 ms/probe`), total `Suites W1–W6` green (`<= 65 s`). |

---

## 5. Human Audit Decision Checklist (8 Decisions Required Before Coding)

Before authorizing Milestone `M1` implementation inside the repository, the project lead is asked to confirm or adjust the following **8 concrete engineering and theoretical decisions**:

- [ ] **Decision 1 — Approval of `CFS-S01`–`CFS-S12` & Default Mode (`strengthened_v1` vs. `strict_baseline`):**
  Approve [`01_cfs_strengthening_proposals.md`](01_cfs_strengthening_proposals.md) (`CFS-S01`–`CFS-S12`), confirm whether `strengthened_v1` should be the default runtime mode while [`claude_fable_semantics.md`](../claude_fable_semantics.md) stays frozen, and indicate which Tier 1/Tier 2 amendments (`CFS-S01`–`CFS-S09`) should be promoted into a future author-approved revision of CFS.
- [ ] **Decision 2 — Single-Runtime Slice 1 Stack & Deferral of Gaps 3–4 to Slice 2:**
  Approve consolidating Slice 1 onto `Python 3.12.16 + z3-solver 5.5.0.0 + clingo 5.8.3 + pydantic 2.14.4 + jsonschema 4.26.0`, deferring Lean 4 / Maude (`Gap 3`) and `pyvene` / `NNsight 0.8` live neural probing (`Gap 4`) to Slice 2.
- [ ] **Decision 3 — `CFS-IR` v1.0 Schema Constraints (`ExprDAG_FlatSSA`, Zero Defaults, `list[Entry]`, `prefixItems` Portability):**
  Approve Invariants `I-01`–`I-08` ([`02_cfs_ir_and_driver_protocol_spec.md`](02_cfs_ir_and_driver_protocol_spec.md) §1.2)—including Anthropic SDK `transform_schema()` preprocessing and phase-active tool filtering (`<= 9 < 16` unions/turn)—and decide whether `tuple[str, str]` fields (`prefixItems`) remain native or desugar unconditionally to explicit `ContractPair(edit_id, boundary_id)` objects across all adapters.
- [ ] **Decision 4 — Transcendental & Infinite-Domain Policy (`CFS-S11`):**
  Confirm rejecting unreparameterized transcendental syntax (`cot`, `sin`, `cos`, `exp`, `log`) in `SMTRel`, requiring either a declared order-isomorphic `AlgebraicReparamDecl` into decidable `QF_NRA` (`nlsat`) or an explicit `(FS)`/`(T2)` graded/external QE delegation tag.
- [ ] **Decision 5 — Default Resource Caps & Clean `"timeout"` Contract (`CFS-S12`):**
  Approve `KernelResourceCaps` defaults (`per_call_timeout_ms=3000`, `per_loop_timeout_ms=5000`, `clingo_solve_timeout_ms=5000`, `max_gamma_for_exact_support=12`, `max_qf_proj_enum=64`, `max_finite_forall_universe=64`, `max_k_fast_arity=4`, `max_k_fast_dom=5`) and confirm that budget exhaustion ALWAYS yields `status="timeout"` (never coerced to `"certified"` or `"refuted"`).
- [ ] **Decision 6 — Metamorphic Random-Relabelling Budget (`W6-Meta`):**
  Confirm `run_metamorphic_relabelling_trials = 100` as the interactive `check_account` default (`~15 s` per candidate, `45.6 s` for 300 trials across 3 benchmarks), or set a lower online default (e.g., `10`–`25` trials during interactive LLM loops and `100` trials in CI/golden regression).
- [ ] **Decision 7 — `(FS)` Full-Coverage Strictness (`CFS-S08`) & Derivation 10 Variant A/B Canonical Framing (`Audit 01 M12`):**
  Decide whether `GradedStandardFS.require_full_coverage` defaults to `False` (always reporting `uncovered_measure_fraction` as required scope telemetry) or `True` ($\bigcup\mathcal K = C$), and confirm retaining both Variant A (bare Derivation 10 edits) and Variant B (`+ set_occ`) in Golden Suite `W1`.
- [ ] **Decision 8 — External $\Theta$ / $\mathcal N$ Interface Boundary & Post-Audit Package Kickoff:**
  Confirm that $\Theta$ (`ThetaInterface`) and $\mathcal N$ (`NormativeInterface`) remain strictly external in Slice 1 (`"unsettled"` on omission; `"conditional_certified"` on `(R)/(G)/(P)/(EK)`), and approve the proposed `src/fable_harness/` + `tests/fable_harness/` layout for Milestone `M1` kickoff once `semantics/audit/04_build_proposal_audit.md` signs off.
