---
title: "Audit 07 reproduction scripts: fidelity on parts (F1) and the clamp rule (NC++)"
created: 2026-12-10
status: working
method: "LLM-assisted. Scripts written from the follow-up hand-off, run, outputs recorded, and re-run to compare. They record observations and do not interpret them. Not reviewed by the repository owner."
---

# Reproduction scripts for Audit 07

These scripts run the verification kernel on small organizations and compare it with independent
enumerations written in `_h.py` and `_nc.py`. The enumerations do not call the kernel functions
under test. The scripts use no network and change nothing under `src/` or `tests/`. They import
helpers from `semantics/audit/06_repro/` and the notation probe read-only.

## How to run

From the repository root (each script re-executes itself under `.venv/bin/python` if `z3` is missing):

```
python3 semantics/audit/07_repro/x1_f1_case_by_case.py
python3 semantics/audit/07_repro/x2_f1_smallest_case.py
python3 semantics/audit/07_repro/x3_clamp_case_by_case.py
python3 semantics/audit/07_repro/x4_whole_codomain.py
python3 semantics/audit/07_repro/x5_narrower_clamp_readings.py
python3 semantics/audit/07_repro/x6_p5_existence.py
```

Each prints its results and writes full JSON to `out/<script name>.json`.

## Files

- `_h.py`: shared helpers: case builders for the probe encodings, the audit 06 experiment 2 cases and the 3A/3B variants; an own evaluator (solutions, projections, readings of E|U); kernel wrappers that set the mode on the candidate and question and also pass it explicitly; a tabulating twin builder.
- `_nc.py`: independent enumeration of the strengthened non-circularity rule (factors, clamps under four definitions, pair loop, branches of NC-2b) and the predicted verdict in both modes.
- `x1_f1_case_by_case.py`: (F1) case by case for P2, P3, P6, E2-main 2a and 2d, 3A-1, 3A-2, 3B-1, 3B-2; readings L1, L2, R1, R2-direct, R2-chain, R2-all; re-runs with background moved; step 5 on P1, P4, P5.
- `x2_f1_smallest_case.py`: reduces P2 and P6 to the smallest case on which (F1) still fails, then applies changes (i) to (vi).
- `x3_clamp_case_by_case.py`: the clamp rule on E2 2d and 3B-1, with the kernel's closure queries logged (by wrapping the finite evaluator with a pass-through logger) and compared with the enumeration; includes an 8-port reduction of 3B-1 so the finite path can be used.
- `x4_whole_codomain.py`: variants V1 to V5 whose clamp answers are or are not the whole codomain.
- `x5_narrower_clamp_readings.py`: four clamp definitions (D-cur, D-nobg, D-own, D-proper) over the listed pathologies, controls and the probe cases, with features f1 to f4.
- `x6_p5_existence.py`: existence test on P5 (runs 6a to 6d).

## Supplementary scripts from the judging pass

These two were written by the judging pass of Audit 07, not by the executor, and copied here
unchanged afterwards so that the evidence the audit cites stays with the repository. They print
their results and write no JSON; the recorded printed output is in `out/j1_whole_codomain_restater.txt`
and `out/j2_touch_reading.txt`. They were not checked by a second agent.

```
python3 semantics/audit/07_repro/j1_whole_codomain_restater.py
python3 semantics/audit/07_repro/j2_touch_reading.py
```

- `j1_whole_codomain_restater.py`: a whole-codomain analogue of the padded "p because p" case, run
  through the kernel in both modes and through the clamp definitions of `_nc.py`.
- `j2_touch_reading.py`: a further diagnostic clamp definition (a part counts as a clamp only if it
  touches a queried port), run over the cases of `x5` and `j1`. A diagnostic, not a proposal.
