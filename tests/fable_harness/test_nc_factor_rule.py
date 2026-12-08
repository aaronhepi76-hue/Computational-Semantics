"""Rule NC-F (spec 03 section 4.3): the Z3 evaluator against the fixed model families."""

from __future__ import annotations

import json

import pytest

import fable_harness.kernel.f2_a_nc_nv as f2_mod
from fable_harness.ir import NonCircularityDefect
from fable_harness.kernel import KernelResourceCaps, eval_noncircular

from tests.fable_harness.nc_factor_models import NcCase, all_fixed_cases, compiled, two_genuine_case


def kernel_verdict(case: NcCase) -> tuple[str, str | None, list[str], list[str]]:
    """(status, failed_clause, factor_comps, clamping_comps) of eval_noncircular on the compiled case."""
    co_d, co_e = compiled(case)
    v = eval_noncircular(co_d, co_e, case.question, case.cand)
    clause = json.loads(v.details_json).get("failed_clause")
    cex = v.counterexample
    if isinstance(cex, NonCircularityDefect):
        return v.status, clause, list(cex.factor_comps), list(cex.clamping_comps)
    return v.status, clause, [], []


def force_z3(monkeypatch: pytest.MonkeyPatch) -> None:
    """Make the finite evaluator decline, so eval_noncircular takes its Z3 path."""
    monkeypatch.setattr(f2_mod, "try_finite_eval_noncircular_answers", lambda *args, **kwargs: None)


@pytest.mark.parametrize("case", all_fixed_cases(), ids=lambda c: c.name)
def test_z3_evaluator_matches_expected(case: NcCase, monkeypatch: pytest.MonkeyPatch) -> None:
    force_z3(monkeypatch)
    status, clause, factor, clamps = kernel_verdict(case)
    assert (status, clause) == case.expected
    assert (factor, clamps) == case.expected_factor


@pytest.mark.parametrize("path", ["z3", "default"])
def test_two_factor_check_times_out_cleanly(path: str, monkeypatch: pytest.MonkeyPatch) -> None:
    if path == "z3":
        force_z3(monkeypatch)
    case = two_genuine_case(edits="sep", query="label", pi_form="vmap_aux")
    co_d, co_e = compiled(case)
    stages: list[str] = []
    for step in (0.01, 0.05, 0.25, 1.0):          # seconds added per clock read; the loop budget is 0.5 s
        clock = {"t": 0.0}
        def _stepping() -> float:
            clock["t"] += step
            return clock["t"]
        with monkeypatch.context() as mp:
            mp.setattr(f2_mod.time, "perf_counter", _stepping)
            v = eval_noncircular(co_d, co_e, case.question, case.cand,
                                 caps=KernelResourceCaps(per_call_timeout_ms=200, per_loop_timeout_ms=500))
        assert v.status in ("certified", "timeout")          # the account is genuine: never "refuted"
        if v.status == "timeout":
            assert v.counterexample.kind == "timeout_diagnostic"
            stages.append(v.counterexample.stage)
    assert stages[-1] == "find_queried_e_ports"              # step 1.0: budget gone before the factor loop
    assert any(s.startswith("nc_") for s in stages)          # a smaller step: budget gone inside the factor loop
