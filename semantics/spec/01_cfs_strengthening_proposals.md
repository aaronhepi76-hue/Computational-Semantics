---
title: "Spec 01: Canonical CFS Strengthening Proposals (CFS-S01 through CFS-S12)"
created: 2026-12-05
status: verified
method: >-
  LLM-assisted reconciliation and formal specification of candidate strengthenings
  to Claude Fable Semantics surfaced across Tracks R1–R3; see ADR-0005.
sources:
  - semantics/claude_fable_semantics.md
  - semantics/audit/00_audit_summary.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/03_repo_crosswalk.md
  - semantics/research/00_gaps_1_2_5_research_agenda.md
  - semantics/research/01_cfs_ir_and_llm_protocol.md
  - semantics/research/02_solver_algorithms_z3_clingo.md
  - semantics/research/03_witnesses_and_part_xv_workbench.md
  - docs/decisions/ADR-0005-semantics-and-harness-mission.md
layer: semantics (specification; see ADR-0005)
---

# Spec 01: Canonical CFS Strengthening Proposals (`CFS-S01` through `CFS-S12`)

> [!IMPORTANT]
> **Baseline Integrity (`ADR-0005`):** [`claude_fable_semantics.md`](../claude_fable_semantics.md) (**CFS**) remains the byte-for-byte unchanged versioned theoretical baseline. Nothing in this specification edits CFS in place. Every proposal below (`CFS-S01` through `CFS-S12`) is an explicit candidate amendment surfaced for **author review and approval**, paired with deterministic runtime mode semantics (`cfs_semantics_mode: "strengthened_v1" | "strict_baseline"`) in the Gap 1/2/5 symbolic harness (`02_cfs_ir_and_driver_protocol_spec.md`, `03_verification_kernel_and_witness_spec.md`).

---

## 1. Purpose and Tiering Criterion

Formalizing CFS Parts II–XVI into `CFS-IR` (`01_cfs_ir_and_llm_protocol.md`), `Z3 5.5.0` / `Clingo 5.8.3` decision algorithms (`02_solver_algorithms_z3_clingo.md`), and the Part XV refutation workbench (`03_witnesses_and_part_xv_workbench.md`) surfaced **18 track-level candidate findings** (`CS1–CS7`, `R2-S1–R2-S5`, and `S-NC1, S-D1, S-D11, S-D10, S-I2/S-CT2, S-AttE`). This specification reconciles and deduplicates all 18 findings into **12 canonical proposals (`CFS-S01`–`CFS-S12`)** organized into three tiers:

1. **Tier 1 — Soundness Fixes Backed by Z3 Counterexamples (`CFS-S01`–`CFS-S04`):** Cases where a literal, minimal formalization of CFS prose admits false positives, breaks equivalence-relation axioms, allows silent cross-component background leakage, or exhibits collider bias. Default mode `strengthened_v1` enforces the Tier 1 repair; `strict_baseline` preserves the unamended literal reading strictly for baseline comparison and Part XV hypothesis-sensitivity testing.
2. **Tier 2 — Precision Clarifications (`CFS-S05`–`CFS-S09`):** Cases where underspecified domain, measurability, coverage, factoring, or time-indexing boundaries admit degenerate edge cases or ambiguous harness behavior without falsifying core CFS theorems under their intended readings.
3. **Tier 3 — Literature & Complexity Notes (`CFS-S10`–`CFS-S12`):** Formal positioning against structural causal model (SCM) causal abstraction, explicit decidable-fragment stratification over CFS's general semantic domains, and exact worst-case / parameterized treewidth and cluster-factorization envelopes (refuting naive `E`-only separator-injectivity conjectures).

*(Throughout this document, CFS part–whole grain index $\ell$ is strictly distinct from Marr's levels of analysis `[Marr:C|A|I]`.)*

---

## 2. Deduplication & Traceability Matrix (`R1 + R2 + R3` $\to$ `CFS-S01..S12`)

| Canonical ID | Tier | Merged Track Findings | Audit Origin(s) | Primary CFS Locus (Part, Section, Lines) | Summary of Canonical Amendment / Note |
|---|---|---|---|---|---|
| **`CFS-S01`** | Tier 1 | `R2-S2` + `S-NC1` | `C2`, Attack A | Part V (*Non-circular dependence*, *What (E) excludes*, lines `325, 343`); Part XV (*Attack A*, line `664`) | Unified `NC++`: query-connected isolation (`NC-1`) visible across `E\|Γ` background (`NC-bg`), boundary-copy ban (`NC-2a`), non-clamping mediation (`NC-2b'`), and factor-internal block removal (`NC-3`). |
| **`CFS-S02`** | Tier 1 | `R2-S3` + `S-D1` | `M3`, `m8` | Part II (*Kinds are edit-signatures*, lines `152–158`); Part XVI (*Derivation 1 Corollary*, line `695`) | Explicit bijectivity of value maps $g_v: X_v \leftrightarrow X'_{f(v)}$ in `(K)`; add `Repl`/`PortSet` target alignment, $\partial\lambda(k)=V_j$, and full domain bijection to Derivation 1 Corollary. |
| **`CFS-S03`** | Tier 1 | `R2-S1` + `S-D11` | `M11`, `m10` | Part IV (lines `232–234`); Part V (lines `299–307`); Part VI (line `379`); Part XVI (*Deriv. 11*, lines `773–785`) | Split `subnetwork_background` (`E\|U`-internal, Stage 1 forward `(F1)` + $W$-indep. caching) vs. `assembly_background` (`E\|Γ \ Γ` context at `(F2)`/`(A)`/`NC-bg`); add `λ≠∅`, bg-compatibility, and $(\tau\times\sigma)[C_D]\subseteq C_E$ to Derivation 11. |
| **`CFS-S04`** | Tier 1 | `CS2` + `CS3` + `CS4` + `R2-S5` (Part II/V) | `M4`, `M12`, `m1` | Part II (lines `119, 127, 133–142`); Part III (line `180`); Part V (line `325`) | Interventional masking ($a_u \circ a_m$ vs $a_m$) with single-port $a_u$ defeating XOR/collider bias; explicit `assigns(j, v)` via `Repl(a)={j}` cylinder sets; Boundary-Baseline Closure $(a,b)\in C \Rightarrow (1,b)\in C$. |
| **`CFS-S05`** | Tier 2 | `CS5` | `C2` | Part III (lines `180–184`); Part V (*Question fidelity*, `QRange`, lines `317–323, 347`) | Exact pullback factorization $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ (port-wise injectivity for raw projections) before reading $\mathcal Q$ on $E\|\Gamma$ through $\pi$ in `(A)` and `QRange_C(t)`. |
| **`CFS-S06`** | Tier 2 | `S-D10` | `m6`, `M3`, `m8` | Part XVI (*Derivation 10*, lines `759, 765, 769`) | Clarify bounded `{0..5}` line (no mod-6 wrap) with explicit `scope_exclusions` and factored continuity components $k_1, k_2$ separate from contingent `init_1, init_2`. |
| **`CFS-S07`** | Tier 2 | `S-AttE` | Attack E | Part X (*Origin*, lines `522–528`); Part XV (*Attack E*, line `677`); Part XVI (*Deriv. 5*, lines `725–731`) | Clarify that originative question-finding `(G)` over $D_C$ requires `NonVacuous(p')` and non-trivial contrast sensitivity in $\mathcal Q'$, blocking syntactic padding. |
| **`CFS-S08`** | Tier 2 | `CS6` + `R2-S5` (Part VI) | `M2`, `m3` | Part V (`(FS)`, lines `357–366`); Part VI (*Finite monotone* & *Block* thms, lines `399–401`); Part XV (line `679`) | Require explicit reporting of uncovered fraction $w(C\setminus\bigcup\mathcal K)/w(C)$ in `(FS)`; mandate explicit `(H1)–(H3)` theorem guard (`Γ` finite, `Γ ∈ S`, upward closure) before hitting-set dualization. |
| **`CFS-S09`** | Tier 2 | `CS7` + `S-I2/S-CT2` | `m4`, `m15` | Part V (`(FC)`, lines `367–373`); Part VII (`(I2)`, line `421`); Part VIII (`(T2)`, lines `462–465`); Part XII (`(CT1)/(CT2)`, lines `584–589, 607`); Part XV (line `679`) | Time-index reactive targets $D^{(n)}$ and $(\tau_n,\sigma_n)$ across `(FC)`/`(T2)`; restrict `(I2)` $\bar f$ to attainable $g[Z]\to Y'$; add $\operatorname{dom} T\neq\varnothing$ to `(CT1)/(CT2)` and $\Lambda\ge 0$ (with $0^0=1$) + triangle inequality to `(T2)`. |
| **`CFS-S10`** | Tier 3 | `R2-S4` (Causal Abstraction) | Audit 03 `C1` | Part 0 (*Grievance 5*, line `67`); Parts II, IV, V (`(F1)`, `(F2)`, `(FS)`, `(FC)`, lines `110–130, 232, 301–373`) | Literature & separation note (`Theorems CA-1, CA-2, CA-3`): conditional equivalence at `(F2)` vs strict separation at power-set `(F1)`, overlapping anchors, undirected cycles/$\varnothing$, and per-class `(FS)`. |
| **`CFS-S11`** | Tier 3 | `CS1` | `m2` | Part II (line `129`); Part V (line `365`); Part VI (line `407`); Part VII (`s = h cot θ`, line `417`) | Stratify semantic generality from decidable solver fragments (`Finite`, `QF_LIA`, `QF_LRA`, `QF_NRA`), requiring order-isomorphic algebraic reparameterization (`c = cot θ > 0`) or graded/external QE for transcendentals. |
| **`CFS-S12`** | Tier 3 | `R2-S4` (Treewidth / Clusters) | `m10`, Audit 03 `E1` | Part IV (line `232`); Part V (`(F1)`, lines `301–307, 355`) | Connected-cluster factorization inside $G_\Gamma$ (`Theorem 1` + empty-solution masking warning) and $\Sigma_2^P/\Pi_2^P$ + joint primal treewidth $\mathrm{tw}(D\cup E\cup \pi)$ envelope (`Theorems C-1, C-2, C-3`), refuting `E`-only separator injectivity. |

---

## 3. Tier 1 — Soundness Fixes Backed by Z3 Counterexamples

### `CFS-S01`: Unified `NC++` (`NonCircular` Structural Non-Restatement, Dummy-Port Immunity, and Background Visibility in `E|Γ`)

- **Merges:** Track R2 `R2-S2` + Track R3 `S-NC1` (also addresses Audit 01 `C2`, Part XV Attack A).
- **Target CFS Locus:**
  - **Part V — Account**, *"Non-circular dependence"* (line `325`) and *"What (E) excludes, and what it does not"* (line `343`);
  - **Part XV — What defeats this class**, *"Attack A — Sufficiency"* (line `664`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `325`: *"The answer follows by evaluating \(E|\Gamma\) under its independent boundary conditions. The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named 'law' does not discharge this. There exists \((a,b)\in C\) that removes or replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and that does not itself set the queried port, under which the answer profile changes or ceases to be determined in the claimed way."*
  - Line `343`: *"\(p\) because \(p\) fails non-circular dependence. So does an account whose only substantive component restates the answer it was asked for, though overwriting that component would change the answer; packaging a genuine dependence that answers a different question beside it does not repair this (the bell does not explain the tide)."*
- **Proof & Z3 Witness Citation (`02_`, `03_`):**
  - [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md) §3.1–3.2 (**Theorem NC-1**, Z3-verified in `r2_rq22_rq23.py` and `r2_results.json` lines `446–501`): Formalizing only the existential block-removal clause (`BlockRemovalOnly`) returns false-positive `True` on: (1) zero-input `k_law(q) ≡ (q=1)` with `del_law` (`p_because_p_with_law_deletion`), (2) inert-port-padded `k_law(q, d) ≡ (q=1)` (`dummy_port_padded_p_because_p`), and (3) `"bell beside tide"` under both single-query deletion (`bell_beside_tide_single_with_del`) and joint-query `(q, bell)` intervention **without** deleting `k_tide` (`bell_beside_tide_joint_no_del`).
  - [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §6 & §7 (`S-NC1`, `r3_part15_workbench.py` & `r3_deriv10.py`): Attack A enumeration generates `Cand_1port_1_1` (passing `(F1) ∧ (F2) ∧ (A) ∧ Clause2 ∧ NonVacuous`) and `Cand_dummy_port_lump` (constant dummy port `de=0` defeating a naive syntactic *"component touches any non-queried port"* Clause 1 test), while Derivation 10 `S1_2comp_bg` shows that declared background components in `E|Γ` touching active ports (`sens` reading `p1[2], p2[2]`) must remain visible when tracing query-connected paths.
- **Proposed Amended Wording (`NC++`):**
  > **Non-circular dependence (`NC++`).** Evaluate $E|\Gamma$ across active commitments $\Gamma$ together with all declared background components (`subnetwork_background` $\cup$ `assembly_background`) held fixed in $E|\Gamma$ (`NC-bg`). For each independent query factor $(V_{\mathcal Q, i}, \mathcal Q_i)$ of $\mathcal Q$:
  > 1. **(`NC-1`) Query-Connected Subnetwork Isolation:** Let $\Gamma_{\mathcal Q, i} \subseteq \Gamma$ be the union of active commitments in the port-incidence connected component(s) of $E|\Gamma$ (including `subnetwork_background` and `assembly_background` edges) intersecting $V_{\mathcal Q, i}$. Commitments in $\Gamma \setminus \Gamma_{\mathcal Q, i}$ do not count toward non-circularity for $\mathcal Q_i$.
  > 2. **(`NC-2a`) No Unanalysed Boundary Copy:** $V_{\mathcal Q, i}$ is not read directly from an unanalysed boundary-copied port fixed by $\sigma(b)$.
  > 3. **(`NC-2b'`) Non-Clamping Structural Mediation (Dummy-Port Immune):** Let $\operatorname{Clamp}(\Gamma_{\mathcal Q, i}) = \{k \in \Gamma_{\mathcal Q, i} : \operatorname{Ans}_{E|\{k\}, i}(\tau(1), \sigma(b_0)) = \operatorname{Ans}_{p, i}(1, b_0)\}$, where $\operatorname{Ans}_{E|\{k\}, i}$ evaluates $\mathcal Q_i$ on $\operatorname{Sol}_{E|\{k\}}$ through $\pi$ via the uniquely induced query $\mathcal Q_{E, i}$ (`CFS-S05`), capturing all standalone answer-clamping components (including dummy-port-padded clamps). Require that (i) $\Gamma_{\mathcal Q, i}$ (via $E|\Gamma$) connects $V_{\mathcal Q, i}$ to at least one non-queried port whose projected value varies across $C$ under interventions in $C$, and (ii) there exists $(a, b) \in C$ with $(1, b) \in C$, where $\tau(a)$ neither sets $V_{\mathcal Q, i}$ nor acts solely by replacing/deleting components in $\operatorname{Clamp}(\Gamma_{\mathcal Q, i})$, such that $\operatorname{Ans}_{E|\Gamma, i}(\tau(a), \sigma(b)) \neq \operatorname{Ans}_{E|\Gamma, i}(\tau(1), \sigma(b))$.
  > 4. **(`NC-3`) Interventional Block-Removal Witness Inside $\Gamma_{\mathcal Q, i}$:** There exists $(a, b) \in C$ with $(1, b) \in C$ such that $\operatorname{Repl}(\tau(a)) \cap \Gamma_{\mathcal Q, i} \neq \varnothing$, $\tau(a)$ does not set $V_{\mathcal Q, i}$, and $\operatorname{Ans}_{E|\Gamma}(\tau(a), \sigma(b)) \neq \operatorname{Ans}_{E|\Gamma}(\tau(1), \sigma(b))$.
  >
  > Factor answers and the meaning of 'independent query factor' are fixed by rule `NC-F` in spec 03 §4.3.
- **Harness Mode Behavior:**
  - **`strengthened_v1` (default):** Executes full `NC++` (`NC-bg` + `NC-1` + `NC-2a` + `NC-2b'` + `NC-3`) on every query factor, rejecting all four pathologies in `Theorem NC-1` and `Cand_dummy_port_lump` with typed `NonCircularityDefect(failed_clause="NC-1"|"NC-2a"|"NC-2b"|"NC-3", factor_comps=..., clamping_comps=..., reason=...)` diagnostics (where `"NC-2b"` encodes `NC-2b'`) while certifying `S1_2comp_bg`, intervention-complete response tables, and Part VII `skew3`.
  - **`strict_baseline`:** Executes literal `NC-2a` + global Clause 2 (`NC-3` over $\Gamma$ without `NC-1` isolation or `NC-2b'` clamp filtering), emitting diagnostic warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` whenever `NC++` would fail.

---

### `CFS-S02`: Explicit Bijectivity of Value Maps $g_v$ in `(K)` and Derivation 1 Corollary Alignment

- **Merges:** Track R2 `R2-S3` + Track R3 `S-D1` (also addresses Audit 01 `M3`, `m8`).
- **Target CFS Locus:**
  - **Part II — Organizations and their changes**, *"Kinds are edit-signatures"* (lines `152–158`);
  - **Part XVI — Derivations**, *"1. Kind preservation is a theorem, not a condition — Corollary"* (line `695`);
  - **Part XV — What defeats this class**, *"A mathematical error"* (line `679`, listing Derivation 1).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `152`: *"Components \(j\) on \(C\) and \(j'\) on \(C'\) are **of one kind across \(\alpha\)** when some bijection \(f\) of their footprints, with value translations, makes \(\alpha\) match their edits and their signatures: an edit replaces \(j\) exactly when its image replaces \(j'\), an edit sets a port of \(j\) to given values exactly when its image sets the corresponding port to the corresponding values, and \(f[L_j(a,b)]=L_{j'}(\alpha(a,b))\) for every \((a,b)\in C\)."*
  - Line `695`: *"When an anchor is a single component, \(\phi_k\) is a port-by-port bijection, and the translation of \(C\) is one-to-one and respects its structure, (F1) makes \(k\) and its anchor of one kind across that translation (Part II)."*
- **Proof & Z3 Witness Citation (`02_`, `03_`):**
  - [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md) §4.1 (**Theorem K-1**, `r2_rq22_rq23.py`): If value translations $g_v: X_v \to X'_{f(v)}$ are not bijections, symmetry of $\sim_{(K)}$ fails ($V_j=\{v\}, X_v=\{0,1\}, L_j=\{0,1\}$ vs. $V'_{j'}=\{v'\}, X'_{v'}=\{a\}, L'_{j'}=\{a\}$, and even $|X_v|=3 \to |X'_{v'}|=2$ with pairs $\{0,1\},\{1,2\} \mapsto \{a,b\}$), contradicting line `158` (*"A kind is an equivalence class of components under this relation"*).
  - [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §5 row 9 & §7 (`S-D1`, `r3_part15_workbench.py` witness `t09_deriv1`): Z3 constructs a minimal 1-port witness where `(F1)`, single-component anchoring $\lambda(k)=\{j\}$, $\partial\lambda(k)=V_j$, port-by-port bijection $\phi_k$, and `(1, composition, PortSet)` correspondence $\alpha=(\tau,\sigma)$ all hold—yet `(K)` fails because an edit $a$ performs a no-op replacement on $j$ ($j \in \operatorname{Repl}(a)$ with $L_j(a,b)=L_j(1,b)$) while $k \notin \operatorname{Repl}(\tau(a))$, or `PortSet` target sets diverge outside realized solutions, or $\phi_k$ is non-bijective on the full domain $X_v \leftrightarrow X'_{f(v)}$.
- **Proposed Amended Wording:**
  - **Part II (lines `152–155`):** Amend to: *"Components \(j\) on \(C\) and \(j'\) on \(C'\) are **of one kind across \(\alpha\)** when some bijection \(f: V_j \leftrightarrow V'_{j'}\) of their footprints together with **value bijections** \(g_v: X_v \leftrightarrow X'_{f(v)}\) for every \(v \in V_j\) (inducing the product bijection \(f_g: \prod_{v\in V_j} X_v \leftrightarrow \prod_{w\in V'_{j'}} X'_w\)) makes \(\alpha\) match their edits and their signatures: an edit replaces \(j\) exactly when its image replaces \(j'\), an edit sets a port \(v \in V_j\) to target set \(S_v \subseteq X_v\) exactly when its image sets \(f(v)\) to \(g_v[S_v]\), and \(f_g[L_j(a,b)] = L_{j'}(\alpha(a,b))\) for every \((a,b) \in C\)."*
  - **Part XVI Derivation 1 Corollary (line `695`):** Amend hypotheses to: *"When an anchor \(\lambda(k)=\{j\}\) is a single component with \(\partial\lambda(k)=V_j\), \(\phi_k\) induces bijections on both footprints \(V_j \leftrightarrow V_k\) and full value domains \(X_v \leftrightarrow X'_{f(v)}\), and the translation \(\alpha=(\tau,\sigma)\) of \(C\) is one-to-one onto \(C'\), preserves the identity, composition, component replacement (\(j\in\operatorname{Repl}(a)\iff k\in\operatorname{Repl}(\tau(a))\)), and port-setting edits with matching translated target sets, then (F1) makes \(k\) and its anchor of one kind across that translation (Part II)."*
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** Label-stripped `(K)` correspondence solver (`strip_labels` + 1-WL + `(f, g_v)`-first pruning) strictly requires bijective $g_v: X_v \leftrightarrow X'_{f(v)}$ and checks `Repl` / `PortSet` target alignment; Derivation 1 Corollary verifier checks all amended hypotheses before certifying `(K)` from `(F1)`.
  - **`strict_baseline`:** Preserves a test toggle allowing non-bijective $g_v$ / unaligned `Repl` in Part XV hypothesis-drop workbench checks (exposing `Theorem K-1` symmetry failure and `t09_deriv1`), while defaulting `(K)` correspondence checks in normal harness runs to bijective `g_v` with an explicit warning flag if disabled.

---

### `CFS-S03`: Declared-Background Semantics in `E|U` / `E|W` and Derivation 11 Compatibility Hypotheses

- **Merges:** Track R2 `R2-S1` + Track R3 `S-D11` (also addresses Audit 01 `M11`, `m10`).
- **Target CFS Locus:**
  - **Part IV — Layers, transports, and provenance**, *"Transports"* and *"Composition"* (lines `232–234`);
  - **Part V — Account**, intro and *"Component fidelity"* (lines `299–307`);
  - **Part VI — Work, support, and interference**, intro (line `379`);
  - **Part XVI — Derivations**, *"11. Faithful transports compose"* (lines `773–785`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Lines `299, 307`: *"Write \(E|\Gamma\) for \(E\) restricted to the components in \(\Gamma\), with any declared background held fixed."* ... *"For a single component \(k\) the right-hand side is its own relation, \(L_k(\tau(a),\sigma(b))\)."*
  - Line `379`: *"For \(W\subseteq\Gamma\), let \(E|W\) retain the commitments in \(W\) with the named background fixed..."*
  - Line `775`: *"If \(t:D\to E\) is faithful on \(C\) with active components \(\Gamma\), and \(t':E|\Gamma\to F\) is faithful on the translated contract \((\tau\times\sigma)[C]\), then \(t'\circ t\) is faithful on \(C\)."*
- **Proof & Z3 Witness Citation (`02_`, `03_`):**
  - [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md) §2.2 & §5.1 (**Lemma 1**, **Lemma S-1**, Z3-verified `bg_cex` in `r2_solver_benchmarks.py`): When $E$ carries an internal **subnetwork background** constraint $L_{\text{bg}}(w_1, w_2) \equiv (w_1 = w_2)$ coupling $V_\Gamma = \{w_1, w_2\}$, singletons $k_1, k_2$ pass `(F1)` under line `307`'s $L_k$ RHS (and even if $L_{\text{bg}}$ is projected onto singletons!), yet $U = \{k_1, k_2\}$ fails **forward** `(F1)` (`u1=0, u2=1`), refuting singleton-to-subset forward reduction whenever `subnetwork_background` couples $V_\Gamma$. Conversely, when unanchored context/input/readout components (`init_pos_1`, `sens` in `W1-04a`, `kx` in `W4-02/W4-03`, `k_bg` in `W6-T12`) sit in **assembly background** ($E|\Gamma \setminus \Gamma$), forcing them into $\operatorname{Sol}_{E|U}$ would break forward `(F1)` on subnetworks $U \subsetneq \Gamma$ whose anchors omit those external inputs. Likewise, Part VI subset `(F1)` caching (`19.61x` speedup at $|\Gamma|=8$) is exact iff `subnetwork_background` is independent of $W \subseteq \Gamma$.
  - [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §5 row 12 & §7 (`S-D11`, `r3_part15_workbench.py` witness `t12_deriv11_and_bg`): Z3 constructs a 2-component witness where $t: D \to E$ satisfies `(F1)` on pure joins (without `assembly_background` `k_bg`) and `(F2)` on $E|\Gamma$ (with `k_bg`), and $t': E|\Gamma \to F$ satisfies `(F1)/(F2)` relative to $E|\Gamma$, yet $t' \circ t$ fails `(F1)` because `k_bg` constrained $\partial\lambda'(U)$ inside $E|\Gamma$ without being anchored in $\lambda(\lambda'(U))$. Empty anchors $\lambda'(m)=\varnothing$ or mismatched scopes $(\tau\times\sigma)[C_D]\not\subseteq C_E$ likewise violate composition.
- **Proposed Amended Wording:**
  - **Part V (lines `299–307`) & Part VI (line `379`):** Explicitly partition declared background into:
    1. **`subnetwork_background`** ($E|U$-internal constraints held fixed inside $\operatorname{Sol}_{E|U}$ for every nonempty $U \subseteq \Gamma$, such as $L_{\text{bg}}(w_1, w_2)$ in `bg_cex`): line `307`'s singleton RHS $L_k(\tau(a),\sigma(b))$ equals $\operatorname{Sol}_{E|\{k\}}$ only when no `subnetwork_background` constrains $V_k$; whenever `subnetwork_background` couples multiple active components, forward `(F1)` must be verified across subsets $U$. In Part VI line `379`, state that `subnetwork_background` is fixed independently of $W \subseteq \Gamma$.
    2. **`assembly_background`** ($E|\Gamma \setminus \Gamma$ unanchored context/input/readout components fixed at the assembled $E|\Gamma$ level for `(F2)`, `(A)`, and `NC-bg`, such as `init_i`, `sens`, `kx`, and `k_bg` in `W1-04a`, `W4-02/W4-03`, and `W6-T12`): excluded from $\operatorname{Sol}_{E|U}$ in `(F1)` so unanchored contexts do not break subnetwork `(F1)`, while governed by Derivation 11 background compatibility during composition.
  - **Part XVI Derivation 11 (lines `775–783`):** Require explicitly: (i) nonempty active anchors ($\lambda(k) \neq \varnothing$, $\lambda'(m) \neq \varnothing$) with exposure completeness; (ii) **background compatibility**, i.e. $\operatorname{Sol}_{(E|\Gamma)|\lambda'(U)} = \operatorname{Sol}_{E|\lambda'(U)}$ on $\partial\lambda'(U)$ (no unanchored `assembly_background` component in $E|\Gamma$ introduces a constraint on $\partial\lambda'(U)$ absent from $E|\lambda'(U)$); and (iii) **scope inclusion** $(\tau \times \sigma)[C_D] \subseteq C_E$ for morphisms $(D, C_D) \to (E, C_E)$.
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** `CandidateAccountIR` carries disjoint `subnetwork_background: list[str]` and `assembly_background: list[str]`. `check_account` Stage 1 executes mandatory quantifier-free folded forward `(F1)` across all $U$ whenever `subnetwork_background` touches $V_\Gamma$ (excluding `assembly_background` from `(F1)` while including both in `(F2)`, `(A)`, and `NC-bg`); `compose_transports` enforces $\lambda \neq \varnothing$, background compatibility on $\partial\lambda'(U)$, and $(\tau \times \sigma)[C_D] \subseteq C_E$; `check_support` verifies $W$-independence of `subnetwork_background` before activating subset `(F1)` memoization.
  - **`strict_baseline`:** Evaluates literal line `307` singleton RHS (`L_k` without `subnetwork_background` on singletons) and allows evaluating `bg_cex` and unguarded `t12_deriv11_and_bg` directly to reproduce the forward/composition counterexamples in the Part XV workbench.

---

### `CFS-S04`: Interventional Role Masking, Explicit `assigns(j, v)` Cylinder Sets, and Boundary-Baseline Closure

- **Merges:** Track R1 `CS2` + `CS3` + `CS4` + Track R2 `R2-S5` (Part II/V boundary-baseline pairing) (also addresses Audit 01 `M4`, `M12`, `m1`).
- **Target CFS Locus:**
  - **Part II — Organizations and their changes**, *"Organizations"* (lines `119, 127`) and *"Roles are derived"* (lines `133–142`);
  - **Part III — Questions**, *"Contracts"* (line `180`);
  - **Part V — Account**, *"Non-circular dependence"* (line `325`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `127`: *"An edit that sets a port replaces the component assigning that port; it does not add an equation beside an incompatible one."*
  - Line `133`: *"A port \(v\) is an **input** under \(A\) when \(A\) contains an edit that sets \(v\) alone, replacing the component that assigns it."*
  - Lines `137–140`: *"some edit \(a_u\) in \(C\) that sets \(u\) changes the values \(w\) takes, \(\operatorname{proj}_w\operatorname{Sol}_D(a_u,b)\neq\operatorname{proj}_w\operatorname{Sol}_D(1,b)\); and \(C\) contains an edit that sets \(w\) without setting \(u\), and no such edit changes the values \(u\) takes. Where another port masks the dependence, as when \(w\) is the exclusive-or of \(u\) and \(u'\), make the first comparison with \(u'\) held at one of its values, provided the edits being compared leave the values \(u'\) takes unchanged."*
  - Line `180`: *"The **contract** \(C\subseteq A\times B\) is the set of admitted edit–boundary pairs the claim ranges over; it contains the baseline \((1,b_0)\)."*
- **Proof & Z3 Witness Citation (`01_`):**
  - [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md) §3.1–3.3 (**Exp 2 & Exp 3** in `r1_ir_experiments.py`):
    1. **Collider-Bias Counterexample (`CS3`):** On both the XOR gate ($w = u \oplus u'$) and the 4-port **Collider Trap** ($u, v$ independent inputs, $u' = u \oplus v$, $w = v$), observational solution slicing ($\operatorname{Sol}_D \cap \{z_m = c\}$) under the unchanged-marginal proviso produces false positives (`[('u','up'), ('up','u')]` on XOR; `[('up','u'), ('w','u')]` on Collider Trap via Berkson conditioning on $u'$ whose marginal stays $\{0,1\}$). Moreover, allowing multi-port edits $\{u, u'\}$ in unmasked Clause 1 falsely blames $u$ when $w$ depends only on $u'$. **Interventional edit conditioning** ($a_u \circ a_m$ vs. $a_m$ in $C$ with single-port $a_u$) achieves 100% exactness on both circuits (`[('w','u'), ('w','up')]` and `[]`).
    2. **Explicit `assigns(j, v)` Cylinder Semantics (`CS4`):** Because undirected footprints $V_j$ allow multiple components to share port $v$, *"the component that assigns $v$"* is formalized via single-component port-setting edits $\operatorname{Repl}(a)=\{j\}$ whose replaced relation $L_j(a, b)$ passes a Z3 pure cylinder check $\forall z \in \prod_{u\in V_j} X_u,\ z\in L_j(a,b)\iff z_v \in S_v$ (verified on Derivation 10 `displace_1_0` and `set_occ2_empty`).
    3. **Boundary-Baseline Pairing (`CS2` + `R2-S5`):** Part II (`IsDownstream`) and Part V (`NC-3` block removal) compare $(a, b) \in C$ against $(1, b)$, whereas Part III guarantees only $(1, b_0) \in C$.
- **Proposed Amended Wording:**
  - **Part II lines `127, 133` (`assigns` & cylinder rule):** Define `assigns(j, v)` explicitly via port-setting edits $a \in A$ with $\operatorname{Repl}(a) = \{j\}$ whose replaced relation $L_j(a, b)$ is a pure cylinder over $v$ (constraining $v \in S_v$ and leaving all $u \in V_j \setminus \{v\}$ unconstrained), or via an explicit declared assignment map when no port-setter for $v$ exists in $A$.
  - **Part II lines `137–140` (`IsDownstream` & interventional masking):** Require unmasked $a_u$ in Clause 1 to set **$u$ alone**; replace observational *"with $u'$ held at one of its values"* with **interventional conditioning**: *"there exist masking port(s) $M$ and a port-setting edit $a_m$ setting $M$ (without setting $u$ or $w$) such that $(a_m, b), (a_u \circ a_m, b) \in C$, where $a_u$ sets $u$ alone, and $\operatorname{proj}_w\operatorname{Sol}_D(a_u \circ a_m, b) \neq \operatorname{proj}_w\operatorname{Sol}_D(a_m, b)$ (or if solution slicing is used, restrict masking ports strictly to ports not downstream of $u$ or $w$)."*
  - **Part III line `180` & Part V line `325` (Boundary-Baseline Closure):** Require **Boundary-Baseline Closure** $(a, b) \in C \implies (1, b) \in C$ for all interventional/account contracts (or flag explicitly whenever $\operatorname{Sol}_D(1, b)$ is evaluated outside $C$).
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** `OrganizationIR` enforces Z3 cylinder checks on every `EditPortSetTag`; `pose_question` enforces $(a,b)\in C \implies (1,b)\in C$ on interventional/account contracts; `derive_roles` runs `masking_mode="interventional"` ($a_u \circ a_m$ vs. $a_m$, single-port $a_u$).
  - **`strict_baseline`:** Permits contracts lacking $(1, b)$ closure (reading `Sol_D(1, b)` with warning `NON_CONTRACT_BASELINE_READ`) and exposes `masking_mode="slice"` for baseline comparison (emitting `OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK` warning).

---

## 4. Tier 2 — Precision Clarifications

### `CFS-S05`: `(A)` & `QRange_C(t)` Pullback Factorization ($\ker \pi \subseteq \ker \psi_{\mathcal Q}$)

- **Source:** Track R1 `CS5` (also addresses Audit 01 `C2`).
- **Target CFS Locus:**
  - **Part III — Questions**, *"Contracts"* (lines `180–184`);
  - **Part V — Account**, *"Question fidelity"* (lines `317–323`) and *"What (E) excludes, and what it does not"* (`QRange_C(t)`, line `347`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Lines `319–323`: *"\(\operatorname{Ans}_{E|\Gamma}(\tau(a),\sigma(b))=\operatorname{Ans}_p(a,b)\tag{A}\). The query \(\mathcal Q\) is held fixed and read on \(E|\Gamma\) through \(\pi\); an account of a different query is not an account of this one."*
  - Line `347`: *"\(\operatorname{QRange}_C(t)=\{\mathcal Q:\text{(A) holds for }\mathcal Q\text{ on }C\}\)... (F1) and (F2) mention no query, so two faithful transports can differ in range, as a coarse model and a fine one do."*
- **Proof & Z3 Witness Citation (`01_`, `03_`):**
  - [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md) §4.2 (**Exp 4a, 4b, 4e** in `r1_ir_experiments.py`) & [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §3.1: When $X_E \neq X_D$ or $\pi$ coarsens ports (as in Part V's 3-component witness mapping $0,2 \mapsto a;\ 1 \mapsto b$), raw literal equality fails on relabelling while unchecked forward pushforward $\pi[\operatorname{Ans}_p]=\operatorname{Ans}_{E|\Gamma}$ would let a trivial constant map $\pi(u)=*$ satisfy `(A)` on fine queries. Testing all $B_3 = 5$ partitions of $\{0,1,2\}$ in `Exp 4a`, pullback factorization passes all 5 on $t_{\text{fine}}$ and **exactly 2** coarsening-measurable partitions (`{{0,2},{1}}`, `{{0,1,2}}`) on $t_{\text{coarse}}$, preserving strict inclusion $\operatorname{QRange}_{C_{\text{base}}}(t_{\text{coarse}}) \subsetneq \operatorname{QRange}_{C_{\text{base}}}(t_{\text{fine}})$.
- **Proposed Amended Wording:**
  - **Part V (lines `317–323`):** State explicitly: *"Let \(\psi_{\mathcal Q}: X_D \to Y_{\text{obs}}\) be the state observable or quotient partition evaluated by \(\mathcal Q\). Reading \(\mathcal Q\) on \(E|\Gamma\) through \(\pi\) is well-defined and satisfies (A) iff: (1) **Pullback factorization** \(\ker\pi \subseteq \ker\psi_{\mathcal Q}\) (\(\forall z,z'\in X_D,\ \pi(z)=\pi(z')\implies \psi_{\mathcal Q}(z)=\psi_{\mathcal Q}(z')\)), yielding a unique induced observable \(\psi_{\mathcal Q_E}\) on \(\pi[X_D]\) with \(\psi_{\mathcal Q}=\psi_{\mathcal Q_E}\circ\pi\) (port-wise injectivity of \(\pi\) on queried ports for raw-port projections); and (2) \(\operatorname{Ans}_{E|\Gamma}(\tau(a),\sigma(b)) = \operatorname{Ans}_p(a,b)\) under \(\mathcal Q_E\) for all \((a,b)\in C\)."*
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** `check_account` proves $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ in Z3 prior to checking `(A)` equality across $(a,b)\in C$, returning `QueryPushforwardCounterexample(defect_kind="factorization_collapse", z1_witness=..., z2_witness=..., pi_val=..., psi_z1=..., psi_z2=...)` on factorization failure.
  - **`strict_baseline`:** Evaluates `(A)` via explicit answer-value correspondence or raw port bijection, emitting a diagnostic warning whenever $\ker\pi \not\subseteq \ker\psi_{\mathcal Q}$ would collapse distinct fine-grained query answers.

---

### `CFS-S06`: Derivation 10 Factored Twin Continuity (`k_1, k_2` vs. `init_i`) and Bounded `{0..5}` `scope_exclusions`

- **Source:** Track R3 `S-D10` (also addresses Audit 01 `m6`, `M3`, `m8`).
- **Target CFS Locus:**
  - **Part XVI — Derivations**, *"10. A two-layer episode, in exact form"* (lines `759, 765, 769`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `759`: *"a line of six cells, numbered 0 to 5, watched over three steps; two things, each with a position and a velocity, the first starting at cell 1 and moving one cell a step, the second resting at cell 5; continuity components that carry each thing's position forward by its velocity; admitted edits: displace a thing, set a thing's velocity at a step, occlude a cell, swap the two identities, and their compositions."*
  - Line `769`: *"Within \(S_1\), the two persistence components are of one kind on the extended contract, which admits each edit addressed to one thing for the other as well..."*
- **Proof & Z3 Witness Citation (`03_`):**
  - [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §1, §2.1, §2.4, §7 (`r3_deriv10.py`):
    1. **Factored twins (`k_i` vs `init_i`):** Lumping contingent initial states `(p1[0]=1, v1[0]=1)` vs. `(p2[0]=5, v2[0]=0)` inside $L_{k_i}(1, b_0)$ under a single boundary $b_0$ breaks twin equivalence in Z3 (`K_lumped_twins_under_single_b0 = False`), whereas factoring initial-state assignment (`init_1, init_2`) from the symmetric continuity/persistence laws (`k_1, k_2`) restores exact `(K)` twin symmetry (`K_factored_twins = True`).
    2. **Bounded `{0..5}` line (`m6`):** Z3 verifies that bounded `{0..5}` with explicit `scope_exclusions` diverges concretely from hard-wall clamping and modulo-6 wraparound on `displace(1, 5)` and `displace(1, 0) ∘ set_vel(1, 0, -1)`.
- **Proposed Amended Wording:**
  - **Part XVI lines `759, 769`:** Clarify explicitly that (i) the six cells $\{0..5\}$ form a **bounded line** (no modulo-6 wraparound), with out-of-bounds transitions ($p_i[t]+v_i[t]\notin\{0..5\}$) listed under explicit `NonVacuous` `scope_exclusions`, and (ii) each thing's continuity/persistence component (`k_1, k_2`) models the symmetric inertial update law separate from contingent initial-state components (`init_1, init_2`) whenever evaluated under a single asymmetric baseline $b_0$.
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** Golden witness Suite `W1` uses the bounded `{0..5}` line, explicit `scope_exclusions`, and factored `init_i` + `k_i` (`K_factored_twins = True`).
  - **`strict_baseline`:** Runs the same bounded `{0..5}` `P` and documents `K_lumped_twins_under_single_b0 = False` as a regression/explanatory note if contingent initial states are fused into `k_1, k_2` under a single `b_0`.

---

### `CFS-S07`: Derivation 5 Originative Question-Finding `(G)` Requiring `NonVacuous` / Substantive Contrast Sensitivity on $D_C$

- **Source:** Track R3 `S-AttE` (also addresses Part XV Attack E).
- **Target CFS Locus:**
  - **Part X — Understanding, construction, and origin**, *"Origin"* (lines `522–528`);
  - **Part XV — What defeats this class**, *"Attack E — Question-finding"* (line `677`);
  - **Part XVI — Derivations**, *"5. Question-finding is representable"* (lines `725–731`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `525, 528`: *"\(\operatorname{Origin}_{\beta,\ell}(s,c,p,h,e)\iff\operatorname{Attempt}(s,c,p,h,e)\land\operatorname{New}(s,c,h,e)\land\operatorname{Build}_{\beta,\ell}(s,c,h,e)\tag{G}\). The content \(c\) may be an organization, a transport, or a contract. When it is a contract, the originative act is the finding of a question."*
  - Line `727–729`: *"A contract \(C\) is an organization (a set of edits with a query), and can be the content \(c\) in (G)... Give it ports (the edits and their boundaries), components (the closure conditions), and admitted edits (add or remove a change; alter \(\mathcal Q\)). It is then a \(D\) in the sense of (O)."*
- **Proof & Z3 Witness Citation (`03_`):**
  - [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §6 & §7 (`attack_BCDE_probes` in `r3_part15_workbench.py`): Genuine shifts such as $C_{\text{sens}} \to C_{\text{ext}}$ satisfy `(G)` via `New(D_C)` + `Build`. However, syntactic contract perturbations that merely append an unexercised or relabelling-only edit change $D_C$ under $\equiv_\ell$ without producing a non-vacuous question $p'$, creating an Attack E trivialization hazard unless gated by `NonVacuous` on the constructed question.
- **Proposed Amended Wording:**
  - **Part XVI Derivation 5 (lines `727–729`) & Part XV Attack E (line `677`):** Clarify that claiming `(G)` for a constructed contract/query content $c = (C', \mathcal Q')$ requires that the resulting question $p' = (D, C', b_0, \mathcal Q', O_{p'}, \rho_{p'})$ satisfy `NonVacuous(p')` (with substantive contrast sensitivity of $\mathcal Q'$ across $C'$, not merely relabelling-only or unexercised edits) and that `Attempt` deploys $c$ toward a genuine inquiry rather than vacuous syntactic padding.
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** `record_construction_witness` when `content_kind == "contract"` verifies `NonVacuous(p')` and non-degenerate contrast sensitivity of $\mathcal Q'$ across $C'$ before certifying `(G)`.
  - **`strict_baseline`:** Evaluates `(Attempt ∧ New ∧ Build)` on $D_C$ without gating on `NonVacuous(p')`, emitting `ATTACK_E_VACUOUS_CONTRACT_WARNING` when $p'$ fails `NonVacuous`.

---

### `CFS-S08`: `(FS)` Uncovered-Measure Reporting and Part VI 3-Hypothesis Monotone Theorem Guard

- **Merges:** Track R1 `CS6` + Track R2 `R2-S5` (Part VI) (also addresses Audit 01 `M2`, `m3`).
- **Target CFS Locus:**
  - **Part V — Account**, *"Fidelity at a standard"* (lines `357–366`, `(FS)` at line `362`);
  - **Part VI — Work, support, and interference**, *"Finite monotone theorem"* and *"Block theorem"* (lines `399–401`);
  - **Part XV — What defeats this class**, *"A mathematical error"* (line `679`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Lines `359–363`: *"A standard \((w,\mathcal K,\varepsilon)\) consists of a finite measure \(w\) on \(C\), a family \(\mathcal K\) of **contrast classes**, subsets of \(C\) each of positive measure, and a tolerance \(\varepsilon\ge0\). The transport meets it when \(\operatorname{Err}_w(t;K)=\frac{w(K\setminus\operatorname{Fid}(t))}{w(K)}\le\varepsilon\qquad\text{for every }K\in\mathcal K.\tag{FS}\)"*
  - Lines `399–401`: *"If \(\Gamma\) is finite, \(\mathsf S_{E,p}\) is upward closed, and \(\Gamma\in\mathsf S_{E,p}\), then..."*
- **Proof & Z3 Witness Citation (`01_`, `02_`, `03_`):**
  - [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md) §5 (`Exp 5`, `CS6`): `(FS)` allows $\bigcup \mathcal K \subsetneq C$ provided each $K \in \mathcal K$ has $w(K) > 0$; an unflagged omission $C \setminus \bigcup\mathcal K$ can conceal failing pairs while passing `(FS)` on $\mathcal K$.
  - [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md) §5.2 (`r2_rq24_rq25.py` `clingo_interference`) & [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §5 rows 1–2 (`r3_part15_workbench.py`): Exhaustive checks over 26 monotone families (`n=1..3`) + Z3 `n=4` confirm both Part VI theorems hold iff all three stated hypotheses hold; dropping upward closure (`S={{0},{0,1,2}}`) or $\Gamma \in \mathsf S_{E,p}$ (`S={{k1}}`) immediately breaks hitting-set dualization.
- **Proposed Amended Wording:**
  - **Part V (lines `359–365`):** Retain per-class `(FS)` verbatim and add: *"Whenever \(\bigcup \mathcal K \subsetneq C\), the scope record of a graded claim must explicitly declare the uncovered region \(C \setminus \bigcup \mathcal K\) and its relative measure \(w(C \setminus \bigcup \mathcal K)/w(C)\) (or declare \(\bigcup \mathcal K = C\) when full contract coverage is claimed)."*
  - **Part VI (lines `399–401`):** Add explicit operational guard note: *"Applying hitting-set dualization between \(\min\mathsf S_{E,p}\) and minimal critical blocks of \(\Gamma\) requires checking all three stated hypotheses—(H1) \(\Gamma\) finite, (H2) \(\Gamma \in \mathsf S_{E,p}\), and (H3) upward closure—before invoking the Finite Monotone or Block Theorems."*
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** `GradedStandardFS` / `FSAssessment` always computes and emits `uncovered_measure_fraction = w(C \ ⋃ K) / w(C)` and `uncovered_pairs` (with `require_full_coverage: bool`); `check_support` always executes the Clingo `(H1)–(H3)` theorem guard before hitting-set dualization, falling back to exact direct multi-shot enumeration whenever `(H1)–(H3)` fail.
  - **`strict_baseline`:** Evaluates per-class `(FS)` (emitting `uncovered_measure_fraction` as advisory metadata) and enforces the Part VI `(H1)–(H3)` guard identically (since CFS Part VI already states all three hypotheses; the guard prevents the Google Doc's omission `m3`).

---

### `CFS-S09`: Reactive `D^(n)` Time-Indexing in `(FC)`/`(T2)` and `(I2)`, `(CT1)/(CT2)`, `(T2)` Preconditions

- **Merges:** Track R1 `CS7` + Track R3 `S-I2/S-CT2` (also addresses Audit 01 `m4`, `m15`).
- **Target CFS Locus:**
  - **Part V — Account**, *"Graded composition"* (`(FC)`, lines `367–373`);
  - **Part VII — Exact constructions**, *"Identification"* (`(I2)`, line `421`);
  - **Part VIII — Transport results**, *"Approximate transport"* (`(T2)`, lines `462–465`);
  - **Part XII — The physical module**, *"Retained realization"* (`(CT1)`, line `584`), *"Retention fixed point"* (`(CT2)`, line `589`), *"Selection in the physical module"* (line `607`);
  - **Part XV — What defeats this class**, *"A mathematical error"* (line `679`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `421`: *"It is identified on every attainable \(y\) exactly when \(f=\bar f\circ g\) for some \(\bar f\) (I2)."*
  - Lines `462–465`: *"Let \(d\) be a metric on \(Z_E\), \(S\) and \(T\) next-step maps on \(Z_D\) and \(Z_E\) with \(T\) \(\Lambda\)-Lipschitz, and \(d(\pi(Sz),T(\pi z))\le\varepsilon\) for every \(z\). For trajectories \(z_{n+1}=Sz_n\) and \(y_{n+1}=Ty_n\), with errors \(e_n=d(\pi(z_n),y_n)\), \(e_n\le\Lambda^n e_0+\varepsilon\sum_{k<n}\Lambda^k\tag{T2}\)."*
  - Lines `584, 589`: `(CT1)` quantifies `\forall z \in \mathcal C\ \forall i \in \operatorname{dom} T`; `(CT2)` equates `\mathcal C \subseteq \Phi(\mathcal C)` with `RetReal`.
  - Line `607`: *"Where the target changes in response to the system's outputs... Fidelity claims then carry a time index..."*
- **Proof & Z3 Witness Citation (`01_`, `03_`):**
  - [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md) §5 & §7 (`CS7`): Multi-turn LLM/environment feedback modifies the target interactively (`feedback_reactive=True`), requiring time-indexed fidelity as mandated by Part XII line `607` (`m15`), whereas `(FC)` and `(T2)` write a static target $D / S$.
  - [`03_witnesses_and_part_xv_workbench.md`](../research/03_witnesses_and_part_xv_workbench.md) §5 rows 3, 6, 7 & §7 (`S-I2 / S-CT2`, `r3_part15_workbench.py`): (1) `t03_I2`: when $Z=\varnothing, Y'=\varnothing, Y\neq\varnothing$, no total $\bar f: Y\to Y'$ exists even though `(I2)` holds vacuously on attainable readings $g[Z]=\varnothing$; (2) `t07_CT2`: when $\operatorname{dom} T=\varnothing$, `RetReal` holds vacuously even on deadlocked states; (3) `t06_T2`: `(T2)` requires $\Lambda \ge 0$, metric triangle inequality on $d$, and convention $0^0=1$ at $n=0$.
- **Proposed Amended Wording:**
  - **Part VII `(I2)` (line `421`):** Specify $\bar f: g[Z] \to Y'$ over attainable readings $g[Z] \subseteq Y$ (or require $Z \neq \varnothing$).
  - **Part VIII `(T2)` (lines `462–465`) & Part V `(FC)` (lines `367–373`):** State $\Lambda \ge 0$ (with $0^0 := 1$) and triangle inequality on $d$ explicitly. Add reactive-target clause matching Part XII line `607`: *"When the target responds to the system's outputs over discrete steps \(n\), parameterize the target sequence as \(D^{(n)}\) (next-step maps \(S_n\)), contracts \(C^{(n)}\), and step couplings \((\tau_n, \sigma_n)\); `(FC)` and `(T2)` index \(\operatorname{Fid}_n(t_n)\), \(d_n\), \(\Lambda_n\), and \(\varepsilon_n\) per step."*
  - **Part XII `(CT1)/(CT2)` (lines `584, 589`):** Add nontriviality precondition $\operatorname{dom} T \neq \varnothing$ alongside $\operatorname{Exec} \neq \varnothing$.
- **Harness Mode Behavior:**
  - **`strengthened_v1`:** `SelectionThetaRecord` rejects missing `time_index` when `feedback_reactive=True`; `TrajectoryBoundT2` enforces $\Lambda \ge 0$ and supports step-indexed sequences $(\Lambda_n, \varepsilon_n, D^{(n)})$; `(I2)` evaluates $\bar f: g[Z] \to Y'$; `(CT1)/(CT2)` rejects $\operatorname{dom} T = \varnothing$ as vacuous.
  - **`strict_baseline`:** Evaluates static `(T2)` ($\Lambda \ge 0$ enforced mathematically) and emits warnings when `feedback_reactive=True` omits `time_index`, `Z = ∅` occurs under total-$Y$ `(I2)`, or `dom T = ∅`.

---

## 5. Tier 3 — Literature & Complexity Notes

### `CFS-S10`: Exact Comparison & `Theorem CA-2` / `CA-3` Strict Separation vs. Directed SCM Causal Abstraction

- **Source:** Track R2 `R2-S4` (Causal Abstraction component; resolves Audit 03 `C1`).
- **Target CFS Locus:**
  - **Part 0 — Read this first**, *"Grievances, anticipated — 5"* (line `67`: *"Whether the combination is new is a question about the literature"*);
  - **Parts II, IV, V** (`(O)`, Transports, `(F1)`, `(F2)`, `(FS)`, `(FC)`, lines `110–130, 232, 301–373`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `67` leaves literature comparison open without stating exact formal equivalences or separations against structural causal model (SCM) causal abstraction frameworks.
- **Proof & Z3 Witness Citation (`02_`):**
  - [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md) §2.4 (**Theorems CA-1, CA-2, CA-3**, Z3-verified `causal_abstraction_separation` in `r2_solver_benchmarks.py`):
    - **Theorem CA-1 (Conditional Global Equivalence at `(F2)`):** Under deterministic mechanisms with fixed exogenous contexts $\sigma(b)$ and surjective order-preserving $\tau$, `(F2)` matches exact $(\pi, \tau\times\sigma)$-transformation (Geiger et al. 2025 Def. 25).
    - **Theorem CA-2 (Strict Separation via Power-Set `(F1)` — Z3-Verified):** `build_finite_coupled_fail(3)` over $u \in \{0,1,2\}$ passes `(F2)` + $\tau$ homomorphism, exact $(\pi, \omega)$-transformation (Rubenstein et al. 2017; Beckers & Halpern 2019; Geiger et al. 2025), **and** all three singleton `(F1)` checks—yet **fails** `(F1)` on $\{k_0, k_1\}$ (`backward` at $w=0$). Whole-model causal abstraction lacks the subnetwork presheaf condition `(F1)` required for transport composition (Derivation 11).
    - **Theorem CA-3 (Reverse Orthogonality & Graded Scoring):** CFS natively supports undirected cyclic constraints and empty solutions $\operatorname{Sol}_D(a,b)=\varnothing$ disallowed by DAG/Markov-kernel abstractions (Rischel & Weichwald 2021), overlapping anchors $\lambda(k)$ (generalizing disjoint partitions $\Pi_{X_H}$), and per-contrast-class `(FS)` scoring (preventing aggregate IIA rare-class dilution).
- **Proposed Amended Wording (Literature Companion Note):**
  > **Literature Note (Part 0 Grievance 5 / Part V):** At the whole-model deterministic level, `(F2)` specializes to exact causal transformation when $\sigma(b)$ fixes exogenous contexts, $\tau$ is surjective, and anchors partition variables (`Theorem CA-1`). Strictly beyond existing SCM causal-abstraction definitions, CFS imposes power-set `(F1)` (`Theorem CA-2`, separating compositionality from whole-model exactness), overlapping anchors $\lambda(k)$, undirected cyclic and empty-solution presheaves (`Theorem CA-3`), and per-contrast-class `(FS)` bounds.
- **Harness Mode Behavior:**
  - **Both `strengthened_v1` and `strict_baseline`:** Identical. Golden witness Suite `W4` (`Theorem CA-2`) enforces that passing `(F2)` + singletons never bypasses multi-component `(F1)` checks.

---

### `CFS-S11`: Semantic Generality vs. Decidable Fragment Stratification (`Finite` / `QF_LIA` / `QF_LRA` / `QF_NRA`)

- **Source:** Track R1 `CS1` (also addresses Audit 01 `m2`).
- **Target CFS Locus:**
  - **Part II — Organizations** (line `129`: *"Values of ports may be paths, functions, fields, proofs or histories. Cyclic constraints are admitted."*), **Part V** (line `365`), **Part VI** (line `407`), **Part VII** (`s = h cot θ`, line `417`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `129` states full semantic generality without stratifying computable/decidable verification fragments; line `417` writes transcendental $s = h \cot \theta$ ($h > 0, 0 < \theta < \pi/2$).
- **Proof & Z3 Witness Citation (`01_`):**
  - [`01_cfs_ir_and_llm_protocol.md`](../research/01_cfs_ir_and_llm_protocol.md) §2.1–2.2 (**Exp 2** in `r1_ir_experiments.py`): `CFS-IR`'s 7-sort `PortSort` system (`BoolSort`, `EnumSort`, `IntRangeSort`, `FiniteSetSort(1..64)` $\to$ `z3.BitVecSort(N)`, `IntSort`, `RealSort`, `TupleSort`) and `SymFiniteRel` compile Derivation 10's $5.01 \times 10^{13}$-tuple sensor space in `411.87 ms`, while Part VII `s = h cot θ` executes cleanly in decidable `QF_NRA` (`nlsat`) once paired with the declared order-isomorphic algebraic reparameterization $c = \cot \theta > 0,\ s = h \cdot c$.
- **Proposed Amended Wording (Computable Fragment Note):**
  > **Computable Fragment Note (Parts II, V, VII):** General CFS definitions remain domain-unrestricted (line `129`). Every automated verification claim declares its decidable fragment (`Finite` [`Bool`/`Enum`/`IntRange`/`FiniteSet`], `QF_LIA`, `QF_LRA`, `QF_NRA`, or bounded `TupleSort`) and verifies domain nonemptiness $X_v \neq \varnothing$. Non-algebraic transcendental relations (e.g., $\cot\theta$ on $(0, \pi/2)$) require either a declared order-isomorphic algebraic reparameterization into `QF_NRA`, an `(FS)`/`(T2)` metric-modulus approximation, or explicit external proof/QE delegation.
- **Harness Mode Behavior:**
  - **Both `strengthened_v1` and `strict_baseline`:** `CFS-IR` validates the closed 7-sort `PortSort` algebra and `RelationSpec` (`ExtRel`, `SymFiniteRel`, `SMTRel`, `FullRel`), rejecting raw transcendentals unless accompanied by a declared `algebraic_reparameterization` (`QF_NRA`) or external/graded delegation tag.

---

### `CFS-S12`: Connected-Cluster Factorization in $G_\Gamma$ and Joint Primal Treewidth `tw(D ∪ E ∪ π)` Envelope

- **Source:** Track R2 `R2-S4` (Treewidth / Cluster component; resolves Audit 01 `m10`, Audit 03 `E1`).
- **Target CFS Locus:**
  - **Part IV — Transports** (line `232`: exposed ports $\partial\lambda(k)$, $\phi_U$);
  - **Part V — Account**, *"Component fidelity"* (`(F1)`, lines `301–307`) and *"Why fidelity ranges over every grouping"* (line `355`).
- **Current Wording in `claude_fable_semantics.md`:**
  - Line `304` quantifies `(F1)` over all nonempty $U \subseteq \Gamma$ without stating connected-cluster decomposition or complexity/treewidth boundaries (whereas the Google Doc §3.3 asserted an unproved `E`-separator-injectivity shortcut flagged in Audit 01 `m10`).
- **Proof & Z3 Witness Citation (`02_`):**
  - [`02_solver_algorithms_z3_clingo.md`](../research/02_solver_algorithms_z3_clingo.md) §2.2 (**Theorem 1**, `empty_mask_edge_case`) and §6.1–6.3 (**Theorems C-1, C-2, C-3**, `r2_results.json` lines `946–992`):
    1. **Cluster Factorization & Empty-Solution Masking (`Theorem 1`):** Decomposing $\Gamma = C_1 \sqcup \dots \sqcup C_m$ into connected components of $G_\Gamma$ (edges for shared $V_k$, shared $\lambda(k)$, shared $V_{\lambda(k)}$, or shared `subnetwork_background` coupling) reduces `(F1)` exactly from $2^{|\Gamma|}-1$ subsets to $\sum_{r=1}^m (2^{|C_r|}-1)$ checks (`135.998 ms` at $|\Gamma|=10$ vs `TIMEOUT(>5043ms)`), **provided** subsets are checked within each cluster rather than across cluster unions (where $\varnothing \times P_{U_2} = \varnothing = \varnothing \times Q_{U_2}$ masks $U_2$'s failure).
    2. **Exact Complexity & Refutation of `E`-Separator Injectivity (`Theorems C-1, C-2, C-3`):** `(F1)` refutation is **$\Sigma_2^P$-complete** (deciding `(F1)` is **$\Pi_2^P$-complete**). `Theorem C-2` (`separator_injectivity_refutation`) constructs a Z3-verified 2-bag tree in $E$ where every $\pi_w$ is the **identity bijection**, both local bags pass `(F1)`, yet $\{k_1, k_2\}$ fails backward `(F1)` via hidden shared anchor port $h \in \partial\lambda(k_1) \cap \partial\lambda(k_2)$. `Theorem C-3` shows `(F1)` remains co-NP-hard at $\mathrm{tw}(D)=0$ for unbounded $|\partial\lambda(U)|$, and is FPT in $(|\Gamma|, |C|, \mathrm{tw}(D \cup E \cup \pi), d)$ with double-exponential $2^{O(d^{w+1})}$ factor unless $|\partial\lambda(U)|$ is bounded or the **joint** separator over $G_{D \cup E \cup \pi}$ is injective.
- **Proposed Amended Wording (Complexity & Factorization Note):**
  > **Complexity & Factorization Note (Parts IV–V):** Under exposure completeness, `(F1)` factors over connected components $C_1, \dots, C_m$ of the dependency graph $G_\Gamma$ (including `subnetwork_background` coupling edges), requiring independent verification within each cluster $C_r$ (since empty solutions in one cluster mask failures in cluster-spanning unions). Deciding `(F1)` is $\Pi_2^P$-complete in general; local bag-to-global gluing holds only over tree decompositions of the **joint primal graph** $G_{D \cup E \cup \pi}$ with every cross-bag shared anchor port in the separator and joint separator injectivity.
- **Harness Mode Behavior:**
  - **Both `strengthened_v1` and `strict_baseline`:** Stage 2 of the 4-stage `(F1)` portfolio decomposes $G_\Gamma$ into connected clusters and sweeps each cluster independently (never relying on cluster-spanning unions or the refuted `E`-only separator-injectivity shortcut), returning `status: "timeout"` cleanly on configurable solver budget exhaustion (`3000 ms` per-call / `5000 ms` per-loop defaults).

---

## 6. Summary of Harness Mode Contract (`strengthened_v1` vs. `strict_baseline`)

Every `CandidateAccountIR` (`02_cfs_ir_and_driver_protocol_spec.md`) and verification kernel call (`03_verification_kernel_and_witness_spec.md`) carries an explicit mode selector `cfs_semantics_mode: Literal["strengthened_v1", "strict_baseline"]`:

| Proposal | `strengthened_v1` (Default) | `strict_baseline` (Research / Part XV Comparison) |
|---|---|---|
| `CFS-S01` | Full `NC++` (`NC-bg` + `NC-1` + `NC-2a` + `NC-2b'` + `NC-3`) | `NC-2a` + global Clause 2 `NC-3` (+ warning on clamp/disconnected loopholes) |
| `CFS-S02` | Bijective $g_v$, `Repl`/`PortSet` target alignment, full Deriv. 1 Corollary guard | Optional hypothesis-drop probe for `Theorem K-1` / `t09_deriv1` (+ warning) |
| `CFS-S03` | Splits `subnetwork_background` (folded forward `(F1)` + $W$-indep. caching) vs. `assembly_background` (at `(F2)`/`(A)`/`NC-bg`); Deriv. 11 $\lambda\neq\varnothing$ + bg-compat + scope inclusion | Literal line `307` singleton $L_k$; unguarded Deriv. 11 probe for `t12_deriv11_and_bg` / `bg_cex` |
| `CFS-S04` | Z3 cylinder `EditPortSetTag`; `(a,b)∈C => (1,b)∈C`; interventional masking $a_u \circ a_m$ vs $a_m$ (single-port $a_u$) | Non-contract `(1,b)` allowed w/ warning; observational `slice` selectable w/ collider warning |
| `CFS-S05` | Z3 $\ker\pi \subseteq \ker\psi_{\mathcal Q}$ pullback factorization gate for `(A)` & `QRange` | Direct answer-correspondence / port-bijection check (+ factorization warning) |
| `CFS-S06` | Bounded `{0..5}` + explicit `scope_exclusions` + factored `init_i` / `k_i` | Bounded `{0..5}`; flags `K_lumped_twins_under_single_b0 = False` if fused |
| `CFS-S07` | Contract `(G)` gated by `NonVacuous(p')` & contrast sensitivity | Literal `(Attempt ∧ New ∧ Build)` (+ Attack E trivial-mutation warning) |
| `CFS-S08` | Reports `(FS)` `uncovered_measure_fraction` + `require_full_coverage`; Part VI `(H1)–(H3)` guard | Reports `(FS)` `uncovered_measure_fraction` advisory; Part VI `(H1)–(H3)` guard enforced |
| `CFS-S09` | Reactive `D^(n)` time-indexing enforced; `(I2)` $g[Z]\to Y'$; `(CT1/2)` $\operatorname{dom} T\neq\varnothing$; `(T2)` $\Lambda\ge 0$ | Static `(T2)` ($\Lambda\ge 0$) + warnings on unindexed reactive feedback / `Z=∅` / `dom T=∅` |
| `CFS-S10`–`S12` | Shared across both modes (`Theorem CA-2` diagnostic, 7-sort fragment gate, exact `G_Γ` cluster decomposition, no `E`-only treewidth shortcut) | Shared across both modes |
