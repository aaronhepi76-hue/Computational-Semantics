"""Rule NC-F (spec 03 section 4.3): the Z3 and finite evaluators against the fixed model families and the reference."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

import fable_harness.kernel.f2_a_nc_nv as f2_mod
from fable_harness.ir import NonCircularityDefect
from fable_harness.kernel import KernelResourceCaps, eval_noncircular

from tests.fable_harness.nc_factor_models import NcCase, all_fixed_cases, background_cases, compiled, orphan_port_cases, random_bg_case, random_case, two_genuine_case
from tests.fable_harness.nc_reference import reference_noncircular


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


def spy_finite_closures(monkeypatch: pytest.MonkeyPatch) -> dict[str, int]:
    """Wrap the finite evaluator so that its two closures count their calls and their None results."""
    calls = {"declined": 0, "clamp_calls": 0, "pair_calls": 0, "none_results": 0}
    real = f2_mod.try_finite_eval_noncircular_answers

    def _counting(fn: Any, name: str) -> Any:
        def _wrapped(*args: Any, **kwargs: Any) -> Any:
            calls[name] += 1
            res = fn(*args, **kwargs)
            if res is None:
                calls["none_results"] += 1
            return res
        return _wrapped

    def _spy(*args: Any, **kwargs: Any) -> Any:
        res = real(*args, **kwargs)
        if res is None:
            calls["declined"] += 1
            return None
        is_sep, clamp_eq, pair_ans_eq = res
        return is_sep, _counting(clamp_eq, "clamp_calls"), _counting(pair_ans_eq, "pair_calls")

    monkeypatch.setattr(f2_mod, "try_finite_eval_noncircular_answers", _spy)
    return calls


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


@pytest.mark.parametrize("case", all_fixed_cases(), ids=lambda c: c.name)
def test_default_path_matches_expected_and_uses_finite_tables(case: NcCase, monkeypatch: pytest.MonkeyPatch) -> None:
    calls = spy_finite_closures(monkeypatch)      # counts closure calls and None results
    status, clause, factor, clamps = kernel_verdict(case)
    assert (status, clause) == case.expected
    assert (factor, clamps) == case.expected_factor
    assert calls["none_results"] == 0            # the finite evaluator answered everything it was asked
    assert calls["declined"] == 0                # the finite evaluator did not decline outright
    assert calls["clamp_calls"] + calls["pair_calls"] > 0   # its tables answered at least one check


@pytest.mark.parametrize("seed", range(40))
def test_reference_finite_and_z3_agree_on_random_models(seed: int, monkeypatch: pytest.MonkeyPatch) -> None:
    case = random_case(seed)
    ref = reference_noncircular(case)
    fin = kernel_verdict(case)
    with monkeypatch.context() as mp:
        force_z3(mp)
        z3v = kernel_verdict(case)
    assert fin == z3v == ref


@pytest.mark.parametrize("case", background_cases(), ids=lambda c: c.name)
def test_background_cases_agree_on_both_paths(case: NcCase, monkeypatch: pytest.MonkeyPatch) -> None:
    results = [kernel_verdict(case)]
    with monkeypatch.context() as mp:
        force_z3(mp)
        results.append(kernel_verdict(case))
    for status, clause, factor, clamps in results:
        assert (status, clause) == case.expected
        assert (factor, clamps) == case.expected_factor


@pytest.mark.parametrize("seed", range(60))
def test_reference_finite_and_z3_agree_on_random_background_models(seed: int, monkeypatch: pytest.MonkeyPatch) -> None:
    case = random_bg_case(seed)
    ref = reference_noncircular(case)
    fin = kernel_verdict(case)
    with monkeypatch.context() as mp:
        force_z3(mp)
        z3v = kernel_verdict(case)
    assert fin == z3v == ref


@pytest.mark.parametrize("case", orphan_port_cases(), ids=lambda c: c.name)
def test_orphan_port_cases_agree_on_both_paths(case: NcCase, monkeypatch: pytest.MonkeyPatch) -> None:
    default = kernel_verdict(case)
    with monkeypatch.context() as mp:
        force_z3(mp)
        z3v = kernel_verdict(case)
    ref = reference_noncircular(case)
    for status, clause, factor, clamps in (default, z3v, ref):
        assert (status, clause) == case.expected
        assert (factor, clamps) == case.expected_factor


@pytest.mark.parametrize("text", [
    "lacks answer variation outside standalone",
    "remain constant across all contract pairs in C",
    "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK",
])
def test_each_refutation_is_produced_in_one_place(text: str) -> None:
    src = Path(f2_mod.__file__).read_text(encoding="utf-8")
    assert src.count(text) == 1               # 2 before: once per copied driver
