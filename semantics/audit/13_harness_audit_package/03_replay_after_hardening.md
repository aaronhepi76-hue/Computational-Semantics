---
title: "Harness audit package: its cases rerun against the harness after the owner's hardening commits"
created: 2026-12-15
status: draft
method: "LLM-assisted. One coding agent reran the package's recorded cases and its regression suite with the repository's interpreter against the harness at commit d775163 and compared the outputs with the package's records and with the replay at 84e1880."
package: "semantics/imports/2026-12-14_fable_harness_audit_84e1880/"
layer: semantics (verification of an imported package; see ADR-0005)
---

# Harness audit package: cases rerun after the hardening commits

## Summary

[Marr:I] Of the 39 failure scenarios (F01 to F39), 11 still give the recorded result (F04, F05, F07, F08, F09, F10, F32, F35, F36, F37, F39) and 28 give a different result. Of the 28, 10 now give status refuted (F01, F02, F03, F13, F14, F15, F16, F17, F18, F23), 15 now end with an error and exit code 1 instead of a certified document or a recorded error (F06, F11, F12, F19 to F22, F24 to F30, F38; 15 in all), F31 changed from a refuted document to an error, and F33 and F34 changed from a recorded error to a certified document. All 21 controls and all 5 limits give the recorded status and the same signature the runner compares. Two of those controls (C11, C20) differ from the record in the full document, in the details of their identifiability report (one added key). The regression suite gives 12 failed and 47 passed (it was 46 failed and 13 passed). The package's `audit/api.py` stopped on its first probe when run as the runner runs it, so its ten probes (A01 to A10) and 24 cross-checks were rerun one at a time with a separate wrapper: 4 probes give the recorded result (A05, A08, A09, A10) and 6 differ (A01, A02 and A06 now raise a CFSIRError, and A03, A04 and A07 give a different value), and 7 of the 24 cross-checks give the recorded result while 17 differ (all 17 either raise an error or have a different value than recorded). The structure comparison step of the runner was skipped because of that stop; run on its own, the structure script gives the same four subset tables as the record and a different clamp table (the eight preset variants of the clamp table that were recorded as certified now give refuted). The Boolean relation checks (5,807 checks in each of two configurations) and the projection checks (3,072 checks in each of two configurations) gave no disagreements, and nothing timed out.

## Environment and what was changed in the copy

- Interpreter: the repository's virtual environment, CPython 3.12.3. The runner sets `PYTHONHASHSEED=0` and a timing scale `FABLE_SLA_SCALE=2.0`; the machine has 4 processors. No package was installed and no network was used.
- Harness: the repository at commit `d775163` (`HEAD`), after the commits `d5ce748` and `d775163`. The repository's working tree was not modified by the rerun.
- Scratch copy: the unpacked package was copied to a new folder, and the original was left untouched. The runner and the audit code find the harness through `source/src` (the path that the runner and `audit/cli.py` put on `PYTHONPATH`, and that `audit/test_regressions.py` puts on `sys.path`). The only change in the copy was the following. `source/src` and `source/tests` were renamed to `source/src_84e1880` and `source/tests_84e1880`, and complete copies of the repository's `src` and `tests` were put in their place (bytecode caches and egg-info folders removed from the copy). `diff -rq` (ignoring bytecode caches) reports no difference between the new `source/src` and `source/tests` and the repository's `src` and `tests`. The cases, the recorded results, the runner and the audit code were not edited.
- The output folder of the earlier replay, which the copy carried, was first saved as `replay_at_84e1880_earlier`. After the run, the files in `replay/` that this run had not rewritten (the old `api.json`, 16 old `cli/*.json` documents and 2 old logs) were deleted, so that `replay/` holds only output of this run. The saved folder still holds them.
- `run.py --check-files` in the copy now reports "1220 archived files checked. 13 missing or changed", exit code 1. This is expected, because the source differs from the archived source.

## Commands run

| Command (in the scratch copy) | Exit code | Result |
|---|---|---|
| `run.py --check-files`, before the change | 0 | 1,220 files checked, none missing or changed |
| `run.py` (full replay, about 2 minutes 41 seconds) | 1 | Printed "Changed results or execution errors [['cli.py'], ['api.py']]". `cli.py` exited 1 because 28 failure scenarios differ; `api.py` stopped with an error on its first probe. The other five steps (structures, Boolean default, Boolean fallback, projections default, projections fallback) exited 0. |
| `run.py --regressions` (about 13 seconds) | 1 | 12 failed, 47 passed |
| the same pytest command as the runner's, with `-rA` added and `--tb=no`, to list each test's result | 1 | 12 failed, 47 passed (the same set) |
| a separate wrapper script (kept outside the scratch copy of the package) that reads `audit/api.py` unchanged, transforms its syntax tree in memory so that each probe and each cross-check runs in its own try/except, and runs it with the same interpreter, `PYTHONHASHSEED=0`, `FABLE_SLA_SCALE=2.0` and the copy's `source/src` | 0 | All 34 entries ran to a result or to a recorded error; the output `api.json` was written. See the section on the API probes. |
| `run.py --check-files`, after the change | 1 | 13 files changed, as expected |
| `run.py --upstream` | not run | excluded by instruction |

## The 65 command-line cases

"Recorded status" is the account status in the package's record (or the error class where there is no document). "Status now" is the same field in this run; "error: X" means no account document was produced and X is the error class (all pydantic validation errors are written as ValidationError). "Same?" is yes when the whole signature the runner compares (status or error class, clamp warning, component marks, route arity, identifiability, dual status, counterexample kind) and the exit code both match the record.

| Case | Kind | Recorded status | Status now | Exit code now | Same? |
|---|---|---|---|---|---|
| C01 | control | certified | certified | 0 | yes |
| C02 | control | certified | certified | 0 | yes |
| C03 | control | not_settled | not_settled | 0 | yes |
| C04 | control | not_settled | not_settled | 0 | yes |
| C05 | control | refuted | refuted | 0 | yes |
| C06 | control | refuted | refuted | 0 | yes |
| C07 | control | refuted | refuted | 0 | yes |
| C08 | control | unsettled | unsettled | 0 | yes |
| C09 | control | refuted | refuted | 0 | yes |
| C10 | control | certified | certified | 0 | yes |
| F01 | finding | certified | refuted | 0 | no |
| F02 | finding | certified | refuted | 0 | no |
| F03 | finding | certified | refuted | 0 | no |
| F04 | finding | certified | certified | 0 | yes |
| F05 | finding | certified | certified | 0 | yes |
| L01 | limit | certified | certified | 0 | yes |
| C11 | control | refuted | refuted | 0 | yes |
| F06 | finding | certified | error: ValidationError | 1 | no |
| F07 | finding | certified | certified | 0 | yes |
| C12 | control | certified | certified | 0 | yes |
| F08 | finding | certified | certified | 0 | yes |
| F09 | finding | certified | certified | 0 | yes |
| F10 | finding | certified | certified | 0 | yes |
| C13 | control | certified | certified | 0 | yes |
| F11 | finding | certified | error: CFSIRError | 1 | no |
| F12 | finding | certified | error: CFSIRError | 1 | no |
| L02 | limit | certified | certified | 0 | yes |
| L03 | limit | certified | certified | 0 | yes |
| C14 | control | certified | certified | 0 | yes |
| F13 | finding | certified | refuted | 0 | no |
| C15 | control | refuted | refuted | 0 | yes |
| F14 | finding | certified | refuted | 0 | no |
| F15 | finding | certified | refuted | 0 | no |
| F16 | finding | certified | refuted | 0 | no |
| F17 | finding | certified | refuted | 0 | no |
| F18 | finding | certified | refuted | 0 | no |
| C16 | control | certified | certified | 0 | yes |
| C17 | control | refuted | refuted | 0 | yes |
| F19 | finding | certified | error: CFSIRError | 1 | no |
| F20 | finding | certified | error: CFSIRError | 1 | no |
| F21 | finding | certified | error: CFSIRError | 1 | no |
| L04 | limit | certified | certified | 0 | yes |
| F22 | finding | certified | error: CFSIRError | 1 | no |
| F23 | finding | certified | refuted | 0 | no |
| L05 | limit | certified | certified | 0 | yes |
| F24 | finding | certified | error: FragmentViolationError | 1 | no |
| F25 | finding | certified | error: ValidationError | 1 | no |
| F26 | finding | certified | error: CFSIRError | 1 | no |
| F27 | finding | certified | error: CFSIRError | 1 | no |
| F28 | finding | certified | error: CFSIRError | 1 | no |
| F29 | finding | certified | error: ValidationError | 1 | no |
| F30 | finding | certified | error: CFSIRError | 1 | no |
| F31 | finding | refuted | error: FootprintViolationError | 1 | no |
| F32 | finding | CFSIRError | error: CFSIRError | 1 | yes |
| F33 | finding | CFSIRError | certified | 0 | no |
| F34 | finding | FragmentViolationError | certified | 0 | no |
| F35 | finding | CFSIRError | error: CFSIRError | 1 | yes |
| F36 | finding | KeyError | error: KeyError | 1 | yes |
| F37 | finding | certified | certified | 0 | yes |
| C18 | control | refuted | refuted | 0 | yes |
| C19 | control | certified | certified | 0 | yes |
| C20 | control | refuted | refuted | 0 | yes |
| F38 | finding | certified | error: ValidationError | 1 | no |
| C21 | control | refuted | refuted | 0 | yes |
| F39 | finding | certified | certified | 0 | yes |

Counts: same 37 (21 controls, 5 limits, 11 failure scenarios), different 28 (all failure scenarios). Full documents were also compared for the 44 cases that have a document both in the record and now (fields: status, component marks, identifiability, dual result, counterexample, warnings; timings and paths ignored). They agree for 31 of them; the 13 that differ are F01, F02, F03, F13, F14, F15, F16, F17, F18, F23 (status, marks, counterexample), and C11, C20 and F07 (identifiability report only).

### Controls that changed

No control changed in status, marks, exit code or signature. Two controls differ in the full document:

- C11 (status refuted, unchanged). The identifiability entry in its `details` has a new key `"approximate_witness_ports": [{}, {}]`; the record has no such key.
- C20 (status refuted, unchanged). The identifiability entry in its `details` has the same new key `"approximate_witness_ports": [{}, {}]`.

For comparison, F07 (a failure scenario) has the same key filled in: `"approximate_witness_ports": [{"x": "-1.4142135623?"}, {"x": "1.4142135623?"}]`, and its signature still equals the record.

## API probes and other checks

- API probes and cross-checks (`audit/api.py`, records A01 to A10 and 24 cross-checks). Run as the runner runs it, the script stopped on its first probe, A01, at its line 79 (the call `check_account(d, d, q, c)`), with exit code 1 and the error `fable_harness.ir.errors.CFSIRError: CandidateAccountIR.model_org ('opposite') does not match compiled model organization ('switch_lamp_target').`, and wrote no `api.json`. The probes were then rerun one at a time with a separate wrapper script, kept outside the scratch copy of the package. The wrapper reads `audit/api.py` without editing it, changes its syntax tree in memory so that each group of statements ending in a probe or cross-check record, and each iteration of a loop that records, runs inside its own try/except, and records the exact class and first line of any error. Nothing else was changed. All 34 entries ran to a result or to an error that the wrapper recorded. "Same" means the recorded flag and the whole recorded evidence are equal to the evidence now; where a probe raised an error, the error is the result now. The recorded results are the package's `api.json`, which the earlier replay reproduced exactly. Counts: probes, 4 same and 6 different; cross-checks, 7 same and 17 different.

| Probe | Title | Recorded result | Result now | Same or different |
|---|---|---|---|---|
| A01 | A certificate can refer to a different model | finding; proper verdict refuted, swapped-model verdict certified | raises `CFSIRError`: `CandidateAccountIR.model_org ('opposite') does not match compiled model organization ('switch_lamp_target').` | different |
| A02 | One query ID is both passing and failing | finding; query ID `same` on the passing list while its stored entry fails | raises `CFSIRError`: `Duplicate qrange query_id: 'same'. Provide unique qrange query_id entries.` | different |
| A03 | A satisfiable law is reported as an unsatisfiable core | finding; core `[]` for port `ordinary`, core `['A']` for port `__mus_0_A` | core `[]` for `ordinary` and core `[]` for `__mus_0_A`; both feasible | different |
| A04 | Reading the append-only ledger exposes mutable history | finding; verdict before the removal refuted, after certified | verdict before refuted, after refuted; the stored entry still lists the pair `['old', 'b0']` | different |
| A05 | Compiled results go stale after in-place edits | limit; first obs_infeasible, cached obs_infeasible, fresh identified | the same values | same |
| A06 | Extra observation and rule-state coordinates vanish | finding; each normalized query has one value | raises `CFSIRError`: `Identification obs_values length (2) does not match obs_ports length (1).` | different |
| A07 | Equivalent feature strings take inconsistent parsing paths | finding; `sw`, `(sw)`, `(true)` identified; ` sw ` and `true` each a CFSIRError (`Target feature port ' sw ' not found in organization 'switch_lamp_target'.`, `Target feature port 'true' not found in organization 'switch_lamp_target'.`) | all five strings (`sw`, ` sw `, `(sw)`, `true`, `(true)`) give `identified` | different |
| A08 | Non-vacuity by itself can accept a no-change test | limit; standalone certified for both inputs, account refuted, with-candidate certified for the identical input | the same values | same |
| A09 | Empty scopes at lower-level APIs | limit; three of the four empty-scope sub-checks certified | the same values | same |
| A10 | A port named true is interpreted as a literal | limit; feature status ambiguous for `true`, identified for `v` | the same values | same |

| Cross-check | What it checks | Recorded result | Result now | Same or different |
|---|---|---|---|---|
| F06 | `hidden` and `x\x00free` ports compared at the 3000 ms and 99 ms caps | recorded: match | raises `ValidationError`: `1 validation error for PortDecl` (next line: `Value error, Invalid control character in port_id 'x\x00free'.`) | different |
| F07 | irrational witnesses | recorded: match | the same values | same |
| F13 | closure error and account verdict | closure error `BoundaryBaselineClosureError`, account certified | raises `BoundaryBaselineClosureError`: `Boundary-Baseline Closure violated under strengthened_v1: contract is missing baseline pair(s) [('id', 'b1')].` | different |
| C15 | ledger control | recorded: match | the same values | same |
| C16 | ledger control | recorded: match | the same values | same |
| F14 | post-failure narrowing | account certified, append `CONSISTENT` | account refuted; append raises `PostFailureNarrowingError`: `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING: entry 'e2' narrows contract_pairs after failure events ['failed_old'] while reusing contract_id 'htv_q_lamp'. Assign a distinct new contract_id in DeclaredIndices.` | different |
| F15 | ledger index | account certified, append `CONSISTENT` | account refuted, append `CONSISTENT` | different |
| F16 | ledger index | account certified, append `NEW_INDEX_CLAIM` | account refuted, append `NEW_INDEX_CLAIM` | different |
| F17 | ledger narrowing | account certified, append error `PostFailureNarrowingError`: `Narrowing contract_pairs from prior entry 'e1' requires a distinct new contract_id (got 'htv_q_lamp').` | account refuted, append error `PostFailureNarrowingError`: `NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING: entry 'e2' narrows contract_pairs after failure events [] while reusing contract_id 'htv_q_lamp'. Assign a distinct new contract_id in DeclaredIndices.` | different |
| F18 | ledger duplicate entry | account certified, append error `Duplicate ScopeLedgerEntry entry_id 'e1'.` | account refuted, the same append error | different |
| F24 | division by zero in a formula | account certified | raises `FragmentViolationError`: `Division by zero in formula.` | different |
| F25 | unknown footprint port | account certified | raises `ValidationError`: `1 validation error for OrganizationIR` (next line: `Value error, Component 'Bulb' references unknown footprint port 'missing_port'.`) | different |
| F26 | empty boundaries | account certified | raises `CFSIRError`: `Organization spec 'boundaries' must be non-empty.` | different |
| F27 | duplicate component | account certified | raises `CFSIRError`: `Duplicate component declaration 'Relay'.` | different |
| F28 | partition map row width | account certified | raises `CFSIRError`: `partition_map row 0 has 2 coordinate(s), expected 1 for target_ports ['lamp'].` | different |
| F30 | contract pair of three items | account certified | raises `CFSIRError`: `Invalid contract_pairs entry ['toggle', 'b0', 'unbound']; expected edit_id string or 2-element (edit_id, boundary_id) pair.` | different |
| L04 | limit input | account certified | the same values | same |
| F19 | non-boolean flag | account certified | raises `CFSIRError`: `Expected boolean for 'auto_exclude_other_edits', got str ('false').` | different |
| F22 | misspelled key | account certified | raises `CFSIRError`: `Unknown key(s) ['canddiate'] in verification spec.` | different |
| F29 | conflicting partition labels | account certified, swapped rows refuted | raises `ValidationError`: `1 validation error for QProd` (next line: `Value error, Conflicting partition_map labels 'off' vs 'on' for identical tuple.`) | different |
| C20 | end-to-end answer check | recorded: match | the same values | same |
| F38 | end-to-end answer check | account certified | raises `ValidationError`: `1 validation error for PortDecl` (next line: `Value error, Invalid control character in port_id 'lamp\x00free'.`) | different |
| C21 | exact decimal string | recorded: match | the same values | same |
| F39 | decimal digit lost in JSON | recorded: match | the same values | same |
- Structure comparison (`audit/structures.py`): the runner skipped its comparison of `structures.json` with the record, because a step had failed. Run by the runner as a step it exited 0 and wrote its files. The four subset tables (C12 32 subsets, F08 64, F09 32, F10 256) are byte-identical to the record. The 48 clamp input files in `clamps/` are byte-identical to the record. `clamps.csv` differs from the record, and `structures.json` is not equal to the record, in these respects only: for the variants `pad_answer`, `pad_coin`, `wider_footprint` and `always_true_bridge` (32 table rows in all, 8 for each of the four variants), the record says status certified with account mark held, and this run says status refuted with account mark refuted. The `true_wire` and `disconnected` variants are unchanged.
- Preset-answer variants (48 runs): counts in this run are always_true_bridge refuted 8, disconnected refuted 8, pad_answer refuted 8, pad_coin refuted 8, true_wire certified 8, wider_footprint refuted 8. `certified_presets_without_wire` is 0 (recorded 32) and `certified_presets_without_wire_or_warning` is 0 (recorded 16). The 8 variants with a true wire are certified, as recorded.
- Boolean relations, default configuration: 5,807 checks, 0 disagreements. `boolean-default.csv` is byte-identical to the record.
- Boolean relations, 99 ms fallback configuration: 5,807 checks, 0 disagreements; `boolean-fallback.csv` byte-identical to the record.
- Projections, default configuration: 3,072 checks, 0 disagreements; `project-default.csv` byte-identical to the record.
- Projections, 99 ms fallback configuration: 3,072 checks, 0 disagreements; `project-fallback.csv` byte-identical to the record. Nothing timed out, so no rerun was needed.

## Regression suite

Result now: 12 failed, 47 passed in about 12.8 seconds (exit code 1). At `84e1880` the record (`results/regressions.log`, and the earlier replay) has 46 failed and 13 passed. Cases for tests that name no case in their parameters are given where the test calls a case (F07, F10, F31) or, for the API-probe tests, by the order and title of the probes (A01 to A04, A06, A07); that mapping of the last group is by title only.

| Test | Case | Result at 84e1880 | Result now |
|---|---|---|---|
| `test_must_not_certify[F01]` | F01 | failed | passed |
| `test_must_not_certify[F02]` | F02 | failed | passed |
| `test_must_not_certify[F03]` | F03 | failed | passed |
| `test_must_not_certify[F06]` | F06 | failed | passed |
| `test_must_not_certify[F13]` | F13 | failed | passed |
| `test_must_not_certify[F14]` | F14 | failed | passed |
| `test_must_not_certify[F15]` | F15 | failed | passed |
| `test_must_not_certify[F16]` | F16 | failed | passed |
| `test_must_not_certify[F17]` | F17 | failed | passed |
| `test_must_not_certify[F18]` | F18 | failed | passed |
| `test_must_not_certify[F19]` | F19 | failed | passed |
| `test_must_not_certify[F20]` | F20 | failed | passed |
| `test_must_not_certify[F21]` | F21 | failed | passed |
| `test_must_not_certify[F22]` | F22 | failed | passed |
| `test_must_not_certify[F23]` | F23 | failed | passed |
| `test_must_not_certify[F24]` | F24 | failed | passed |
| `test_must_not_certify[F25]` | F25 | failed | passed |
| `test_must_not_certify[F26]` | F26 | failed | passed |
| `test_must_not_certify[F27]` | F27 | failed | passed |
| `test_must_not_certify[F28]` | F28 | failed | passed |
| `test_must_not_certify[F29]` | F29 | failed | passed |
| `test_must_not_certify[F30]` | F30 | failed | passed |
| `test_must_not_certify[F38]` | F38 | failed | passed |
| `test_raw_json_must_not_certify[F37]` | F37 | failed | failed |
| `test_raw_json_must_not_certify[F39]` | F39 | failed | failed |
| `test_no_vacuous_dual_certificate[F11]` | F11 | failed | passed |
| `test_no_vacuous_dual_certificate[F12]` | F12 | failed | passed |
| `test_clamp_warning[F04-True]` | F04 | failed | failed |
| `test_clamp_warning[F05-False]` | F05 | failed | failed |
| `test_irrational_witness_is_exact_or_marked` | F07 | failed | failed |
| `test_complete_routes_are_not_idle[F08-names0]` | F08 | failed | failed |
| `test_complete_routes_are_not_idle[F09-names1]` | F09 | failed | failed |
| `test_tautology_has_no_backup_credit` | F10 | failed | failed |
| `test_bad_question_is_not_a_counterexample` | F31 | failed | passed |
| `test_diagnostic_preserves_primary_report[F32-unsettled]` | F32 | failed | failed |
| `test_diagnostic_preserves_primary_report[F33-certified]` | F33 | failed | failed |
| `test_diagnostic_preserves_primary_report[F34-certified]` | F34 | failed | passed |
| `test_diagnostic_preserves_primary_report[F35-certified]` | F35 | failed | failed |
| `test_diagnostic_preserves_primary_report[F36-not_settled]` | F36 | failed | failed |
| `test_candidate_is_bound_to_model` | A01 | failed | passed |
| `test_duplicate_query_names_cannot_contradict` | A02 | failed | passed |
| `test_satisfiable_core` | A03 | failed | passed |
| `test_ledger_cannot_be_edited_via_reader` | A04 | failed | passed |
| `test_rejects_surplus_values[query0]` | A06 | failed | passed |
| `test_rejects_surplus_values[query1]` | A06 | failed | passed |
| `test_feature_whitespace` | A07 | failed | passed |
| `test_controls[C01-certified]` | C01 | passed | passed |
| `test_controls[C02-certified]` | C02 | passed | passed |
| `test_controls[C03-not_settled]` | C03 | passed | passed |
| `test_controls[C05-refuted]` | C05 | passed | passed |
| `test_controls[C06-refuted]` | C06 | passed | passed |
| `test_controls[C08-unsettled]` | C08 | passed | passed |
| `test_controls[C09-refuted]` | C09 | passed | passed |
| `test_controls[C10-certified]` | C10 | passed | passed |
| `test_controls[C12-certified]` | C12 | passed | passed |
| `test_controls[C15-refuted]` | C15 | passed | passed |
| `test_controls[C16-certified]` | C16 | passed | passed |
| `test_controls[C20-refuted]` | C20 | passed | passed |
| `test_controls[C21-refuted]` | C21 | passed | passed |


Counts by result: failed at both commits 12; failed at `84e1880` and passed now 34; passed at both 13. No test passed at `84e1880` and fails now.

## Differences quoted in full

The 28 failure scenarios that give a different result. Each entry is: the recorded status or error class, then the new result.

- F01 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_circularity_defect, exit code 0.
- F02 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_circularity_defect, exit code 0.
- F03 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_circularity_defect, exit code 0.
- F06 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `pydantic_core._pydantic_core.ValidationError: 1 validation error for PortDecl`; the next line is `  Value error, Invalid control character in port_id 'x\x00free'.` followed by the validator's bracketed detail.
- F11 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: check_dual_metamorphic requires non-empty contract_pairs.`.
- F12 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: check_dual_metamorphic requires non-empty port_glossary and comp_glossary.`.
- F13 (finding). Recorded: status certified. Now: status refuted, counterexample kind BoundaryBaselineClosureError, exit code 0.
- F14 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_vacuity_defect, exit code 0.
- F15 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_vacuity_defect, exit code 0.
- F16 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_vacuity_defect, exit code 0.
- F17 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_vacuity_defect, exit code 0.
- F18 (finding). Recorded: status certified. Now: status refuted, counterexample kind non_vacuity_defect, exit code 0.
- F19 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: Expected boolean for 'auto_exclude_other_edits', got str ('false').`.
- F20 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: ScopeExclusion references unknown edit_id 'missing' in organization 'switch_lamp_target'.`.
- F21 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: Edit 'toggle' cannot be both in contract_pairs and in scope_exclusions.`.
- F22 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: Unknown key(s) ['canddiate'] in verification spec.`.
- F23 (finding). Recorded: status certified. Now: status refuted, counterexample kind CFSIRError, exit code 0.
- F24 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.FragmentViolationError: Division by zero in formula.`.
- F25 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `pydantic_core._pydantic_core.ValidationError: 1 validation error for OrganizationIR`; the next line is `  Value error, Component 'Bulb' references unknown footprint port 'missing_port'.` followed by the validator's bracketed detail.
- F26 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: Organization spec 'boundaries' must be non-empty.`.
- F27 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: Duplicate component declaration 'Relay'.`.
- F28 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: partition_map row 0 has 2 coordinate(s), expected 1 for target_ports ['lamp'].`.
- F29 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `pydantic_core._pydantic_core.ValidationError: 1 validation error for QProd`; the next line is `  Value error, Conflicting partition_map labels 'off' vs 'on' for identical tuple.` followed by the validator's bracketed detail.
- F30 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.CFSIRError: Invalid contract_pairs entry ['toggle', 'b0', 'unbound']; expected edit_id string or 2-element (edit_id, boundary_id) pair.`.
- F31 (finding). Recorded: status refuted, counterexample kind FootprintViolationError. Now: no account document, exit code 1; the first line of the error message is: `fable_harness.ir.errors.FootprintViolationError: Question 'q_lamp' references unknown port 'misspelled' in organization 'switch_lamp_target'.`.
- F33 (finding). Recorded: error class CFSIRError, exit code 1. Now: status certified, identifiability obs_infeasible, exit code 0.
- F34 (finding). Recorded: error class FragmentViolationError, exit code 1. Now: status certified, identifiability identified, exit code 0.
- F38 (finding). Recorded: status certified. Now: no account document, exit code 1; the first line of the error message is: `pydantic_core._pydantic_core.ValidationError: 1 validation error for PortDecl`; the next line is `  Value error, Invalid control character in port_id 'lamp\x00free'.` followed by the validator's bracketed detail.

The 12 failing regression tests now are `test_raw_json_must_not_certify[F37]`, `test_raw_json_must_not_certify[F39]`, `test_clamp_warning[F04-True]`, `test_clamp_warning[F05-False]`, `test_irrational_witness_is_exact_or_marked` (F07), `test_complete_routes_are_not_idle[F08-names0]`, `test_complete_routes_are_not_idle[F09-names1]`, `test_tautology_has_no_backup_credit` (F10), and `test_diagnostic_preserves_primary_report` for F32, F33, F35 and F36. Of these, the F33 test fails because the account document is certified with identifiability status obs_infeasible while the test expects identifiability status identified; the F36 case ends with `KeyError: 'org_canon'` and the F32 and F35 cases end with the CFSIRError messages `Raw sol_formula('id', 'b0') called on subnetwork containing UnstatedRel: ['unstated_rel:switch_lamp_target:Relay@id,b0:pending formalisation']; check unstated_triples_for() first.` and `Target feature port 'bad_port' not found in organization 'switch_lamp_target'.`, as in the record. The test `test_diagnostic_preserves_primary_report[F34-certified]` gives the result the package's regression test expects (certified, identifiability identified).

## What was not run

- `run.py --upstream` (the original upstream suite) was not run, as instructed, and the repository's own test suite was not run.
- Run as the runner runs it, `audit/api.py` stopped on A01, so the API probes and cross-checks were run one at a time with a separate wrapper (described in the section on the API probes). All 34 entries ran to a result or to a recorded error. The probe code itself was not edited, and nothing could not be run.
- The runner's last step, the comparison of `structures.json` with the record, was skipped by the runner; the comparison was done separately and is reported above.
- Nothing timed out.
- Python is 3.12.3, while the package records 3.12.14 and 3.12.16. The 21 packages pinned in the package were not re-compared in this run.
