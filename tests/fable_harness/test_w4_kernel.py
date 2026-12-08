"""M2 Exit Gate (W4-01, W4-07, W4-08, W4-09): Derivation 9, CA-2, edge cases, scaling & timeouts."""

from __future__ import annotations

import json
import time

import z3

from fable_harness.ir import (
    ContrastClass,
    ExposureDefect,
    ExprBuilder,
    F1Counterexample,
    GradedStandardFS,
    GroundBool,
    OrganizationIR,
    PairWeight,
    RelationEntry,
    RelationSpec,
    SymFiniteRel,
    TimeoutDiagnostic,
    TrajectoryBoundT2,
    evaluate_fs_standard,
)
from fable_harness.kernel import (
    CompiledOrg,
    KernelResourceCaps,
    check_f1_single_subset,
    check_f2_and_tau,
    connected_clusters_gamma,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from tests.fable_harness.m2_witness_builders import (
    build_bg_cex,
    build_deriv9_par_vs_pri_or,
    build_empty_mask_edge_case,
    build_finite_coupled_fail,
    build_finite_coupled_pass,
    build_finite_decoupled_pass,
    build_lra_coupled_fail,
    build_lra_coupled_pass,
    build_separator_injectivity_refutation,
)
from tests.fable_harness.sla_telemetry import check_sla


def _io_table(co: CompiledOrg) -> dict[tuple[bool, bool], frozenset[bool]]:
    """Baseline I/O table of an organization: for each (x1, x2), the set of y values the Z3 encoding admits."""
    table: dict[tuple[bool, bool], frozenset[bool]] = {}
    for x1 in (False, True):
        for x2 in (False, True):
            allowed: set[bool] = set()
            for y in (False, True):
                solver = z3.Solver(ctx=co.ctx)
                solver.add(co.sol_formula("1", "b0"))
                solver.add(co.eq_port_val("x1", GroundBool(kind="bool", value=x1)))
                solver.add(co.eq_port_val("x2", GroundBool(kind="bool", value=x2)))
                solver.add(co.eq_port_val("y", GroundBool(kind="bool", value=y)))
                result = solver.check()
                if result == z3.sat:
                    allowed.add(y)
                elif result != z3.unsat:
                    raise AssertionError(f"Z3 returned {result} for x1={x1}, x2={x2}, y={y}")
            table[(x1, x2)] = frozenset(allowed)
    return table


def _u1_is_not_x1() -> SymFiniteRel:
    b = ExprBuilder()
    b.eq(b.var("u1"), b.not_(b.var("x1")))
    return SymFiniteRel(kind="sym_finite_rel", expr=b.build())


def _with_baseline_relation(org: OrganizationIR, *, comp: str, spec: RelationSpec) -> OrganizationIR:
    """Validated copy of org whose identity-edit relation for component comp is replaced by spec."""
    matches = [r for r in org.relations if r.comp_id == comp and r.edit_id == org.identity_edit]
    if len(matches) != 1:
        raise ValueError(f"expected exactly one baseline relation for {comp!r}, found {len(matches)}")
    data = org.model_dump()
    data["relations"] = [
        RelationEntry(comp_id=r.comp_id, edit_id=r.edit_id, boundary_id=r.boundary_id, spec=spec)
        if r is matches[0] else r
        for r in org.relations
    ]
    return OrganizationIR.model_validate(data)


def test_w4_01_derivation9_parallel_vs_priority_or_wiring() -> None:
    """W4-01: Parallel vs priority OR-wiring have identical I/O tables yet diverge under hold(u1=0)."""
    d_par, d_pri = build_deriv9_par_vs_pri_or()
    co_par = validate_static_and_algebra(d_par)
    co_pri = validate_static_and_algebra(d_pri)

    t0 = time.perf_counter()
    # Baseline point-by-point I/O (x1, x2, y) equality verified via Z3 unsat.
    s_io = z3.Solver()
    x1, x2 = z3.Bools("x1 x2")
    y_par = z3.Or(x1, x2)
    y_pri = z3.Or(x1, z3.And(x2, z3.Not(x1)))
    s_io.add(y_par != y_pri)
    assert s_io.check() == z3.unsat

    # Baseline I/O tables are derived from both organizations and compared with the OR table.
    assert _io_table(co_par) == _io_table(co_pri) == EXPECTED_OR_TABLE

    # Under internal intervention hold(u1 = False) at (x1=True, x2=True): par -> y=True, pri -> y=False.
    s_par = z3.Solver(ctx=co_par.ctx)
    s_par.add(co_par.sol_formula("hold_u1_false", "b0"))
    s_par.add(co_par.eq_port_val("x1", GroundBool(kind="bool", value=True)))
    s_par.add(co_par.eq_port_val("x2", GroundBool(kind="bool", value=True)))
    assert s_par.check() == z3.sat
    assert co_par.decode_port_val(s_par.model(), "y") == GroundBool(kind="bool", value=True)

    s_pri = z3.Solver(ctx=co_pri.ctx)
    s_pri.add(co_pri.sol_formula("hold_u1_false", "b0"))
    s_pri.add(co_pri.eq_port_val("x1", GroundBool(kind="bool", value=True)))
    s_pri.add(co_pri.eq_port_val("x2", GroundBool(kind="bool", value=True)))
    assert s_pri.check() == z3.sat
    assert co_pri.decode_port_val(s_pri.model(), "y") == GroundBool(kind="bool", value=False)

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    check_sla("W4-01", elapsed_ms, 100.0)


EXPECTED_OR_TABLE = {(False, False): frozenset({False}), (False, True): frozenset({True}),
                     (True, False): frozenset({True}), (True, True): frozenset({True})}


def test_w4_01_io_tables_come_from_both_organizations() -> None:
    d_par, d_pri = build_deriv9_par_vs_pri_or()
    assert _io_table(validate_static_and_algebra(d_par)) == EXPECTED_OR_TABLE
    assert _io_table(validate_static_and_algebra(d_pri)) == EXPECTED_OR_TABLE


def test_w4_01_io_table_detects_a_mutant() -> None:
    _, d_pri = build_deriv9_par_vs_pri_or()
    mutant = _with_baseline_relation(d_pri, comp="cu1", spec=_u1_is_not_x1())   # audit mutant: y becomes NOT x1
    assert _io_table(validate_static_and_algebra(mutant)) != EXPECTED_OR_TABLE


def test_w4_07_theorem_ca2_scm_separation() -> None:
    """W4-07 (Theorem CA-2): Deterministic SCM passes (F2)+tau and singletons, fails {k0, k1} (F1)."""
    d_org, e_org, transport, gamma, pairs = build_finite_coupled_fail(3)
    co_d = validate_static_and_algebra(d_org)
    co_e = validate_static_and_algebra(e_org)

    t0 = time.perf_counter()
    v_f2 = check_f2_and_tau(co_d, co_e, transport, gamma, pairs)
    assert v_f2.status == "certified"

    for k_id in gamma:
        ok_s, _, _ = check_f1_single_subset(co_d, co_e, transport, [k_id], "1", "b0", "1", "b0")
        assert ok_s is True

    v_f1 = verify_f1_portfolio(co_d, co_e, transport, gamma, pairs)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert v_f1.status == "refuted"
    assert isinstance(v_f1.counterexample, F1Counterexample)
    assert v_f1.counterexample.subset_U == ["k0", "k1"]
    assert v_f1.counterexample.direction == "backward"
    check_sla("W4-07", elapsed_ms, 200.0)


def test_w4_08_background_empty_mask_separator_fs_and_t2() -> None:
    """W4-08: bg_cex, empty_mask_edge_case, separator_injectivity_refutation, (FS), and (T2)."""
    t0 = time.perf_counter()

    # 1. bg_cex: singletons pass (even projected), pair {k1, k2} fails forward under subnetwork_background.
    d_bg, e_bg, t_bg, g_bg, sub_bg, p_bg = build_bg_cex()
    co_d_bg, co_e_bg = validate_static_and_algebra(d_bg), validate_static_and_algebra(e_bg)
    assert check_f1_single_subset(co_d_bg, co_e_bg, t_bg, ["k1"], "1", "b0", "1", "b0", subnetwork_background=sub_bg)[0] is True
    assert check_f1_single_subset(co_d_bg, co_e_bg, t_bg, ["k2"], "1", "b0", "1", "b0", subnetwork_background=sub_bg)[0] is True
    v_bg = verify_f1_portfolio(co_d_bg, co_e_bg, t_bg, g_bg, p_bg, subnetwork_background=sub_bg)
    assert v_bg.status == "refuted"
    assert isinstance(v_bg.counterexample, F1Counterexample)
    assert v_bg.counterexample.subset_U == ["k1", "k2"]
    assert v_bg.counterexample.direction == "forward"

    # 2. empty_mask_edge_case: k1 passes, k2 fails backward, union {k1, k2} masks failure.
    d_em, e_em, t_em, g_em, p_em = build_empty_mask_edge_case()
    co_d_em, co_e_em = validate_static_and_algebra(d_em), validate_static_and_algebra(e_em)
    assert connected_clusters_gamma(co_d_em, co_e_em, t_em, g_em) == [["k1"], ["k2"]]
    assert check_f1_single_subset(co_d_em, co_e_em, t_em, ["k1"], "1", "b0", "1", "b0")[0] is True
    assert check_f1_single_subset(co_d_em, co_e_em, t_em, ["k2"], "1", "b0", "1", "b0")[0] is False
    assert check_f1_single_subset(co_d_em, co_e_em, t_em, ["k1", "k2"], "1", "b0", "1", "b0")[0] is True
    v_em = verify_f1_portfolio(co_d_em, co_e_em, t_em, g_em, p_em)
    assert v_em.status == "refuted"
    assert isinstance(v_em.counterexample, F1Counterexample)
    assert v_em.counterexample.subset_U == ["k2"]
    assert v_em.counterexample.direction == "backward"

    # 3. Theorem C-2 separator_injectivity_refutation: singletons pass, {k1, k2} fails backward.
    d_sp, e_sp, t_sp, g_sp, p_sp = build_separator_injectivity_refutation()
    co_d_sp, co_e_sp = validate_static_and_algebra(d_sp), validate_static_and_algebra(e_sp)
    assert check_f1_single_subset(co_d_sp, co_e_sp, t_sp, ["k1"], "1", "b0", "1", "b0")[0] is True
    assert check_f1_single_subset(co_d_sp, co_e_sp, t_sp, ["k2"], "1", "b0", "1", "b0")[0] is True
    v_sp = verify_f1_portfolio(co_d_sp, co_e_sp, t_sp, g_sp, p_sp)
    assert v_sp.status == "refuted"
    assert isinstance(v_sp.counterexample, F1Counterexample)
    assert v_sp.counterexample.subset_U == ["k1", "k2"]
    assert v_sp.counterexample.direction == "backward"
    wit_map = {pv.port_id: pv.value.value for pv in v_sp.counterexample.y_witness}
    assert wit_map["w1"] != wit_map["w2"]

    # 4. Per-class (FS) rare contrast K_rare and (T2) trajectory bound.
    std_fs = GradedStandardFS(
        standard_id="fs_rare_contrast",
        weights=[
            PairWeight(edit_id="common", boundary_id="b0", weight=0.95),
            PairWeight(edit_id="rare", boundary_id="b0", weight=0.05),
        ],
        contrast_classes=[ContrastClass(class_id="K_rare", pairs=[("rare", "b0")])],
        epsilon=0.10,
        require_full_coverage=False,
    )
    assess = evaluate_fs_standard({("common", "b0")}, std_fs)
    assert abs(assess.aggregate_error - 0.05) < 1e-9
    assert assess.passes_fs is False
    assert abs(assess.uncovered_measure_fraction - 0.95) < 1e-9

    t2 = TrajectoryBoundT2(
        metric_name="L1",
        lipschitz_lambda=1.5,
        step_defect_eps=0.1,
        initial_error_e0=0.2,
        steps_n=3,
        reactive_step_index=None,
    )
    assert abs(t2.compute_bound() - 1.15) < 1e-9

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    check_sla("W4-08", elapsed_ms, 500.0)


def test_w4_09_f1_portfolio_scaling_slas_and_timeout_contract() -> None:
    """W4-09: All four M2 (F1) portfolio scaling SLAs + explicit timeout cap contract."""
    # 1. Decoupled finite |Gamma|=10 <= 300 ms
    d_dec, e_dec, t_dec, g_dec, p_dec = build_finite_decoupled_pass(10)
    co_d_dec, co_e_dec = validate_static_and_algebra(d_dec), validate_static_and_algebra(e_dec)
    t0 = time.perf_counter()
    v_dec = verify_f1_portfolio(co_d_dec, co_e_dec, t_dec, g_dec, p_dec)
    dt_dec = (time.perf_counter() - t0) * 1000.0
    assert v_dec.status == "certified"
    check_sla("W4-09[decoupled_10]", dt_dec, 300.0)

    # 2. QF_LRA coupled fail |Gamma|=10 <= 250 ms
    d_lf, e_lf, t_lf, g_lf, p_lf = build_lra_coupled_fail(10)
    co_d_lf, co_e_lf = validate_static_and_algebra(d_lf), validate_static_and_algebra(e_lf)
    t0 = time.perf_counter()
    v_lf = verify_f1_portfolio(co_d_lf, co_e_lf, t_lf, g_lf, p_lf)
    dt_lf = (time.perf_counter() - t0) * 1000.0
    assert v_lf.status == "refuted"
    assert isinstance(v_lf.counterexample, F1Counterexample)
    assert v_lf.counterexample.subset_U == ["k0", "k1"]
    check_sla("W4-09[qf_lra_fail_10]", dt_lf, 250.0)

    # 3. Coupled finite pass |Gamma|=8 <= 2,000 ms
    d_f8, e_f8, t_f8, g_f8, p_f8 = build_finite_coupled_pass(8)
    co_d_f8, co_e_f8 = validate_static_and_algebra(d_f8), validate_static_and_algebra(e_f8)
    t0 = time.perf_counter()
    v_f8 = verify_f1_portfolio(co_d_f8, co_e_f8, t_f8, g_f8, p_f8)
    dt_f8 = (time.perf_counter() - t0) * 1000.0
    assert v_f8.status == "certified"
    check_sla("W4-09[coupled_finite_8]", dt_f8, 2000.0)

    # 4. Coupled QF_LRA pass |Gamma|=6 <= 2,000 ms
    d_l6, e_l6, t_l6, g_l6, p_l6 = build_lra_coupled_pass(6)
    co_d_l6, co_e_l6 = validate_static_and_algebra(d_l6), validate_static_and_algebra(e_l6)
    t0 = time.perf_counter()
    v_l6 = verify_f1_portfolio(co_d_l6, co_e_l6, t_l6, g_l6, p_l6)
    dt_l6 = (time.perf_counter() - t0) * 1000.0
    assert v_l6.status == "certified"
    check_sla("W4-09[coupled_qf_lra_6]", dt_l6, 2000.0)

    # 5. Clean 'timeout' contract (never coerced to 'certified' or 'refuted')
    tight_caps = KernelResourceCaps(per_call_timeout_ms=1, per_loop_timeout_ms=1)
    v_to = verify_f1_portfolio(co_d_f8, co_e_f8, t_f8, g_f8, p_f8, caps=tight_caps)
    assert v_to.status == "timeout"
    assert isinstance(v_to.counterexample, TimeoutDiagnostic)
