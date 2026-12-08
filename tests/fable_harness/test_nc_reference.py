"""The brute-force reference for rule NC-F reproduces the hand-derived verdicts of the fixed model families."""

from __future__ import annotations

from pathlib import Path

import pytest

from tests.fable_harness.nc_factor_models import NcCase, all_fixed_cases, background_cases
from tests.fable_harness.nc_reference import reference_noncircular
import tests.fable_harness.nc_reference as nc_reference


@pytest.mark.parametrize("case", all_fixed_cases(), ids=lambda c: c.name)
def test_reference_matches_hand_derived_verdicts(case: NcCase) -> None:
    status, clause, factor, clamps = reference_noncircular(case)
    assert (status, clause) == case.expected
    assert (factor, clamps) == case.expected_factor


@pytest.mark.parametrize("case", background_cases(), ids=lambda c: c.name)
def test_reference_matches_expected_on_background_cases(case: NcCase) -> None:
    status, clause, factor, clamps = reference_noncircular(case)
    assert (status, clause) == case.expected
    assert (factor, clamps) == case.expected_factor


def test_fixed_cases_are_the_planned_27() -> None:
    cases = all_fixed_cases()
    assert len(cases) == 27 and len({c.name for c in cases}) == 27
    assert sum(c.expected[0] == "certified" for c in cases) == 8


def test_reference_does_not_use_the_kernel_evaluators() -> None:
    src = Path(nc_reference.__file__).read_text(encoding="utf-8")
    assert "finite_eval" not in src and "f2_a_nc_nv" not in src
