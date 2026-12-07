# Reproduction scripts for Audit 05

These are the scripts that the audit lanes and their independent verifiers wrote while
auditing the owner commits e47735c through 610d6a1. The findings in
[`../05_owner_additions_audit.md`](../05_owner_additions_audit.md) cite them by path
relative to this directory, for example `L5/fuzz_dag.py` or `verify_L2/tools/l204.py`.
They are LLM-assisted, committed as the auditors left them, and not maintained. They
are evidence for the findings, not part of the harness or its test suite.

## Layout

| Path | Lane | What it holds |
|---|---|---|
| top level (`fuzz_*.py`, `diff_*.py`, `gen.py`, `nc_shield*.py`, `budget_*.py`, ...) | L5 to L8 auditors | Differential fuzzers against independent oracles and minimal reproductions of kernel findings |
| `L5/`, `L5v/` | L5 auditor and verifier | CFS-IR schema and protocol checks |
| `L6v/` | L6 verifier | Z3 compiler, algebra checks and role-engine reproductions |
| `v7/` | L7 verifier | (F1), (F2), (A), NC++ and NonVacuous reproductions |
| `V4/`, top-level `l4_*.py` | L4 auditor and verifier | Spec and witness fidelity checks |
| `v8/`, `l8/tools/`, `scripts/` | L8 auditor and verifier | Test-suite mutants and timing probes |
| `verify_L2/tools/` | L2 verifier | Validator fixtures (`fx.py`), bypass reproductions and the mutant campaign (`mut.py`) |

## Running them

The scripts hard-code two kinds of absolute path from the audit session. Edit them
before running:

- `/home/user/Computational-Semantics` is the repository checkout; scripts that import
  `fable_harness` expect `PYTHONPATH=src` from the repository root.
- `/tmp/claude-0/s/926410731695/scratchpad/...` is the auditors' scratch directory. The
  audit maps its `audit/` subdirectory to this directory. Other paths below it name
  scratch data that is not committed:
  - `V9/head`, `L9/repo`, `L9/final`, `verify_L2/v_head`, `V3/val`, `L3/valtest`: clean
    exports of a commit. Regenerate one with
    `mkdir -p V9/head && git archive 610d6a1 | tar -x -C V9/head` (use HEAD or the commit
    the finding names). `L9/final` also adds the simulated synthesis files described in
    finding L9-01.
  - `L3/gdoc`, `V3/gdoc`: copies of `semantics/research/clean_gdoc_export.py` with test
    inputs written inline in the finding.
  - `hvenv/bin/python`: a virtual environment with the pinned harness dependencies
    (`pip install -c constraints-harness.txt -e .`), shown in the audit as
    `<pinned-venv>`.

Timing results (for example `bvchain.py`, `timeouts.py`, `l8/tools/*_timing.py`) depend
on the machine. The audit reports the values measured in the audit container.
