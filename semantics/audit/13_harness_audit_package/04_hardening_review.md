---
title: "Harness audit package: what the hardening commits close, what they leave open, and the repairs still needed"
created: 2026-12-15
status: draft
method: "LLM-assisted. One research agent read the two commits against the mapping of the package's failures, reran the package's cases where a judgment needed it, wrote and ran probes of its own against the harness at commit d775163, and listed the repairs that remain. The repository's whole test suite was not rerun, the wrapper script was run on only three variant inputs, no second agent checked this report, and the closing batch's draft of the owner's rule was not read. Nothing in the harness, the specs or the texts was changed."
package: "semantics/imports/2026-12-14_fable_harness_audit_84e1880/"
layer: semantics (verification of an imported package; see ADR-0005)
---

# Harness audit package: what the hardening commits close, what they leave open, and the repairs still needed

Terms used throughout. "The package" is the imported adversarial test report. "The mapping" is `02_mapping.md` in this folder; its cause groups G01 to G21 (section 3 there) and its nine harness items (section 6 there) are used here without restating them in full. "The replay" is `03_replay_after_hardening.md` in this folder. "The hardening" is the two commits `d5ce748` and `d775163`; "now" means the harness at `d775163`. "The kernel" is `src/fable_harness/kernel/`, "the IR" is `src/fable_harness/ir/`, "the loader" is `load_compact_spec` and `load_compact_organization` in `ir/formula_parser.py`. "The wrapper" is the package's checker script `htv_fable_check.py`; it is not code of this repository. "The re-check" is the new function `check_semantic_noncircularity` with its helpers `compute_effective_component_ports` and `_adapt_edit_for_trim` (all in `kernel/f2_a_nc_nv.py`). "The draft" is `semantics/spec/05_revision/draft/cfs_revision_draft.md`. "Ruling 1" is ruling 1 of "Closing batch: rulings made in the owner's place, before the drafting" in `semantics/spec/04_decision_brief.md`; its requirements are cited as 1 (a) to 1 (e). A "variant" is an input written for this review that keeps a cause of a package case and changes its surface. "Gets through" means a variant receives a wrong verdict, a verdict recorded against something other than what was checked, or an input that the mapping's repair says must be refused is accepted. Each script named below is in `scripts/` in this folder, prints one line per claim, and exits 0 only if every claim it states holds; a later repair should make the scripts that document gaps exit non-zero.

## 1. Summary

[Marr:I] Of the 21 cause groups, 6 are removed (G04, G08, G09, G12, G14, G16), 9 are blocked only for the package's instance with the cause still reachable (G01, G03, G05, G06, G07, G11, G13, G15, G20), 6 are not addressed (G02, G10, G17, G18, G19, G21), and none is made worse. Counted by the 45 failure scenarios of the mapping, 11 sit in removed groups, 22 in groups blocked only for their instance, and 12 in groups not addressed. Variants written for this review got through in 7 of the 9 blocked groups and in both not-addressed groups that were probed (G02, G10). The two blocked groups without a variant that got through are G01, where a port was found to share a solver name with an internal selector but no verdict changed, and G13, which counts as blocked only because a package limit (A10) still reproduces.

[Marr:C] The tautology family (G20: F01 to F03) is blocked only for the package's instance. The re-check removes footprint ports that a relation does not depend on and components whose relation is the full relation, then runs the old factor rule again; that is enough for a padded footprint and a tautological bridge, and for nothing else. Five lines of attack got through: a component whose dependence on the read port's source is real but excludes nothing (certified), a hard always-true polynomial that makes the solver give up so the component is left padded (certified), the input choosing mode `strict_baseline` (certified with no warning, and the mode is not in the verdict's details), `eval_noncircular` called on its own (certified), and an identification query, where a special rule puts the padding back (certified).

[Marr:C] The kernel cannot check the owner's chosen rule at all yet, because the IR does not record which component assigns which port; the re-check is a different rule that only cleans footprints. What can be repaired now, before the text's rule is final: treat a solver give-up as unsettled, run the re-check at every entry point and report the mode, remove the identification-query exception, and fix the record and input gaps (sections 3 and 6). What must wait for the closing batch: the assignment field, the witness clause that reads it, and the restatement judgment as a declared input.

## 2. Cause by cause

[Marr:I] "Script" names the probe that holds the variant; "replay" means the evidence is the replay's own result for the package case.

| Group | Cases | Verdict | Evidence in one sentence | Script |
|---|---|---|---|---|
| G01 | F06, F38, A03 | instance blocked | Control characters are refused and port symbols are renamed when not clean ASCII, but the F1 and F2 selectors (`__f1s1_<component>`, `__f2pf_<i>` and others) are still created without being registered, so a port named `__f1s1_Relay` is one solver constant with a selector; no verdict change was found. | `hr_exports_and_comparisons.py` |
| G02 | F07 | not addressed | An F1 counterexample for `x*x == 2` exports x as an exact rational whose square is not 2, with no mark; identification reports gained a separate side key only. | `hr_exports_and_comparisons.py` |
| G03 | F11, F12; limits A09, L02, L03 | instance blocked | Empty contracts and glossaries are refused, but a dual check with a one-component glossary and the identity pair certifies two organizations that differ. | `hr_exports_and_comparisons.py` |
| G04 | F13 | removed | `check_account` now enforces the closure rule of spec 03 §2.2 item 4 in `strengthened_v1`, by raising an exception; a variant at a third boundary is refused the same way (see section 5 for the conflict with the draft). | `hr_binding_and_ledger_variants.py` |
| G05 | A01, F23; limits L04, L05 | instance blocked | The model and transport endpoints are now compared, by organization label; a candidate submitted with `active_gamma: []` is checked with a different active set and certified, and nothing in the verdict says so. | `hr_binding_and_ledger_variants.py` |
| G06 | F15, F16, F17, F18, A04 | instance blocked | The new ledger entry is compared with the question, but prior entries are not: with no new entry, a verdict is certified under a contract id whose only ledger entry lists other pairs and a failure. | `hr_binding_and_ledger_variants.py` |
| G07 | F14 | instance blocked | Any dropped pair under the same id is now refused, but a post-failure change of the stated scope with the same pairs passes as `CONSISTENT` and is certified. | `hr_binding_and_ledger_variants.py` |
| G08 | A02 | removed | Duplicate query labels are refused in both input forms. | `hr_binding_and_ledger_variants.py` |
| G09 | F33, F34 | removed | Observation values are coerced by the sort of their port; a Boolean value for an enumeration port is refused. | `hr_exports_and_comparisons.py` |
| G10 | F37, F39 | not addressed | The loader still reads `"candidate": null` as a self-check and still accepts a binary float for an exact sort, losing digits silently. | `hr_input_layer_variants.py` |
| G11 | F19, F22, F26 | instance blocked | Flag types, unknown keys and empty boundary lists are refused, but an empty mode string and an empty question id silently become defaults. | `hr_input_layer_variants.py` |
| G12 | F27, F28, F30, A06 | removed | A relation given twice under two spellings of its key is refused. | `hr_input_layer_variants.py` |
| G13 | F24, F25; limit A10 | instance blocked | Division by zero anywhere and undeclared names are refused, but a port named `true` is still read as the keyword (the replay reproduces A10 unchanged). | `hr_input_layer_variants.py`; replay |
| G14 | F20, F21 | removed | Exclusions are checked against the organization and the contract; an exclusion of the identity edit is accepted by the loader but the account check then refuses it. | `hr_input_layer_variants.py` |
| G15 | F29 | instance blocked | The loader refuses two labels for one value, but the IR accepts 1/2 labelled one way and 2/4 the other, because the check compares unnormalized serializations. | `hr_input_layer_variants.py` |
| G16 | A07 | removed | Feature strings with white space, parentheses or an equation take one path. | `hr_input_layer_variants.py` |
| G17 | F04, F05 | not addressed | Wrapper code; the replay gives the recorded result. | replay |
| G18 | F08, F09, F10 | not addressed | Wrapper code; the replay gives the recorded result. | replay |
| G19 | F31, F32, F35, F36 | not addressed | Wrapper code; F31 changed only because the loader now refuses the question, and the wrapper then ends in a traceback. | replay |
| G20 | F01, F02, F03; limit L01 | instance blocked | Padded footprints and tautological bridges are trimmed, but five lines of attack get through (section 4). | four `hr_tautology_*.py` scripts |
| G21 | limit A05 | not addressed | The replay reproduces the stale compiled object unchanged. | replay |

**G01.** [Marr:I] The hardening registers port symbols and the minimal-core trackers in one set of used names per solver context, which removes the collision of F06, F38 and A03. It does not register the selector names that `f1_portfolio.py` (lines 1233 to 2768) and `f2_a_nc_nv.py` (lines 712 and 735) create with `z3.Bool`, and port ids are still used as raw symbols when they are clean ASCII. A port named `__f1s1_Relay` therefore denotes the same solver constant as the F1 selector of component `Relay`. The switch–lamp account with its switch so named gives the same verdict as with `sw`; in the code read, those selectors appear with fresh port environments rather than the raw port constants, which is why no effect was found. That is a search that found nothing, not a proof.

**G02.** [Marr:I] `check_identifiability` now adds `approximate_witness_ports` to its details, but the witness values themselves are still `GroundReal` with no mark, so the package's own regression test still fails. The decoding path that F1 and F2 counterexamples use was not changed: the probe's counterexample reports x = -1709679290002018430137083/1208925819614629174706176 for `x*x == 2`.

**G03.** [Marr:I] `check_dual_metamorphic` refuses an empty contract and an empty glossary and nothing else. With the canonical switch–lamp organization and an obfuscated one whose `Bulb` is `lamp != mid`, the full glossary gives refuted and a glossary of `K_sw` alone with the identity pair gives certified; the details list clusters and subsets checked but do not say that two of three components were never compared. The limits L02, L03 and A09 reproduce unchanged.

**G05.** [Marr:I] `check_account` now refuses a candidate whose embedded model differs from the compiled model (by full equality) and a transport whose endpoint ids differ from the organizations' ids. Binding to the target is by `org_id` only: a different target with the same id is accepted with the question and transport built for the first, and the verdict records no fingerprint of either. `make_candidate_account` still rewrites the submitted active set: `[]` becomes `["Bulb", "K_sw"]` with `Relay` moved to the assembly background, and the account is certified (limit L04 in a new form).

**G06 and G07.** [Marr:I] The new guards in `eval_nonvacuous` compare only the new ledger entry with the question's pairs, exclusion ids and indices. Two variants get through. First, after a failure, a new entry under the same contract id keeps the pairs and changes the exclusion's reason kind and rationale; `classify_ledger_transition` returns `CONSISTENT` because only pairs are compared, and the account is certified. The mapping (section 4.4) reads the draft as making a stated scope part of the index, so this is a new claim recorded under the old id. Second, with no new entry, a ledger whose only entry under the verdict's contract id lists the pairs (id, old) and a failure does not stop a certificate for the pairs (id, toggle) under that id.

**G10 and G11.** [Marr:I] The wrapper's `json.loads` is outside this repository, but two of its consequences sit in the loader and are unchanged in kind: `"candidate": null` is a self-check with candidate id `cand_default` (F37's second step), and a float is accepted for a real port through its shortest decimal form, so 0.1234567890123456789012347 becomes 1543209862654321/12500000000000000 without notice (F39's second step). In G11, `cfs_semantics_mode: ""` becomes `strengthened_v1` and `question_id: ""` becomes `q_compact`.

**G13.** [Marr:I] F24 and F25 are removed: every division by zero is refused before lowering, also under a multiplication by zero, and an undeclared name in a base raised to the power zero is refused. The keyword collision of limit A10 is untouched.

**G15.** [Marr:I] The new validator on `QProd` compares `model_dump_json()` of each value, and `GroundReal` is not normalized, so 1/2 and 2/4 are different keys. The loader parses fractions with `Fraction` first and so refuses the same map; a caller who builds the IR directly does not pass through the loader.

**G17, G18, G19.** [Marr:I] These are faults of the wrapper (mapping section 3) and nothing in `src/` could change them. They are in reach of a repair in this repository only if the repository ships its own command-line checker; otherwise they are the package author's to fix. One interaction matters for reading the replay: the kernel now raises for F13 (closure) and F23 (transport endpoints), and the wrapper's handler maps every `CFSIRError` to `account_status: refuted`, so those two "refuted" results are the wrapper's report of a refused input (the cause of F31), not refutations computed by the kernel.

**G20.** [Marr:C] Section 4.

**G21.** [Marr:I] `CompiledOrg` was not changed; the replay reproduces A05.

**The cases that now end in an error, and F33 and F34.** [Marr:I] The 15 cases that now end with an error and exit code 1 (F06, F11, F12, F19 to F22, F24 to F30, F38) and F31 are refused by the loader or the kernel with a typed exception (`ValidationError`, `CFSIRError`, `FragmentViolationError`, `FootprintViolationError`) whose message names the fault. Each refused input is one that the mapping's repair says must be refused, so refusing is the right outcome; no valid input was found among them. The failure is controlled at the level of the repository's functions and uncontrolled only in the wrapper, which lets the exception end the process with a traceback. F33 and F34 are certified correctly: both are the switch–relay–bulb account, which is a control. In F33 the identification report gives `obs_infeasible`, and that is right too: the observation is lamp = true at the unedited pair, where the switch is off and the lamp therefore off. The package's regression test expects `identified` there, which is wrong for the pair it names. F34's `identified` for w = 1/2 is right.

**The 11 cases that give the recorded result.** [Marr:I] F04 and F05 (wrapper clamp warning), F08, F09 and F10 (wrapper support marks), and F32, F35 and F36 (wrapper diagnostics and error handling) live entirely in the wrapper. F37 and F39 live in the wrapper's JSON reading and in the loader's null-candidate and float handling; the loader's part is in reach (section 6, R8). F07 lives in the kernel's decoding of algebraic numbers and is in reach (R10).

## 3. Variants that get through

[Marr:I] Each input below is given in the loader's compact form (the format of the package's cases) or as the script and call that holds it. All were run at `d775163` with the caps the wrapper uses (4,000 ms per call, 15,000 ms per loop).

| No. | Group | What it does | Exact input or call | Result | Script |
|---|---|---|---|---|---|
| V1 | G20 | Preset answer whose dependence on x is real but excludes nothing | `{"target_org": {"org_id": "two_switches", "ports": {"x": "bool", "y": "bool"}, "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}], "relations": {"Coin": "not x", "Coin@flip": "x", "Answer": "not y and not x", "Answer@flip": "y and x"}}, "question": {"query": ["y"]}}` | certified, also through the wrapper, no warning | `hr_tautology_redundant_component.py` |
| V2 | G20 | F03 with a bridge that depends on x and y and removes no solution | as V1 with `"Answer": "not y", "Answer@flip": "y", "Bridge": "not (x and y)", "Bridge@flip": "x or not y"` and `"repl": ["Coin", "Answer", "Bridge"]` | certified | `hr_tautology_redundant_component.py` |
| V3 | G20 | F01 with a hard always-true real polynomial added to Answer, so the dependence test returns unknown | F01 with six real ports `a1` to `a6` and `and ((a1*a2*a3 - a4*a5*a6 + 1)**2 + (a1*a4 - a2*a5 + a3*a6 - 1)**2 + (a1+a2+a3+a4+a5+a6)**2*(a1*a6-a2*a5)**2 >= 0)` appended to both relations of Answer | certified, also through the wrapper, no warning, no unsettled reason | `hr_tautology_solver_unknown.py` |
| V4 | G20 | F01 in mode `strict_baseline` | F01 with `"cfs_semantics_mode": "strict_baseline"` in its question | certified, kernel warnings `[]`, wrapper output does not state the mode | `hr_tautology_mode_and_entry_points.py` |
| V5 | G20 | `eval_noncircular` called on its own | `eval_noncircular` on F01 as loaded, mode `strengthened_v1` | certified | `hr_tautology_mode_and_entry_points.py` |
| V6 | G20 | Identification query; constant observation channel padded with the feature | `{"target_org": {"org_id": "q", "ports": {"s": "bool", "x": "bool", "o": "bool"}, "edits": [{"edit_id": "flip_s", "kind": "rel_replace", "repl": ["cs"]}], "relations": {"cs": "s", "cs@flip_s": "s or not s", "cx": "x == s", "co": "o and (x or not x)"}, "components": {"cs": ["s"], "cx": ["x", "s"], "co": ["o", "x"]}}, "question": {"question_id": "qq", "contract_pairs": ["id", "flip_s"], "query": {"kind": "identification", "obs_ports": ["o"], "feature": "x"}}}` | certified; the same with `"co": "o"` on footprint `["o"]` is refuted | `hr_tautology_chain_and_identification.py` |
| V7 | G02 | Irrational F1 witness | target `Sq: "x*x == 2 and y == 0"`, candidate model `Sq: "x*x == 2 and y == 1"`, ports x, y real and s Boolean with a knob on s, query y | refuted, witness x exported as an unmarked exact rational whose square is not 2 | `hr_exports_and_comparisons.py` |
| V8 | G03 | Dual check comparing one of three components | `check_dual_metamorphic(canon, obf, port_glossary=identity, comp_glossary={"K_sw": "K_sw"}, contract_pairs=[("id", "b0")], check_both_directions=True)` with obf's Bulb `lamp != mid` | certified | `hr_exports_and_comparisons.py` |
| V9 | G05 | Submitted active set replaced | C01 with `"candidate": {"active_gamma": []}` | certified with `active_gamma` `["Bulb", "K_sw"]` and `Relay` as assembly background, not reported | `hr_binding_and_ledger_variants.py` |
| V10 | G06 | Ledger entry for the verdict's contract id disagrees; no new entry | F14's target and indices, question pairs (id, toggle) with exclusion `old`, ledger with one prior entry under `htv_q_lamp` listing pairs (id, old) and failure `failed_old`, no `new_entry` | certified | `hr_binding_and_ledger_variants.py` |
| V11 | G07 | Post-failure change of stated scope with the same pairs | prior entry pairs (id, toggle) with exclusion `old` (`formal_scope`, rationale A); new entry same pairs, same contract id, exclusion `old` (`physical_scope`, rationale B), failure `failed_once`; question with the new exclusion | certified | `hr_binding_and_ledger_variants.py` |
| V12 | G10 | Null candidate | C01 with `"candidate": null` | read as a self-check, no flag | `hr_input_layer_variants.py` |
| V13 | G10 | Binary float for an exact sort | `coerce_ground_val_for_sort(0.1234567890123456789012347, real_sort())` | accepted as 1543209862654321/12500000000000000 | `hr_input_layer_variants.py` |
| V14 | G11 | Empty strings defaulted | C01 with `"cfs_semantics_mode": ""`, or with `"question_id": ""` | mode `strengthened_v1`, id `q_compact`, no notice | `hr_input_layer_variants.py` |
| V15 | G15 | Partition map that is not a function, through the IR | `QProd(kind="production", target_ports=["w"], partition_map=[([GroundReal(num=1, den=2)], "low"), ([GroundReal(num=2, den=4)], "high")])` | accepted | `hr_input_layer_variants.py` |

[Marr:I] Two further results are not counted as getting through, because no wrong verdict was produced: a target with the same `org_id` as the one the candidate and question were built for is accepted (G05; the verdict, refuted, is right for the target given), and a port named `__f1s1_Relay` shares a solver constant with an F1 selector (G01; same verdict as the renamed account).

## 4. The check against the tautology family

### 4.1 The rule the code implements

[Marr:A] Read from `check_account`, `check_semantic_noncircularity`, `compute_effective_component_ports` and `_adapt_edit_for_trim` at `d775163`:

1. **When it runs.** Only inside `check_account`, only when the mode is `strengthened_v1`, and only after `eval_noncircular` has returned certified. `eval_noncircular` itself, and every other entry point, does not run it.
2. **Which pairs.** The images under the transport of the question's contract pairs (pairs whose edit or boundary has no image are skipped), with the model's identity pair at the image of the baseline boundary put first.
3. **Which components.** Every component of the active set and of both backgrounds.
4. **What "depends on" means.** For one component, port p of its footprint is effective when, at some pair, two valuations of the footprint within the port domains, equal except at p, are such that one is in the component's relation at that pair and the other is not. The test reads the relation alone, not the organization's solutions. A component is a tautology when no port is effective and its relation is the full relation at every pair.
5. **What is skipped.** A component is left exactly as it was when there are no pairs, when its relation is unstated at any pair, or when any solver call of the test answers unknown (for example at the per-call time limit). Nothing records that it was skipped.
6. **What is dropped and what is cut.** Tautological components are removed from the organization, the active set, the backgrounds and the transport's anchor map. Every other component's footprint is cut to its effective ports and its relations are projected onto them, with one exception: for an identification query, a component whose effective ports are all observation-only ports, which no contract edit replaces and whose relation is the same at every pair, keeps the feature ports of its footprint. Edits are adapted: dropped components leave `Repl`; an edit left replacing nothing becomes a no-op; a port-setting or reporting tag whose port was cut becomes a plain relation replacement.
7. **What is run again, in which mode.** If nothing was dropped or cut, nothing is run. If every active component was dropped, non-circularity is refuted at clause NC-2b. Otherwise `eval_noncircular` runs again on the trimmed model, in `strengthened_v1`, with the same caps the first run had.
8. **What happens to the verdict.** If the second run is not certified, its verdict (refuted, unsettled or timeout) replaces the first; if it is certified, the first verdict stands.

[Marr:C] In one sentence: the re-check makes the footprint rule NC-F read semantic footprints instead of declared ones, and nothing more. It never asks which component fixes a read port and never consults the edit's effect on a read port beyond what NC-F already did.

### 4.2 Beside the draft and beside ruling 1

[Marr:C] The draft makes assignment part of the organization and reads it in the witness clause:

Draft line 111: "which component assigns which port is part of the organization's data."

Draft line 354: "and that replaces no component assigning a port the query reads, under which the answer profile changes or ceases to be determined in the claimed way."

Draft line 362: "The judgment is a declared input of an account claim (Part XIV): where it has not been stated, the account is unsettled wherever its verdict depends on it"

Draft line 370: "So does an account whose only substantive component restates the answer it was asked for, though overwriting that component would change the answer"

Draft line 727: "conclusion-as-premise, and an answer that moves only when it is overwritten, fail non-circular dependence."

[Marr:I] The IR does not record assignment: `CompDecl` has the fields `comp_id` and `footprint` only, and `OrganizationIR` has no field naming an assigner. The only place an assigner appears is `EditPortSetTag.assigned_comp_id` inside a port-setting edit (`ir/organization.py` line 93), and the kernel uses it only to tell whether an edit's tag sets a queried port. So the kernel neither records nor uses the datum on which draft line 354 turns (confirmed by `hr_tautology_redundant_component.py`).

[Marr:C] Requirement by requirement:

| Ruling 1 | What it asks | The draft | The kernel now |
|---|---|---|---|
| (a) | The exclusion reaches every component that fixes or restricts a read port, not only the declared assigner | Excludes a witness that replaces the declared assigner (line 354); the rest is the judgment (line 362) | No such exclusion. V1 and V2 are certified; so is the package's control C10, whose only contrast edit replaces `Answer`, which fixes y. |
| (b) | "Constrains" defined exactly, with the pairs it is taken over | Line 121 defines setting by a relation that constrains v alone; no general definition | Defines dependence exactly (4.1 item 4) over the contract pairs plus the identity pair, but uses it only to cut footprints. |
| (c) | Where the rule cannot decide (a dependence that removes no solution; a chain), the text says so and the verdict is unsettled without a stated judgment | The judgment is a declared input (line 362) | There is no judgment input and no unsettled outcome for it: V1, V2 and the chain are certified. A solver give-up, which is exactly a case the check cannot decide, also leads to certified (V3). |
| (d) | Every example the text calls an account stays one | Not checked here (the closing batch's text was not read) | The honest examples tried stay certified (4.3, reverse error). |
| (e) | A check of the kernel's present kind can decide the rule on a finite organization | Not yet written | The kernel's check is of that kind, but it decides a different rule: it never looks at assignment, so it cannot decide the owner's rule even when assignment is given. |

[Marr:C] Where the three differ, in short: the owner's rule speaks of assignment, the draft's witness clause reads assignment, and the kernel reads neither; ruling 1 asks for unsettled where the rule cannot decide, and the kernel has no way to say so.

### 4.3 Each line of attack

[Marr:I] Results of runs, with the script that holds each.

- **Solver that does not answer in time. Gets through.** `compute_effective_component_ports` returns `(None, False)` after about 4 seconds on a padded `Answer` with a sum-of-squares conjunct over six real ports (an inequality that always holds, which the solver cannot prove within its limit); the component keeps its padded footprint and F01 with that conjunct is certified, with no warning and no unsettled reason, through `check_account` and through the wrapper (V3, `hr_tautology_solver_unknown.py`). Six other always-true polynomials tried first (among them the Motzkin and Robinson forms and Lagrange's four-square identity) were decided by the solver within the limit and did not get through; the attack depends on the solver's limits and on the machine, so a faster machine may decide the conjunct, and a harder conjunct would then be needed.
- **The mode. Gets through.** The input chooses `strict_baseline` with one key. F01 is then certified with no kernel warning: `strict_baseline` emits its baseline warning only when the old factor rule would refuse, and the old factor rule passes F01; the re-check, which would refuse it, does not run. The mode is recorded in the verdict envelope's `cfs_semantics_mode` field but not in the details, and the wrapper's output names neither (V4, `hr_tautology_mode_and_entry_points.py`). The package's limit L01 (unpadded preset in `strict_baseline`) still gets the warning; the padded F01 does not, so padding now hides the warning in this mode.
- **Entry point. Gets through.** `eval_noncircular` on F01 in `strengthened_v1` is certified (V5).
- **A component that depends on the read port's source but removes no solution. Gets through.** V1 (Answer `not y and not x`) and V2 (a bridge `not (x and y)`) are certified: the dependence is real at the level of the relation, so nothing is cut, and the edit that overwrites the preset still co-replaces a varying component.
- **The answer fixed through a chain. Certified; not separable by any check that reads relations.** Pin fixes z (false, and true under the edit), Copy sets y == z, and the query reads y: certified. The switch–relay–bulb control C01 has the same shape (a knob fixes the switch, two copies carry it to the lamp) and is certified too (`hr_tautology_chain_and_identification.py`). Any rule that refused the chain by its structure would refuse the control. By ruling 1 (c) the chain is left to the restatement judgment with the verdict unsettled where the judgment is not stated; the kernel has no judgment input, so it certifies both.
- **Identification queries. Gets through.** The exception in 4.1 item 6 puts back a feature port that the relation does not constrain. A constant observation channel `o and (x or not x)` on footprint {o, x}, and the same written `o and (o or x)`, are certified; the same channel `o` on footprint {o} is refuted at NC-2b because its factor has no upstream port (V6). The verdict turns on a footprint port the relation does not constrain, which is the cause of F02.
- **A relation left unstated at some pair. Stopped.** With `Answer` unstated at a third contract pair the re-check skips `Answer`, but the first run of `eval_noncircular` is already unsettled for that pair, so the account is unsettled, not certified (`hr_tautology_solver_unknown.py`). With the unstated pair excluded from the contract, F01 is refuted as packaged.
- **The reverse error. None found.** Seven honest accounts stay certified after the re-check: the switch–relay–bulb control, a gate with an enable line, the same with a spare tautological component, two routes into one bulb, a linear real chain, a relay whose footprint is padded with the lamp port it does not read, and an account with a deletion of the relay as a second contrast (`hr_reverse_honest_accounts.py`). The replay reports all 21 package controls unchanged. This is a search of a small set, not a proof. A conjecture, not tested: the identification exception may exist because trimming refused some identification account its authors took to be honest; the commits carry no description and no test names such an input, so this was not confirmed.

### 4.4 What the kernel would need to check the owner's rule

[Marr:A] As ruling 1 reads the rule, the kernel would need:

1. An assignment field in the IR (each port assigned by at most one component, which has it in its footprint), validated on load, and carried through transports.
2. A well-formedness check: every port the question reads (on the model, through the transport) has an assigner, and the assigner's relation constrains that port in the sense ruling 1 (b) will fix, over the pairs it will fix; a solver give-up makes the result unsettled.
3. A witness clause in NC-3 and NC-2b' that refuses any contrast edit replacing a component that assigns, or per ruling 1 (a) fixes or restricts, a read port, whatever else the edit replaces.
4. A declared restatement judgment on the account claim, and an unsettled result wherever the verdict depends on it and it is not stated (draft line 362); a positive verdict states it.
5. The check inside `eval_noncircular`, so that every entry point applies it, and a decision on what `strict_baseline` does with it (at least the warning).

[Marr:C] How far the present check is from that: it has none of items 1 to 4, and item 5 only in part (inside `check_account`, one mode). What it does have, the exact per-relation dependence test over the contract pairs, is the instrument that items 2 and 3 need, so the distance is in the data and the rule, not in the solver work.

## 5. Risks of the new code

[Marr:I] Places where the new strictness refuses what a spec or the draft allows:

- **Closure (G04).** `check_account` now raises `BoundaryBaselineClosureError` in `strengthened_v1` for a contract with a contrast at a boundary whose baseline pair is missing. Spec 03 §2.2 item 4 (candidate strengthening CFS-S04) asks for this, but the mapping (section 4.3) found that the draft admits F13 as an account, and CFS-S04 is among the strengthenings the owner has not decided (ledger item B1). The refusal is an exception, not a verdict, so the wrapper reports it as refuted.
- **Ledger rule ahead of its spec (G07).** `classify_ledger_transition` now treats any dropped pair under the same contract id as requiring a new id, with or without failure events, and calls it `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING` even when there was no failure (the replay's F17 message says "after failure events []"). Spec 02 §2.7.2 still says strict subset and failure, and ledger item A13, which recommends the new behaviour, has no recorded decision of the owner. The behaviour agrees with the draft's reading in the mapping (section 4.4); the spec has not been brought to it.
- **Duplicate ledger id mislabelled.** A duplicate entry id is refuted with `defect_kind` `post_failure_narrowing`, which names a different fault.
- **The re-check is not in spec 03.** Spec 03 §4.3 describes NC-F and does not mention trimming, tautology dropping or the identification exception; the repository's rule is that a spec is audited before code is written against it.

[Marr:I] New code paths with no test. A line trace (a standard-library tracer, run once in a scratch folder over the 98 tests of the eight test files that call `check_account`, all passing) found that:

- the branch of `check_account` where the re-check's result replaces the first verdict (lines 6084 to 6093) never ran, so no repository test shows the re-check changing an account's verdict; the package's F01 to F03 are the only evidence;
- in `_adapt_edit_for_trim`, the reporting-tag, composite-tag and component-deletion branches and every path that turns an edit into a no-op never ran;
- the refutation when every active component is tautological (lines 5645 and 5669) and the skip on unknown or unstated (line 5624) never ran.

[Marr:I] Budget (read, not run). The re-check uses the same caps object as the first run of `eval_noncircular`, computed before that run; it does not deduct the time already spent, so the non-circularity stage can take up to about twice its share of the account's budget plus the per-component dependence tests. This is a conjecture from reading; no timing was measured.

[Marr:I] Behaviour changed for valid inputs without a test of the change: feature strings `true` and `false` are now parsed as constants rather than looked up as ports (relevant to limit A10), floats for real ports are read through their shortest decimal form, and `check_account` now raises, rather than returning a verdict, on a model or transport disagreement.

## 6. The repairs, in priority order

Each item is complete in itself. "Spec first" names the section that must be amended and audited before code; "size" is small (one rule or field), medium (a new check) or large (a new or reworked module). Scripts named are in `semantics/audit/13_harness_audit_package/scripts/`; each documents the gap now and should exit non-zero once the repair is made.

**Tautology family, can be done now (before the text's rule is final):**

- **R1. A solver give-up in the dependence test is not a pass.** [Marr:C] What must hold: when the test that decides which ports a component's relation depends on cannot decide (solver unknown, time limit), the non-circularity conjunct is unsettled or timeout, never certified on the untrimmed model. Spec first: spec 03 §4.3 (describe the re-check) and §7.3 (its timeout contract). Smallest failing test: input V3 of section 3 through `check_account` with caps 4,000 / 15,000 ms must not be certified (today: certified). Size: small.
- **R2. The re-check at every entry point, and the mode in the result.** [Marr:C] What must hold: `eval_noncircular` itself applies the re-check, so no entry point certifies what `check_account` refutes; in `strict_baseline` the baseline warning is emitted whenever the strengthened check including the re-check would refuse; the mode is in the verdict's details and in any command-line output. Spec first: spec 03 §4.3 (the re-check, and the `strict_baseline` warning condition). Smallest failing tests: `eval_noncircular` on F01 (`{"target_org": {"org_id": "two_switches", "ports": {"x": "bool", "y": "bool"}, "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Coin", "Answer"]}], "relations": {"Coin": "not x", "Coin@flip": "x", "Answer": "not y and (x or not x)", "Answer@flip": "y and (x or not x)"}}, "question": {"query": ["y"]}}`) must not be certified; the same with `"cfs_semantics_mode": "strict_baseline"` must carry the warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK`. Size: small. Script: `hr_tautology_mode_and_entry_points.py`.
- **R3. No footprint exception for identification queries.** [Marr:C] What must hold: two organizations whose components have the same relations, and whose footprints differ only by ports those relations do not depend on, get the same verdict, for every query kind. Remove the exception of 4.1 item 6, or state in spec 03 §4.3 which input it protects and why that input is an account. Spec first: spec 03 §4.3. Smallest failing test: input V6 must give the same verdict as the same input with `"co": "o"` on footprint `["o"]` (today: certified against refuted). Size: small. Script: `hr_tautology_chain_and_identification.py`.
- **R4. Tests for the re-check's untested paths.** [Marr:I] What must hold: a repository test reaches the branch where the re-check changes an account verdict, each branch of `_adapt_edit_for_trim` (reporting tag, composite tag, deletion of a dropped component, edit left empty), the all-tautological refutation and the skip on unknown or unstated. Spec first: none beyond R1 to R3. Smallest failing test: F01 above through `check_account` asserting refuted with `nc_failed_clause` NC-2b (passes today, but no repository test asserts it). Size: medium.

**Tautology family, has to wait for the closing batch's rule:**

- **R5. Assignment in the IR and the witness clause that reads it.** [Marr:C] What must hold: the organization records which component assigns which port (at most one, inside its footprint); every port the question reads has an assigner whose relation constrains it over the pairs ruling 1 (b) fixes; no contrast edit that replaces a component assigning, or per ruling 1 (a) fixing or restricting, a read port counts as a block witness. Spec first: spec 02 (the `CompDecl` and `OrganizationIR` schema, and the transport's carriage of the field) and spec 03 §4.3 (NC-2b' and NC-3), after the closing batch has fixed the wording of (a) and (b). Smallest failing test: input V1 (`"Answer": "not y and not x", "Answer@flip": "y and x"`, with `Answer` declared the assigner of y) must be refuted (today: certified); input V2 likewise. The package's control C10 is expected to change from certified to refuted under this repair, and its expectation must be changed with it. Size: large.
- **R6. The restatement judgment as a declared input.** [Marr:C] What must hold: an account claim can carry the judgment that no component merely restates the answer; where the verdict depends on it and it is absent, the result is unsettled; a positive verdict states it. Spec first: spec 02 (the claim or candidate schema) and spec 03 §4.3 (where the verdict "depends on" the judgment), after the closing batch says which cases the rule leaves to the judgment. Smallest failing test: the chain input `{"target_org": {"org_id": "chain", "ports": {"z": "bool", "y": "bool"}, "edits": [{"edit_id": "flip", "kind": "rel_replace", "repl": ["Pin"]}], "relations": {"Pin": "not z", "Pin@flip": "z", "Copy": "y == z"}}, "question": {"query": ["y"]}}` with no judgment must be unsettled (today: certified). Note for the owner: read literally, draft line 362 makes every positive verdict state the judgment, so the switch–relay–bulb control would need it too. Size: medium.

**Other groups:**

- **R7. The contract-history record compares the whole index (G06, G07).** [Marr:C] What must hold: a change of stated scope (exclusion ids, reason kinds, rationales) after a failure is a new index; every ledger entry under the verdict's contract id agrees with the question's pairs and stated scope, whether or not a new entry is supplied. Spec first: spec 02 §2.7.2 (still strict subset with failure; the code is already ahead of it), with the owner's answer to ledger item A13. Smallest failing tests: V10 and V11 must not be certified (today: both certified). Size: small. Script: `hr_binding_and_ledger_variants.py`.
- **R8. The loader refuses what it now defaults (G10, G11, G15).** [Marr:A] What must hold: `"candidate": null` is refused unless a self-check is asked for explicitly; a binary float is refused for an exact sort; empty strings for the mode and the question id are refused; values in a partition map are compared after normalization, in the IR as in the loader. Spec first: spec 02 (loader and `QProd` validation). Smallest failing tests: V12, V13, V14 and V15 must be refused (today: all accepted). Size: small. Script: `hr_input_layer_variants.py`.
- **R9. Verdicts bound by content (G05).** [Marr:A] What must hold: the verdict carries fingerprints of the target, model, question with its contract and scope, transport, the active set and backgrounds actually used, and the mode; an active set changed by the builder is refused or reported. Spec first: spec 02 (verdict envelope) and spec 03 (`check_account` preconditions). Smallest failing test: C01 with `"candidate": {"active_gamma": []}` must be refused or report the active set it used (today: certified, unreported). Size: medium.
- **R10. Exported values exact or marked (G02).** [Marr:A] What must hold: every value the kernel exports (identification witnesses and F1, F2 and other counterexamples) is exact or carries a mark in the value itself. Spec first: spec 02 (`GroundReal`, or an approximate variant). Smallest failing test: V7, whose witness x must be exact (impossible for √2) or marked (today: unmarked). Size: small to medium. Script: `hr_exports_and_comparisons.py`.
- **R11. Comparisons that compare less say so (G03).** [Marr:A] What must hold: `check_dual_metamorphic` reports which components and pairs it compared and does not certify when it compared fewer than were supplied. Spec first: spec 03 (the dual check). Smallest failing test: V8 must not be certified (today: certified). Size: small.
- **R12. Every internal solver name registered (G01).** [Marr:I] What must hold: no port symbol can equal a selector or tracker name. Spec first: none (implementation). Smallest failing test: a port `__f1s1_Relay` must get a solver name different from `__f1s1_Relay` (today: the same). Size: small.
- **R13. The wrapper's groups (G17, G18, G19, and the reading half of G10).** [Marr:A] What must hold: the items 7 and 8 of the mapping's section 6. These cannot be repaired in `src/`; either the repository ships its own command-line checker that meets them, or they go back to the package's author. Smallest failing test: the package's own regression tests for F04, F05, F08 to F10, F32, F35, F36, F37 and F39. Size: medium.
- **R14. Spec decisions the code has run ahead of.** [Marr:C] What must hold: the closure rule (CFS-S04, ledger item B1) and the ledger rule (A13) are decided by the owner and written into specs 02 and 03 before the code is relied on; a refused precondition is reported as an input error, not as a refutation. Size: small (text), no code test.
- **R15. Compiled objects cannot go stale (G21).** [Marr:A] What must hold: the item for G21 in the mapping's section 3. Smallest failing test: the package's probe A05. Size: small.

## 7. What was not checked

- [Marr:I] The repository's whole test suite was not rerun (the brief reports 543 passed at `HEAD`); only the eight test files that call `check_account` were run, once, under a line tracer, and all 98 of their tests passed.
- [Marr:I] The closing batch's files were not read, so ruling 1 is compared with the kernel as the ledger states it, not with the text being drafted; requirement 1 (d) was not checked against the text's examples.
- [Marr:I] The wrapper was run only on V1, V3 and V4 (all certified, no warnings, mode not stated); the wrapper groups G17 to G19 were not probed with variants, and neither was G21.
- [Marr:I] The solver give-up of V3 was produced on this machine with the wrapper's caps; it depends on the solver's version and speed. The doubling of the non-circularity budget (section 5) was read, not measured.
- [Marr:I] The selector collision of G01 was checked for one account only; that it never changes a verdict is a conjecture.
- [Marr:I] The search for reverse errors covered seven hand-written honest accounts and the replay's 21 controls; no random or exhaustive search was run, and identification, consistency, rule and observation queries were probed only for identification.
- [Marr:I] Composite edits, reporting edits, compose tables and backgrounds were not used in any variant of the re-check.
- [Marr:C] Whether V1, V2 and the chain are accounts under the text is the text's to say: under draft line 354 with `Answer` declared the assigner of y, V1 and V2 fail; the chain turns on the restatement judgment. This report states what the kernel computes and what the draft's clauses give, not that the judgment has been made.

## 8. After the first wave of repairs (added by the coding agent)

[Marr:I] This section records what the first wave of repairs of the plan `docs/superpowers/plans/2026-12-15-harness-gap-repairs.md` changed, measured on 2026-12-15 on the worktree branch, with the kernel as it implements the first text (`semantics/claude_fable_semantics_first_text.md`). Sections 1 to 7 are unchanged and no probe script was edited. Two probe scripts, `hr_binding_and_ledger_variants.py` and `hr_input_layer_variants.py`, now stop with a `CFSIRError` at their first input (an empty `active_gamma`, `"candidate": null`), which the repaired loader refuses; their later claims no longer run under them. The wrapper `scripts/hr_after_wave1_remaining_claims.py` repeats the inputs of both scripts, states each refused input as its refusal, and runs every other claim as the script states it; it exits 0 and prints one line per claim line below. The column "Source of the after value" names where each value comes from: the script itself, the wrapper, or a named test of `tests/fable_harness/test_harness_gap_repairs.py`. "Holds" means the claim as the script states it (a gap, or a control); "does not hold" for a gap means the repair closed it.

| Script | Claim line (label and first words) | Holds before | Holds after | Source of the after value |
|---|---|---|---|---|
| `hr_tautology_solver_unknown.py` | SOLVER GIVES UP: `compute_effective_component_ports` on the padded Answer | yes | the solver still gives up (outcome `undecided`); the script prints "does not hold" only because the return type changed from a pair to `EffectivePortsResult` | script (exit 1) |
| `hr_tautology_solver_unknown.py` | GETS THROUGH: F01 with a hard always-true real conjunct added to Answer (V3) | yes (certified) | no: `timeout`, stage `nc_semantic_recheck` | script; `test_r1_v3_is_not_certified` |
| `hr_tautology_solver_unknown.py` | STOPPED: F01 with Answer unstated at a third contract pair | yes (unsettled) | yes (unsettled) | script |
| `hr_tautology_mode_and_entry_points.py` | GETS THROUGH: F01 with `strict_baseline` certified, with the warning | yes (certified, no warning) | no: the warning `BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK` is emitted | script (exit 1); `test_r2_strict_baseline_warns_on_f01` |
| `hr_tautology_mode_and_entry_points.py` | MODE NOT IN DETAILS | yes | no: `cfs_semantics_mode` is in `details_json` | script; `test_r2_mode_in_details` |
| `hr_tautology_mode_and_entry_points.py` | GETS THROUGH: `eval_noncircular` alone on F01 in `strengthened_v1` (V5) | yes | yes (Task 3, not executed by ruling 8) | script |
| `hr_tautology_mode_and_entry_points.py` | STOPPED: `check_account` on F01 in `strengthened_v1` | yes | yes (refuted) | script |
| `hr_tautology_chain_and_identification.py` | CERTIFIED: chain Pin to Copy; CERTIFIED: control C01 | yes | yes | script |
| `hr_tautology_chain_and_identification.py` | GETS THROUGH: identification query, constant channel padded with the feature; and the pad `o and (o or x)` (V6) | yes | yes (Task 4, not executed by ruling 8) | script |
| `hr_tautology_chain_and_identification.py` | STOPPED: same channel without the pad: refuted (NC-2b) | yes | yes | script |
| `hr_tautology_redundant_component.py` | STOPPED: F01 as packaged is refuted (NC-2b) | yes | yes | script |
| `hr_tautology_redundant_component.py` | GETS THROUGH: redundant `x`-dependence (V1); F03 Bridge (V2); control C10 | yes | yes (R5 and R6, second plan) | script |
| `hr_tautology_redundant_component.py` | NO ASSIGNMENT DATA: `CompDecl` and `OrganizationIR` fields | yes | yes (R5, second plan) | script |
| `hr_binding_and_ledger_variants.py` | G05: a candidate with `active_gamma` `[]` is checked as another active set, with nothing in the verdict | yes | no: the input is refused | wrapper; `test_r9_empty_active_gamma_refused`, `test_r9_used_sets_reported` |
| `hr_binding_and_ledger_variants.py` | G05: a different target with the same `org_id` is accepted (ACCEPTED) | yes | yes (fingerprints of every object are outside this plan) | wrapper |
| `hr_binding_and_ledger_variants.py` | G07: post-failure change of stated scope, same `contract_id` (V11) | yes (certified) | no: refuted | wrapper; `test_r7_v11_scope_change_after_failure_is_refused` |
| `hr_binding_and_ledger_variants.py` | G06: ledger entry under the id lists other pairs, no new entry (V10) | yes (certified) | no: refuted | wrapper; `test_r7_v10_disagreeing_history_without_new_entry_is_refused` |
| `hr_binding_and_ledger_variants.py` | G08: duplicate query labels refused (STOPPED) | yes | yes | wrapper |
| `hr_binding_and_ledger_variants.py` | G04: contract with (toggle, b2) but not (id, b2): an exception in `strengthened_v1`, certified in `strict_baseline` (STOPPED (BY EXCEPTION)) | yes | yes (closure rule, R14, the owner's to decide) | wrapper |
| `hr_input_layer_variants.py` | G10: `"candidate": null` read as a self-check | yes | no: refused | wrapper; `test_r8_null_candidate_refused` |
| `hr_input_layer_variants.py` | G10: a float with digits beyond its repr accepted as an exact real | yes | no: refused | wrapper; `test_r8_long_float_refused`, `test_r8_float_digit_boundary` |
| `hr_input_layer_variants.py` | G11: `cfs_semantics_mode` `""` becomes `strengthened_v1`; `question_id` `""` becomes `q_compact` | yes | no: both refused | wrapper; `test_r8_empty_strings_refused` |
| `hr_input_layer_variants.py` | G12: relations given twice under two key spellings refused (STOPPED) | yes | yes | wrapper |
| `hr_input_layer_variants.py` | G13: `0 * (1/0)` in a relation refused (STOPPED) | yes | yes | wrapper |
| `hr_input_layer_variants.py` | G14: loader accepts an exclusion of the identity edit, `check_account` raises the closure error (ACCEPTED, THEN REFUSED) | yes | yes (not repaired) | wrapper |
| `hr_input_layer_variants.py` | G15: `QProd` accepts 1/2 and 2/4 with two labels | yes | no: refused | wrapper; `test_r8_partition_map_normalized` |
| `hr_input_layer_variants.py` | G16: feature strings with white space or parentheses take one path (STOPPED) | yes | yes | wrapper |
| `hr_exports_and_comparisons.py` | SHARED NAME: port `__f1s1_Relay` gets the solver name of the selector | yes | no (R12) | script; `test_r12_port_cannot_take_selector_name` |
| `hr_exports_and_comparisons.py` | NO EFFECT FOUND: switch-lamp with the port so named | yes | yes | script |
| `hr_exports_and_comparisons.py` | GETS THROUGH: irrational `x` exported as an exact real, no mark | yes | yes (R10 stopped, see below) | script |
| `hr_exports_and_comparisons.py` | GETS THROUGH: dual check with a one-component glossary, no mark | yes | no: `unsettled`, with `uncompared_components` and `compared_pairs` (R11) | script; `test_r11_partial_glossary_is_unsettled` |
| `hr_exports_and_comparisons.py` | STOPPED: a Boolean value for an enumeration port refused | yes | yes | script |
| `hr_reverse_honest_accounts.py` | seven honest accounts STAY CERTIFIED | yes | yes (exit 0) | script |

[Marr:I] Exit statuses at the head: `hr_exports_and_comparisons.py` exits 1 because of its two lines that no longer hold, SHARED NAME (R12) and the dual check (R11); its R10 line still holds and adds nothing to the exit status. `hr_tautology_solver_unknown.py`, `hr_tautology_mode_and_entry_points.py` and the two early-stopping scripts exit 1; `hr_tautology_chain_and_identification.py`, `hr_tautology_redundant_component.py` and `hr_reverse_honest_accounts.py` exit 0; the wrapper exits 0.

[Marr:I] Smallest failing tests, one sentence per repair. R1: `test_r1_v3_is_not_certified`, the three monkeypatched timeout and unsettled tests and the identification-comparison timeout test pass. R2: `test_r2_mode_in_details` and `test_r2_strict_baseline_warns_on_f01` pass. R4: the all-tautological refutation no longer raises (`test_r4_all_active_tautological_is_refuted`), and the lines of `check_account` where the re-check's verdict replaces the first now run under the new tests (they never ran under the eight existing test files). R7: `test_r7_v11_scope_change_after_failure_is_refused`, `test_r7_v10_disagreeing_history_without_new_entry_is_refused` and `test_r7_rationale_change_needs_new_index` pass. R8: the five loader and `QProd` tests pass. R9: `test_r9_empty_active_gamma_refused` and `test_r9_used_sets_reported` pass. R11: `test_r11_partial_glossary_is_unsettled` passes. R12: `test_r12_port_cannot_take_selector_name` passes. R15: `test_r15_caller_mutation_does_not_reach_compiled` and `test_r15_mutating_compiled_copy_is_refused` pass. R10: not repaired; see below.

[Marr:I] What stopped. Task 12 (R10, exported values exact or marked) was stopped and its uncommitted changes reverted: with the algebraic value exported as `GroundRealApprox`, the existing test `tests/fable_harness/test_w5_part7.py::test_w5_06_shadow_discrete_and_continuous_interval_and_algebraic_num` fails at `assert isinstance(decoded_h, GroundReal)`, because it expects the decoded irrational value to be a `GroundReal`. The plan forbids changing an existing expectation, so the decoder and the spec 02 amendments of R10 were not entered. Tasks 3 and 4 were not executed (ruling 8), so V5 (the stand-alone check) and V6 (identification questions) stay open. The two situations in which `check_dual_metamorphic` still compares less than its glossary names (a narrower `active_gamma_obf`; a subnetwork background with both directions requested, ruling 10) stay an open gap.

[Marr:I] Suite. `FABLE_SLA_SCALE=2.0 PYTHONPATH=src python -m pytest tests/fable_harness -q`: `3 failed, 516 passed` (no warning). The failures are the two allowed ones in `test_validate_repo.py` and `test_sla_telemetry.py::test_collect_env_telemetry_b118_fields`, which fails in the worktree with "Missing package metadata for fable-harness" (the package is not installed from the worktree); it is not related to any repair. The honest accounts stay certified (seven of seven) and the 13 `test_controls[...]` cases of the package's regression file pass, after every task.


## 9. After the second wave of repairs (added by the coding agent)

[Marr:I] Method. LLM-assisted. The table below was re-measured on 2026-12-15 in the worktree with all of plan `2026-12-15-harness-rule-in-code` in place, through `check_account` (and `eval_noncircular` where noted), caps 4,000 / 15,000 ms. "v1" is `strengthened_v1`; "v2" is `strengthened_v2` with no judgment; "v2 + J" states the judgment "no component restates"; "v2 + R" names a restating component. The tests `test_t8_honest_accounts`, `test_t8_known_tricks_are_refused_in_v2_and_still_certified_in_v1`, `test_t8_equilibrium_account_is_refused_finding_for_the_owner` and `test_t8_e1_row`, and the tests of Tasks 4 to 6, assert most cells of the plan's table E1 but not all. The coding agent re-ran C10, F01 (also through `eval_noncircular`), C01, H1u and H1n by hand. The reviewer of the branch measured the cells that no test asserts (v2 + R for H1 to H4 and H6; v2 and v2 + R for C10, V1 and A1-F5b; v1 and v2 + R for V6 padded and unpadded; v1, v2 and v2 + R for attack round 1, F1, case 0; v1, v2 + J and v2 + R for H1u and H1n; H1'' outside v2 + J) and found each equal to the table.

| Input | v1 | v2 | v2 + J | v2 + R |
|---|---|---|---|---|
| Honest accounts H1 to H7; H1' (knob declared active) | certified | unsettled | certified | refuted NC-2a |
| Controls C01, C02, C12, C13, C14, C16, C19 | certified | unsettled | certified | refuted NC-2a |
| C10, F01, F02, F03, V1 | certified (C10, V1); refuted NC-2b (F01 to F03) | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| V2 (bridge) | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| V5 (`eval_noncircular` alone on F01) | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| V6, padded and unpadded (identification) | certified / refuted NC-2b | unsettled | certified | refuted NC-2a |
| Chain Pin to Copy | certified | unsettled | certified | refuted NC-2a |
| Restaters of attack round 1, F1 (cases 0, 1, 2) | certified | unsettled | certified | refuted NC-2a |
| A1-F4 (input knob, in Gamma by default) | certified | unsettled | certified | refuted NC-2a |
| A2-F1 (relay restatement) | certified | unsettled | certified | refuted NC-2a |
| H1'' and A1-F4b (input declared assembly background) | refuted NC-3 | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| A1-F5 (rule edit on the assigner) | refuted NC-2b | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| A1-F5b equilibrium, `p` assigned by `S` or by `Dm` | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| A2-F2 (OR gate replaced by AND) | refuted NC-2b | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| `d_univ` | certified | refuted NC-3 | refuted NC-3 | refuted NC-3 |
| H1u (lamp left unassigned), H1n (no assignment) | certified | refuted NC-1 | refuted NC-1 | refuted NC-1 |

In v2 a pair whose unedited pair has no solution is not a witness (status `unedited_pair_no_solution`, added in the fix round of the review; test `test_fix_witness_needs_an_answer_at_the_unedited_pair`).

[Marr:A] R5 (assignment as declared data, requirements (i) and (ii), the witness clause) is shown by `test_t2_*`, `test_t4_*`, `test_t5_*` and the agreement of the kernel with a brute-force reference, `test_t7_kernel_agrees_with_the_reference_on_random_organizations`. R6 (the judgment as a declared input, read by v2) is shown by `test_t3_*`, `test_t6_*` and `test_t8_honest_accounts`. R10 (approximated values named beside the verdict) is shown by `test_t9_approximated_value_is_named_beside_the_verdict`. The mode value itself is shown by `test_t1_*`.

Open points for the owner (plan, "After this plan"). First, the default mode stays `strengthened_v1`, so the known tricks (C10, V1, V2, V5, V6) are still certified by default; making v2 the default would change 10 existing tests and refuse every account that declares no assignment. Second, the rule as written refuses four genuine accounts that the text's own list of refusals (Attack B) does not name: a contrast that changes the rule of the component that assigns the read port (A1-F5, A2-F2); an equilibrium of two components, each of which constrains the read port (A1-F5b); and an identification question whose contrast varies the feature through its assigner (`d_univ`). Third, a false judgment yields a certified verdict that carries the false statement; the kernel does not assess it. The background co-replacement of attack round 1, case F3, which v1 refutes at `NC-3`, is certified in v2 once the judgment is stated, as are the restaters of case F1; v2 is not stricter than v1 on every input.

Fourth, the content-addressed handle of every organization changes, also for inputs that declare no assignment and in the two existing modes, because the canonical dump now carries an empty `assigns`; the canonical dump of a candidate likewise carries an empty `restatement_judgment`. No verdict changes and nothing in this repository looks a handle up, but a handle recorded before this wave (the outside package's `results/api.json` holds one) no longer matches. Leaving empty values out of the canonical dump would restore the old handles.

How to call the new mode. The following compact input gives `certified` through `load_compact_spec` and `check_account`. Without `restatement_judgment` it gives `unsettled`, and without `assigns` it gives `refuted` at `NC-1`.

```json
{"target_org": {"org_id": "switch_lamp_target",
                "ports": {"sw": "bool", "mid": "bool", "lamp": "bool"},
                "knobs": [{"comp_id": "K_sw", "port_id": "sw", "edit_id": "toggle", "values": [true], "baseline": [false]}],
                "relations": {"Relay": "mid == sw", "Bulb": "lamp == mid"},
                "assigns": {"sw": "K_sw", "mid": "Relay", "lamp": "Bulb"}},
 "question": {"question_id": "q_lamp", "query": ["lamp"], "cfs_semantics_mode": "strengthened_v2"},
 "candidate": {"restatement_judgment": {"judgment": "no_component_restates", "stated_by": "the claimant",
               "statement": "No component of the account merely restates the state of the lamp.",
               "restating_components": []}}}
```
