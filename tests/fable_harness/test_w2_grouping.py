"""M2 Exit Gate (W2-01..W2-04): Part V 3-component grouping, Derivation 11, and B_3 QRange lattice."""

from __future__ import annotations

import json
import time

from fable_harness.ir import (
    CandidateAccountIR,
    QueryPushforwardCounterexample,
    QuestionIR,
)
from fable_harness.kernel import (
    check_account,
    check_f1_single_subset,
    check_f2_and_tau,
    check_query_fidelity,
    compute_qrange,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from tests.fable_harness.m2_witness_builders import (
    build_b3_partition_queries,
    build_deriv11_faithful_fails_account,
    build_part_v_3comp_and_deriv11,
)


def test_w2_01_part_v_three_component_grouping_counterexample() -> None:
    """W2-01: Singletons and whole pass, yet {k1, k2} fails backward (F1)."""
    d_3, e_coarse, t_coarse, _, _, _, _, c_base, _ = build_part_v_3comp_and_deriv11()
    co_d = validate_static_and_algebra(d_3)
    co_e = validate_static_and_algebra(e_coarse)

    t0 = time.perf_counter()
    # Every singleton passes (F1).
    for k_id in ("k1", "k2", "k3"):
        ok_s, dir_s, cex_s = check_f1_single_subset(
            co_d, co_e, t_coarse, [k_id], "1", "b0", "1", "b0"
        )
        assert ok_s is True, f"Expected singleton [{k_id}] to pass, got {(ok_s, dir_s, cex_s)}"

    # Whole {k1, k2, k3} passes backward (F1) and (F2).
    ok_whole, _, _ = check_f1_single_subset(
        co_d, co_e, t_coarse, ["k1", "k2", "k3"], "1", "b0", "1", "b0"
    )
    assert ok_whole is True
    v_f2 = check_f2_and_tau(co_d, co_e, t_coarse, ["k1", "k2", "k3"], c_base)
    assert v_f2.status == "certified"

    # Full power-set (F1) portfolio refutes on minimal subset ['k1', 'k2'] backward.
    v_f1 = verify_f1_portfolio(co_d, co_e, t_coarse, ["k1", "k2", "k3"], c_base)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert v_f1.status == "refuted"
    assert v_f1.counterexample is not None
    assert v_f1.counterexample.kind == "f1_counterexample"
    assert v_f1.counterexample.subset_U == ["k1", "k2"]
    assert v_f1.counterexample.direction == "backward"
    assert elapsed_ms <= 100.0, f"W2-01 took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w2_02_derivation11_composite_singleton_failure() -> None:
    """W2-02: t' passes (F1)&(F2), yet composite t' o t fails singleton (F1) on ['m12']."""
    d_3, e_coarse, _, f_merged, t_prime, t_comp, _, c_base, _ = build_part_v_3comp_and_deriv11()
    co_d = validate_static_and_algebra(d_3)
    co_e = validate_static_and_algebra(e_coarse)
    co_f = validate_static_and_algebra(f_merged)

    t0 = time.perf_counter()
    v_tp_f1 = verify_f1_portfolio(co_e, co_f, t_prime, ["m12", "m3"], c_base)
    v_tp_f2 = check_f2_and_tau(co_e, co_f, t_prime, ["m12", "m3"], c_base)
    assert v_tp_f1.status == "certified"
    assert v_tp_f2.status == "certified"

    v_comp_f1 = verify_f1_portfolio(co_d, co_f, t_comp, ["m12", "m3"], c_base)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    assert v_comp_f1.status == "refuted"
    assert v_comp_f1.counterexample is not None
    assert v_comp_f1.counterexample.kind == "f1_counterexample"
    assert v_comp_f1.counterexample.subset_U == ["m12"]
    assert v_comp_f1.counterexample.direction == "backward"
    assert len(v_comp_f1.counterexample.y_witness) == 1
    assert elapsed_ms <= 100.0, f"W2-02 took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w2_03_faithful_composition_fails_account() -> None:
    """W2-03: Faithful (F1)&(F2) coarsening fails (A) factorization, NonCircular, and Account."""
    d2, f2, q_fine, cand_d2f2 = build_deriv11_faithful_fails_account()
    co_d2 = validate_static_and_algebra(d2)
    co_f2 = validate_static_and_algebra(f2)

    t0 = time.perf_counter()
    res = check_account(co_d2, co_f2, q_fine, cand_d2f2)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    details = json.loads(res.details_json)
    assert res.status == "refuted"
    assert details["F1"] is True
    assert details["F2"] is True
    assert details["A"] is False
    assert details["NonCircular"] is False
    assert details["NonVacuous"] is True
    assert details["Account"] is False
    assert res.counterexample is not None
    assert res.counterexample.kind == "query_pushforward_cex"
    assert res.counterexample.defect_kind == "factorization_collapse"
    assert elapsed_ms <= 100.0, f"W2-03 took {elapsed_ms:.2f} ms > 100.0 ms"


def test_w2_04_b3_qrange_partition_lattice() -> None:
    """W2-04: Full B_3 = 5 QRange_C(t) partition lattice separating t_fine vs t_coarse."""
    d_3, e_coarse, t_coarse, _, _, _, t_fine, c_base, c_del = build_part_v_3comp_and_deriv11()
    co_d = validate_static_and_algebra(d_3)
    co_e = validate_static_and_algebra(e_coarse)
    part_queries = build_b3_partition_queries()

    t0 = time.perf_counter()
    qr_fine = compute_qrange(co_d, co_d, t_fine, ["j1", "j2", "j3"], c_base, part_queries)
    qr_coarse = compute_qrange(co_d, co_e, t_coarse, ["k1", "k2", "k3"], c_base, part_queries)

    assert len(qr_fine.qrange_ids) == 5
    assert set(qr_coarse.qrange_ids) == {"sep1_{{0,2},{1}}", "trivial_{{0,1,2}}"}
    for fine_id in ("discrete_{{0},{1},{2}}", "sep0_{{0},{1,2}}", "sep2_{{0,1},{2}}"):
        ent = qr_coarse.entries[fine_id]
        assert ent.factorizes is False
        assert ent.passes_a is False
        assert isinstance(ent.verdict.counterexample, QueryPushforwardCounterexample)
        assert ent.verdict.counterexample.defect_kind == "factorization_collapse"

    # Under C_del = [(1, b0), (del3, b0)], sep1 factorizes (True) yet fails (A) answer_mismatch at del3.
    q_sep1_del = QuestionIR(
        question_id="q_sep1_del",
        org_handle=d_3.org_id,
        baseline_boundary="b0",
        contract_pairs=c_del,
        scope_exclusions=[],
        query=part_queries["sep1_{{0,2},{1}}"],
        obligations_O=["classify_u_modulo_02"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_c = CandidateAccountIR(
        candidate_id="cand_coarse_del",
        question_handle="q_sep1_del",
        model_org=e_coarse,
        transport=t_coarse,
        active_gamma=["k1", "k2", "k3"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    v_sep1_del = check_query_fidelity(co_d, co_e, q_sep1_del, cand_c)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    det_del = json.loads(v_sep1_del.details_json)
    assert det_del["factorizes"] is True
    assert det_del["a_passed"] is False
    assert v_sep1_del.status == "refuted"
    assert isinstance(v_sep1_del.counterexample, QueryPushforwardCounterexample)
    assert v_sep1_del.counterexample.defect_kind == "answer_mismatch"
    assert v_sep1_del.counterexample.edit_id == "del3"
    assert v_sep1_del.counterexample.boundary_id == "b0"
    assert elapsed_ms <= 250.0, f"W2-04 took {elapsed_ms:.2f} ms > 250.0 ms"
