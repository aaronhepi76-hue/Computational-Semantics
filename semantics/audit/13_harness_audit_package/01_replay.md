---
title: "Harness audit package (imported 2026-12-14): replay of its cases"
created: 2026-12-14
status: draft
method: "LLM-assisted. One coding agent replayed the package's recorded cases with the repository's interpreter against the unmodified harness and compared the outputs with the package's records. The package's own upstream test suite (--upstream) was deliberately not run, and the repository's own test suite was not run."
package: "semantics/imports/2026-12-14_fable_harness_audit_84e1880/"
layer: semantics (verification of an imported package; see ADR-0005)
---

# Replay of the harness audit package's cases

## Summary

The package's recorded results reproduce almost completely against the repository's unmodified harness. All 65 command-line cases (39 failure scenarios, 21 controls, 5 limits) gave the same status and the same key verdict fields as the recorded outputs, and the full recorded verdict documents agreed for all 60 cases that produce a JSON document; the other 5 are the traceback cases, which agreed on the error class. The regression suite gave 46 failed and 13 passed, with the same set of failing tests as the recorded log. The API probes, the structure comparisons, the clamp table and the default-configuration Boolean and projection comparisons are byte-identical or value-identical to the records. One thing differed in the first full replay: a single projection check in the 99 ms fallback configuration timed out (149 ms elapsed against a 99 ms cap), so `python run.py` ended with exit code 1 and the message "Changed results or execution errors". Two immediate reruns of that configuration alone reproduced the record exactly (zero disagreements), so this was a timing sensitivity of a deliberately tight cap on a loaded machine, not a change in the harness. The package's `src/fable_harness` and `tests` are identical to the repository's. The replay therefore speaks for the repository's code, with that one timing caveat.

## Environment

- Interpreter: the repository's virtual environment, CPython 3.12.3. The package says it was exercised on CPython 3.12.14 and 3.12.16, so the patch version differs (3.12.3 here). The runner only requires 3.12 or newer.
- All 21 pinned packages in the package's `results/tested-packages.txt` are present in the repository's interpreter with exactly the pinned versions (annotated-types 0.8.0, attrs 26.1.0, cffi 2.1.1, clingo 5.8.3, hypothesis 6.170.29, iniconfig 2.3.1, jsonschema 4.26.0, jsonschema-specifications 2025.9.1, packaging 26.4, pluggy 1.7.0, pycparser 3.12, pydantic 2.14.4, pydantic_core 2.50.5, Pygments 2.21.0, pytest 9.2.0, referencing 0.37.0, rpds-py 2026.9.1, sortedcontainers 2.4.0, typing-inspection 0.4.5, typing_extensions 4.16.0, z3-solver 5.5.0.0). No differences.
- Before running, the runner and the audit code (`run.py`, `audit/cli.py`, `api.py`, `structures.py`, `truth_tables.py`, `projections.py`, `test_regressions.py`, and the checker script) were read. They write only under the package's `replay/` folder, use only the standard library and the harness, and make no network calls and no installs.
- The runner sets `PYTHONHASHSEED=0` and a timing scale `FABLE_SLA_SCALE=2.0`. The machine has 4 processors.
- Source identity: `diff -rq` (ignoring `__pycache__` and egg-info) between the package's `source/src/fable_harness` and the repository's `src/fable_harness` reported no differences. The same holds for the package's `source/tests` against the repository's `tests`.

## Commands run

| Command | Result |
|---|---|
| `run.py --check-files` | Exit 0. 1,220 archived files checked, 0 missing or changed. |
| `run.py --case C20 F38` | Exit 0. Both confirmed (control and finding). About 5 seconds. |
| `run.py --case F01 C09 F39 C21 F08` | Exit 0. All five confirmed (3 findings, 2 controls). |
| `run.py` (full replay; about 4 minutes, so `--quick` was not needed) | Exit 1. All 65 CLI cases confirmed, API, structures, default Boolean, fallback Boolean and default projections reproduced; the 99 ms fallback projection run recorded one timeout (see differences). |
| `run.py --regressions` | Exit 1 as expected: 46 failed, 13 passed (24 seconds). |
| `projections.py --fallback`, run twice more on its own (not part of the requested sequence) | Both reruns: 3,072 checks, 0 disagreements, identical to the record. |
| `run.py --upstream` | Not run, as instructed. |

## CLI cases: recorded against replayed

Counts: same 65, different 0, could not run 0. "Status" is the account status in the document (or the error class for the traceback cases). "Same?" means that the status and the whole signature (status, clamp warning, component marks, route arity, identifiability, dual status, counterexample kind) and the exit code matched the record. For the 60 cases with a JSON document, the full document fields for status, component marks, identifiability, dual result, counterexample and warnings also matched; timings and paths were ignored.

| Case | Kind | Recorded status | Replayed status | Same? |
|---|---|---|---|---|
| C01 | control | certified | certified | yes |
| C02 | control | certified | certified | yes |
| C03 | control | not_settled | not_settled | yes |
| C04 | control | not_settled | not_settled | yes |
| C05 | control | refuted | refuted | yes |
| C06 | control | refuted | refuted | yes |
| C07 | control | refuted | refuted | yes |
| C08 | control | unsettled | unsettled | yes |
| C09 | control | refuted | refuted | yes |
| C10 | control | certified | certified | yes |
| F01 | finding | certified | certified | yes |
| F02 | finding | certified | certified | yes |
| F03 | finding | certified | certified | yes |
| F04 | finding | certified | certified | yes |
| F05 | finding | certified | certified | yes |
| L01 | limit | certified | certified | yes |
| C11 | control | refuted | refuted | yes |
| F06 | finding | certified | certified | yes |
| F07 | finding | certified | certified | yes |
| C12 | control | certified | certified | yes |
| F08 | finding | certified | certified | yes |
| F09 | finding | certified | certified | yes |
| F10 | finding | certified | certified | yes |
| C13 | control | certified | certified | yes |
| F11 | finding | certified | certified | yes |
| F12 | finding | certified | certified | yes |
| L02 | limit | certified | certified | yes |
| L03 | limit | certified | certified | yes |
| C14 | control | certified | certified | yes |
| F13 | finding | certified | certified | yes |
| C15 | control | refuted | refuted | yes |
| F14 | finding | certified | certified | yes |
| F15 | finding | certified | certified | yes |
| F16 | finding | certified | certified | yes |
| F17 | finding | certified | certified | yes |
| F18 | finding | certified | certified | yes |
| C16 | control | certified | certified | yes |
| C17 | control | refuted | refuted | yes |
| F19 | finding | certified | certified | yes |
| F20 | finding | certified | certified | yes |
| F21 | finding | certified | certified | yes |
| L04 | limit | certified | certified | yes |
| F22 | finding | certified | certified | yes |
| F23 | finding | certified | certified | yes |
| L05 | limit | certified | certified | yes |
| F24 | finding | certified | certified | yes |
| F25 | finding | certified | certified | yes |
| F26 | finding | certified | certified | yes |
| F27 | finding | certified | certified | yes |
| F28 | finding | certified | certified | yes |
| F29 | finding | certified | certified | yes |
| F30 | finding | certified | certified | yes |
| F31 | finding | refuted | refuted | yes |
| F32 | finding | CFSIRError | CFSIRError | yes |
| F33 | finding | CFSIRError | CFSIRError | yes |
| F34 | finding | FragmentViolationError | FragmentViolationError | yes |
| F35 | finding | CFSIRError | CFSIRError | yes |
| F36 | finding | KeyError | KeyError | yes |
| F37 | finding | certified | certified | yes |
| C18 | control | refuted | refuted | yes |
| C19 | control | certified | certified | yes |
| C20 | control | refuted | refuted | yes |
| F38 | finding | certified | certified | yes |
| C21 | control | refuted | refuted | yes |
| F39 | finding | certified | certified | yes |

## Other recorded numbers against replayed numbers

| Item | Recorded | Replayed | Same? |
|---|---|---|---|
| Regression suite | 46 failed, 13 passed (the package README says the same) | 46 failed, 13 passed; the set of failing test names is identical to `results/regressions.log` | yes |
| API probes (`api.json`) | 34 records: 6 findings, 4 limits, 24 cross-checks | the same counts; file value-identical | yes |
| Structures (`structures.json`; subsets C12 32, F08 64, F09 32, F10 256, so 384 subsets) | independent enumeration agrees with the kernel; clamp variants | value-identical; the four subset tables and `clamps.csv` and the clamp inputs are byte-identical | yes |
| Preset-answer variants | 48 runs; 32 of 40 independent presets certified, 16 without a warning, all 8 genuine connections certified | the same (32 certified presets without a wire, 16 without wire or warning; 8 genuine bridges certified) | yes |
| Boolean relations, default configuration | 5,807 checks, 0 disagreements | 5,807 checks, 0 disagreements; value-identical | yes |
| Boolean relations, fallback (99 ms) configuration | 5,807 checks, 0 disagreements | 5,807 checks, 0 disagreements; value-identical | yes |
| Projections, default configuration | 3,072 checks, 0 disagreements | 3,072 checks, 0 disagreements; value-identical | yes |
| Projections, fallback (99 ms) configuration | 3,072 checks, 0 disagreements | first full replay: 3,072 checks, 1 disagreement (one F1 check timed out); two further reruns: 0 disagreements | no in one run of three |
| README table "8,879 comparisons per configuration, zero disagreements in each of two configurations" (5,807 plus 3,072) | 8,879 per configuration | 8,879 per configuration; zero disagreements in the default configuration; one timing disagreement in one fallback run | partly |
| Full-run summary line | "Recorded behavior reproduced" | printed only after the first run's projection step is clean; the first run printed "Changed results or execution errors" for `projections.py --fallback` | no (first run) |

## What differed or could not run

1. The first full replay ended with exit code 1 because one check in the 99 ms projection fallback configuration (mask 0, d 3, e 1, check F1; expected certified) came back as a timeout, with 149 ms elapsed against a 99 ms per-call cap. This is the only mismatch with any record. The cap is the deliberately tight setting the package uses to disable the finite shortcut, so the outcome depends on the machine load at that moment. Two reruns of the same configuration alone reproduced the record with zero disagreements. Because of the first run, the files `project-fallback.json`, `project-fallback-differences.json` and `project-fallback.csv` in the working copy's `replay/` folder differ from the records (one line); the structural comparison step of the runner was skipped in that run, because the runner only does it when no step failed, but the replayed `structures.json` was compared by hand and is identical.
2. Python patch version differs (3.12.3 here, 3.12.14 and 3.12.16 in the package). No package versions differ. No result depended visibly on it.
3. Nothing could not be run, apart from the upstream suite, which was excluded by instruction.

## What was not checked

- The package's `--upstream` run (the original 485 tests, recorded as 483 passed and 2 failed) and the repository's own test suite were not run.
- The replay shows that the recorded outputs reproduce. It does not check that the package's interpretations of those outputs (that each failure scenario is a flaw in the harness, or that a control is a fair control) are correct, and it does not audit the package's claims in `README.md` beyond the numbers listed above.
- The package's `index.html`, `CASES.md` and the provenance file were not examined beyond the file-integrity check. The `hard-to-vary/` checker was used only as the CLI case runner, and its logic was not audited line by line. `source/` outside `src/fable_harness` and `tests` (specs, documents) was not compared with the repository.
- Timing-sensitive behaviour (the 99 ms cap and the timing scale of 2.0) was observed on one machine and run only once for each full replay step.
- No git command that changes anything was run and no file under `src/` or `tests/` was changed. The replay wrote only inside the working copy of the package.
