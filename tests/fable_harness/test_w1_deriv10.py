"""M1 Exit Gate 2 (W1-01, W1-02a/b, W4-06): Derivation 10 and interventional role masking tests."""

from __future__ import annotations

import json
import time

import z3

from fable_harness.ir import DefineOrganizationInput, GroundBitSet
from fable_harness.kernel import (
    CompiledOrg,
    derive_roles,
    validate_and_echo_organization,
    validate_static_and_algebra,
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
    t0 = time.perf_counter()
    xor_org, c_xor = build_xor_masker()
    co_xor = validate_static_and_algebra(xor_org)

    r_xor_none = derive_roles(co_xor, c_xor, use_interventional_masking=False)
    assert r_xor_none.masking_mode == "none"
    assert r_xor_none.downstream == []

    r_xor_slice = derive_roles(co_xor, c_xor, cfs_semantics_mode="strict_baseline", use_interventional_masking=True)
    assert r_xor_slice.masking_mode == "slice"
    assert r_xor_slice.downstream == [("u", "up"), ("up", "u"), ("w", "u"), ("w", "up")]
    assert "OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK" in r_xor_slice.warnings

    r_xor_interv = derive_roles(co_xor, c_xor, cfs_semantics_mode="strengthened_v1", use_interventional_masking=True)
    assert r_xor_interv.masking_mode == "interventional"
    assert r_xor_interv.downstream == [("w", "u"), ("w", "up")]
    assert r_xor_interv.warnings == []

    col_org, c_col = build_collider_trap()
    co_col = validate_static_and_algebra(col_org)

    r_col_none = derive_roles(co_col, c_col, use_interventional_masking=False)
    assert r_col_none.downstream == []

    r_col_slice = derive_roles(co_col, c_col, cfs_semantics_mode="strict_baseline", use_interventional_masking=True)
    assert ("w", "u") in r_col_slice.downstream
    assert r_col_slice.downstream == [("up", "u"), ("w", "u")]
    assert "OBSERVATIONAL_SLICE_COLLIDER_BIAS_RISK" in r_col_slice.warnings

    r_col_interv = derive_roles(co_col, c_col, cfs_semantics_mode="strengthened_v1", use_interventional_masking=True)
    assert ("w", "u") not in r_col_interv.downstream
    assert r_col_interv.downstream == []
    assert r_col_interv.warnings == []

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    assert elapsed_ms <= 500.0, f"W4-06 took {elapsed_ms:.2f} ms > 500 ms"
