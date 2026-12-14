---
title: "Harness audit package (imported 2026-12-14): where each failure sits, and what reaches the text"
created: 2026-12-14
status: draft
method: "LLM-assisted. One research agent read the package's cases and outputs, the kernel code at the tested commit and the draft of the repaired text, sorted each failure by where the fault sits, and tested the ones that reach the theory against the draft. The repository's test suite was not run, the package's full replay was not repeated here (a separate replay report covers it), and only one small set of variant cases was run on the kernel. No second agent checked this report. The repository owner has not reviewed it."
package: "semantics/imports/2026-12-14_fable_harness_audit_84e1880/"
draft: "semantics/spec/05_revision/draft/cfs_revision_draft.md"
layer: semantics (verification of an imported package; see ADR-0005)
---

# Harness audit package: where each failure sits, and what reaches the text

Terms used throughout. "The package" is the imported adversarial test report. "The kernel" is `src/fable_harness/kernel/`, "the IR" is `src/fable_harness/ir/`; the code in `src/` is identical to the tested commit 84e1880 (checked with `git diff`, empty). "The wrapper" is the attached checker script `htv_fable_check.py`, read from a working copy of the package; it is not code of this repository. "The baseline" is `semantics/claude_fable_semantics.md`, "the draft" is the revision draft named in the front matter; every line number says which text it belongs to. "Spec 01" to "spec 04" are the files `semantics/spec/0N_*.md`. A "soundness failure" is an output that certifies a claim false of the input as written, refutes one true of it, or records a verdict against an object or index other than the one checked; anything else (a crash, a wrong warning, a wrong auxiliary mark, a vacuous pass reported as a pass, an invalid input accepted where no well-formed claim was misjudged, an exit code) is "lesser". The final check's finding ids (FC-NN, FR-NN) are those of `semantics/spec/05_revision/final_check/`.

A note on the package's numbering: it counts six API failure scenarios, but its own records label A05 a limit and A07 a finding. The six API failures are A01, A02, A03, A04, A06 and A07; the nine limits are A05, A08, A09, A10 and L01 to L05.

## 1. Summary

[Marr:A] Of the 45 failure scenarios, 17 sit in kernel or IR code that does not do what its own spec or the text asks, 15 in the input layer (JSON reading, the compact loader's defaults and normalization, formula lowering, validation of input objects), 9 in the wrapper alone, and 4 in a spec that the code follows faithfully: F01, F02 and F03 (spec 03 §4.3, the rule called NC-F with the clamp clause of CFS-S01) and F14 (spec 02 §2.7.2, the subject of ledger item A13).

[Marr:A] Counted by severity, 19 are soundness failures and 26 are lesser.

- Kernel on its own terms: 11 soundness failures. Four certify or report a false verdict (F06, F38, A03, A02); seven certify a verdict that is recorded against an object or contract history other than the one checked (A01, F23, F15, F16, F17, F18, A04). Six kernel cases are lesser (F07, F11, F12, F13, F33, F34).
- Input layer: 4 soundness failures (F19, F22, F37, F39) and 11 lesser.
- Wrapper: 0 soundness failures of the account verdict; all 9 are lesser (wrong warnings, wrong support marks, wrong statuses, crashes). Its support marks in F08 to F10 do contradict the draft's Part VI (section 4.2).
- Spec: 4 soundness failures (F01, F02, F03, F14).

[Marr:C] Tested against the draft, the spec-level causes come out as follows. The preset family (F01 to F03, with limit L01) is excluded by the draft's block witness (draft line 354) when the component that fixes the answer is declared to assign the queried port; when it is not, the draft's checkable conditions admit it and only the declared judgment of non-restatement (draft line 362) stands between it and an account. That dependence on declared assignment is open in the draft and needs a choice (H-01; it generalizes what FC-08 found for the two balances). The contract-history family (F14 to F18, A04) is closed by the draft: a contract is an index, and any change of it, a replacement included, is a new claim (draft lines 51, 213, 502, 821), which supports option 2 of ledger item A13. Model binding (A01, F23), the query range (A02) and the support marks (F08 to F10) are closed by the draft. F13 is certified correctly by the draft's own conditions; testing it found one unstated point, against which pair the change of answer profile that the block witness asks for is compared (H-02, minor).

[Marr:A] The concurrent replay (`01_replay.md` in this folder) reports that all 65 command-line cases, the API probes, the structure comparisons and the clamp table reproduce against the unmodified harness; its one difference, a single projection check timing out under a 99 ms cap, does not touch any case this report relies on. No case relied on here failed to reproduce.

## 2. Every case

Cause groups G01 to G21 are defined in section 3. "Reaches the text" says whether the case had to be tested against the draft (section 4); "no" means the fault is an implementation slip that the texts already rule out or do not speak to.

| Case | Cause group | Where the fault sits | Soundness? | Reaches the text? |
|---|---|---|---|---|
| F01 | G20 | spec 03 §4.3 (NC-F factor and clamp clause, CFS-S01), carried out at `kernel/f2_a_nc_nv.py` `_run_nc_pp` lines 4200 to 4491; IR lacks assignment data | yes: preset certified | yes (4.1) |
| F02 | G20 | same; the widened footprint enters through the compact loader's footprint declaration | yes | yes (4.1) |
| F03 | G20 | same; a tautological component joins the factor | yes | yes (4.1) |
| F04 | G17 | wrapper, clamp warning (reads the port map in the wrong direction) | no: missing warning | no |
| F05 | G17 | wrapper, clamp warning (syntactic test for a full relation) | no: spurious warning | no |
| F06 | G01 | kernel, `kernel/z3_compiler.py` `_init_port` lines 220 to 268 | yes | no |
| F07 | G02 | kernel, `kernel/z3_compiler.py` model decoding lines 1559 to 1564 | no: approximate witness labelled exact | no |
| F08 | G18 | wrapper, support marks (lines 673 to 808 of the script) | no: wrong auxiliary marks | yes (4.2) |
| F09 | G18 | same | no | yes (4.2) |
| F10 | G18 | same | no | yes (4.2) |
| F11 | G03 | kernel, `check_dual_metamorphic` (no nonempty check) at `kernel/f2_a_nc_nv.py` 5864 to 5958 | no: vacuous pass reported as certified | no (4.6) |
| F12 | G03 | same | no | no (4.6) |
| F13 | G04 | kernel, `check_account` does not call `check_boundary_baseline_closure` (`kernel/algebra_checks.py` 386 to 414) that spec 03 §2 item 4 requires | no: the draft certifies it too | yes (4.3) |
| F14 | G07 | spec 02 §2.7.2 as carried out in `ir/primitives.py` `classify_ledger_transition` lines 373 to 384 (strict subset only) | yes: recorded under the failed contract's id | yes (4.4) |
| F15 | G06 | IR and kernel: ledger entry never compared with the question (`kernel/f2_a_nc_nv.py` 5016 to 5032) | yes (record) | yes (4.4) |
| F16 | G06 | same | yes (record) | yes (4.4) |
| F17 | G06 | IR: `evaluate_append` and `append` disagree (`ir/primitives.py` 400 to 450); kernel reads only the dry run | yes (record) | yes (4.4) |
| F18 | G06 | IR: duplicate-id check only in `append` (lines 416 to 420) | yes (record) | yes (4.4) |
| F19 | G11 | input: `ir/formula_parser.py` line 2148, `bool()` of a string | yes: silent omission certified | no |
| F20 | G14 | input: exclusions not validated against the organization; wrapper counts them | no: wrong mark | no |
| F21 | G14 | same | no | no |
| F22 | G11 | input: `load_compact_spec` treats an absent `candidate` key as a self-check (lines 2157 to 2160) and ignores unknown keys | yes: wrong object certified | no |
| F23 | G05 | IR and kernel: `TransportIR` endpoint ids (`ir/transport.py` lines 85 and 86) never compared with the organizations checked | yes (binding) | yes (4.5) |
| F24 | G13 | input: `ir/formula_parser.py` lines 1432 to 1434 return 1 for exponent zero before lowering the base | no: invalid input accepted | no |
| F25 | G13 | same | no | no |
| F26 | G11 | input: `ir/formula_parser.py` line 1692, `or ("b0",)` | no | no |
| F27 | G12 | input: `ir/formula_parser.py` 1925 to 1940, dictionary overwrite | no | no |
| F28 | G12 | input: `ir/formula_parser.py` 2001 to 2006, `zip` truncation | no | no |
| F29 | G15 | input validation missing in the query model; lookup at `kernel/finite_eval.py` 1137 to 1154 | no | no |
| F30 | G12 | input: `ir/formula_parser.py` 2133 to 2137 keeps two elements | no | no |
| F31 | G19 | wrapper: an input error is reported as `refuted` | no: wrong status | no |
| F32 | G19 | wrapper: no per-diagnostic error capture | no: crash | no |
| F33 | G09 | kernel: `_coerce_obs_ground_val` (`kernel/f2_a_nc_nv.py` 5610 to 5626) | no: crash | no |
| F34 | G09 | same | no: crash | no |
| F35 | G19 | wrapper, as F32 | no: crash | no |
| F36 | G19 | wrapper: the empty-set branch runs diagnostics before returning its stop | no: crash | no |
| F37 | G10 | input: the wrapper's `json.loads` keeps the last duplicate key; the loader turns a null candidate into a self-check | yes | no |
| F38 | G01 | kernel, as F06 | yes | no |
| F39 | G10 | input: the wrapper's `json.loads` reads a binary float; `coerce_ground_val_for_sort` (`ir/formula_parser.py` 389 to 390) accepts it as exact | yes | no |
| A01 | G05 | kernel: `check_account` takes the model separately from the candidate and never compares them | yes (binding) | yes (4.5) |
| A02 | G08 | kernel: `compute_qrange` keys entries by caller ids (`kernel/f2_a_nc_nv.py` 2857 to 2896) | yes | yes (4.5) |
| A03 | G01 | kernel: tracker names of `extract_minimal_unsat_core` share the port namespace | yes (diagnostic) | no |
| A04 | G06 | IR: `ScopeAndNormalLedger.entries` returns a shallow copy (lines 395 to 398) | yes (record) | yes (4.4) |
| A06 | G12 | input: `_normalize_query` drops extra coordinates | no | no |
| A07 | G16 | kernel input handling in `check_identifiability` (feature strings) | no: valid input refused | no |
| A05 (limit) | G21 | kernel: `CompiledOrg` caches relations; mutation after compiling is not detected | no | no |
| A08 (limit) | not a fault | standalone non-vacuity is one conjunct; the full account rejects both cases | no | no |
| A09 (limit) | G03 | universal subchecks are vacuously true on empty scopes | no | no (4.6) |
| A10 (limit) | G13 | input: a port named `true` collides with the keyword | no | no |
| L01 (limit) | G20 | `strict_baseline` reads setting by edit tag, where the baseline does not define it | no (documented, warned) | yes (4.1) |
| L02 (limit) | G03 | dual comparison silently limited to shared parts | no | no |
| L03 (limit) | G03 | dual comparison defaults to the first boundary | no | no |
| L04 (limit) | G05 | `make_candidate_account` enlarges the submitted active set without a flag | no | yes (4.5) |
| L05 (limit) | G05 | handles are not resolved by any registry | no | no: outside (4.5) |

## 3. The causes

[Marr:A] Each heading gives the group, the code location as read in `src/` (identical to 84e1880), and in one line what a repair must achieve.

### G01. Solver symbols share a namespace with user names (F06, F38, A03)

`kernel/z3_compiler.py`, `_init_port`, lines 220 to 268: a scalar port's solver symbol is the prefix plus the port id, de-duplicated only against names already used. A port id containing a NUL character reaches the solver's C interface, which ends the name at the NUL, so `lamp` and `lamp\u0000free` become one variable. A03 is the same fault in `kernel/algebra_checks.py`, `extract_minimal_unsat_core`: its tracking variables are named like ports. The finite path (exhaustive evaluation) does not use these symbols, which is why F06 is caught there and certified on the solver path. Repair must achieve: no two distinct public names, and no public name and internal tracker, can ever denote one solver variable; witnesses and cores are re-checked against the original relations.

### G02. Algebraic witnesses exported as exact rationals (F07)

`kernel/z3_compiler.py` lines 1559 to 1564 decode an algebraic number by `approx(20)` and store it in the exact `GroundReal` type. The ambiguity verdict is right; the witnesses are false as labelled. Repair must achieve: an exported value is either exact or marked approximate.

### G03. Vacuous comparison reported as a pass (F11, F12; limits A09, L02, L03)

`check_dual_metamorphic` (`kernel/f2_a_nc_nv.py` 5864 to 5958) passes an empty contract or an empty component glossary to `verify_f1_portfolio`, which quantifies over nothing and returns certified; its default contract uses only the first boundary (L03), and a partial glossary silently restricts it (L02). The wrapper prints the result as `dual: certified`. Repair must achieve: a check that compared nothing, or compared less than was supplied, is reported as such, never as a pass.

### G04. The account check skips a closure check its spec requires (F13)

Spec 03 §2 item 4 (CFS-S04) says that under `strengthened_v1` every contract passed to `check_account` must contain the baseline pair of each boundary it uses. `check_boundary_baseline_closure` (`kernel/algebra_checks.py` 386 to 414) implements this, and `check_account` does not call it. Repair must achieve: the account check enforces exactly the preconditions its spec states, or the spec is changed to what the text requires (section 4.3 finds the draft does not require this one).

### G05. A verdict is not bound to the objects it names (A01, F23; limits L04, L05)

`check_account` takes the model organization as an argument separate from the candidate that embeds one, and never compares the two (A01); `TransportIR.src_org_id` and `dst_org_id` (`ir/transport.py` lines 85 and 86) are never compared with the organizations supplied (F23); `make_candidate_account` (`ir/builders.py`) may enlarge the submitted active set (L04). Repair must achieve: each verdict is bound to one canonical tuple of target, question with its contract, model, transport and the active set actually used, and refuses any disagreement among the copies supplied.

### G06. The contract-history record is neither bound nor protected (F15, F16, F17, F18, A04)

In `eval_nonvacuous` (`kernel/f2_a_nc_nv.py` 5016 to 5032) the post-failure guard compares the proposed ledger entry with the ledger only, never with the question's actual pairs or the verdict's contract id (F15, F16). It reads the dry run `evaluate_append`, which flags only post-failure narrowing, while `append` also rejects a narrowing under the same id without failure events and rejects duplicate ids (`ir/primitives.py` 400 to 450), so the dry run passes entries the append refuses (F17, F18). `entries` returns a shallow copy whose items are mutable, so a reader can rewrite history (A04). Repair must achieve: the ledger is append-only in fact, its dry run and append agree, and the entry a verdict rests on is the contract the verdict was computed on.

### G07. A post-failure revision counts only as a strict subset (F14)

`classify_ledger_transition` (`ir/primitives.py` 373 to 384) treats a new entry as narrowing only when its pairs are a strict subset of a prior entry's; replacing a failed pair with an unrelated one under the same id passes. This is what spec 02 §2.7.2 says; ledger item A13 records that the spec itself falls short of the baseline and recommends option 2 (any dropped pair needs a new id). Nothing in the ledger records the owner's answer. Repair must achieve: what section 4.4 finds the draft requires, that any change of contract after a failure is recorded as a new claim.

### G08. The query range is keyed by caller labels (A02)

`compute_qrange` appends a passing query's id to `qrange_ids` and stores entries in a dictionary keyed by the same id, so a second query under that id overwrites the entry and leaves the id on the passing list. Repair must achieve: a query in the range is identified by the query itself, and duplicate labels are refused.

### G09. Observation values are coerced by Python type only (F33, F34)

`_coerce_obs_ground_val` (`kernel/f2_a_nc_nv.py` 5610 to 5626) accepts a `GroundVal`, a bool, an int or a string, and reads every string as an enumeration symbol; a serialized `GroundBool` mapping and a rational string both fail. Repair must achieve: an observation value is coerced by the sort of the port it is for.

### G10. Lossy JSON reading (F37, F39)

The wrapper reads files with `json.loads`, which keeps the last of duplicate keys (F37) and reads a decimal token as a binary float (F39). The repository's loader then turns a null candidate into a self-check, and `coerce_ground_val_for_sort` (`ir/formula_parser.py` 389 to 390) takes a float as exact. Repair must achieve: the reader refuses duplicate keys and keeps decimal tokens exact, and the loader refuses binary floats for exact sorts.

### G11. Silent defaults and coercions in the compact loader (F19, F22, F26)

`load_compact_spec` (`ir/formula_parser.py` 2085 to 2300) computes `bool(raw_q.get("auto_exclude_other_edits"))`, so the string `"false"` turns on automatic exclusions (F19); it treats an absent or misspelled `candidate` key as a request for a self-check and ignores unknown keys (F22); `load_compact_organization` replaces an empty boundary list by `b0` (line 1692) before its own non-empty check (F26). Repair must achieve: the loader refuses unknown keys, wrong types and empty required lists, and reports the effective inputs it used.

### G12. Silent truncation and overwrite (F27, F28, F30, A06)

Duplicate component declarations overwrite each other in a dictionary (lines 1925 to 1940); partition rows and observation or rule-state coordinates are cut by `zip` (2001 to 2006, and `_normalize_query`); contract pairs keep their first two elements (2133 to 2137). Repair must achieve: input that does not fit its shape is refused, never shortened.

### G13. Formula lowering before validation (F24, F25; limit A10)

`_lower` returns the constant 1 for an exponent of zero before it lowers the base (`ir/formula_parser.py` 1432 to 1434), so a division by zero or an undeclared name inside the base is never seen. A port named `true` is read as the keyword (A10). Repair must achieve: every subterm is validated before any simplification, and port names cannot collide with keywords.

### G14. Scope exclusions are not validated (F20, F21)

Nothing checks that an exclusion names an edit of the organization (F20) or that it names an edit outside the contract (F21); the wrapper then counts such an exclusion as load-bearing and lowers `held` to `held_if`. The account verdict is unchanged. Repair must achieve: an exclusion names an admitted edit that the contract leaves out, or the question is refused.

### G15. A partition map that is not a function is accepted (F29)

A production query's partition map may give one output value two labels; the label read then depends on row order (`kernel/finite_eval.py` 1137 to 1154, and the solver path at `kernel/f2_a_nc_nv.py` 1279 to 1308). Repair must achieve: a partition map is refused unless it is a function of the output values.

### G16. Feature strings take inconsistent paths (A07)

In `check_identifiability` a feature written with spaces, or a bare Boolean constant, is looked up as a port id, while the same text in parentheses is parsed as an expression. Repair must achieve: one parser for every feature string.

### G17. Clamp warning heuristic in the wrapper (F04, F05)

The wrapper collects the model ports of the queried target ports by taking `source_ports` of the port maps whose `target_port` is a queried target port. In the IR, `target_port` is the model's port and `source_ports` are the target's (`ir/transport.py` lines 37 to 43, and the builder at `ir/builders.py` 1247 to 1262 reads it that way), so the warning works only when the two organizations use the same names (F04). It decides that a relation constrains by testing whether it is syntactically `FullRel`, so `lamp == lamp` is taken to constrain (F05). Repair must achieve: the warning reads the port map in its declared direction and tests what a relation constrains, not how it is written.

### G18. Support marks inferred from partial removal tests (F08, F09, F10)

The wrapper drops each component, then each pair of survivors, then the group of survivors, and names "backup partners", "route arity" and "idle" from those few tests (script lines 673 to 808). It does not compute the supports. Repair must achieve: marks are read off the supports and minimal supports of draft Part VI where these can be enumerated, and withheld where they cannot (section 4.2).

### G19. Error handling and status mapping in the wrapper (F31, F32, F35, F36)

An input error raised by the kernel is reported as `account_status: refuted` with every component `refuted` (F31); an exception in an optional diagnostic aborts the run and discards the primary verdict (F32, F35); the empty-active-set branch runs diagnostics before it returns its stop (F36). The process also exits 0 on a refutation (README of the package). Repair must achieve: malformed input is reported as an input error, each diagnostic's failure is reported beside the primary result, and the exit code reflects the status.

### G20. A preset passes NC++ (F01, F02, F03; limit L01)

`_run_nc_pp` (`kernel/f2_a_nc_nv.py` 4200 to 4491) carries out spec 03 §4.3 as written. A query factor is the set of components connected to a queried port through shared footprint ports (rule NC-F). A component is a clamp when, alone, it gives the target's baseline answer. A contrast counts as non-clamp variation unless every component of the factor it replaces is a clamp (`touches_only_clamps`), and the block witness NC-3 only asks that the edit replace some component of the factor and not set a queried port by its edit tag. In C09 the answer's component has footprint {y} alone and the factor has no other port, so NC-2b refutes it. In F01 and F02 the footprint of `Answer` becomes {x, y} (inferred from the formula, or declared), in F03 a tautological `Bridge` joins x and y; the factor now holds `Coin`, whose port x varies, and the single edit `flip` replaces `Coin` and `Answer` together, so `touches_only_clamps` is false and the edit also serves as the NC-3 witness. The edit is tagged as a relation replacement, so no clause sees that it fixes y.

A variant run on the kernel (a throwaway script in a scratch folder outside the repository, loading the package's F01 through the repository's loader and calling `check_account`) gave: F01 as packaged, certified; the same with `flip` replacing `Answer` only, refuted by NC-2b (x constant); the same with two separate edits, one per component, refuted by NC-2b (no variation outside the clamp); C09 rebuilt from F01, refuted by NC-2b. So the certificate rests on one edit co-replacing a clamp and an unrelated component, which the spec's clause permits. The IR records which component assigns a port only inside port-setting edit tags (`ir/organization.py` line 92), so the kernel could not apply the draft's block witness, which reads assignment, even if asked to. Repair must achieve: no contrast edit that replaces a component fixing a queried port counts towards non-circular dependence, whatever else it replaces (section 4.1 for what the draft says and what it leaves open).

### G21. Compiled objects go stale after mutation (limit A05)

`CompiledOrg` caches component formulas at construction; mutating the organization afterwards is not detected. Repair must achieve: a compiled object refuses use after its source changes, or the source is immutable.

## 4. What reaches the text

### 4.1. The preset family (G20: F01, F02, F03, limit L01)

**The case in the draft's terms.** [Marr:C] The target D is also the candidate E, with the identity transport (the compact loader builds a self-check when no candidate is given). Ports x and y, Boolean. Components `Coin` with footprint {x}, relation x = false at the baseline and x = true under the edit; `Answer` with footprint {y} (C09), {x, y} with relation "y = false" padded by a tautology in x (F01) or by a declared footprint (F02); in F03 a third component `Bridge` with footprint {x, y} and the full relation. One admitted edit `flip` replaces `Coin` and `Answer`, with `Answer` under it fixing y = true. Contract C: the baseline pair and `flip` at the one boundary. The query reads y. Active set Γ: all components.

**Does the draft define dependence by declared footprint or by what the relation constrains?** [Marr:C] Both, in different places. Footprints and the assignment of ports to components are declared data:

Draft line 111: "by at most one component, which has it in its footprint; a component may assign several ports, and which component assigns which port is part of the organization's data."

What an edit sets is semantic given the assignment: an edit sets v when it replaces the component assigning v by a relation that constrains v alone on that component's footprint (draft line 121), so the padded relation of F01 under `flip`, which fixes y and leaves x free, sets y if `Answer` assigns y. Dependence between ports (downstream, draft lines 135 to 144) is read from how solutions move under setting edits, not from footprints. But the Account conditions (E) read no role and no dependence at all. (F1) and (F2) read footprints only as the port sets compared, and padding a footprint only enlarges what they must match. Non-circular dependence reads what an edit replaces, which components assign which ports, and whether the answer changes.

**The deciding clauses.** [Marr:C]

Draft line 354: "and that replaces no component assigning a port the query reads, under which the answer profile changes or ceases to be determined in the claimed way."

Draft line 354: "A component whose role is merely to restate the target's answer is a restatement even if the candidate also contains a genuine account of a different question."

Draft line 362: "where it has not been stated, the account is unsettled wherever its verdict depends on it, and a positive verdict on an account states it."

**The verdict.** [Marr:C]

1. If `Answer` is declared to assign y, which is the only reading available in C09, F01 and F02 when y must have an assigner, then the only contrast edit replaces a component assigning a port the query reads, there is no block witness, and non-circular dependence fails in all three cases and in C09 and L01. The trick is excluded by draft line 354, and the padding is idle against it: the clause does not look at footprints or at which other components the edit replaces. This is the answer recorded for R2.9.
2. If y is declared to have no assigner (draft line 111 allows at most one assigner, so possibly none), or, in F03, if the tautological `Bridge` is declared its assigner (it has y in its footprint, which is all line 111 asks), then `flip` replaces no component assigning y, the answer changes under it, and the block witness exists. (F1), (F2), (A) and non-vacuity hold in a self-check. Only the judgment that no component merely restates the answer remains, and by draft line 362 the account is unsettled until that judgment is stated; stated honestly, it says `Answer` restates, and the account fails. The draft therefore never gives a positive verdict on the padded preset, but in this variant it excludes it only through a declared judgment, not through any condition a checker can compute.

The baseline, by contrast, asked only that the witness not itself set the queried port:

Baseline line 325: "and that does not itself set the queried port, under which the answer profile changes or ceases to be determined in the claimed way."

and defined setting only by the remark that a setting edit replaces the assigning component (baseline line 126). Read by edit tag, as `strict_baseline` reads it, the baseline admits C09 itself (limit L01, which certifies with a warning); read by what the replacing relation does, it excludes C09 and F01 as the draft does. The baseline is undetermined here, which is why the code had to choose.

**What tells against this reading.** [Marr:C] The package's positive control C10 (a genuine bridge x = y beside the same preset, expected to certify with a warning) is not an account under the draft as it stands: if `Answer` assigns y the block witness fails as above, and if `Bridge` assigns y the judgment of draft line 354 (the second quotation above) makes `Answer` a restatement, the case the draft calls the bell beside the tide (draft line 370). The draft's verdict on C10 is the support {Coin, Bridge} of Part VI, not the full candidate. So the package's expectations are not the draft's in every case, and the repair of G20 should be tested against the draft's verdicts, not against the package's controls.

The inert addition of draft line 572 concerns a pair added to a contract in question construction (Part X), not a component added to an account or a widened footprint; no clause of the draft tests components for inertness, and none needs to, because (E) does not read footprints for dependence. Attack A (draft line 727) is not refuted by the padded preset: under reading 1 it fails a computable condition, under reading 2 it fails the declared judgment, and Attack A asks for a candidate that meets all five conditions while plainly explaining nothing, which a stated false judgment does not supply.

**Conclusion.** [Marr:C] For the kernel: the spec, not the draft, admits the trick. Spec 03 §4.3 should adopt the draft's witness clause, which needs assignment in the IR, and the kernel should return unsettled, not certified, wherever the verdict turns on the restatement judgment and no judgment is declared. For the text: open in the draft, needing a choice, because the exclusion that draft lines 370 and 727 announce for an answer that moves only when it is overwritten is computable only when the component that fixes the answer is declared to assign the read port, and draft line 111 lets a modeller declare otherwise. This is the general form of FC-08, which found the same dependence for the two balances of draft line 451. See H-01.

### 4.2. Support marks against actual removal (G18: F08, F09, F10)

**The case in the draft's terms.** [Marr:C] F08: a switch component `K_sw`, a direct component `Direct` from sw to lamp, and two two-stage routes (`Relay`, `Bulb`) and (`R2`, `B2`); Γ is all six; the contract sets sw. The marks are about the family of supports (S) of draft line 410, the critical blocks (B), and critical and globally indispensable commitments (draft line 425).

**The deciding clauses.** [Marr:C] Supports are the subsets W of Γ for which (E) holds with W as active set and the other commitments entering no check (draft line 407). No upward closure is assumed (draft line 413), but where it holds, the finite monotone theorem gives the critical singletons as the union of the minimal supports and the globally indispensable ones as their intersection (draft line 427), with the step:

Draft line 427: "A member of a minimal support is critical for it."

Draft line 431: "each is contributory, neither indispensable."

Draft line 419: "the supports assessed are the ones actually written, not a support someone could write in their place."

**What the records show.** [Marr:A] The package's structure table records, for every subset of each network, the kernel's own full account check on the pruned candidate. A throwaway script (standard library, in a scratch folder outside the repository) read those records and found: the certified subsets are upward closed in all four networks (zero violations); in F08 the minimal supports are {Direct, K_sw}, {B2, K_sw, R2} and {Bulb, K_sw, Relay}, so every component is critical and only `K_sw` is globally indispensable; in F09 the minimal supports are {D1, K_sw}, {D2, K_sw} and {Bulb, K_sw, Relay}; in F10 nine minimal supports, none containing `Idle`. This rests on the package's recorded kernel verdicts, which the replay reproduced; it is a finite enumeration, so for these four networks it is proof, not a sample.

**The verdict.** [Marr:C] The wrapper's words are its own (`idle`, `two_routes`, backup partners and route arity appear nowhere in the draft), but read as claims about work they contradict the draft. The mark `idle` for `Relay`, `Bulb`, `R2` and `B2` in F08 and for `Relay` and `Bulb` in F09 denies that members of minimal supports are critical, which draft line 427 proves under conditions the records show to hold. Route arity 1 with no partners for `Direct` in F08 misses that it is critical without being indispensable, the redundant-routes case of draft line 431. Backup credit for `Idle` in F10 gives work to a component in no minimal support, hence critical in no support. Nothing in the draft admits these marks; the wrapper infers them from single, pairwise and group drops instead of computing (S), and its drop test checks (A) and NC++ on a relaxed model rather than (E) on W (the package reports that the three agree on these networks).

**Conclusion.** [Marr:C] Closed by the draft as it stands: Part VI defines exactly the quantities the marks should report. The fault is the wrapper's alone.

### 4.3. A boundary without its baseline pair (G04: F13)

**The case in the draft's terms.** [Marr:C] The switch–relay–bulb target with boundaries b0 and b1; contract C = {(1, b0), (toggle, b0), (toggle, b1)}; the baseline pair of b1 is missing.

**The deciding clauses.** [Marr:C] The draft asks that a question's contract contain the baseline pair of its baseline boundary (draft line 191), which F13's does. (F1), (F2) and (A) are pairwise conditions and read no other pair. Role comparisons require both compared pairs in C (draft line 135), but (E) reads no role. Non-circular dependence needs one witnessing pair; (toggle, b0) is one, compared with (1, b0), which is in C.

**The verdict.** [Marr:C] Admitted: F13 is an account under the draft, so the kernel's certificate is right by the draft and wrong only by its own spec 03 §2 item 4 (CFS-S04, a candidate strengthening that no record shows approved). One point was found on the way: draft line 354 says that the answer profile changes under the witnessing pair without saying against which pair, or whether that pair must be in C. The answer profile is defined on every pair (draft line 193), so a contract whose only contrast sits at a boundary without its baseline pair would pass or fail on a reading the text leaves open. The kernel's NC-3 compares with the baseline pair of the same boundary and requires it in C.

**Conclusion.** [Marr:C] For F13, closed (the draft certifies it; the code fails only its own spec, which should follow the draft or keep CFS-S04 as an explicit strengthening). The comparison pair of the block witness is open and needs a small choice (H-02).

### 4.4. Contract history: replacement, disagreeing records, ledger item A13 (G06, G07: F14 to F18, A04)

**The case in the draft's terms.** [Marr:C] A contract C fails at a pair; the claimant drops that pair and adds an unrelated one (F14), or records a ledger that disagrees with the question asked (F15), or gives the ledger a fresh id while the verdict keeps the old one (F16), and the harness certifies the new contract under the old contract id.

**The deciding clauses.** [Marr:C] The contract is an index, not a label:

Draft line 51: "every claim is relative to them, and none is a predicate that could be true or false."

Draft line 213: "and a stated scope is what makes it one."

Draft line 213: "a narrowing adopted after a failure is a new claim at a new index (Part VIII)."

Draft line 502: "A proposition indexed to a contract remains that proposition when a later theory changes the current contract. A new index is a new claim."

Draft line 821: "Goalpost-moving is the act of changing the index without recording the change, and it is a failure of the record, not a licensed operation of the semantics."

Draft line 217 adds that changing the contract or the query during an assessment without recording that the claim has changed is prohibited.

**The verdict.** [Marr:C] Excluded. A replacement changes the set of pairs, so it changes the index, and the result is a new claim whatever label it carries; it may be true at its new index (control C16), but it is not the old claim, and recording it under the old contract's id is the failure of the record that draft line 821 names. Because a stated scope is part of what makes a contract (draft line 213), a post-failure exclusion with unchanged pairs also changes the index. The draft's rule is identity by content: two records with one label and different pairs are two indices, and a ledger whose entry differs from the question asked (F15) or whose id differs from the verdict's (F16) is a record of a different claim from the one assessed. F17, F18 and A04 are failures of the record's integrity that the same lines rule out.

**Conclusion.** [Marr:C] Closed by the draft as it stands. It supports option 2 of ledger item A13 (any dropped pair, or a post-failure exclusion, makes a new claim) and goes further: any change of pairs or stated scope is a new index, and the label is not the index. The defect lies in spec 02 §2.7.2 (strict-subset narrowing) and in the code; A13 itself remains the owner's to decide, and the draft's text is the evidence for its option 2.

### 4.5. Verdicts not bound to their objects; the query range (G05, G08: A01, F23, A02; limits L04, L05)

**The cases in the draft's terms.** [Marr:C] A01: an account claim about the tuple of target, question, transport and active set, with one model E, is checked on a different E. F23: a transport whose record names organizations other than its domain and codomain. L04: the active set checked is larger than the one submitted. A02: two queries under one label, one in the transport's query range and one not.

**The deciding clauses.** [Marr:C] An account is a predicate of one candidate, the tuple of draft line 330, and a transport is from one organization to another (draft line 242); the active set is an identified set of commitments (draft line 330). A checker's provenance is recorded (draft line 280), and test evidence covers only what was tested:

Draft line 542: "A receipt from tests covers the pairs tested."

The query range is a set of queries:

Draft line 374: "Breadth can be read off a transport: the queries it answers on a contract,"

**The verdict.** [Marr:C] Excluded in each case. A verdict computed on one model is not a verdict on another; a record naming other endpoints is not a record of this transport; a range is a set of queries, so no query can be both in it and out of it, and a label is not a query. The draft does not speak about handles or registries (L05): how a tool resolves names is outside what the theory claims, as draft line 47 says: the text defines the classes and proves no one a member. L04 is a missing record of a changed Γ, ruled out by the same reading of draft line 330.

**Conclusion.** [Marr:C] Closed by the draft (A01, F23, A02, L04); L05 is outside what the theory claims.

### 4.6. Vacuous checks and ill-formed input objects (G03, G13, G14, G15: F11, F12, F20, F21, F24, F25, F29; limits A08, A09)

[Marr:C] These do not need the text, but each was checked against it. (F1) quantifies over nonempty sets of active components and pairs of C, so on an empty contract or empty Γ it is vacuously true; (E) cannot be, because its block witness needs a pair. The draft offers no verdict on (F1) alone and nothing called a dual comparison, so F11, F12 and A09 are outside what the theory claims: the fault is reporting a vacuous pass as a pass. A08 agrees with the draft, which puts a contract of relabelings under non-circular dependence, not non-vacuity (draft line 356). A relation must be a subset of the product of its footprint's domains (draft lines 111 to 114), so a formula dividing by zero, or reading an undeclared port, names no relation (F24, F25); a query reads each solution and applies an operation to the set of readings (draft line 348), and a partition with two labels for one value is not a reading (F29). An exclusion is a stated scope for an admitted edit left out of C:

Draft line 356: "is excluded by a stated scope, not silently."

so an exclusion naming no edit, or an edit in C, is not a stated scope (F20, F21). All closed by the draft; the faults are input validation.

## 5. Points for the closing batch of the revision

- **H-01. Draft lines 111, 354, 370 and 727 (related: FC-08, FC-02, answers recorded for R2.8 to R2.10). Needs a choice.** The block witness excludes a contrast that overwrites the answer only when the component that fixes the answer is declared to assign the read port, and line 111 lets a read port have no assigner, or an assigner whose relation does not constrain it; lines 370 and 727 state the exclusion without that condition. Question: how is an answer that moves only when it is overwritten to fail non-circular dependence when the overwritten component is not declared the assigner? Options:
  1. State that in that case the restatement judgment decides (one sentence after the witness clause of line 354, or at line 370). Cost: none in what the theory claims; the exclusion stays uncheckable without the judgment, so a checker must return unsettled until the judgment is stated.
  2. Require that every port a query reads be assigned, and that a component assign only ports its relation constrains at some admitted pair (at line 111). Cost: a new well-formedness condition on organizations; closes F01 to F03 and their variants by a computable condition; may change verdicts where a read port is exogenous (which non-circular dependence already forbids as an unanalysed input) and the roles of FC-02's unassigned ports.
  3. Make the witness clause semantic: the witnessing edit replaces no component whose replacing relation at that pair constrains a read port, whatever the assignment (line 354). Cost: departs from the answer recorded for R2.9; changes which edits witness in organizations where a component that constrains a read port is not its assigner, and admits law changes whose new relation leaves the read port's values unrestricted, which R2.9 now excludes.

  Recommended on the stated rule: option 1. The owner's own sentences at lines 370 and 727 (both in the later text) are satisfied by it, since the judgment is part of non-circular dependence, and the answers recorded for R2.8 (assignment is data) and R2.10 (non-restatement is a criticizable judgment) support it; it changes least. Those answers were left to the recommendation and the owner has not read them. If the owner wants the exclusion to be checkable by a machine without a declared judgment, option 2 is the one that does that at the least cost.
- **H-02. Draft line 354 (related: answer recorded for R1.1, draft line 135). Needs a choice; minor.** The witness clause says the answer profile changes under the witnessing pair without saying against which pair, or whether that pair must be in C. Options: (1) against the unedited pair at the same boundary, which must be in C; cost: an account whose only contrast sits at a boundary without its baseline pair fails, and the kernel's NC-3 already reads it this way. (2) against the unedited pair at the same boundary, in C or not; cost: the comparison may read a pair the claim does not range over, which line 135 forbids for roles. (3) against any pair of C at the same boundary; cost: a witness could compare two edits and say nothing about the block's work against the baseline. Recommended: option 1, the reading the answer recorded for R1.1 gives role comparisons and the one the harness already implements; where the text does not decide, it also changes least in practice.

## 6. What the harness needs before its verdicts can be relied on

In priority order; each item says what must hold, not how to code it.

1. [Marr:A] Distinct names are distinct variables: no port, tuple field or tracker can share a solver variable with another, and every witness and core is replayed against the original relations before it is reported (G01).
2. [Marr:A] Every verdict is bound to the exact objects it was computed on: target, question, contract pairs with stated scope, model, transport, active set and mode, by content and not by label; disagreeing copies are refused, and the effective inputs are echoed with the verdict (G05, G06, G07, L04).
3. [Marr:A] The input layer is lossless and strict: duplicate and unknown keys refused, decimal tokens kept exact, no type coercion of flags, no truncation or overwrite, every formula validated before simplification, partition maps checked to be functions, exclusions checked against the organization and the contract (G10 to G16).
4. [Marr:C] Non-circular dependence is checked as the draft states it: the witness may not replace a component assigning a read port, whatever else it replaces, which needs assignment recorded in the IR; where the verdict depends on the restatement judgment and none is declared, the result is unsettled, not certified. Until then, a certificate that rests on an edit replacing a clamp together with an unrelated component should not be issued (G20, H-01).
5. [Marr:C] The contract-history record treats any change of pairs or stated scope as a new index, is append-only in fact, and its dry run and append agree (G06, G07).
6. [Marr:A] Checks that compared nothing, or less than was supplied, say so and never pass (G03, A09).
7. [Marr:A] Wrapper marks of support and redundancy are read from the supports and minimal supports of Part VI where enumerable, withheld otherwise; warnings read the port map in its declared direction and test what a relation constrains (G17, G18).
8. [Marr:A] Errors are reported as errors: an invalid input is not a refutation, a failing diagnostic does not discard the primary verdict, and the exit code reflects the status (G09, G19).
9. [Marr:A] Exported values are exact or marked approximate (G02), and the account check enforces exactly the preconditions its spec states, with the spec brought to what the draft requires (G04).

## 7. What was not checked

- The repository's test suite and the package's upstream suite were not run; the package's replay was not repeated here. The replay report in this folder was read only in its summary and its table of command-line cases.
- Only four variant cases were run on the kernel (section 3, G20). The code locations of the other groups were read, not exercised; for the input-layer and wrapper groups the package's recorded outputs, which the replay reproduced, were relied on.
- The wrapper was read only where the cases point (its evaluation function, marks, diagnostics and main function).
- The support analysis of section 4.2 rests on the package's recorded per-subset kernel verdicts for four networks; whether the wrapper's marks are wrong on other networks was not tested, and upward closure of the supports was checked only for those four.
- The draft was read in Part 0, Parts II, III, V and VI in full, and Parts IV, VIII to X, XIV and XV and Derivation 7 where cited; the other derivations and Parts VII and XI to XIII were not read for this report. The final check's findings were read in their summary tables and in FC-01 to FC-16; the FR findings only in their table and sections 7 to 9.
- Whether spec 03's NC-F rule, recorded there as approved on 2026-12-08, was approved in the owner's words was not checked against the ledger; this report does not call it the owner's decision.
- The claim in 4.1 that C10 fails under the draft depends on the restatement judgment; that judgment is the owner's text's to make, and this report states what the draft's clauses give, not that the judgment has been made.
