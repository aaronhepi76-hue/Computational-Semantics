---
title: "Audit 00: Summary of audits of Symbolic Languages for Fable Harness"
created: 2026-12-05
status: verified
method: >-
  LLM-assisted synthesis of the three verified audits (semantic fidelity, citations
  and tool claims, and repository crosswalk) against both source documents; no auditing
  model names or versions are recorded.
sources:
  - semantics/claude_fable_semantics.md
  - semantics/research/symbolic_languages_for_fable_harness.md
  - semantics/audit/01_fidelity_to_semantics.md
  - semantics/audit/02_citations_and_tool_claims.md
  - semantics/audit/03_repo_crosswalk.md
layer: semantics (outside the literature-review layers; see semantics/README.md)
---

# Audit 00: Summary of audits of Symbolic Languages for Fable Harness

This summary synthesizes the three independent audits of the owner-supplied Google Doc
*Symbolic Languages and Harness Architectures for Claude Fable Semantics*
([`symbolic_languages_for_fable_harness.md`](../research/symbolic_languages_for_fable_harness.md),
hereafter "the doc") against the *Claude Fable Semantics*
([`claude_fable_semantics.md`](../claude_fable_semantics.md), hereafter "CFS" or "the semantics"),
live external sources, and the verified literature-review layer of this repository:

- [`01_fidelity_to_semantics.md`](01_fidelity_to_semantics.md) — fidelity of the doc's
  specifications and execution trace to CFS Parts 0–XVI (status: `verified`).
- [`02_citations_and_tool_claims.md`](02_citations_and_tool_claims.md) — existence,
  link status, source quality, benchmark accuracy, and tool-capability claims across
  Works cited #1–#126 (status: `verified`).
- [`03_repo_crosswalk.md`](03_repo_crosswalk.md) — one-way crosswalk from the
  repository's 21 verified research notes, 2,578 verification records, and tooling to
  the doc and CFS under ADR-0004 (status: `verified`).

---

## Overall verdict on the Google Doc

**Do not use the doc as a build specification or engineering baseline in its current form.**
The doc is a promising architectural survey whose core automated-solver choices (**Z3** and
**cvc5** for SMT/QE and finite relations, **Clingo 5.8** for non-monotonic support and
refutation receipts, **Lean 4** for dependent index checking and formal proofs,
**llguidance** / **XGrammar 2** for structured CFS-IR output, and **pyvene** for DAS) are
grounded in real, verified tooling (0 fabricated citations and 0 dead links across all
126 entries), and it accurately translates **Part II organizations**, **component fidelity
`(F1)`** (including why `(F1)` must range over every nonempty subset `U ⊆ Γ`), **Part VI
support and interference**, **Part IX `(K3)`/receipts**, **declared indices**, and the
numeric cases of **Derivations 9 and 10**.

However, the doc fails as a faithful CFS specification and contains material engineering
errors:

1. **It narrows CFS to fidelity checking and omits what creativity attributions depend on
   (Audit 01).** Provenance (`Sel / Con / Ind / Dec / Acc`), construction witnesses,
   ownership under a declared boundary `β`, and relay-versus-reconstruction are absent from
   every formal requirement and stack row (**C1**); three of the five conditions of
   `Account` (`(A)`/query, non-circular dependence, and non-vacuity) are missing (**C2**);
   and trace step 6 unconditionally "certifies" `(EK)` even though Derivation 10 makes `(G)`,
   `(P)`, and `(EK)` conditional on physical history facts supplied only by `Θ` (**C3**).
   Several tool mappings also compute the wrong mathematical relation (kinds as wiring
   automorphisms **M3**, admitted edits as DPO graph rewrites **M4**, `(New)` as
   univalence/saturation **M5**, `(RC)` as harness reflection **M6**, and Derivation 11 as
   operadic gluing **M11**).
2. **It contains concrete library, version, and benchmark errors (Audit 02).** Most
   notably, it misstates **NNsight 0.8 + vLLM** capabilities (autograd `.backward()` raises
   `NotImplementedError` on vLLM, `taps` refuse full CUDA graphs, and `v0.8.2` edits
   *logits* rather than hidden activations after grammar masks), misattributes ITPEval
   statement-verification numbers (`31.3%` belongs to HOL Light, not Rocq), confounds a
   cross-system MiniF2F comparison (`#28` ran different LLMs per ITP), attributes `assume`
   to `MiniZinc 2.9.7` instead of `2.10.0+`, and overstates **AlgebraicJulia** / **`catlog`**
   capabilities (`GATlab.jl` v0.2.4 ships no e-graphs, `AlgebraicRelations.jl` has no
   `oapply`, `CSetAutomorphisms.jl` is pinned to `Catlab 0.14`, and `catlog` does not
   implement DOTS).
3. **It relies on syntactic constraints and unconstrained neural probes where verified
   cognitive-science and neurosymbolic evidence shows they fail (Audit 03).** Constrained
   decoding fixes syntax without solving semantic mistranslation (`Planetarium`: 96.1%
   parseable vs 24.8% semantically correct), LLM verdicts break relabelling invariance unless
   metamorphic tests are added, and DAS/IIA cannot certify `Org_ℓ` without an explicitly
   constrained alignment class and multi-criterion controls.

---

## Audit counts and top findings

| Audit | Scope | Counts | Headline takeaway |
|---|---|---|---|
| **01: Fidelity to CFS** | CFS Parts 0–XVI vs doc §§1–5, stacks, neural section, trace | **3 critical**, **12 major** (note: **M12 is arguable**, not settled), **15 minor** | Part II, `(F1)`, Part VI, `(K3)`, indices, and Derivations 9–10 numbers are faithful; provenance, 3/5 of Account, `Θ`/`𝒩` split, Part XV, and conditional `(EK)` are missing or misstated; 5 key tool-to-construct mappings compute the wrong relation. |
| **02: Citations & tool claims** | Works cited #1–#126, benchmark figures, tool/library docs & repos | **97 verified**, **8 verified (bot wall)**, **10 corrected**, **11 unsupported**, **0 not found**, **0 dead links** | All 126 entries are real, but 10 misstate numbers/versions/capabilities, 11 are unsupported (7 orphans incl. 1 broken search URL; 4 mismatched claims), 18 are low-quality/secondary sources, 2 are AI digests, and NNsight/AlgebraicJulia/`catlog` claims contain concrete errors. |
| **03: Repository crosswalk** | 21 verified notes, 2,578 verification JSONs, repo scripts/workflows | **2/126** doc citations in review; **80** verified/corrected keys mapped in **6 areas (A–F)** + tooling **(G)** | Most formal/software sections have no overlap with the cognitive-science review; the review supplies critical challenges on autoformalization, DAS/IIA limits, complexity bounds, and invariance tests, plus empirical parallels for test design. |

### 1. Fidelity to the semantics (`01_fidelity_to_semantics.md`)

- **What is faithful (retain):** `D = (V, (X_v), J, B, A, L)` as an undirected solution
  presheaf `(O)` admitting cycles, multiple solutions, and empty solutions; derived roles
  (`s = h cot θ`) and `Repl(a)` composition; `(K)` edit-signatures eliminating declared
  kinds; exact `(F1)` and its 3-component counterexample; `(S)` non-monotonicity and
  interference (`∅ ∉ S`); `(K3)` and receipt independence; declared-index discipline;
  Derivation 9 numbers; Derivation 10 occupancy sequences and relative-consistency framing;
  and proper avoidance of `"really explains"` / `"is a cause"` predicates or an anchoring
  condition.
- **Critical findings (C1–C3):**
  - **C1 (Provenance missing):** No formal requirement or stack row models
    `Sel / Con / Ind / Dec / Acc` (applied in order), `𝒯`, `μ`, `H`, `ρ`, construction
    witnesses, `Dir(t,c,D)`, contract provenance `ρ_p`, ownership under `β`, or
    relay-vs-reconstruction. Generate-and-filter loops fall under `Selected` unless the
    target is represented for a critic, LLM outputs from training data may be relay, and
    human/external-LLM edits are outside contributions. The `(CreateEK)` label on Stack A
    and archetype 3 must be withdrawn.
  - **C2 (Account reduced to fidelity):** `(E)` requires `(F1) ∧ (F2) ∧ (A) ∧ NonCircular
    ∧ NonVacuous` (Attack A). The doc omits `p = (D, C, b_0, 𝒬, O_p, ρ_p)`, query `𝒬` /
    `(A)`, the non-circularity witness (except once in step 6), and non-vacuity (`Sol_D(1,
    b_0) ≠ ∅`, stated scope for every excluded edit, relabeling-only rejection).
  - **C3 (Unconditional `(EK)` certification in trace step 6):** Derivation 10 makes `(G)`,
    `(P)`, and `(EK)` conditional on history facts supplied only by `Θ` (owned subhistory,
    nontrivial binding construction, prior repertoire, active route, retention under
    `(CT1)`), and trace step 6 omits the declared obligations `O` and `P`. Step 6 must
    output `(EK)` only *given stipulated history inputs*.
- **Major findings (M1–M12) — including verification caveat on M12:**
  - **M1 (`Θ` and `𝒩` primitives):** `𝒩` is mislisted as a declared input alongside `O, P`,
    `(Q)` is omitted from the dependence base, and `Θ` is not established as the sole
    external interface for `Org_ℓ`, provenance, ownership, active routes, and retention.
  - **M2 (Neural audit):** Post-hoc DAS alignments are neither `Org_ℓ(o)` nor production
    transports with directed provenance, `β` and `ℓ` must be declared before attribution,
    and aggregate IIA violates `(FS)`'s **per-contrast-class** scoring rule.
  - **M3 (Kinds ≠ wiring automorphisms):** `CSetAutomorphisms` / Nauty inspects wiring
    topology and labels rather than `(a, b, L_j(a,b))` signature correspondences `α : C → C'`.
  - **M4 (Admitted edits ≠ DPO graph rewrites):** Admitted edits replace relations over fixed
    `V`, `J`, and footprints (`Repl(a)`, deletion = full relation). `SchUWD` drops `B`, `A`,
    `L(a,b)`, and partial composition. DPO rewriting belongs to organization edits `υ ∈ 𝒱`
    or new candidates.
  - **M5 (`(New)` and `≡_ℓ`):** `RepSet_{<e}` is derived from `Deploy` across history (not
    just `S_0`); `≡_ℓ` forbids coarsenings (which equational saturation can introduce) and
    preserves carrier-grain distinctions (which univalence erases).
  - **M6 (`(RC)` ≠ harness reflection):** `(RC)` quantifies over owned continuations of a
    *modelled system* (`∀ n < ω`), with criticism and operative return; Maude/Racket
    reflection gives depth and `"nothing about criticism"`, and finite runs never certify
    universality.
  - **M7 & M8 (Trace steps 4–5):** Step 4 recasts a *selection* failure on restricted `𝒯`
    as `(K1)` criticism and omits the richer-population repair caveat; step 5 checks `(F1)`
    only (omitting `(F2)` and `τ` homomorphism rules), adds an unmentioned `k_sens`, gives
    per-pair counts as global, and skips the construction witness.
  - **M9 (Index safety):** Type indexing checks contract changes, not non-vacuity scope
    ledgers or timing of normal conditions relative to failure; Stack A has no index-safety
    component.
  - **M10 (Part XV missing):** CFS is called `"axioms"` rather than a constitutive conjecture
    with Attacks A–E and defeasible theorems needing a refutation workbench.
  - **M11 (Derivation 11 misattributed):** Derivation 11 composes *transports* (`t' ∘ t`)
    with exposure completeness on `∂λ(k)`, not subsystem operadic gluing (`oapply`), and
    warns that composed fidelity does not automatically yield an account.
  - **M12 (Trace step 2 role claim — *arguable, not settled*):** Audit 01 argues that
    `occ[2] is downstream of p1[0] and v1[1]` does not follow on Derivation 10's contract
    because `occlude(c)` alters the reporting relation rather than setting `occ[2]` alone.
    Per independent verification (#8), this finding is **arguable rather than settled**,
    because occlusion does partly fix occupancy; revise or annotate the trace explicitly
    either by adding an occupancy-setting edit or flagging the interpretive choice.
- **Minor findings (m1–m15):** Imprecise input/observation definitions (`m1`), unflagged
  finiteness assumptions (`m2`), incomplete hypotheses (`Γ` finite, `Γ ∈ S`) for the Finite
  Monotone/Block theorems (`m3`), `(CT2)` post-fixed-point wording (`m4`), invented CFS labels
  such as `"Four planes"` / `"CFS-IR"` / `"CFS axioms"` (`m5`), modulo-6 ring vs bounded line
  (`m6`), step 3 violation/expectation conflation (`m7`), step 6 Derivation 7 vs Derivation 2
  and `"object"` kind conflation (`m8`), overstated ATMS-vs-receipts match (`m9`), §3
  background-fixed assumption and unproved treewidth claim (`m10`), sparse Part VII
  coverage (`m11`), incomplete Part VI (`Boundary`, `Pres(F)`, Soufflé single tree vs
  redundant supports, `m12`), under-specified Reason use (`m13`), omitted Part IV
  tracking/malfunction/designed-error concepts (`m14`), and omitted time-indexed fidelity
  under target feedback (`m15`).

### 2. Citations, benchmarks, and tool capabilities (`02_citations_and_tool_claims.md`)

- **Works cited verification (#1–#126):** **97** `verified`, **8** `verified (bot wall)`
  (`#4, #25, #30, #33, #87, #90, #116, #119`), **10** `corrected` (`#1, #26, #28, #53, #54,
  #63, #69, #76, #80, #117`), **11** `unsupported` (`#2, #27, #34, #36, #41, #46, #66, #81,
  #82, #101, #115`), **0** `exists (bot wall; claim unverified)`, **0** `not found`, **0**
  `dead link`. (Three `maude.lcc.uma.es` URLs #93/#94/#96 failed local VM TLS CA check but
  return HTTP 200 with `curl -k`; #88 timed out in `curl` but resolved via `google:browse`.)
- **Top tool-capability errors:**
  1. **NNsight 0.8 + vLLM (L115, L127; #25, #124–#126):** `.backward()` / `.grad` raises
     `NotImplementedError` on vLLM (`TransformersModel` only); `taps` refuse full CUDA
     graphs at engine build (supporting piecewise/default modes, not `enforce_eager=True`);
     `v0.8.2` reads/edits **logits** after grammar masks rather than hidden activations;
     `0.8.0–0.8.2` pin `vLLM 0.27` while `0.8.3–0.8.4` move to `vLLM 0.33`.
  2. **AlgebraicJulia & `catlog` (L70–L72, L124, L139–140; #14, #15, #53, #54, #63):**
     `GATlab.jl` v0.2.4 lacks e-graph normalization; `AlgebraicRelations.jl` exposes
     `@query`/`to_sql`, not `oapply`; `CSetAutomorphisms.jl` (v0.1.4) is pinned to `Catlab
     0.14` / `Julia 1.6` and cannot co-install with `Catlab 0.17.7` / `AlgebraicRewriting
     0.5.1` (`ACSets.jl` v0.2.29 `NautyACSetsExt` supersedes it, without `VarACSets`);
     `catlog` implements `dbl`, `tt`, `wd::undirected`, and `egglog_util`, **not** DOTS.
  3. **Solvers, Rosette, and `miniKanren` (L76–L78, L88, L138; #1, #76, #80, #81, #100):**
     `assume` / `%%%mzn-core` landed in `MiniZinc 2.10.0` (not `2.9.7`); `clingo-lpx` does
     not implement `!=` or body guards (and its efficiency caveat concerns `--propagate-bounds`
     with no SMT/MIP benchmark); `{Kanren}` (`#81`) is set/alist constraints, whereas Jin et
     al. (`#1`) supports `==`/`=/=`/type constraints and user relations in `body` (with
     unproved soundness); Rosette `synthesize` forbids quantifiers in `pre`/`post`; Z3 and
     Rosette unsat cores require explicit minimization for *minimal* cores.
- **Benchmark corrections & source quality:**
  - **ITPEval (#117, L109):** Statement verification is **Rocq `32.7% / 31.7%`**, **HOL
    Light `31.3% / 32.4%`**, Lean 4 `10.8–11.4%` (`31.3%` was misattributed to Rocq).
  - **TreeThink MiniF2F (#28, L109):** Figures match Table 3 (`49.4%/57.4%` Lean 4,
    `42.2%/65.1%` Isabelle, `0.8–2.0%` Rocq), but `#28` ran different LLMs per ITP
    (`DeepSeekProverV2-7B`, `Qwen2.5-Coder-14B-Instruct`, `Qwen3.5-9B`).
  - **CMU Real QE (#26, #69, #66, L76):** `322`/`191`/`304` come from FM **2021** (`#69`)
    and single-author 2023 thesis (`#26`) in **virtual-substitution mode only**; `#66` (LRA
    FM/FMplex) does not support it.
  - **Negation (#114, L108):** `59–74%` and `>50%` shuffle flips apply to open-source
    models, omitting two proprietary models that scored `100%`.
  - **Verified exact:** Logic-LM (`#111`: `79.9%→85.8%`, `32.6%→39.8%`), ASP-Bench
    `NL-ASP-200` quote (`#29`: `58.5%`), `llguidance` (`#21`: `~50 µs`/token), `XGrammar 2`
    (`#22`, `#118`: May 2026).
  - **Bibliography & formatting cleanup:** 1 broken search redirect (`#34`), 6 other
    unused orphans (`#2, #27, #36, #41, #46, #115`), 2 AI-generated pages (`#83`, `#108`),
    18 low-quality/secondary blogs/forums/slides/directories, 3 promotional pages (`#102,
    #106, #107`), 4 duplicate/overlapping pairs (`#87≡#47`, `#113≡#112`, `#106≡#107`,
    `#69→#26`), plus `{Kanren}` (L78), `egglo[span_165]...g` (L97), stray `?` (`#69`), and
    missing title (`#113`).

### 3. Repository crosswalk (`03_repo_crosswalk.md`)

- **Coverage & overlap:** Across 21 verified research notes and **2,578 verification
  records**, **only 2 of the doc's 126 Works cited** appear (`geiger2024finding` = #24,
  `pan2023logiclm` = #111), and none of the doc's core symbolic tools is evaluated in the
  review (`Z3` and `Lean 4` appear only as background citations). This is expected under
  ADR-0004: the review is scoped for cognitive science, not harness engineering.
- **Six ways the verified review helps (80 unique keys mapped, 100% status-checked):**
  - **A (Neurosymbolic interface & Stack A, note 11):** Confirms Logic-LM executability but
    warns that solver syntax loops leave semantic mistranslation unsolved (`A1`), directly
    challenges CFG-only CFS-IR via Planetarium (`zuo2025planetarium`: 96.1% parseable / 94.4%
    solvable vs **24.8% semantically correct**, `A2`), and supplies LLM-Modulo / formalise-and-solve
    / Kautz-boundary precedents (`A3–A6`; noting Seed-Prover 99.6% preprint vs 88.1–88.9% on
    MiniF2F).
  - **B (Physical-module audit, note 12):** Beyond linear-subspace assumptions, pairing cost,
    and illusions, documents **7 fundamental limits** (dormant pathways, unconstrained
    non-linear triviality, parasite features, non-identifiability, metric fragility,
    NP-hard circuit discovery, onion representations, `B2`) and provides Note 12's
    **9-criterion implementation checklist** (`B3`).
  - **C (Causal-abstraction prior art, note 12):** Identifies Rubenstein et al. (2017),
    Beckers & Halpern (2019), Rischel & Weichwald (2021), and Geiger et al. (2025a/b) as
    prior art CFS should compare against, plus Geiger–Harding–Icard's triviality challenge
    for computing `Org_ℓ` (`C1–C2`).
  - **D (Test-episode design, notes 05 & 16):** Supplies cognitive test templates beyond
    Derivation 10 (capacity limits of 3–5 objects, tunnel effect, two-system conflicts, PLATO
    with supplied vs constructed masks), while keeping Derivation 10's formal witness status
    separate from VOE empirical caveats (`D1–D3`).
  - **E (Complexity parameters, notes 11 & 18):** Confirms neighbouring $\Sigma_2^P / \Pi_2^P$
    abduction/revision and PSPACE STRIPS bounds and motivates naming explicit FPT
    parameters for selector folding and treewidth localization (`E1`).
  - **F (Metamorphic & invariance diagnostics, notes 09, 12, 13, 19):** Recommends random
    relabelling invariance tests (`Mystery Blocksworld` 0.16% vs 34.6%, `F1`) to enforce
    Derivation 8 on LLM components, causal-reasoning profiles (`CLadder` P1–P4, `F2`) matching
    Part IX Reason use, and Myhill–Nerode state-distinction tests (`F3`).
  - **G (Tooling reuse & caution):** `scripts/validate_repo.py` (`check_semantics()`)
    already enforces the ADR-0004 firewall; `workflows/research.js` verifier prompt/schema is
    reusable as protocol text; **do not** run `scripts/verify_bib.py` on `semantics/`. Do
    not conflate Marr levels (`[Marr:C|A|I]`) with CFS grain `ℓ`.

---

## Unified prioritized roadmap

### Phase 1: Revise the Google Doc before building against it

1. **Restore missing CFS foundations and split `Θ` / `𝒩` (Audit 01 C1, C2, M1, M9, M10):**
   - Open the requirements with Part XIV's primitive / index / declared-input / derived
     dependence table; isolate `Θ` (sole source for `Org_ℓ`, provenance, ownership, active
     routes, retention) and `𝒩`.
   - Add a **Provenance** requirement and stack row (`Sel / Con / Ind / Dec / Acc` applied in
     order, construction witnesses, declared boundary `β`, relay-vs-reconstruction test);
     withdraw `(CreateEK)` from Stack A and archetype 3.
   - Add **§1a Questions and Account**: `p = (D, C, b_0, 𝒬, O_p, ρ_p)`, `(A)`,
     non-circularity witness search, non-vacuity scope ledger, timestamped normal
     conditions, and an index-safety module for Stack A.
   - Replace `"CFS axioms"` with `"definitions and conjectured characterization"` and add a
     **Part XV refutation workbench** (Attacks A–E and small-instance theorem checks).
2. **Fix the computed relations and trace errors (Audit 01 C3, M3–M8, M11–M12, m1–m15):**
   - Represent admitted edits as relation replacement over fixed wiring (`Repl(a)`, deletion =
     full relation), reserving DPO rewriting for `υ ∈ 𝒱` or new candidates (**M4**).
   - Define kinds `(K)` over signature correspondences `(α, f)` with labels stripped (**M3**),
     derive `RepSet_{<e}` from `Deploy` and restrict `≡_ℓ` to invertible grain-bound recodings
     (**M5**), and map Derivation 11 onto transport composition (`t' ∘ t`) with exposure
     completeness (**M11**).
   - Separate checking `(RC)` from having `(RC)` and drop the claim that reflection realizes
     `(RC)` (**M6**).
   - Rewrite trace step 6 as a conditional `(EK)` check over declared `O, P` and stipulated
     `Θ` history inputs (**C3**); fix steps 4–5 (selection failure + richer-population caveat,
     separate `(F2)` and `τ` checks, `k_sens` disclosure, per-pair counts, construction
     witness; **M7, M8**); resolve step 2's arguable downstream claim by adding an
     occupancy-setting edit or flagging the interpretive choice (**M12**, #8 caveat); fix
     minor items `m1–m15` (bounded 6-cell line, theorem hypotheses `Γ` finite and `Γ ∈ S`,
     ATMS receipts constraints, Part VII & Part IV coverage, time-indexed fidelity).
3. **Fix NNsight, AlgebraicJulia/`catlog`, solver, and benchmark errors (Audit 02 + 03):**
   - Correct **NNsight 0.8 + vLLM** claims (no `.backward()`/`.grad` on vLLM, no full CUDA
     graphs with `taps`, logit reads/edits after grammar masks, `0.8.0–0.8.2` vs
     `0.8.3–0.8.4` vLLM split).
   - Fix **AlgebraicJulia / `catlog`**: drop e-graphs from `GATlab.jl`, drop `oapply` from
     `AlgebraicRelations.jl`, replace `CSetAutomorphisms.jl` with `ACSets.jl`
     `NautyACSetsExt` (noting `VarACSets` limit), and distinguish `catlog` from DOTS (`#63`).
   - Fix **ITPEval** (`Rocq 31.7–32.7%`, `HOL Light 31.3–32.4%`), qualify **TreeThink**
     per-ITP model differences (`#28`), fix **MiniZinc `2.10.0+`**, **`clingo-lpx`**,
     **Rosette `synthesize`**, **`miniKanren`** (`#1` vs `#81`), **CMU QE** (`FM 2021` +
     `2023` thesis, VS-only), and **Bao et al. `#114`** (`100%` proprietary caveat).
   - Add **semantic checks beyond grammar masks** (Audit 03 `A1–A2`, `F1`), **Note 12's
     9-criterion audit protocol + per-contrast-class `(FS)`** (`M2`, Audit 03 `B2–B3`),
     explicit **complexity parameters** (`E1`), and a clear boundary between **Marr levels**
     and **grain `ℓ`**.
4. **Clean up bibliography and export artifacts (Audit 02):**
   - Remove broken `#34` and unused orphans (`#2, #27, #36, #41, #46, #115`), deduplicate
     (`#87`, `#113`, `#106`), replace AI-generated/low-quality secondary citations (`#4, #82,
     #83, #89, #90, #99, #101, #108, #119, #122, #123, #126`) with primary papers/docs, and
     fix `{Kanren}` (L78), `egglo[span_165]...g` (L97), `#69` stray `?`, and `#113` title.

### Phase 2: Staged build roadmap for the CFS harness

Build strictly in Part XIV's dependence order so no downstream attribution rests on
unverified assumptions:

1. **Stage 1 — Core Organization, Question, and Account Kernel (`(O)`, `(Q)`, `(K)`, `(E)`):**
   - Implement explicit `Θ` and `𝒩` input interfaces so physical/normative stipulations are
     always tagged `"given"` rather than inferred.
   - Implement undirected organizations `(O)` with fixed `V`, `J`, footprints, `Repl(a)`,
     and partial edit composition (Z3Py/cvc5 finite relations, plus `ACSets.jl` with fixed
     tables), signature-based kind equivalence `(K)` (label-stripped), and all five `(E)`
     conditions (`(F1)`, `(F2)`, `(A)`, non-circularity witness search, non-vacuity scope
     ledger + timestamped normal conditions). State finite-fragment bounds and complexity
     parameters explicitly.
2. **Stage 2 — Provenance, Non-Monotonic Support, Composition, and Refutation Workbench:**
   - Implement the ordered provenance engine (`Sel → Con → Ind → Dec → Acc`), construction
     witness schema, boundary/ownership `(β, Ω)` ledger, and relay-vs-reconstruction test;
     compute `RepSet_{<e}` from `Deploy` and check invertible grain-bound recoding `≡_ℓ`.
   - Wire **Clingo 5.8** (`#external`, `asprin`) for non-monotonic supports `(S)`, critical
     blocks `(B)`, and `(K2)/(K3)` ATMS receipts with missing-evidence preservation; compose
     faithful transports (`t' ∘ t`) with exposure completeness (Derivation 11); add a **Part XV
     refutation workbench** testing Attacks A–E and small-instance theorem checks.
3. **Stage 3 — Hardened Neurosymbolic Frontend, Index Gatekeeper, and Neural Substrate Audit:**
   - Pair unconstrained LLM deliberation + `llguidance`/`XGrammar 2` CFS-IR with **semantic
     verification** (equivalence against reference specs + random-relabelling metamorphic
     invariance tests per Derivation 8 / Audit 03 `F1`) and **Lean 4** (`v4.22+`, `grind`,
     `coinductive` `Prop` predicates, `Pantograph`/`LeanInteract`) indexing `(E, p, t, Γ, ℓ,
     β, Ω, standard)` statically.
   - Gate neural physical-module audits (**pyvene** DAS + **NNsight 0.8** within its true
     vLLM limits) behind Note 12's 9-criterion checklist and per-contrast-class `(FS)` scoring,
     and validate the assembled harness on multi-object / tunnel-effect / two-system test
     episodes beyond Derivation 10.
