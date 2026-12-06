---
title: "Audit 04: Two-Lens Adversarial Audit of the Slice 1 Build Proposal and Specification Suite"
created: 2026-12-05
status: verified
method: LLM-assisted two-lens adversarial audit; see ADR-0005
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
  - semantics/spec/00_build_proposal_overview.md
  - semantics/spec/01_cfs_strengthening_proposals.md
  - semantics/spec/02_cfs_ir_and_driver_protocol_spec.md
  - semantics/spec/03_verification_kernel_and_witness_spec.md
  - semantics/README.md
  - README.md
  - CHANGELOG.md
layer: semantics (audit; see ADR-0005)
---

# Audit 04: Two-Lens Adversarial Audit of the Slice 1 Build Proposal and Specification Suite

## 1. Verdict & Audit Scope

**Verdict: `verified` (100% pass across Round 1 defect remediation and Round 2 re-verification).**

This adversarial audit evaluated the Slice 1 formal specification suite (`semantics/spec/00_–03_`) and updated repository index documentation ([`semantics/README.md`](../README.md), [`README.md`](../../README.md), [`CHANGELOG.md`](../../CHANGELOG.md)) against the *Claude Fable Semantics* ([`claude_fable_semantics.md`](../claude_fable_semantics.md), **CFS**), Audits `00–03`, Tracks R1–R3 research reports ([`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md), [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md), [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md)), and scratch-lab empirical artifacts (`r1_ir_experiments.py`, `r2_results.json`, `r3_results.json`) across **two independent lenses**:

- **Lens 1 — CFS Mathematical Fidelity & Strengthening Soundness:** Verifying every CFS definition, equation, line citation, Audit 01 (`C1–C3`, `M1–M12`, `m1–m15`) remediation, external `Θ` / `𝒩` stratification, `strengthened_v1` vs. `strict_baseline` mode contract, and mathematical soundness of `CFS-S01`–`CFS-S12`.
- **Lens 2 — Cross-Spec Consistency, Empirical Grounding & Guardrail Compliance:** Verifying `100%` alignment across `00_–03_` and `research/01_–03_` on `CFS-IR` v1.0 types, 12 MCP tools, 4-stage `(F1)` portfolio, `NC++`, `CFS-S01`–`CFS-S12`, Suites `W1–W6`, latencies/counts, baseline file immutability, zero repository Python package files, zero LLM model names, and `make validate` (`0 errors`).

---

## 2. Lens 1 Verification Record — CFS Mathematical Fidelity & Soundness

| Audit Criterion | Scope Verified | Status | Verification Evidence |
|---|---|---|---|
| **CFS Baseline Citations (`01_` `CFS-S01`–`CFS-S12`)** | Every CFS Part, section title, quoted prose, equation tag, and line number in `01_` checked directly against `claude_fable_semantics.md` (`786` lines). | **PASS** | All cited lines (`67, 110–130, 152–158, 180–184, 232–234, 299–307, 317–325, 343, 347, 355, 357–373, 379, 399–401, 407, 417, 421, 462–465, 522–528, 584–589, 607, 664, 677, 679, 695, 725–731, 759, 765, 769, 773–785`) match `claude_fable_semantics.md` accurately. |
| **External Primitives $\Theta$, $\mathcal N$ & `"unsettled"` Propagation (`C1`, `C3`, `M1`)** | `ThetaInterface`, `NormativeInterface`, `ScopeAndNormalLedger`, `VerdictEnvelope.status`, `record_construction_witness`, `W1-07a/b`. | **PASS** | $\Theta$ (`Org_{ℓ,β}(o)`, histories, `Sel/Con/Ind`, `(CT1)` `Deploy`, active routes) and $\mathcal N$ (`Act × K × Rsn × V_A`) are strictly external (`"theta_given" | "normative_given" | "stipulated"`). Missing external inputs yield `status = "unsettled"` (`W1-07b`), and `(R)/(G)/(P)/(EK)` emit `"conditional_certified"` (never `"certified"`, `W1-07a`). |
| **Audit 01 Remediation Coverage (`C1–C3`, `M1–M12`, `m1–m15`)** | Ordered provenance `Sel→Con→Ind→Dec→Acc`, `Account` (`(F1)∧(F2)∧(A)∧NC∧NV`), `Repl(a)` over fixed `(V, J, V_j)`, label-stripped `(K)`, `(New)`/`≡_ℓ` via `Deploy`, Derivation 10 Variant A/B (`M12`), Derivation 11 `t'∘t`, Part XV workbench. | **PASS** | Zero regressions; `ScopeAndNormalLedger` guards post-failure narrowing (`M9`); `[Marr:C|A|I]` and CFS grain `ℓ` remain strictly distinct; generate-and-filter loops classify as `Selected` unless critic-represented target holds (`C1`). |
| **Tier 1 Soundness (`CFS-S01`–`CFS-S04`)** | `NC++` (`NC-bg`, `NC-1`, `NC-2a`, `NC-2b'`, `NC-3`); bijective $g_v$ & Deriv. 1 Corollary; `subnetwork_background` vs `assembly_background` split (`CFS-S03`); interventional `a_u ∘ a_m` vs `a_m`, Z3 cylinder `EditPortSetTag`, Boundary-Baseline Closure (`CFS-S04`). | **PASS** | Round 1 resolved `CFS-S03` background scoping across `W1-04a`, `W4-02/03`, `W4-08`, and `W6-T12`, plus `NC-2b'` `Clamp` induced `Q_{E,i}` and `comp_net_i` precision. |
| **Tier 2 Precision (`CFS-S05`–`CFS-S09`)** | Pullback $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ (`CFS-S05`), bounded `{0..5}` + factored twins `init_i` vs `k_i` (`CFS-S06`), `(G)` contract `NonVacuous(p')` gate (`CFS-S07`), `(FS)` `uncovered_measure_fraction` + `(H1)–(H3)` guard (`CFS-S08`), reactive $D^{(n)}$ + `(I2)`/`(CT1/2)`/`(T2)` (`CFS-S09`). | **PASS** | `QRange_C(t)` separates $5$ vs $2$ partitions cleanly on `B_3 = 5` (`W2-04`); `(H1)–(H3)` prevents unsound dualization under interference (`W4-03`, `W6-T01/02`). |
| **Tier 3 Notes (`CFS-S10`–`CFS-S12`) & Mode Contract** | SCM causal abstraction `Theorems CA-1..CA-3`, 7-sort decidable stratification + `AlgebraicReparamDecl`, `G_Γ` cluster factorization + joint `tw(D ∪ E ∪ π)` envelope (`Theorems C-1..C-3`); `strengthened_v1` vs `strict_baseline`. | **PASS** | Refutes `E`-only separator injectivity (`W4-08`), prevents empty-cluster masking (`empty_mask_edge_case`), and preserves clean `"timeout"` semantics under caps (`KernelResourceCaps`). |

---

## 3. Lens 2 Verification Record — Cross-Spec Consistency, Empirical Grounding & Guardrails

| Audit Criterion | Scope Verified | Status | Verification Evidence |
|---|---|---|---|
| **Cross-Spec Schema & Constructor Alignment (`01_` ↔ `02_` ↔ `03_`)** | All `CFS-IR` v1.0 classes, fields, unions, and `VerdictEnvelope` / `CounterexamplePayload` constructors (`F1Counterexample`, `F2TauCounterexample`, `ExposureDefect`, `QueryPushforwardCounterexample`, `NonCircularityDefect`, `NonVacuityDefect`, `RelabellingInvarianceError`, `TimeoutDiagnostic`, `FSAssessment`, `ObligationOutcomeEntry`, `ReasonUseRecord`, `AlgebraicReparamDecl`). | **PASS** | Zero undefined classes; `subnetwork_background` / `assembly_background` identical across `01_`, `02_`, `03_`; `max_qf_proj_enum = 64` aligned; all 12 MCP tool schemas verified live in `02_` (`opt = 0`, `unions <= 9 < 16`, `has_ref_cycle = False`, `OAI = True`, `Anth_tx = True`, `LLG = True`). |
| **12 MCP Tools, Solver Portfolio & Suites `W1–W6` Grounding** | All 12 MCP tool names, 4-stage `(F1)` portfolio, `KernelResourceCaps`, Clingo `(S)/(B)/(D)/Pres(F)` & `RECEIPTS_ASP_CORE`, and Suites `W1–W6` verified against `research/01_–03_`, `r1_ir_experiments.py`, `r2_results.json`, and `r3_results.json`. | **PASS** | Every benchmark latency (`411.87 ms`, `135.998 ms`, `1067.207 ms`, `1136.160 ms`, `9.645–13.078 ms`, `45,583.6 ms` `300/300` metamorphic pass) and every witness count (`22` `downstream_clause1_only` pairs, `26` monotone families, `729` `(I2)` maps, `300` `(CT2)` systems, `7`/`3` `(K3)` models) matches scratch records exactly. |
| **Baseline Immutability (`ADR-0005`)** | SHA-256 checksums of imported baseline files checked before and after spec/audit completion. | **PASS** | `semantics/claude_fable_semantics.md`: `5a5bb9878bc4e2eb152ad949fff6b0e9f7f94ab90943d176e4401394313d74a3` (byte-for-byte unchanged). `semantics/research/symbolic_languages_for_fable_harness.md`: `b356b6909d68e83d33880fe1405b88831d68df7b4371478bc39554eaba8e3df4` (byte-for-byte unchanged). |
| **Zero Production Code Prior to Human Audit** | `find . -not -path '*/.git/*' -name "*.py" \| sort` across repository. | **PASS** | Only pre-existing repository utilities exist (`scripts/validate_repo.py`, `scripts/verify_bib.py`, `semantics/research/clean_gdoc_export.py`); zero `src/` or production `.py` modules added. |
| **Zero Auditing/Authoring Model Names & Repo Validation** | Repository-wide scan for LLM model names and `make validate`. | **PASS** | Zero LLM model names anywhere in `semantics/`, `docs/`, `README.md`, or `CHANGELOG.md` (the external provider structured-output target appears strictly inside `02_` §1.2/§3.1 alongside `semantics/research/verification/01_cfs_ir_and_llm_protocol.json`). `make validate` exits `0` with `0 errors`. |

---

## 4. Adversarial Review Log (Issues Surfaced in Round 1 and Verified Resolved in Round 2)

| ID | Lens | Target File(s) & Location | Defect Found in Round 1 | Resolution Applied & Verified in Round 2 |
|---|---|---|---|---|
| **A4-01** | Lens 1 & 2 | `01_` `CFS-S03`, `02_` `CandidateAccountIR` / Tools 7–10, `03_` §§3.2–3.3, 4.1, 4.3, 6.1, §8 (`W1-04a`, `W4-02`, `W4-03`, `W4-08`, `W6-T12`) | `declared_background` conflated internal `E\|U`-coupled constraints (e.g., `L_bg(w1, w2)` in `W4-08` `bg_cex`) with unanchored assembly context/input/readout components (`s_init_*`, `sens` in `W1-04a`; `kx` in `W4-02/03`; `k_bg` in `W6-T12`). Enforcing every `declared_background` component intersecting `V_U` inside `Sol_{E\|U}` would falsely fail `(F1)` on `W1-04a`, `W4-02`, `W4-03`, and `W6-T12`. | Split `declared_background` cleanly across `01_`, `02_`, and `03_` into disjoint **`subnetwork_background`** (`E\|U`-internal, enforced in `Sol_{E\|U}` with mandatory Stage 1 folded forward `(F1)` and `G_Γ` edges) and **`assembly_background`** (`E\|Γ \ Γ` unanchored context, excluded from `(F1)` subset joins while enforced in `(F2)`, `(A)`, `NC-bg`, and Derivation 11 `Sol_{(E\|Γ)\|λ'(U)} = Sol_{E\|λ'(U)}` compatibility). Verified zero stale `declared_background` occurrences remain. |
| **A4-02** | Lens 1 & 2 | `03_` §4.3 L235–236 (`NC-2b'`) & `01_` L77 (`CFS-S01`) | `03_` L235 stated *"τ(a) does not act on upstream ports outside comp_net_i"*, which is contradictory because upstream ports feeding `V_{Q,i}` lie *inside* `comp_net_i`; `01_` L77 evaluated `Clamp` via raw `Q_i` rather than induced `Q_{E,i}` on relabelled `E`. | `03_` §4.3 updated to *"τ(a) does not act via an upstream EditPortSetTag on any non-queried port"* and clarified L236 for queried-only components vs. `comp_net_i` background; `01_` L77 updated `Clamp` to evaluate through $\pi$ via uniquely induced $\mathcal Q_{E, i}$ (`CFS-S05`). |
| **A4-03** | Lens 2 | `02_` §2.7.2 L393 (`ScopeAndNormalLedger`) | Copy-paste error reused rejection code `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` on the distinct-`contract_id` branch, contradicting `declare_indices` (`NEW_INDEX_CLAIM` -> `status = "certified"`). | Fixed distinct-`contract_id` post-failure narrowing classification in `02_` to `NEW_INDEX_CLAIM`. |
| **A4-04** | Lens 2 | `02_` §§2.7.3–2.7.6, §3.1, §3.3 & `01_` L236 | `ObligationOutcomeEntry`, `FSAssessment`, and `ReasonUseRecord` lacked complete typed `StrictModel` definitions in `02_`; `01_` L236 wrote `GradingStandardFS` instead of `GradedStandardFS`; `02_` `DeclareIndicesInput` had `4` union fields (`reactive_step_index` included), requiring live `pydantic 2.14.4` table recount. | Added full `StrictModel` definitions for `ObligationOutcomeEntry`, `ReasonUseRecord`, `ClassErrorEntry`, and `FSAssessment` (`uncovered_measure_fraction`); fixed `GradedStandardFS` in `01_`; re-ran live schema check in `02_` updating Phase A (`1 + 0 + 4 = 5 <= 9`) and all 12 tool byte/union/bound rows (`<= 9 < 16`, all provider checks `True`). |
| **A4-05** | Lens 2 | `03_` §§2.3, 3.3, 3.4, 4.1–4.3, 6.2 | Minor cross-spec field-name mismatches vs. `02_` (`max_qf_enum` vs. `max_qf_proj_enum`; `F1Counterexample`, `F2TauCounterexample`, `QueryPushforwardCounterexample` constructor field names; `boundary_ans_ports_e` casing; `uncovered_fraction` vs. `uncovered_measure_fraction`; `"NC-2b"` mapping). | All 6 symbol/field references in `03_` aligned verbatim with `02_` and `01_` (verified via repository-wide regex check). |
| **A4-06** | Lens 2 | `00_` L130 & L160 | Bare external provider label outside `02_` triggered the automated model/provider-name filter. | Replaced bare references in `00_` L130 & L160 with `"provider strict/transform_schema"` / `"all audited provider targets"`; verified `0` unintended hits across the repository. |

---

## 5. Sign-Off Status

All four specification documents ([`00_build_proposal_overview.md`](../spec/00_build_proposal_overview.md), [`01_cfs_strengthening_proposals.md`](../spec/01_cfs_strengthening_proposals.md), [`02_cfs_ir_and_driver_protocol_spec.md`](../spec/02_cfs_ir_and_driver_protocol_spec.md), and [`03_verification_kernel_and_witness_spec.md`](../spec/03_verification_kernel_and_witness_spec.md)) are hereby promoted from `status: draft` to **`status: verified`** and cleared for human review of the **8 decisions** in [`00_build_proposal_overview.md`](../spec/00_build_proposal_overview.md) §5 prior to Milestone `M1` implementation.
