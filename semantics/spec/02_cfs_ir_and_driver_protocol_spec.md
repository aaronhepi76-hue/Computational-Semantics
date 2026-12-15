---
title: "Spec 02: CFS-IR v1.0 Formal Type Grammar and 12-Tool MCP Driver Protocol"
created: 2026-12-05
status: verified
method: "LLM-assisted formal specification; see ADR-0005"
sources:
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
  - docs/decisions/ADR-0005-semantics-and-harness-mission.md
layer: semantics (specification; see ADR-0005)
---

# Spec 02: `CFS-IR` v1.0 Formal Type Grammar and 12-Tool MCP Driver Protocol

> [!IMPORTANT]
> **Spec-Before-Code & Baseline-Integrity Guardrails (`ADR-0005`):** This document is a normative, implementation-ready engineering specification for **Gap 1** (Slice 1) of the symbolic harness. No production Python package (`src/` or `.py` files inside the repository) exists or may be written until human review approves `semantics/spec/00_–03_`. `CFS-IR` and the 12-tool Model Context Protocol (`MCP`) driver are **harness engineering constructs**, not primitives of the *Claude Fable Semantics* ([`claude_fable_semantics.md`](../claude_fable_semantics.md), hereafter **CFS**, Audit 01 `m5`). CFS remains byte-for-byte unchanged as the versioned baseline; candidate strengthenings [`CFS-S01`–`CFS-S12`](01_cfs_strengthening_proposals.md) are toggled explicitly via `cfs_semantics_mode: Literal["strengthened_v1", "strict_baseline"]`.

---

## 1. Scope, Part XIV Mapping, Design Invariants & Strict JSON Schema Rules

### 1.1 Architectural Scope and CFS Part XIV Dependence Stratification

`CFS-IR` v1.0 targets the Slice 1 single-runtime verification stack (`Python 3.12.16`, `Pydantic 2.14.4`, `jsonschema 4.26.0`, `z3-solver 5.5.0.0`, `clingo 5.8.3`). Following Audit 01 (`M1`, `C1`–`C3`), `CFS-IR` v1.0 enforces CFS Part XIV's dependence order strictly:

| CFS Part XIV Stratum | CFS Construct(s) | Normative `CFS-IR` v1.0 Representation | Mutability / Provenance Rule |
|---|---|---|---|
| **External Primitives** | Physical module $\Theta$ (`Org_{ℓ,β}`, histories, `(CT1)`/`Deploy`); Normative relation $\mathcal N$ | `ThetaInterface`, `NormativeInterface` | **Strictly external** (`"theta_given"` / `"normative_given"` / `"stipulated"`). Missing entries propagate `VerdictEnvelope.status = "unsettled"`. |
| **Declared Indices** | Grain $\ell$, boundary $\beta$, continuity $\Omega$, contract $C$, standard/metric | `DeclaredIndices`, `ScopeLedgerEntry`, `ScopeAndNormalLedger` | Append-only timestamped ledger; post-failure narrowing triggers `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` (`Audit 01 M9`). **Never conflate $\ell$ with `[Marr:C|A|I]`.** |
| **Declared Inputs** | Obligations $(O, P)$, `scope_exclusions`, `normal_conditions`, `subnetwork_background`, `assembly_background`, variation family $\mathcal V$, omission/measure inputs | `PoseQuestionInput`, `ProposeAccountInput`, `CheckSupportInput`, `RecordConstructionWitnessInput` | Explicitly recorded inside `VerdictEnvelope.given: list[GivenDependency]`; omission yields `"unsettled"`. |
| **Core Derived Objects** | `(O)` organizations, roles, `(K)` signatures, `(Q)` queries, `(E)` accounts, `(S)/(B)/(D)` supports, provenance `Sel→Con→Ind→Dec→Acc`, `(R)`, `(K1)/(K2)/(K3)`, `(New)`, `(G)`, `(P)`, `(EK)` | `OrganizationIR`, `QuestionIR`, `TransportIR`, `CandidateAccountIR`, `CriticismIR`, `ReceiptEntry`, `VerdictEnvelope` | Computed deterministically by the Gap 2 kernel (`03_verification_kernel_and_witness_spec.md`). `(G)/(P)/(EK)` return `"conditional_certified"` (never unconditional `"certified"`). |

Gap 3 (Lean 4 dependent index proof gatekeeper & Part XIII `(RC)` reflection) and Gap 4 (live neural probing via `pyvene` / `NNsight 0.8`) are deferred to Slice 2, though `ScopeAndNormalLedger` and `GradedStandardFS` enforce the index-hygiene and per-contrast-class `(FS)` prerequisites in Slice 1 (`Audit 01 M2, M9`).

---

### 1.2 Eight Mandatory Design & Strict JSON-Schema Invariants (`I-01`–`I-08`)

Every `CFS-IR` v1.0 Pydantic v2 model and MCP tool schema MUST satisfy all eight invariants verified in [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md) §6.1:

- **`I-01` (Zero `eval()` / `exec()` / Raw Solver String Interpolation):** Expressions, component relations, port maps, and queries MUST parse into closed Pydantic ASTs and compile exclusively via structural recursion over literal `kind` tags into `z3` AST expressions or `clingo` ground atoms. Python `eval()`, `exec()`, `compile()`, and raw SMT-LIB / AnsProlog string splicing from LLM text are **forbidden**.
- **`I-02` (Closed Object Schemas via `ConfigDict(extra="forbid")`):** All `CFS-IR` v1.0 models MUST inherit from `StrictModel(BaseModel)` configured with `model_config = ConfigDict(extra="forbid")`, guaranteeing `"additionalProperties": false` on every object schema in JSON Schema Draft `2020-12`.
- **`I-03` (Plain `Union` `anyOf` Tags — NO `Field(discriminator=...)`):** Tagged unions MUST use plain `typing.Union[A, B, ...]` where every variant carries an explicit `kind: Literal["..."]` field. `pydantic.Field(discriminator=...)` emits JSON Schema `"oneOf"` and `"discriminator"`, which causes hard HTTP `400` rejections on **Anthropic Strict** (`"Not supported: oneOf"`), fails **OpenAI Strict**, and reduces `llguidance` MaskBench coverage (`68%` without `coerce_one_of: true`). Plain `Union` emits `"anyOf"` + `$defs`, passing all target providers and CFG engines.
- **`I-04` (Zero Defaulted Fields — `optional_properties == 0`):** No field on any `CFS-IR` v1.0 schema or MCP tool input/output model may define a Python default value (`= None`, `= "var"`, `= []`, `= False`). Nullable fields MUST be declared as required union types `T | None` without defaults. This guarantees `optional_properties == 0` and `"default"` keyword count `== 0`, satisfying **OpenAI Strict** (all fields required) and preventing depletion of **Anthropic Strict**'s per-request optional-parameter cap (`<= 24`).
- **`I-05` (`list[Entry]` Key-Value Lists Instead of `dict[str, V]`):** Unbounded `dict[str, V]` emits schema-valued `"additionalProperties": {...}`, which breaks **OpenAI Strict**, **Anthropic Strict**, and CFG compilers (`llguidance` / `XGrammar 2`). Every associative mapping (`compose_table`, `tau`, `sigma`, `lam`, `pi`, `weights`, `scope_exclusions`, etc.) MUST be encoded as a typed `list[Entry]` with an explicit `@model_validator(mode="after")` key-uniqueness check.
  - *Tuple Portability Note (`prefixItems`):* Python `tuple[str, str]` fields (e.g. `contract_pairs: list[tuple[str, str]]`) emit Draft `2020-12` `"prefixItems"` (`minItems: 2, maxItems: 2`), which passes Pydantic, `jsonschema`, `llguidance`, and the audited provider schema checker (`r1_ir_experiments.py` Exp 1). Any target adapter that strips or rejects `"prefixItems"` MUST canonically desugar `tuple[str, str]` into `ContractPair(edit_id: str, boundary_id: str)` (and `ValueMapEntry` / `PartitionMapEntry`) without altering wire semantics.
- **`I-06` (Non-Recursive `ExprDAG_FlatSSA` with `idx < self_idx` Topological Acyclicity):** Recursive `$ref` cycles cause HTTP `400` rejections on **Anthropic Strict** and risk breaching **OpenAI Strict**'s `10`-level nesting limit. All formulas compile to the flat SSA DAG `ExprDAG` (canonical schema pattern `ExprDAG_FlatSSA`), where `nodes: list[FlatExprNode]` is topologically ordered and Pydantic's `@model_validator` enforces `child_idx < self_idx` for every index reference (and non-recursive `body_nodes` inside `ExprFiniteForAll`), yielding `has_ref_cycle == False` and `max_static_depth == 7`.
- **`I-07` (Anthropic SDK `transform_schema()` vs. Raw JSON-Schema Bounds):** Because `Field(ge=...)`, `Field(le=...)`, `Field(gt=...)`, and `Field(min_length=...)` emit Draft `2020-12` `minimum`/`maximum`/`exclusiveMinimum`/`minLength` keywords, raw JSON-Schema submission fails **Anthropic Strict** (`anthropic_raw_strict_ok = False` on `ExprDAG_FlatSSA` [11 bounds] and bound-bearing MCP tools). Therefore all **Anthropic Strict** requests MUST pass tool/output schemas through the Anthropic SDK `transform_schema()` preprocessor (which relocates numeric/string bounds into field descriptions for LLM guidance while Pydantic enforces them deterministically client-side, yielding `anthropic_sdk_transformed_ok = True`), alongside **OpenAI Strict** (`<= 5000` total properties, root `type: "object"`), **Gemini Structured Outputs** (`anyOf`, `$defs/$ref`, bounded depth, server-side ignoring of bounds), and local CFG decoding (`llguidance` / `XGrammar 2`).
- **`I-08` (Phase-Active Tool Filtering — `<= 9 < 16` Union-Typed Parameters Per Turn):** **Anthropic Strict** sums union-typed properties across **all** tools sent with `strict: true` in a single request and rejects requests exceeding `16` (`<= 20` strict tools, `<= 16` union-typed parameters). Batching heavy schemas simultaneously (e.g. `define_organization` [7 unions] + `pose_question` [8] + `propose_account` [9] = `24 > 16`) will fail. The MCP driver MUST perform **phase-active tool filtering**, exposing only the active phase's tool(s) (or enabling `strict: true` solely on the active tool), strictly guaranteeing **`<= 9 < 16` union-typed parameters per turn** (maximum single tool = `9` on `propose_account` and `compose_transports`).

#### Empirical Schema Audit Baseline (`01_cfs_ir_and_llm_protocol.md` §6.1, `pydantic 2.14.4` + `jsonschema 4.26.0`)

| Probe Schema | JSON Bytes | `$defs` | `oneOf` / `anyOf` | `$ref` Cycle | OpenAI Strict | Anthropic Strict (`transform_schema()`) | `llguidance` / `XGrammar 2` |
|---|---:|---:|---:|---:|---|---|---|
| `DiscUnionProbe(Field(discriminator=...))` | 2,758 | 8 | 1 / 2 | `False` | `False` | `False` | `False` |
| `PlainUnionProbe` (no `discriminator`) | 2,647 | 8 | 0 / 3 | `False` | **`True`** | **`True`** | **`True`** |
| `DictMapProbe(dict[str, int])` | 193 | 0 | 0 / 0 | `False` | `False` | `False` | `False` |
| `EntryListMapProbe(list[Entry])` | 458 | 1 | 0 / 0 | `False` | **`True`** | **`True`** | **`True`** |
| `ExprAST_Recursive` | 691 | 1 | 0 / 2 | `True` | `True` ($\le 10$) | **`False`** | `True` |
| `ExprAST_Depth3_Unrolled` | 1,958 | 4 | 0 / 8 | `False` | `True` (depth $\le 3$) | `True` | `True` |
| **`ExprDAG_FlatSSA`** (chosen) | **5,557** | **14** | **0 / 4** | **`False`** | **`True`** | **`True`** (`raw: False`, 11 bounds) | **`True`** |

---

## 2. Normative `CFS-IR` v1.0 Type Specification

All classes below inherit from `StrictModel(BaseModel)` with `model_config = ConfigDict(extra="forbid")` unless declared as a `Union` or `Literal` alias.

```python
SemanticsMode = Literal["strengthened_v1", "strict_baseline"]
```

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** `SemanticsMode` has a third value, `"strengthened_v2"`. It runs every check of `"strengthened_v1"` (Boundary-Baseline Closure, background components in the subset checks, the role rules of `"strengthened_v1"`), except non-circular dependence, which it decides by the rule of the canonical text, `semantics/claude_fable_semantics.md`, Part V, the paragraph that opens "**Non-circular dependence.** The answer follows by evaluating the assembled candidate" (line 354), as spec 03 §4.3 states it for this mode. `"strengthened_v1"` and `"strict_baseline"` keep every verdict they give. Every default stays `"strengthened_v1"`. Under that default the kernel still certifies inputs that restate their answer (the hardening review's V1, V2, V5 and V6, and control C10). A `BoundaryBaselineClosureError` names the mode under which it was raised.

### 2.1 Multi-Sorted Port Algebra (`PortSort`, `PortDecl`, `GroundVal`)

To respect `CFS-S11` (stratifying CFS Part II's unrestricted semantic domains from decidable solver fragments), every port declares one sort from the closed 7-sort `PortSort` union:

| Class | Exact Fields & Types | Static Validator / Invariant | Deterministic Z3 Sort Compilation |
|---|---|---|---|
| `BoolSort` | `kind: Literal["bool"]` | Domain size $2 \ge 1$ | `z3.BoolSort()` |
| `EnumSort` | `kind: Literal["enum"]`, `symbols: list[str]` (`min_length=1`) | Unique symbols (`len(set(symbols)) == len(symbols)`), nonempty | `z3.EnumSort(f"Sort_{port_id}", symbols)` |
| `IntRangeSort` | `kind: Literal["int_range"]`, `lo: int`, `hi: int` | `lo <= hi` (nonempty integer interval) | `z3.IntSort()` + `z3.And(v >= lo, v <= hi)` (exact LIA, no bitvector wraparound) |
| `FiniteSetSort` | `kind: Literal["finite_set"]`, `universe_size: int` (`ge=1, le=64`) | `1 <= universe_size <= 64`, domain size $2^N \ge 2$ | `z3.BitVecSort(universe_size)` (`BitVec(N)` bitmask) |
| `IntSort` | `kind: Literal["int"]`, `lower_bound: int \| None`, `upper_bound: int \| None` | When both bounds non-null, `lower_bound <= upper_bound` | `z3.IntSort()` + optional lower/upper bound guards |
| `RealSort` | `kind: Literal["real"]`, `nonnegative: bool`, `strictly_positive: bool` | Satisfies $X_v \neq \varnothing$ ($\mathbb{R}$, $\mathbb{R}_{\ge 0}$, or $\mathbb{R}_{>0}$) | `z3.RealSort()` + `v > 0` if `strictly_positive` else (`v >= 0` if `nonnegative` else `True`) |
| `ScalarPortSort` | `sort: Union[BoolSort, EnumSort, IntRangeSort, FiniteSetSort, IntSort, RealSort]` | Non-recursive wrapper blocking nested `TupleSort` cycles | Scalar sort for element `idx` |
| `TupleSort` | `kind: Literal["tuple"]`, `field_sorts: list[ScalarPortSort]` (`min_length=1`) | Nonempty product of scalar sorts | Flattened scalar Z3 variables `f"{port_id}__f{idx}"` (avoids algebraic-datatype quantifier friction in `QF_LRA`/`QF_NRA`/`qe`) |
| `PortDecl` | `port_id: str` (`min_length=1`), `sort: PortSort` | Unique `port_id` within `OrganizationIR` | Creates `port_vars[port_id]: list[z3.ExprRef]` |

**Ground Values (`GroundVal`)** prevent IEEE-754 floating-point drift and maintain exact rational/bitset typing:
- `GroundBool(kind: Literal["bool"], value: bool)`
- `GroundEnum(kind: Literal["enum"], value: str)` (must belong to target `EnumSort.symbols`)
- `GroundInt(kind: Literal["int"], value: int)` (must satisfy `IntRangeSort` or `IntSort` bounds)
- `GroundReal(kind: Literal["real"], num: int, den: int = Field(ge=1))` (compiles to `z3.RatVal(num, den)`; sign/positivity validated against `RealSort`)
- `GroundBitSet(kind: Literal["finite_set"], elements: list[int])` (each element `0 <= el < universe_size`; compiles to bitmask $\sum_{el} 2^{el}$ in `z3.BitVecVal(mask, universe_size)`)
- `GroundTuple(kind: Literal["tuple"], items: list[Union[GroundBool, GroundEnum, GroundInt, GroundReal, GroundBitSet]])` (arity & field sorts validated against `TupleSort.field_sorts`)
- `GroundVal = Union[GroundBool, GroundEnum, GroundInt, GroundReal, GroundBitSet, GroundTuple]`

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R8; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> The compact loader (`load_compact_spec`, `load_compact_organization`, `coerce_ground_val_for_sort`) refuses the following inputs instead of repairing them. A binary floating-point number is accepted for a real port only if its shortest decimal form has at most 15 significant digits, and it then denotes that decimal exactly; otherwise it is refused, and the value must be given as a string (`"n/d"` or a decimal) or a `Decimal`. A key given with an empty string or null for `question_id`, `cfs_semantics_mode`, `candidate_id`, `transport_id`, `org_id` or `identity_edit`, or `"candidate": null`, is refused; a default applies only when the key is absent. Digits lost before the loader receives a value (for example by a JSON reader that parses numbers as binary floats) cannot be detected here.

**Static + Semantic Nonemptiness Gate:** Every declared port MUST pass both syntactic range validation and a per-port Z3 satisfiability check (`s.check() == z3.sat` on `domain_constraint_for_port(port_id)`) before `OrganizationIR` assembly (`CFS` Part II: *"each with a nonempty value domain $X_v$"*).

---

### 2.2 Non-Recursive `ExprDAG_FlatSSA` (`ExprDAG`) and `FlatExprNode`

`ExprDAG` implements the non-recursive `ExprDAG_FlatSSA` architecture (`nodes: list[FlatExprNode]` with `min_length=1`, `root_idx: int` with `ge=0`).

#### `FlatExprNode` Variants

| Variant | Fields & Constraints | Semantics |
|---|---|---|
| `ExprVar` | `kind: Literal["var"]`, `port_id: str` | Reads port variable(s) `port_id` (or currently bound integer index if `port_id` is bound by an enclosing `ExprFiniteForAll`) |
| `ExprConst` | `kind: Literal["const"]`, `val: GroundVal` | Ground constant (`GroundTuple` disallowed as direct raw scalar unless compared element-wise; `GroundEnum` resolved against companion operand's `EnumSort`) |
| `ExprUnOp` | `kind: Literal["unop"]`, `op: Literal["not", "neg", "bv_not"]`, `arg: int` (`ge=0`) | Unary operator applied to `vals[arg]` |
| `ExprBinOp` | `kind: Literal["binop"]`, `op: Literal[...]` (19 ops below), `left: int` (`ge=0`), `right: int` (`ge=0`) | Binary operator applied to `(vals[left], vals[right])` |
| `ExprIte` | `kind: Literal["ite"]`, `cond: int` (`ge=0`), `then_idx: int` (`ge=0`), `else_idx: int` (`ge=0`) | `z3.If(vals[cond], vals[then_idx], vals[else_idx])` |
| `ExprTupleProj` | `kind: Literal["tuple_proj"]`, `tuple_idx: int` (`ge=0`), `field_index: int` (`ge=0`) | Projects scalar element `field_index` from flattened `TupleSort` expression `vals[tuple_idx]` |
| `ExprFiniteForAll` | `kind: Literal["finite_forall"]`, `bound_var: str`, `lo: int`, `hi: int`, `body_nodes: list[Union[ExprVar, ExprConst, ExprUnOp, ExprBinOp, ExprIte, ExprTupleProj]]`, `body_root: int` (`ge=0`) | Statically unrolls $\bigwedge_{c=\text{lo}}^{\text{hi}} \text{body}[\text{bound\_var} \mapsto c]$ into quantifier-free `z3.And(*conj)`; `1 <= hi - lo + 1 <= 64`. Cannot nest `ExprFiniteForAll` inside `body_nodes` (`has_ref_cycle == False`). |

```python
FlatExprNode = Union[
    ExprVar, ExprConst, ExprUnOp, ExprBinOp, ExprIte, ExprTupleProj, ExprFiniteForAll
]
```

#### Complete Operator, Arity & Static Sort-Checking Table

| Node / `op` | Arity | Operand Sort Rules | Result Sort | Z3 Compilation / Validation Rule |
|---|---|---|---|---|
| `unop: "not"` | 1 | `Bool` | `Bool` | `z3.Not(a)` |
| `unop: "neg"` | 1 | `Int` / `IntRange` or `Real` | Same numeric sort | `-a` |
| `unop: "bv_not"` | 1 | `FiniteSet(N)` | `FiniteSet(N)` | `~a` (bitwise complement mod $2^N$) |
| `binop: "and", "or", "implies", "xor", "iff"` | 2 | `Bool × Bool` | `Bool` | `z3.And`, `z3.Or`, `z3.Implies`, `z3.Xor`, `l == r` |
| `binop: "eq", "neq"` | 2 | Matching sorts `T × T` (or `EnumSort` × `GroundEnum` lit, or `TupleSort × TupleSort`) | `Bool` | `l == r` / `l != r`; for `TupleSort` lists, conjunction/disjunction over fields |
| `binop: "lt", "le", "gt", "ge"` | 2 | `Int × Int` or `Real × Real` (never mixed `Int` + `Real` without explicit cast) | `Bool` | `<`, `<=`, `>`, `>=` |
| `binop: "add", "sub", "mul"` | 2 | `Int × Int` -> `Int`, or `Real × Real` -> `Real` | Numeric sort | `+`, `-`, `*` (non-linear `mul` rejected outside `QF_NRA`!) |
| `binop: "mod"` | 2 | `Int × Int` (forbidden on `Real` or inside `QF_LRA`/`QF_NRA`) | `Int` | `l % r` (non-zero constant divisor in `QF_LIA`) |
| `binop: "bv_and", "bv_or", "bv_diff"` | 2 | `FiniteSet(N) × FiniteSet(N)` (matching `N`) | `FiniteSet(N)` | `l & r`, `l \| r`, `l & (~r)` |
| `binop: "in_set"` | 2 | `Int × FiniteSet(N)` (`left` integer element, `right` bitvector of width `N`) | `Bool` | If constant `c`, `Extract(c, c, r) == 1`; else `Or(And(l == c, Extract(c, c, r) == 1) for c in range(N))` |
| `ite` | 3 | `Bool × T × T` (identical branch sorts `T`) | `T` | `z3.If(cond, then_expr, else_expr)` |
| `tuple_proj` | 1 + idx | `TupleSort(f_0..f_{k-1})` with `0 <= field_index < k` | `field_sorts[field_index]` | `tup[field_index]` |
| `finite_forall` | 1 body | `lo <= hi`, `hi - lo + 1 <= 64`, `body` sort is `Bool` | `Bool` | Compile-time unrolled `z3.And` over `c in range(lo, hi + 1)` |

#### Mandatory Static DAG Validators

1. **Topological Acyclicity (`_acyclic_topological`):**
   - `0 <= root_idx < len(nodes)`.
   - For every node at index `i` in `nodes`: every child index reference (`arg`, `left`, `right`, `cond`, `then_idx`, `else_idx`, `tuple_idx`) MUST satisfy `< i`.
   - For `ExprFiniteForAll`: `lo <= hi`, `1 <= hi - lo + 1 <= 64`, `0 <= body_root < len(body_nodes)`, and for every body node at index `bi`, every child index reference MUST satisfy `< bi`.
2. **Footprint Containment (`FootprintViolationError`):**
   - When compiling a component relation `L_j(a, b)` for component `j` with footprint $V_j$: every `ExprVar(port_id)` whose `port_id` is **not** bound by an enclosing `ExprFiniteForAll.bound_var` MUST satisfy `port_id in V_j`. Otherwise raise `FootprintViolationError`.
   - Bound variable names in `ExprFiniteForAll` MUST NOT collide with any declared port ID in `OrganizationIR.ports` (prevents accidental variable capture).
   - When compiling `QueryAST` predicates (`QId.feature_expr`, `QObs.*`, `QPurposeAR.goal_pred`) or `PortMapEntry.expr_map`, free `ExprVar(port_id)` references are checked against the declared query/source footprint (plus exposure completeness `∂λ(k)` for `PortMapEntry`).

---

### 2.3 `RelationSpec` and Algebraic Reparameterization (`CFS-S11`)

```python
RelationSpec = Union[ExtRel, SymFiniteRel, SMTRel, FullRel]
```

| Constructor | Fields | Static Validator & Fragment Rules | Semantic Meaning |
|---|---|---|---|
| `ExtRel` | `kind: Literal["ext_rel"]`, `rows: list[list[GroundVal]]` | Every `row` satisfies `len(row) == len(V_j)` and matches `(X_v)_{v in V_j}`. Empty `rows=[]` compiles to `z3.BoolVal(False)`. | Explicit tuple disjunction $\bigvee_{r \in \text{rows}} \bigwedge_{i} v_i = r_i$. |
| `SymFiniteRel` | `kind: Literal["sym_finite_rel"]`, `expr: ExprDAG` | Root sort of `expr` MUST be `Bool`; every referenced port sort MUST be finite (`BoolSort`, `EnumSort`, `IntRangeSort`, `FiniteSetSort`, or `TupleSort` over finite scalars). | Combinatorial quantifier-free finite AST (with compile-time unrolled `ExprFiniteForAll` over `[lo, hi] <= 64`). |
| `SMTRel` | `kind: Literal["smt_rel"]`, `fragment: Literal["QF_LIA", "QF_LRA", "QF_NRA", "QF_BV"]`, `expr: ExprDAG` | Root sort MUST be `Bool`. **Fragment discipline:** `QF_LIA` permits linear `Int`/`IntRange`/`Bool`/`Enum` (rejects `Real` and non-linear variable-times-variable `mul`); `QF_LRA` permits linear `Real`/`Bool`/`Enum` (rejects `mod` and non-linear `mul`); `QF_NRA` permits polynomial `Real` arithmetic (rejects `mod`); `QF_BV` permits bitvector / `FiniteSetSort` operations. | Decidable quantifier-free SMT constraint over the tagged fragment. |
| `FullRel` | `kind: Literal["full_rel"]` | Always valid on `V_j` (compiles to `z3.BoolVal(True)` conjoined with port domain constraints). | Total relation $\prod_{v \in V_j} X_v$: component deletion in `Repl(a)` and unconstrained exogenous inputs. |

**Declared Order-Isomorphic Algebraic Reparameterization Requirement (`CFS-S11`):**
Because `FlatExprNode` deliberately contains **zero transcendental opcodes** (`cot`, `sin`, `cos`, `tan`, `exp`, `log` lie outside decidable `QF_NRA`), any relation whose mathematical statement involves transcendentals over an interval (such as Part VII's shadow law $s = h\cot\theta$ on $h > 0,\ 0 < \theta < \pi/2$) MUST be accompanied by an explicit `AlgebraicReparamDecl` passed in `DefineOrganizationInput` / `DeclareIndicesInput` (or be explicitly tagged for `(FS)`/`(T2)` bounded approximation):

```python
class AlgebraicReparamDecl(StrictModel):
    orig_expr_desc: str = Field(min_length=1)       # e.g. "s = h * cot(theta), 0 < theta < pi/2"
    auxiliary_port_id: str = Field(min_length=1)    # e.g. "c" with RealSort(strictly_positive=True)
    monotonic_domain_guard: str = Field(min_length=1) # e.g. "0 < theta < pi/2 <-> c in (0, +inf) strict order-reversing"
    isomorphism_rationale: str = Field(min_length=1)
```

Unreparameterized transcendental syntax in an `SMTRel` or `SymFiniteRel` is rejected statically rather than silently approximated.

---

### 2.4 `OrganizationIR` and `EditAlgebra` (`CFS-S04`)

Following Audit 01 `M4`, an organization $D = (V, (X_v)_{v\in V}, J, B, A, L)$ fixes ports `V`, components `J`, and footprints `(V_j)_{j \in J}` across **every** admitted edit $a \in A$. Admitted edits never mutate wiring topology; they replace component relations $L_j(a, b)$ for $j \in \operatorname{Repl}(a)$ (with DPO/structural mutations belonging strictly to organization edits $\upsilon \in \mathcal V$ in Part VI `Boundary`/`Pres(F)`).

#### Exact Model Definitions

| Class | Exact Fields & Types | Constraints / Invariants |
|---|---|---|
| `CompDecl` | `comp_id: str` (`min_length=1`), `footprint: list[str]` (`min_length=1`) | Unique ports inside `footprint`; every port MUST exist in `OrganizationIR.ports`. |
| `EditIdentityTag` | `kind: Literal["identity"]` | Valid ONLY for `identity_edit`; `repl` MUST be `[]`. |
| `EditPortSetTag` | `kind: Literal["port_set"]`, `port_id: str`, `assigned_comp_id: str`, `target_values: list[GroundVal]` (`min_length=1`) | `repl == [assigned_comp_id]`; `port_id in footprint(assigned_comp_id)`; all `target_values` match `port_id`'s sort; triggers Z3 cylinder check (`CFS-S04`). |
| `EditReportingTag` | `kind: Literal["reporting_edit"]`, `reported_port_id: str`, `source_port_id: str`, `reporting_comp_id: str` | `reported_port_id != source_port_id`; `reported_port_id in footprint(reporting_comp_id)`; alters reporting relation without setting `source_port_id`. |
| `EditCompDeleteTag` | `kind: Literal["comp_delete"]`, `deleted_comp_ids: list[str]` (`min_length=1`) | `set(deleted_comp_ids) == set(repl)`; effective relation compiles to `FullRel` unless explicitly overridden. |
| `EditRelationReplaceTag` | `kind: Literal["rel_replace"]` | Arbitrary relation replacement over `repl` (`len(repl) >= 1` required unless explicit no-op test in `strict_baseline`). |
| `EditCompositeTag` | `kind: Literal["composite"]`, `sub_tags: list[Union[EditPortSetTag, EditReportingTag, EditCompDeleteTag, EditRelationReplaceTag]]` | Non-recursive list of atomic sub-tags (no nested `EditCompositeTag`); `repl` MUST equal the union of sub-tag components. |
| `EditDecl` | `edit_id: str` (`min_length=1`), `repl: list[str]`, `edit_tag: EditKindTag` | Every `c in repl` exists in `components`. |
| `ComposeEntry` | `second_edit: str`, `first_edit: str`, `result_edit: str` | Represents $a_2 \circ a_1 = a_{\text{res}}$ (`second_edit` applied after `first_edit`). Unique `(second_edit, first_edit)` keys. |
| `RelationEntry` | `comp_id: str`, `edit_id: str`, `boundary_id: str`, `spec: RelationSpec` | Unique `(comp_id, edit_id, boundary_id)` keys. `1` (`identity_edit`) MUST supply baseline relations for every `(j, 1, b)`! |
| `OrganizationIR` | `org_id: str`, `ports: list[PortDecl]` (`min_length=1`), `components: list[CompDecl]` (`min_length=1`), `boundaries: list[str]` (`min_length=1`), `identity_edit: str`, `edits: list[EditDecl]` (`min_length=1`), `compose_table: list[ComposeEntry]`, `relations: list[RelationEntry]` | Unique `port_id`, `comp_id`, `edit_id`, `boundary_id`; `identity_edit in edit_ids`. |

```python
EditKindTag = Union[
    EditIdentityTag,
    EditPortSetTag,
    EditReportingTag,
    EditCompDeleteTag,
    EditRelationReplaceTag,
    EditCompositeTag,
]
```

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** `CompDecl` has a third field, `assigns: list[PortId]`, the ports the component assigns. The canonical text, Part II, "Organizations" (line 111, the paragraph that opens "\(V\) is a set of ports"): "Each port is **assigned** by at most one component, which has it in its footprint; ... which component assigns which port is part of the organization's data." Validators, in every mode: the list has no repeats; every port in it is in the component's footprint; no port is in the `assigns` of two components of one `OrganizationIR` (each failure refuses the input with a `ValueError` whose message names the component and the port: a `CFSIRError`, which pydantic reports as a `ValidationError` when the model's validator raises it). When the key is absent it is `[]`. No assigner is ever derived: not for knobs, not from roles, not from footprints. The compact organization takes `"assigns": {port: component}`; a component written as a mapping may carry `"assigns": [port, ...]`. Every copy of an organization that the kernel makes keeps each component's `assigns`, restricted to the ports of its (possibly trimmed) footprint. Only mode `"strengthened_v2"` reads the field (spec 03 §4.3).

#### Static, Algebraic, and Z3 Organization Validators

1. **Baseline Inheritance & Deletion Resolution (`get_effective_rel_spec(j, a, b)`):**
   - If `j not in edits[a].repl`: inherit `relations[(j, identity_edit, b)]` (Part II: $L_j(a, b) = L_j(1, b)$).
   - Else if `(j, a, b)` is supplied in `relations`: compile that `RelationSpec`.
   - Else (`j in edits[a].repl` without explicit entry, e.g. `EditCompDeleteTag`): compile `FullRel` ($\prod_{v \in V_j} X_v$).
2. **Kleene Partial Associativity & Identity Laws:**
   - `edits[identity_edit].repl == []` and `isinstance(edits[identity_edit].edit_tag, EditIdentityTag)`.
   - Implicit identity laws $1 \circ a = a$ and $a \circ 1 = a$; any explicit entry in `compose_table` involving `identity_edit` MUST agree with this law.
   - **Kleene Partial Associativity:** For every $(a_3, a_2, a_1) \in A^3$, whenever `c32 = comp(a3, a2)` and `c21 = comp(a2, a1)` are defined, `comp(c32, a1)` is defined if and only if `comp(a3, c21)` is defined, and when defined they MUST be equal (`AssociativityError`).
3. **`EditPortSetTag` Z3 Cylinder Check (`CFS-S04`):**
   - CFS Part II forbids port-setting edits from conjoining equations onto incompatible constraints. For every `EditPortSetTag(port_id=v, assigned_comp_id=j, target_values=S_v)` and every $b \in B$:
     - Verify `repl == [j]` and `v in footprint(j)`.
     - Verify in Z3 that $L_j(a, b)$ is a **pure cylinder set over $v$**:
       $$\operatorname{dom}_{V_j}(z) \implies \Bigl(L_j(a, b)(z) \iff \bigvee_{t_v \in S_v} z_v = t_v\Bigr)$$
       returns `z3.unsat` for negation (`PortSetCylinderError`).
     - This also uniquely defines `assigns(j, v)` whenever a single-component `EditPortSetTag` replaces `{j}` (`CFS-S04` / `CS4`).
4. **`EditReportingTag` Invariance Check:**
   - For any `EditReportingTag(reported_port_id=v, source_port_id=u, reporting_comp_id=j_r)`, verify `j_r in repl` and verify at baseline boundary $b_0$ that replacing $j_r$ leaves $\operatorname{proj}_u \operatorname{Sol}_D(a_r, b_0) = \operatorname{proj}_u \operatorname{Sol}_D(1, b_0)$ while altering $\operatorname{proj}_v \operatorname{Sol}_D$ (enforcing CFS Part II observation semantics).
5. **Boundary-Baseline Closure Check (`CFS-S04`):**
   - On every interventional or account contract $C \subseteq A \times B$, enforce **Boundary-Baseline Closure**:
     $$(a, b) \in C \implies (1, b) \in C.$$
   - In `cfs_semantics_mode = "strengthened_v1"`, missing `(1, b)` for any `(a, b) in C` fails `pose_question` / `derive_roles` validation with a structured repair message. In `"strict_baseline"`, non-contract reads of `Sol_D(1, b)` emit warning `NON_CONTRACT_BASELINE_READ`.

*(Note on `derive_roles`: `derive_roles` implements exact Z3 CEGAR projection comparison `projections_equal` with `ForAll` fallback $> 64$ points, single-port $a_u$ in Clause 1, and interventional edit conditioning $a_u \circ a_m$ vs. $a_m$ in `strengthened_v1` [eliminating XOR and Collider Trap false positives], with full algorithmic details specified in `03_verification_kernel_and_witness_spec.md`.)*

---

### 2.5 `QuestionIR`, Closed 5-Variant `QueryAST`, `infer_respect`, `(A)` Pullback Factorization (`CFS-S05`) & `QRange_C(t)`

A CFS Part III question $p = (D, C, b_0, \mathcal Q, O_p, \rho_p)$ is represented by `QuestionIR` wrapping the closed 5-variant `QueryAST`:

```python
QueryAST = Union[QProd, QId, QObs, QRule, QPurposeAR]
```

| Class | Exact Fields & Types | Codomain $Y_p$ & Evaluation Rule |
|---|---|---|
| `QProd` | `kind: Literal["production"]`, `target_ports: list[str]` (`min_length=1`), `partition_map: list[tuple[list[GroundVal], str]] \| None` | Computes $\operatorname{proj}_{W} \operatorname{Sol}_D(a, b)$ (or quotient partition labels over $W = \text{target\_ports}$). |
| `QId` | `kind: Literal["identification"]`, `obs_ports: list[str]` (`min_length=1`), `feature_expr: ExprDAG`, `obs_value: list[GroundVal] \| None`, `mode: Literal["fibre", "feature_set", "identified_bool"]` | Computes observation fibre $Z_y(a,b) = g^{-1}(y)$ (`fibre`), feature image $f[Z_y(a,b)]$ (`feature_set`), or `(I1)` truth value $Z_y \neq \varnothing \land |f[Z_y]| = 1$ (`identified_bool`). Under `CFS-S09`, `(I2)` restricts $\bar f: g[Z] \to Y'$ to attainable readings. |
| `QObs` | `kind: Literal["obstruction"]`, `start_pred: ExprDAG`, `goal_pred: ExprDAG`, `step_comp: str`, `invariant_expr: ExprDAG \| None` | Returns reachability truth value (`Bool`), certified `False` under `(O1)` when `invariant_expr` is step-invariant across `step_comp` and separates `start_pred` from `goal_pred`. |
| `QRule` | `kind: Literal["rule_status"]`, `rule_comp: str`, `state_ports: list[str]` (`min_length=1`), `status_ports: list[str]` (`min_length=1`), `query_state: list[GroundVal] \| None` | Evaluates the status fibre $\{\sigma \in \Sigma : (z, \sigma) \in \mathrm{Rule}(a, b)\}$ of `rule_comp` at $(a, b)$. |
| `QPurposeAR` | `kind: Literal["purpose_achievement"]`, `effect_ports: list[str]` (`min_length=1`), `action_port: str`, `context_port: str`, `action_val: GroundVal`, `context_val: GroundVal`, `goal_pred: ExprDAG` | Evaluates `(AR)`: $\mathcal R[a, b; \text{act}, k] \neq \varnothing \land \mathcal R[a, b; \text{act}, k] \subseteq G[k]$ strictly independently of $\mathcal N$. |

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R8; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `QProd.partition_map` is a function: two keys that denote the same values (for reals, the same rational after normalization, so `1/2` and `2/4` are one key) may not carry different labels, whether the question is built by the loader or directly.

#### `QuestionIR` Stored Record

```python
class QuestionIR(StrictModel):
    question_id: str = Field(min_length=1)
    org_handle: str = Field(min_length=1)
    baseline_boundary: str = Field(min_length=1)
    contract_pairs: list[tuple[str, str]] = Field(min_length=1)
    scope_exclusions: list[ScopeExclusion]
    query: QueryAST
    obligations_O: list[str]
    contract_provenance: Literal["declared", "selected", "constructed", "induced"]
    inferred_respect: Literal[
        "production", "identification", "obstruction", "rule_status", "purpose_achievement", "misposed"
    ]
    cfs_semantics_mode: SemanticsMode
```

#### `infer_respect(Q, D_compiled, C)` Classification Rules

Matching CFS Part III (*"What a question asks... is fixed by the type of $\mathcal Q$ and the shape of $C$, not by a label"*):
1. `QProd`: Returns `"production"` iff `C` contains either (a) a mechanism/relation replacement (`EditRelationReplaceTag` / `EditCompDeleteTag`), or (b) an intervention (`EditPortSetTag` / `EditCompositeTag`) setting at least one port outside `target_ports` that **actually varies** $\operatorname{proj}_{\text{target\_ports}} \operatorname{Sol}_D(a, b)$ relative to $(1, b)$ in Z3. Otherwise returns `"misposed"` (catching e.g. Part V's reversed shadow calculation `QProd(["h"])` on `C_id = {1, set_s_10}`).
2. `QId`: Returns `"identification"` iff `C` contains at least one `EditReportingTag`, `EditRelationReplaceTag`/`EditCompDeleteTag`, or `EditPortSetTag`/`EditCompositeTag` calibration/observation edit; otherwise `"misposed"`.
3. `QObs`: Returns `"obstruction"`.
4. `QRule`: Returns `"rule_status"`.
5. `QPurposeAR`: Returns `"purpose_achievement"`.

#### Exact Pullback Factorization Criterion for `(A)` and `QRange_C(t)` (`CFS-S05`)

Let $\psi_{\mathcal Q}: X_D \to Y_{\text{obs}}$ be the state observable or quotient partition evaluated by $\mathcal Q$. Under `strengthened_v1`, reading $\mathcal Q$ on $E|\Gamma$ through $\pi: X_D \to X_E$ is well-defined and satisfies `(A)` if and only if:
1. **Pullback Factorization ($\ker\pi \subseteq \ker\psi_{\mathcal Q}$):**
   $$\forall z, z' \in X_D,\quad \pi(z) = \pi(z') \implies \psi_{\mathcal Q}(z) = \psi_{\mathcal Q}(z')$$
   (checked in Z3 over `(z, z')`; for unquotiented `QProd` raw-port projections without `partition_map`, this requires port-wise injectivity of $\pi$ on the queried ports). Whenever $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ holds, there exists a **unique induced observable** $\psi_{\mathcal Q_E}$ on $\pi[X_D] \subseteq X_E$ satisfying $\psi_{\mathcal Q} = \psi_{\mathcal Q_E} \circ \pi$. If factorization fails, `check_account` halts `(A)` immediately with `QueryPushforwardCounterexample(defect_kind="factorization_collapse", z1_witness=..., z2_witness=..., pi_val=..., psi_z1=..., psi_z2=...)`.
2. **Contract-Wide Answer Equality:** For every $(a, b) \in C$, evaluating the induced query $\mathcal Q_E$ (via $\psi_{\mathcal Q_E}$) on $\operatorname{Sol}_{E|\Gamma}(\tau(a), \sigma(b))$ equals $\operatorname{Ans}_p(a, b)$.
3. **`QRange_C(t)` Computation:** Given $(D, C, t)$, `QRange_C(t)` is evaluated over a finite lattice of candidate queries (e.g., all Bell-number $B_n$ quotient partitions of finite queried port domains, verified on Part V's 3-component lattice where $|QRange_{C_{\text{base}}}(t_{\text{fine}})| = 5$ vs $|QRange_{C_{\text{base}}}(t_{\text{coarse}})| = 2$).

---

### 2.6 `TransportIR` and `CandidateAccountIR` (`CFS-S03`, `CFS-S04`, `Audit 01 C1/M11`)

#### `TransportIR`

| Class | Exact Fields & Types | Invariant / Validator |
|---|---|---|
| `EditMapEntry` | `src_edit: str`, `dst_edit: str` | Unique `src_edit`; `src_edit in D.edits`, `dst_edit in E.edits`. |
| `BoundaryMapEntry` | `src_boundary: str`, `dst_boundary: str` | Unique `src_boundary`; `src_boundary in D.boundaries`, `dst_boundary in E.boundaries`. |
| `AnchorMapEntry` | `model_comp: str`, `target_comps: list[str]` | Unique `model_comp in Gamma`; in `strengthened_v1` (`CFS-S03`), `len(target_comps) >= 1` ($\lambda(k) \neq \varnothing$). |
| `PortMapEntry` | `target_port: str`, `source_ports: list[str]`, `value_map: list[tuple[list[GroundVal], GroundVal]] \| None`, `expr_map: ExprDAG \| None` | Unique `target_port in E.ports`; at least one of `value_map` or `expr_map` MUST be non-null (if both supplied, Z3 checks agreement on finite domains); free variables in `expr_map` MUST match `source_ports` (`zero eval()`). |
| `TransportIR` | `transport_id: str`, `src_org_id: str`, `dst_org_id: str`, `tau: list[EditMapEntry]`, `sigma: list[BoundaryMapEntry]`, `lam: list[AnchorMapEntry]`, `pi: list[PortMapEntry]` | Unique keys in each map list; `tau(1_D) == 1_E`; for all `(a, b) in C_D`, `a in tau`, `b in sigma`, and `(tau[a], sigma[b]) in C_E` when target contract specified (`CFS-S03`). |

**Mandatory `∂λ(k)` Exposure Completeness Check (`Audit 01 M11`):**
For every active component $k \in \Gamma$:
1. Compute the anchor subnetwork $\lambda(k) \subseteq J_D$ ($\lambda(k) \neq \varnothing$ under `CFS-S03`).
2. Compute the anchor's exposed ports $\partial\lambda(k) \subseteq V_{\lambda(k)}$, which MUST contain **every port** $v \in V_{\lambda(k)}$ shared with $J_D \setminus \lambda(k)$ (*"so no tie to the rest of $D$ bypasses them"*, Part IV).
3. For every port $w \in V_k$, verify that $\pi_w$ exists in `pi` and every source port $s \in \text{src}(w)$ read by `pi_w` (via `source_ports` and `expr_map`) satisfies $s \in \partial\lambda(k) \subseteq V_{\lambda(k)}$. Any violation returns `ExposureDefect`.

#### `CandidateAccountIR`

```python
class CandidateAccountIR(StrictModel):
    candidate_id: str = Field(min_length=1)
    question_handle: str = Field(min_length=1)
    model_org: OrganizationIR
    transport: TransportIR
    active_gamma: list[str] = Field(min_length=1)
    subnetwork_background: list[str]
    assembly_background: list[str]
    boundary_ans_ports_e: list[str]
    author_boundary_tag: Literal["inside_beta", "outside_beta"]
    cfs_semantics_mode: SemanticsMode
```

**Static Validators on `CandidateAccountIR`:**
- `active_gamma` elements unique and subset of `model_org.components`.
- `subnetwork_background` (`E|U`-internal background fixed inside `Sol_{E|U}` for every nonempty $U \subseteq \Gamma$ touching its footprint, e.g. $L_{\text{bg}}(w_1, w_2)$ in `bg_cex`) and `assembly_background` (`E|Γ \ Γ` unanchored context/input components fixed in assembled `E|Γ` for `(F2)`, `(A)`, and `NC-bg`, as in `S1_2comp_bg`, Part VI redundant/interference routes, and `t12_deriv11_and_bg`) MUST each be subsets of `model_org.components`, mutually disjoint (`set(subnetwork_background).isdisjoint(assembly_background)`), and disjoint from `active_gamma`.
- `boundary_ans_ports_e`: subset of `model_org.ports` (may be empty `[]`) designating unanalysed boundary-copied slots checked by `NC-2a` in `03_verification_kernel_and_witness_spec.md`.
- **Subnetwork Background-Coupling Flag (`CFS-S03`):** Computes whether any component in `subnetwork_background` shares a port with $V_\Gamma$ (`has_subnetwork_background_coupling`). When `True` under `strengthened_v1`, `check_account` Stage 1 enforces `Sol_{E|U}` with `subnetwork_background` and mandates quantifier-free folded forward `(F1)` checks over all $U \subseteq \Gamma$ rather than trusting singleton forward checks; `assembly_background` is included in `Sol_{E|Γ}` for `(F2)`/`(A)`/`NC-bg` while `(F1)` evaluates $\operatorname{Sol}^{\text{pure}}_{E|U}$ and `compose_transports` enforces Derivation 11 background compatibility $\operatorname{Sol}_{(E|\Gamma)|\lambda'(U)} = \operatorname{Sol}_{E|\lambda'(U)}$. `check_support` verifies $W$-independence of both background lists before enabling subset `(F1)` memoization.
- **Ownership Gate (`Audit 01 C1`):** `author_boundary_tag == "outside_beta"` flags the candidate as an outside contribution (cannot satisfy owned `Build` / `(G)` / `(EK)` in `record_construction_witness`).

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R9; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> `make_candidate_account` refuses an `active_gamma` that is given and empty. When it is given and the candidate the builder returns has a different `active_gamma` (duplicates removed), the compact loader records the change in `CompactVerificationSpec.builder_notices`.


> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R6; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** The canonical text, Part V (line 362, the paragraph that opens "Every conjunct is a condition on how supplied relations behave"): "Whether a component merely restates the target's answer is a criticizable judgment ... The judgment is a declared input of an account claim (Part XIV): where it has not been stated, the account is unsettled wherever its verdict depends on it, and a positive verdict on an account states it." `CandidateAccountIR` has the field `restatement_judgment: list[RestatementJudgment]`, of length 0 or 1; `[]` means not stated, and is the value when the key is absent. `RestatementJudgment` has `judgment` (`"no_component_restates"` or `"component_restates"`), `stated_by` and `statement` (non-empty strings: who states it, and the statement in words), and `restating_components` (component ids of `model_org`; empty exactly when `judgment` is `"no_component_restates"`). The kernel stores and reports the judgment; it does not assess it. Only mode `"strengthened_v2"` reads it (spec 03 §4.3). A false judgment therefore yields a certified verdict that carries the false statement.

---

### 2.7 External Primitives ($\Theta$, $\mathcal N$), Indices, Provenance, Criticisms, Receipts, Standards & Verdicts

#### 2.7.1 `ThetaInterface` and `NormativeInterface`

| Class | Exact Fields & Types | Validator / Semantic Guard |
|---|---|---|
| `CausalEdge` | `before_event: str`, `after_event: str` | Both endpoints MUST belong to `HistoryRecord.events`. |
| `ActiveRouteRecord` | `route_id: str`, `event_ids: list[str]`, `input_port: str`, `operative_result_event: str`, `nonconstant_under_contrasts: bool` | `operative_result_event` MUST occur after route inputs in `precedes` and `nonconstant_under_contrasts` records Part IX active-route dependence. |
| `HistoryRecord` | `history_id: str`, `events: list[str]`, `precedes: list[CausalEdge]`, `active_routes: list[ActiveRouteRecord]` | `@model_validator` DFS enforces strict DAG acyclicity (`≺_h`) over `events`. |
| `OccurrenceThetaRecord` | `occ_id: str`, `production_org_id: str`, `current_org_id: str`, `grain_l: str`, `boundary_beta: str`, `continuity_omega: str`, `provenance_source: Literal["theta_given", "stipulated"]` | `(R)` evaluates fidelity on `production_org_id`; `Malfunction` vs `DesignedError` compares `production_org_id` vs `current_org_id` (`Audit 01 m14`). |
| `SelectionThetaRecord` | `transport_id: str`, `population_id: str`, `population_members: list[str]`, `variation_op_desc: str`, `history_pairs: list[tuple[str, str]]`, `retention_cond_desc: str`, `history_represents_t_H_rho: bool`, `retention_depended_on_tracking: bool`, `feedback_reactive: bool`, `time_index: int \| None` | When `feedback_reactive == True`, `time_index` MUST be non-null (`CFS-S09` / `Audit 01 m15`). If `history_represents_t_H_rho == True`, `Selected` does NOT apply and provenance falls through to `Constructed`. |
| `ConstructionWitness` | `episode_id: str`, `transport_id: str`, `carrier_occ_id: str`, `owner_system_id: str`, `delimiter_event_e: str`, `controlled_processes: list[str]`, `incoming_carriers: list[str]`, `bindings_constructed: list[str]`, `resulting_representation: str`, `target_available_to_critic: bool`, `non_transfer_witness: str`, `inside_boundary_beta: bool`, `nontrivial_binding_beyond_slot_fill: bool`, `provenance_source: Literal["theta_given", "stipulated"]` | `target_available_to_critic == True`, `inside_boundary_beta == True`, and `nontrivial_binding_beyond_slot_fill == True` required for `Constructed` (`Audit 01 C1`). |
| `InductionThetaRecord` | `transport_id: str`, `builder_id: str`, `builder_provenance: Literal["selected", "constructed"]`, `carrier_history_events: list[str]`, `provenance_source: Literal["theta_given", "stipulated"]` | Inherits `builder_provenance` (`Selected-Induced` / `Constructed-Induced`) and appends `carrier_history_events` to normal conditions. |
| `DeploymentRecord` | `system_id: str`, `content_id: str`, `state_xi: str`, `use_task_U: str`, `retained_under_CT1: bool`, `exec_nonempty_on_all_legitimate_inputs: bool`, `domain_nonempty: bool`, `provenance_source: Literal["theta_given", "stipulated"]` | `RepSet_{<e}` includes `content_id` iff `state_xi ≺_h e` AND `retained_under_CT1 == True` AND `exec_nonempty_on_all_legitimate_inputs == True` AND (under `CFS-S09` `strengthened_v1`) `domain_nonempty == True` ($\operatorname{dom} T \neq \varnothing$). |
| `ThetaInterface` | `occurrences: list[OccurrenceThetaRecord]`, `histories: list[HistoryRecord]`, `selection_episodes: list[SelectionThetaRecord]`, `construction_witnesses: list[ConstructionWitness]`, `induction_episodes: list[InductionThetaRecord]`, `deployments: list[DeploymentRecord]` | Sole external source for physical/historical facts (`Audit 01 M1`). |
| `NormativeTuple` | `action: str`, `context: str`, `reason: str`, `value: str` | Encodes $\mathcal N \subseteq \mathrm{Act} \times K \times \mathrm{Rsn} \times \mathcal V_A$ (`(N)`). |
| `NormativeInterface` | `relation_id: str`, `tuples: list[NormativeTuple]`, `provenance_source: Literal["normative_given", "stipulated"]` | Sole external source for worth/normative claims (`Audit 01 M1`). |

#### 2.7.2 `DeclaredIndices` and `ScopeAndNormalLedger` (Post-Failure Narrowing Guard)

```python
class ScopeExclusion(StrictModel):
    edit_id: str
    reason_kind: Literal["physical_scope", "formal_scope", "normal_condition", "omission_role_limit"]
    rationale: str = Field(min_length=1)

class DeclaredIndices(StrictModel):
    grain_l: str = Field(min_length=1)
    boundary_beta: str = Field(min_length=1)
    continuity_omega: str = Field(min_length=1)
    contract_id: str = Field(min_length=1)
    standard_or_metric: str | None

class ScopeLedgerEntry(StrictModel):
    entry_id: str = Field(min_length=1)
    timestamp_event: str = Field(min_length=1)
    indices: DeclaredIndices
    contract_pairs: list[tuple[str, str]]
    scope_exclusions: list[ScopeExclusion]
    normal_conditions_desc: str
    failure_events_preceding: list[str]
```

**Post-Failure Narrowing Guard (`Audit 01 M9`, Part III, Derivation 7):**
Given `prior: ScopeLedgerEntry` and `new: ScopeLedgerEntry` on the ledger:
- If `set(new.contract_pairs) < set(prior.contract_pairs)` **and** `bool(new.failure_events_preceding)` is `True`:
  - If `new.indices.contract_id == prior.indices.contract_id`, REJECT with error code `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` (prohibits silent retroactive narrowing of `(EK)` or `Account` at `e_c`).
  - If `new.indices.contract_id != prior.indices.contract_id`, classify as **`NEW_INDEX_CLAIM`** logged as a legitimate **new claim at a distinct new index** (`prior` remains unchanged at its historical index).
- If `set(new.contract_pairs) < set(prior.contract_pairs)` with `not new.failure_events_preceding`, classify as `NEW_INDEX_CLAIM` (requires distinct `contract_id`).
- Otherwise `CONSISTENT`.

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R7; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> This describes the code of commits `d5ce748` and `d775163` and extends it; ledger item A13 (whether a change of the stated index needs a new index) remains the owner's to decide, and this block is to be rewritten to the owner's answer. Where it differs from the bullets above, they record the earlier text and this block the code. (1) Any `contract_pairs` dropped from `prior` under the same `contract_id` is classified `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING`, with or without failure events (the code's present rule). (2) When `new.failure_events_preceding` is non-empty and the stated scope differs, that is, the sorted triples `(edit_id, reason_kind, rationale)` of `scope_exclusions` differ, under the same `contract_id`, the result is also `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING`. (3) Whenever a ledger is supplied to `eval_nonvacuous` or `check_account`, the question's own pairs and exclusions, under the active `contract_id` and with the failure events the ledger records under that id, are classified against every ledger entry as if appended; `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` refutes `NonVacuous` with `defect_kind="post_failure_narrowing"`, whether or not a new entry is supplied.

#### 2.7.3 Ordered Provenance (`Sel → Con → Ind → Dec → Acc`), Relay-vs-Reconstruction, and Obligation Outcomes

`evaluate_provenance(transport_id, theta, declared_transport_ids)` applies Part IV's strict clause ordering (never collapsing `Selected` into `Constructed`):
1. **`Selected`:** Matches `SelectionThetaRecord` with `not history_represents_t_H_rho`. A generate-and-filter / hill-climber loop whose history does not independently hold `t, H, ρ` as a represented target available to a critic MUST classify as `Selected` (`Audit 01 C1`). `Dir(t, c, D)` holds iff `retention_depended_on_tracking == True`; `feedback_reactive => time_index is not None`.
2. **`Constructed`:** Matches `ConstructionWitness` with `target_available_to_critic == True`, `inside_boundary_beta == True`, and `nontrivial_binding_beyond_slot_fill == True`. Sets `Dir(t, c, D) = True` when `D` was the episode's represented target.
3. **`Induced`:** Matches `InductionThetaRecord` -> `"Selected-Induced"` or `"Constructed-Induced"` (inheriting builder provenance and extending normal conditions with `carrier_history_events`).
4. **`Declared`:** Explicitly entered in `declared_transport_ids` (authorized for modelling convenience only; blocks `(G)`, `(EK)`, and `(R)`).
5. **`Accidental`:** Explicit physical duplicate without any producing history (represents nothing).
6. **`unsettled`:** Returned whenever `ThetaInterface` is `None` or lacks history evidence for an occurrence/transport whose history cannot be recovered (Part IV: *"Where the history cannot be recovered, whether $o$ represents is unknown"*).

**Relay-vs-Reconstruction (`check_relay_vs_reconstruction`, Part X):**
Given source organization `co_src`, acquired organization `co_acq`, `encoded_pairs`, and `unencoded_pairs`:
- If `co_acq` disagrees with `co_src` on `encoded_pairs`: `"divergent"`.
- If `co_acq` stays frozen to its `encoded_pairs` baseline while `co_src` changes across `unencoded_pairs`: `"relay"` (does NOT satisfy `Build`).
- If `co_acq` agrees with `co_src`'s constraint changes across `unencoded_pairs` (non-trivially): `"reconstruction"` (eligible for `Build` given owned witness).

**Repair Obligation Outcome Record (`(P)` / `(EK)` Input):**

```python
class ObligationOutcomeEntry(StrictModel):
    obligation_id: str = Field(min_length=1)
    before_satisfied: bool   # o(xi) before repair
    after_satisfied: bool    # o(xi') after repair
    is_epistemic: bool       # True iff o in O_ep for (EK)
```

#### 2.7.4 `CriticismIR` `(K1)`, `ReasonUseRecord`, and `(K2)`/`(K3)` Open-World Receipt Schemas

```python
class CriticismIR(StrictModel):
    criticism_id: str = Field(min_length=1)
    target_id: str = Field(min_length=1)
    defect_desc: str = Field(min_length=1)
    grounds_desc: str = Field(min_length=1)
    connection_desc: str = Field(min_length=1)
    defect_question_handle: str = Field(min_length=1)  # p_delta (q_sha256:...)
    defect_account_handle: str = Field(min_length=1)   # E_kappa = (E_k, p_delta, t_k, Gamma_k) (cand_sha256:...)

class ReasonUseRecord(StrictModel):
    criticism_id: str = Field(min_length=1)
    response_event_id: str = Field(min_length=1)
    active_route_id: str = Field(min_length=1)
    role_bindings_preserved: bool
    recoding_invariance_ok: bool
    connection_reversal_sensitive: bool
    produced_after_response: bool
```

- **Bearing `(K1)`:** $\operatorname{Bearing}(\kappa, z, p) \iff \operatorname{Account}(\mathcal E_\kappa)$ evaluated via `check_account` on `defect_account_handle` (`Audit 01 M7`).
- **Reason Use (`Audit 01 m13`):** `ReasonUseRecord` verifies Part IX's structural-map and counterfactual connection-reversal conditions: response use requires `role_bindings_preserved == True`, `recoding_invariance_ok == True`, `connection_reversal_sensitive == True`, and `produced_after_response == False` (rejecting post-hoc rationalizations that merely report on an already-produced response).

**`(K2)`/`(K3)` Open-World 3-Valued Receipt Schemas** (matching [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md) §5.3 `RECEIPTS_ASP_CORE`):

| Class | Exact Fields & Types | Open-World / Part IX Constraint |
|---|---|---|
| `ClaimLiteral` | `polarity: Literal["pos", "neg"]`, `claim_id: str` | Flat bounded-polarity representation (`flip(pos, neg)`) preventing infinite grounding recursion over `neg(neg(...))`. |
| `ReceiptEntry` | `receipt_id: str`, `subject_id: str`, `claim: ClaimLiteral`, `receipt_kind: Literal["pos_leaf", "neg_leaf", "derived_from", "received_leaf", "reconstructed_from"]`, `scope_kind: Literal["test", "derivation"]`, `scope_ref: str`, `child_receipt_ids: list[str]`, `source_id: str \| None`, `domain_kind: str \| None`, `reliability_receipt_id: str \| None` | Enforces 3-valued open world (`usable_pos`, `usable_neg`, or absent = missing); rejects cyclic `derived_from` chains and `reconstructed_from` self-supports; enforces `test` vs `derivation` disjointness; requires `received_leaf` to pair with an untainted independent `reliable(source_id, domain_kind)` receipt. |
| `PremiseStatusEntry` | `premise_id: str`, `live: bool` | Tracks `Live_s(ψ; u)` per essential premise of `u`. |
| `ArgumentStandingEntry` | `subject_id: str`, `arg_id: str`, `licensed: bool`, `scope_ok: bool`, `essential_premises: list[PremiseStatusEntry]` | Computes `(K2)`: `Usable_s(u) <=> licensed ∧ scope_ok ∧ all(p.live)`. Withdrawing a premise retracts `Usable_s(u)` **without** asserting `neg(conclusion)`. |
| `ImplicationRuleK3` | `theory_id: str`, `background_id: str`, `setup_id: str`, `observation_claim: ClaimLiteral`, `confirmed_components: list[str]` | `(K3)` Duhem–Quine rule $T \land B \land I \Rightarrow O$: when `observation_claim` has a `usable_neg` receipt, yields disjunctive blame over $\{T, B, I\} \setminus \text{confirmed\_components}$ and **nothing narrower** (`skeptical_blame == []` unless two conjuncts are confirmed). |
| `TrustedSourceContradictionK3` | `subject_id: str`, `held_claim: ClaimLiteral`, `source_id: str`, `domain_kind: str`, `received_receipt_id: str`, `reliability_receipt_id: str` | `(K3)` testimony contradiction: refutes `conj2(reliable(source_id, domain_kind), held_claim)` and nothing narrower. |

#### 2.7.5 `(FS)` Per-Contrast-Class Standard (`CFS-S08`) and `(T2)` Trajectory Modulus (`CFS-S09`)

```python
class PairWeight(StrictModel):
    edit_id: str
    boundary_id: str
    weight: float = Field(gt=0.0)

class ContrastClass(StrictModel):
    class_id: str = Field(min_length=1)
    pairs: list[tuple[str, str]] = Field(min_length=1)

class GradedStandardFS(StrictModel):
    standard_id: str = Field(min_length=1)
    weights: list[PairWeight]
    contrast_classes: list[ContrastClass] = Field(min_length=1)
    epsilon: float = Field(ge=0.0)
    require_full_coverage: bool

class ClassErrorEntry(StrictModel):
    class_id: str = Field(min_length=1)
    class_weight: float = Field(gt=0.0)
    error_fraction: float = Field(ge=0.0, le=1.0)
    passes: bool

class FSAssessment(StrictModel):
    standard_id: str = Field(min_length=1)
    passes_fs: bool
    per_class_errors: list[ClassErrorEntry]
    aggregate_error: float = Field(ge=0.0, le=1.0)
    uncovered_measure_fraction: float = Field(ge=0.0, le=1.0)
    uncovered_pairs: list[tuple[str, str]]

class TrajectoryBoundT2(StrictModel):
    metric_name: str = Field(min_length=1)
    lipschitz_lambda: float = Field(ge=0.0)
    step_defect_eps: float = Field(ge=0.0)
    initial_error_e0: float = Field(ge=0.0)
    steps_n: int = Field(ge=0)
    reactive_step_index: int | None
```

- **`(FS)` Per-Class Assessment (`FSAssessment`) & Uncovered Measure (`CFS-S08`):** Every `(a, b)` inside any `ContrastClass.pairs` MUST have a positive weight in `weights` ($w(K) > 0$). Evaluation populates `FSAssessment`:
  - `per_class_errors`: for every $K \in \mathcal K$, $\operatorname{Err}_w(t; K) = w(K \setminus \operatorname{Fid}(t)) / w(K) \le \varepsilon$ (`Audit 01 M2`).
  - `uncovered_measure_fraction`: $w(C \setminus \bigcup \mathcal K) / w(C)$ (`uncovered_fraction` in `01_cfs_strengthening_proposals.md` `CFS-S08`), plus `uncovered_pairs`. If `require_full_coverage == True` and `uncovered_measure_fraction > 0`, `passes_fs` is `False`.
  - `aggregate_error`: reported purely as diagnostic metadata; **never** sets `passes_fs = True` if any single class $K$ exceeds $\varepsilon$.
- **`(FC)` Graded Composition:** Computes $w'_K = (\tau \times \sigma)_*(w|_K)$ and verifies $\operatorname{Err}_w(t'\circ t; K) \le \operatorname{Err}_w(t; K) + \operatorname{Err}_{w'_K}(t'; (\tau\times\sigma)[K])$. When `reactive_step_index` is present (`CFS-S09`), tracks step-indexed reactive targets $D^{(n)}$ and couplings $(\tau_n, \sigma_n)$.
- **`(T2)` Trajectory Bound (`CFS-S09`):** Enforces `lipschitz_lambda >= 0`, declared triangle inequality on `metric_name`, $0^0 := 1$ at `steps_n == 0`, and computes $e_n \le \Lambda^n e_0 + \varepsilon \sum_{k < n} \Lambda^k$.

#### 2.7.6 `VerdictEnvelope` and Typed Counterexample Payloads

```python
class PortValueBinding(StrictModel):
    port_id: str
    value: GroundVal

class F1Counterexample(StrictModel):
    kind: Literal["f1_counterexample"]
    subset_U: list[str]
    raw_subset: list[str]
    edit_id: str
    boundary_id: str
    direction: Literal["forward", "backward", "empty_anchor"]
    y_witness: list[PortValueBinding]
    z_witness: list[PortValueBinding] | None

class F2TauCounterexample(StrictModel):
    kind: Literal["f2_tau_counterexample"]
    defect_kind: Literal["tau_identity", "tau_homomorphism", "f2_forward", "f2_backward"]
    edit_id: str
    boundary_id: str
    second_edit_id: str | None
    witness_vals: list[PortValueBinding]

class ExposureDefect(StrictModel):
    kind: Literal["exposure_defect"]
    model_comp: str
    target_port: str
    offending_source_ports: list[str]
    reason: str

class QueryPushforwardCounterexample(StrictModel):
    kind: Literal["query_pushforward_cex"]
    defect_kind: Literal["factorization_collapse", "answer_mismatch", "misposed_respect"]
    edit_id: str | None
    boundary_id: str | None
    z1_witness: list[PortValueBinding]
    z2_witness: list[PortValueBinding]
    pi_val: str | None
    psi_z1: str
    psi_z2: str

class NonCircularityDefect(StrictModel):
    kind: Literal["non_circularity_defect"]
    failed_clause: Literal["NC-1", "NC-2a", "NC-2b", "NC-3", "Clause1", "Clause2"]
    factor_comps: list[str]
    clamping_comps: list[str]
    reason: str

class NonVacuityDefect(StrictModel):
    kind: Literal["non_vacuity_defect"]
    defect_kind: Literal["empty_baseline", "missing_b0", "silent_exclusions", "post_failure_narrowing", "relabelling_only"]
    missing_edits: list[str]
    reason: str

class RelabellingInvarianceError(StrictModel):
    kind: Literal["relabelling_invariance_error"]
    trial_index: int = Field(ge=0)
    baseline_status: str
    relabelled_status: str
    perm_summary: str

class TimeoutDiagnostic(StrictModel):
    kind: Literal["timeout_diagnostic"]
    stage: str
    elapsed_ms: float = Field(ge=0.0)
    limit_ms: float = Field(ge=0.0)
    partial_subset_checked: list[str]

CounterexamplePayload = Union[
    F1Counterexample,
    F2TauCounterexample,
    ExposureDefect,
    QueryPushforwardCounterexample,
    NonCircularityDefect,
    NonVacuityDefect,
    RelabellingInvarianceError,
    TimeoutDiagnostic,
]

class GivenDependency(StrictModel):
    source_kind: Literal["theta_given", "normative_given", "declared_input", "stipulated"]
    field_path: str
    summary: str

class VerdictEnvelope(StrictModel):
    claim_name: str
    status: Literal["certified", "conditional_certified", "refuted", "unsettled", "timeout"]
    indices: DeclaredIndices
    cfs_semantics_mode: SemanticsMode
    given: list[GivenDependency]
    unsettled_reasons: list[str]
    counterexample: CounterexamplePayload | None
    details_json: str
```

**Normative `VerdictEnvelope.status` Semantics:**
1. **`"certified"`:** Holds relative to declared indices (`(O)`, `(K)`, `Account`) when all structural/solver checks pass without needing unverified external physical-history stipulations beyond declared `(D, C, E, t, Γ)`.
2. **`"conditional_certified"`:** Holds **given** external $\Theta$/$\mathcal N$ stipulations and declared inputs (`O`, `P`) explicitly listed in `given` (`Audit 01 C3`). Every `(R)`, `(G)`, `(P)`, `(EK)`, `Deploy`, and `Use` pass MUST return `"conditional_certified"` (never `"certified"`).
3. **`"refuted"`:** Solver/validator refuted the claim with a concrete counterexample populated in `counterexample` (and serialized diagnostic detail in `details_json`).
4. **`"unsettled"`:** Required external primitive ($\Theta$, $\mathcal N$) or declared input (`O`, `P`, `scope_exclusions`, `normal_conditions`, prior repertoire/history facts) is missing or incomplete; `unsettled_reasons` MUST list every missing dependency (`Audit 01 M1`).
5. **`"timeout"`:** Verification exceeded `per_call_timeout_ms` (default `3000`) or `per_loop_timeout_ms` (default `5000`) or a `CFS-S12` configurable resource cap; `counterexample` MUST carry `TimeoutDiagnostic`.

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-gap-repairs, repair R9; entered under the owner's general instruction of 2026-12-15, not individually approved).**
> The `details_json` of a `check_account` verdict reached after all its conjuncts have run (`"certified"`, `"refuted"` or `"unsettled"`, not an early exposure refutation or a `"timeout"`) names what was checked: `active_gamma`, `subnetwork_background` and `assembly_background` as used, and `cfs_semantics_mode`.


> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R5; entered under the owner's Decision 5 of 2026-12-15; the wording is not individually approved).** In mode `"strengthened_v2"`, the `details_json` of `eval_noncircular` and of `check_account` carries two further keys whenever non-circular dependence was decided (not on a `"timeout"`, and not when `check_account` stops at an exposure refutation before that conjunct). `nc_rule` is an object: `read_ports` (list); `requirement` (the requirement that decided the verdict: `read_ports`, `boundary_input`, `read_port_assigned`, `assigner_constrains`, `relation_stated`, `block_witness`, `restatement_judgment`, or `null` when certified); and, where reached, `unassigned_read_ports`, `idle_assignments` (component to ports), `excluded_components`, `pairs_examined` (pair `"a,b"` to one of `unedited_pair_not_in_C`, `replaces_no_block_of_gamma`, `replaces_excluded:<components>`, `no_solution`, `answer_unchanged`, `witness`) and `witness` (`[a, b]`). `restatement_judgment` is the stated judgment as an object, or `null`. Neither key appears in the other modes.

> **Amendment of 2026-12-15 (plan 2026-12-15-harness-rule-in-code, repair R10; entered under the owner's general instruction of 2026-12-15, not individually approved).** A port value that the solver gives as an irrational algebraic number is exported as a `GroundReal` holding a rational approximation (20 decimal digits), as before; the value itself carries no mark. The verdict carries the mark beside it: in every mode, the `details_json` of `check_account`, `check_f2_and_tau`, `check_query_fidelity`, `check_dual_metamorphic` and `verify_f1_portfolio` has the key `approximate_values` whenever any value decoded during the call was approximated. Its value maps organization id to port id (for a tuple field, the decoder's field name) to the solver's exact description of the number (for √2, `(root-obj (+ (^ x 2) (- 2)) 1)`). A port can be named that was decoded only for a message. Two exports have no details to carry the key: `check_f1_single_subset`, which returns a tuple, and `validate_and_echo_organization`, which writes its witnesses to `echo_json`. `check_identifiability` reports `approximate_witness_ports` as before.

---

## 3. Normative 12-Tool MCP Driver Protocol

### 3.1 MCP Draft `2020-12` Transport, Two-Phase Decoding & Phase-Active Tool Filtering

Every tool in the 12-tool protocol conforms to the `MCP 2025-11-25` / `2026-07-28` specification (`inputSchema` and `outputSchema` in JSON Schema Draft `2020-12`, returning dual `TextContent` and `structuredContent`, using `isError: true` for recoverable semantic/validation errors and JSON-RPC errors strictly for protocol-level transport failures).

#### Two-Phase Unconstrained Scratchpad + CFG Decoding Workflow

Because Tam et al. (2024) demonstrated that enforcing strict format grammars *during* reasoning degrades LLM reasoning accuracy (`01_cfs_ir_and_llm_protocol.md` §6.3), the driver enforces a strict two-phase turn structure:
1. **Phase 1 (Unconstrained Deliberation Scratchpad):** The LLM freely analyzes target phenomena, edit contrasts, component footprints, and boundary conditions in natural text/math without grammar masking.
2. **Phase 2 (Constrained `CFS-IR` Emission):** Triggered via `XGrammar 2` `TagDispatch` / cross-grammar cache, `llguidance` (`~50 µs`/token Draft `2020-12` mask compilation), or provider structured-output mode (**OpenAI Strict**, **Anthropic Strict** via SDK `transform_schema()`, **Gemini Structured Outputs**), constraining output strictly to the phase-active tool's `inputSchema`.

#### Phase-Active Tool Filtering Schedule (`<= 9 < 16` Union-Typed Parameters Per Turn)

Per Invariant `I-08`, the driver filters `strict: true` tool definitions exposed to the LLM by workflow phase so summed union-typed parameters per turn never exceed `9` (well below **Anthropic Strict**'s `16`-union limit):

| Workflow Phase | Active Tool(s) Exposed | Max Unions / Turn | Rationale |
|---|---|---|---|
| **Phase A — External & Index Setup** | `register_theta_inputs`, `register_normative_relation`, `declare_indices` | `1 + 0 + 4 = 5 <= 9` | Registers external primitives $\Theta$, $\mathcal N$ and appends timestamped `ScopeLedgerEntry` before modeling begins. |
| **Phase B — Target Org & Roles** | `define_organization`, `derive_roles` | `7 + 0 = 7 <= 9` | Registers `D` with Z3 cylinder/associativity/echo checks and derives `IsInput`, `IsDownstream`, `IsOutput`, `IsObservation`. |
| **Phase C — Question Posing** | `pose_question` | `8 <= 9` | Registers $p = (D, C, b_0, \mathcal Q, O_p, \rho_p)$, `scope_exclusions`, Boundary-Baseline Closure, and `infer_respect`. |
| **Phase D — Account Proposal & Check** | `propose_account` (subturn 1); `check_account` (subturn 2) | `9 <= 9` (subturn 1); `0 <= 9` (subturn 2) | Separating `propose_account` (`9`) from earlier heavy schemas guarantees `<= 9 < 16` per turn. |
| **Phase E — Support, Composition, Construction & Criticism** | `check_support` (`3`), `record_construction_witness` (`0`), `submit_criticism` (`3`) — OR `compose_transports` (`9` alone) | `6 <= 9` (group) or `9 <= 9` (`compose_transports` solo) | Evaluates Part VI $\mathsf S_{E,p}$, Part IV/XI `(G)/(P)/(EK)`, Part IX `(K1)/(K2)/(K3)`, or Derivation 11 composition $t' \circ t$. |

---

### 3.2 Content-Addressed Immutable `sha256:` Handles & Deterministic Session Replay Log

#### Immutable Content-Addressed Handle Registry

To prevent silent mid-assessment mutation of frozen $(D, C, \mathcal Q)$ (`Audit 01 M9`, Derivation 7) and avoid multi-turn token bloat (`MCP Stateful Tools`), every registered artifact is serialized canonically (`json.dumps(model.model_dump(mode="json"), sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")`) and indexed by its SHA-256 hex digest:

| Artifact | Handle Format | Issued By | Referenced By |
|---|---|---|---|
| `ThetaInterface` | `theta_sha256:<64-hex>` | `register_theta_inputs` | `record_construction_witness` |
| `NormativeInterface` | `norm_sha256:<64-hex>` | `register_normative_relation` | `VerdictEnvelope.given` / normative cross-checks |
| `ScopeLedgerEntry` + standards | `ledger_sha256:<64-hex>` | `declare_indices` | `check_account`, `compose_transports` |
| `OrganizationIR` | `org_sha256:<64-hex>` | `define_organization` | `derive_roles`, `pose_question`, `record_construction_witness` |
| Derived Role Summary | `roles_sha256:<64-hex>` | `derive_roles` | Diagnostic / audit cross-checks |
| `QuestionIR` | `q_sha256:<64-hex>` | `pose_question` | `propose_account`, `record_construction_witness`, `submit_criticism` |
| `CandidateAccountIR` | `cand_sha256:<64-hex>` | `propose_account`, `compose_transports` | `check_account`, `check_support`, `compose_transports`, `record_construction_witness`, `submit_criticism` |
| `VerdictEnvelope` | `verdict_sha256:<64-hex>` | `check_account`, `check_support`, `record_construction_witness`, `submit_criticism` | Session replay log & downstream audit |

Attempting to mutate an existing handle is impossible (new content produces a new digest); supplying an unknown or malformed handle returns `ToolHandleOutput(handle="", is_error=True, ...)` / `isError: true` listing known handle prefixes for self-recovery.

#### Deterministic Session Replay Log Format (`ReplayLogEntry` JSONL)

Every MCP server session MUST append one JSONL record per tool invocation to `session_replay.jsonl`:

```python
class ReplayLogEntry(StrictModel):
    seq_no: int = Field(ge=0)
    timestamp_utc: str = Field(min_length=1)         # ISO-8601 UTC timestamp
    tool_name: str = Field(min_length=1)
    cfs_semantics_mode: SemanticsMode
    input_sha256: str = Field(min_length=64, max_length=64)
    input_payload_json: str                          # Canonical sorted-key JSON of validated Input model
    output_sha256: str = Field(min_length=64, max_length=64)
    output_handle: str                               # Issued handle or "" on error
    verdict_status: Literal["handle_ok", "certified", "conditional_certified", "refuted", "unsettled", "timeout", "tool_error"]
    is_error: bool
    random_seed: int | None                          # Fixed seed (e.g. 42) when metamorphic relabelling runs
    runtime_versions: str                            # e.g. "python=3.12.16;pydantic=2.14.4;z3=5.5.0.0;clingo=5.8.3"
```

Replaying `session_replay.jsonl` sequentially against an empty handle store MUST reproduce byte-identical `output_sha256` digests and identical `VerdictEnvelope` results (`100%` deterministic).

---

### 3.3 Exact Input/Output Contracts for All 12 MCP Tools

#### Schema Complexity & Provider Compatibility Summary Across All 12 Tools

*(Both the audited R1 prototype baseline from [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md) §6.2 and the normative `CFS-IR` v1.0 schemas verified live against `pydantic 2.14.4` + `jsonschema 4.26.0` are reported.)*

| # | MCP Tool Name | R1 Prototype (`in` Bytes / Opt / Unions / Bounds / `raw`) | `CFS-IR` v1.0 (`in` Bytes / Opt / Unions / Bounds / `raw`) | `outputSchema` (`out` Bytes) | OAI / Anth (`SDK tx`) / LLG & XG2 |
|---:|---|---|---|---:|---|
| 1 | `register_theta_inputs` | 7,575 / 0 / 1 / 0 (`raw: True`) | 7,676 / 0 / 1 / 0 (`raw: True`) | `ToolHandleOutput` (363) | `True` / `True` / `True` |
| 2 | `register_normative_relation` | 999 / 0 / 0 / 0 (`raw: True`) | 999 / 0 / 0 / 0 (`raw: True`) | `ToolHandleOutput` (363) | `True` / `True` / `True` |
| 3 | `declare_indices` | 2,212 / 0 / 1 / 0 (`raw: True`) | 5,416 / 0 / 4 / 19 (`raw: False`) | `VerdictEnvelope` (10,108) | `True` / `True` / `True` |
| 4 | `define_organization` | 14,797 / 0 / 7 / 16 (`raw: False`) | 15,535 / 0 / 7 / 20 (`raw: False`) | `ToolHandleOutput` (363) | `True` / `True` / `True` |
| 5 | `derive_roles` | 511 / 0 / 0 / 0 (`raw: True`) | 656 / 0 / 0 / 0 (`raw: True`) | `ToolHandleOutput` (363) | `True` / `True` / `True` |
| 6 | `pose_question` | 10,806 / 0 / 8 / 11 (`raw: False`) | 10,973 / 0 / 8 / 12 (`raw: False`) | `ToolHandleOutput` (363) | `True` / `True` / `True` |
| 7 | `propose_account` | 17,745 / 0 / 9 / 16 (`raw: False`) | 18,277 / 0 / 9 / 16 (`raw: False`) | `ToolHandleOutput` (363) | `True` / `True` / `True` |
| 8 | `check_account` | 366 / 0 / 0 / 2 (`raw: False`) | 715 / 0 / 0 / 6 (`raw: False`) | `VerdictEnvelope` (10,108) | `True` / `True` / `True` |
| 9 | `check_support` | 462 / 0 / 0 / 0 (`raw: True`) | 4,714 / 0 / 3 / 0 (`raw: True`) | `VerdictEnvelope` (10,108) | `True` / `True` / `True` |
| 10 | `compose_transports` | 17,673 / 0 / 9 / 16 (`raw: False`) | 18,317 / 0 / 9 / 16 (`raw: False`) | `VerdictEnvelope` (10,108) | `True` / `True` / `True` |
| 11 | `record_construction_witness` | 2,341 / 0 / 0 / 0 (`raw: True`) | 4,029 / 0 / 0 / 1 (`raw: False`) | `VerdictEnvelope` (10,108) | `True` / `True` / `True` |
| 12 | `submit_criticism` | 619 / 0 / 0 / 0 (`raw: True`) | 4,654 / 0 / 3 / 0 (`raw: True`) | `VerdictEnvelope` (10,108) | `True` / `True` / `True` |

*(Note: `ToolHandleOutput` has exact fields `handle: str`, `is_error: bool`, `summary: str`, `echo_json: str`.)*

---

#### Tool 1 — `register_theta_inputs`
- **Part XIV Role:** External Physical Module $\Theta$ ingestion.
- **Input (`RegisterThetaInput`):** `theta: ThetaInterface`.
- **Output (`ToolHandleOutput`):** `handle = "theta_sha256:..."`, `echo_json` listing counts of occurrences, DAG-verified histories, selection episodes, construction witnesses, induction records, and valid `(CT1)`-retained deployments.
- **Validation & Failure Modes:**
  - Enforces DAG acyclicity on every `HistoryRecord.precedes` (`Cycle detected in causal precedence`).
  - Enforces `feedback_reactive == True => time_index is not None` on `SelectionThetaRecord` (`CFS-S09`).
  - Returns `isError: true` on cycle or missing reactive `time_index`.

#### Tool 2 — `register_normative_relation`
- **Part XIV Role:** External Normative Relation $\mathcal N$ ingestion (`(N)`).
- **Input (`RegisterNormativeInput`):** `normative: NormativeInterface`.
- **Output (`ToolHandleOutput`):** `handle = "norm_sha256:..."`, `echo_json` summarizing `relation_id`, tuple count, and `provenance_source`.
- **Validation & Failure Modes:** Validates non-empty `relation_id` and `provenance_source in {"normative_given", "stipulated"}`. Strictly independent of `(AR)` and `(O, P)`.

#### Tool 3 — `declare_indices`
- **Part XIV Role:** Declared indices $(\ell, \beta, \Omega, C, \text{standard\_or\_metric})$, `ScopeAndNormalLedger`, graded standards `(FS)` / `(T2)`, and `CFS-S11` algebraic reparameterization declarations.
- **Input (`DeclareIndicesInput`):**
  - `ledger_entry: ScopeLedgerEntry`
  - `prior_entries: list[ScopeLedgerEntry]`
  - `graded_standard: GradedStandardFS | None`
  - `trajectory_bound: TrajectoryBoundT2 | None`
  - `reparameterizations: list[AlgebraicReparamDecl]` (`[]` if none)
- **Output (`VerdictEnvelope`):** `claim_name = "declare_indices"`, `status = "certified"` (if `CONSISTENT` or `NEW_INDEX_CLAIM` with distinct `contract_id`) or `"refuted"` (with `NonVacuityDefect(defect_kind="post_failure_narrowing")` if post-failure narrowing attempts to reuse the same `contract_id`). Issues `ledger_sha256:...` in `details_json`.
- **Validation & Failure Modes:** Executes the **Post-Failure Narrowing Guard** (`Audit 01 M9`); verifies positive weights on all `ContrastClass.pairs` when `graded_standard` is supplied; verifies `lipschitz_lambda >= 0` when `trajectory_bound` is supplied.

#### Tool 4 — `define_organization`
- **Part XIV Role:** Base `(O)` organization registration, static/algebraic validation, and **baseline sanity echo**.
- **Input (`DefineOrganizationInput`):**
  - `organization: OrganizationIR`
  - `reparameterizations: list[AlgebraicReparamDecl]` (`[]` if none)
- **Output (`ToolHandleOutput`):** `handle = "org_sha256:..."`; `echo_json` contains:
  - `sol_d_1_b0_satisfiable: bool`
  - `sol_d_1_b0_sample_witnesses: list[list[PortValueBinding]]` (up to `5` concrete Z3 models from $\operatorname{Sol}_D(1, b_0)$!)
  - `port_set_cylinders: list[tuple[edit_id, boundary_id, bool]]`
  - `reparameterizations_declared: list[str]`
- **Baseline Sanity Echo & Repair Diagnostics (`Audit 03 A2`):** Because LLMs achieve high parseability alongside semantic mistranslation (`zuo2025planetarium`: 96.1% parseable / 94.4% solvable vs. 24.8% semantically correct), `define_organization` MUST compile `D` to Z3 immediately, verify domain nonemptiness ($X_v \neq \varnothing$), verify `Repl(1) == []` and Kleene partial associativity, verify every `EditPortSetTag` passes the Z3 pure-cylinder check, verify `FootprintViolationError` / fragment rules (`QF_LIA|QF_LRA|QF_NRA|QF_BV`), and echo concrete $\operatorname{Sol}_D(1, b_0)$ sample valuations back to the LLM so misaligned constraints are caught before posing questions.
- **Error Modes (`isError: true`):** `EmptyDomainError`, `FootprintViolationError`, `FragmentViolationError`, `AssociativityError`, `PortSetCylinderError`.

#### Tool 5 — `derive_roles`
- **Part XIV Role:** Derived roles over `(O)` (`IsInput`, `IsDownstream`, `IsOutput`, `IsObservation`).
- **Input (`DeriveRolesInput`):**
  - `org_handle: str`
  - `contract_pairs: list[tuple[str, str]]` (`min_length=1`)
  - `use_interventional_masking: bool`
  - `cfs_semantics_mode: SemanticsMode`
- **Output (`ToolHandleOutput`):** `handle = "roles_sha256:..."`, `echo_json` containing sorted `inputs`, `downstream`, `downstream_clause1_only` (pairs passing Clause 1 where `C` lacks a `PortSet` edit for `w`, flagging Audit 01 `M12`), `outputs`, `observations`, plus any `CFS-S04` warnings.
- **Semantics Mode Contract (`CFS-S04`):**
  - Uses `projections_equal(..., max_qf_proj_enum = 64)` with bidirectional `ForAll` fallback for continuous / large discrete projections (`03_verification_kernel_and_witness_spec.md` §2.3).
  - In `"strengthened_v1"`, requires Boundary-Baseline Closure `(a, b) in C => (1, b) in C` and uses single-port $a_u$ + interventional masking ($a_u \circ a_m$ vs. $a_m$ when `use_interventional_masking == True`, `masking_mode="none"` when `False` — rejecting observational slicing).
  - In `"strict_baseline"`, permits non-contract `(1, b)` lookups (emitting `NON_CONTRACT_BASELINE_READ`) and permits observational `slice` testing with warning `OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK`.

#### Tool 6 — `pose_question`
- **Part XIV Role:** Base `(Q)` question registration $p = (D, C, b_0, \mathcal Q, O_p, \rho_p)$ and `infer_respect`.
- **Input (`PoseQuestionInput`):**
  - `org_handle: str`
  - `question_id: str`
  - `baseline_boundary: str`
  - `contract_pairs: list[tuple[str, str]]` (`min_length=1`)
  - `scope_exclusions: list[ScopeExclusion]`
  - `query: QueryAST`
  - `obligations_O: list[str]`
  - `contract_provenance: Literal["declared", "selected", "constructed", "induced"]`
  - `cfs_semantics_mode: SemanticsMode`
- **Output (`ToolHandleOutput`):** `handle = "q_sha256:..."`; `echo_json` returns `inferred_respect`, `respect_reason`, `baseline_nonempty: bool`, `boundary_baseline_closed: bool`, and baseline answer summary $\operatorname{Ans}_p(1, b_0)$.
- **Validation & Failure Modes (`isError: true`):**
  - Requires `(identity_edit, baseline_boundary) in contract_pairs`.
  - Under `strengthened_v1`, enforces Boundary-Baseline Closure `(a, b) in C => (1, b) in C` (`CFS-S04`).
  - Validates all free `ExprVar` port references in `query` exist in $D$; validates non-empty `ScopeExclusion` rationales for $A_D \setminus A_C$ (or flags missing scopes for `NonVacuous`); rejects `inferred_respect == "misposed"` with actionable mismatch message (e.g. `QProd` on identification-only contract).

#### Tool 7 — `propose_account`
- **Part XIV Role:** Registers explanatory candidate $\mathcal E = (E, p, t, \Gamma)$ with `subnetwork_background`, `assembly_background`, `boundary_ans_ports_e`, and ownership boundary tag.
- **Input (`ProposeAccountInput`):**
  - `question_handle: str`
  - `model_org: OrganizationIR`
  - `transport: TransportIR`
  - `active_gamma: list[str]` (`min_length=1`)
  - `subnetwork_background: list[str]`
  - `assembly_background: list[str]`
  - `boundary_ans_ports_e: list[str]`
  - `author_boundary_tag: Literal["inside_beta", "outside_beta"]`
  - `cfs_semantics_mode: SemanticsMode`
- **Output (`ToolHandleOutput`):** `handle = "cand_sha256:..."`, `echo_json` summarizing `active_gamma`, `subnetwork_background`, `assembly_background`, `boundary_ans_ports_e`, `has_subnetwork_background_coupling: bool`, `exposure_complete: bool`, `tau_covers_contract: bool`, and `author_boundary_tag`.
- **Validation & Failure Modes (`isError: true`):**
  - Runs full `OrganizationIR` Z3 static/algebra checks on `model_org`.
  - Checks `active_gamma` nonempty, `subnetwork_background` & `assembly_background` mutually disjoint and disjoint from `active_gamma`, and verifies `boundary_ans_ports_e ⊆ model_org.ports`.
  - Enforces **Exposure Completeness** on `∂λ(k)` and (under `strengthened_v1` `CFS-S03`) $\lambda(k) \neq \varnothing$ and $(\tau \times \sigma)[C_D] \subseteq C_E$ (`ExposureDefect` on failure).
  - Notes `outside_beta` ownership restriction (`Audit 01 C1`) for downstream `(G)/(EK)` tools.

#### Tool 8 — `check_account`
- **Part XIV Role:** Evaluates all five `(E)` conjuncts `(F1) ∧ (F2) ∧ (A) ∧ NonCircular ∧ NonVacuous` (plus optional `(FS)`/`(T2)`) and enforces the **Metamorphic Random-Relabelling Gate**.
- **Input (`CheckAccountInput`):**
  - `account_handle: str`
  - `ledger_handle: str` (`""` if exact fidelity with no external `GradedStandardFS`/`TrajectoryBoundT2`)
  - `run_metamorphic_relabelling_trials: int` (`ge=0, le=200`; recommended production default: `100`)
  - `per_call_timeout_ms: int` (`ge=100, le=60000`; default recommendation: `3000`)
  - `per_loop_timeout_ms: int` (`ge=100, le=300000`; default recommendation: `5000`)
- **Output (`VerdictEnvelope`):**
  - `status`: `"certified"` (if exact `Account` passes & metamorphic trials pass), `"conditional_certified"` (if graded `(FS)`/`(T2)` standard declared in `ledger_handle`), `"refuted"` (first failing check populated in `counterexample`), `"unsettled"` (if required declared scopes/inputs missing), or `"timeout"` (`TimeoutDiagnostic`).
- **Execution Pipeline & Metamorphic Gate:**
  1. Dispatches the 4-stage `(F1)` portfolio (`03_verification_kernel_and_witness_spec.md` §3.3), checking Stage 1 folded forward `(F1)` across all $U$ whenever `has_subnetwork_background_coupling` (`CFS-S03`, fixing `subnetwork_background` inside `Sol_{E|U}` while reserving `assembly_background` for assembled `Sol_{E|Γ}`), Stage 2 $G_\Gamma$ cluster decomposition (`CFS-S12`), Stage 3 breadth-first $|U_r| \le 2$ sweep, and Stage 4 domain-dispatched `folded_mbqi` / `per_subset_qe` / `cegar_qe` with cardinality-minimal counterexample extraction `extract_minimal_failing_subset` (`max_qf_proj_enum = 64`).
  2. Runs `(F2)` + partial-monoid $\tau$ homomorphism check (on `active_gamma ∪ subnetwork_background ∪ assembly_background`).
  3. Runs `(A)` pullback factorization $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ (`CFS-S05`) + answer equality.
  4. Runs `NC++` (`NC-bg`, `NC-1`, `NC-2a`, `NC-2b'`, `NC-3`) in `strengthened_v1` (`CFS-S01`, keeping both `subnetwork_background` and `assembly_background` visible in `E|Γ`) or Clause 2 in `strict_baseline`.
  5. Runs `NonVacuous` ($\operatorname{Sol}_D(1, b_0) \neq \varnothing$, $(1, b_0) \in C$, pre-failure `scope_exclusions` for all $a \in A_D \setminus A_C$, non-relabelling-only).
  6. If `ledger_handle` supplies `GradedStandardFS`, evaluates per-contrast-class `(FS)` and reports `uncovered_measure_fraction` (`CFS-S08`); if `TrajectoryBoundT2`, evaluates `(T2)` (`CFS-S09`).
  7. **Metamorphic Random-Relabelling Gate (Derivation 8 / `Mystery Blocksworld` mitigation):** If `run_metamorphic_relabelling_trials > 0`, runs `N` random bijective relabellings of $(V, J, A, B, \text{Enum symbols})$ on both $D$ and $E$ (`relabel_org_and_contract`) under deterministic seed and asserts 100% identical `(F1)`, `(F2)`, `(A)`, `NonCircular`, `NonVacuous`, and `Account` verdicts; any mismatch halts with `RelabellingInvarianceError`.

#### Tool 9 — `check_support`
- **Part XIV Role:** Evaluates Part VI `(S)` ($\mathsf S_{E,p}$), `(B)` (`CriticalBlock`), `(D)` (`Boundary_{E,p}`), `Pres(F)`, and optional Part IX `(K2)/(K3)` open-world receipts.
- **Input (`CheckSupportInput`):**
  - `account_handle: str`
  - `subnetwork_background: list[str]`
  - `assembly_background: list[str]`
  - `organization_edits_V_handles: list[str]` (`cand_sha256:...` variants $\upsilon \in \mathcal V$)
  - `additional_job_question_handles: list[str]` (for `Pres(F') ⊆ Pres(F)` checks)
  - `receipts: list[ReceiptEntry]`
  - `argument_standings: list[ArgumentStandingEntry]`
  - `k3_implications: list[ImplicationRuleK3]`
  - `k3_source_contradictions: list[TrustedSourceContradictionK3]`
- **Output (`VerdictEnvelope`):** `status = "certified"` (relative to declared `V`, `subnetwork_background`, and `assembly_background`, recorded in `given`), `"unsettled"` (if `organization_edits_V_handles` missing when `Boundary`/`Pres` requested), or `"timeout"` (when `len(active_gamma) > max_gamma_for_exact_support` [`12`] or `clingo_solve_timeout_ms` [`5000 ms`] expires, `03_verification_kernel_and_witness_spec.md` §7.3). `details_json` returns `supports`, `minimal_supports`, `h1_finite`, `h2_gamma_in_S`, `h3_upward_closed`, `monotone_theorems_applicable`, `exact_critical_blocks`, `critical_singletons`, `globally_indispensable`, `boundary_pairs`, `pres_F`, `pres_F_prime`, and open-world Clingo receipt outcomes (`skeptical_usable_pos`, `skeptical_usable_neg`, `skeptical_usable_arg`, `skeptical_blame`, `credulous_blame`, `pair_certified`, `contract_certified`).
- **Execution Guarantees:** Uses subset `(F1)` memoization and downward failure pruning (`Lemma S-1`) only after verifying $W$-independence of `subnetwork_background` and `assembly_background` (`CFS-S03`); enforces the 3-hypothesis theorem guard `(H1)–(H3)` in Clingo `5.8.3` before invoking Finite Monotone / Block hitting-set dualization (`CFS-S08`).

#### Tool 10 — `compose_transports`
- **Part XIV Role:** Composes $t: D \to E|\Gamma$ with $t': E|\Gamma \to F|\Gamma'$ ($t' \circ t$, Derivation 11 & Part V `(FC)`).
- **Input (`ComposeTransportsInput`):**
  - `first_account_handle: str`
  - `second_transport: TransportIR`
  - `second_model_org: OrganizationIR`
  - `second_active_gamma: list[str]` (`min_length=1`)
  - `second_subnetwork_background: list[str]`
  - `second_assembly_background: list[str]`
  - `cfs_semantics_mode: SemanticsMode`
  - `first_ledger_handle: str` (`""` if ungraded)
  - `second_ledger_handle: str` (`""` if ungraded)
- **Output (`VerdictEnvelope`):** Issues composed `cand_sha256:...` in `details_json`; `status = "certified"` (or `"conditional_certified"` under `(FC)` graded standards) if composite `(F1)`, `(F2)`, and `Account` all hold, or `"refuted"` with `ExposureDefect` / `F1Counterexample` / `NonCircularityDefect` / `QueryPushforwardCounterexample` if composition breaks fidelity or `Account`.
- **Derivation 11 Guards (`Audit 01 M11` & `CFS-S03`):**
  - Computes $\tau'\circ\tau$, $\sigma'\circ\sigma$, $\lambda\circ\lambda'$, $\pi'\circ\pi$.
  - Under `strengthened_v1` (`CFS-S03`), rejects empty anchors $\lambda(\lambda'(m)) = \varnothing$, checks exposure completeness on $\partial\lambda(\lambda'(m))$, checks **background compatibility** $\operatorname{Sol}_{(E|\Gamma)|\lambda'(U)} = \operatorname{Sol}_{E|\lambda'(U)}$ on $\partial\lambda'(U)$ (catching any `assembly_background` or `subnetwork_background` component in $E|\Gamma$ touching $\partial\lambda'(U)$ without being captured by $\lambda(\lambda'(U))$), and checks scope inclusion $(\tau \times \sigma)[C_D] \subseteq C_E$ and $(\tau'\times\sigma')[(\tau\times\sigma)[C_D]] \subseteq C_F$.
  - **Account Non-Automaticity Warning (`Audit 01 M11`):** Explicitly re-runs `(A)` pullback, `NC++`, and `NonVacuous` on the composite `cand_sha256:...` — never assuming composed fidelity entails `Account`.
  - If graded standards are attached via `first_ledger_handle` / `second_ledger_handle`, evaluates `(FC)` pushforward bound `Err_w(t' o t; K) <= Err_w(t; K) + Err_{w'_K}(t'; (tau x sigma)[K])`.

#### Tool 11 — `record_construction_witness`
- **Part XIV Role:** Evaluates ordered provenance (`Sel → Con → Ind → Dec → Acc`), relay-vs-reconstruction, `(New)` against `RepSet_{<e}`, `(G)`, `(P)`, and **conditional `(EK)`**.
- **Input (`RecordConstructionWitnessInput`):**
  - `theta_handle: str`
  - `witness: ConstructionWitness`
  - `target_system_id: str`
  - `history_id: str`
  - `content_kind: Literal["organization", "transport", "contract"]`
  - `question_handle: str`
  - `account_handle: str`
  - `protected_P: list[str]`
  - `state_xi: str`
  - `state_xi_prime: str`
  - `obligation_outcomes: list[ObligationOutcomeEntry]` (`obligation_id`, `before_satisfied`, `after_satisfied`, `is_epistemic`)
  - `source_org_handle: str` (`""` if no demonstration/source comparison)
  - `encoded_pairs: list[tuple[str, str]]`
  - `unencoded_pairs: list[tuple[str, str]]`
  - `prior_candidate_handles: list[str]`
  - `cfs_semantics_mode: SemanticsMode`
- **Output (`VerdictEnvelope`):**
  - Returns **`"unsettled"`** whenever `theta_handle` lacks required history records, `obligation_outcomes` is empty, `state_xi` / `state_xi_prime` ordering $\xi \prec_h \xi' \preceq_h e$ is missing, or `author_boundary_tag == "outside_beta"` leaves ownership unsatisfied (`Audit 01 C1, C3`).
  - Returns **`"conditional_certified"`** (NEVER unconditional `"certified"`) when `Provenance == "Constructed"`, relay check (if `source_org_handle != ""`) returns `"reconstruction"`, `equiv_l` against `(CT1)`-valid `RepSet_{<e}` establishes `(New)` (plus `NonVacuous(p')` when `content_kind == "contract"`, `CFS-S07`), `Account` passes, active route establishes `Repair_{O, P}(\xi, \xi'; \Delta)`, and `DeploymentRecord` satisfies `(CT1)` + `dom T != empty` (`CFS-S09`) — listing every $\Theta$ stipulation and `(O, P)` declaration inside `given`.
  - Returns **`"refuted"`** if classified as `"relay"`, `equiv_l` hits an existing `RepSet_{<e}` item (`(New)` fails), `Account` fails, or `outside_beta` invalidates ownership.

#### Tool 12 — `submit_criticism`
- **Part XIV Role:** Evaluates `(K1)` $\operatorname{Bearing}(\kappa, z, p) \iff \operatorname{Account}(\mathcal E_\kappa)$, optional `ReasonUse` structural check, and Clingo `(K2)/(K3)` open-world receipt updates.
- **Input (`SubmitCriticismInput`):**
  - `criticism_id: str`
  - `target_id: str`
  - `defect_desc: str`
  - `grounds_desc: str`
  - `connection_desc: str`
  - `defect_question_handle: str`
  - `defect_account_handle: str`
  - `receipts: list[ReceiptEntry]`
  - `argument_standings: list[ArgumentStandingEntry]`
  - `k3_implications: list[ImplicationRuleK3]`
  - `k3_source_contradictions: list[TrustedSourceContradictionK3]`
- **Output (`VerdictEnvelope`):** Returns `"certified"` if `Account(E_kappa)` holds (`(K1)` Bearing verified) and all supplied `(K2)/(K3)` Clingo receipt constraints are consistent; `"refuted"` with `E_kappa`'s first-error counterexample if `(K1)` fails; `"conditional_certified"` if bearing passes given stipulated receipt leaves. `details_json` includes skeptical/credulous `(K2)` usability and `(K3)` blame models.

---

### 3.4 Baseline Sanity Echo, Metamorphic Relabelling Gate & Typed First-Error Repair Diagnostics

#### Grounding Empirical Literature Mitigations
1. **Baseline Sanity Echo (`define_organization` + `pose_question`):** Closes the Planetarium/Logic-LM autoformalization gap (`zuo2025planetarium`: 96.1% parseable / 94.4% solvable vs 24.8% semantically correct; `pan2023logiclm`) by forcing immediate inspection of concrete Z3 models $\operatorname{Sol}_D(1, b_0)$, Z3 cylinder checks, and inferred `Respect` before downstream evaluation.
2. **Metamorphic Random-Relabelling Gate (`check_account`):** Mitigates label-sensitivity collapse (`valmeekam2023planning`: Mystery Blocksworld 0.16% vs 34.6% on Blocksworld) and enforces Derivation 8 equivariance by testing up to `200` (recommended default `100`) random structure-preserving permutations over `(V, J, A, B, Enum)` in `relabel_org_and_contract` (verified at `300/300 PASS` across Derivation 10, XOR, and Shadow `QF_NRA` in `45,583.6 ms` in `01_cfs_ir_and_llm_protocol.md` §6.3).
3. **Typed First-Error Repair Diagnostics:** Stechly et al. (`stechly2025self`) proved sound external verifier first-error feedback outperforms binary pass/fail (`87%` vs `60%`), whereas LLM self-critique lowered accuracy in 3 of 4 domains (rising `40%→55%` in Blocksworld, still well below sound-verifier conditions). Therefore, **every** failing MCP tool invocation MUST emit either a concrete typed `CounterexamplePayload` inside `VerdictEnvelope` or an actionable `isError: true` diagnostic naming the exact offending node/port/component/edit:

| Failure Condition | Tool(s) | Typed Error / `CounterexamplePayload` | Actionable Repair Guidance Emitted |
|---|---|---|---|
| AST index cycle or out-of-bounds ref | `define_organization`, `pose_question`, `propose_account` | `isError: true` (`TopologicalCycleError`) | Names node index `i` and offending child index `>= i` |
| Unbound port outside component footprint $V_j$ | `define_organization`, `propose_account` | `isError: true` (`FootprintViolationError`) | Names `comp_id`, offending `port_id`, and valid `V_j` |
| Port-setting edit conjoins extra constraint | `define_organization`, `propose_account` | `isError: true` (`PortSetCylinderError`) | Names `edit_id`, `boundary_id`, and non-cylinder `other_ports` |
| Partial monoid associativity violated | `define_organization`, `propose_account` | `isError: true` (`AssociativityError`) | Names `(a3, a2, a1)` and conflicting results |
| Post-failure contract narrowing on same ID | `declare_indices` | `NonVacuityDefect(defect_kind="post_failure_narrowing")` | Requires assigning new `contract_id` in `DeclaredIndices` |
| Exposure completeness or empty anchor | `propose_account`, `compose_transports` | `ExposureDefect` | Names `model_comp`, `target_port`, and unexposed `offending_source_ports` |
| `(F1)` subset failure (cardinality-minimal) | `check_account`, `compose_transports` | `F1Counterexample` | Names minimal `subset_U`, `raw_subset`, `(edit_id, boundary_id)`, `direction`, and `(y_witness, z_witness)` |
| `(F2)` or `tau` homomorphism failure | `check_account`, `compose_transports` | `F2TauCounterexample` | Names `defect_kind`, offending edit(s), and witness tuple |
| $\ker\pi \not\subseteq \ker\psi_{\mathcal Q}$ or `(A)` mismatch | `check_account`, `compose_transports` | `QueryPushforwardCounterexample` | Names collapsing states `(z1, z2)` with same `pi_val` and differing `psi_z1 != psi_z2` |
| `NC++` circular restatement or no block removal | `check_account`, `compose_transports` | `NonCircularityDefect` | Names failed clause (`NC-1`/`NC-2a`/`NC-2b`/`NC-3`), `factor_comps`, `clamping_comps` |
| Missing `scope_exclusions` or trivial contract | `check_account`, `pose_question` | `NonVacuityDefect` | Lists `missing_edits` lacking pre-failure `ScopeExclusion` |
| Metamorphic relabelling divergence | `check_account` | `RelabellingInvarianceError` | Reports trial index and baseline vs relabelled status |
| Solver timeout / resource cap (`CFS-S12`) | `check_account`, `check_support` | `TimeoutDiagnostic` | Reports `stage`, `elapsed_ms`, `limit_ms`, and last checked subset |

---

### 3.5 Cross-Spec Alignment & `CFS-S01`–`CFS-S12` Traceability Matrix

| Canonical ID | Exact `CFS-IR` v1.0 Types & Protocol Enforcement | `03_verification_kernel_and_witness_spec.md` Handoff |
|---|---|---|
| **`CFS-S01`** | `CandidateAccountIR.(subnetwork_background, assembly_background)` + `cfs_semantics_mode` + `NonCircularityDefect(failed_clause="NC-1"\|"NC-2a"\|"NC-2b"\|"NC-3")` | Kernel executes unified `NC++` (`NC-bg` + `NC-1` + `NC-2a` + `NC-2b'` + `NC-3`) in `strengthened_v1`; Suite `W3` tests all circular loopholes. |
| **`CFS-S02`** | `OrganizationIR.edits` (`EditPortSetTag`, `repl`) + `cfs_semantics_mode` | Label-stripped `(K)` solver enforces bijective $g_v: X_v \leftrightarrow X'_{f(v)}$ and Deriv. 1 Corollary `Repl`/`PortSet` alignment; Suite `W1` & `W6`. |
| **`CFS-S03`** | `CandidateAccountIR.(subnetwork_background, assembly_background)` + `TransportIR` non-empty $\lambda(k)$ + `compose_transports` `(τ×σ)[C_D] ⊆ C_E` | Stage 1 folded forward `(F1)` mandatory when `subnetwork_background` couples $V_\Gamma$; `assembly_background` fixed in `E\|Γ` while `(F1)` checks $\operatorname{Sol}^{\text{pure}}_{E\|U}$; Lemma S-1 $W$-independence; Suite `W2` & `W6`. |
| **`CFS-S04`** | `EditPortSetTag` Z3 cylinder check + `PoseQuestionInput`/`DeriveRolesInput` Boundary-Baseline Closure `(a,b)∈C => (1,b)∈C` + `use_interventional_masking` | `derive_roles` runs single-port $a_u$ & interventional $a_u \circ a_m$ vs $a_m$ (zero collider bias on XOR/Collider Trap). |
| **`CFS-S05`** | `QueryAST` + `infer_respect` + `QueryPushforwardCounterexample` | Kernel verifies $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ prior to `(A)` & `QRange_C(t)`; Suite `W2` `B_3=5` lattice. |
| **`CFS-S06`** | `IntRangeSort(lo=0, hi=5)` + `FiniteSetSort(universe_size=6)` + `ScopeExclusion` for out-of-bounds transitions | Suite `W1` runs bounded `{0..5}` Derivation 10 with factored `init_i` vs `k_1, k_2`. |
| **`CFS-S07`** | `RecordConstructionWitnessInput.content_kind == "contract"` + `NonVacuityDefect` | Enforces `NonVacuous(p')` & contrast sensitivity on $D_C$ contract constructions (`Suite W6` Attack E). |
| **`CFS-S08`** | `GradedStandardFS` (`require_full_coverage`) + `FSAssessment.uncovered_measure_fraction` + `CheckSupportInput` | Reports `(FS)` uncovered measure; Clingo runs `(H1)–(H3)` theorem guard before hitting-set dualization (`Suite W4`). |
| **`CFS-S09`** | `SelectionThetaRecord.time_index` when `feedback_reactive=True` + `TrajectoryBoundT2.reactive_step_index` + `DeploymentRecord.domain_nonempty` | Enforces `g[Z]` domain on `(I2)`, `dom T != empty` on `(CT1/2)`, $\Lambda \ge 0$ & $0^0=1$ on `(T2)`, and reactive $D^{(n)}$ (`Suite W6`). |
| **`CFS-S10`** | `CandidateAccountIR` & `check_account` separate `(F2)+τ` from power-set `(F1)` & `(FS)` | Suite `W4` verifies `Theorem CA-2` separation witness against SCM causal abstraction. |
| **`CFS-S11`** | Closed 7-sort `PortSort` + `RelationSpec` (`ExtRel`, `SymFiniteRel`, `SMTRel`, `FullRel`) + `AlgebraicReparamDecl` | Compiles Derivation 10 `BitVec(6)` & Part VII `QF_LIA` / `QF_LRA` / `QF_NRA` (`Suite W1`, `W5`). |
| **`CFS-S12`** | `CheckAccountInput` timeout budgets (`3000 ms` / `5000 ms` defaults) + `TimeoutDiagnostic` | Stage 2 `G_Γ` cluster decomposition, no `E`-only separator shortcut (`Theorem C-2`), joint `tw(D ∪ E ∪ π)` FPT bounds (`Theorem C-3`). |
