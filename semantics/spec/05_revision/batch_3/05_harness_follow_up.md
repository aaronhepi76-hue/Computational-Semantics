---
title: "CFS revision, batch 3 (transports): what the harness would need"
created: 2026-12-11
status: draft
method: "LLM-assisted; assembled by script from the structured results of the batch's analysis, code runs and drafting; nothing is added to them"
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 3 (transports): what the harness would need

## 1. What this file is

The revision changes no code. The kernel under `src/fable_harness/` implements parts of the baseline in two modes, `strengthened_v1` and `strict_baseline`, and neither mode is the text being repaired. This file lists what the kernel and its tests would need before they agreed with the draft as batch 3 leaves it. It is a list for later work with its own plan (design, section 10). Nothing in it is approved, and nothing in it is a change request the owner has accepted.

The sources are the batch's analysis (`01_analysis.md`, section 13), the code runs (`02_code_runs.md`) and the amendments (`03_amendments.md`). The ids are explained in `../00_index.md`, section 6.

## 2. What the amendments would need from the code

This section is section 8 of `03_amendments.md` as it stands after the batch's repair round, copied unchanged. "Agrees today" names the kernel mode whose behaviour already matches the amended text on the point, as read from the code and the runs. A draft line is a line of `../draft/cfs_revision_draft.md` as this batch left it.

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| D-14; amendments 3.04, 3.22 to 3.26 | A handler for `compose_transports`, which has a schema and no handler, and an executable test of Derivation 11's conditions under the recorded answer to R3.2: the assembled source with both background sets as subnetwork background, anchors outside background, condition 3 on \(\partial\lambda'(U)\), and the identity refused where the assembly background constrains. `b3d_composition_amended.py` gives the cases. | no code | large |
| Amendment 3.10 (first part) | Nothing: `TrajectoryBoundT2.compute_bound()` takes zero to the zero as one at every zero exponent (run K3.1 returned 1.0). | both | small |
| Amendment 3.10 (second part) | A record for a step-indexed reactive target with a Lipschitz constant and a defect per step, and the product-and-sum bound; `TrajectoryBoundT2` holds one constant and one defect. | neither | medium |
| Amendments 3.03, 3.14, 3.15, 3.16 | A field saying whether a mechanistic claim's map class and decomposition were supplied by the physical module, the claim's further restriction if any, and an unsettled verdict where they are missing. | no code | small |
| Amendment 3.06 | A population record carrying when it was fixed relative to the result, with a population fixed after the result filed as a new claim at a new index. | no code | small |
| Amendments 3.07, 3.13, 3.27, 3.28 | The subject of a verdict of designed error, malfunction or limit (a carrier's tracking or a physical organization), so that both verdicts can be held for one event. | no code | small |
| Amendment 3.18 | A relabelling check that transports the declared inputs and indices with the rest; `RelabellingInvarianceError` exists as a type and no function raises it for this. | no code | medium |

## 3. Findings of the batch whose outcome is a harness follow-up

| Finding | Why it is a matter for the code and not for the text |
|---|---|
| D-14 | No executable test covers Derivation 11's conditions; the composition script gives the cases such a test would encode. |

## 4. What the analysis found about the code

- A kernel test of the composition derivation's conditions (W6-T12), with and without each condition, once the question on the assembled source is answered.
- The IR's trajectory-bound record holds one Lipschitz constant and one step defect, so it cannot record the step-indexed bound for a reactive target.
- K3.1: check that the IR's trajectory bound gives 1.0 with zero Lipschitz constant, unit defect, zero initial error and one step.

## 5. What the kernel returned on the batch's cases

The runs used the kernel unchanged. "Agreement" compares the result with what the analysis expected from reading the code. The full results and the scripts are in `02_code_runs.md` and `scripts/code_runs/`.

| Run | Bears on | strengthened_v1 | strict_baseline | Agreement | Note |
|---|---|---|---|---|---|
| K3.1 | W3.6 first part (0^0 = 1 at every zero exponent); B-13 | 1.0 | 1.0 (no mode argument; same value) | agrees | IR TrajectoryBoundT2(lambda 0, defect 1, e0 0, n 1).compute_bound() = 1.0. No kernel function reads the record, so neither mode is involved. Nearby cases (n 0 to 3, e0 0 or 1) also printed; n=0 with e0=0 gives 0.0. |
| K3.2 | B-02, B-03, B-04, D-14, R3.2, W3.1 to W3.3, carried items 1 to 3 | not called (no kernel function for composition) | not called | agrees | Script re-run, 12 of 12 HOLDS, exit 0, 53 s; 3059 first transports; R3 has 1684 faithful second transports whose composite is not faithful. Kernel cannot speak. Script carries a pre-existing uncommitted R3.1 to R3.2 label change. |
| K3.3 | same as K3.2 (wider search, no counterexample) | not called | not called | agrees | 12 of 12 HOLDS, exit 0, 119 s; 6546 first transports; R3 failure count printed as 5000, not checked whether that is a cap. |
| K3.4 | Derivation 10, carried item 4, W3.7, R3.7 (occlusion steps, readout translation) | not called | not called | agrees | 7 of 7 HOLDS, exit 0. Occlusion of cell 2 at step 2 only gives [[1,5],[5],[2,5]], not the second stated run; occlusion at every step gives both. Kernel cannot speak. |
| K3.5 | B-05/W3.4 (common combining rule); B-13/W3.6 (0^0 convention, step-indexed bound) | not called | not called | agrees | 7 of 7 HOLDS, exit 0. Script uses its own formula, not the IR record; bound 1.0 with the convention and 0.0 without, matching K3.1's IR value. IR cannot record a step-indexed target. |
| K3.6 | B-10/W3.5 (map class under relabelling) | not called | not called | agrees | 5 of 5 HOLDS, exit 0; transported map is outside the untransported monotone class and inside the transported class (35 maps). Whether the IR can express a restricted map class was not tested. |

Limits the coding agent reported:

- Only K3.1 touches code under src/. The five other hand-off runs are the research agent's own scripts, which call neither kernel mode, so the two mode columns read 'not called'; the kernel has no composition, occlusion, population or map-class function (only types such as TransportIR and ComposeTransportsInput).
- The hand-off gives no numbers to the script runs; K3.2 to K3.6 are this file's own numbering.
- b3_composition_readings.py had an uncommitted change (R3.1 to R3.2 labels) before the runs; it was not touched.
- In the --full run the script prints 'some faithful second transports fail condition 3 (5000 cases)'; I did not check whether 5000 is a cap or the true count.
- The first parents[] depth in the wrappers was wrong; fixed before any recorded run.
