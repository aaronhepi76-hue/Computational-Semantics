---
title: "Track R2: Solver Algorithms, Parameterized Complexity, and CFS Strengthenings in Python + Z3 + Clingo"
created: 2026-12-05
status: verified
method: >-
  LLM-assisted formal analysis, theorem proving, counterexample construction,
  live solver benchmarking (Z3 5.5.0 and Clingo 5.8.3), and primary-literature
  verification; no model names or versions are recorded.
tools:
  - python 3.12.16
  - z3-solver 5.5.0.0 (Z3 5.5.0)
  - clingo 5.8.3
  - curl / Crossref / OpenAlex / arXiv APIs / google:browse
sources:
  - semantics/claude_fable_semantics.md
  - semantics/audit/00_audit_summary.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/02_citations_and_tool_claims.md
  - semantics/audit/03_repo_crosswalk.md
  - semantics/research/00_gaps_1_2_5_research_agenda.md
  - research_notes/Symbolic cognition across minds and machines/12_mechanistic_causal_abstraction.md
  - research_notes/Symbolic cognition across minds and machines/18_modularity_tests_dissociation_complexity.md
  - semantics/research/verification/02_solver_algorithms_z3_clingo.json
layer: semantics (Gap 2 & CFS strengthening research; see ADR-0005)
---

# Track R2: Solver Algorithms, Parameterized Complexity, and CFS Strengthenings in Python + Z3 + Clingo

## 1. Purpose, Scope, and Executive Verdict

Under [ADR-0005](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/docs/decisions/ADR-0005-semantics-and-harness-mission.md), this report executes **Track R2 (Gap 2 & CFS Strengthening)** of [`00_gaps_1_2_5_research_agenda.md`](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/research/00_gaps_1_2_5_research_agenda.md) across `RQ2.1`–`RQ2.5`. It pairs mathematical proofs and primary-source verification against [`claude_fable_semantics.md`](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/claude_fable_semantics.md) (**CFS**) with reproducible solver benchmarks in `python 3.12.16`, `z3-solver 5.5.0.0`, and `clingo 5.8.3` inside the scratch suite [`r2_solver_benchmarks.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py), [`r2_rq22_rq23.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py), and [`r2_rq24_rq25.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq24_rq25.py) (logged in [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json)). Consistent with [Audit 03](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/audit/03_repo_crosswalk.md), computational-level complexity (`[Marr:C]`) and solver algorithmics (`[Marr:A]`) are kept strictly distinct from CFS part–whole grain $\ell$.

### Headline Findings

1. **No single `(F1)` solver dominates across domains (`RQ2.1`):** Contrary to the Google Doc's suggestion in [`symbolic_languages_for_fable_harness.md`](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/research/symbolic_languages_for_fable_harness.md) §3, single-query selector folding $\exists(s, y)\,\forall z$ via `Tactic('qe')` fails by modular/Presburger blowup on finite arithmetic already at $|\Gamma| = 3$ (`TIMEOUT(>3006ms)`), and **both** selector-folded `MBQI` and selector-folded `qe` time out (`>3005ms`) on continuous `QF_LRA` chains at $|\Gamma| = 4$! By contrast, a **structure-aware hybrid portfolio**—connected-cluster decomposition (`135.998 ms` at $|\Gamma|=10$ vs `TIMEOUT(>5043ms)` unfactored), breadth-first small-subset `per_subset` checks (`103.111 ms` on failing `QF_LRA` at $|\Gamma|=10$), `MBQI` on coupled finite passing instances (`1067.207 ms` at $|\Gamma|=8$), and pure-conjunctive `Tactic('qe')` / Maximal-Grow `qe`-CEGAR on `QF_LRA`—wins across regimes.
2. **Power-set `(F1)` strictly separates CFS from SCM causal abstraction (`RQ2.1` / `Audit 03 C1`):** When deterministic components have unique solutions and no cross-component background exists, `(F2)` aligns with deterministic exact $(\tau,\omega)$-transformation [@geiger2025causala] (Def. 25)—modulo $\omega$ surjectivity, partial monoid $\tau$, separated boundaries $\sigma$, and overlapping anchors $\lambda(k)$ vs. disjoint partition cells $\Pi_{X_H}$. Crucially, **Theorem CA-2** exhibits a Z3-verified finite witness that satisfies `(F2)+τ`, exact transformation [@rubenstein2017causal; @beckers2019abstracting; @geiger2025causala], and all singleton `(F1)` checks while **failing** `(F1)` on $\{k_0, k_1\}$, establishing why CFS Part 0 Grievance 5 and Derivation 11 compositionality do not reduce to causal abstraction. Conversely, CFS admits cyclic multi-port relations and empty solution sets $\operatorname{Sol}_D(a,b)=\varnothing$ where DAG/Markov-kernel frameworks [@rischel2021compositional] cannot natively apply (**Theorem CA-3**).
3. **Block removal alone fails against `"p because p"`, dummy-port padding, and `"bell beside tide"` (`RQ2.2`):** **Theorem NC-1** proves and Z3 verifies that Part V's existential block-removal clause alone returns `True` on zero-input `"law"` clamping (`p_because_p_with_law_deletion`), dummy-port-padded clamps (`dummy_port_padded_p_because_p`), and disconnected `"bell beside tide"` mechanisms (both single-query with deletion and joint-query without deletion). Our strengthened **`NC+`** rule (`NC-1` query-connected isolation, `NC-2a/b'` structural non-restatement, `NC-3` block removal inside $\Gamma_{\mathcal{Q}}$) rejects all circular cases while accepting genuine intervention-complete response tables.
4. **Label-stripped `(K)` requires bijective $g_v$ and relation-multiset-pruned `(f, g)`-first search (`RQ2.3`):** **Theorem K-1** proves non-bijective $g_v$ breaks symmetry of `(K)`-equivalence; replacing edit-first backtracking with relation-multiset-pruned $(f, g_v)$-first + 1-WL $(\alpha_A, \alpha_B)$ search solves Derivation 10 twins (`2.127–7.657 ms`) and synthetic $|J|=10, |C|=20$ benchmarks (`9.645 ms` matching, `13.078 ms` non-matching vs. factorial $19!$ naive blowup), while $\equiv_\ell$ strictly rejects coarsenings, boundary shifts, and grain changes.
5. **Part VI caching + Clingo 5.8.3 upward-closure guard + bounded-polarity open-world receipts (`RQ2.4`):** Memoizing subset `(F1)` verdicts under fixed background eliminates **79.5%–95.1%** of Z3 `(F1)` calls (**4.73x–19.61x** speedup at $|\Gamma|=4..8$). Clingo 5.8.3 multi-shot `#external`/`#project` verifies hitting-set duality under monotone routes and trips the 3-hypothesis theorem guard (`Γ` finite, `Γ ∈ S`, upward closure) under interference; bounded-polarity `lit(pos/neg, Claim)` ASP avoids grounding recursion while enforcing open-world missing evidence, test-vs-derivation disjointness, independent reliability leaves, `(K2)` retraction without falsification, and `(K3)` disjunctive blame.
6. **Exact $\Sigma_2^P / \Pi_2^P$ complexity and refutation of the Google Doc's separator-injectivity conjecture (`RQ2.5`):** Refuting `(F1)` is **$\Sigma_2^P$-complete** (deciding `(F1)` is **$\Pi_2^P$-complete**), even at $|\Gamma|=1, |C|=1, d=2$. **Theorem C-2** constructs an explicit Z3-verified counterexample where every $\pi_w$ is the **identity bijection** on $E$'s ports (including separator $\{w\}$) and every bag passes `(F1)`, yet $\{k_1, k_2\}$ fails backward `(F1)` across a shared hidden anchor port $h$. **Theorem C-3** proves `(F1)` is co-NP-hard already at $\mathrm{tw}(D)=0$ when $|\partial\lambda(U)|$ is unbounded and identifies the exact FPT envelope in $(|\Gamma|, \mathrm{tw}(D \cup E \cup \pi), d)$ along with the $\forall\exists$ double-exponential subset-determinization tower.

---

## 2. RQ2.1 — `(F1)`, `(F2)` + `τ`, Factorization Lemmas, Z3 Algorithms, and SCM Separations

### 2.1 Formal Encoding of `(F1)`, `(F2)` + `τ`, and Exposure Completeness

Let $D = (V_D, (X_v)_{v \in V_D}, J_D, B_D, A_D, L)$ and $E = (V_E, (X'_w)_{w \in V_E}, J_E, B_E, A_E, L')$ be organizations with nonempty domains $X_v, X'_w \neq \varnothing$, active components $\Gamma \subseteq J_E$, and transport $t = (\pi, \tau, \sigma, \lambda, (\phi_k)_{k \in \Gamma})$ over contract $C \subseteq A_D \times B_D$. Following CFS Part IV (`Transports`):
- **Exposure completeness** (`check_exposure_completeness`, [`F1Problem`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L32-L71)): for every $k \in \Gamma$ and $w \in V_k$, the source port set $\operatorname{src}(w) \subseteq V_D$ read by $\pi_w$ satisfies $\operatorname{src}(w) \subseteq \partial\lambda(k)$, and every port shared between $\lambda(k)$ and $J_D \setminus \lambda(k)$ lies in $\partial\lambda(k)$.
- **Subset `(F1)`** ([`check_f1_single_subset`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L152-L212)): for every nonempty $U \subseteq \Gamma$ and $(a, b) \in C$,
  $$P_U(a,b) := \phi_U\bigl[\operatorname{proj}_{\partial\lambda(U)} \operatorname{Sol}_{\lambda(U)}(a,b)\bigr] \;=\; \operatorname{Sol}_{E|U}(\tau(a),\sigma(b)) =: Q_U(a,b).$$
- **Global `(F2)` + partial monoid homomorphism `τ`** ([`check_f2_and_tau`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L571-L629)):
  1. $\tau(1_D) = 1_E$, and whenever $a_2, a_1, a_2 a_1 \in A_C$, $\tau(a_2)\tau(a_1)$ is defined in $A_E$ and equals $\tau(a_2 a_1)$ (CFS Part V & Audit 01 `M8`);
  2. $\pi[\operatorname{Sol}_D(a, b)] = \operatorname{Sol}_{E|\Gamma}(\tau(a), \sigma(b))$ for every $(a, b) \in C$ (tested via both quantifier-free forward refutation and `ForAll` backward liftability over all $V_D$, including unanchored $J_D \setminus \lambda(\Gamma)$).

### 2.2 Background-Aware Forward Inclusion & Anchor-Disjointness Factorization

**Lemma 1 (Background-Aware Singleton-to-Subset Forward Soundness).**
Fix $(a, b) \in C$ and $\varnothing \neq U \subseteq \Gamma$. Assume: (i) port-wise assembly ($\phi_U = (\pi_w)_{w \in V_U}$ with $\operatorname{src}(w) \subseteq \partial\lambda(k)$ for all $k \in U, w \in V_k$); (ii) `E|U` imposes no extra background constraint on $V_U$ beyond the join $\operatorname{Sol}_{E|U}(\tau(a),\sigma(b)) = \{y \in \prod_{w \in V_U} X'_w : \forall k \in U,\, y|_{V_k} \in L'_k(\tau(a),\sigma(b))\}$; and (iii) singleton forward inclusion $\phi_k[\operatorname{proj}_{\partial\lambda(k)} \operatorname{Sol}_{\lambda(k)}(a,b)] \subseteq L'_k(\tau(a),\sigma(b))$ holds for every $k \in U$. Then $P_U(a,b) \subseteq Q_U(a,b)$.

*Proof.* Let $z \in \operatorname{Sol}_{\lambda(U)}(a,b)$. For each $k \in U$, $\lambda(k) \subseteq \lambda(U)$, so $z|_{V_{\lambda(k)}} \in \operatorname{Sol}_{\lambda(k)}(a,b)$. Because $\operatorname{src}(w) \subseteq \partial\lambda(k)$ for each $w \in V_k$, restricting $\phi_U(z|_{\partial\lambda(U)})$ to $V_k$ equals $\phi_k(z|_{\partial\lambda(k)}) \in P_{\{k\}}(a,b) \subseteq L'_k(\tau(a),\sigma(b))$. By (ii), $\phi_U(z|_{\partial\lambda(U)}) \in \operatorname{Sol}_{E|U}(\tau(a),\sigma(b))$. $\square$

**Counterexample when Cross-Component Background Applies (`Audit 01 m10` — Z3-verified).**
CFS Part V (line 307) states *"For a single component $k$ the right-hand side is its own relation, $L_k(\tau(a), \sigma(b))$"*, yet Parts V–VI define $E|\Gamma$ and $E|W$ *"with any declared background held fixed."* In [`run_rq21`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L917-L950) (`bg_cex`), $D$ has independent binary ports $u_1, u_2 \in \{0,1\}$ with unconstrained $j_1, j_2$; $E$ has $k_1(w_1), k_2(w_2)$ unconstrained, identity $\pi(u_i)=w_i$, and a declared background constraint $L_{\text{bg}}(w_1, w_2) \equiv (w_1 = w_2)$. Singletons $k_1$ and $k_2$ both pass (`singleton_k1_pass = true`, `singleton_k2_pass = true`—and note that even if $L_{\text{bg}}$ is projected individually onto $\{w_1\}$ or $\{w_2\}$, $\operatorname{proj}_{w_i}(L_{\text{bg}}) = \{0,1\} = L'_{k_i}$, so singletons still pass!), whereas $U = \{k_1, k_2\}$ **fails forward inclusion** (`pair_k1_k2_pass = false`, `pair_fail_direction = "forward"`, witness `u1 = 0, u2 = 1`). Thus forward checks across all $U$ (via the single quantifier-free formula [`_check_all_forward_folded`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L264-L291)) remain mandatory whenever declared background interacts with $V_\Gamma$ (**Candidate Strengthening `R2-S1`**).

**Theorem 1 (Anchor-Disjointness Cluster Factorization & Empty-Solution Masking Edge Case).**
Let $G_\Gamma$ be the component dependency graph on $\Gamma$ with an edge $(k_1, k_2)$ whenever $V_{k_1} \cap V_{k_2} \neq \varnothing$, $\lambda(k_1) \cap \lambda(k_2) \neq \varnothing$, $V_{\lambda(k_1)} \cap V_{\lambda(k_2)} \neq \varnothing$, or a shared background constraint couples $V_{k_1}$ and $V_{k_2}$. Let $\Gamma = C_1 \sqcup \dots \sqcup C_m$ be the connected components (clusters) of $G_\Gamma$.
1. *(Cartesian Factorization)* For any nonempty $U \subseteq \Gamma$ decomposing as $U = \bigsqcup_{r \in R} U_r$ ($U_r = U \cap C_r \neq \varnothing$), $P_U(a,b) = \prod_{r \in R} P_{U_r}(a,b)$ and $Q_U(a,b) = \prod_{r \in R} Q_{U_r}(a,b)$ up to canonical port reordering.
2. *(Cluster Completeness)* `(F1)` holds for all $\varnothing \neq U \subseteq \Gamma$ **if and only if** `(F1)` holds for every $\varnothing \neq U_r \subseteq C_r$ within each cluster $C_r$, reducing worst-case checks from $2^{|\Gamma|}-1$ to $\sum_{r=1}^m (2^{|C_r|}-1)$.
3. *(Empty-Solution Masking Edge Case)* Testing only $U = \Gamma$ (or an arbitrary union $U_1 \sqcup U_2$) is **unsound** when one cluster has $\operatorname{Sol} = \varnothing$: if $P_{U_1} = Q_{U_1} = \varnothing$ while $P_{U_2} \neq Q_{U_2}$, then $P_{U_1 \sqcup U_2} = \varnothing \times P_{U_2} = \varnothing = \varnothing \times Q_{U_2} = Q_{U_1 \sqcup U_2}$, masking $U_2$'s failure.

*Proof.* Disjoint $V_{U_r}$ and disjoint $V_{\lambda(U_r)}$ (plus exposure completeness and no cross-cluster background) make both $\operatorname{Sol}_{\lambda(U)}$, $\phi_U$, and $\operatorname{Sol}_{E|U}$ factor as Cartesian products across $r \in R$. If every $P_{U_r} = Q_{U_r}$, then $\prod_r P_{U_r} = \prod_r Q_{U_r}$ (even if some factor is $\varnothing$); conversely, any failing $U_r \subseteq C_r$ is itself a nonempty subset of $\Gamma$. For (3), `r2_solver_benchmarks.py` (`empty_mask_edge_case`, [`run_rq21`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L952-L985)) verifies `clusters = [["k1"], ["k2"]]`, `k1_pass = true` ($\varnothing=\varnothing$), `k2_pass = false` (`backward`, `w2 = 1`), yet `k1_k2_union_masks_failure = true`. $\square$

### 2.3 Three Exact `(F1)` Algorithms in Z3 5.5.0 Across $|\Gamma| \in \{2, 3, 4, 6, 8, 10\}$

We implemented and cross-checked three exact `(F1)` algorithms in Z3 `5.5.0` [@demoura2008z3] inside [`r2_solver_benchmarks.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py) (with `3000 ms` per-call and `5000 ms` per-loop budgets, plus exact cardinality-minimal counterexample extraction [`extract_minimal_failing_subset`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L294-L317)):
1. **`per_subset`** ([`alg_per_subset`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L215-L261)): enumerates $\varnothing \neq U \subseteq \Gamma$ in increasing cardinality (raw $2^{|\Gamma|}-1$ vs. cluster-decomposed), using `MBQI` on finite domains and pure conjunctive `Tactic('qe')` projection on `QF_LRA`.
2. **`selector_folded`** ([`alg_selector_folded`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L320-L429)): checks QF folded forward inclusion + singletons, then runs a single selector-folded $\exists(s, y)\,\forall z$ query over $|U| \ge 2$ comparing `smt.mbqi=true` [@ge2009complete] vs. `Then('qe', 'smt')` [@z3guide2026].
3. **`cegar_qf`** ([`alg_cegar_qf`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L432-L564)): quantifier-free outer solver proposes $(U^*, y^*)$ and quantifier-free inner solver checks $z$-liftability. Because point-wise blocking fails to terminate on continuous `QF_LRA` manifolds, on inner `SAT` in `QF_LRA` we greedily grow $U^*$ to $U_{\max}(y^*)$ and project the **pure conjunctive** system $\exists z_{\lambda(U^*)}\,(\operatorname{Sol}_{\lambda(U^*)} \land \phi_{U^*}=y^*)$ via `Tactic('qe')` (keeping Boolean selectors **outside** `qe`!), adding $\bigl(\bigvee_{k \notin U^*} s_k\bigr) \lor \neg P_{U^*}(y)$ which soundly blocks all $U \subseteq U^*$ over the entire polyhedron $P_{U^*}$; in finite domains, witness $z^*$ generates a generalized cube-blocking clause over $(\text{bad\_k}, \pi(z^*))$.

All non-timing-out runs agreed 100% on verdict and minimal counterexample (`['k0', 'k1']`). Live measurements from [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json):

| Workload (Expected) | $\|\Gamma\|$ | `per_subset` (ms) | `cluster` (ms / checks) | `folded_mbqi` (ms) | `folded_qe` (ms) | `cegar_qf` / `qe` (ms / iters) |
|---|---:|---:|---|---:|---:|---|
| `finite_coupled_pass` (`True`) | 2 | 23.816 (3) | — | 24.914 | 1819.447 | 58.749 / 4 |
| `finite_coupled_pass` (`True`) | 3 | 58.768 (7) | — | 59.365 | TIMEOUT (`>3006ms`) | 115.041 / 7 |
| `finite_coupled_pass` (`True`) | 4 | 141.109 (15) | — | **93.860** | TIMEOUT (`>3008ms`) | 170.395 / 7 |
| `finite_coupled_pass` (`True`) | 6 | 805.042 (63) | — | **282.397** | TIMEOUT (`>3015ms`) | 549.589 / 26 |
| `finite_coupled_pass` (`True`) | 8 | TIMEOUT (`>5010ms`, 234) | — | **1067.207** | TIMEOUT (`>3015ms`) | 2189.877 / 76 |
| `finite_coupled_pass` (`True`) | 10 | TIMEOUT (`>5017ms`, 285) | — | TIMEOUT (`>3007ms`) | TIMEOUT (`>3017ms`) | TIMEOUT (`>5030ms`, 164) |
| `finite_coupled_fail` (`False`, `['k0','k1']`) | 3 | **34.996** | — | 74.778 | 131.772 | 118.181 / 7 |
| `finite_coupled_fail` (`False`, `['k0','k1']`) | 4 | **44.765** | — | 89.869 | 146.786 | 103.840 / 5 |
| `finite_coupled_fail` (`False`, `['k0','k1']`) | 6 | **60.322** | — | 124.447 | 194.732 | 154.651 / 7 |
| `finite_coupled_fail` (`False`, `['k0','k1']`) | 8 | **89.371** | — | 152.316 | 245.969 | 188.744 / 8 |
| `finite_coupled_fail` (`False`, `['k0','k1']`) | 10 | **119.962** | — | 178.581 | 342.659 | 127.387 / 3 |
| `finite_decoupled_pass` (`True`) | 2 | 23.810 | 25.105 (3, 1 clu) | 29.417 | 2032.598 | 61.742 / 4 |
| `finite_decoupled_pass` (`True`) | 3 | 54.321 | **31.932** (4, 2 clu) | 48.886 | TIMEOUT (`>3004ms`) | 111.079 / 8 |
| `finite_decoupled_pass` (`True`) | 4 | 151.328 | **45.500** (6, 2 clu) | 114.334 | TIMEOUT (`>3006ms`) | 222.721 / 13 |
| `finite_decoupled_pass` (`True`) | 6 | 1031.128 | **67.466** (9, 3 clu) | 310.174 | TIMEOUT (`>3006ms`) | 821.821 / 37 |
| `finite_decoupled_pass` (`True`) | 8 | TIMEOUT (`>5037ms`) | **100.193** (12, 4 clu) | 653.765 | TIMEOUT (`>3005ms`) | 2456.412 / 91 |
| `finite_decoupled_pass` (`True`) | 10 | TIMEOUT (`>5043ms`) | **135.998** (15, 5 clu) | 2089.844 | TIMEOUT (`>3006ms`) | TIMEOUT (`>5024ms`, 162) |
| `qf_lra_coupled_pass` (`True`) | 2 | 29.270 | — | **24.399** | TIMEOUT (`>3006ms`) | 37.343 / 3 |
| `qf_lra_coupled_pass` (`True`) | 3 | 75.530 | — | **54.968** | TIMEOUT (`>3006ms`) | 88.202 / 7 |
| `qf_lra_coupled_pass` (`True`) | 4 | **178.732** | — | TIMEOUT (`>3005ms`) | TIMEOUT (`>3009ms`) | 209.481 / 15 |
| `qf_lra_coupled_pass` (`True`) | 6 | 1136.160 | — | TIMEOUT (`>3048ms`) | TIMEOUT (`>3007ms`) | **1135.855** / 63 |
| `qf_lra_coupled_pass` (`True`) | 8 | **5018.405** | — | TIMEOUT (`>3016ms`) | TIMEOUT (`>3008ms`) | TIMEOUT (`>5014ms`, 216) |
| `qf_lra_coupled_pass` (`True`) | 10 | TIMEOUT (`>5016ms`) | — | TIMEOUT (`>3027ms`) | TIMEOUT (`>3007ms`) | TIMEOUT (`>5009ms`, 194) |
| `qf_lra_coupled_fail` (`False`, `['k0','k1']`) | 3 | **39.369** | — | 66.995 | 1710.937 | 84.322 / 4 |
| `qf_lra_coupled_fail` (`False`, `['k0','k1']`) | 4 | **55.717** | — | 76.691 | TIMEOUT (`>3008ms`) | 134.991 / 7 |
| `qf_lra_coupled_fail` (`False`, `['k0','k1']`) | 6 | **64.141** | — | 100.136 | TIMEOUT (`>3002ms`) | 589.246 / 36 |
| `qf_lra_coupled_fail` (`False`, `['k0','k1']`) | 8 | **86.351** | — | 120.126 | TIMEOUT (`>3003ms`) | 4831.356 / 256 |
| `qf_lra_coupled_fail` (`False`, `['k0','k1']`) | 10 | **103.111** | — | 128.023 | TIMEOUT (`>3003ms`) | 218.210 / 8 |

**Diagnostic Takeaways (Refuting a Single-Method Strategy):**
1. **`folded_qe` is unsuitable as a general selector engine:** Cooper/Presburger elimination over modular arithmetic and Boolean selector disjunctions chokes by $|\Gamma|=3$ (`TIMEOUT(>3006ms)`), and real QE over selector-guarded implications chokes at $|\Gamma|=2$ (`qf_lra_coupled_pass`: `TIMEOUT(>3006ms)`).
2. **`folded_mbqi` stalls on continuous `QF_LRA` passing systems** (`TIMEOUT(>3005ms)` at $|\Gamma|=4..10$), because continuous internal slacks $h_i \in [0,1]$ defeat finite model-based instantiation, whereas `folded_mbqi` is the fastest exact certifier on **coupled finite passing** instances up to $|\Gamma|=8$ (`1067.207 ms`).
3. **Pure-conjunctive `per_subset_qe` and `cegar_qe` keep `qe` tractable on `QF_LRA`** up to $|\Gamma|=6..8$ (`1135.855–1136.160 ms` at $|\Gamma|=6$), and **cluster-decomposed `per_subset`** cuts $|\Gamma|=10$ decoupled verification from `TIMEOUT(>5043ms)` to **`135.998 ms`**. Notice also that unguided `cegar_qe` exhibits solver-order variance on failing `QF_LRA` instances with many unconstrained auxiliary ports (`qf_lra_coupled_fail` at $|\Gamma|=10$ took `218.210 ms / 8 iters` in [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) versus `TIMEOUT(>5007ms) / 233 iters` when Z3's outer model selection explores different `(b_2..b_9)` assignments before hitting `w=10`), whereas deterministic breadth-first `per_subset_qe` consistently catches `['k0','k1']` in `~100 ms`.
4. **Recommended Production Solver Portfolio (`Gap 2`):** (a) Run one QF folded forward check; (b) decompose $G_\Gamma$ into connected clusters; (c) sweep $|U_r| \le 2$ breadth-first inside each cluster (deterministically catching small multi-component failures like `{k0,k1}` in `<120 ms` even at $|\Gamma|=10$, avoiding unguided CEGAR search variance); (d) dispatch remaining clusters by domain: `folded_mbqi` for coupled finite domains, and pure-conjunctive `per_subset_qe` / `cegar_qe` for `QF_LRA`.

### 2.4 Formal Comparison & Strict Separations Against SCM Causal Abstraction (`Audit 03 C1`)

To resolve [Audit 03](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/audit/03_repo_crosswalk.md) (`C1`) using primary sources verified in [`02_solver_algorithms_z3_clingo.json`](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/research/verification/02_solver_algorithms_z3_clingo.json) and Note 12 [`12_mechanistic_causal_abstraction.md`](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/research_notes/Symbolic%20cognition%20across%20minds%20and%20machines/12_mechanistic_causal_abstraction.md), we compare CFS `(F1)`/`(F2)`/`(FS)`/`(FC)` against the four canonical causal-abstraction frameworks:

| Dimension | Rubenstein et al. (2017) [@rubenstein2017causal] | Beckers & Halpern (2019) [@beckers2019abstracting; @beckers2019approximate] | Rischel & Weichwald (2021) [@rischel2021compositional] | Geiger et al. (2025) [@geiger2025causala] | **CFS** (Parts II, IV, V, VIII) |
|---|---|---|---|---|---|
| **Base model** | Probabilistic SEM | Deterministic / prob. SEM + exogenous $U$ | **Finite DAG** + `FinStoch` Markov kernels | Deterministic functional mechanisms $F_X:\mathrm{Val}_V\to\mathrm{Val}_X$ (cycles allowed in §2.7) | **Undirected presheaf** of multi-port relations $L_j(a,b) \subseteq \prod_{V_j} X_v$ |
| **Multiple / empty solutions** | Unique solution per $(\vec{u}, i)$ | Unique solution per $(\vec{u}, i)$ | Normalized Markov kernels (sum to 1; no $\varnothing$) | Supported via $\mathrm{Solve}(M_I)$ (Def. 5) | Native ($\|\operatorname{Sol}_D(a,b)\| \in \{0, 1, >1, \infty\}$) |
| **Alignment structure** | Global state map $\tau: \mathcal{X}\to\mathcal{Y}$ | Constructive: disjoint partition $\{Z_1,\dots,Z_n,Z_{n+1}\}$ (Def. 3.19) | Surjective vertex map $f_V: V_M \to V_{M'}$ | Constructive: disjoint partition $\Pi = \{\Pi_{X_H}\} \cup \{\Pi_\perp\}$ (Def. 31) | **Overlapping** anchors $\lambda(k) \subseteq J_D$ with exposure $\partial\lambda(k)$, port-wise $\pi_w$ |
| **Intervention map** | Surjective order-preserving $\omega: \mathcal{I}_X \to \mathcal{I}_Y$ | Canonical $\omega_\tau$ from $\tau(\mathrm{Rst})$ (Def. 3.12); strong if $I_H^\tau=I_H^*$ | Kernel $f_v^i$ per target node subset | Surjective $\le$-preserving $\omega: \Psi \to \Psi^*$ on intervention algebras (Def. 25) | Partial monoid homomorphism $\tau: A_C \to A'_C$ + separate boundary $\sigma: B \to B'$ |
| **Subnetwork fidelity** | Whole-model $\tau_*(\mathbb{P}_X^{\mathrm{do}(i)})=\mathbb{P}_Y^{\mathrm{do}(\omega(i))}$ | Whole-model uniform $M_H(\tau_U(\vec{u}),\omega(i))=\tau(M_L(\vec{u},i))$ | Interventional subsets inside DAG $G_M$ | Whole-model $\tau(\mathrm{Solve}(M_I)) = \mathrm{Solve}(M^*_{\omega(I)})$ (Def. 25) | **Both** `(F2)` whole-model **and** `(F1)` over **all** $\varnothing \neq U \subseteq \Gamma$ |
| **Graded / compositional error** | Exact only | Max metric discrepancy over interventions [@beckers2019approximate] | Worst-case $d_{\mathrm{JSD}}$ + triangle-inequality category | Approximate $(\tau,\omega)$ / aggregate IIA | **Per-contrast-class** `(FS)` $w(K\setminus\operatorname{Fid})/w(K)\le\varepsilon$ & pushforward `(FC)` |

**Theorem CA-1 (Conditional Global Equivalence at `(F2)`).**
Let $D$ and $E|\Gamma$ represent deterministic causal models with signature maps matching $C \leftrightarrow \operatorname{Domain}(\omega)$ such that every $b \in B$ corresponds to fixed exogenous/context inputs $\sigma(b)$, and $\tau$ is surjective onto $E|\Gamma$'s active intervention domain with order preserved (for hard interventions). Then CFS `(F2)` ($\pi[\operatorname{Sol}_D(a,b)] = \operatorname{Sol}_{E|\Gamma}(\tau(a),\sigma(b))$) holds for all $(a,b)\in C$ **if and only if** $E|\Gamma$ is an exact $(\pi, \tau \times \sigma)$-transformation of $D$ in the sense of Geiger et al. [@geiger2025causala] (Def. 25, Eq. 3: $\tau_{\text{state}}(\operatorname{Solve}(M_I)) = \operatorname{Solve}(M^*_{\omega(I)})$).

*Proof.* Under the identification $\tau_{\text{state}} = \pi$, $M_I \leftrightarrow D(a,b)$, and $M^*_{\omega(I)} \leftrightarrow E|\Gamma(\tau(a),\sigma(b))$, Geiger et al.'s $\operatorname{Solve}(M_I)$ equals $\operatorname{Sol}_D(a,b)$ (Def. 5), so Eq. (3) is literally the set equality $\pi[\operatorname{Sol}_D(a,b)] = \operatorname{Sol}_{E|\Gamma}(\tau(a),\sigma(b))$. Note that CFS allows $\tau: A_C \to A'_C$ to be non-surjective onto $A_E$ and decouples boundary $\sigma$ from edit $\tau$, whereas constructive abstraction [@beckers2019abstracting; @geiger2025causala] strictly enforces disjoint partition cells $\Pi_{X_H}$ and cell-wise surjectivity $\pi_{X_H}$, which CFS generalizes to overlapping anchors $\lambda(k)$. $\square$

**Theorem CA-2 (Strict Separation via Power-Set `(F1)` — Z3-Verified).**
There exists a deterministic finite system $(D, E, t, \Gamma, C)$ such that:
1. $E|\Gamma$ is a valid global exact $(\pi,\omega)$-transformation [@rubenstein2017causal; @beckers2019abstracting; @geiger2025causala] satisfying `(F2)` and `τ`-homomorphism, **and** every singleton component $k \in \Gamma$ satisfies `(F1)` ($P_{\{k\}} = Q_{\{k\}}$);
2. Yet $t$ **fails** CFS `(F1)` on a strict multi-component subset $U \subsetneq \Gamma$ ($|U|=2$).

*Witness (`causal_abstraction_separation`, [`run_rq21`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py#L987-L1012)).* Taking `build_finite_coupled_fail(3)` on $u \in \{0,1,2\}$ ($j_0: u\in\{0,1\}$, $j_1: u\in\{1,2\}$, $j_2: u=1\land a_2=0$) with coarsening $\pi_w(1)=1, \pi_w(0)=\pi_w(2)=0$ and $k_0, k_1$ unconstrained on $w$, $k_2: w=1\land b_2=0$: Z3 verifies `f2_and_tau_pass = true` (leaving auxiliary exogenous ports $(a_0, a_1) \in \{0,1\}^2$ unconstrained—so $|\operatorname{Sol}_D| = 4$—while uniquely determining $(u, a_2) = (1, 0) \mapsto (w, b_2) = (1, 0)$ for every exogenous valuation, matching a deterministic SCM over exogenous $(a_0, a_1)$), `all_singletons_pass = {k0: true, k1: true, k2: true}`, yet `f1_power_set_pass = false` with `f1_minimal_counterexample = ["k0", "k1"]` (`backward` failure at $w=0$). Because causal abstraction evaluates $\tau(\operatorname{Solve}(M_I))$ only at the whole-model level (with mechanism replacement inside the full model), it omits the subnetwork presheaf condition `(F1)` that makes subsequent transport coarsening composable (Derivation 11). $\square$

**Theorem CA-3 (Reverse Orthogonality & Graded Comparison).**
1. *(Undirected/Empty-Solution Separation)* DAG-and-Markov-kernel categories [@rischel2021compositional] (Def. 2.2) require acyclicity and probability-1 kernels, disallowing cyclic equilibrium constraints without equilibrium reduction and disallowing unsolvable edits $\operatorname{Sol}_D(a,b) = \varnothing$; functional mechanisms $F_X: \mathrm{Val}_V \to \mathrm{Val}_X$ [@geiger2025causala] (Def. 5) require a designated target variable per mechanism, whereas CFS $L_j(a,b)$ is an undirected multi-port relation supporting derived directionality (Part VII $s = h\cot\theta$).
2. *(Graded Scoring)* Whereas aggregate Interchange Intervention Accuracy (IIA) [@geiger2025causala] averages across test pairs (allowing rare-class error dilution, Audit 01 `M2`) and `rischel2021compositional` bounds worst-case Jensen–Shannon divergence $d_{\mathrm{JSD}}$, CFS `(FS)` enforces $w(K \setminus \operatorname{Fid}(t)) / w(K) \le \varepsilon$ **per contrast class** $K \in \mathcal{K}$, and `(FC)` transports bounds via measure pushforward $w'_K = (\tau \times \sigma)_*(w|_K)$.

---

## 3. RQ2.2 — Formalizing Both Clauses of `NonCircular` & `NonVacuous` (Strengthening `(E)`)

### 3.1 Proof That Existential Block Removal Alone Fails Against Part V's Own Non-Accounts

CFS Part V defines `Non-circular dependence` with two parts: (i) a **structural non-restatement rule** (*"The target's answer does not appear, at the declared grain, as an unanalysed boundary input or as a component; moving an assertion from an input slot into a component named 'law' does not discharge this... packaging a genuine dependence that answers a different question beside it does not repair this (the bell does not explain the tide)"*), and (ii) an **existential block-removal clause** (*"There exists $(a, b) \in C$ that removes or replaces a nonempty block of $\Gamma$ while preserving the other boundary conditions, and that does not itself set the queried port, under which the answer profile changes or ceases to be determined in the claimed way"*).

**Theorem NC-1 (Insufficiency of Existential Block Removal Alone — Z3-Verified).**
Let `BlockRemovalOnly(E, p, t, Γ)` assert solely the existential clause (ii). Then `BlockRemovalOnly` is satisfied by all three Part V circular pathologies whenever the contract admits standard component replacement/deletion or a disjoint active factor:
1. **`"p because p"` with `"law"` deletion (`p_because_p_with_law_deletion`):** $E|\Gamma$ has a single zero-input component $k_{\text{law}}$ on $\{q\}$ clamping $q = 1$, and $C$ includes `del_law` ($\operatorname{Repl}(\text{del\_law}) = \{k_{\text{law}}\}$, not a `PortSet` on $q$). Under `del_law`, $\operatorname{Ans}$ shifts from `{1}` to `{0, 1}`, so `BlockRemovalOnly` returns **`True`**!
2. **Dummy-port-padded `"p because p"` (`dummy_port_padded_p_because_p`):** Even if a naive syntactic check demands an auxiliary port $d \in V_{k_{\text{law}}} \setminus \{q\}$, padding $k_{\text{law}}(q, d) \equiv (q = 1)$ with an inert port $d \in \{0,1\}$ leaves `del_law` passing `BlockRemovalOnly` (`True`)! (Independently corroborating Track R3's Attack A probe `Cand_dummy_port_lump`.)
3. **`"bell beside tide"` (`bell_beside_tide_single_with_del`, `bell_beside_tide_joint_no_del`):** Packaging a zero-input clamp $k_{\text{tide}}(q)$ alongside a genuine causal mechanism $k_{\text{bell}}(\text{rope}, \text{bell})$ passes `BlockRemovalOnly` on single-port query $q$ (via `del_tide`) **and** on joint query $(q, \text{bell})$ **even without `del_tide`** (because intervening `pull_0` on `rope` alters the joint `(q, bell)` answer)!

### 3.2 Candidate Strengthening `NC+` (`R2-S2`) & `NonVacuous` Verification

We formalize **Strengthened `NonCircular` (`NC+`)** in [`eval_noncircular_strengthened`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py#L135-L219) over every query factor $(V_{\mathcal{Q}, i}, \mathcal{Q}_i)$ of $\mathcal{Q}$:
1. **(`NC-1`) Query-Connected Subnetwork Isolation:** Let $\Gamma_{\mathcal{Q}, i} \subseteq \Gamma$ be the union of port-incidence connected components of $E|\Gamma$ intersecting $V_{\mathcal{Q}, i}$ (defeating `"bell beside tide"` by quarantining disconnected blocks $\Gamma \setminus \Gamma_{\mathcal{Q}, i}$).
2. **(`NC-2a`) No Unanalysed Boundary Copy:** $V_{\mathcal{Q}, i}$ does not read directly off an unanalysed boundary-copied port fixed by $\sigma(b)$.
3. **(`NC-2b'`) No Standalone Answer-Clamping Component (Even Dummy-Port Padded):** Let $\operatorname{Clamp}(\Gamma_{\mathcal{Q},i}) = \{k \in \Gamma_{\mathcal{Q}, i} : \mathcal{Q}_i(\operatorname{Sol}_{E|\{k\}}(\tau(1), \sigma(b_0))) = \operatorname{Ans}_p(1, b_0)\}$ be the components whose standalone relation already clamps the baseline answer regardless of $\Gamma \setminus \{k\}$. Require at least one pair $(a, b) \in C$ with $(1, b) \in C$ (not setting $V_{\mathcal{Q}, i}$) whose answer differs from $(1, b)$ **without** merely replacing/deleting components in $\operatorname{Clamp}(\Gamma_{\mathcal{Q}, i})$ (e.g. an upstream port intervention or non-clamping mechanism change).
4. **(`NC-3`) Interventional Block-Removal Witness Inside $\Gamma_{\mathcal{Q}, i}$:** Require $(a, b) \in C$ with $(1, b) \in C$ such that $\operatorname{Repl}(\tau(a)) \cap \Gamma_{\mathcal{Q}, i} \neq \varnothing$, $\tau(a)$ does not set $V_{\mathcal{Q}, i}$, and $\operatorname{Ans}_{E|\Gamma}(\tau(a),\sigma(b)) \neq \operatorname{Ans}_{E|\Gamma}(\tau(1),\sigma(b))$.

**`NonVacuous`** ([`eval_nonvacuous`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py#L222-L252)) verifies: (i) $(1, b_0) \in C$ and $\operatorname{Sol}_D(1, b_0) \neq \varnothing$; (ii) every $a \in A_D \setminus A_C$ has a non-empty `scope_exclusion_reason` recorded **prior to any failure** (Audit 01 `M9`); and (iii) $A_C$ is not exclusively identity/relabelling edits.

Live verification results ([`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) lines 446–501):

| Test Case | `BlockRemovalOnly` | Strengthened `NC+` | Failing Clause / Note |
|---|---:|---:|---|
| `p_because_p_with_law_deletion` | **`True`** (false pass) | **`False`** | Fails `NC-2b` (`['k_law']` zero-input restatement) |
| `dummy_port_padded_p_because_p` | **`True`** (false pass) | **`False`** | Fails `NC-2b` (`['k_law']` standalone clamp despite inert port `d`) |
| `bell_beside_tide_single_with_del` | **`True`** (false pass) | **`False`** | Fails `NC-2b` (`['k_tide']` isolated by `NC-1`) |
| `bell_beside_tide_joint_no_del` | **`True`** (false pass) | **`False`** | Fails `NC-2b` (`['k_tide']` factor fails independently of `k_bell`) |
| `boundary_copy_tautology` | — | **`False`** | Fails `NC-2a` (`{'q'}` in unanalysed boundary slot) |
| `genuine_response_table` (`u -> q`) | `True` | **`True`** | `NonVacuous`: **`True`** |
| `nonvacuous_silent_exclusion` | — | — | `NonVacuous`: **`False`** (`['del_rel']` missing scope) |
| `nonvacuous_relabelling_only` | — | — | `NonVacuous`: **`False`** (identity/relabelling only) |

---

## 4. RQ2.3 — Label-Stripped `(K)` Search & Invertible Grain-Bound Recoding `≡_ℓ`

### 4.1 Proof of Bijectivity Necessity for $g_v$ and Label-Stripped Algorithm

**Theorem K-1 (Bijectivity of Value Translations $g_v$ Is Necessary for `(K)` Symmetry).**
If Part II `(K)` permitted non-bijective $g_v: X_v \to X'_{f(v)}$, component equivalence $\sim_{(K)}$ would fail symmetry (and thus not partition components into isomorphism classes). *Proof:* Take $V_j = \{v\}, X_v = \{0,1\}, L_j(1, b_0) = \{0,1\}$ and $V'_{j'} = \{v'\}, X'_{v'} = \{a\}, L'_{j'}(1', b'_0) = \{a\}$. The non-injective map $g_v(0) = g_v(1) = a$ satisfies $g_v[L_j] = \{a\} = L'_{j'}$, yet no map $h: \{a\} \to \{0,1\}$ can satisfy $h[\{a\}] = \{0,1\}$ by cardinality ($1 < 2$). Even with $|X_v|=3, |X'_{v'}|=2$ and distinct pairs $\{0,1\},\{1,2\} \mapsto \{a,b\}$, no reverse map $h:\{a,b\}\to\{0,1,2\}$ can recover both two-element subsets simultaneously. Hence every $g_v: X_v \leftrightarrow X'_{f(v)}$ MUST be bijective (**Candidate Strengthening `R2-S3`**, reinforcing Track R3's `S-D1`). $\square$

To eliminate all label leakage (`Audit 01 M3`, Part 0 Grievance 1, Derivation 8), [`strip_labels`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py#L501-L580) strips every string identifier (`V, J, A_C, B_C`, and domain element names) into canonical (or randomly scrambled) integer tables [`StrippedOrgContract`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py#L486-L498). Inside [`find_kind_correspondence`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py#L583-L996):
- **Baseline naive search** backtracks over $\alpha_A: A_C \leftrightarrow A'_{C'}$ and $\alpha_B$ before testing $(f, g_v)$, hitting $O((|A_C|-1)!)$ blowup whenever edits share structural invariants (e.g., identical partial-composition degrees and cardinalities).
- **Relation-multiset-pruned `(f, g_v)`-first + 1-WL `(α_A, α_B)` search:** Exploiting the fact that footprints $|V_j|$ and value domains $|X_v|$ are typically small while $|C|$ grows large, we (1) run 3-round 1-WL color refinement on the partial-composition + contract-bipartite graph (`identity`, `j ∈ Repl(a)`, `port_setting`, `in/out degrees`, `|L_j(a,b)|` multisets); (2) enumerate valid $(f, g_v)$ preserving port signatures; (3) **immediately reject** any $(f, g_v)$ in $O(|C|)$ whose translated relation multiset $\{f_g[L_j(a,b)]\}$ disagrees with $\{L'_{j'}(a',b')\}$ or whose identity slice disagrees; and (4) backtrack over narrowed $(\alpha_A, \alpha_B)$ buckets checking partial composition and exact pair equality.

### 4.2 Live Benchmarks & Invertible Grain-Bound Recoding `≡_ℓ`

[`check_invertible_recoding_equiv`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py#L999-L1122) extends `(K)` from single components to full-organization bijective recodings $(\iota_V, \iota_J, \iota_A, \iota_B, (g_v)_{v \in V})$ at declared fixed grain $\ell$ and boundary $\beta$ (`Audit 01 M5`, Derivation 8). Live results from [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) (lines 492–606):

| Test / Benchmark | Config | Match / Verdict | Partition-Refined (ms) | Naive Backtracking (ms) |
|---|---|---|---:|---:|
| **Derivation 10 twins** ($k_1 \sim k_2$, label-scrambled) | $\|J\|=2, \|C\|=6$ (4 pairs) | `True` (all 4 pairs) | **2.127 – 7.657** | 0.318 – 1.178 |
| **Synthetic `(K)` matching** | $\|J\|=4, \|C\|=8$ | `True` | 2.016 | 0.866 |
| **Synthetic `(K)` subtle non-match** (anti-diagonal flip) | $\|J\|=4, \|C\|=8$ | `False` | 2.122 | 0.711 |
| **Synthetic `(K)` matching** | $\|J\|=6, \|C\|=12$ | `True` | **5.298** | infeasible ($11!$) |
| **Synthetic `(K)` subtle non-match** | $\|J\|=6, \|C\|=12$ | `False` | **5.906** | infeasible ($11!$) |
| **Synthetic `(K)` matching** | $\|J\|=10, \|C\|=20$ | `True` | **9.645** | infeasible ($19!$) |
| **Synthetic `(K)` subtle non-match** | $\|J\|=10, \|C\|=20$ | `False` | **13.078** | infeasible ($19!$) |
| **`≡_ℓ` Valid invertible recoding** (scrambled $S_1$) | fixed $(\ell_{\text{sim}}, \beta_{\text{agent}})$ | **`True`** | — | — |
| **`≡_ℓ` Coarsening test** ($|X_{p1\_1}|: 3 \to 2$) | same $(\ell, \beta)$ | **`False`** (rejected) | — | — |
| **`≡_ℓ` Boundary shift** ($\beta_{\text{agent}} \neq \beta_{\text{expanded}}$) | same $\ell$ | **`False`** (rejected) | — | — |
| **`≡_ℓ` Grain shift** ($\ell_{\text{sim}} \neq \ell_{\text{fine}}$) | same $\beta$ | **`False`** (rejected) | — | — |

*(Note why `(f, g)`-first multiset pruning kept even the cardinality-identical anti-diagonal non-match at `13.078 ms` on $|J|=10, |C|=20$: even though every edit had identical 1-WL color degrees and identical relation sizes, $(f,g)$ translation rejected mismatches in $O(|C|)$ before ever permuting the unlabeled edits!)*

---

## 5. RQ2.4 — Z3 + Clingo 5.8.3 for Non-Monotonic `(S)`, `(B)`, `(D)` & Open-World `(K2)/(K3)` Receipts

### 5.1 Subset-Level `(F1)` Caching Across $W \subseteq \Gamma$

**Lemma S-1 (Subset `(F1)` Caching & Downward Failure Propagation).**
Suppose $E|W$ retains the commitments in $W \subseteq \Gamma$ with a declared background fixed independently of $W$. Then for every nonempty $U \subseteq W \subseteq \Gamma$: (1) `(F1)` at $U$ inside $\operatorname{Account}(E|W, p, t|_W, W)$ depends **solely** on $U$ and not on $W \setminus U$; and (2) if `(F1)` fails at $U$, then $W' \notin \mathsf{S}_{E,p}$ for every $W' \supseteq U$. (Meanwhile, `(F2)`, `(A)`, and `NonCircular` depend on the assembled $E|W$ and remain genuinely non-monotonic across $W$.)

Live benchmarks in [`evaluate_support_lattice`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq24_rq25.py#L26-L142) across $|\Gamma| \in \{4, 6, 8\}$ (redundant routes $\{k_0, k_1\}$, auxiliary $\{k_2 \dots k_{n-2}\}$, interfering $k_{n-1}$, [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) lines 608–639):

| $\|\Gamma\|$ | $\|\mathsf{S}_{E,p}\|$ | Uncached Z3 `(F1)` Calls | Cached Z3 `(F1)` Calls | Calls Saved | Uncached (ms) | Cached (ms) | Speedup |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 6 | 39 | 8 | **79.5%** | 282.34 | 59.67 | **4.73x** |
| 6 | 24 | 323 | 32 | **90.1%** | 2727.68 | 317.37 | **8.59x** |
| 8 | 96 | 2,635 | 128 | **95.1%** | 23688.91 | 1208.28 | **19.61x** |

### 5.2 Clingo 5.8.3 Multi-Shot `#external`, Upward-Closure Guard, `(B)`, `(D)`, and `Pres(F)`

Using `clingo 5.8.3` `Control` [@gebser2019multi; @clingo58docs] with `#external in_w(k).`, `#project in_w/1.`, `assign_external(...)`, and learned Z3 nogoods ([`clingo_support_analysis`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq24_rq25.py#L149-L260)):
1. **Explicit 3-Hypothesis Theorem Guard (`Audit 01 m3`):** Before invoking CFS's Finite Monotone or Block Theorems (or monotone MUS/MCS hitting-set dualization like MARCO [@liffiton2013enumerating] / Hitman [@ignatiev2015smallest]), Clingo explicitly checks: **(H1)** $\Gamma$ finite, **(H2)** $\Gamma \in \mathsf{S}_{E,p}$, and **(H3)** upward closure $\forall W \subset W',\, W \in \mathsf{S} \Rightarrow W' \in \mathsf{S}$.
2. **Redundant Routes (`Gamma = [k1, k2, k3]`, `S = {{k1}, {k2}, {k1,k2}, {k1,k3}, {k2,k3}, {k1,k2,k3}}`):** `(H1)–(H3)` all pass (`monotone_theorems_applicable = true`). Clingo's hitting-set ASP program confirms $\min\mathsf{S} = \{\{k_1\}, \{k_2\}\}$, `critical_singletons = [k1, k2]`, `globally_indispensable = []`, and exact equality between minimal hitting sets of $\min\mathsf{S}$ and minimal critical blocks of $\Gamma$: `[[k1, k2]]` (a multi-component minimal critical block with zero globally indispensable singletons).
3. **Interference (`Gamma = [k1, k2]`, `S = {{k1}}`):** `(H2)` is `false` (`Gamma ∉ S`), `(H3)` is `false` (witness `(['k1'], ['k1', 'k2'])`), and `monotone_theorems_applicable = false`. Naive hitting-set dualization would falsely assume $\Gamma \in \mathsf{S}$ and compute invalid blocks of $\Gamma$, whereas exact Clingo multi-shot enumeration returns `exact_critical_blocks = {"k1": [["k1"]]}`.
4. **Boundary `(D)` & `Pres(F)`:** [`clingo_boundary_and_pres`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq24_rq25.py#L263-L307) computes `Boundary_{p1}` (all 8 differing pairs across `{v0, v1}` vs. `{v2, v3}`) and verifies `Pres(F') = ['v0'] ⊆ ['v0', 'v1'] = Pres(F)`.

### 5.3 Open-World 3-Valued Clingo 5.8.3 Receipts, `(K2)`, and `(K3)` (`Audit 01 m9`)

Standard ASP negation-as-failure (`not p`) treats absent evidence as false, violating CFS Part IX (*"missing evidence stays missing"*). Moreover, naive recursive ASP negation duality rules (`usable_pos(..., neg(Phi)) :- usable_neg(..., Phi)`) cause infinite grounding recursion over `neg(neg(...))`. In [`RECEIPTS_ASP_CORE`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq24_rq25.py#L314-L407), we represent formulas as flat bounded-polarity pairs `lit(pos, Claim)` / `lit(neg, Claim)` with `flip(pos, neg); flip(neg, pos)`, separating `base_pos`/`base_neg` from duality-derived `usable_pos`/`usable_neg`. Unlike classical Horn/nogood ATMS [@dekleer1986assumption; @reiter1987foundations], this encoding natively enforces all Part IX constraints (verified in [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) lines 827–943):

| Test | What Was Checked in Clingo 5.8.3 | Verified Outcome |
|---|---|---|
| **Test A (Open-World, Circularity, Scope, Testimony)** | Positive `test` leaf `obs_a`; circular `reconstructed_from(r_circ, lit(pos, claim_x))`; received `claim_y` without reliability leaf | `obs_a` usable (`pair_certified = [pair_certified(agent,a1,b0)]`), duality derives `usable_neg(..., lit(neg, obs_a))`, `contract_certified = []` (test does not substitute for derivation!), `claim_x` and `claim_y` excluded |
| **Test B (`(K2)` Premise Withdrawal)** | Withdraw `live(agent, p1, arg1)` on `arg1` | `usable_arg(agent, arg1)` retracts to `[]` while `skeptical_usable_neg = []` (conclusion is NOT marked false) |
| **Test C (`(K3)` Duhem–Quine)** | `implication3(thy, bg, setup, obs_o)` + `neg_leaf(obs_o)` open vs. `confirmed(bg), confirmed(setup)` | Open: **7** blame models (`2^3 - 1`), `skeptical_blame = []` (nothing narrower than disjunction!); Confirmed `bg, setup`: **1** model, `skeptical_blame = ['blame(thy)']` |
| **Test D (Trusted-Source Contradiction)** | `held(claim_h)` + received `lit(neg, claim_h)` from `src1` + independent `reliable(src1, physics)` leaf | **3** models, `skeptical_refuted_conj = ['refuted_conj2(reliable(src1,physics),lit(pos,claim_h))']`, `skeptical_blame = []` (neither source reliability nor held claim singled out) |

---

## 6. RQ2.5 — Complexity Bounds and Refutation of the Separator-Injectivity Conjecture

### 6.1 Exact Worst-Case Complexity: $\Sigma_2^P / \Pi_2^P$-Completeness

**Theorem C-1 (Complexity of `(F1)` and CFS Verification Tasks).**
For finite-domain organizations (explicit/poly-time component relations, max domain size $d \ge 2$):
1. **Refuting `(F1)`** (deciding whether $\exists (a,b) \in C,\, \exists \varnothing \neq U \subseteq \Gamma$ failing `(F1)`) is **$\Sigma_2^P$-complete** (even when $|\Gamma| = 1$, $|C| = 1$, $d = 2$, and component arity $\le 3$); equivalently, **deciding `(F1)`** is **$\Pi_2^P$-complete**.
2. *Proof.* **Membership in $\Sigma_2^P$:** Forward failure $\exists (a,b)\in C,\, \exists s\in\{0,1\}^{|\Gamma|}\setminus\{\mathbf{0}\},\, \exists z \in X_D$ violating $E|U$ is in $\mathrm{NP} \subseteq \Sigma_2^P$. Backward failure quantifies $\exists ((a,b), s, y)\, \forall z \in X_{V_{\lambda(\Gamma)}}:\ \bigl(y \in \operatorname{Sol}_{E|U} \land (z \in \operatorname{Sol}_{\lambda(U)} \Rightarrow \phi_U(z) \neq y|_{V_U})\bigr)$, whose matrix is decidable in polynomial time, placing `(F1)` refutation in $\Sigma_2^P$ (selecting $U$ merges into the outer $\exists$, avoiding $\Sigma_3^P$). **$\Sigma_2^P$-Hardness:** Reduce from $\Sigma_2\text{SAT}$ [@stockmeyer1976polynomial], which asks for a 3-DNF formula $\Phi(\vec{p}, \vec{q})$ whether $\exists \vec{p} \in \{0,1\}^m\, \forall \vec{q} \in \{0,1\}^n\, \Phi(\vec{p}, \vec{q})$. Set $V_E = \vec{p}$ with single component $k_1$ imposing $\mathrm{True}$ ($Q_{\{k_1\}} = \{0,1\}^m$); set $V_D = (\vec{p}', \vec{q})$ with $\pi_{p_i}(p'_i) = p_i$ and one 3-ary component $j_c \in \lambda(k_1)$ per 3-CNF clause $c$ of $\neg \Phi(\vec{p}', \vec{q})$. Forward inclusion $P_{\{k_1\}} \subseteq \{0,1\}^m$ holds trivially; backward liftability fails iff $\exists \vec{p}\in\{0,1\}^m$ with no $\vec{q}\in\{0,1\}^n$ satisfying $\neg\Phi(\vec{p},\vec{q})$, i.e. $\exists\vec{p}\,\forall\vec{q}\,\Phi(\vec{p},\vec{q})$. $\square$

This situates CFS `(F1)` at the same second level of the polynomial hierarchy as logic-based abduction [@eiter1995complexity], general belief-revision counterfactuals [@eiter1992complexity] (whereas Dalal's operator drops to $\mathrm{P}^{\mathrm{NP}[O(\log n)]}$), and $\Sigma_2^P$-hard regimes of circuit discovery [@adolfi2025computational], strictly harder than single-step constraint satisfaction [@bylander1991computational; @nordh2008what]:

| CFS Subproblem (Finite Fragment) | Complexity Class | Primary Bottleneck / Reference Parallel |
|---|---|---|
| `(O)` Consistency / single-pair `(F1)` forward check | **NP-complete** | Primal treewidth / SAT |
| `(F1)` Refutation / Deciding `(F1)` (and `(F2)`) | **$\Sigma_2^P$-complete** / **$\Pi_2^P$-complete** | $\exists(s,y)\forall z$ projection containment [@stockmeyer1976polynomial; @eiter1995complexity] |
| `(A)` Pushforward equality & `NonCircular` block search | **$\Sigma_2^P$** (or $\mathrm{coNP}/\mathrm{NP}$ for fixed $(a,b)$) | Projection equivalence across answers |
| `(K)` Component correspondence & `≡_ℓ` | **GI-hard** / **NP-hard** (in $\Sigma_2^P$ if relations implicit; NP if explicit tables) | Subgraph/relational isomorphism over $(A_C, B_C, V_j, X_v)$ |
| `(S)` Full support lattice / `(B)` critical blocks | **$\Sigma_2^P$-oracle $\times\ 2^{\|\Gamma\|}$** worst case | Non-monotonic interference blocks dualization [@liffiton2013enumerating] |
| `(K2)` Standing / `(K3)` Disjunctive credulous blame | **P** (fixed ground `(K2)`) / **NP** (ASP choice blame) | Ground stratification / disjunctive ASP |

### 6.2 Refutation of the Google Doc's Separator-Injectivity Conjecture (`Audit 01 m10`)

The Google Doc (`symbolic_languages_for_fable_harness.md` §3.3) asserted without proof: *"along tree decompositions (CliqueTrees.jl), whenever $\pi_w$ is injective on separator ports, local bag fidelity implies global subset fidelity; non-local liftability failures arise only across coarsened separators."*

**Theorem C-2 (Refutation of Separator-Injectivity Conjecture — Z3-Verified).**
There exists a finite organization pair $(D, E, t, \Gamma)$ where:
1. $E$'s primal graph is a 2-bag tree $(\{k_1\}, \{k_2\})$ with separator $\{w\}$, and **every** $\pi_w$ (including $\pi_w$ on the separator!) is an **identity bijection** ($\pi_{w_1}(u_1)=u_1, \pi_w(u)=u, \pi_{w_2}(u_2)=u_2$);
2. Exposure completeness holds (`check_exposure_completeness = True`), and **both local bags** $\{k_1\}$ and $\{k_2\}$ pass exact `(F1)`;
3. Yet global $\{k_1, k_2\}$ **fails** backward `(F1)`!

*Verified Witness (`separator_injectivity_refutation`, [`run_rq25`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq24_rq25.py#L525-L570), [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) lines 946–957):* Let $D$ have binary ports $\{u_1, u, u_2, h\}$, $j_1(u_1, u, h) \equiv (h = u_1)$, $j_2(u, u_2, h) \equiv (h = u_2)$; let $E$ have $k_1(w_1, w) = \{0,1\}^2$, $k_2(w, w_2) = \{0,1\}^2$, $\lambda(k_i)=\{j_i\}$, and $\partial\lambda(k_1)=\{u_1,u,h\}, \partial\lambda(k_2)=\{u,u_2,h\}$. Then `bag_k1_passes_f1 = true`, `bag_k2_passes_f1 = true`, `global_k1_k2_passes_f1 = false` (`backward` fail at `w=0, w1=1, w2=0`), because the tree decomposition of $E$ is blind to the shared hidden anchor port $h \in \partial\lambda(k_1) \cap \partial\lambda(k_2)$. Local-to-global gluing holds **only** under three explicit extra conditions (**Candidate Strengthening `R2-S4`**): (a) the tree decomposition covers the **joint primal graph** $G_{D \cup E \cup \pi}$ (not $E$ alone); (b) every cross-bag shared anchor port $p \in \partial\lambda(U_1) \cap \partial\lambda(U_2)$ lies in the separator; and (c) the **joint** separator map $\phi_{\text{sep}}$ is injective on the full anchor separator $\partial\lambda(U_1) \cap \partial\lambda(U_2)$.

### 6.3 Exact Parameterized (FPT) Bounds and Where $\forall\exists$ Breaks Treewidth Tractability

Applying the FPT-cognition perspective [@vanrooij2008tractable; @fellows2012parameterized] and bounded-treewidth QBF bounds [@pan2006fixed]:

**Theorem C-3 (FPT Envelope & Treewidth Breakdown Under Unbounded $\partial\lambda(U)$).**
1. **Failure of FPT in $\mathrm{tw}(D)$ alone:** Even when $\mathrm{tw}(D) = 0$ (completely disconnected ports in $D$), `(F1)` remains **co-NP-hard** (and $\Sigma_2^P$-hard for general $E$ or cross-wired $\pi$) whenever $|\partial\lambda(U)|$ and $\mathrm{tw}(E)$ are unbounded. *Verified in [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) lines 958–992:* `tw0_unbounded_boundary` ($m=4..16$ disjoint $D$-ports vs. $m$-port parity in $E$, `3.898–6.409 ms`) and `tw0_3sat_tautology_passes = true` (where `P_D = {0,1}^6` matches `E = ¬Phi` iff 3-SAT `Phi` is UNSAT). Even when both $\mathrm{tw}(D) = 1$ and $\mathrm{tw}(E) = 1$, cross-wiring $\pi$ across branches can force $\mathrm{tw}(D \cup E \cup \pi) = \Omega(\sqrt{n})$.
2. **Exact FPT via Joint Primal Treewidth $w = \mathrm{tw}(D \cup E \cup \pi)$:** By Pan & Vardi [@pan2006fixed] for bounded-alternation 2QBF ($\exists y\,\forall z$), deciding `(F1)` is FPT parameterized by $(|\Gamma|, |C|, w, d)$ with running time $O(|C| \cdot 2^{|\Gamma|} \cdot |V_D \cup V_E| \cdot 2^{O(d^{w+1})})$ (or $O(|C| \cdot \sum_r 2^{|C_r|} \dots)$ under cluster decomposition). The **double-exponential** $2^{O(d^{w+1})}$ factor arises specifically from $\forall\exists$ subset determinization—tracking the set of feasible $z$-extensions per separator assignment $y_{\text{sep}}$ across bags—unless either $|\partial\lambda(U)| \le p$ is bounded (yielding single-exponential $O^*(|C| \cdot 2^{|\Gamma|} \cdot (d^{w+1} + d^p))$) or the **joint** separator map is injective as in Theorem C-2's repaired hypotheses (collapsing extension sets to singletons in $O^*(|C| \cdot 2^{|\Gamma|} \cdot d^{w+1})$).

---

## 7. Candidate Strengthenings to CFS Surfaced by Track R2 (`ADR-0005`)

Consistent with [ADR-0005](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/docs/decisions/ADR-0005-semantics-and-harness-mission.md), [`claude_fable_semantics.md`](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/claude_fable_semantics.md) remains unmodified; the following formal strengthenings complement Track R1 (`CS1–CS7`) and Track R3 (`S-NC1`, `S-D1`, `S-D11`, etc.) for author review:

| ID | Target CFS Locus | Formal Gap / Edge Case | Proposed Candidate Strengthening | Empirical / Proof Witness |
|---|---|---|---|---|
| **R2-S1** | Part V (`(F1)`, `E\|Γ`), Part VI (`E\|W`) | Part V line 307 equates singleton RHS to $L_k$, while `E\|Γ`/`E\|W` hold declared background fixed. Multi-port background $L_{\text{bg}}(w_1,w_2)$ breaks singleton-to-subset forward inclusion (even if projected onto singletons), and $W$-dependent background would invalidate `(F1)` caching. | Explicitly distinguish pure joins from background-coupled `E\|U`, require forward `(F1)` checks over all $U$ touching shared background, and state that Part VI `E\|W` fixed background is independent of $W$ (making subset `(F1)` memoization exact). | **Lemma 1**; `bg_cex` (`singleton = True`, `pair = False` forward); **Lemma S-1** (`19.61x` speedup at $\|\Gamma\|=8$). |
| **R2-S2** | Part V (`NonCircular`, `(E)`) | Existential block-removal alone admits `"p because p"` with `k_law` deletion, dummy-port-padded clamps, and `"bell beside tide"`. | Formalize `NonCircular` explicitly as `NC+`: (`NC-1`) isolate query-connected factor(s) $\Gamma_{\mathcal{Q},i}$; (`NC-2a`) forbid unanalysed boundary copies; (`NC-2b'`) require answer variation not mediated solely by overwriting standalone clamping components $\operatorname{Clamp}(\Gamma_{\mathcal{Q},i})$; (`NC-3`) require block-removal witness inside $\Gamma_{\mathcal{Q},i}$. | **Theorem NC-1**; all 4 false-pass loopholes rejected in [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json) lines 446–501. |
| **R2-S3** | Part II (`(K)`) | Part II calls value translations $g_v: X_v \to X'_{f(v)}$ *"value translations"* without stating bijectivity explicitly in the bullet list. | State explicitly in `(K)` that each $g_v: X_v \leftrightarrow X'_{f(v)}$ is a **bijection** (necessary for symmetry/transitivity of component equivalence). | **Theorem K-1** (`non_bijective_gv_symmetry_failure`). |
| **R2-S4** | Part IV–VI & Part 0 Grievance 5 | Empty-solution clusters mask failures under $U_1 \sqcup U_2$; naive treewidth claims on $E$ ignore hidden anchor separators; causal abstraction vs. `(F1)` relation was open (`Audit 03 C1`). | State cluster factorization inside each connected component of $G_\Gamma$, require joint $G_{D\cup E\cup\pi}$ separator injectivity for bag-to-global gluing, and document **Theorem CA-2** separating power-set `(F1)` from whole-model exact causal abstraction. | **Theorem 1** (`empty_mask_edge_case`), **Theorem C-2** (`separator_injectivity_refutation`), **Theorem CA-2**. |
| **R2-S5** | Part V (`NonCircular`), Part VI (`S_{E,p}`) | Block removal comparing $(a,b)$ to $(1,b)$ implicitly presupposes $(1,b)\in C$; monotone/block theorem application requires explicit upward-closure + $\Gamma\in\mathsf{S}$ guards (`Audit 01 m3`). | Require boundary-baseline pairing $(a,b)\in C \implies (1,b)\in C$ (aligning with Track R1 `CS2`) and enforce the 3-hypothesis monotone dualization guard (`Γ` finite, `Γ ∈ S`, upward closure) before hitting-set dualization. | Verified in `eval_noncircular_strengthened` and Clingo `clingo_interference`. |

---

## 8. Reproducibility & Verification Provenance

- **Scratch Benchmark Suite (re-runnable via pinned venv `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/venv/bin/python`):**
  - [`r2_solver_benchmarks.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_solver_benchmarks.py) (`--rq all`, producing [`r2_results.json`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_results.json))
  - [`r2_rq22_rq23.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq22_rq23.py) (`RQ2.2` & `RQ2.3`)
  - [`r2_rq24_rq25.py`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/79fb5d03-a2dc-43e4-9a87-f68793a8cda2/scratch/gaps_research/r2_rq24_rq25.py) (`RQ2.4` & `RQ2.5`)
- **Verified Literature & Tool Records (`23` entries in [`semantics/research/verification/02_solver_algorithms_z3_clingo.json`](file:///home/antigravity/aaronhepi76-hue/Computational-Semantics/semantics/research/verification/02_solver_algorithms_z3_clingo.json)):**
  - Causal Abstraction: `rubenstein2017causal`, `beckers2019abstracting`, `beckers2019approximate`, `rischel2021compositional`, `geiger2025causala`.
  - Complexity & Parameterized Bounds: `stockmeyer1976polynomial`, `eiter1995complexity`, `eiter1992complexity`, `bylander1991computational`, `nordh2008what`, `fellows2012parameterized`, `vanrooij2008tractable`, `adolfi2025computational`, `pan2006fixed`.
  - SMT, ASP, MUS Dualization & ATMS: `demoura2008z3`, `ge2009complete`, `gebser2019multi`, `liffiton2013enumerating`, `ignatiev2015smallest`, `dekleer1986assumption`, `reiter1987foundations`, `clingo58docs`, `z3guide2026`.
