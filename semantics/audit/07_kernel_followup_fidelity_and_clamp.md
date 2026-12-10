---
title: "Audit 07: why fidelity on parts failed in mirror encodings, and whether the clamp rule rejects what the baseline accepts"
created: 2026-12-10
status: draft
baseline: "semantics/claude_fable_semantics.md (not edited)"
method: "LLM-assisted. Three steps by separate agents: (1) a reading of the baseline, the specs and the kernel that stated competing hypotheses for each question and specified six experiments; (2) the experiments, written and run by a separate executor (scripts in 07_repro/); (3) a judging pass that read every script, re-ran all six, compared the outputs with the recorded ones, checked the quotations from the baseline, the specs and the code, ran two small supplementary checks, tried to refute each proposed cause, and wrote this file. Not yet reviewed by the repository owner."
---

# Audit 07: fidelity on parts and the clamp rule

Nothing in this file edits the baseline, a spec, the IR, the kernel, the tests or the probe.
No fix is proposed and no patch is written. Where a change could follow, it is stated as a
decision for the owner. Reports of other agents and recorded outputs were treated as data.

Abbreviations. P1 to P6 are the six notation-probe encodings, in the order of
`docs/superpowers/spikes/2026-12-09-notation-probe/data/encodings.jsonl`. E2-main and E2-fb are
the main and fallback configurations of audit 06's experiment 2. 3A-1, 3A-2, 3B-1 and 3B-2 are
audit 06's stated-behaviour variants. "sub_bg" is `subnetwork_background` and "asm_bg" is
`assembly_background`. "Spec 01", "spec 02" and "spec 03" are the files of that number in
`semantics/spec/`. "Baseline" is `semantics/claude_fable_semantics.md`. Line numbers refer to
the working tree on 2026-12-10. Marr levels are not at issue anywhere in this audit, and nothing
here concerns the grain index of the baseline.

## 1. Scope and method

Audit 06 (`06_reader_guide_comparison_and_kernel_check.md`, section K2 and section 6) left two
questions open. Question A: why does the check of component fidelity, (F1), return false in P2,
P3 and P6 and in E2-main, although each encoding writes the explanation E as a mirror of the
target D? Question B: in mode `strengthened_v1`, the non-circularity check refutes 2d and 3B-1,
although in each an admitted edit that replaces a block of Γ moves the answer and mode
`strict_baseline` certifies. Does the strengthened rule reject cases that the baseline accepts,
and if so, where is the fault?

Step 1 wrote four hypotheses for A (A-H1 encoding, A-H2 spec, A-H3 code, A-H4 a reading of the
baseline) and five for B (B-H1 code, B-H2 whole-codomain equality, B-H3 background in the clamp
model, B-H4 encoding, B-H5 intended), and specified six experiments. Step 2 wrote them as
`semantics/audit/07_repro/x1_*.py` to `x6_*.py`, with shared helpers `_h.py` and `_nc.py`.

The judging pass did the following.

- It read all eight Python files. The "independent enumeration" in `_h.py` (`solve`, `proj`,
  `direct_bg`, `chain_bg`) and `_nc.py` (the class `NC`) uses only the IR classes and the helpers
  `effective_spec`, `eval_dag` and `port_values` of `06_repro/_common.py`, which brute-force the
  finite domains themselves. Neither file calls `verify_f1_portfolio`, `eval_noncircular`,
  `_intersecting_subnetwork_bg`, `finite_proj_set`, `finite_sol_subnetwork` or
  `try_finite_eval_noncircular_answers` for any quantity it computes. The logging wrapper in
  `x3_clamp_case_by_case.py` (`logging_finite`) returns every value it wraps unchanged.
- It re-ran all six scripts. So that the recorded files in `07_repro/out/` would not be
  overwritten, it ran copies in the git-ignored working folder
  `.superpowers/audit/2026-12-10-kernel-followup/rerun3/`, changing one line (`REPO` in `_h.py`
  set to the repository root, since the copy lives elsewhere). Five of the six JSON outputs are
  byte-for-byte identical to the recorded ones. In `x2_f1_smallest_case.json` the only
  difference is the file path inside one recorded traceback. Run times were 2 to 33 seconds. No
  run timed out.
- It checked every quotation used below against the files.
- It ran two supplementary checks of its own, `j1_whole_codomain_restater.py` and
  `j2_touch_reading.py`, kept in the same working folder (outputs `j1_*.txt` and `j2_*.txt`).
  They were written to try to refute a proposed cause for Question B and are reported in
  section 3.

**Whether the scripts test what was asked.** All six count, with three qualifications.

- Experiment 2, change (v) for P2 ("the relation of z_in under do_z0 replaced by `full_rel`")
  cannot be run as written: the IR rejects a port-set edit whose relation is not a pure
  cylinder, and `full_rel` under a port-set tag raises `PortSetCylinderError` at compile time
  (recorded as v-a). The executor's substitute (v-b) also retypes the edit as a relation
  replacement, so it changes two things at once. It is reported but given little weight.
- Experiment 3 could not log the kernel's clamp and pair queries for 3B-1 itself: the
  tabulated twin has nine ports and the finite path declines above eight, so the kernel used the
  Z3 path. The query-level comparison was done on an eight-port reduction of 3B-1 (seven queries,
  all equal to the enumeration). For the original 3B-1 and its nine-port twin, only the verdict,
  clause, factor and clamp list were compared, and they agree.
- Experiment 1 adds one variant the hand-off did not ask for (every sub_bg part that is not
  `full_rel` at any contract pair moved into Γ). It is labelled as extra and is used below only
  to explain the one case in which the requested variant (ii) did not certify.

## 2. Question A: the fidelity check on parts

### What the baseline says

- Line 301: "**Component fidelity.** For every nonempty set \(U\) of active components and every
  \((a,b)\in C\), the relation obtained by imposing the constraints of their anchors together,
  projecting onto the anchors' exposed ports and translating by \(\phi_U\) equals the joint
  relation of \(U\) under the translated edit". Line 304 gives the equation
  \(\phi_U[\operatorname{proj}_{\partial\lambda(U)}\operatorname{Sol}_{\lambda(U)}(a,b)]=\operatorname{Sol}_{E|U}(\tau(a),\sigma(b))\).
- Line 307: "For a single component \(k\) the right-hand side is its own relation,
  \(L_k(\tau(a),\sigma(b))\)."
- Line 299: "Write \(E|\Gamma\) for \(E\) restricted to the components in \(\Gamma\), with any
  declared background held fixed." Line 379 says of \(E|W\): "retain the commitments in \(W\)
  with the named background fixed".
- Line 232: \(\lambda\) "assigns each active component \(k\) of \(E\) an anchor subnetwork".
  Background parts have no anchor in the baseline.

The baseline does not say whether \(E|U\) in (F1) carries the declared background. Call the
reading in which it does not R1, and the reading in which it does (by analogy with lines 299 and
379) R2. Line 307 settles singletons in favour of R1. For \(|U|\ge 2\) the text is silent. The
word "background" occurs in the baseline only at lines 299, 379 and 500 (the last in another
sense), so it gives no further guidance.

### What the specs say

- Spec 03 line 149 (mode `strengthened_v1`): "every component in \(B_{\text{sub}}\) whose
  footprint intersects \(V_U\) is enforced inside `Sol_{E|U}` for every
  \(\varnothing \neq U \subseteq \Gamma\) (including singletons)."
- Spec 03 line 150 (mode `strict_baseline`): "singletons evaluate \(L_k\) per CFS Part V line 307
  (`include_bg_on_singleton=False`), while Stage 1 folded forward check runs across
  \(|U| \ge 2\) and exposes `bg_cex` on pairs." So strict mode also takes reading R2 for pairs.
- Spec 03 line 151: asm_bg holds "Unanchored context, initial-state, or sensor-readout
  components ... and **omitted** from subset `(F1)` joins".
- Spec 02 line 340 describes sub_bg as "`E|U`-internal background ... e.g.
  \(L_{\text{bg}}(w_1, w_2)\) in `bg_cex`" and asm_bg as "unanchored context/input components".
- Spec 01, CFS-S03 (line 122), states the purpose. In `bg_cex`, "\(D\) has independent binary
  ports" and \(E\) adds a background coupling \(w_1 = w_2\) that \(D\) does not have
  (`semantics/research/02_solver_algorithms_z3_clingo.md` line 64). Singletons pass and the pair
  fails forward (F1). Joining sub_bg is meant to catch such a coupling. The same paragraph warns
  that "when unanchored context/input/readout components ... sit in **assembly background** ...,
  forcing them into \(\operatorname{Sol}_{E|U}\) would break forward `(F1)` on subnetworks
  \(U \subsetneq \Gamma\) whose anchors omit those external inputs."
- No spec text adds the target twins of joined background parts to the target side of (F1). No
  spec text tells an encoder that a sub_bg part must not constrain the ports of U beyond what the
  anchors of U already imply.

### What the code does

- `src/fable_harness/kernel/f1_portfolio.py`, `_check_f1_single_subset_compiled`. Line 756 takes
  the target side from the anchors of U only (`lam_j`). Lines 780 to 781 set
  `inc_bg = (cfs_semantics_mode == "strengthened_v1") or (len(subset_list) > 1)` and join the
  sub_bg parts returned by `_intersecting_subnetwork_bg`. Lines 786 to 788 build
  \(\operatorname{Sol}_{\lambda(U)}\) from `lam_j` alone.
- `_intersecting_subnetwork_bg` (lines 624 to 646) returns the sub_bg parts "transitively
  connected to V_subset", that is, the chained reading. Spec 03 line 149 says "whose footprint
  intersects \(V_U\)", the direct reading.
- `finite_eval.py` lines 557 to 558 apply the same `inc_bg` rule on the finite path.
- `check_account` passes only sub_bg to `verify_f1_portfolio` (`f2_a_nc_nv.py` lines 4127 to
  4137). asm_bg never enters (F1).

The code follows spec 03 lines 149 and 150 on which subsets receive background. The one textual
difference (chained in the code, direct in spec 03 line 149) is examined below.

### Evidence

Command: `python3 semantics/audit/07_repro/x1_f1_case_by_case.py` (re-run, output identical).

- At every kernel counterexample, in all nine failing cases (P2, P3, P6, E2-main 2a and 2d,
  3A-1, 3A-2, 3B-1, 3B-2), the independent enumeration gives:
  - L1 (target side, anchors of U only) equals R1 (U alone).
  - L1 differs from R2-direct, R2-chain and R2-all, always in the forward direction: L1 has
    extra rows and never fewer.
  - L2 (anchors of U plus the target twins of the joined background) equals R2-chain.
  - The kernel's witness lies in L1 and not in R2-chain.
  - For P2 at (U = {k_method_X}, do_z0) the sets on (k, kx, z) are: L1 = R1 = all eight rows,
    R2-chain = the four rows with z = false. The joined part k_z_in has relation "z = false"
    under do_z0, and its D twin is outside \(\lambda(U)\).
- The part that causes the failure is not `full_rel` at the counterexample in every case: k_z_in
  (P2); k_blk_in and k_success_rule (P3, 3B-1); k_omega_P (P6); k_cu (E2-main); k_node_n and
  k_verdict (3A-1, 3A-2); and in 3B-2 also k_accept.
- Re-runs with everything else fixed:
  - (i) all sub_bg moved to asm_bg: certified in all nine.
  - (ii) the parts not `full_rel` at the counterexample moved into Γ: certified in eight. P6
    stays refuted at U = {k_freedom_Y}, edit T2_leeway, where a different sub_bg part is not
    `full_rel`. The extra variant (every such part at any pair moved into Γ) certifies all nine.
  - (iii) `strict_baseline`: refuted in all nine, each time at a two-part U.
- An enumeration over every nonempty U ⊆ Γ and every contract pair found L1 ≠ R2-chain at 32 of
  217 (P2), 56 of 252 (P3, 3B-1, 3B-2), 8 of 15 (P6), 32 of 60 (E2-main 2a and 2d) and 3 of 12
  (3A-1, 3A-2) rows. In no row of any case did the direct and the chained join give different
  projections.
- The three encodings that pass (P1, P4, P5) have L1 = R2-chain in every row. In P1, 25 of 30
  rows join a part that is not `full_rel`, but joining never changes the projection on
  \(V_U\).

Command: `python3 semantics/audit/07_repro/x2_f1_smallest_case.py` (re-run, output identical
apart from a path).

- P2 reduces in 21 tries to three ports (z, k, kx), one Γ part method_X (`full_rel`), one sub_bg
  part z_in, and two edits (identity, and do_z0, which gives z_in the relation "z = false").
  Each single change makes (F1) hold: z_in to asm_bg; z_in into Γ; z_in in no list; do_z0
  removed; and `strict_baseline`. (With z_in in no list, `check_account` then fails other checks,
  so that variant is not a working account.)
- P6 reduces in 8 tries to causal_C and freedom_Y in Γ, omega_P in sub_bg, the identity edit
  only. Moving omega_P to asm_bg or into Γ, or making it `full_rel`, makes (F1) hold.
  `strict_baseline` stays refuted with the same counterexample, because U* has two parts.

### Attempts to refute

- *Code defect (A-H3).* The kernel and the enumeration agree at every counterexample and in every
  certified variant. The direct-versus-chained wording difference is real (spec 03 line 149
  against `f1_portfolio.py` lines 624 to 646) but produced no difference in any of the 1,132
  rows enumerated for the nine failing cases. It is not the cause of any verdict here.
- *Does an encoding fault explain every recorded failure?* Yes for all nine. Each failing case
  has a sub_bg part that is not `full_rel` at the counterexample, constrains ports of U, and has
  a target twin outside \(\lambda(U)\). Taking it out of sub_bg removes the failure in every
  case. Variant (ii) of P6 is no exception: it fails on another part with the same property.
- *Could the failure be the baseline's own (F1)?* Only under reading R2. Under R1, a mirror with
  identity \(\pi\) and \(\lambda(k)\) equal to k's twin satisfies (F1) by construction, and the
  enumeration confirms L1 = R1 at every counterexample. Under R2 the baseline's own equation
  fails exactly where the kernel says. The baseline does not choose between R1 and R2 for
  \(|U|\ge 2\), and both specs take R2 for pairs, even in `strict_baseline`.
- *Is the joining stricter than its stated purpose?* The purpose in CFS-S03 is to catch a
  background constraint that the target lacks (`bg_cex`). In the probe and E2-main, the target
  has the twin of every background part. The kernel compares with the anchors only, so it cannot
  tell "absent from D" from "present in D but outside the anchors". By the baseline's own terms,
  (F1) is about anchors, so a constraint outside the anchors is not credited. This is a
  consequence of reading R2, not a departure from the spec. One part of strengthened_v1 does go
  beyond the stated purpose: joining background on singletons. `bg_cex` is caught on pairs, and
  spec 03 line 150 says so for strict mode. This is a declared departure from line 307 (CFS-S03
  proposes amending that line), and it alone decides only the reduced P2 case. In all nine
  original cases strict mode also fails, at a pair.

### Cause, classification and confidence

**Cause.** The encodings put into sub_bg parts that constrain the ports of Γ parts and whose
target twins lie outside the anchors of those parts. These are the input parts z_in, blk_in and
cu, the answer-defining rule success_rule, and the internal constraints omega_P, node_n and
verdict. The kernel joins such a part into the model side of (F1), as spec 03 lines 149 and 150
direct, and joins nothing on the target side, as the baseline's (F1) and the specs direct. A
mirror therefore fails. The probe encoder made this placement by a default rule:
`encode_readings.py` line 545 puts every non-Γ part in sub_bg and sets `assembly_background=[]`,
and `data/encoding_notes.md` line 52 states the rule ("every other E component is in
`subnetwork_background`"). The encoding notes mark each placement as silent, that is, not stated
by the response. E2-main put cu in sub_bg in the same way.

**What a correct encoding must contain.** Every part outside Γ that constrains ports of Γ must
be one of three kinds. An input, context or readout part goes in asm_bg (spec 03 line 151;
spec 02 line 340). A part whose behaviour belongs to the explanation goes in Γ, with its own
anchor. A part in sub_bg must be one whose constraint on the ports of every U it touches is
already implied by the anchors of U. Alternatively, the anchors of the Γ parts must include its
target twin. This last option was computed by enumeration (L2 = R2-chain) but not run through
the kernel. Experiment 1 (i) and (ii) and Experiment 6 (below) show that the first two
placements certify.

**Classification.** Encoding fault (3), together with a gap in the baseline (4). The gap is that
the baseline leaves R1 and R2 open for \(|U|\ge 2\), and the specs take R2 without saying that
this is a choice. It is not a code defect: the kernel does what the specs say. It is not a spec
defect in the sense of a departure from the baseline, with one exception. The spec gives no
warning to an encoder that sub_bg is safe only for constraints the anchors already imply. And
under strengthened_v1 the singleton join goes beyond the stated `bg_cex` purpose, although the
spec declares that departure.

**Confidence: high** for the mechanism and for "encoding fault". Every recorded failure is
explained. Every single change predicted to remove a failure did remove it. The enumeration is
independent of the kernel. **Medium** for the claim that there is no spec defect, because it
rests on reading R2. If the owner intends R1 for all U, then spec 03 lines 149 and 150, and
CFS-S03, are stricter than the baseline for every U, and the classification becomes spec defect
(2) plus encoding fault (3).

## 3. Question B: the clamp rule

### What the baseline says

- Line 325: "**Non-circular dependence.** The answer follows by evaluating \(E|\Gamma\) under its
  independent boundary conditions. The target's answer does not appear, at the declared grain, as
  an unanalysed boundary input or as a component; moving an assertion from an input slot into a
  component named "law" does not discharge this. There exists \((a,b)\in C\) that removes or
  replaces a nonempty block of \(\Gamma\) while preserving the other boundary conditions, and that
  does not itself set the queried port, under which the answer profile changes or ceases to be
  determined in the claimed way."
- Line 343: "\"\(p\) because \(p\)\" fails non-circular dependence. So does an account whose only
  substantive component restates the answer it was asked for, though overwriting that component
  would change the answer".
- Line 664 (Attack A): "conclusion-as-premise, and an answer that moves only when it is
  overwritten, fail non-circular dependence."

The baseline has no notion of a clamp defined by equality of answers.

### What the specs say

- Spec 01, CFS-S01, NC-2b′ (line 77): "Let \(\operatorname{Clamp}(\Gamma_{\mathcal Q, i}) = \{k \in
  \Gamma_{\mathcal Q, i} : \operatorname{Ans}_{E|\{k\}, i}(\tau(1), \sigma(b_0)) =
  \operatorname{Ans}_{p, i}(1, b_0)\}\)". It then requires a pair whose edit changes the answer and
  does not act "solely by replacing/deleting components in" the clamps. The pathologies it was
  introduced for (spec 01 lines 71 to 72) are "p because p" with the law deleted, its
  dummy-port-padded form, `Cand_dummy_port_lump`, and "bell beside tide".
- Spec 03 line 232, rule NC-F: "component \(k\) of factor \(i\) restates the answer when the whole
  question, asked of the model in which factor \(i\) is replaced by \(k\) alone (with the
  `subnetwork_background` components connected to \(k\) through shared ports, directly or through
  other `subnetwork_background` components) and everything outside factor \(i\) is kept, already
  gives the target's baseline answer." Line 239 gives the formula, and line 241 defines
  `touches_only_clamps`.
- Spec 03 line 245: `strict_baseline` "Evaluates only `NC-2a`, naive `len(V_aux) > 0`, and global
  Clause 2 `NC-3`". The code has no V_aux test in strict mode (audit 05, finding L7-06). It does
  not matter here, since V_aux is nonempty in every case studied.

### What the code does

- `f2_a_nc_nv.py` lines 2955 to 2957 (Z3 clamp) build the clamp model as k, the chained sub_bg of
  k (`_intersecting_subnetwork_bg`) and every part outside factor i. The finite clamp
  (`finite_eval.py` lines 1590 to 1593) builds the same model. The result is compared with the
  target's baseline answer.
- Lines 3608 to 3616: an edit counts as variation only if the answer changes and
  `touches_only_clamps` is false. The test is
  `bool(repl_q) and repl_q.issubset(clamping_set) and not touches_non_q_port`, as in spec 03
  line 241.

### Evidence

Command: `python3 semantics/audit/07_repro/x3_clamp_case_by_case.py` (re-run, output identical).

- In E2-fb 2d, E2-main 2d and 3B-1, the kernel and the enumeration agree on the factor, the clamp
  set, the branch and the verdict in both modes. In 2d they also agree on every logged closure
  query (8 and 7 queries), and in the eight-port reduction of 3B-1 on all 7. Strengthened_v1
  refutes all three at NC-2b branch (iv). `strict_baseline` certifies all three with the warning
  `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK`.
- 2d (fallback). The target's baseline answer on y is {0,1}, the whole codomain. Every one of the
  five Γ parts, alone, gives {0,1} and is a clamp: cu, cf, cv and cw do not touch y at all.
  rep_f replaces cf, sets no port, and moves the answer to {1}. Because cf is a clamp, the edit
  "touches only clamps" and does not count.
- 3B-1. The baseline answer on (blk, succ) is {(Istar,F), (rest,F), (rest,T)}, a proper subset of
  the four tuples. The only clamp is guard1 (relation phi1 ↔ blk = rest), whose clamp model is
  guard1 + blk_in + success_rule + accept. No part alone gives the answer, and the background alone
  (blk_in, accept, success_rule) does not either: it gives all four tuples.
  replace_step1_guard replaces guard1 and changes the answer, but it touches only clamps.
- Baseline wording, by enumeration. (a) The existential clause of line 325 holds in every case:
  rep_f in 2d, replace_step1_guard in 3B-1. (b) In 2d every part alone gives the baseline answer,
  but only in the sense that every part leaves y free. In 3B-1 no part does. (c) The background
  alone does not give the answer in 3B-1. In E2-main 2d it does ({0,1}), in the same degenerate
  sense. (d) No queried port is a declared boundary answer port.
- 3B-1 encoding variants. (i) blk_in, accept and success_rule moved to asm_bg: the clamp set is
  empty, NonCircular is true, and `check_account` certifies in both modes, with all six conjuncts
  true. (ii) success_rule moved into Γ: the clamp set is empty and NonCircular is true in both
  modes, while (F1) fails because blk_in is still in sub_bg.

Command: `python3 semantics/audit/07_repro/x4_whole_codomain.py` (re-run, output identical). In
a chain cu–cf–ch, with only the domain and cu varied:

| Variant | Baseline answer | Whole codomain | Clamps | strengthened_v1 | strict_baseline |
|---|---|---|---|---|---|
| V1 | {0} of {0,1} | no | none | certified | certified |
| V2 | {0,1} of {0,1} | yes | cu, cf, ch | refuted, NC-2b (iv) | certified, with warning |
| V3 | {1} of {0,1} | no | none | refuted, NC-2b (ii) | refuted, NC-3 |
| V4 | {0,1} of {0,1,2} | no | none | certified | certified |
| V5 | {0,1,2} of {0,1,2} | yes | cu, cf, ch | refuted, NC-2b (iv) | certified, with warning |

V4 separates "whole codomain" from "more than one element". Every part becomes a clamp exactly
when the answer is the whole codomain.

Command: `python3 semantics/audit/07_repro/x5_narrower_clamp_readings.py` (re-run, output
identical). Across 44 cases, the kernel's clamp list and verdict equal the D-cur enumeration in
every case. Under the diagnostic definition D-proper (no clamps when the answer is the whole
codomain), every listed pathology and every nc_factor_models refutation is still refuted, while
2d, V2 and V5 certify. D-nobg and D-own (no background in the clamp model) lose
`B-chain-clamp`. 3B-1 is refuted under D-cur and D-proper, and certified under D-nobg and D-own.
On the features: every listed case that is rejected through a clamp has a single-point answer
(f1) and a clamp model that pins the queried ports (f3). 3B-1 and 2d have neither.

Supplementary checks by the judging pass (working folder, not in `07_repro/`):

- `j1_whole_codomain_restater.py` builds a whole-codomain analogue of the padded "p because p":
  one Γ part ky on (y, d), `full_rel` at the baseline, so the answer on y is {0,1}, and one edit
  rep_k that overwrites ky with y = 1. This is "an answer that moves only when it is overwritten"
  (line 664). The kernel refutes it in strengthened_v1 (NC-2b (iv), clamp ky) and certifies it in
  `strict_baseline` with the warning. **Under D-proper it certifies.** The unpadded form (ky on y
  alone) is refuted under every definition at branch (i).
- `j2_touch_reading.py` runs a second diagnostic, D-touch: as D-cur, but k counts as a clamp only
  if its own footprint meets a queried port. Over the 44 cases of Experiment 5 plus the two
  restaters, D-touch gives the same verdict as D-cur in every case except 2d (both
  configurations), V2 and V5, which it certifies, each with ch as the only clamp. It still
  rejects both restaters, every listed pathology, `B-chain-clamp` and 3B-1. D-touch is an
  instrument of this audit. It is not a proposal.

### Attempts to refute

- *Code defect (B-H1).* Refuted: kernel and enumeration agree on clamp sets, pair judgements and
  verdicts in 44 cases, and on every logged closure query.
- *"The whole-codomain clamps are not needed for any purpose" (the strong form of B-H2).* Refuted
  by j1. Exempting whole-codomain answers (D-proper) would admit a whole-codomain restater that
  line 343 and line 664 reject. The equality test is therefore doing real work at whole-codomain
  answers. What it cannot do is tell a part that restates the answer from a part that leaves the
  queried port free because it does not touch it. In 2d, cf, cu, cv and cw are clamps although
  none of them has y in its footprint.
- *Encoding fault for 2d (B-H4).* 2d's `full_rel` cf at the baseline is the test condition audit
  06 set on purpose, not an encoding slip. The rejection persists in V2 and V5, which have no
  `full_rel` part at all. It is not an encoding fault.
- *Intended behaviour for 2d (B-H5).* No listed pathology has a whole-codomain answer, and
  D-touch keeps every listed rejection while accepting 2d. No evidence was found that 2d was meant
  to be rejected.
- *For 3B-1, background in the clamp model as a spec defect (B-H3).* Not supported. The
  background slot of NC-F is needed: without it, `B-chain-clamp`, a listed NC-F test, is accepted.
  guard1 touches the queried port blk, and with its chained background it reproduces the answer.
  This is the shape NC-F was written to catch (a Γ part plus background pins the answer, and the
  only answer-moving Γ edit replaces that part). 3B-1 differs from every listed case only in that
  its answer has three elements (no f1, no f3).
- *For 3B-1, encoding (B-H4).* Supported as a contributing cause. success_rule defines succ, so
  it is a substantive commitment, and the probe encoder placed it in sub_bg by the same default as
  in Question A. With it in Γ or in asm_bg, guard1 is not a clamp and NonCircular is true.

### Cause, classification and confidence

**2d. Cause.** The clamp test of CFS-S01 NC-2b′ and spec 03 line 239 compares answers only. When
the target's baseline answer is the whole codomain of the queried ports, every Γ part whose model
leaves those ports free is a clamp, including parts that do not touch a queried port. Every edit
that replaces only Γ parts then "touches only clamps". The degeneracy is present under every
clamp definition in the history (D-own, the first one, rejects 2d too). **Classification:** spec
defect (2). The code follows the spec. The rule rejects a case that line 325 accepts: the
existential clause holds, and no part restates the answer except in the degenerate sense. It
does so through parts that do not touch the queried port, which no stated purpose requires.
Exempting whole-codomain answers outright would be too permissive (j1).
**Confidence: high** for the mechanism (Experiments 3 and 4, kernel equal to enumeration).
**Medium** for "stricter than its purpose". That rests on two diagnostics run over 46 cases, not
on a proof, and on reading line 343 as covering the whole-codomain restater.

**3B-1. Cause.** NC-F counts guard1, a Γ part on a queried port, as restating the answer because
guard1 together with its chained sub_bg (which includes success_rule, the rule that defines succ)
reproduces the three-element baseline answer. The only answer-moving Γ edit replaces guard1.
This happens only because success_rule is in sub_bg. **Classification:** intended behaviour of
NC-F given the encoding (4), combined with an encoding fault (3). Whether the baseline means to
reject this shape is **undetermined**. The baseline's existential clause accepts 3B-1, and
neither a single part nor the background alone gives the answer. NC-F's reach to a multi-element
answer reproduced only with background is not covered by any listed pathology. Two things would
decide it: the owner's ruling on whether an answer-defining rule may be declared sub_bg at all
(if not, the fault is the encoding alone), and on whether "restates" (line 343) covers an answer
that a Γ part reproduces only together with declared background when the answer is not a single
point. **Confidence: medium.** The mechanism is certain, and the attribution is a matter of the
owner's intent.

**Does the strengthened rule reject what the baseline accepts?** Yes, in both cases, if
"accepts" means the existential clause of line 325 and the plain sense of its other sentences.
That is partly by design: CFS-S01 exists because the existential clause alone accepts "p because
p" (Theorem NC-1). For 2d the extra strictness serves no stated purpose and is a spec defect. For
3B-1 it follows from NC-F as approved, and it falls on an encoding the baseline does not forbid.

## 4. The existence test

**What was stated** (Experiment 6, P5, `x6_p5_existence.py`): the behaviours of audit 06's
variant 3A-2 at the identity edit, in D and its mirror E. These are spec_X: x_nec ∧ (a_det ↔
x_nec); node_n: alt ↔ ¬a_det; spec_Y: free_f ↔ alt; verdict: consistent ↔ free_f. The contract
has the identity and all three edits (T2_inject_chance, T5_rewire_cause, T6_restrict_F), with
`scope_exclusions` empty (checked in the JSON). The query is production on consistent, and
Γ = {spec_X, spec_Y}.

**What certified.** Run 6a (node_n and verdict in asm_bg, sub_bg empty) and run 6b (node_n and
verdict in Γ) each certify in both modes: Account is true, all six conjuncts are true
(ExposureComplete, F1, F2, A, NonCircular, NonVacuous), and there is no counterexample. The baseline answer is {false}. Each
of the three edits moves it to {false, true}, and T5 and T6 replace a Γ part. Experiment 3's
variant (i) of 3B-1 (all background in asm_bg) also certifies in both modes, as do V1 and V4 of
Experiment 4.

**What did not.** Control 6c (node_n and verdict in sub_bg, as the probe had them) is refuted in
both modes by (F1) alone, at U = {k_spec_X, k_spec_Y}, identity edit, forward; NonCircular is
true. Control 6d (the probe's original behaviours: spec_X a_det ↔ x_nec, the other three
`full_rel`, with asm_bg) is refuted by NonCircular: NC-2b (iv) in strengthened_v1 with both Γ
parts as clamps, and NC-3 in strict_baseline. Its answer is {false, true} at every pair, so no
edit moves it.

So a full account of a probe reading does certify in both modes, once the behaviours are stated
and the parts outside Γ are placed in asm_bg or Γ. This shows existence, not that the stated
behaviours are the right reading of the response. They are one choice among readings consistent
with it.

## 5. What follows

Each row names the artifact a cause touches and the decision the owner would face. No fix is made
here.

| Cause | Artifact touched | Decision for the owner |
|---|---|---|
| A. Parts outside Γ placed in sub_bg although their target twins lie outside the anchors | The probe encodings (`encode_readings.py` line 545; `data/encoding_notes.md` line 52) and the probe report (`report.md` line 103) | Whether to re-encode the six readings with inputs in asm_bg and explanatory parts in Γ. Whether the report's sentence on the cause of `refuted` should now say that F1 failed because of the background placement, and that NonCircular failed because of unstated behaviours (audit 06 K2) and, in P3, also because of the clamp rule. |
| A. No guidance on what may go in sub_bg | Spec 02 (line 340), spec 03 §3.2 (lines 149 to 151), and CFS-S03 in spec 01 | Whether to state that a sub_bg part is safe only if its constraint on the ports of every U it touches is implied by the anchors of U; whether a part whose target twin lies outside every anchor should be flagged when it is put in sub_bg; and whether anchoring a background part in λ, which the probe does and the kernel ignores, should be an error. |
| A. The baseline leaves R1 and R2 open for \(|U|\ge 2\) | The baseline proposals list (spec 01, CFS-S03) | Which reading of \(E|U\) governs (F1) for \(|U|\ge 2\). Note that `strict_baseline` takes R2 for pairs, so it equals the literal baseline only under R2. Also whether the singleton join of strengthened_v1, which goes beyond `bg_cex`, should stay. |
| A (not causal). Spec 03 line 149 says "intersects \(V_U\)", and the kernel joins the chained set | Spec 03 line 149 against `f1_portfolio.py` lines 624 to 646 | Which wording governs. No verdict in this audit depended on it. |
| B, 2d. The clamp test counts parts that do not touch a queried port when the answer is the whole codomain | CFS-S01 NC-2b′ (spec 01 line 77) and spec 03 lines 232 and 239 | Whether such parts may count as restating the answer. Any narrowing would need to keep the whole-codomain restater of j1 rejected, which the bare whole-codomain exemption does not. |
| B, 3B-1. An answer-defining rule declared as sub_bg, and NC-F's reach to multi-element answers | The P3 encoding; spec 03 rule NC-F (approved 2026-12-08); spec 02 line 340 | Whether a rule that defines a queried value may be declared sub_bg; and whether NC-F should treat a Γ part as restating when it reproduces a multi-element answer only together with background. |
| Existence | The probe report | Whether to record that a stated reading certifies in both modes once background is placed as above. |

## 6. Limits

- **Intent of the baseline.** Whether line 299's "with any declared background held fixed"
  carries into \(E|U\) for \(|U|\ge 2\) (R1 or R2), and whether line 343's "restates" covers 3B-1
  or the whole-codomain restater, cannot be settled by experiment. The experiments show which
  reading each verdict follows.
- **Diagnostic definitions.** D-proper and D-touch were run on 46 cases: the six listed
  pathologies, the nc_factor_models cases, the cases under study and the two restaters. They are
  instruments, not proposals, and no claim is made that either one is sound in general.
- **The anchor option.** That enlarging the anchors of Γ parts to include the twins of joined
  background parts would satisfy (F1) was computed by enumeration only (L2 = R2-chain). It was not
  run through the kernel. Neither was exposure completeness under such anchors checked.
- **3B-1 on the Z3 path.** The kernel's clamp and pair queries for the original nine-port 3B-1
  were not logged. Agreement there rests on the verdict, the clause, the factor and the clamp
  list.
- **Experiment 2, change (v).** It could not be run as specified for P2 (see section 1).
- **Supplementary scripts.** `j1_whole_codomain_restater.py` and `j2_touch_reading.py` were
  written by the judging pass in the git-ignored working folder
  `.superpowers/audit/2026-12-10-kernel-followup/rerun3/`. After the judging pass they were
  copied unchanged into `07_repro/`, with their recorded printed output in
  `07_repro/out/j1_whole_codomain_restater.txt` and `07_repro/out/j2_touch_reading.txt`, and
  re-run from there; the printed output was identical to the recorded output and no other
  recorded output changed. They import `07_repro/_h.py`, `_nc.py`, `x4` and `x5` read-only.
  Unlike the six experiments, they were not written by the executor and were not checked by a
  second agent.
- **Probe readings.** The stated behaviours of Experiment 6 and of 3A and 3B are audit 06's
  choices. They show existence, not that a probe response was read correctly.
- **Not run.** The full test suite, the network bibliography check and the PDF build were not
  run. Only the six step-2 scripts and the two supplementary checks were run, all under
  `.venv/bin/python`, with no network.
