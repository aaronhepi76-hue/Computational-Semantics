---
title: "Audit 06 reproduction scripts: running the kernel on the non-circularity questions (K1, K2)"
created: 2026-12-10
status: working
method: "LLM-assisted. Scripts written from the hand-off for the book check, run once with outputs recorded, then run a second time to compare. Not reviewed by the repository owner."
---

# Reproduction scripts for Audit 06

These scripts run the verification kernel (`fable_harness.ir`, `fable_harness.kernel`) on small
organizations and print what it returns. They record observations. They do not interpret them.
They change nothing under `src/` or `tests/`, use no network, and import the notation probe's
`encode_readings` module read-only (its builders and `run_kernel`).

## How to run

From the repository root:

```
python3 semantics/audit/06_repro/e1_reproduce.py
python3 semantics/audit/06_repro/e2_contrast.py
python3 semantics/audit/06_repro/e3_probe_stated.py
python3 semantics/audit/06_repro/e4_missing_input.py
python3 semantics/audit/06_repro/e5_query_sweep.py
```

Each script puts `src` on the import path (as pytest does through `pythonpath = ["src"]`). If the
interpreter that starts it has no `z3`, it re-executes itself with `.venv/bin/python`, which has
the harness dependencies. Each script prints its results and writes every recorded value to
`out/<script name>.json`. A full run of all five takes about one minute.

## Files

| File | What it does |
|---|---|
| `_common.py` | Shared helpers: import setup, the "standard set" of recordings (`check_account`, `eval_noncircular` in both modes, the answer profile on D, per-pair facts), NC-2b branch classification by reason string, JSON output. |
| `_case2.py` | Builder for the constructed five-port case of Experiment 2, reused by Experiment 4. |
| `e1_reproduce.py` | Experiment 1: rebuild the six probe encodings, run the probe's `run_kernel`, compare the status strings with `data/encodings.jsonl`, record the standard set and the NC-2b branch. |
| `e2_contrast.py` | Experiment 2: conditions 2a to 2e on the constructed case, with the single allowed fallback (moving `k_cu` into Gamma) when 2a is not certified. |
| `e3_probe_stated.py` | Experiment 3: variants 3A-1, 3A-2 (Q3 glm encoding) and 3B-1, 3B-2 (Q2 deepseek encoding) in which unstated parts get stated behaviour; the question, contract, Gamma and background stay as in the probe. |
| `e4_missing_input.py` | Experiment 4: runs 4a to 4f, in which the scope declaration or the background is missing, on the Experiment 2 case in its fallback form. |
| `e5_query_sweep.py` | Experiment 5: for each of the six encodings, one single-port production question per port that no port-setting edit sets. |

## Answer profile

The kernel's own finite evaluator (`finite_eval.finite_proj_set`) returns no answer for symbolic
relations, so the answer profile on D is computed by an independent brute-force enumeration over
the finite port domains (`brute_force_solutions` in `_common.py`, with its own evaluator for the
expression DAG). `finite_proj_set` is recorded next to it as a cross-check wherever it answers; the
two agree wherever both answer.
