#!/usr/bin/env python3
# LLM-assisted. Batch 3 of the CFS revision, code runs (02_code_runs.md), run K3.1.
# Builds the IR's TrajectoryBoundT2 with Lipschitz constant 0, step defect 1, initial
# error 0 and one step, and calls compute_bound. Also runs the nearby cases that show
# where the convention enters (steps 0, 1, 2, 3 at constant 0; an initial error of 1),
# and the one-constant record's fields. compute_bound takes no mode argument and no
# kernel function reads TrajectoryBoundT2 (grep below), so both modes receive the same
# object. Run from the repository root with:
#   .venv/bin/python semantics/spec/05_revision/batch_3/scripts/code_runs/run_K3_1_t2_zero_lipschitz.py
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from fable_harness.ir import TrajectoryBoundT2  # noqa: E402


def t2(lam, eps, e0, n, idx=None):
    return TrajectoryBoundT2(
        metric_name="d", lipschitz_lambda=lam, step_defect_eps=eps,
        initial_error_e0=e0, steps_n=n, reactive_step_index=idx,
    )


def main():
    case = t2(0.0, 1.0, 0.0, 1)
    print("K3.1 case:", case.model_dump())
    print("K3.1 compute_bound() =", repr(case.compute_bound()))
    print("fields of the record:", list(TrajectoryBoundT2.model_fields))
    print("nearby cases (lambda=0, eps=1):")
    for e0 in (0.0, 1.0):
        for n in (0, 1, 2, 3):
            print("  e0=%s n=%d -> %r" % (e0, n, t2(0.0, 1.0, e0, n).compute_bound()))
    print("same case with reactive_step_index=1 ->", repr(t2(0.0, 1.0, 0.0, 1, 1).compute_bound()))
    # Does any kernel module use the record? (no mode reads it)
    out = subprocess.run(["grep", "-rln", "TrajectoryBoundT2", "--include=*.py", str(ROOT / "src")],
                         capture_output=True, text=True).stdout
    print("src files that mention TrajectoryBoundT2:")
    for line in out.split():
        print("  ", pathlib.Path(line).relative_to(ROOT))
    return 0 if case.compute_bound() == 1.0 else 1


if __name__ == "__main__":
    sys.exit(main())
