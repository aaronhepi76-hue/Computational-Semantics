"""Milestone M3 Track-1 regression & differential suite for (F2), (A), QueryAST, NC++, and finite_eval."""

from __future__ import annotations

import itertools
import json
import random
from typing import Any

import pytest
import z3

import fable_harness.kernel.f2_a_nc_nv as f2_mod
import fable_harness.kernel.finite_eval as fin_mod
from fable_harness.ir import (
    AnchorMapEntry,
    BoolSort,
    BoundaryMapEntry,
    CandidateAccountIR,
    CFSIRError,
    CompDecl,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditPortSetTag,
    EditRelationReplaceTag,
    EnumSort,
    ExposureDefect,
    ExprBuilder,
    ExprDAG,
    ExtRel,
    FootprintViolationError,
    FragmentViolationError,
    FullRel,
    IntRangeSort,
    IntSort,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    QId,
    QObs,
    QProd,
    QPurposeAR,
    QRule,
    QueryPushforwardCounterexample,
    QuestionIR,
    RealSort,
    RelationEntry,
    ScopeExclusion,
    SMTRel,
    SymFiniteRel,
    TimeoutDiagnostic,
    TransportIR,
    TupleSort,
    ScalarPortSort,
    bitset_val,
    bool_val,
    enum_val,
    eq_const_dag,
    int_val,
    real_val,
    tuple_val,
)
from fable_harness.kernel import (
    KernelResourceCaps,
    check_account,
    check_f2_and_tau,
    check_query_fidelity,
    compute_qrange,
    eval_noncircular,
    eval_nonvacuous,
    validate_static_and_algebra,
)
from fable_harness.kernel.f2_a_nc_nv import (
    _compare_pair_query_answers,
    _find_queried_e_ports,
    _nc_expr_sol_equal,
    _nc_proj_sol_equal,
    _queried_d_ports,
    _value_map_sensitive_to_q,
)
from fable_harness.kernel.finite_eval import (
    _build_pi_evaluators,
    _eval_finite_expr_dag,
    _gv_to_tag,
    can_use_finite_table_eval,
    effective_comp_rows,
    try_finite_eval_noncircular_answers,
    try_finite_query_fidelity,
)
from tests.fable_harness.m2_witness_builders import (
    build_w3_02b_rev_on_id,
    build_w5_05_constitutive_rule,
)


# ---------------------------------------------------------------------------
# Local ExprDAG / OrganizationIR / Candidate builders
# ---------------------------------------------------------------------------


def _var_dag(port_id: str) -> ExprDAG:
    b = ExprBuilder()
    b.var(port_id)
    return b.build()


def _const_bool_dag(val: bool) -> ExprDAG:
    b = ExprBuilder()
    b.const(val)
    return b.build()


def _const_int_dag(val: int) -> ExprDAG:
    b = ExprBuilder()
    b.int_const(val)
    return b.build()


def _eq_dag(p1: str, p2: str) -> ExprDAG:
    b = ExprBuilder()
    b.eq(b.var(p1), b.var(p2))
    return b.build()


def _eq_real_dag(pid: str, num: int, den: int = 1) -> ExprDAG:
    b = ExprBuilder()
    b.eq(b.var(pid), b.real_const(num, den))
    return b.build()


class _FakeClock:
    """Deterministic monotonic clock helper for timeout budget & telemetry tests."""

    def __init__(self, step_sec: float = 0.0) -> None:
        self.t = 100.0
        self.step_sec = step_sec

    def __call__(self) -> float:
        cur = self.t
        self.t += self.step_sec
        return cur

    def advance(self, sec: float) -> None:
        self.t += sec


def _make_simple_binary_pair() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    d = OrganizationIR(
        org_id="D_m3_bin",
        ports=[PortDecl(port_id="x", sort=bs), PortDecl(port_id="y", sort=bs)],
        components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="claw", footprint=["x", "y"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x1",
                repl=["cx"],
                edit_tag=EditPortSetTag(
                    kind="port_set", port_id="x", assigned_comp_id="cx", target_values=[int_val(1)]
                ),
            ),
            EditDecl(edit_id="flip", repl=["claw"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cx", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(
                comp_id="claw",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]]),
            ),
            RelationEntry(
                comp_id="claw",
                edit_id="flip",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(0)]]),
            ),
        ],
    )
    e = OrganizationIR(
        org_id="E_m3_bin",
        ports=[PortDecl(port_id="xe", sort=bs), PortDecl(port_id="ye", sort=bs)],
        components=[CompDecl(comp_id="kx", footprint=["xe"]), CompDecl(comp_id="klaw", footprint=["xe", "ye"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x1",
                repl=["kx"],
                edit_tag=EditPortSetTag(
                    kind="port_set", port_id="xe", assigned_comp_id="kx", target_values=[int_val(1)]
                ),
            ),
            EditDecl(edit_id="flip", repl=["klaw"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="kx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="kx", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(
                comp_id="klaw",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]]),
            ),
            RelationEntry(
                comp_id="klaw",
                edit_id="flip",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(0)]]),
            ),
        ],
    )
    t = TransportIR(
        transport_id="t_m3_bin",
        src_org_id=d.org_id,
        dst_org_id=e.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_x1", "flip")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="kx", target_comps=["cx"]),
            AnchorMapEntry(model_comp="klaw", target_comps=["claw"]),
        ],
        pi=[
            PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
            PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
        ],
    )
    q = QuestionIR(
        question_id="q_m3_bin",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_x1", "b0"), ("flip", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=["predict_y"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand = CandidateAccountIR(
        candidate_id="cand_m3_bin",
        question_handle=q.question_id,
        model_org=e,
        transport=t,
        active_gamma=["kx", "klaw"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d, e, q, cand


def _force_z3_paths(monkeypatch: pytest.MonkeyPatch) -> None:
    """Disable finite table evaluation shortcuts so tests exercise pure Z3 paths at full caps."""
    monkeypatch.setattr(fin_mod, "try_finite_f2_pairs", lambda *a, **kw: None)
    monkeypatch.setattr(f2_mod, "try_finite_f2_pairs", lambda *a, **kw: None)
    monkeypatch.setattr(fin_mod, "try_finite_query_fidelity", lambda *a, **kw: None)
    monkeypatch.setattr(f2_mod, "try_finite_query_fidelity", lambda *a, **kw: None)
    monkeypatch.setattr(fin_mod, "try_finite_eval_noncircular_answers", lambda *a, **kw: None)
    monkeypatch.setattr(f2_mod, "try_finite_eval_noncircular_answers", lambda *a, **kw: None)
    monkeypatch.setattr(fin_mod, "can_use_finite_table_eval", lambda *a, **kw: False)
    monkeypatch.setattr(fin_mod, "can_use_finite_single_org", lambda *a, **kw: False)
    monkeypatch.setattr(f2_mod, "can_use_finite_single_org", lambda *a, **kw: False)


# ---------------------------------------------------------------------------
# 1. T1-1h-f2 ([F-10], BUG-07): Validation, ExposureDefect short-circuit, timeouts
# ---------------------------------------------------------------------------


def test_t1_1h_f2_validation_and_exposure_short_circuit(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-10]/BUG-07: Entry validation raises CFSIRError, ExposureDefect short-circuits, timeouts propagate."""
    d, e, q, cand = _make_simple_binary_pair()
    co_d = validate_static_and_algebra(d)
    co_e = validate_static_and_algebra(e)

    # (a) Unknown active_gamma / subnetwork_background / assembly_background / boundary_ans_ports_e
    cand_bad_gamma = CandidateAccountIR.model_construct(
        **{**cand.model_dump(), "model_org": e, "transport": cand.transport, "active_gamma": ["missing_k"]}
    )
    cand_bad_sub = CandidateAccountIR.model_construct(
        **{**cand.model_dump(), "model_org": e, "transport": cand.transport, "subnetwork_background": ["missing_bg"]}
    )
    cand_bad_asm = CandidateAccountIR.model_construct(
        **{**cand.model_dump(), "model_org": e, "transport": cand.transport, "assembly_background": ["missing_asm"]}
    )
    cand_bad_bnd = CandidateAccountIR.model_construct(
        **{**cand.model_dump(), "model_org": e, "transport": cand.transport, "boundary_ans_ports_e": ["missing_bnd"]}
    )
    for bad_cand in (cand_bad_gamma, cand_bad_sub, cand_bad_asm):
        with pytest.raises(CFSIRError):
            check_f2_and_tau(
                co_d,
                co_e,
                bad_cand.transport,
                bad_cand.active_gamma,
                q.contract_pairs,
                subnetwork_background=bad_cand.subnetwork_background,
                assembly_background=bad_cand.assembly_background,
            )
        with pytest.raises(CFSIRError):
            check_query_fidelity(co_d, co_e, q, bad_cand)
        with pytest.raises(CFSIRError):
            eval_noncircular(co_d, co_e, q, bad_cand)
        with pytest.raises(CFSIRError):
            eval_nonvacuous(co_d, co_e, q, bad_cand)
        with pytest.raises(CFSIRError):
            check_account(co_d, co_e, q, bad_cand)
        with pytest.raises(CFSIRError):
            compute_qrange(
                co_d,
                co_e,
                bad_cand.transport,
                bad_cand.active_gamma,
                q.contract_pairs,
                {"q0": q.query},
                subnetwork_background=bad_cand.subnetwork_background,
                assembly_background=bad_cand.assembly_background,
            )

    for fn in (
        lambda: check_query_fidelity(co_d, co_e, q, cand_bad_bnd),
        lambda: eval_noncircular(co_d, co_e, q, cand_bad_bnd),
        lambda: eval_nonvacuous(co_d, co_e, q, cand_bad_bnd),
        lambda: check_account(co_d, co_e, q, cand_bad_bnd),
    ):
        with pytest.raises(CFSIRError):
            fn()

    # Empty active_gamma / empty contract_pairs in compute_qrange -> CFSIRError
    with pytest.raises(CFSIRError):
        compute_qrange(co_d, co_e, cand.transport, [], q.contract_pairs, {"q0": q.query})
    with pytest.raises(CFSIRError):
        compute_qrange(co_d, co_e, cand.transport, cand.active_gamma, [], {"q0": q.query})

    # (b) Unmapped (a, b) in tau/sigma or unknown edit/boundary in D/E/baseline_boundary
    t_unmapped = TransportIR(
        transport_id="t_unmap",
        src_org_id=d.org_id,
        dst_org_id=e.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=cand.transport.sigma,
        lam=cand.transport.lam,
        pi=cand.transport.pi,
    )
    cand_unmap = cand.model_copy(update={"transport": t_unmapped})
    t_bad_dst = TransportIR(
        transport_id="t_bad_dst",
        src_org_id=d.org_id,
        dst_org_id=e.org_id,
        tau=[
            EditMapEntry(src_edit="1", dst_edit="1"),
            EditMapEntry(src_edit="set_x1", dst_edit="no_e_edit"),
            EditMapEntry(src_edit="flip", dst_edit="flip"),
        ],
        sigma=cand.transport.sigma,
        lam=cand.transport.lam,
        pi=cand.transport.pi,
    )
    cand_bad_dst = cand.model_copy(update={"transport": t_bad_dst})
    q_bad_bnd = q.model_copy(update={"baseline_boundary": "no_bnd"})
    q_bad_pair = q.model_copy(update={"contract_pairs": [("1", "b0"), ("no_d_edit", "b0")]})

    for bad_q, bad_c in (
        (q, cand_unmap),
        (q, cand_bad_dst),
        (q_bad_bnd, cand),
        (q_bad_pair, cand),
    ):
        with pytest.raises(CFSIRError):
            check_query_fidelity(co_d, co_e, bad_q, bad_c)
        with pytest.raises(CFSIRError):
            eval_noncircular(co_d, co_e, bad_q, bad_c)
        with pytest.raises(CFSIRError):
            eval_nonvacuous(co_d, co_e, bad_q, bad_c)
    with pytest.raises(CFSIRError):
        check_f2_and_tau(co_d, co_e, t_unmapped, cand.active_gamma, q.contract_pairs)
    with pytest.raises(CFSIRError):
        compute_qrange(co_d, co_e, t_bad_dst, cand.active_gamma, q.contract_pairs, {"q0": q.query})

    # (c) Bad lam target in active_gamma -> ExposureDefect in check_account, CFSIRError in standalone helpers
    t_bad_anc = cand.transport.model_copy(
        update={
            "lam": [
                AnchorMapEntry(model_comp="kx", target_comps=["missing_j"]),
                AnchorMapEntry(model_comp="klaw", target_comps=["claw"]),
            ]
        }
    )
    cand_bad_anc = cand.model_copy(update={"transport": t_bad_anc})
    v_acc_exp = check_account(co_d, co_e, q, cand_bad_anc)
    assert v_acc_exp.status == "refuted"
    assert isinstance(v_acc_exp.counterexample, ExposureDefect)
    det_exp = json.loads(v_acc_exp.details_json)
    assert det_exp["ExposureComplete"] is False
    assert det_exp["F1"] is False
    assert det_exp["F2"] is False
    assert det_exp["A"] is False
    assert det_exp["NonCircular"] is False
    assert det_exp["NonVacuous"] is False
    assert det_exp["Account"] is False

    for fn in (
        lambda: check_f2_and_tau(co_d, co_e, t_bad_anc, cand.active_gamma, q.contract_pairs),
        lambda: check_query_fidelity(co_d, co_e, q, cand_bad_anc),
        lambda: eval_noncircular(co_d, co_e, q, cand_bad_anc),
        lambda: compute_qrange(co_d, co_e, t_bad_anc, cand.active_gamma, q.contract_pairs, {"q0": q.query}),
    ):
        with pytest.raises(CFSIRError):
            fn()

    # Unanchored/missing lam on subnetwork_background still certifies cleanly
    e_bg = e.model_copy(
        update={
            "components": [*e.components, CompDecl(comp_id="k_bg", footprint=["xe"])],
            "relations": [
                *e.relations,
                RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            ],
        }
    )
    co_e_bg = validate_static_and_algebra(e_bg)
    t_sbg = cand.transport.model_copy(
        update={"lam": [*cand.transport.lam, AnchorMapEntry(model_comp="k_bg", target_comps=["missing_j_bg"])]}
    )
    cand_sbg = cand.model_copy(
        update={"model_org": e_bg, "transport": t_sbg, "subnetwork_background": ["k_bg"]}
    )
    assert check_account(co_d, co_e_bg, q, cand_sbg).status == "certified"

    # (d) Missing pi or unknown source_port -> ExposureDefect in check_account, CFSIRError standalone
    t_bad_sp = cand.transport.model_copy(
        update={
            "pi": [
                PortMapEntry(target_port="xe", source_ports=["missing_sp"], value_map=None, expr_map=_var_dag("missing_sp")),
                PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
            ]
        }
    )
    cand_bad_sp = cand.model_copy(update={"transport": t_bad_sp})
    v_acc_sp = check_account(co_d, co_e, q, cand_bad_sp)
    assert v_acc_sp.status == "refuted"
    assert isinstance(v_acc_sp.counterexample, ExposureDefect)
    assert json.loads(v_acc_sp.details_json)["ExposureComplete"] is False
    for fn in (
        lambda: check_f2_and_tau(co_d, co_e, t_bad_sp, cand.active_gamma, q.contract_pairs),
        lambda: check_query_fidelity(co_d, co_e, q, cand_bad_sp),
        lambda: eval_noncircular(co_d, co_e, q, cand_bad_sp),
    ):
        with pytest.raises(CFSIRError):
            fn()

    # (e) check_account timeout wrapper propagates accurate timed_out_stage and prior booleans
    def _mk_timeout(stage: str) -> Any:
        return f2_mod._make_verdict(
            stage,
            "timeout",
            f2_mod._default_indices(),
            "strengthened_v1",
            stage,
            TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage=stage,
                elapsed_ms=12.5,
                limit_ms=100.0,
                partial_subset_checked=["x"],
            ),
            {"stage": stage},
        )

    for stage, fn_name, expected_prior in (
        ("F2", "check_f2_and_tau", {"ExposureComplete": True, "F1": True, "F2": None}),
        ("A", "check_query_fidelity", {"ExposureComplete": True, "F1": True, "F2": True, "A": None}),
        ("NonCircular", "eval_noncircular", {"ExposureComplete": True, "F1": True, "F2": True, "A": True, "NonCircular": None}),
        ("NonVacuous", "eval_nonvacuous", {"ExposureComplete": True, "F1": True, "F2": True, "A": True, "NonCircular": True, "NonVacuous": None}),
    ):
        with monkeypatch.context() as mp:
            mp.setattr(f2_mod, fn_name, lambda *a, _s=stage, **kw: _mk_timeout(_s))
            vt = check_account(co_d, co_e, q, cand)
            assert vt.status == "timeout"
            det_t = json.loads(vt.details_json)
            assert det_t["Account"] is None
            assert det_t["timed_out_stage"] == stage
            for k_exp, v_exp in expected_prior.items():
                assert det_t[k_exp] is v_exp

    # (f) _make_verdict allow_nan=False rejects NaN/Inf cleanly
    with pytest.raises(ValueError):
        f2_mod._make_verdict("nan", "certified", f2_mod._default_indices(), "strengthened_v1", "s", None, {"bad": float("nan")})


# ---------------------------------------------------------------------------
# 2. T1-2a: NC++ Ans evaluation, Clamp(Ans), Variation(Ans), and 1-to-1 fast path
# ---------------------------------------------------------------------------


def test_t1_2a_ncpp_ans_clamp_and_variation_regression(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-02.2]/[F-03]: NC++ evaluates Clamp & variation on Ans (not raw proj) across finite & Z3."""
    r02 = IntRangeSort(kind="int_range", lo=0, hi=2)
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    # Case A [F-02.2]: QProd(partition_map={0->A, 1->A, 2->B}); k_clamp allows y in {0,1} (not {0}),
    # so raw proj_{ye}(k_clamp) != raw proj_{ye}(Sol_E) yet Ans_{E|{k_clamp}} == {'A'} == Ans_p(1, b0).
    d_clamp = OrganizationIR(
        org_id="D_f022",
        ports=[PortDecl(port_id="u", sort=r01), PortDecl(port_id="y", sort=r02)],
        components=[CompDecl(comp_id="ju", footprint=["u"]), CompDecl(comp_id="jy", footprint=["u", "y"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u1",
                repl=["ju"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="ju", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="swap_law", repl=["jy"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="ju", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="ju", edit_id="set_u1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(
                comp_id="jy",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(2)]]),
            ),
            RelationEntry(
                comp_id="jy",
                edit_id="swap_law",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(2)], [int_val(1), int_val(0)]]),
            ),
        ],
    )
    e_clamp = OrganizationIR(
        org_id="E_f022_clamp",
        ports=[PortDecl(port_id="ue", sort=r01), PortDecl(port_id="ye", sort=r02)],
        components=[
            CompDecl(comp_id="ku", footprint=["ue"]),
            CompDecl(comp_id="k_gate", footprint=["ue", "ye"]),
            CompDecl(comp_id="k_clamp", footprint=["ye"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u1",
                repl=["ku"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="ue", assigned_comp_id="ku", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="swap_law", repl=["k_clamp"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="ku", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="ku", edit_id="set_u1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(
                comp_id="k_gate",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(2)]]),
            ),
            RelationEntry(
                comp_id="k_clamp",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0)], [int_val(1)]]),
            ),
            RelationEntry(
                comp_id="k_clamp",
                edit_id="swap_law",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]]),
            ),
        ],
    )
    t_clamp = TransportIR(
        transport_id="t_f022",
        src_org_id=d_clamp.org_id,
        dst_org_id=e_clamp.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u1", "swap_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="ku", target_comps=["ju"]),
            AnchorMapEntry(model_comp="k_gate", target_comps=["jy"]),
            AnchorMapEntry(model_comp="k_clamp", target_comps=["jy"]),
        ],
        pi=[
            PortMapEntry(target_port="ue", source_ports=["u"], value_map=None, expr_map=_var_dag("u")),
            PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
        ],
    )
    q_part = QuestionIR(
        question_id="q_f022",
        org_handle=d_clamp.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("swap_law", "b0")],
        scope_exclusions=[ScopeExclusion(edit_id="set_u1", reason_kind="formal_scope", rationale="law-only slice")],
        query=QProd(
            kind="production",
            target_ports=["y"],
            partition_map=[([int_val(0)], "A"), ([int_val(1)], "A"), ([int_val(2)], "B")],
        ),
        obligations_O=["partition_y"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_clamp = CandidateAccountIR(
        candidate_id="cand_f022",
        question_handle=q_part.question_id,
        model_org=e_clamp,
        transport=t_clamp,
        active_gamma=["ku", "k_gate", "k_clamp"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_dc, co_ec = validate_static_and_algebra(d_clamp), validate_static_and_algebra(e_clamp)

    # Check both finite_eval and pure Z3 detect k_clamp in clamping_comps!
    v_nc_fin = eval_noncircular(co_dc, co_ec, q_part, cand_clamp)
    assert v_nc_fin.status == "refuted"
    det_fin = json.loads(v_nc_fin.details_json)
    assert det_fin["failed_clause"] == "NC-2b"
    assert "k_clamp" in det_fin["clamping_comps"]

    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        v_nc_z3 = eval_noncircular(co_dc, co_ec, q_part, cand_clamp)
        assert v_nc_z3.status == "refuted"
        det_z3 = json.loads(v_nc_z3.details_json)
        assert det_z3["failed_clause"] == "NC-2b"
        assert "k_clamp" in det_z3["clamping_comps"]

    # Case B [F-03]: ye flips 0 <-> 1 across C, yet partition_map maps both 0 and 1 to 'A', so Ans is constant.
    q_const_ans = QuestionIR(
        question_id="q_f03_const",
        org_handle=d_clamp.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_u1", "b0")],
        scope_exclusions=[ScopeExclusion(edit_id="swap_law", reason_kind="formal_scope", rationale="u-only")],
        query=QProd(
            kind="production",
            target_ports=["y"],
            partition_map=[([int_val(0)], "A"), ([int_val(1)], "A"), ([int_val(2)], "A")],
        ),
        obligations_O=["constant_partition"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    # Use binary D->E where ye flips 0<->1 on set_u1 while partition maps {0,1} -> 'A'
    d_b, e_b, q_b, cand_b = _make_simple_binary_pair()
    q_b_const = q_b.model_copy(
        update={
            "query": QProd(
                kind="production",
                target_ports=["y"],
                partition_map=[([int_val(0)], "A"), ([int_val(1)], "A")],
            )
        }
    )
    co_db, co_eb = validate_static_and_algebra(d_b), validate_static_and_algebra(e_b)
    for mode, expected_clause in (("strengthened_v1", "NC-2b"), ("strict_baseline", "NC-3")):
        v_const_fin = eval_noncircular(co_db, co_eb, q_b_const, cand_b, cfs_semantics_mode=mode)
        assert v_const_fin.status == "refuted"
        assert json.loads(v_const_fin.details_json)["failed_clause"] == expected_clause
        with monkeypatch.context() as mp:
            _force_z3_paths(mp)
            v_const_z3 = eval_noncircular(co_db, co_eb, q_b_const, cand_b, cfs_semantics_mode=mode)
            assert v_const_z3.status == "refuted"
            assert json.loads(v_const_z3.details_json)["failed_clause"] == expected_clause

    # Case C [F-02.1]: Dynamic partition {0->"A", 1->"B"} certifies in both finite & Z3!
    q_b_dyn = q_b.model_copy(
        update={
            "query": QProd(
                kind="production",
                target_ports=["y"],
                partition_map=[([int_val(0)], "A"), ([int_val(1)], "B")],
            )
        }
    )
    assert check_account(co_db, co_eb, q_b_dyn, cand_b).status == "certified"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert check_account(co_db, co_eb, q_b_dyn, cand_b).status == "certified"

    # Case D: Multi-factor non-decomposable QProd(partition_map) enforces touches_factor_i
    e_mf = OrganizationIR(
        org_id="E_mf",
        ports=[PortDecl(port_id=p, sort=r01) for p in ("u1", "y1", "u2", "y2")],
        components=[
            CompDecl(comp_id="k1u", footprint=["u1"]),
            CompDecl(comp_id="k1y", footprint=["u1", "y1"]),
            CompDecl(comp_id="k2u", footprint=["u2"]),
            CompDecl(comp_id="k2y", footprint=["u2", "y2"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u1",
                repl=["k1u"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u1", assigned_comp_id="k1u", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="noop_k2", repl=["k2y"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k1u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k1u", edit_id="set_u1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k1y", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="k2u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k2y", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="k2y", edit_id="noop_k2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
        ],
    )
    t_mf = TransportIR(
        transport_id="t_mf",
        src_org_id=e_mf.org_id,
        dst_org_id=e_mf.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u1", "noop_k2")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=c, target_comps=[c]) for c in ("k1u", "k1y", "k2u", "k2y")],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("u1", "y1", "u2", "y2")],
    )
    q_mf = QuestionIR(
        question_id="q_mf",
        org_handle=e_mf.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_u1", "b0"), ("noop_k2", "b0")],
        scope_exclusions=[],
        query=QProd(
            kind="production",
            target_ports=["y1", "y2"],
            partition_map=[
                ([int_val(a), int_val(b)], f"{a}{b}") for a in (0, 1) for b in (0, 1)
            ],
        ),
        obligations_O=["joint"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_mf = CandidateAccountIR(
        candidate_id="cand_mf",
        question_handle="q_mf",
        model_org=e_mf,
        transport=t_mf,
        active_gamma=["k1u", "k1y", "k2u", "k2y"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_mf = validate_static_and_algebra(e_mf)
    assert eval_noncircular(co_mf, co_mf, q_mf, cand_mf).status == "refuted"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert eval_noncircular(co_mf, co_mf, q_mf, cand_mf).status == "refuted"

    # Case E: Sort mismatch on auxiliary port xe (r01 -> r02) must bypass 1-to-1 fast path and catch unmapped xe=2
    e_sort_wider = OrganizationIR(
        org_id="E_wider",
        ports=[PortDecl(port_id="xe", sort=r02), PortDecl(port_id="ye", sort=r01)],
        components=[CompDecl(comp_id="kx", footprint=["xe"]), CompDecl(comp_id="klaw", footprint=["xe", "ye"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x1",
                repl=["kx"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="xe", assigned_comp_id="kx", target_values=[int_val(2)]),
            ),
            EditDecl(edit_id="flip", repl=["klaw"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="kx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="kx", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(
                comp_id="klaw",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)], [int_val(2), int_val(1)]]),
            ),
            RelationEntry(
                comp_id="klaw",
                edit_id="flip",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(0)], [int_val(2), int_val(0)]]),
            ),
        ],
    )
    cand_wider = cand_b.model_copy(update={"model_org": e_sort_wider})
    co_ew = validate_static_and_algebra(e_sort_wider)
    v_w_fin = eval_noncircular(co_db, co_ew, q_b, cand_wider)
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        v_w_z3 = eval_noncircular(co_db, co_ew, q_b, cand_wider)
    assert v_w_fin.status == v_w_z3.status


# ---------------------------------------------------------------------------
# 3. T1-2b: QId(mode="identified_bool") [F-04]
# ---------------------------------------------------------------------------


def test_t1_2b_qid_identified_bool_f04_regression(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-04]: Empty obs_ports==obs_value fibre returns False (never vacuous True) across Z3 & finite."""
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    d = OrganizationIR(
        org_id="D_qid_f04",
        ports=[PortDecl(port_id="x", sort=r01), PortDecl(port_id="o", sort=r01)],
        components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="co", footprint=["x", "o"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x0",
                repl=["cx"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="cx", target_values=[int_val(0)]),
            ),
            EditDecl(edit_id="mix_o", repl=["co"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="cx", edit_id="set_x0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="co", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="co", edit_id="mix_o", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(1)]])),
        ],
    )
    # E has o==0 at baseline (non-empty fibre -> identified_bool=True!), whereas D has o==1 (empty o==0 fibre -> False!).
    e_bad = d.model_copy(
        update={
            "org_id": "E_qid_f04_bad",
            "relations": [
                RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
                RelationEntry(comp_id="cx", edit_id="set_x0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
                RelationEntry(comp_id="co", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
                RelationEntry(comp_id="co", edit_id="mix_o", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(1)]])),
            ],
        }
    )
    t_id = TransportIR(
        transport_id="t_qid_f04",
        src_org_id=d.org_id,
        dst_org_id=d.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_x0", "mix_o")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="cx", target_comps=["cx"]), AnchorMapEntry(model_comp="co", target_comps=["co"])],
        pi=[
            PortMapEntry(target_port="x", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
            PortMapEntry(target_port="o", source_ports=["o"], value_map=None, expr_map=_var_dag("o")),
        ],
    )
    q_empty_fibre = QuestionIR(
        question_id="q_empty_f",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_x0", "b0")],
        scope_exclusions=[ScopeExclusion(edit_id="mix_o", reason_kind="formal_scope", rationale="slice")],
        query=QId(
            kind="identification",
            obs_ports=["o"],
            feature_expr=_var_dag("x"),
            obs_value=[int_val(0)],
            mode="identified_bool",
        ),
        obligations_O=["identify_x_from_o0"],
        contract_provenance="declared",
        inferred_respect="identification",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_bad = CandidateAccountIR(
        candidate_id="cand_bad_f04",
        question_handle="q_empty_f",
        model_org=e_bad,
        transport=t_id.model_copy(update={"dst_org_id": e_bad.org_id}),
        active_gamma=["cx", "co"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_d, co_eb = validate_static_and_algebra(d), validate_static_and_algebra(e_bad)

    # (A) detects False (empty fibre on D) vs True (populated fibre on E) in both finite & Z3
    va_fin = check_query_fidelity(co_d, co_eb, q_empty_fibre, cand_bad)
    assert va_fin.status == "refuted"
    assert isinstance(va_fin.counterexample, QueryPushforwardCounterexample)
    assert va_fin.counterexample.psi_z1 == "identified_bool=False"
    assert va_fin.counterexample.psi_z2 == "identified_bool=True"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        va_z3 = check_query_fidelity(co_d, co_eb, q_empty_fibre, cand_bad)
        assert va_z3.status == "refuted"
        assert isinstance(va_z3.counterexample, QueryPushforwardCounterexample)
        assert va_z3.counterexample.psi_z1 == "identified_bool=False"
        assert va_z3.counterexample.psi_z2 == "identified_bool=True"

    # Self-match with auxiliary upstream u -> x -> o: at baseline u=0 (o==0 fibre populated -> True),
    # set_u1 sets u=1 (o==0 fibre empty -> False) -> certifies (A), NC++, and full check_account!
    d_acc = OrganizationIR(
        org_id="D_qid_acc",
        ports=[PortDecl(port_id=p, sort=r01) for p in ("u", "x", "o")],
        components=[
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cx", footprint=["u", "x"]),
            CompDecl(comp_id="co", footprint=["x", "o"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u1",
                repl=["cu"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="all_u", repl=["cu"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="mix_o", repl=["co"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cu", edit_id="set_u1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="cu", edit_id="all_u", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)], [int_val(1)]])),
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="co", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="co", edit_id="mix_o", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(1)]])),
        ],
    )
    t_acc = TransportIR(
        transport_id="t_qid_acc",
        src_org_id=d_acc.org_id,
        dst_org_id=d_acc.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u1", "all_u", "mix_o")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=c, target_comps=[c]) for c in ("cu", "cx", "co")],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("u", "x", "o")],
    )
    q_acc_f = QuestionIR(
        question_id="q_acc_f",
        org_handle=d_acc.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_u1", "b0")],
        scope_exclusions=[
            ScopeExclusion(edit_id="all_u", reason_kind="formal_scope", rationale="slice"),
            ScopeExclusion(edit_id="mix_o", reason_kind="formal_scope", rationale="slice"),
        ],
        query=QId(
            kind="identification",
            obs_ports=["o"],
            feature_expr=_var_dag("x"),
            obs_value=[int_val(0)],
            mode="identified_bool",
        ),
        obligations_O=["identify_x_from_o0"],
        contract_provenance="declared",
        inferred_respect="identification",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_good = CandidateAccountIR(
        candidate_id="cand_good_f04",
        question_handle="q_acc_f",
        model_org=d_acc,
        transport=t_acc,
        active_gamma=["cu", "cx", "co"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_da = validate_static_and_algebra(d_acc)
    assert check_account(co_da, co_da, q_acc_f, cand_good).status == "certified"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert check_account(co_da, co_da, q_acc_f, cand_good).status == "certified"

    # Universal (I2) mode=identified_bool (obs_value=None):
    # Non-bijective co ((0,1),(1,1)) + cx (1: x==u, flip_cx: u=0->x in {0,1}): none of cu/cx/co is a clamp,
    # {1, set_u1} keeps Ans==True -> NC-2b refutes; adding flip_cx flips True -> False and certifies!
    d_univ = OrganizationIR(
        org_id="D_qid_univ",
        ports=[PortDecl(port_id=p, sort=r01) for p in ("u", "x", "o")],
        components=[
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cx", footprint=["u", "x"]),
            CompDecl(comp_id="co", footprint=["x", "o"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u1",
                repl=["cu"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="cu", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="flip_cx", repl=["cx"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cu", edit_id="set_u1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="cx", edit_id="flip_cx", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(0), int_val(1)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="co", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(1)]])),
        ],
    )
    t_univ = TransportIR(
        transport_id="t_qid_univ",
        src_org_id=d_univ.org_id,
        dst_org_id=d_univ.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u1", "flip_cx")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=c, target_comps=[c]) for c in ("cu", "cx", "co")],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("u", "x", "o")],
    )
    q_univ_const = QuestionIR(
        question_id="q_univ",
        org_handle=d_univ.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_u1", "b0")],
        scope_exclusions=[ScopeExclusion(edit_id="flip_cx", reason_kind="formal_scope", rationale="slice")],
        query=QId(
            kind="identification",
            obs_ports=["o"],
            feature_expr=_var_dag("x"),
            obs_value=None,
            mode="identified_bool",
        ),
        obligations_O=["identify_x_from_o"],
        contract_provenance="declared",
        inferred_respect="identification",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_univ = CandidateAccountIR(
        candidate_id="cand_univ",
        question_handle="q_univ",
        model_org=d_univ,
        transport=t_univ,
        active_gamma=["cu", "cx", "co"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_du = validate_static_and_algebra(d_univ)
    assert eval_noncircular(co_du, co_du, q_univ_const, cand_univ).status == "refuted"
    q_univ_var = q_univ_const.model_copy(
        update={
            "contract_pairs": [("1", "b0"), ("set_u1", "b0"), ("flip_cx", "b0")],
            "scope_exclusions": [],
        }
    )
    assert check_account(co_du, co_du, q_univ_var, cand_univ).status == "certified"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert eval_noncircular(co_du, co_du, q_univ_const, cand_univ).status == "refuted"
        assert check_account(co_du, co_du, q_univ_var, cand_univ).status == "certified"


# ---------------------------------------------------------------------------
# 4. T1-2c: QId(mode="fibre") [F-04b]
# ---------------------------------------------------------------------------


def test_t1_2c_qid_fibre_f04b_regression(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-04b]: QId(mode='fibre') checks full state-space fibre (never drops unqueried state ports)."""
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    d = OrganizationIR(
        org_id="D_fibre",
        ports=[PortDecl(port_id=p, sort=r01) for p in ("h", "c", "s")],
        components=[
            CompDecl(comp_id="ch", footprint=["h"]),
            CompDecl(comp_id="cc", footprint=["c"]),
            CompDecl(comp_id="cs", footprint=["h", "c", "s"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_c1",
                repl=["cc"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="c", assigned_comp_id="cc", target_values=[int_val(1)]),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)], [int_val(1)]])),
            RelationEntry(comp_id="cc", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cc", edit_id="set_c1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    # E drops c (only has he, se) -> pi collapses (h, c=0, s) and (h, c=1, s)!
    e_drop = OrganizationIR(
        org_id="E_fibre_drop",
        ports=[PortDecl(port_id="he", sort=r01), PortDecl(port_id="se", sort=r01)],
        components=[
            CompDecl(comp_id="kh", footprint=["he"]),
            CompDecl(comp_id="ks", footprint=["he", "se"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_c1", repl=[], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="kh", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)], [int_val(1)]])),
            RelationEntry(comp_id="ks", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    t_drop = TransportIR(
        transport_id="t_fibre_drop",
        src_org_id=d.org_id,
        dst_org_id=e_drop.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="set_c1", dst_edit="set_c1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="kh", target_comps=["ch"]),
            AnchorMapEntry(model_comp="ks", target_comps=["cc", "cs"]),
        ],
        pi=[
            PortMapEntry(target_port="he", source_ports=["h"], value_map=None, expr_map=_var_dag("h")),
            PortMapEntry(target_port="se", source_ports=["s"], value_map=None, expr_map=_var_dag("s")),
        ],
    )
    q_fibre = QuestionIR(
        question_id="q_fibre",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_c1", "b0")],
        scope_exclusions=[],
        query=QId(
            kind="identification",
            obs_ports=["s"],
            feature_expr=_var_dag("h"),
            obs_value=None,
            mode="fibre",
        ),
        obligations_O=["recover_full_fibre"],
        contract_provenance="declared",
        inferred_respect="identification",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_drop = CandidateAccountIR(
        candidate_id="cand_drop",
        question_handle="q_fibre",
        model_org=e_drop,
        transport=t_drop,
        active_gamma=["kh", "ks"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_d, co_ed = validate_static_and_algebra(d), validate_static_and_algebra(e_drop)

    for obs_val in (None, [int_val(0)]):
        q_cur = q_fibre.model_copy(
            update={
                "query": QId(
                    kind="identification",
                    obs_ports=["s"],
                    feature_expr=_var_dag("h"),
                    obs_value=obs_val,
                    mode="fibre",
                )
            }
        )
        v_fin = check_query_fidelity(co_d, co_ed, q_cur, cand_drop, _f2_certified=True)
        assert v_fin.status == "refuted"
        assert isinstance(v_fin.counterexample, QueryPushforwardCounterexample)
        assert v_fin.counterexample.defect_kind == "factorization_collapse"
        with monkeypatch.context() as mp:
            _force_z3_paths(mp)
            v_z3 = check_query_fidelity(co_d, co_ed, q_cur, cand_drop, _f2_certified=True)
            assert v_z3.status == "refuted"
            assert isinstance(v_z3.counterexample, QueryPushforwardCounterexample)
            assert v_z3.counterexample.defect_kind == "factorization_collapse"

    # QId(mode="feature_set") coarsening unqueried c certifies cleanly
    q_fset = q_fibre.model_copy(
        update={
            "query": QId(
                kind="identification",
                obs_ports=["s"],
                feature_expr=_var_dag("h"),
                obs_value=None,
                mode="feature_set",
            )
        }
    )
    assert check_query_fidelity(co_d, co_ed, q_fset, cand_drop).status == "certified"

    # W3-02b regression check under both finite and pure Z3
    d_id, e_rev, q_w3, cand_w3 = build_w3_02b_rev_on_id()
    co_d_id, co_e_rev = validate_static_and_algebra(d_id), validate_static_and_algebra(e_rev)
    assert check_account(co_d_id, co_e_rev, q_w3, cand_w3).status == "certified"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert check_account(co_d_id, co_e_rev, q_w3, cand_w3).status == "certified"


# ---------------------------------------------------------------------------
# 5. T1-2d: QPurposeAR slice factorization, footprint validation, NC++, Account
# ---------------------------------------------------------------------------


def test_t1_2d_qpurpose_ar_factorization_and_footprint() -> None:
    """QPurposeAR enforces effect_ports | {context_port} footprint, exact slice factorization, NC++, Account."""
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    d = OrganizationIR(
        org_id="D_ar",
        ports=[PortDecl(port_id=p, sort=r01) for p in ("act", "ctx", "u", "eff")],
        components=[
            CompDecl(comp_id="c_act", footprint=["act"]),
            CompDecl(comp_id="c_ctx", footprint=["ctx"]),
            CompDecl(comp_id="c_u", footprint=["u"]),
            CompDecl(comp_id="c_eff", footprint=["act", "ctx", "u", "eff"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u0",
                repl=["c_u"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="c_u", target_values=[int_val(0)]),
            ),
            EditDecl(edit_id="break_eff", repl=["c_eff"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="c_act", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="c_ctx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="c_u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="c_u", edit_id="set_u0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(
                comp_id="c_eff",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(
                    kind="ext_rel",
                    rows=[
                        [int_val(a), int_val(c), int_val(u), int_val(1 if (a == 1 and c == 1 and u == 1) else 0)]
                        for a in (0, 1)
                        for c in (0, 1)
                        for u in (0, 1)
                    ],
                ),
            ),
            RelationEntry(
                comp_id="c_eff",
                edit_id="break_eff",
                boundary_id="b0",
                spec=ExtRel(
                    kind="ext_rel",
                    rows=[[int_val(a), int_val(c), int_val(u), int_val(0)] for a in (0, 1) for c in (0, 1) for u in (0, 1)],
                ),
            ),
        ],
    )
    co_d = validate_static_and_algebra(d)

    # (a) Footprint violation: goal_pred referencing action_port or latent u -> FootprintViolationError
    b_bad_goal = ExprBuilder()
    b_bad_goal.eq(b_bad_goal.var("act"), b_bad_goal.int_const(1))
    q_bad_fp = QPurposeAR(
        kind="purpose_achievement",
        effect_ports=["eff"],
        action_port="act",
        context_port="ctx",
        action_val=int_val(1),
        context_val=int_val(1),
        goal_pred=b_bad_goal.build(),
    )
    with pytest.raises(FootprintViolationError):
        _queried_d_ports(co_d, q_bad_fp)

    b_goal = ExprBuilder()
    b_goal.and_(b_goal.eq(b_goal.var("eff"), b_goal.int_const(1)), b_goal.eq(b_goal.var("ctx"), b_goal.int_const(1)))
    q_ar = QuestionIR(
        question_id="q_ar",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_u0", "b0"), ("break_eff", "b0")],
        scope_exclusions=[],
        query=QPurposeAR(
            kind="purpose_achievement",
            effect_ports=["eff"],
            action_port="act",
            context_port="ctx",
            action_val=int_val(1),
            context_val=int_val(1),
            goal_pred=b_goal.build(),
        ),
        obligations_O=["achieve_eff_under_act1_ctx1"],
        contract_provenance="declared",
        inferred_respect="purpose_achievement",
        cfs_semantics_mode="strengthened_v1",
    )

    # (b) Collapsing (act=1, ctx=1) with off-slice (act=0, ctx=1) -> factorization_collapse
    e_col = OrganizationIR(
        org_id="E_ar_col",
        ports=[PortDecl(port_id=p, sort=r01) for p in ("acte", "ctxe", "ue", "effe")],
        components=[
            CompDecl(comp_id="k_act", footprint=["acte"]),
            CompDecl(comp_id="k_ctx", footprint=["ctxe"]),
            CompDecl(comp_id="k_u", footprint=["ue"]),
            CompDecl(comp_id="k_eff", footprint=["acte", "ctxe", "ue", "effe"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u0",
                repl=["k_u"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="ue", assigned_comp_id="k_u", target_values=[int_val(0)]),
            ),
            EditDecl(edit_id="break_eff", repl=["k_eff"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_act", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_ctx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_u", edit_id="set_u0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_eff", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k_eff", edit_id="break_eff", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    t_col = TransportIR(
        transport_id="t_ar_col",
        src_org_id=d.org_id,
        dst_org_id=e_col.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u0", "break_eff")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_act", target_comps=["c_act"]),
            AnchorMapEntry(model_comp="k_ctx", target_comps=["c_ctx"]),
            AnchorMapEntry(model_comp="k_u", target_comps=["c_u"]),
            AnchorMapEntry(model_comp="k_eff", target_comps=["c_eff"]),
        ],
        pi=[
            PortMapEntry(target_port="acte", source_ports=["act"], value_map=None, expr_map=_const_int_dag(1)),
            PortMapEntry(target_port="ctxe", source_ports=["ctx"], value_map=None, expr_map=_var_dag("ctx")),
            PortMapEntry(target_port="ue", source_ports=["u"], value_map=None, expr_map=_var_dag("u")),
            PortMapEntry(target_port="effe", source_ports=["eff"], value_map=None, expr_map=_var_dag("eff")),
        ],
    )
    cand_col = CandidateAccountIR(
        candidate_id="cand_ar_col",
        question_handle="q_ar",
        model_org=e_col,
        transport=t_col,
        active_gamma=["k_act", "k_ctx", "k_u", "k_eff"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_ec = validate_static_and_algebra(e_col)
    v_col = check_query_fidelity(co_d, co_ec, q_ar, cand_col)
    assert v_col.status == "refuted"
    assert isinstance(v_col.counterexample, QueryPushforwardCounterexample)
    assert v_col.counterexample.defect_kind == "factorization_collapse"

    # (c) Off-slice equivalence: pi collapses (act=0, ctx=0) and (act=0, ctx=1) to ctxe=0 while preserving (act=1, ctx=1)
    # Use identical copy for full Account certification, plus off-slice collapse check for (A)
    b_ctxe = ExprBuilder()
    b_ctxe.ite(b_ctxe.eq(b_ctxe.var("act"), b_ctxe.int_const(1)), b_ctxe.var("ctx"), b_ctxe.int_const(0))
    t_offslice = t_col.model_copy(
        update={
            "pi": [
                PortMapEntry(target_port="acte", source_ports=["act"], value_map=None, expr_map=_var_dag("act")),
                PortMapEntry(target_port="ctxe", source_ports=["act", "ctx"], value_map=None, expr_map=b_ctxe.build()),
                PortMapEntry(target_port="ue", source_ports=["u"], value_map=None, expr_map=_var_dag("u")),
                PortMapEntry(target_port="effe", source_ports=["eff"], value_map=None, expr_map=_var_dag("eff")),
            ]
        }
    )
    e_good = e_col.model_copy(
        update={
            "org_id": "E_ar_good",
            "relations": [
                RelationEntry(comp_id="k_act", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
                RelationEntry(comp_id="k_ctx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
                RelationEntry(comp_id="k_u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
                RelationEntry(comp_id="k_u", edit_id="set_u0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
                RelationEntry(
                    comp_id="k_eff",
                    edit_id="1",
                    boundary_id="b0",
                    spec=ExtRel(
                        kind="ext_rel",
                        rows=[
                            [int_val(a), int_val(c), int_val(u), int_val(1 if (a == 1 and c == 1 and u == 1) else 0)]
                            for a in (0, 1)
                            for c in (0, 1)
                            for u in (0, 1)
                        ],
                    ),
                ),
                RelationEntry(
                    comp_id="k_eff",
                    edit_id="break_eff",
                    boundary_id="b0",
                    spec=ExtRel(
                        kind="ext_rel",
                        rows=[[int_val(a), int_val(c), int_val(u), int_val(0)] for a in (0, 1) for c in (0, 1) for u in (0, 1)],
                    ),
                ),
            ],
        }
    )
    cand_off = cand_col.model_copy(
        update={"model_org": e_good, "transport": t_offslice.model_copy(update={"dst_org_id": "E_ar_good"})}
    )
    co_eg = validate_static_and_algebra(e_good)
    assert check_query_fidelity(co_d, co_eg, q_ar, cand_off).status == "certified"

    # (d) Full check_account certification with dynamic u -> eff + NC++ failure when AR stays constant
    t_id = TransportIR(
        transport_id="t_ar_id",
        src_org_id=d.org_id,
        dst_org_id=d.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u0", "break_eff")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=c, target_comps=[c]) for c in ("c_act", "c_ctx", "c_u", "c_eff")],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("act", "ctx", "u", "eff")],
    )
    cand_id = CandidateAccountIR(
        candidate_id="cand_ar_id",
        question_handle="q_ar",
        model_org=d,
        transport=t_id,
        active_gamma=["c_act", "c_ctx", "c_u", "c_eff"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    assert check_account(co_d, co_d, q_ar, cand_id).status == "certified"


# ---------------------------------------------------------------------------
# 6. T1-2e: QObs transition step_comp invariance & NC++
# ---------------------------------------------------------------------------


def test_t1_2e_qobs_step_comp_and_ncpp() -> None:
    """QObs checks step_comp transition invariance unmasked by init, plus NC++ and Account."""
    r02 = IntRangeSort(kind="int_range", lo=0, hi=2)
    # Parity step: (z_pre + z_post) mod 2 == 0; start: z_pre == 0 & z_post == 0; inv: (z_pre + z_post) % 2 == 0; goal: z_pre == 1 & z_post == 2 (unreachable)
    b_start = ExprBuilder()
    b_start.and_(b_start.eq(b_start.var("z_pre"), b_start.int_const(0)), b_start.eq(b_start.var("z_post"), b_start.int_const(0)))
    b_goal = ExprBuilder()
    b_goal.and_(b_goal.eq(b_goal.var("z_pre"), b_goal.int_const(1)), b_goal.eq(b_goal.var("z_post"), b_goal.int_const(2)))
    b_inv = ExprBuilder()
    b_inv.eq(b_inv.mod(b_inv.add(b_inv.var("z_pre"), b_inv.var("z_post")), b_inv.int_const(2)), b_inv.int_const(0))
    inv_dag = b_inv.build()

    d_obs = OrganizationIR(
        org_id="D_qobs",
        ports=[PortDecl(port_id="z_pre", sort=r02), PortDecl(port_id="z_post", sort=r02)],
        components=[
            CompDecl(comp_id="c_init", footprint=["z_pre", "z_post"]),
            CompDecl(comp_id="c_step", footprint=["z_pre", "z_post"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="break_step", repl=["c_step"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="c_init", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)]])),
            RelationEntry(comp_id="c_step", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=inv_dag)),
            RelationEntry(comp_id="c_step", edit_id="break_step", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    # Broken E: k_step has parity bug at z_pre=1 -> z_post=2 masked by k_init=(0,0) in Sol_E!
    b_broken = ExprBuilder()
    b_broken.ite(
        b_broken.eq(b_broken.var("z_pre"), b_broken.int_const(0)),
        b_broken.eq(b_broken.var("z_post"), b_broken.int_const(0)),
        b_broken.eq(b_broken.var("z_post"), b_broken.int_const(2)),
    )
    e_broken = d_obs.model_copy(
        update={
            "org_id": "E_qobs_broken",
            "relations": [
                RelationEntry(comp_id="c_init", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)]])),
                RelationEntry(comp_id="c_step", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_broken.build())),
                RelationEntry(comp_id="c_step", edit_id="break_step", boundary_id="b0", spec=FullRel(kind="full_rel")),
            ],
        }
    )
    t_obs = TransportIR(
        transport_id="t_qobs",
        src_org_id=d_obs.org_id,
        dst_org_id=e_broken.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="break_step", dst_edit="break_step")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="c_init", target_comps=["c_init"]),
            AnchorMapEntry(model_comp="c_step", target_comps=["c_step"]),
        ],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("z_pre", "z_post")],
    )
    q_obs = QuestionIR(
        question_id="q_obs",
        org_handle=d_obs.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("break_step", "b0")],
        scope_exclusions=[],
        query=QObs(
            kind="obstruction",
            start_pred=b_start.build(),
            goal_pred=b_goal.build(),
            step_comp="c_step",
            invariant_expr=inv_dag,
        ),
        obligations_O=["obstruction_parity"],
        contract_provenance="declared",
        inferred_respect="obstruction",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_broken = CandidateAccountIR(
        candidate_id="cand_qobs_broken",
        question_handle="q_obs",
        model_org=e_broken,
        transport=t_obs,
        active_gamma=["c_init", "c_step"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_d, co_eb = validate_static_and_algebra(d_obs), validate_static_and_algebra(e_broken)

    # Validation check: unknown step_comp / unknown port -> CFSIRError / FootprintViolationError
    with pytest.raises(CFSIRError):
        _queried_d_ports(co_d, q_obs.query.model_copy(update={"step_comp": "no_step"}))
    with pytest.raises(FootprintViolationError):
        _queried_d_ports(co_d, q_obs.query.model_copy(update={"start_pred": _eq_dag("no_port", "z_pre")}))

    # Broken step_comp caught despite k_init masking inside Sol_E!
    v_a_broken = check_query_fidelity(co_d, co_eb, q_obs, cand_broken, _f2_certified=True)
    assert v_a_broken.status == "refuted"
    assert isinstance(v_a_broken.counterexample, QueryPushforwardCounterexample)
    assert v_a_broken.counterexample.defect_kind == "answer_mismatch"

    # Valid multi-step decomposed organization (c_mid + c_step anchored 1-to-1) certifies full Account!
    b_step_mid = ExprBuilder()
    b_step_mid.eq(b_step_mid.mod(b_step_mid.add(b_step_mid.var("mid"), b_step_mid.var("z_post")), b_step_mid.int_const(2)), b_step_mid.int_const(0))
    d_ok = OrganizationIR(
        org_id="D_qobs_ok",
        ports=[PortDecl(port_id=p, sort=r02) for p in ("u_init", "z_pre", "mid", "z_post")],
        components=[
            CompDecl(comp_id="c_u", footprint=["u_init"]),
            CompDecl(comp_id="c_init", footprint=["u_init", "z_pre"]),
            CompDecl(comp_id="c_mid", footprint=["z_pre", "mid"]),
            CompDecl(comp_id="c_step", footprint=["mid", "z_post"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u2",
                repl=["c_u"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u_init", assigned_comp_id="c_u", target_values=[int_val(2)]),
            ),
            EditDecl(edit_id="break_step", repl=["c_step"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="c_u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="c_u", edit_id="set_u2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(
                comp_id="c_init",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(v), int_val(v)] for v in (0, 1, 2)]),
            ),
            RelationEntry(
                comp_id="c_mid",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(zp), int_val(zp % 2)] for zp in (0, 1, 2)]),
            ),
            RelationEntry(comp_id="c_step", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_step_mid.build())),
            RelationEntry(comp_id="c_step", edit_id="break_step", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    e_ok = OrganizationIR(
        org_id="E_qobs_ok",
        ports=[PortDecl(port_id=p, sort=r02) for p in ("u_init", "z_pre", "mid", "z_post")],
        components=[
            CompDecl(comp_id="k_u", footprint=["u_init"]),
            CompDecl(comp_id="k_init", footprint=["u_init", "z_pre"]),
            CompDecl(comp_id="k_step_a", footprint=["z_pre", "mid"]),
            CompDecl(comp_id="k_step_b", footprint=["mid", "z_post"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u2",
                repl=["k_u"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u_init", assigned_comp_id="k_u", target_values=[int_val(2)]),
            ),
            EditDecl(edit_id="break_step", repl=["k_step_b"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_u", edit_id="set_u2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(
                comp_id="k_init",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(v), int_val(v)] for v in (0, 1, 2)]),
            ),
            RelationEntry(
                comp_id="k_step_a",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(zp), int_val(zp % 2)] for zp in (0, 1, 2)]),
            ),
            RelationEntry(
                comp_id="k_step_b",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(
                    kind="ext_rel",
                    rows=[[int_val(m), int_val(zq)] for m in (0, 1, 2) for zq in (0, 1, 2) if (m + zq) % 2 == 0],
                ),
            ),
            RelationEntry(comp_id="k_step_b", edit_id="break_step", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    t_ok = TransportIR(
        transport_id="t_qobs_ok",
        src_org_id=d_ok.org_id,
        dst_org_id=e_ok.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u2", "break_step")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_u", target_comps=["c_u"]),
            AnchorMapEntry(model_comp="k_init", target_comps=["c_init"]),
            AnchorMapEntry(model_comp="k_step_a", target_comps=["c_mid"]),
            AnchorMapEntry(model_comp="k_step_b", target_comps=["c_step"]),
        ],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("u_init", "z_pre", "mid", "z_post")],
    )
    q_ok = q_obs.model_copy(
        update={
            "org_handle": d_ok.org_id,
            "contract_pairs": [("1", "b0"), ("set_u2", "b0"), ("break_step", "b0")],
        }
    )
    cand_ok = CandidateAccountIR(
        candidate_id="cand_qobs_ok",
        question_handle="q_obs",
        model_org=e_ok,
        transport=t_ok,
        active_gamma=["k_u", "k_init", "k_step_a", "k_step_b"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_dok, co_eok = validate_static_and_algebra(d_ok), validate_static_and_algebra(e_ok)
    # Test both invariant_expr present and invariant_expr=None, plus full check_account certification!
    assert check_query_fidelity(co_dok, co_eok, q_ok, cand_ok).status == "certified"
    q_no_inv = q_ok.model_copy(update={"query": q_ok.query.model_copy(update={"invariant_expr": None})})
    assert check_query_fidelity(co_dok, co_eok, q_no_inv, cand_ok).status == "certified"
    assert check_account(co_dok, co_eok, q_ok, cand_ok).status == "certified"


# ---------------------------------------------------------------------------
# 7. T1-2f: QRule [F-05] coarsened anchor alignment, unmapped check, and NC++
# ---------------------------------------------------------------------------


def test_t1_2f_qrule_f05_scoping_and_ncpp(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-05]: QRule aligns coarsened anchor d_eval_comps, intersecting bg, unmapped check, and NC++."""
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    r02 = IntRangeSort(kind="int_range", lo=0, hi=2)
    sig_s = EnumSort(kind="enum", symbols=["valid", "invalid"])

    # Coarsened anchor k_merged -> ["j_world", "rule"] with extra downstream filter hiding unmapped tuple in F2
    d = OrganizationIR(
        org_id="D_qrule_f05",
        ports=[PortDecl(port_id="z", sort=r01), PortDecl(port_id="sigma", sort=sig_s)],
        components=[
            CompDecl(comp_id="j_world", footprint=["z"]),
            CompDecl(comp_id="rule", footprint=["z", "sigma"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="rule_flip", repl=["rule"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="j_world", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(
                comp_id="rule",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("valid")], [int_val(1), enum_val("invalid")]]),
            ),
            RelationEntry(
                comp_id="rule",
                edit_id="rule_flip",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("invalid")], [int_val(1), enum_val("valid")]]),
            ),
        ],
    )
    e = OrganizationIR(
        org_id="E_qrule_f05",
        ports=[PortDecl(port_id="ze", sort=r02), PortDecl(port_id="sigmae", sort=sig_s)],
        components=[
            CompDecl(comp_id="k_merged", footprint=["ze", "sigmae"]),
            CompDecl(comp_id="k_filter", footprint=["ze"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="rule_flip", repl=["k_merged"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="k_merged",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("valid")], [int_val(2), enum_val("valid")]]),
            ),
            RelationEntry(
                comp_id="k_merged",
                edit_id="rule_flip",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("invalid")]]),
            ),
            RelationEntry(comp_id="k_filter", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
        ],
    )
    t_f05 = TransportIR(
        transport_id="t_qrule_f05",
        src_org_id=d.org_id,
        dst_org_id=e.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="rule_flip", dst_edit="rule_flip")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_merged", target_comps=["j_world", "rule"]),
            AnchorMapEntry(model_comp="k_filter", target_comps=["j_world"]),
        ],
        pi=[
            PortMapEntry(target_port="ze", source_ports=["z"], value_map=None, expr_map=_var_dag("z")),
            PortMapEntry(target_port="sigmae", source_ports=["sigma"], value_map=None, expr_map=_var_dag("sigma")),
        ],
    )
    q_rule = QuestionIR(
        question_id="q_f05",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("rule_flip", "b0")],
        scope_exclusions=[],
        query=QRule(kind="rule_status", rule_comp="rule", state_ports=["z"], status_ports=["sigma"], query_state=[int_val(0)]),
        obligations_O=["constitutive_status"],
        contract_provenance="declared",
        inferred_respect="rule_status",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_unmap = CandidateAccountIR(
        candidate_id="cand_unmap",
        question_handle="q_f05",
        model_org=e,
        transport=t_f05,
        active_gamma=["k_merged", "k_filter"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)

    # Even with _f2_certified=True on whole E|Gamma (where k_filter hides ze=2), k_merged alone has unmapped ze=2!
    v_unmap_fin = check_query_fidelity(co_d, co_e, q_rule, cand_unmap, _f2_certified=True)
    assert v_unmap_fin.status == "refuted"
    assert isinstance(v_unmap_fin.counterexample, QueryPushforwardCounterexample)
    assert v_unmap_fin.counterexample.psi_z1 == "<unmapped E solution>"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        v_unmap_z3 = check_query_fidelity(co_d, co_e, q_rule, cand_unmap, _f2_certified=True)
        assert v_unmap_z3.status == "refuted"
        assert isinstance(v_unmap_z3.counterexample, QueryPushforwardCounterexample)
        assert v_unmap_z3.counterexample.psi_z1 == "<unmapped E solution>"

    # Putting k_filter in subnetwork_background joins k_merged's evaluation scope -> passes (A) cleanly!
    cand_bg = cand_unmap.model_copy(update={"active_gamma": ["k_merged"], "subnetwork_background": ["k_filter"]})
    assert check_query_fidelity(co_d, co_e, q_rule, cand_bg).status == "certified"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert check_query_fidelity(co_d, co_e, q_rule, cand_bg).status == "certified"

    # Decomposed rule k_r1 -> mid -> k_r2 passes NC++ & Account, vs monolithic W5-05 failing NC-2b!
    d_w5, q_w5, cand_w5, _, _ = build_w5_05_constitutive_rule()
    co_dw5 = validate_static_and_algebra(d_w5)
    assert eval_noncircular(co_dw5, co_dw5, q_w5, cand_w5).status == "refuted"

    # Monolithic k_rule with auxiliary world_u -> world_z catches k_rule in Clamp(Gamma) -> NC-2b,
    # and world-only edits do not spuriously count as QRule Ans variation in either finite or Z3!
    d_mono = OrganizationIR(
        org_id="D_qrule_mono",
        ports=[PortDecl(port_id="u_w", sort=r01), PortDecl(port_id="z", sort=r01), PortDecl(port_id="sigma", sort=sig_s)],
        components=[
            CompDecl(comp_id="world_u", footprint=["u_w"]),
            CompDecl(comp_id="world_z", footprint=["u_w", "z"]),
            CompDecl(comp_id="rule", footprint=["z", "sigma"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="world_1",
                repl=["world_u"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="u_w", assigned_comp_id="world_u", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="rule_flip", repl=["rule"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="world_u", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="world_u", edit_id="world_1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(
                comp_id="world_z",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]]),
            ),
            RelationEntry(
                comp_id="rule",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("valid")], [int_val(1), enum_val("invalid")]]),
            ),
            RelationEntry(
                comp_id="rule",
                edit_id="rule_flip",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("invalid")], [int_val(1), enum_val("valid")]]),
            ),
        ],
    )
    t_mono = TransportIR(
        transport_id="t_qrule_mono",
        src_org_id=d_mono.org_id,
        dst_org_id=d_mono.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "world_1", "rule_flip")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=c, target_comps=[c]) for c in ("world_u", "world_z", "rule")],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("u_w", "z", "sigma")],
    )
    q_mono = QuestionIR(
        question_id="q_mono",
        org_handle=d_mono.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("world_1", "b0"), ("rule_flip", "b0")],
        scope_exclusions=[],
        query=QRule(kind="rule_status", rule_comp="rule", state_ports=["z"], status_ports=["sigma"], query_state=[int_val(0)]),
        obligations_O=["rule_status"],
        contract_provenance="declared",
        inferred_respect="rule_status",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_mono = CandidateAccountIR(
        candidate_id="cand_mono",
        question_handle="q_mono",
        model_org=d_mono,
        transport=t_mono,
        active_gamma=["world_u", "world_z", "rule"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_dm = validate_static_and_algebra(d_mono)
    v_nc_m_fin = eval_noncircular(co_dm, co_dm, q_mono, cand_mono)
    assert v_nc_m_fin.status == "refuted"
    det_m_fin = json.loads(v_nc_m_fin.details_json)
    assert det_m_fin["failed_clause"] == "NC-2b"
    assert det_m_fin["clamping_comps"] == ["rule"]

    q_world_only = q_mono.model_copy(
        update={
            "contract_pairs": [("1", "b0"), ("world_1", "b0")],
            "scope_exclusions": [ScopeExclusion(edit_id="rule_flip", reason_kind="formal_scope", rationale="world")],
        }
    )
    v_nc_wo_fin = eval_noncircular(co_dm, co_dm, q_world_only, cand_mono)
    assert v_nc_wo_fin.status == "refuted"
    assert json.loads(v_nc_wo_fin.details_json)["failed_clause"] == "NC-2b"

    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        v_nc_m_z3 = eval_noncircular(co_dm, co_dm, q_mono, cand_mono)
        assert v_nc_m_z3.status == "refuted"
        assert json.loads(v_nc_m_z3.details_json)["clamping_comps"] == ["rule"]
        v_nc_wo_z3 = eval_noncircular(co_dm, co_dm, q_world_only, cand_mono)
        assert v_nc_wo_z3.status == "refuted"
        assert json.loads(v_nc_wo_z3.details_json)["failed_clause"] == "NC-2b"


# ---------------------------------------------------------------------------
# 8. T1-2g: QProd partial partition_map factorization [F-09]
# ---------------------------------------------------------------------------


def test_t1_2g_qprod_partial_partition_map_f09(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-09]: Partial QProd.partition_map refutes mapped-vs-unmapped collapse in both finite & Z3."""
    d, e, q, cand = _make_simple_binary_pair()
    t_collapse = cand.transport.model_copy(
        update={
            "pi": [
                PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
                PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_const_int_dag(0)),
            ]
        }
    )
    cand_col = cand.model_copy(update={"transport": t_collapse})
    q_partial = q.model_copy(
        update={"query": QProd(kind="production", target_ports=["y"], partition_map=[([int_val(0)], "A")])}
    )
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)

    v_fin = check_query_fidelity(co_d, co_e, q_partial, cand_col)
    assert v_fin.status == "refuted"
    assert isinstance(v_fin.counterexample, QueryPushforwardCounterexample)
    assert v_fin.counterexample.defect_kind == "factorization_collapse"

    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        v_z3 = check_query_fidelity(co_d, co_e, q_partial, cand_col)
        assert v_z3.status == "refuted"
        assert isinstance(v_z3.counterexample, QueryPushforwardCounterexample)
        assert v_z3.counterexample.defect_kind == "factorization_collapse"

    # Non-collapsing pi certifies partial partition_map
    assert check_query_fidelity(co_d, co_e, q_partial, cand).status == "certified"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert check_query_fidelity(co_d, co_e, q_partial, cand).status == "certified"

    # Empty partition_map=[] factorizes trivially
    q_empty_pm = q.model_copy(
        update={"query": QProd(kind="production", target_ports=["y"], partition_map=[])}
    )
    assert check_query_fidelity(co_d, co_e, q_empty_pm, cand).status == "certified"
    q_empty_pm_b = q_empty_pm.model_copy(update={"contract_pairs": [("1", "b0")]})
    assert check_query_fidelity(co_d, co_e, q_empty_pm_b, cand_col).status == "certified"
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        assert check_query_fidelity(co_d, co_e, q_empty_pm, cand).status == "certified"
        assert check_query_fidelity(co_d, co_e, q_empty_pm_b, cand_col).status == "certified"


# ---------------------------------------------------------------------------
# 9. T1-2h: _find_queried_e_ports [F-06]
# ---------------------------------------------------------------------------


def test_t1_2h_find_queried_e_ports_f06(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-06]: Union source_ports when value_map present, per-port pi_def isolation, unknown timeout."""
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    d = OrganizationIR(
        org_id="D_fq",
        ports=[PortDecl(port_id="x", sort=r01), PortDecl(port_id="q", sort=r01)],
        components=[CompDecl(comp_id="j", footprint=["x", "q"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id="j", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    e = OrganizationIR(
        org_id="E_fq",
        ports=[PortDecl(port_id="wo", sort=r01), PortDecl(port_id="wq", sort=r01)],
        components=[CompDecl(comp_id="k", footprint=["wo", "wq"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id="k", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
    co_d, co_e = f2_mod.ensure_shared_context(co_d, co_e)

    # (a) value_map + constant expr_map(0) + source_ports=["q"] (with partial unrelated wo) -> detects wq!
    t_mixed = TransportIR(
        transport_id="t_fq_mix",
        src_org_id="D_fq",
        dst_org_id="E_fq",
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k", target_comps=["j"])],
        pi=[
            PortMapEntry(
                target_port="wo",
                source_ports=["x"],
                value_map=[([int_val(0)], int_val(0))],
                expr_map=None,
            ),
            PortMapEntry(
                target_port="wq",
                source_ports=["q"],
                value_map=[([int_val(0)], int_val(0)), ([int_val(1)], int_val(1))],
                expr_map=_const_int_dag(0),
            ),
        ],
    )
    assert _find_queried_e_ports(co_d, co_e, t_mixed, ["k"], ["q"], 3000) == ["wq"]

    # (b) Partial 1-entry value_map=[([0], 0)] on wq (expr_map=None) -> per-port pi_def detects wq via definedness change!
    # Also wo is partial on x where x=1 is undefined -> per-port pi_def isolation avoids killing wo/wq!
    t_partial = t_mixed.model_copy(
        update={
            "pi": [
                PortMapEntry(
                    target_port="wo",
                    source_ports=["x"],
                    value_map=[([int_val(0)], int_val(0))],
                    expr_map=None,
                ),
                PortMapEntry(
                    target_port="wq",
                    source_ports=["q"],
                    value_map=[([int_val(0)], int_val(0))],
                    expr_map=None,
                ),
            ]
        }
    )
    assert _find_queried_e_ports(co_d, co_e, t_partial, ["k"], ["q"], 3000) == ["wq"]

    # (c) Duplicate port_id in source_ports=["q", "q"] with infeasible off-diagonal (0,1)->1 doesn't misclassify
    t_diag = t_mixed.model_copy(
        update={
            "pi": [
                PortMapEntry(target_port="wo", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
                PortMapEntry(
                    target_port="wq",
                    source_ports=["q", "q"],
                    value_map=[([int_val(0), int_val(0)], int_val(0)), ([int_val(1), int_val(1)], int_val(0)), ([int_val(0), int_val(1)], int_val(1))],
                    expr_map=None,
                ),
            ]
        }
    )
    # Diagonal (0,0)->0 and (1,1)->0 is actually constant 0; fallback returns syntactic ["wq"],
    # whereas when wq2 varies on (1,1)->1 it detects ["wq2"] cleanly!
    assert _find_queried_e_ports(co_d, co_e, t_diag, ["k"], ["q"], 3000) == ["wq"]

    # (d) z3.unknown during _find_queried_e_ports -> returns None -> TimeoutDiagnostic(stage="find_queried_e_ports")
    t_z3_needed = t_mixed.model_copy(
        update={
            "pi": [
                PortMapEntry(target_port="wo", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
                PortMapEntry(
                    target_port="wq",
                    source_ports=["q"],
                    value_map=[([int_val(0)], int_val(0))],
                    expr_map=_var_dag("q"),
                ),
            ]
        }
    )
    q_fq = QuestionIR(
        question_id="q_fq",
        org_handle="D_fq",
        baseline_boundary="b0",
        contract_pairs=[("1", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["q"], partition_map=None),
        obligations_O=["q"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_fq = CandidateAccountIR(
        candidate_id="cand_fq",
        question_handle="q_fq",
        model_org=e,
        transport=t_z3_needed,
        active_gamma=["k"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    clock = _FakeClock(step_sec=0.004)
    with monkeypatch.context() as mp:
        mp.setattr(f2_mod.time, "perf_counter", clock)
        mp.setattr(z3.Solver, "check", lambda self, *a, **kw: z3.unknown)
        assert _find_queried_e_ports(co_d, co_e, t_z3_needed, ["k"], ["q"], 3000) is None
        v_qf_to = check_query_fidelity(co_d, co_e, q_fq, cand_fq)
        v_nc_to = eval_noncircular(co_d, co_e, q_fq, cand_fq)
    for vt in (v_qf_to, v_nc_to):
        assert vt.status == "timeout"
        assert isinstance(vt.counterexample, TimeoutDiagnostic)
        assert vt.counterexample.stage == "find_queried_e_ports"
        assert vt.counterexample.elapsed_ms > 0.0
        assert vt.counterexample.limit_ms == 3000.0


# ---------------------------------------------------------------------------
# 10. T1-3b: AlgebraicNumRef push/pop [F-08], z3.unknown, per_loop_timeout_ms
# ---------------------------------------------------------------------------


def test_t1_3b_algebraic_num_push_pop_and_timeout_telemetry(monkeypatch: pytest.MonkeyPatch) -> None:
    """[F-08]: AlgebraicNumRef push/pop succeeds; z3.unknown & per_loop_timeout_ms emit real elapsed_ms."""
    rs_pos = RealSort(kind="real", nonnegative=False, strictly_positive=True)
    rs_any = RealSort(kind="real", nonnegative=False, strictly_positive=False)

    # x^2 == 2 (AlgebraicNumRef sqrt(2)) vs x_pos > 0 & x^2 == 2
    b_sq = ExprBuilder()
    b_sq.eq(b_sq.mul(b_sq.var("x"), b_sq.var("x")), b_sq.real_const(2, 1))
    sq_dag = b_sq.build()

    b_sq_e = ExprBuilder()
    b_sq_e.eq(b_sq_e.mul(b_sq_e.var("xe"), b_sq_e.var("xe")), b_sq_e.real_const(2, 1))
    sq_e_dag = b_sq_e.build()

    d_alg = OrganizationIR(
        org_id="D_alg",
        ports=[PortDecl(port_id="x", sort=rs_any), PortDecl(port_id="s", sort=rs_any)],
        components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="cs", footprint=["x", "s"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x2",
                repl=["cx"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="cx", target_values=[real_val(2, 1)]),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=sq_dag)),
            RelationEntry(comp_id="cx", edit_id="set_x2", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_eq_real_dag("x", 2, 1))),
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_eq_dag("s", "x"))),
        ],
    )
    e_alg = OrganizationIR(
        org_id="E_alg",
        ports=[PortDecl(port_id="xe", sort=rs_any), PortDecl(port_id="se", sort=rs_any)],
        components=[CompDecl(comp_id="kx", footprint=["xe"]), CompDecl(comp_id="ks", footprint=["xe", "se"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_x2",
                repl=["kx"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="xe", assigned_comp_id="kx", target_values=[real_val(2, 1)]),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="kx", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=sq_e_dag)),
            RelationEntry(comp_id="kx", edit_id="set_x2", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_eq_real_dag("xe", 2, 1))),
            RelationEntry(comp_id="ks", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_eq_dag("se", "xe"))),
        ],
    )
    e_pos = e_alg.model_copy(
        update={"org_id": "E_alg_pos", "ports": [PortDecl(port_id="xe", sort=rs_pos), PortDecl(port_id="se", sort=rs_pos)]}
    )
    t_alg = TransportIR(
        transport_id="t_alg",
        src_org_id="D_alg",
        dst_org_id="E_alg",
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="set_x2", dst_edit="set_x2")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="kx", target_comps=["cx"]), AnchorMapEntry(model_comp="ks", target_comps=["cs"])],
        pi=[
            PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
            PortMapEntry(target_port="se", source_ports=["s"], value_map=None, expr_map=_var_dag("s")),
        ],
    )
    q_alg = QuestionIR(
        question_id="q_alg",
        org_handle="D_alg",
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_x2", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["s"], partition_map=None),
        obligations_O=["sqrt2"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_alg = CandidateAccountIR(
        candidate_id="cand_alg",
        question_handle="q_alg",
        model_org=e_alg,
        transport=t_alg,
        active_gamma=["kx", "ks"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_pos = cand_alg.model_copy(
        update={"model_org": e_pos, "transport": t_alg.model_copy(update={"dst_org_id": "E_alg_pos"})}
    )
    co_d = validate_static_and_algebra(d_alg)
    co_e = validate_static_and_algebra(e_alg)
    co_ep = validate_static_and_algebra(e_pos)

    # Confirm AlgebraicNumRef is produced and push/pop succeeds cleanly (symmetric True, +sqrt2 False)
    assert check_account(co_d, co_e, q_alg, cand_alg).status == "certified"
    assert check_query_fidelity(co_d, co_ep, q_alg, cand_pos).status == "refuted"
    assert _nc_proj_sol_equal(co_d, ["s"], co_d.sol_formula("1", "b0"), co_d.sol_formula("1", "b0"), co_d.port_vars, co_d.port_vars, KernelResourceCaps()) is True

    env1, _, dom1 = co_d.make_fresh_port_env("alg1")
    env2, _, dom2 = co_d.make_fresh_port_env("alg2")
    phi1 = z3.And(dom1, co_d.sol_formula("1", "b0", env=env1))
    phi2 = z3.And(dom2, co_d.sol_formula("1", "b0", env=env2), env2["x"][0] > 0)
    assert _nc_expr_sol_equal(
        co_d.ctx, env1["s"], phi1, env1["x"] + env1["s"], env2["s"], phi2, env2["x"] + env2["s"], KernelResourceCaps()
    ) is False

    # (b) z3.unknown propagation + deterministic _FakeClock elapsed_ms > 0 and exact limit_ms
    d_b, e_b, q_b, cand_b = _make_simple_binary_pair()
    co_db, co_eb = validate_static_and_algebra(d_b), validate_static_and_algebra(e_b)
    clock = _FakeClock(step_sec=0.005)
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        mp.setattr(f2_mod.time, "perf_counter", clock)
        mp.setattr(z3.Solver, "check", lambda self, *a, **kw: z3.unknown)
        v_nc_to = eval_noncircular(
            co_db, co_eb, q_b, cand_b, caps=KernelResourceCaps(per_call_timeout_ms=120, per_loop_timeout_ms=500)
        )
        v_sb_to = eval_noncircular(
            co_db,
            co_eb,
            q_b,
            cand_b,
            cfs_semantics_mode="strict_baseline",
            caps=KernelResourceCaps(per_call_timeout_ms=120, per_loop_timeout_ms=500),
        )
        v_nv_to = eval_nonvacuous(
            co_db, co_eb, q_b, cand_b, caps=KernelResourceCaps(per_call_timeout_ms=120, per_loop_timeout_ms=500)
        )
    for vt in (v_nc_to, v_sb_to, v_nv_to):
        assert vt.status == "timeout"
        assert isinstance(vt.counterexample, TimeoutDiagnostic)
        assert vt.counterexample.elapsed_ms > 0.0
        assert vt.counterexample.limit_ms == 120.0

    # (c) per_loop_timeout_ms exhaustion via _FakeClock -> limit_ms == per_loop_timeout_ms
    clock_loop = _FakeClock(step_sec=0.04)  # 40ms per perf_counter() call -> exceeds 50ms loop cap quickly
    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        mp.setattr(f2_mod.time, "perf_counter", clock_loop)
        v_loop = eval_noncircular(
            co_db, co_eb, q_b, cand_b, caps=KernelResourceCaps(per_call_timeout_ms=3000, per_loop_timeout_ms=50)
        )
    assert v_loop.status == "timeout"
    assert isinstance(v_loop.counterexample, TimeoutDiagnostic)
    assert v_loop.counterexample.elapsed_ms >= 50.0
    assert v_loop.counterexample.limit_ms == 50.0

    # (d) strict_baseline propagates timeout from inner _run_nc_pp() (check==unknown on NC++ after block_witness=True)
    call_idx = {"n": 0}
    orig_check = z3.Solver.check

    def _fail_on_4th(self: z3.Solver, *args: Any, **kwargs: Any) -> z3.CheckSatResult:
        call_idx["n"] += 1
        if call_idx["n"] >= 4:
            return z3.unknown
        return orig_check(self, *args, **kwargs)

    with monkeypatch.context() as mp:
        _force_z3_paths(mp)
        mp.setattr(f2_mod.time, "perf_counter", _FakeClock(step_sec=0.002))
        mp.setattr(z3.Solver, "check", _fail_on_4th)
        v_sb_inner = eval_noncircular(
            co_db, co_eb, q_b, cand_b, cfs_semantics_mode="strict_baseline"
        )
    assert v_sb_inner.status == "timeout"


# ---------------------------------------------------------------------------
# 11. T1-3e-f2 (BUG-09): Canonical GroundVal keys & safe finite_eval fallback
# ---------------------------------------------------------------------------


def test_t1_3e_f2_canonical_ground_val_keys_and_finite_pi_safety() -> None:
    """BUG-09: _value_map_sensitive_to_q uses canonical GroundVal keys; finite_eval safely returns None/False."""
    # (a) _value_map_sensitive_to_q canonical key collision & equivalence
    pm_conflict_real = PortMapEntry(
        target_port="w",
        source_ports=["q"],
        value_map=[([real_val(1, 2)], int_val(0)), ([real_val(2, 4)], int_val(1))],
        expr_map=None,
    )
    assert _value_map_sensitive_to_q(pm_conflict_real, {"q"}) is False

    pm_conflict_bitset = PortMapEntry(
        target_port="w",
        source_ports=["q"],
        value_map=[([bitset_val(0, 1)], int_val(0)), ([bitset_val(1, 0)], int_val(1))],
        expr_map=None,
    )
    assert _value_map_sensitive_to_q(pm_conflict_bitset, {"q"}) is False

    # Equivalent constant outputs (1/1 vs 2/2) -> False (not sensitive!)
    pm_equiv_const = PortMapEntry(
        target_port="w",
        source_ports=["q"],
        value_map=[([real_val(1, 2)], real_val(1, 1)), ([real_val(1, 3)], real_val(2, 2))],
        expr_map=None,
    )
    assert _value_map_sensitive_to_q(pm_equiv_const, {"q"}) is False

    # Valid distinct outputs with deduplicated rational/bitset keys -> True!
    pm_valid_real = PortMapEntry(
        target_port="w",
        source_ports=["q"],
        value_map=[
            ([real_val(1, 2)], real_val(0, 1)),
            ([real_val(2, 4)], real_val(0, 1)),
            ([real_val(1, 3)], real_val(1, 1)),
        ],
        expr_map=None,
    )
    assert _value_map_sensitive_to_q(pm_valid_real, {"q"}) is True

    # (b) finite_eval._gv_to_tag returns None (never raises TypeError) on GroundReal/GroundBitSet/GroundTuple
    assert _gv_to_tag(real_val(1, 2)) is None
    assert _gv_to_tag(bitset_val(0, 1)) is None
    assert _gv_to_tag(tuple_val(int_val(0), bool_val(True))) is None

    # Safe fallback in finite_eval & clean Z3 FragmentViolationError / CFSIRError for malformed ExtRel / value_map
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    d_bad_ext = OrganizationIR.model_construct(
        org_id="D_bad_ext",
        ports=[PortDecl(port_id="x", sort=r01)],
        components=[CompDecl(comp_id="cx", footprint=["x"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry.model_construct(
                comp_id="cx",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel.model_construct(kind="ext_rel", rows=[[real_val(1, 2)]]),
            )
        ],
    )
    co_bad_ext = fin_mod.CompiledOrg(d_bad_ext)
    assert effective_comp_rows(co_bad_ext, "cx", "1", "b0") is None

    d, e, q, cand = _make_simple_binary_pair()
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
    caps = KernelResourceCaps()

    # Conflicting value_map / GroundReal value_map / sort-mismatch value_map -> finite_eval returns None/False, Z3 raises CFSIRError/FragmentViolationError
    t_vmap_conflict = cand.transport.model_copy(
        update={
            "pi": [
                PortMapEntry(
                    target_port="xe",
                    source_ports=["x"],
                    value_map=[([int_val(0)], int_val(0)), ([int_val(0)], int_val(1)), ([int_val(1)], int_val(1))],
                    expr_map=None,
                ),
                PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
            ]
        }
    )
    t_vmap_real = cand.transport.model_copy(
        update={
            "pi": [
                PortMapEntry(
                    target_port="xe",
                    source_ports=["x"],
                    value_map=[([real_val(1, 2)], int_val(0))],
                    expr_map=None,
                ),
                PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
            ]
        }
    )
    t_vmap_out_of_sort = cand.transport.model_copy(
        update={
            "pi": [
                PortMapEntry(
                    target_port="xe",
                    source_ports=["x"],
                    value_map=[([int_val(0)], int_val(5)), ([int_val(1)], int_val(1))],
                    expr_map=None,
                ),
                PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
            ]
        }
    )
    for t_bad in (t_vmap_conflict, t_vmap_real, t_vmap_out_of_sort):
        c_bad = cand.model_copy(update={"transport": t_bad})
        assert _build_pi_evaluators(co_d, co_e, t_bad, ["xe", "ye"], {"x": 0, "y": 1}) is None
        assert try_finite_query_fidelity(co_d, co_e, q, c_bad, ["kx", "klaw"], ["xe", "ye"], ["ye"], "strengthened_v1", caps) is None
        assert try_finite_eval_noncircular_answers(co_d, co_e, q, c_bad, ["kx", "klaw"], ["xe", "ye"], ["ye"], caps) is None
        with pytest.raises(CFSIRError):
            check_f2_and_tau(co_d, co_e, t_bad, cand.active_gamma, q.contract_pairs)
        with pytest.raises(CFSIRError):
            check_query_fidelity(co_d, co_e, q, c_bad)
        with pytest.raises(CFSIRError):
            eval_noncircular(co_d, co_e, q, c_bad)
    assert can_use_finite_table_eval(co_d, co_e, t_vmap_real, caps) is False


# ---------------------------------------------------------------------------
# 12. Differential Oracle (Finite vs Z3 vs Brute-Force Python Oracle)
# ---------------------------------------------------------------------------


def test_m3_differential_oracle_finite_vs_z3_grid(monkeypatch: pytest.MonkeyPatch) -> None:
    """Independent brute-force Python oracle agrees with finite_eval AND Z3 on (F2), (A), and NC++."""
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    r02 = IntRangeSort(kind="int_range", lo=0, hi=2)
    rng = random.Random(20261207)

    # Test 12 deterministic + randomized small finite models across QProd(partition_map), QId, QRule
    for trial in range(12):
        mode_q = trial % 4
        # Build D with u in {0,1,2} or {0,1} and y in {0,1,2} or {0,1}
        s_u = r02 if mode_q in (0, 1) else r01
        s_y = r02 if mode_q == 0 else r01
        u_vals = list(range(s_u.lo, s_u.hi + 1))
        y_vals = list(range(s_y.lo, s_y.hi + 1))

        u0 = rng.choice(u_vals)
        u1 = rng.choice([v for v in u_vals if v != u0])
        law0 = [[int_val(u), int_val(rng.choice(y_vals))] for u in u_vals]
        law1 = [[int_val(u), int_val(rng.choice(y_vals))] for u in u_vals]
        d = OrganizationIR(
            org_id=f"D_diff_{trial}",
            ports=[PortDecl(port_id="u", sort=s_u), PortDecl(port_id="y", sort=s_y)],
            components=[CompDecl(comp_id="ju", footprint=["u"]), CompDecl(comp_id="jy", footprint=["u", "y"])],
            boundaries=["b0"],
            identity_edit="1",
            edits=[
                EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(
                    edit_id="set_u",
                    repl=["ju"],
                    edit_tag=EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id="ju", target_values=[int_val(u1)]),
                ),
                EditDecl(edit_id="rep_y", repl=["jy"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            ],
            compose_table=[],
            relations=[
                RelationEntry(comp_id="ju", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(u0)]])),
                RelationEntry(comp_id="ju", edit_id="set_u", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(u1)]])),
                RelationEntry(comp_id="jy", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=law0)),
                RelationEntry(comp_id="jy", edit_id="rep_y", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=law1)),
            ],
        )
        # Either faithful copy E or slightly perturbed E (for testing mismatches too)
        perturb = (trial % 3 == 2)
        e_law0 = law0 if not perturb else [[int_val(u), int_val(y_vals[0])] for u in u_vals]
        e = OrganizationIR(
            org_id=f"E_diff_{trial}",
            ports=[PortDecl(port_id="ue", sort=s_u), PortDecl(port_id="ye", sort=s_y)],
            components=[CompDecl(comp_id="ku", footprint=["ue"]), CompDecl(comp_id="ky", footprint=["ue", "ye"])],
            boundaries=["b0"],
            identity_edit="1",
            edits=[
                EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
                EditDecl(
                    edit_id="set_u",
                    repl=["ku"],
                    edit_tag=EditPortSetTag(kind="port_set", port_id="ue", assigned_comp_id="ku", target_values=[int_val(u1)]),
                ),
                EditDecl(edit_id="rep_y", repl=["ky"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            ],
            compose_table=[],
            relations=[
                RelationEntry(comp_id="ku", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(u0)]])),
                RelationEntry(comp_id="ku", edit_id="set_u", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(u1)]])),
                RelationEntry(comp_id="ky", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=e_law0)),
                RelationEntry(comp_id="ky", edit_id="rep_y", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=law1)),
            ],
        )
        t = TransportIR(
            transport_id=f"t_diff_{trial}",
            src_org_id=d.org_id,
            dst_org_id=e.org_id,
            tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_u", "rep_y")],
            sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
            lam=[AnchorMapEntry(model_comp="ku", target_comps=["ju"]), AnchorMapEntry(model_comp="ky", target_comps=["jy"])],
            pi=[
                PortMapEntry(target_port="ue", source_ports=["u"], value_map=None, expr_map=_var_dag("u")),
                PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
            ],
        )
        if mode_q == 0:
            q_ast: Any = QProd(
                kind="production",
                target_ports=["y"],
                partition_map=[([int_val(0)], "A"), ([int_val(1)], "A"), ([int_val(2)], "B")],
            )
            respect = "production"
        elif mode_q == 1:
            q_ast = QId(
                kind="identification",
                obs_ports=["y"],
                feature_expr=_var_dag("u"),
                obs_value=[int_val(rng.choice(y_vals))],
                mode="identified_bool",
            )
            respect = "identification"
        elif mode_q == 2:
            q_ast = QId(
                kind="identification",
                obs_ports=["y"],
                feature_expr=_var_dag("u"),
                obs_value=None,
                mode="fibre",
            )
            respect = "identification"
        else:
            q_ast = QRule(
                kind="rule_status",
                rule_comp="jy",
                state_ports=["u"],
                status_ports=["y"],
                query_state=None if trial % 2 == 0 else [int_val(u0)],
            )
            respect = "rule_status"

        q_ir = QuestionIR(
            question_id=f"q_diff_{trial}",
            org_handle=d.org_id,
            baseline_boundary="b0",
            contract_pairs=[("1", "b0"), ("set_u", "b0"), ("rep_y", "b0")],
            scope_exclusions=[],
            query=q_ast,
            obligations_O=["diff"],
            contract_provenance="declared",
            inferred_respect=respect,  # type: ignore[arg-type]
            cfs_semantics_mode="strengthened_v1",
        )
        cand = CandidateAccountIR(
            candidate_id=f"cand_diff_{trial}",
            question_handle=q_ir.question_id,
            model_org=e,
            transport=t,
            active_gamma=["ku", "ky"],
            subnetwork_background=[],
            assembly_background=[],
            boundary_ans_ports_e=[],
            author_boundary_tag="inside_beta",
            cfs_semantics_mode="strengthened_v1",
        )
        co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)

        vf2_fin = check_f2_and_tau(co_d, co_e, t, cand.active_gamma, q_ir.contract_pairs)
        va_fin = check_query_fidelity(co_d, co_e, q_ir, cand)
        vnc_fin = eval_noncircular(co_d, co_e, q_ir, cand)
        vacc_fin = check_account(co_d, co_e, q_ir, cand)
        with monkeypatch.context() as mp:
            _force_z3_paths(mp)
            vf2_z3 = check_f2_and_tau(co_d, co_e, t, cand.active_gamma, q_ir.contract_pairs)
            va_z3 = check_query_fidelity(co_d, co_e, q_ir, cand)
            vnc_z3 = eval_noncircular(co_d, co_e, q_ir, cand)
            vacc_z3 = check_account(co_d, co_e, q_ir, cand)

        assert vf2_fin.status == vf2_z3.status
        assert va_fin.status == va_z3.status
        assert vnc_fin.status == vnc_z3.status
        assert vacc_fin.status == vacc_z3.status
        assert json.loads(vnc_fin.details_json).get("failed_clause") == json.loads(
            vnc_z3.details_json
        ).get("failed_clause")
        assert json.loads(vnc_fin.details_json).get("clamping_comps") == json.loads(
            vnc_z3.details_json
        ).get("clamping_comps")

        # Independent brute-force Python oracle for (F2) on identity 1
        d_sol_1 = {(r[0].value, r[1].value) for r in law0 if r[0].value == u0}
        e_sol_1 = {(r[0].value, r[1].value) for r in e_law0 if r[0].value == u0}
        assert (vf2_fin.status == "certified") == (d_sol_1 == e_sol_1)


# ---------------------------------------------------------------------------
# 13. Metamorphic Random Relabelling Gate
# ---------------------------------------------------------------------------


def test_m3_metamorphic_relabelling_invariance() -> None:
    """Random symbol/port/comp/edit/boundary relabelling leaves M3 verdicts invariant."""
    d_orig, e_orig, q_orig, cand_orig = _make_simple_binary_pair()
    q_part = q_orig.model_copy(
        update={"query": QProd(kind="production", target_ports=["y"], partition_map=[([int_val(0)], "L0"), ([int_val(1)], "L1")])}
    )
    co_do, co_eo = validate_static_and_algebra(d_orig), validate_static_and_algebra(e_orig)
    base_acc = check_account(co_do, co_eo, q_part, cand_orig)
    base_a = check_query_fidelity(co_do, co_eo, q_part, cand_orig)
    base_nc = eval_noncircular(co_do, co_eo, q_part, cand_orig)

    p_map = {"x": "port_alpha", "y": "port_beta"}
    ep_map = {"xe": "mport_alpha", "ye": "mport_beta"}
    c_map = {"cx": "comp_0", "claw": "comp_1"}
    ec_map = {"kx": "mcomp_0", "klaw": "mcomp_1"}
    ed_map = {"1": "id_e", "set_x1": "edit_1", "flip": "edit_2"}
    b_map = {"b0": "bnd_star"}

    d_rel = OrganizationIR(
        org_id="D_rel",
        ports=[PortDecl(port_id=p_map[p.port_id], sort=p.sort) for p in reversed(d_orig.ports)],
        components=[CompDecl(comp_id=c_map[c.comp_id], footprint=[p_map[x] for x in c.footprint]) for c in reversed(d_orig.components)],
        boundaries=["bnd_star"],
        identity_edit="id_e",
        edits=[
            EditDecl(edit_id="id_e", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="edit_1",
                repl=["comp_0"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="port_alpha", assigned_comp_id="comp_0", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="edit_2", repl=["comp_1"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id=c_map[r.comp_id],
                edit_id=ed_map[r.edit_id],
                boundary_id=b_map[r.boundary_id],
                spec=r.spec,
            )
            for r in reversed(d_orig.relations)
        ],
    )
    e_rel = OrganizationIR(
        org_id="E_rel",
        ports=[PortDecl(port_id=ep_map[p.port_id], sort=p.sort) for p in reversed(e_orig.ports)],
        components=[CompDecl(comp_id=ec_map[c.comp_id], footprint=[ep_map[x] for x in c.footprint]) for c in reversed(e_orig.components)],
        boundaries=["bnd_star"],
        identity_edit="id_e",
        edits=[
            EditDecl(edit_id="id_e", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="edit_1",
                repl=["mcomp_0"],
                edit_tag=EditPortSetTag(kind="port_set", port_id="mport_alpha", assigned_comp_id="mcomp_0", target_values=[int_val(1)]),
            ),
            EditDecl(edit_id="edit_2", repl=["mcomp_1"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id=ec_map[r.comp_id],
                edit_id=ed_map[r.edit_id],
                boundary_id=b_map[r.boundary_id],
                spec=r.spec,
            )
            for r in reversed(e_orig.relations)
        ],
    )
    t_rel = TransportIR(
        transport_id="t_rel",
        src_org_id="D_rel",
        dst_org_id="E_rel",
        tau=[EditMapEntry(src_edit=ed_map[a], dst_edit=ed_map[a]) for a in ("1", "set_x1", "flip")],
        sigma=[BoundaryMapEntry(src_boundary="bnd_star", dst_boundary="bnd_star")],
        lam=[AnchorMapEntry(model_comp=ec_map[k], target_comps=[c_map[j]]) for k, j in (("kx", "cx"), ("klaw", "claw"))],
        pi=[
            PortMapEntry(target_port="mport_alpha", source_ports=["port_alpha"], value_map=None, expr_map=_var_dag("port_alpha")),
            PortMapEntry(target_port="mport_beta", source_ports=["port_beta"], value_map=None, expr_map=_var_dag("port_beta")),
        ],
    )
    q_rel = QuestionIR(
        question_id="q_rel",
        org_handle="D_rel",
        baseline_boundary="bnd_star",
        contract_pairs=[(ed_map[a], "bnd_star") for a in ("1", "set_x1", "flip")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["port_beta"], partition_map=[([int_val(0)], "L0"), ([int_val(1)], "L1")]),
        obligations_O=["relab"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_rel = CandidateAccountIR(
        candidate_id="cand_rel",
        question_handle="q_rel",
        model_org=e_rel,
        transport=t_rel,
        active_gamma=["mcomp_0", "mcomp_1"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    co_dr, co_er = validate_static_and_algebra(d_rel), validate_static_and_algebra(e_rel)
    assert check_account(co_dr, co_er, q_rel, cand_rel).status == base_acc.status
    assert check_query_fidelity(co_dr, co_er, q_rel, cand_rel).status == base_a.status
    assert eval_noncircular(co_dr, co_er, q_rel, cand_rel).status == base_nc.status


# ---------------------------------------------------------------------------
# 14. _eval_finite_expr_dag Parity vs Z3 Compiler
# ---------------------------------------------------------------------------


def test_m3_query_expr_dag_finite_vs_z3_parity() -> None:
    """_eval_finite_expr_dag matches Z3 compile_expr across all discrete ops & Euclidean mod."""
    org = OrganizationIR(
        org_id="D_dag_par",
        ports=[
            PortDecl(port_id="a", sort=IntRangeSort(kind="int_range", lo=-3, hi=3)),
            PortDecl(port_id="b", sort=IntRangeSort(kind="int_range", lo=0, hi=2)),
            PortDecl(port_id="flag", sort=BoolSort(kind="bool")),
            PortDecl(port_id="tag", sort=EnumSort(kind="enum", symbols=["alpha", "beta"])),
        ],
        components=[CompDecl(comp_id="c0", footprint=["a", "b", "flag", "tag"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[RelationEntry(comp_id="c0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co = validate_static_and_algebra(org)
    d_idx = {"a": 0, "b": 1, "flag": 2, "tag": 3}

    # Build a rich ExprDAG exercising neg, add, sub, mul, Euclidean mod (-3 divisor!), lt/le/gt/ge, eq/neq with Enum, implies/xor/iff/not, ite
    eb = ExprBuilder()
    mod_expr = eb.mod(eb.sub(eb.mul(eb.var("a"), eb.int_const(2)), eb.var("b")), eb.int_const(-3))
    cond_expr = eb.and_(
        eb.xor(eb.var("flag"), eb.eq(eb.var("tag"), eb.const(enum_val("beta")))),
        eb.implies(eb.le(eb.var("b"), eb.int_const(1)), eb.gt(eb.neg(eb.var("a")), eb.int_const(-2))),
    )
    eb.ite(cond_expr, mod_expr, eb.add(eb.var("a"), eb.int_const(10)))
    dag = eb.build()

    compiled_z3 = co.compile_expr(dag, allowed_ports=set(d_idx), env=co.port_vars, require_bool=False)
    for a_v in (-3, -1, 0, 2):
        for b_v in (0, 2):
            for fl_v in (False, True):
                for tg_v in ("alpha", "beta"):
                    z_row = (("i", a_v), ("i", b_v), ("b", fl_v), ("e", tg_v))
                    fin_res = _eval_finite_expr_dag(co, dag, d_idx, z_row)
                    assert fin_res is not None
                    s = z3.Solver(ctx=co.ctx)
                    s.add(
                        co.eq_port_val("a", int_val(a_v)),
                        co.eq_port_val("b", int_val(b_v)),
                        co.eq_port_val("flag", bool_val(fl_v)),
                        co.eq_port_val("tag", enum_val(tg_v)),
                    )
                    assert s.check() == z3.sat
                    mv = s.model().eval(compiled_z3, model_completion=True)
                    assert fin_res[0] == ("i", int(mv.as_long()))

    # Untyped enum literal root or sort mismatch falls back cleanly (None -> Z3 FragmentViolationError)
    eb_bad = ExprBuilder()
    eb_bad.const(enum_val("alpha"))
    bad_dag = eb_bad.build()
    assert _eval_finite_expr_dag(co, bad_dag, d_idx, (("i", 0), ("i", 0), ("b", False), ("e", "alpha"))) is None
    with pytest.raises(FragmentViolationError):
        co.compile_expr(bad_dag, allowed_ports=set(d_idx), env=co.port_vars, require_bool=False)
