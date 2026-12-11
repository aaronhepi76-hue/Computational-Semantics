---
title: "CFS revision, batch 1 (the base): what the harness would need"
created: 2026-12-11
status: draft
method: "LLM-assisted; assembled by script from the structured results of the batch's analysis, code runs and drafting; nothing is added to them"
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 1 (the base): what the harness would need

## 1. What this file is

The revision changes no code. The kernel under `src/fable_harness/` implements parts of the baseline in two modes, `strengthened_v1` and `strict_baseline`, and neither mode is the text being repaired. This file lists what the kernel and its tests would need before they agreed with the draft as batch 1 leaves it. It is a list for later work with its own plan (design, section 10). Nothing in it is approved, and nothing in it is a change request the owner has accepted.

The sources are the batch's analysis (`01_analysis.md`, section 13), the code runs (`02_code_runs.md`) and the amendments (`03_amendments.md`). The ids are explained in `../00_index.md`, section 6.

## 2. What the amendments would need from the code

This section is section 8 of `03_amendments.md` as it stands after the batch's repair round, copied unchanged. "Agrees today" names the kernel mode whose behaviour already matches the amended text on the point, as read from the code and the runs. A draft line is a line of `../draft/cfs_revision_draft.md` as this batch left it.

| Source | Needs | Agrees today | Size |
|---|---|---|---|
| D-03, ledger A11, R1.2, R1.3 (runs K1.3, K1.7, K1.9) | A place for unknown roles in the roles result; the exhaustive-holding test of draft line 144, counting only edits that replace the components assigning the ports they set; the rule of draft line 150 for downstream, output and observation, with the three-valued second condition. On the Collider Trap the draft makes up on u and w on u unknown, where one mode reports neither and the other both. | neither | medium |
| W1.2, W1.3, R1.6 (amendments 1.04, 1.07, 1.08, 1.41, 1.42) | A test that an edit sets a port only with a proper target set, and that the edit a role comparison reads (the edit on u, the masker, which sets neither u nor w, their composite, the holdings, and the edit of the second condition, which sets w alone) replaces only the components assigning the ports it sets; the kernel builds only pure settings today, so it does not meet the rule-change cases. | not checked | small |
| R1.1 (run K1.3b) | A comparison with a pair outside C is not supplied and leaves the dependence unknown; one mode raises an error, the other reads the pair with a warning. | neither | small |
| D-08 (run K1.4) | Drop the proviso that skips a masker the edit on u moves; the draft makes w downstream of u in the hand case, and both modes report it not downstream. | neither | small |
| D-05 | A background partition on the target's organization, and the target's subnetwork background on the anchor side of (F1). | neither | medium |
| D-06, ledger C7 (run K1.6) | Join the full subnetwork background and project onto the ports of U, as draft lines 332 to 336 say. The two joins differ only when a disconnected background component is empty at a pair, and no suite case has one. | both | small |
| R1.4, ledger A7 (runs K1.1, K1.2) | Keep the subnetwork background in the singleton (F1) check; the strict mode refutes the A-01 singleton. | strengthened_v1 | small |
| R1.4, W1.3, W1.7, ledger X1 | A checker for the five-clause kind relation over correspondences whose edit and boundary maps are one-to-one, tests of whether background makes no difference (both sides, and the model side alone), and hypothesis-drop controls for Derivations 1 and 2. | no code | large |
| W1.6 (run K1.10) | Supports and critical blocks computed with W as the active set and both background sets in their roles. Account with the assembly background listed is certified in both modes; no code computes supports. | no code | medium |
| W1.10, N1-01 (run K1.11) | Report the projection the global check makes; both modes certify every variant. | both | small |
| W1.8, R1.5, W1.3 (run K1.5) | Keep the initial states of the Derivation 10 suite as assembly background, where both modes pass every pair; build its extended contract closed under the exchange of the two things, with the stated exclusions; translate displacement and velocity edits into the model as changed rules. Whether the suite's contract is closed, and how the suite translates displacements, was not checked. | both, for the initial states | medium |

## 3. Findings of the batch whose outcome is a harness follow-up

| Finding | Why it is a matter for the code and not for the text |
|---|---|
| D-05 | The IR has no background partition for a target; the text gives every organization one. |
| D-08 | The kernel's masking proviso has no counterpart in the text, whose verdict on the hand case is correct. |

## 4. What the analysis found about the code

- DerivedRolesResult has no field for an unknown role; witness W4-06 asserts an empty list where the later text gives unknown.
- derive_roles skips a masker that the edit on the input moves, a proviso the later text does not have.
- The strengthened mode raises an error when a reference pair is missing; strict mode warns and reads it anyway.
- OrganizationIR has no background partition, so a target's own background cannot be encoded.
- The chained background join differs from the full join only when an edit empties a disconnected background component.
- No code checks kinds or computes Part VI supports; W1-05a/b are pending, and the W1-01 builder's six exclusions should be compared with the five single edits the exchange closure drops.

## 5. What the kernel returned on the batch's cases

The runs used the kernel unchanged. "Agreement" compares the result with what the analysis expected from reading the code. The full results and the scripts are in `02_code_runs.md` and `scripts/code_runs/`.

| Run | Bears on | strengthened_v1 | strict_baseline | Agreement | Note |
|---|---|---|---|---|---|
| K1.1 | R1.4 | single on {k} with subnetwork background: pass; portfolio certified; nearest target-side case (anchors j, jb): pass | single refuted backward; portfolio refuted; nearest target-side case: pass | agrees | Identity edit only; the whole of the portfolio is the single component k. Controls (background not declared; jb not anchored) behave as expected. |
| K1.2 | R1.4, W1.7 | variant with an input component: both candidates certified; literal case: both refuted (NC-2b) | variant: candidate with background refuted (F1 false), candidate without certified; literal case: both refuted | agrees | The literal case differs (refuted for non-circularity, since the answer never moves); an input component and edit were added so Account could certify, and the variant agrees. The literal result was not foreseen. No kinds checker exists. |
| K1.3 | R1.1, R1.2 | downstream: up on u only | downstream: up on u and w on u; v on u clause-1 only; slice-collider warning | agrees | Strict with masking_mode_override interventional reports up only, so the w pair comes from the default slice path. Second reading (all b0 pairs repeated at b1) gives the same lists. |
| K1.3b | R1.1 | raises BoundaryBaselineClosureError (missing (1,b1)) | warning NON_CONTRACT_BASELINE_READ; up and w downstream of u | agrees | Strict also reports the w artefact, as in K1.3. |
| K1.4 | D-08 | downstream: up on u, w on up; w not downstream of u | same lists; w not downstream of u | agrees | The hand-off did not state strict's result; it is the same. Footprints are my encoding choice (cup on (u, up)). |
| K1.5 | W1.8, R1.4 | as built 22/22 pass for k1 and k2; initial states as subnetwork background 0/22 (forward refutation); joined relations differ (one row each, different rows) | as built 22/22; initial states as subnetwork background also 22/22 (singleton exempt from subnetwork background) | agrees | Agrees on the stated parts. The singleton check's verdict under the second placement was not stated in the hand-off: strengthened refutes at every pair, strict passes. No (K) checker, so only relations and F1 were compared. |
| K1.6 | D-06, C7 | only build_bg_cex returns background among 35 builders called: chained equals full on all 3 subsets; in 94 nc_factor_models cases (63 with sub bg) chained is smaller for some subset in 21, no difference component empty at any contract-image pair or any edit/boundary | same function in both modes; no difference | agrees | Local builders in test modules are not importable and were not scanned; three builders needing arguments return no background list. f1_portfolio and finite_eval copies of the function agreed on all 94 calls. |
| K1.7 | R1.2, D-03 | Collider Trap: no downstream pair; XOR: w on u and w on up, output (w, cw) | Collider Trap: up on u and w on u; XOR: w on u, w on up, plus u/up pair; output (w, cw) | agrees | No unknown field exists in the result type. |
| K1.8 | W1.2 | no downstream pair, no inputs | no downstream pair, no inputs | agrees | Control with the single edits in the contract also gives no downstream pair (inputs u and w). |
| K1.9 | R1.3 | downstream y on w only; outputs (y,k) only; (w,j) not an output; observations empty | downstream w on u, y on u, y on w; outputs (y,k) only; (w,j) not an output; observations empty | agrees | Footprint of j includes y, following the analysis's own script. Variant with a reporting edit gives observations (y,w) in strengthened and (y,u),(y,w) in strict; the hand-off did not describe it. |
| K1.10 | W1.6 | Account on the variant: certified with assembly background listed; refuted (F2 backward) when unlisted and when deleted | same three results | agrees | Variant with an input component added so Account can certify; the kernel has no Part VI support, so this is the nearest run. |
| K1.11 | W1.10 | check_f2_and_tau certified in all five variants | certified in all five variants | agrees | The run does not show how the kernel arrives at the pass. |

Limits the coding agent reported:

- The literal K1.2 and K1.10 cases (audit case 2 and case 3) cannot be certified because no edit moves the answer, so non-circularity fails for a reason unrelated to background; I ran variants with an added input component and reported the literal results too.
- K1.6 could not scan background cases defined only as local functions inside test modules (for example tests/fable_harness/test_track1_m2_f1.py).
- The kernel has no unknown-role field, no (K) kinds checker, no Part VI supports and no target-side background, so those parts of K1.2, K1.5, K1.9, K1.10 and K1.1 are the nearest runs only.
- The helper cr_common.py was added next to the run scripts (not a run script itself).
