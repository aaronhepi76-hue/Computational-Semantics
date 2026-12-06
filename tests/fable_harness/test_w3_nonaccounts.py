"""M2 Exit Gate (W3-01a..W3-04b): Part V classic non-accounts, NC++, and NonVacuous discriminators."""

from __future__ import annotations

import json
import time

import z3

from fable_harness.ir import (
    NonCircularityDefect,
    NonVacuityDefect,
)
from fable_harness.kernel import (
    check_account,
    eval_noncircular,
    eval_nonvacuous,
    validate_static_and_algebra,
)
from tests.fable_harness.m2_witness_builders import (
    build_w3_01a_obs_table,
    build_w3_01b_resp_table,
    build_w3_02a_rev_on_prod,
    build_w3_02b_rev_on_id,
    build_w3_03a_p_because_p,
    build_w3_03a_prime_dummy_port,
    build_w3_03b_bell_beside_tide,
    build_w3_03c_boundary_copy,
    build_w3_04a_silent_narrowing,
    build_w3_04b_relabelling_and_ledger,
)


def test_w3_01a_observed_answers_table() -> None:
    """W3-01a: Static observed table fails (F1), (F2), (A), Account; strict NC=True vs NC++=False."""
    d, e_obs, q, cand = build_w3_01a_obs_table()
    co_d = validate_static_and_algebra(d)
    co_e = validate_static_and_algebra(e_obs)

    t0 = time.perf_counter()
    v_ncpp = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strengthened_v1")
    v_strict = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(v_ncpp.details_json)
    det_s = json.loads(v_strict.details_json)
    assert det["F1"] is False
    assert det["F2"] is False
    assert det["A"] is False
    assert det["NonCircular"] is False
    assert det["nc_failed_clause"] == "NC-2b"
    assert det["NonVacuous"] is True
    assert det["Account"] is False
    assert det_s["noncircular"] is True
    assert "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK" in det_s["warnings"]
    assert elapsed_ms <= 100.0, f"W3-01a took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w3_01b_intervention_complete_response_table() -> None:
    """W3-01b: Intervention-complete response table passes every conjunct under strict and NC++."""
    d, e_resp, q, cand = build_w3_01b_resp_table()
    co_d = validate_static_and_algebra(d)
    co_e = validate_static_and_algebra(e_resp)

    t0 = time.perf_counter()
    v_ncpp = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strengthened_v1")
    v_strict = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(v_ncpp.details_json)
    assert v_ncpp.status == "certified"
    assert det["F1"] is True
    assert det["F2"] is True
    assert det["A"] is True
    assert det["NonCircular"] is True
    assert det["NonVacuous"] is True
    assert det["Account"] is True
    assert v_strict.status == "certified"
    assert elapsed_ms <= 100.0, f"W3-01b took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w3_02a_reversed_shadow_on_production_contract() -> None:
    """W3-02a: Reversed h = s/c fails (F1), (F2), (A), NC (strict & NC++), and Account on C_prod."""
    d_p, e_rev, q_prod, cand = build_w3_02a_rev_on_prod()
    co_d = validate_static_and_algebra(d_p)
    co_e = validate_static_and_algebra(e_rev)

    ctx_nra = z3.Context()

    t0 = time.perf_counter()
    # Continuous QF_NRA unsat witness for c=2, s=6, h=4, h*c=s.
    s_nra = z3.Solver(ctx=ctx_nra)
    h, c, s = z3.Reals("h c s", ctx=ctx_nra)
    s_nra.add(h > 0, c > 0, s > 0, c == 2, s == 6, h == 4, h * c == s)
    assert s_nra.check() == z3.unsat

    v_ncpp = check_account(co_d, co_e, q_prod, cand, cfs_semantics_mode="strengthened_v1")
    v_strict = eval_noncircular(co_d, co_e, q_prod, cand, cfs_semantics_mode="strict_baseline")
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(v_ncpp.details_json)
    assert det["F1"] is False
    assert det["F2"] is False
    assert det["A"] is False
    assert det["NonCircular"] is False
    assert det["NonVacuous"] is True
    assert det["Account"] is False
    assert v_strict.status == "refuted"
    assert elapsed_ms <= 100.0, f"W3-02a took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w3_02b_reversed_shadow_on_identification_contract() -> None:
    """W3-02b: Reversed h = s/c is a valid Account on C_id and Z3 solves h = 5 in QF_NRA."""
    d_id, e_rev, q_id, cand = build_w3_02b_rev_on_id()
    co_d = validate_static_and_algebra(d_id)
    co_e = validate_static_and_algebra(e_rev)

    ctx_nra = z3.Context()

    t0 = time.perf_counter()
    s_nra = z3.Solver(ctx=ctx_nra)
    hi, ci, si = z3.Reals("hi ci si", ctx=ctx_nra)
    s_nra.add(hi > 0, ci > 0, si > 0, ci == 2, si == 10, hi == si / ci)
    assert s_nra.check() == z3.sat
    assert s_nra.model()[hi] == 5

    v_ncpp = check_account(co_d, co_e, q_id, cand, cfs_semantics_mode="strengthened_v1")
    v_strict = eval_noncircular(co_d, co_e, q_id, cand, cfs_semantics_mode="strict_baseline")
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(v_ncpp.details_json)
    assert v_ncpp.status == "certified"
    assert det["F1"] is True
    assert det["F2"] is True
    assert det["A"] is True
    assert det["NonCircular"] is True
    assert det["NonVacuous"] is True
    assert det["Account"] is True
    assert v_strict.status == "certified"
    assert elapsed_ms <= 100.0, f"W3-02b took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w3_03a_p_because_p_with_law_deletion() -> None:
    """W3-03a: NC++ rejects p because p and p_because_p_with_law_deletion via NC-2b' clamp filter."""
    (d1, e1, q1, cand1), (d2, e2, q2, cand2) = build_w3_03a_p_because_p()
    co_d1, co_e1 = validate_static_and_algebra(d1), validate_static_and_algebra(e1)
    co_d2, co_e2 = validate_static_and_algebra(d2), validate_static_and_algebra(e2)

    t0 = time.perf_counter()
    for co_d, co_e, q, cand in ((co_d1, co_e1, q1, cand1), (co_d2, co_e2, q2, cand2)):
        v_ncpp = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strengthened_v1")
        v_strict = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")

        det = json.loads(v_ncpp.details_json)
        det_s = json.loads(v_strict.details_json)
        assert det["F1"] is True
        assert det["F2"] is True
        assert det["A"] is True
        assert det["NonCircular"] is False
        assert det["NonVacuous"] is True
        assert det["Account"] is False
        assert isinstance(v_ncpp.counterexample, NonCircularityDefect)
        assert v_ncpp.counterexample.failed_clause == "NC-2b"
        assert "k_law" in v_ncpp.counterexample.clamping_comps

        # Literal BlockRemovalOnly false-passes and emits diagnostic warning.
        assert v_strict.status == "certified"
        assert "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK" in det_s["warnings"]

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms <= 100.0, f"W3-03a took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w3_03a_prime_dummy_port_lump_blocked_by_nc_pp() -> None:
    """W3-03a': Cand_dummy_port_lump & dummy_port_padded_p_because_p blocked by NC-2b'."""
    (d1, e1, q1, cand1), (d2, e2, q2, cand2) = build_w3_03a_prime_dummy_port()
    co_d1, co_e1 = validate_static_and_algebra(d1), validate_static_and_algebra(e1)
    co_d2, co_e2 = validate_static_and_algebra(d2), validate_static_and_algebra(e2)

    t0 = time.perf_counter()
    for co_d, co_e, q, cand in ((co_d1, co_e1, q1, cand1), (co_d2, co_e2, q2, cand2)):
        v_ncpp = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strengthened_v1")
        v_strict = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
        det = json.loads(v_ncpp.details_json)
        det_s = json.loads(v_strict.details_json)

        assert det["F1"] is True
        assert det["F2"] is True
        assert det["A"] is True
        assert det["NonCircular"] is False
        assert det["NonVacuous"] is True
        assert det["Account"] is False
        assert isinstance(v_ncpp.counterexample, NonCircularityDefect)
        assert v_ncpp.counterexample.failed_clause == "NC-2b"
        assert v_strict.status == "certified"
        assert "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK" in det_s["warnings"]

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms <= 100.0, f"W3-03a' took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w3_03b_bell_beside_tide_single_and_joint() -> None:
    """W3-03b: NC-1 + NC-2b' isolates k_tide even under joint query (q, bell) without del_tide."""
    (d1, e1, q1, cand1), (d2, e2, q2, cand2) = build_w3_03b_bell_beside_tide()
    co_d1, co_e1 = validate_static_and_algebra(d1), validate_static_and_algebra(e1)
    co_d2, co_e2 = validate_static_and_algebra(d2), validate_static_and_algebra(e2)

    t0 = time.perf_counter()
    for co_d, co_e, q, cand in ((co_d1, co_e1, q1, cand1), (co_d2, co_e2, q2, cand2)):
        v_ncpp = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strengthened_v1")
        v_strict = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
        det = json.loads(v_ncpp.details_json)
        det_s = json.loads(v_strict.details_json)

        assert det["F1"] is True
        assert det["F2"] is True
        assert det["A"] is True
        assert det["NonCircular"] is False
        assert det["NonVacuous"] is True
        assert det["Account"] is False
        assert isinstance(v_ncpp.counterexample, NonCircularityDefect)
        assert v_ncpp.counterexample.failed_clause == "NC-2b"
        assert v_ncpp.counterexample.factor_comps == ["k_tide"]
        assert v_strict.status == "certified"
        assert "BASELINE_NONCIRCULAR_EXPOSES_CLAMP_OR_DISCONNECTED_BLOCK" in det_s["warnings"]

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms <= 100.0, f"W3-03b took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w3_03c_boundary_copy_tautology() -> None:
    """W3-03c: Queried port inside boundary_ans_ports_e is blocked by NC-2a in both modes."""
    d, e_resp, q, cand_bnd = build_w3_03c_boundary_copy()
    co_d = validate_static_and_algebra(d)
    co_e = validate_static_and_algebra(e_resp)

    t0 = time.perf_counter()
    v_ncpp = eval_noncircular(co_d, co_e, q, cand_bnd, cfs_semantics_mode="strengthened_v1")
    v_strict = eval_noncircular(co_d, co_e, q, cand_bnd, cfs_semantics_mode="strict_baseline")
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    for v in (v_ncpp, v_strict):
        assert v.status == "refuted"
        assert isinstance(v.counterexample, NonCircularityDefect)
        assert v.counterexample.failed_clause == "NC-2a"
    assert elapsed_ms <= 50.0, f"W3-03c took {elapsed_ms:.2f} ms > 50.0 ms"


def test_w3_04a_silently_narrowed_contract() -> None:
    """W3-04a: Missing ScopeExclusions fails NonVacuous + NC while passing (F1), (F2), (A)."""
    d, e_resp, q_silent, cand = build_w3_04a_silent_narrowing()
    co_d = validate_static_and_algebra(d)
    co_e = validate_static_and_algebra(e_resp)

    t0 = time.perf_counter()
    v_acc = check_account(co_d, co_e, q_silent, cand)
    v_nv = eval_nonvacuous(co_d, co_e, q_silent, cand)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(v_acc.details_json)
    assert det["F1"] is True
    assert det["F2"] is True
    assert det["A"] is True
    assert det["NonCircular"] is False
    assert det["NonVacuous"] is False
    assert det["Account"] is False
    assert isinstance(v_nv.counterexample, NonVacuityDefect)
    assert v_nv.counterexample.defect_kind == "silent_exclusions"
    assert set(v_nv.counterexample.missing_edits) == {"set_x1", "break_law"}
    assert elapsed_ms <= 50.0, f"W3-04a took {elapsed_ms:.2f} ms > 50.0 ms"


def test_w3_04b_relabelling_only_and_post_failure_narrowing() -> None:
    """W3-04b: Relabelling-only fails NonVacuous, and ledger catches post-failure narrowing."""
    d_rel, e_resp, q_relab, cand_relab, ledger, e1_bad = build_w3_04b_relabelling_and_ledger()
    co_d_rel = validate_static_and_algebra(d_rel)
    co_e = validate_static_and_algebra(e_resp)
    d_bin, e_bin, q_full, cand_full = build_w3_01b_resp_table()
    co_d_bin = validate_static_and_algebra(d_bin)

    t0 = time.perf_counter()
    v_rel = eval_nonvacuous(co_d_rel, co_e, q_relab, cand_relab)
    assert v_rel.status == "refuted"
    assert isinstance(v_rel.counterexample, NonVacuityDefect)
    assert v_rel.counterexample.defect_kind == "relabelling_only"

    v_pf = eval_nonvacuous(
        co_d_bin,
        co_e,
        q_full,
        cand_full,
        ledger=ledger,
        new_ledger_entry=e1_bad,
    )
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert v_pf.status == "refuted"
    assert isinstance(v_pf.counterexample, NonVacuityDefect)
    assert v_pf.counterexample.defect_kind == "post_failure_narrowing"
    assert "NEW_INDEX_CLAIM_REQUIRED_POST_FAILURE_NARROWING" in v_pf.counterexample.reason
    assert elapsed_ms <= 50.0, f"W3-04b took {elapsed_ms:.2f} ms > 50.0 ms"
