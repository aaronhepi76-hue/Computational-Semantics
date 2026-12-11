---
title: "CFS revision, batch 2 (the account): what the harness would need"
created: 2026-12-11
status: draft
method: "LLM-assisted; assembled by script from the structured results of the batch's analysis, code runs and drafting; nothing is added to them"
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, batch 2 (the account): what the harness would need

## 1. What this file is

The revision changes no code. The kernel under `src/fable_harness/` implements parts of the baseline in two modes, `strengthened_v1` and `strict_baseline`, and neither mode is the text being repaired. This file lists what the kernel and its tests would need before they agreed with the draft as batch 2 leaves it. It is a list for later work with its own plan (design, section 10). Nothing in it is approved, and nothing in it is a change request the owner has accepted.

The sources are the batch's analysis (`01_analysis.md`, section 13), the code runs (`02_code_runs.md`) and the amendments (`03_amendments.md`). The ids are explained in `../00_index.md`, section 6.

## 2. What the amendments would need from the code

This section is section 8 of `03_amendments.md` as it stands after the batch's repair round, copied unchanged. "Agrees today" names the kernel mode whose behaviour already matches the amended text on the point, as read from the code and the runs. A draft line is a line of `../draft/cfs_revision_draft.md` as this batch left it.

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| A-08, D-02, R2.1 (runs K2.2, K2.4) | An unsettled verdict computed by joint completion of missing inputs, for accounts, conditions, roles (with unknown among a role's verdicts), standards and Part VI; a replacing edit without a relation entry treated as a missing input, not as the full relation; a refutation that a later timeout does not hide. | neither | large |
| A-06, D-01, R2.2, W2.1 (run K2.1) | `_check_query_factorization` over the in-scope solutions only, through π projected onto the assembled ports, for queries given as a reading and an operation, with the condition pair by pair where the reading reads the pair; re-encode witness W2-04. | neither | medium |
| D-09, A-03, A-05, R2.5, R2.6 (run K2.8) | `QuestionIR` fields for an absent scope (admitted changes not supplied) and for a stated exclusion with or without a reason; a report that the appropriateness of a restriction is unsettled and never certified. Both modes refute the silent narrowing of K2.8, as draft line 219 asks. | no code | medium |
| D-11, R2.7 (run K2.3) | `evaluate_fs_standard` called by the account check, deciding class by class, reporting each failing uncovered pair and never counting it as a pass, and refusing a zero measure. | both | small |
| D-15 (run K2.7) | Report a relabelling-only contract under non-circular dependence, as later line 356 places it; strengthened mode also fails it there, strict mode only under non-vacuity. | strengthened_v1 | small |
| N2-01, R2.9 (run K2.5) | A block witness that refuses every edit replacing a component that assigns a queried port; strict mode certifies "p because p" through a deletion witness. | strengthened_v1 | small |
| D-04, R2.10 (runs K2.5, K2.6) | A place to record the restatement judgment as an input the harness does not decide; strengthened mode decides it by a rule (NC-F), which the text does not supply, and strict mode accepts the bell beside the tide. | neither | medium |
| N2-03, N2-04, R2.8, W2.5 (run K2.10) | Assignment per port with at most one assigning component; role comparisons that skip an edit not setting every port assigned by each component it replaces, with the condition unknown, not failed, where every edit it would read is skipped; the input role not subject to that rule; input and observation edits confined to the one component. On K2.10 the draft makes the dependence unknown where both modes report w downstream. | neither | medium |
| N2-02, W2.4 (run K2.9) | Composites read as the union of their two edits, setting exactly their ports and replacing exactly their components. | strict_baseline | small |
| B-12, B-06, W2.3, R2.4 | Fields for the declared map class of a claim that ranges over transports and for the interpretation of (R), with a check that the interpretation agrees with the translation on the carrier's contract; an undeclared class treated as a missing input. | no code | small |

## 3. Findings of the batch whose outcome is a harness follow-up

| Finding | Why it is a matter for the code and not for the text |
|---|---|
| D-09 | The IR cannot express an absent scope or an exclusion stated without a reason; the part that concerns the text is answered by 2.08, 2.09 and 2.26. |
| D-15 | The text and the kernel name different conditions for a relabelling-only contract and reach the same verdict. |

## 4. What the analysis found about the code

- The kernel never returns 'unsettled', and it gives a replaced component with no relation entry the full relation.
- The account check reports a timeout even when an earlier condition has already refuted the account.
- The query factorization test ranges over every value rather than only the in-scope solutions, and it reads only single-valued queries; the coarse breadth witness encodes an unapproved candidate and should be re-encoded.
- The question IR cannot represent an absent scope or an exclusion given without a reason.
- The standard helper accepts a measure of zero and is not called by the account check.
- The relabelling-only defect is reported under non-vacuity, while the text puts it under non-circular dependence.
- Strict mode's block witness accepts deletion of the answer's own component.
- The derived-roles result has no 'unknown' list, and assignment is recorded per edit rather than per port.

## 5. What the kernel returned on the batch's cases

The runs used the kernel unchanged. "Agreement" compares the result with what the analysis expected from reading the code. The full results and the scripts are in `02_code_runs.md` and `scripts/code_runs/`.

| Run | Bears on | strengthened_v1 | strict_baseline | Agreement | Note |
|---|---|---|---|---|---|
| K2.1 | D-01 (code only), R2.2 | coarse witness keeps 2 of 5 (c_base), 1 of 5 (c_del); identity 5 of 5; faithful example coarse 2 of 5, identity 5 of 5; (F1),(F2) certified; solutions cut to {0,1}: still 2 of 5 | identical to strengthened, query for query | agrees | Part C shows factorization ranges over the whole domain. The audit's in-scope-restricted variant cannot be run (no such switch). |
| K2.2 | R2.1 | removed rel_replace entry resolves to FullRel; check_account refuted at F1 and F2; never unsettled; removed port-setting entry raises PortSetCylinderError before any verdict | same as strengthened | agrees | Agrees for the rel_replace edits (model and target side). The port-setting variant raised an exception in both modes, which the hand-off did not mention. Explicit FullRel gives the same result as the silent default. |
| K2.3 | R2.7 | no mode parameter: uncovered failing pair gives passes_fs True with the pair listed (False if full coverage required); all weights zero: ZeroDivisionError (PairWeight refuses 0; built with model_construct) | same single function result | differs | First half agrees. With every weight zero the function crashes with ZeroDivisionError instead of returning zero shares; zero shares came out only when just the uncovered pair has weight 0. |
| K2.4 | R2.1 | status timeout after F1 refutation; timed_out_stage A or NonCircular; F1 false recorded; counterexample slot holds the timeout diagnostic | same on W3-01a (timeout at A or NonCircular); W3-02a strict showed no later-stage timeout in the final run | agrees | Wall-clock dependent; counts are one sample and varied between two runs of the script. The F1 counterexample is not kept in the timeout envelope. |
| K2.5 | R2.9, R2.10 | eval_noncircular refuted, NC-2b, clamping component k_law, both cases | eval_noncircular certified with BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK warning, both cases | agrees | Verdicts as foreseen. Output does not name the witness; one-pair contract variations show case 1 rests on a rel_replace edit of k_law (not a deletion), case 2 on del_law (a deletion). |
| K2.6 | R2.10 | refuted, NC-2b, clamping k_tide, both cases | certified with the same warning, both cases | agrees | One-pair variations: strict rests on set_x1 in case 1 and pull_0 in case 2; identity + ring_bell alone is refuted by strict (NC-3). |
| K2.7 | D-15 (code only) | refuted; NonVacuous false, relabelling_only; NonCircular also false (NC-2b) | refuted; NonVacuous false, relabelling_only; NonCircular true | agrees | Same with and without relabelling_edits declared. In strengthened mode check_account displays the non-circularity counterexample, with relabelling_only only in nv_defect_kind; the extra NC failure was not stated in the hand-off. |
| K2.8 | R2.5 | refuted; NonVacuous false, silent_exclusions, missing break_law and set_x1; NonCircular also false (NC-2b) | refuted; NonVacuous false, silent_exclusions; NonCircular also false (NC-3) | agrees | With require_scope_exclusions=False the defect becomes relabelling_only (contract is the identity only). Non-circularity failing too was not stated. |
| K2.9 | W2.4 | composite that also sets w: (w,u) and (w,v) listed downstream; composite setting exactly the union: nothing listed | nothing listed in any run (slice masking) | differs | On the case as stated, strengthened mode returned the draft-words verdict (w downstream of u). The IR has no unknown field, so unknown cannot be distinguished from absent. |
| K2.10 | R2.8 | (w,u) listed downstream, with and without the second edit; no unknown list | same | agrees | Run A also lists (w,x) downstream and output (w,k); run B also lists (x,u) in downstream_clause1_only. |

Limits the coding agent reported:

- K2.3: PairWeight refuses weight 0, so zero-weight pairs were built with PairWeight.model_construct, which skips the validator; this departs from the public constructor path.
- K2.4: timeouts are wall-clock, so the stage that times out and the counts vary from run to run; the doc reports the final run and notes a first run differed.
- K2.1: the audit's variant of run 1 (one deletion edit removing all components, factorization restricted to in-scope solutions) was not run because no mode restricts factorization to in-scope solutions.
- K2.9 and K2.10: the IR has no unknown role field, so the kernel cannot distinguish unknown from absent.
- A leftover json.py in the scratchpad directory shadowed the standard library for one early probe; it was avoided by using a subdirectory and python -I, and it is not part of any delivered script.
