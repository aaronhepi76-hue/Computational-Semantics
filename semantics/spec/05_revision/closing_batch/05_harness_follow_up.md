---
title: "CFS revision, the closing batch: what the harness would need"
created: 2026-12-15
status: draft
method: "LLM-assisted; assembled by script from the structured results of the batch's drafting and repair round; nothing is added to them"
text: "semantics/claude_fable_semantics_later_text.md (not edited)"
baseline: "semantics/claude_fable_semantics.md (not edited)"
design: "docs/superpowers/specs/2026-12-10-cfs-revision-design.md"
layer: semantics (revision of the later text; see ADR-0005)
---

# CFS revision, the closing batch: what the harness would need

## 1. What this file is

The revision changes no code. The kernel under `src/fable_harness/` implements parts of the baseline in two modes, `strengthened_v1` and `strict_baseline`, and neither mode is the text being repaired. This file lists what the kernel and its tests would need before they agreed with the draft as the closing batch leaves it. It is a list for later work with its own plan (design, section 10). Nothing in it is approved, and nothing in it is a change request the owner has accepted.

The sources are the reports of the final check (`../final_check/`), the mapping of the outside test report on the harness (`semantics/audit/13_harness_audit_package/02_mapping.md`) and the amendments (`03_amendments.md`). The ids are explained in `../00_index.md`, section 6.

## 2. What the amendments would need from the code

This section is section 8 of `03_amendments.md` as it stands after the batch's repair round, copied unchanged. "Agrees today" names the kernel mode whose behaviour already matches the amended text on the point, as read from the code and the runs. A draft line is a line of `../draft/cfs_revision_draft.md` as this batch left it.

Only `src/fable_harness/kernel/f2_a_nc_nv.py` was read by the drafter (lines 4440 to 4480 and 5375 to 5770); the repair round read no code, and nothing was run.

| Source | What the harness would need | Which mode agrees today | Size |
|---|---|---|---|
| 5.17, first requirement (R5.1) | Assignment of ports to components in the representation, and a failure of non-circular dependence where a port of the candidate that the induced query reads has no assigner. | neither | large |
| 5.17, second requirement (R5.1) | A check that each assigner constrains its port on the translated pairs of C; the kernel drops a component whose relation is full at every pair, which removes the F03 case only as a proxy, and inserts the identity pair even when it is not in C. | neither | medium |
| 5.08 (R5.1, "constrains") | The kernel's effective-port test (`compute_effective_component_ports`) matches the definition at the pairs it reads; it reads the identity pair even when C lacks it, and returns no ports for the empty relation, as the definition does. | strengthened_v1 | small |
| 5.17, the witness (R5.1) | Exclude a witnessing edit whose translation replaces any component of the candidate that constrains a read port on the translated pairs, not only an edit tagged as setting the queried port. | neither | medium |
| 5.17, the chain (R5.1) | Return unsettled, not certified, where the computable part holds and no restatement judgment is declared. | neither | medium |
| 5.17 (R5.2) | Compare the answer with the unedited pair of the same boundary and require that pair in C; the NC++ path already skips pairs whose unedited pair is not in the pair set. The strict path was not read. | strengthened_v1 | small |
| 5.56 (R5.10) | Refuse a witnessing pair at which the assembled candidate has no solution, and treat an answer claimed single that becomes several as a change. Whether the kernel does either was not read. | not checked | small |

## 3. Findings of the batch whose outcome is a harness follow-up

None.

## 4. Where the code is dealt with

The closing batch has no analysis of its own and ran no code. What the harness returns on the cases of the outside test report, before and after the owner's hardening commits, is in `semantics/audit/13_harness_audit_package/`.
