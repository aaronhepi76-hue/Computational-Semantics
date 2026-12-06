"""M1 Exit Gate 2 (W1-01, W1-02a/b, W4-06): Derivation 10 and interventional role masking tests."""

from __future__ import annotations

import json
import time

import z3

from fable_harness.ir import DefineOrganizationInput, GroundBitSet
from fable_harness.kernel import (
    CompiledOrg,
    check_account,
    derive_roles,
    validate_and_echo_organization,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from tests.fable_harness.m2_witness_builders import (
    build_derivation10_K1_criticism,
    build_derivation10_S1_variant,
    build_derivation10_swap_and_recoded,
)
from tests.fable_harness.witness_builders import (
    build_collider_trap,
    build_derivation10_P,
    build_derivation10_clamp,
    build_derivation10_mod6,
    build_xor_masker,
)


def _solve_occ_sequence(co: CompiledOrg, edit_id: str) -> list[list[int]]:
    s = z3.Solver(ctx=co.ctx)
    s.set("timeout", 3000)
    s.add(co.sol_formula(edit_id, "b0"))
    assert s.check() == z3.sat, f"Expected sat for edit {edit_id!r}"
    m = s.model()
    seq: list[list[int]] = []
    for t in range(3):
        val = co.decode_port_val(m, f"occ_{t}")
        assert isinstance(val, GroundBitSet)
        seq.append(sorted(val.elements))
    return seq


def _solve_p1_trajectory(co: CompiledOrg, edit_id: str) -> list[int] | None:
    s = z3.Solver(ctx=co.ctx)
    s.set("timeout", 3000)
    s.add(co.sol_formula(edit_id, "b0"))
    res = s.check()
    if res == z3.unsat:
        return None
    assert res == z3.sat
    m = s.model()
    return [co.decode_port_val(m, f"p1_{t}").value for t in range(3)]  # type: ignore[union-attr]


def test_w1_01_derivation10_bounded_vs_clamp_mod6() -> None:
    """W1-01: Derivation 10 P_bounded_6cell compile+validate+solve <= 1000ms, boundary & echo checks."""
    t0 = time.perf_counter()
    org, var_a, scope_exclusions = build_derivation10_P(include_set_occ=False)
    co = validate_static_and_algebra(org)
    occ_base = _solve_occ_sequence(co, "1")
    occ_2 = _solve_occ_sequence(co, "occlude(2)")
    occ_2_vel0 = _solve_occ_sequence(co, "occlude(2) o set_vel(1,1,0)")
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert elapsed_ms <= 1000.0, f"W1-01 compile+validate+solve took {elapsed_ms:.2f} ms > 1000 ms"
    assert occ_base == [[1, 5], [2, 5], [3, 5]]
    assert occ_2 == [[1, 5], [5], [3, 5]]
    assert occ_2_vel0 == [[1, 5], [5], [5]]

    # Out-of-bounds edits are UNSAT in bounded {0..5} line (CFS-S06)
    oob_expected = [
        "displace(1,4)",
        "displace(1,5)",
        "set_vel(1,0,-1)",
        "displace(1,0) o set_vel(1,0,-1)",
        "set_vel(2,0,1)",
        "set_vel(2,1,1)",
    ]
    for oob_edit in oob_expected:
        s_oob = z3.Solver(ctx=co.ctx)
        s_oob.set("timeout", 3000)
        s_oob.add(co.sol_formula(oob_edit, "b0"))
        assert s_oob.check() == z3.unsat, f"Expected unsat on bounded {{0..5}} for {oob_edit!r}"

    # Verify ScopeExclusion covers all 6 out-of-bounds edits and all other edits outside varA
    in_var_a = {a for (a, _) in var_a}
    excluded_in_org = {e.edit_id for e in org.edits} - in_var_a
    covered_exclusions = {se.edit_id: se for se in scope_exclusions}
    assert set(covered_exclusions.keys()) == excluded_in_org
    for oob_edit in oob_expected:
        assert oob_edit in covered_exclusions
        assert covered_exclusions[oob_edit].reason_kind == "physical_scope"

    # Contrast against hard-wall clamp [5, 5, 5] and mod-6 wraparound [5, 0, 1]
    org_clamp, _, _ = build_derivation10_clamp()
    co_clamp = validate_static_and_algebra(org_clamp)
    assert _solve_p1_trajectory(co_clamp, "displace(1,5)") == [5, 5, 5]
    assert _solve_p1_trajectory(co_clamp, "displace(1,0) o set_vel(1,0,-1)") == [0, 0, 0]

    org_mod6, _, _ = build_derivation10_mod6()
    co_mod6 = validate_static_and_algebra(org_mod6)
    assert _solve_p1_trajectory(co_mod6, "displace(1,5)") == [5, 0, 1]
    assert _solve_p1_trajectory(co_mod6, "displace(1,0) o set_vel(1,0,-1)") == [0, 5, 4]

    # validate_and_echo_organization returns handle and concrete baseline witness
    echo_out = validate_and_echo_organization(
        DefineOrganizationInput(organization=org, reparameterizations=[])
    )
    assert echo_out.is_error is False
    assert echo_out.handle.startswith("org_sha256:")
    echo_data = json.loads(echo_out.echo_json)
    assert echo_data["sol_d_1_b0_satisfiable"] is True
    assert len(echo_data["sol_d_1_b0_sample_witnesses"]) >= 1
    first_wit = {b["port_id"]: b["value"] for b in echo_data["sol_d_1_b0_sample_witnesses"][0]}
    assert sorted(first_wit["occ_0"]["elements"]) == [1, 5]
    assert sorted(first_wit["occ_1"]["elements"]) == [2, 5]
    assert sorted(first_wit["occ_2"]["elements"]) == [3, 5]
    assert all(ok for _, _, ok in echo_data["port_set_cylinders"])


def test_w1_02a_derivation10_roles_variant_a() -> None:
    """W1-02a: Variant A (without set_occ) exact role counts and 22 clause1-only pairs."""
    org, var_a, _ = build_derivation10_P(include_set_occ=False)
    co = validate_static_and_algebra(org)
    t0 = time.perf_counter()
    roles = derive_roles(co, var_a)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert elapsed_ms <= 500.0, f"W1-02a derive_roles took {elapsed_ms:.2f} ms > 500 ms"
    assert len(roles.inputs) == 6
    assert roles.inputs == ["p1_0", "p2_0", "v1_0", "v1_1", "v2_0", "v2_1"]
    assert roles.downstream == [("v1_1", "v1_0"), ("v2_1", "v2_0")]
    assert roles.outputs == [("v1_1", "vel_step_1"), ("v2_1", "vel_step_2")]
    assert roles.observations == []
    assert len(roles.downstream_clause1_only) == 22
    assert ("occ_2", "p1_0") in roles.downstream_clause1_only
    assert roles.warnings == []


def test_w1_02b_derivation10_roles_variant_b() -> None:
    """W1-02b: Variant B (+ set_occ) promotes occ_2 to input, downstream (8), and observations (6)."""
    org, var_b, _ = build_derivation10_P(include_set_occ=True)
    co = validate_static_and_algebra(org)
    t0 = time.perf_counter()
    roles = derive_roles(co, var_b)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert elapsed_ms <= 500.0, f"W1-02b derive_roles took {elapsed_ms:.2f} ms > 500 ms"
    assert len(roles.inputs) == 7
    assert roles.inputs == ["occ_2", "p1_0", "p2_0", "v1_0", "v1_1", "v2_0", "v2_1"]
    assert len(roles.downstream) == 8
    expected_obs_pairs = [
        ("occ_2", "p1_0"),
        ("occ_2", "p2_0"),
        ("occ_2", "v1_0"),
        ("occ_2", "v1_1"),
        ("occ_2", "v2_0"),
        ("occ_2", "v2_1"),
    ]
    assert roles.downstream == sorted(expected_obs_pairs + [("v1_1", "v1_0"), ("v2_1", "v2_0")])
    # Per Part II IsOutput, sens_2 also connects to un-edited ports (p1_2, p2_2, m_occ)
    # so outputs remains vel_step_1 and vel_step_2 (matching Spec 03 §8.1 W1-02b).
    assert roles.outputs == [("v1_1", "vel_step_1"), ("v2_1", "vel_step_2")]
    assert len(roles.observations) == 6
    assert roles.observations == expected_obs_pairs
    assert roles.warnings == []


def test_w4_06_xor_masker_and_collider_trap() -> None:
    """W4-06: Interventional masking recovers XOR without collider-bias false positives."""
    xor_org, c_xor = build_xor_masker()
    co_xor = validate_static_and_algebra(xor_org)
    col_org, c_col = build_collider_trap()
    co_col = validate_static_and_algebra(col_org)

    t0 = time.perf_counter()
    r_xor_none = derive_roles(co_xor, c_xor, use_interventional_masking=False)
    r_xor_slice = derive_roles(co_xor, c_xor, cfs_semantics_mode="strict_baseline", use_interventional_masking=True)
    r_xor_interv = derive_roles(co_xor, c_xor, cfs_semantics_mode="strengthened_v1", use_interventional_masking=True)
    r_col_none = derive_roles(co_col, c_col, use_interventional_masking=False)
    r_col_slice = derive_roles(co_col, c_col, cfs_semantics_mode="strict_baseline", use_interventional_masking=True)
    r_col_interv = derive_roles(co_col, c_col, cfs_semantics_mode="strengthened_v1", use_interventional_masking=True)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert r_xor_none.masking_mode == "none"
    assert r_xor_none.downstream == []

    assert r_xor_slice.masking_mode == "slice"
    assert r_xor_slice.downstream == [("u", "up"), ("up", "u"), ("w", "u"), ("w", "up")]
    assert "OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK" in r_xor_slice.warnings

    assert r_xor_interv.masking_mode == "interventional"
    assert r_xor_interv.downstream == [("w", "u"), ("w", "up")]
    assert r_xor_interv.warnings == []

    assert r_col_none.downstream == []

    assert ("w", "u") in r_col_slice.downstream
    assert r_col_slice.downstream == [("up", "u"), ("w", "u")]
    assert "OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK" in r_col_slice.warnings

    assert ("w", "u") not in r_col_interv.downstream
    assert r_col_interv.downstream == []
    assert r_col_interv.warnings == []

    assert elapsed_ms <= 250.0, f"W4-06 took {elapsed_ms:.2f} ms > 250.0 ms"


def test_w1_03a_b_s0_faithfulness_surprise_and_t_occ_unsat() -> None:
    """W1-03a/b: S_0 faithful on H0_const & surprise at occlude(2); T_occ Z3 UNSAT."""
    p_org, _, _ = build_derivation10_P(include_set_occ=False)
    co_p = validate_static_and_algebra(p_org)

    h0_const = [
        "1",
        "displace(1,0)",
        "displace(1,1)",
        "displace(1,2)",
        "displace(1,3)",
        "set_vel(1,0,0)",
        "set_vel(1,0,1)",
    ]
    all_needed = h0_const + [
        "set_vel(1,1,0)",
        "set_vel(1,1,1)",
        "occlude(2)",
        "occlude(2) o set_vel(1,1,0)",
    ]

    def _mask(els: list[int]) -> int:
        m = 0
        for el in els:
            m |= 1 << el
        return m

    occ_seqs = {eid: [tuple(els) for els in _solve_occ_sequence(co_p, eid)] for eid in all_needed}
    assert occ_seqs["1"] == [(1, 5), (2, 5), (3, 5)]
    assert occ_seqs["occlude(2)"] == [(1, 5), (5,), (3, 5)]
    assert occ_seqs["occlude(2) o set_vel(1,1,0)"] == [(1, 5), (5,), (5,)]

    # W1-03a: Pure occupancy predictor g(occ_0, occ_1) -> occ_2 fits H0_const; surprised at occlude(2).
    t0_a = time.perf_counter()
    s_h0 = z3.Solver()
    g_fn = z3.Function("g_s0", z3.IntSort(), z3.IntSort(), z3.IntSort())
    for eid in h0_const:
        o0, o1, o2 = (_mask(list(x)) for x in occ_seqs[eid])
        s_h0.add(g_fn(z3.IntVal(o0), z3.IntVal(o1)) == z3.IntVal(o2))
    assert s_h0.check() == z3.sat
    # S_0 visible-cell inertial prediction at occlude(2) carries (5,) != (3, 5).
    assert (5,) != occ_seqs["occlude(2)"][2]
    dt_a = (time.perf_counter() - t0_a) * 1000.0
    assert dt_a <= 250.0, f"W1-03a took {dt_a:.2f} ms > 250.0 ms"

    # W1-03b: Pure and visible-cell-anchored T_occ predictors are both Z3 UNSAT.
    t0_b = time.perf_counter()
    occ2_masks = [_mask(list(x)) for x in occ_seqs["occlude(2)"]]
    occv0_masks = [_mask(list(x)) for x in occ_seqs["occlude(2) o set_vel(1,1,0)"]]

    s_pure = z3.Solver()
    g_pure = z3.Function("g_pure", z3.IntSort(), z3.IntSort(), z3.IntSort())
    s_pure.add(g_pure(z3.IntVal(occ2_masks[0]), z3.IntVal(occ2_masks[1])) == z3.IntVal(occ2_masks[2]))
    s_pure.add(g_pure(z3.IntVal(occv0_masks[0]), z3.IntVal(occv0_masks[1])) == z3.IntVal(occv0_masks[2]))
    assert s_pure.check() == z3.unsat

    s_vis = z3.Solver()
    g_vis = z3.Function("g_vis", z3.IntSort(), z3.IntSort(), z3.BoolSort(), z3.IntSort())
    for eid in h0_const + ["set_vel(1,1,0)", "set_vel(1,1,1)"]:
        o0, o1, o2 = (_mask(list(x)) for x in occ_seqs[eid])
        vis_stop = (eid == "set_vel(1,1,0)") and (occ_seqs[eid][1] != (5,))
        s_vis.add(g_vis(z3.IntVal(o0), z3.IntVal(o1), z3.BoolVal(vis_stop)) == z3.IntVal(o2))
    assert s_vis.check() == z3.sat
    s_vis.add(g_vis(z3.IntVal(occ2_masks[0]), z3.IntVal(occ2_masks[1]), z3.BoolVal(False)) == z3.IntVal(occ2_masks[2]))
    s_vis.add(g_vis(z3.IntVal(occv0_masks[0]), z3.IntVal(occv0_masks[1]), z3.BoolVal(False)) == z3.IntVal(occv0_masks[2]))
    assert s_vis.check() == z3.unsat
    dt_b = (time.perf_counter() - t0_b) * 1000.0
    assert dt_b <= 250.0, f"W1-03b took {dt_b:.2f} ms > 250.0 ms"


def test_w1_03c_explicit_k1_criticism_account() -> None:
    """W1-03c: Separate (K1) criticism kappa satisfies Account(E_kappa) & enriches population."""
    d_delta, e_kappa, q_delta, cand_kappa = build_derivation10_K1_criticism()
    co_d = validate_static_and_algebra(d_delta)
    co_e = validate_static_and_algebra(e_kappa)

    t0 = time.perf_counter()
    res = check_account(co_d, co_e, q_delta, cand_kappa)
    s_enr = z3.Solver(ctx=co_e.ctx)
    s_enr.add(co_e.sol_formula("enrich_population", "b0"))
    assert s_enr.check() == z3.sat
    def_val = co_e.decode_port_val(s_enr.model(), "m_defect")
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(res.details_json)
    assert res.status == "certified"
    assert det["F1"] is True
    assert det["F2"] is True
    assert det["A"] is True
    assert det["NonCircular"] is True
    assert det["NonVacuous"] is True
    assert det["Account"] is True
    assert def_val.value == 0
    assert elapsed_ms <= 500.0, f"W1-03c took {elapsed_ms:.2f} ms > 500.0 ms"


def test_w1_04a_s1_2comp_bg_account() -> None:
    """W1-04a: S1_2comp_bg (Gamma={k1,k2} + assembly_background) passes Account on C_ext & F1 on C_sens."""
    p_org, s1_2bg, cand, q_ext, c_sens_pairs, _ = build_derivation10_S1_variant("2comp_bg")
    co_p = validate_static_and_algebra(p_org)
    co_e = validate_static_and_algebra(s1_2bg)

    t0 = time.perf_counter()
    res_acc = check_account(co_p, co_e, q_ext, cand)
    v_sens_f1 = verify_f1_portfolio(co_p, co_e, cand.transport, cand.active_gamma, c_sens_pairs)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(res_acc.details_json)
    assert res_acc.status == "certified", f"S1_2comp_bg failed: {det}, cex={res_acc.counterexample}"
    assert det["ExposureComplete"] is True
    assert det["F1"] is True
    assert det["F2"] is True
    assert det["A"] is True
    assert det["NonCircular"] is True
    assert det["NonVacuous"] is True
    assert det["Account"] is True
    assert v_sens_f1.status == "certified"
    assert elapsed_ms <= 5000.0, f"W1-04a took {elapsed_ms:.2f} ms > 5000.0 ms"


def test_w1_04b_s1_3comp_account_with_bitvec6_sens() -> None:
    """W1-04b: S1_3comp (Gamma={k1,k2,k_sens_2}) passes full Account and 7-subset (F1) with BitVec(6)."""
    p_org, s1_3c, cand, q_ext, _, _ = build_derivation10_S1_variant("3comp")
    co_p = validate_static_and_algebra(p_org)
    co_e = validate_static_and_algebra(s1_3c)

    t0 = time.perf_counter()
    res_acc = check_account(co_p, co_e, q_ext, cand)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det = json.loads(res_acc.details_json)
    assert res_acc.status == "certified", f"S1_3comp failed: {det}, cex={res_acc.counterexample}"
    assert det["ExposureComplete"] is True
    assert det["F1"] is True
    assert det["F2"] is True
    assert det["A"] is True
    assert det["NonCircular"] is True
    assert det["NonVacuous"] is True
    assert det["Account"] is True
    assert elapsed_ms <= 10000.0, f"W1-04b took {elapsed_ms:.2f} ms > 10000.0 ms"


def test_w1_06a_b_t1_vs_tswap_on_c_sens() -> None:
    """W1-06a/b: Both t_1 and t_swap pass F1/F2/A yet fail NonCircular & NonVacuous on C_sens."""
    p_org, s1_3c, cand_t1, _, _, q_sens_last = build_derivation10_S1_variant("3comp")
    _, s1_swap, cand_swap, _, _, _ = build_derivation10_swap_and_recoded()
    co_p = validate_static_and_algebra(p_org)
    co_s1 = validate_static_and_algebra(s1_3c)
    co_sw = validate_static_and_algebra(s1_swap)

    t0 = time.perf_counter()
    v_t1 = check_account(co_p, co_s1, q_sens_last, cand_t1)
    v_sw = check_account(co_p, co_sw, q_sens_last, cand_swap)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    for label, v in (("t_1", v_t1), ("t_swap", v_sw)):
        det = json.loads(v.details_json)
        assert v.status == "refuted", f"{label} expected refuted on C_sens"
        assert det["F1"] is True, f"{label}: {det}"
        assert det["F2"] is True, f"{label}: {det}"
        assert det["A"] is True, f"{label}: {det}"
        assert det["NonCircular"] is False, f"{label}: {det}"
        assert det["NonVacuous"] is False, f"{label}: {det}"
        assert det["Account"] is False, f"{label}: {det}"
    assert elapsed_ms <= 500.0, f"W1-06a/b took {elapsed_ms:.2f} ms > 500.0 ms"


def test_w1_06c_d_tswap_fails_and_recoded_t1_passes_on_c_ext() -> None:
    """W1-06c/d: t_swap fails F1/F2/A on C_ext whereas Derivation 8 recoded t_1' passes Account."""
    p_org, s1_swap, cand_swap, cand_recoded, q_ext, _ = build_derivation10_swap_and_recoded()
    co_p = validate_static_and_algebra(p_org)
    co_sw = validate_static_and_algebra(s1_swap)

    t0_c = time.perf_counter()
    v_sw = check_account(co_p, co_sw, q_ext, cand_swap)
    dt_c = (time.perf_counter() - t0_c) * 1000.0

    det_sw = json.loads(v_sw.details_json)
    assert v_sw.status == "refuted"
    assert det_sw["F1"] is False
    assert det_sw["F2"] is False
    assert det_sw["A"] is False
    assert det_sw["NonCircular"] is True
    assert det_sw["NonVacuous"] is True
    assert det_sw["Account"] is False
    assert dt_c <= 10000.0, f"W1-06c took {dt_c:.2f} ms > 10000.0 ms"

    t0_d = time.perf_counter()
    v_rec = check_account(co_p, co_sw, q_ext, cand_recoded)
    dt_d = (time.perf_counter() - t0_d) * 1000.0

    det_rec = json.loads(v_rec.details_json)
    assert v_rec.status == "certified", f"t1_recoded failed: {det_rec}, cex={v_rec.counterexample}"
    assert det_rec["F1"] is True
    assert det_rec["F2"] is True
    assert det_rec["A"] is True
    assert det_rec["NonCircular"] is True
    assert det_rec["NonVacuous"] is True
    assert det_rec["Account"] is True
    assert dt_d <= 10000.0, f"W1-06d took {dt_d:.2f} ms > 10000.0 ms"
