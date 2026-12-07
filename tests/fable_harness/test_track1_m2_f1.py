"""Milestone M2 Track-1 regression & differential suite for (F1) portfolio and finite_eval."""

from __future__ import annotations

import itertools
import json
import random
from typing import Any

import pytest
import z3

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
    EditRelationReplaceTag,
    EnumSort,
    ExposureDefect,
    ExprBuilder,
    ExprDAG,
    ExtRel,
    F1Counterexample,
    FiniteSetSort,
    FragmentViolationError,
    FullRel,
    IntRangeSort,
    IntSort,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    QProd,
    QuestionIR,
    RealSort,
    RelationEntry,
    ScalarPortSort,
    SMTRel,
    SymFiniteRel,
    TimeoutDiagnostic,
    TransportIR,
    TupleSort,
    bitset_val,
    bool_val,
    enum_val,
    eq_const_dag,
    int_val,
    real_val,
    tuple_val,
)
import fable_harness.kernel.f1_portfolio as f1_mod
from fable_harness.kernel import (
    KernelResourceCaps,
    check_account,
    check_f1_single_subset,
    classify_f1_domain,
    connected_clusters_gamma,
    extract_minimal_failing_subset,
    validate_static_and_algebra,
    verify_f1_portfolio,
)
from fable_harness.kernel.f1_portfolio import (
    _check_f1_single_subset_compiled,
    _collect_qe_result,
    _stage1_folded_forward,
    _stage4_finite_mbqi_cluster,
    _stage4_lra_cegar_cluster,
    compile_port_map_with_defs,
)
from fable_harness.kernel.finite_eval import (
    _intersecting_sub_bg,
    try_finite_verify_f1_portfolio,
)
from tests.fable_harness.m2_witness_builders import (
    build_finite_coupled_pass,
    build_w3_01a_obs_table,
)


# ---------------------------------------------------------------------------
# Local builders & independent exhaustive-set (F1) oracle
# ---------------------------------------------------------------------------


def _var_dag(port_id: str) -> ExprDAG:
    b = ExprBuilder()
    b.var(port_id)
    return b.build()


def _eq_dag(p1: str, p2: str) -> ExprDAG:
    b = ExprBuilder()
    b.eq(b.var(p1), b.var(p2))
    return b.build()


def _eq_real_dag(port_id: str, num: int, den: int = 1) -> ExprDAG:
    b = ExprBuilder()
    b.eq(b.var(port_id), b.real_const(num, den))
    return b.build()


def _range_real_dag(port_id: str, lo: tuple[int, int], hi: tuple[int, int]) -> ExprDAG:
    b = ExprBuilder()
    b.and_(
        b.ge(b.var(port_id), b.real_const(*lo)),
        b.le(b.var(port_id), b.real_const(*hi)),
    )
    return b.build()


def _true_dag(port_id: str) -> ExprDAG:
    b = ExprBuilder()
    b.eq(b.var(port_id), b.var(port_id))
    return b.build()


def _make_simple_ext_or_sym_org(
    org_id: str,
    ports: list[PortDecl],
    comps: list[CompDecl],
    rels: list[RelationEntry],
    *,
    edits: list[EditDecl] | None = None,
    boundaries: list[str] | None = None,
) -> OrganizationIR:
    return OrganizationIR(
        org_id=org_id,
        ports=ports,
        components=comps,
        boundaries=boundaries or ["b0"],
        identity_edit="1",
        edits=edits or [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=rels,
    )


def _make_transport(
    tid: str,
    d_org: OrganizationIR,
    e_org: OrganizationIR,
    lam: list[AnchorMapEntry],
    pi: list[PortMapEntry],
    pairs: list[tuple[str, str]] | None = None,
) -> TransportIR:
    edits = sorted({a for a, _ in (pairs or [("1", "b0")])})
    bnds = sorted({b for _, b in (pairs or [("1", "b0")])})
    return TransportIR(
        transport_id=tid,
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit=e, dst_edit=e) for e in edits],
        sigma=[BoundaryMapEntry(src_boundary=b, dst_boundary=b) for b in bnds],
        lam=lam,
        pi=pi,
    )


def _exhaustive_f1_oracle(
    d_org: OrganizationIR,
    e_org: OrganizationIR,
    transport: TransportIR,
    gamma: list[str],
    pairs: list[tuple[str, str]],
    sub_bg: list[str] = (),  # type: ignore[assignment]
    cfs_semantics_mode: str = "strengthened_v1",
) -> tuple[bool, int | None]:
    """Independent brute-force (F1) oracle enumerating ALL 2^|Gamma| - 1 nonempty subsets."""
    co_d = validate_static_and_algebra(d_org)
    co_e = validate_static_and_algebra(e_org)
    tau_map = {m.src_edit: m.dst_edit for m in transport.tau}
    sig_map = {m.src_boundary: m.dst_boundary for m in transport.sigma}
    sub_bg_list = list(sub_bg)

    for a, b in pairs:
        ta, sb = tau_map[a], sig_map[b]
        for sz in range(1, len(gamma) + 1):
            for sub in itertools.combinations(gamma, sz):
                ok, _, _ = check_f1_single_subset(
                    co_d,
                    co_e,
                    transport,
                    list(sub),
                    a,
                    b,
                    ta,
                    sb,
                    subnetwork_background=sub_bg_list,
                    cfs_semantics_mode=cfs_semantics_mode,  # type: ignore[arg-type]
                )
                assert ok is not None
                if not ok:
                    return False, sz
    return True, None


class _FakeClock:
    """Deterministic monotonic fake clock returning milliseconds -> seconds."""

    def __init__(self, step_ms: float = 0.0) -> None:
        self.now_ms = 0.0
        self.step_ms = step_ms

    def advance(self, delta_ms: float) -> None:
        self.now_ms += delta_ms

    def __call__(self) -> float:
        val = self.now_ms / 1000.0
        self.now_ms += self.step_ms
        return val


# ---------------------------------------------------------------------------
# T1-1a (BUG-01): finite_eval._intersecting_sub_bg transitive closure
# ---------------------------------------------------------------------------


def test_t1_1a_finite_eval_transitive_subnetwork_background_closure() -> None:
    """BUG-01: Transitive fixed-point _intersecting_sub_bg matches Z3 on chains and cycles."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    def _build_chain_case(
        d_rows: list[list[Any]],
        k1_rows: list[list[Any]] | None,
        *,
        reverse_bg_order: bool = False,
        cyclic: bool = False,
        disconnected_bg: bool = False,
        symbolic: bool = False,
    ) -> tuple[OrganizationIR, OrganizationIR, TransportIR, list[str], list[str], list[tuple[str, str]]]:
        d_spec = (
            SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u1", 0))
            if symbolic and len(d_rows) == 1
            else ExtRel(kind="ext_rel", rows=d_rows)
        )
        d_org = _make_simple_ext_or_sym_org(
            "D_chain",
            [PortDecl(port_id="u1", sort=b01)],
            [CompDecl(comp_id="j1", footprint=["u1"])],
            [RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=d_spec)],
        )
        e_ports = [PortDecl(port_id=p, sort=b01) for p in ("w1", "w2", "w3")]
        e_comps = [
            CompDecl(comp_id="k1", footprint=["w1"]),
            CompDecl(comp_id="bg1", footprint=["w1", "w2"]),
            CompDecl(comp_id="bg2", footprint=["w2", "w3"]),
        ]
        k1_spec = FullRel(kind="full_rel") if k1_rows is None else ExtRel(kind="ext_rel", rows=k1_rows)
        bg1_spec = (
            SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag("w1", "w2"))
            if symbolic
            else ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])
        )
        bg2_rows = [[int_val(0), int_val(0)]]
        if cyclic:
            bg2_rows = [[int_val(0), int_val(0)]]
        bg2_spec = (
            SymFiniteRel(
                kind="sym_finite_rel",
                expr=(lambda b: (b.and_(b.eq(b.var("w2"), b.int_const(0)), b.eq(b.var("w3"), b.int_const(0))), b.build())[1])(ExprBuilder()),
            )
            if symbolic
            else ExtRel(kind="ext_rel", rows=bg2_rows)
        )
        rels = [
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=k1_spec),
            RelationEntry(comp_id="bg1", edit_id="1", boundary_id="b0", spec=bg1_spec),
            RelationEntry(comp_id="bg2", edit_id="1", boundary_id="b0", spec=bg2_spec),
        ]
        if cyclic:
            e_comps.append(CompDecl(comp_id="bg3", footprint=["w3", "w2"]))
            rels.append(
                RelationEntry(
                    comp_id="bg3",
                    edit_id="1",
                    boundary_id="b0",
                    spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)]]),
                )
            )
        if disconnected_bg:
            e_ports.extend([PortDecl(port_id="w_ext1", sort=b01), PortDecl(port_id="w_ext2", sort=b01)])
            e_comps.append(CompDecl(comp_id="bg_disc", footprint=["w_ext1", "w_ext2"]))
            rels.append(
                RelationEntry(
                    comp_id="bg_disc",
                    edit_id="1",
                    boundary_id="b0",
                    spec=ExtRel(kind="ext_rel", rows=[]),
                )
            )
        e_org = _make_simple_ext_or_sym_org("E_chain", e_ports, e_comps, rels)
        transport = _make_transport(
            "t_chain",
            d_org,
            e_org,
            [AnchorMapEntry(model_comp="k1", target_comps=["j1"])],
            [PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1"))],
        )
        sub_bg = ["bg2", "bg1"] if reverse_bg_order else ["bg1", "bg2"]
        if cyclic:
            sub_bg = ["bg3", "bg2", "bg1"] if reverse_bg_order else ["bg1", "bg2", "bg3"]
        if disconnected_bg:
            sub_bg.append("bg_disc")
        return d_org, e_org, transport, ["k1"], sub_bg, [("1", "b0")]

    # Case A (False-certification trap): D(u1 in {0, 1}) vs E(k1=FullRel, bg1(w1==w2), bg2(w2=0,w3=0))
    d_a, e_a, t_a, g_a, sb_a, p_a = _build_chain_case([[int_val(0)], [int_val(1)]], None)
    co_da, co_ea = validate_static_and_algebra(d_a), validate_static_and_algebra(e_a)
    assert _intersecting_sub_bg(co_ea, ["k1"], sb_a) == ["bg1", "bg2"]
    res_fin_a = try_finite_verify_f1_portfolio(
        co_da, co_ea, t_a, g_a, sb_a, p_a, {"1": "1"}, {"b0": "b0"}, [["k1"]], "strengthened_v1", KernelResourceCaps()
    )
    assert res_fin_a is not None
    assert res_fin_a[0] is False
    assert res_fin_a[1] is not None and res_fin_a[1].direction == "forward"
    assert res_fin_a[1].subset_U == ["k1"]
    assert res_fin_a[2]["exposure_complete"] is True
    v_a = verify_f1_portfolio(co_da, co_ea, t_a, g_a, p_a, subnetwork_background=sb_a)
    assert v_a.status == "refuted"
    assert isinstance(v_a.counterexample, F1Counterexample)
    assert v_a.counterexample.direction == "forward"
    assert v_a.counterexample.subset_U == ["k1"]

    # Case B (False-refutation trap): D(u1 == 0) vs E(k1=FullRel, bg1, bg2 forces w1=0)
    for rev in (False, True):
        for cyc in (False, True):
            d_b, e_b, t_b, g_b, sb_b, p_b = _build_chain_case(
                [[int_val(0)]], None, reverse_bg_order=rev, cyclic=cyc
            )
            co_db, co_eb = validate_static_and_algebra(d_b), validate_static_and_algebra(e_b)
            expected_bg = sorted(sb_b, reverse=not rev) if not cyc else (["bg3", "bg2", "bg1"] if rev else ["bg1", "bg2", "bg3"])
            assert set(_intersecting_sub_bg(co_eb, ["k1"], sb_b)) == set(expected_bg)
            v_fin_b = verify_f1_portfolio(co_db, co_eb, t_b, g_b, p_b, subnetwork_background=sb_b)
            assert v_fin_b.status == "certified"
            ok_z3, _, _ = check_f1_single_subset(
                co_db, co_eb, t_b, ["k1"], "1", "b0", "1", "b0", subnetwork_background=sb_b, timeout_ms=50
            )
            assert ok_z3 is True

    # Case C: 3-hop chain + disconnected empty bg_disc (must NOT activate bg_disc)
    d_c, e_c, t_c, g_c, sb_c, p_c = _build_chain_case(
        [[int_val(0)]], None, reverse_bg_order=True, cyclic=True, disconnected_bg=True
    )
    co_dc, co_ec = validate_static_and_algebra(d_c), validate_static_and_algebra(e_c)
    assert "bg_disc" not in _intersecting_sub_bg(co_ec, ["k1"], sb_c)
    v_c = verify_f1_portfolio(co_dc, co_ec, t_c, g_c, p_c, subnetwork_background=sb_c)
    assert v_c.status == "certified"


# ---------------------------------------------------------------------------
# T1-1b (BUG-02): Stage 4 transitive _sub_bg_groups in MBQI & QF_LRA CEGAR
# ---------------------------------------------------------------------------


def test_t1_1b_stage4_transitive_subnetwork_background_finite_and_lra() -> None:
    """BUG-02: Stage 4 finite MBQI & QF_LRA CEGAR handle multi-hop sub_bg without false refutes."""
    # 1. Finite MBQI |C_r| = 4 with SymFiniteRel + EnumSort + BV(12) + 2-hop bg1->bg2
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    es = EnumSort(kind="enum", symbols=["low", "high"])
    bv12 = FiniteSetSort(kind="finite_set", universe_size=12)

    d_fin = _make_simple_ext_or_sym_org(
        "D_s4_2hop_fin",
        [
            PortDecl(port_id="u0", sort=b01),
            PortDecl(port_id="u1", sort=b01),
            PortDecl(port_id="u2", sort=b01),
            PortDecl(port_id="u3", sort=b01),
            PortDecl(port_id="ue", sort=es),
            PortDecl(port_id="ubv", sort=bv12),
        ],
        [
            CompDecl(comp_id="j0", footprint=["u0", "u1"]),
            CompDecl(comp_id="j1", footprint=["u1", "u2"]),
            CompDecl(comp_id="j2", footprint=["u2", "u3"]),
            CompDecl(comp_id="j3", footprint=["u3", "ue", "ubv"]),
        ],
        [
            RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u0", 0))),
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_true_dag("u1"))),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_true_dag("u2"))),
            RelationEntry(comp_id="j3", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_true_dag("u3"))),
        ],
    )
    b_bg1 = ExprBuilder()
    b_bg1.eq(b_bg1.var("w0"), b_bg1.var("w_mid"))
    b_bg2 = ExprBuilder()
    b_bg2.and_(b_bg2.eq(b_bg2.var("w_mid"), b_bg2.int_const(0)), b_bg2.eq(b_bg2.var("w_end"), b_bg2.int_const(0)))
    e_fin = _make_simple_ext_or_sym_org(
        "E_s4_2hop_fin",
        [
            PortDecl(port_id="w0", sort=b01),
            PortDecl(port_id="w1", sort=b01),
            PortDecl(port_id="w2", sort=b01),
            PortDecl(port_id="w3", sort=b01),
            PortDecl(port_id="we", sort=es),
            PortDecl(port_id="wbv", sort=bv12),
            PortDecl(port_id="w_mid", sort=b01),
            PortDecl(port_id="w_end", sort=b01),
        ],
        [
            CompDecl(comp_id="k0", footprint=["w0", "w1"]),
            CompDecl(comp_id="k1", footprint=["w1", "w2"]),
            CompDecl(comp_id="k2", footprint=["w2", "w3"]),
            CompDecl(comp_id="k3", footprint=["w3", "we", "wbv"]),
            CompDecl(comp_id="bg1", footprint=["w0", "w_mid"]),
            CompDecl(comp_id="bg2", footprint=["w_mid", "w_end"]),
        ],
        [
            RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k3", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="bg1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_bg1.build())),
            RelationEntry(comp_id="bg2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_bg2.build())),
        ],
    )
    t_fin = _make_transport(
        "t_s4_2hop_fin",
        d_fin,
        e_fin,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(4)],
        [
            PortMapEntry(target_port=ew, source_ports=[du], value_map=None, expr_map=_var_dag(du))
            for du, ew in [("u0", "w0"), ("u1", "w1"), ("u2", "w2"), ("u3", "w3"), ("ue", "we"), ("ubv", "wbv")]
        ],
    )
    co_df, co_ef = validate_static_and_algebra(d_fin), validate_static_and_algebra(e_fin)
    v_fin = verify_f1_portfolio(
        co_df, co_ef, t_fin, ["k0", "k1", "k2", "k3"], [("1", "b0")], subnetwork_background=["bg2", "bg1"]
    )
    assert v_fin.status == "certified"
    det_fin = json.loads(v_fin.details_json)
    assert "stage4_finite_mbqi" in det_fin["stages_used"]
    assert "stage4_per_subset" not in det_fin["stages_used"]

    # 2. QF_LRA CEGAR |C_r| = 7 with 2-hop bg1(w0, w_mid) -> bg2(w_mid, w_end) forcing w0 == 1
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)
    n_lra = 7
    def _pair_range_dag(p1: str, p2: str, lo: tuple[int, int], hi: tuple[int, int]) -> ExprDAG:
        b = ExprBuilder()
        b.and_(
            b.ge(b.var(p1), b.real_const(*lo)),
            b.and_(
                b.le(b.var(p1), b.real_const(*hi)),
                b.and_(b.ge(b.var(p2), b.real_const(*lo)), b.le(b.var(p2), b.real_const(*hi))),
            ),
        )
        return b.build()

    d_lra = _make_simple_ext_or_sym_org(
        "D_s4_2hop_lra",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(n_lra + 1)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"]) for i in range(n_lra)],
        [
            RelationEntry(
                comp_id="j0",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(
                    kind="smt_rel",
                    fragment="QF_LRA",
                    expr=(lambda b: (b.and_(b.eq(b.var("u0"), b.real_const(1, 1)), b.le(b.var("u1"), b.real_const(2, 1))), b.build())[1])(ExprBuilder()),
                ),
            )
        ]
        + [
            RelationEntry(
                comp_id=f"j{i}",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_pair_range_dag(f"u{i}", f"u{i + 1}", (0, 1), (2, 1))),
            )
            for i in range(1, n_lra)
        ],
    )
    b_lra_bg1 = ExprBuilder()
    b_lra_bg1.eq(b_lra_bg1.var("w0"), b_lra_bg1.var("w_mid"))
    b_lra_bg2 = ExprBuilder()
    b_lra_bg2.and_(
        b_lra_bg2.eq(b_lra_bg2.var("w_mid"), b_lra_bg2.real_const(1, 1)),
        b_lra_bg2.eq(b_lra_bg2.var("w_end"), b_lra_bg2.real_const(1, 1)),
    )
    e_lra = _make_simple_ext_or_sym_org(
        "E_s4_2hop_lra",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n_lra + 1)]
        + [PortDecl(port_id="w_mid", sort=rs), PortDecl(port_id="w_end", sort=rs)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(n_lra)]
        + [CompDecl(comp_id="bg1", footprint=["w0", "w_mid"]), CompDecl(comp_id="bg2", footprint=["w_mid", "w_end"])],
        [
            RelationEntry(
                comp_id=f"k{i}",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_pair_range_dag(f"w{i}", f"w{i + 1}", (0, 1), (2, 1))),
            )
            for i in range(n_lra)
        ]
        + [
            RelationEntry(comp_id="bg1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_lra_bg1.build())),
            RelationEntry(comp_id="bg2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_lra_bg2.build())),
        ],
    )
    t_lra = _make_transport(
        "t_s4_2hop_lra",
        d_lra,
        e_lra,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n_lra)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n_lra + 1)],
    )
    co_dl, co_el = validate_static_and_algebra(d_lra), validate_static_and_algebra(e_lra)
    v_lra = verify_f1_portfolio(
        co_dl,
        co_el,
        t_lra,
        [f"k{i}" for i in range(n_lra)],
        [("1", "b0")],
        subnetwork_background=["bg2", "bg1"],
    )
    assert v_lra.status == "certified"
    det_lra = json.loads(v_lra.details_json)
    assert "stage4_lra_cegar_qe" in det_lra["stages_used"]
    assert "stage4_lra_per_subset_qe" not in det_lra["stages_used"]

    # 3. 2-hop sub_bg backward refutation in QF_LRA CEGAR (bg2 lifts restriction so w0=0 is allowed in E while D requires u0=1)
    e_lra_b = _make_simple_ext_or_sym_org(
        "E_s4_2hop_lra_bad",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n_lra + 1)]
        + [PortDecl(port_id="w_mid", sort=rs), PortDecl(port_id="w_end", sort=rs)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(n_lra)]
        + [CompDecl(comp_id="bg1", footprint=["w0", "w_mid"]), CompDecl(comp_id="bg2", footprint=["w_mid", "w_end"])],
        [
            RelationEntry(
                comp_id=f"k{i}",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_pair_range_dag(f"w{i}", f"w{i + 1}", (0, 1), (2, 1))),
            )
            for i in range(n_lra)
        ]
        + [
            RelationEntry(comp_id="bg1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_lra_bg1.build())),
            RelationEntry(comp_id="bg2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_pair_range_dag("w_mid", "w_end", (0, 1), (2, 1)))),
        ],
    )
    t_lra_b = _make_transport(
        "t_s4_2hop_lra_bad",
        d_lra,
        e_lra_b,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n_lra)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n_lra + 1)],
    )
    v_lra_b = verify_f1_portfolio(
        co_dl,
        validate_static_and_algebra(e_lra_b),
        t_lra_b,
        [f"k{i}" for i in range(n_lra)],
        [("1", "b0")],
        subnetwork_background=["bg2", "bg1"],
    )
    assert v_lra_b.status == "refuted" and isinstance(v_lra_b.counterexample, F1Counterexample)
    assert v_lra_b.counterexample.direction == "backward"
    assert json.loads(v_lra_b.details_json)["exposure_complete"] is True


# ---------------------------------------------------------------------------
# T1-1c (BUG-02): extract_minimal_failing_subset & caller fallthroughs
# ---------------------------------------------------------------------------


def test_t1_1c_extract_minimal_failing_subset_passing_raw_subset_and_callers(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """BUG-02: extract_minimal_failing_subset never emits bogus CEX when raw_subset passes."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    n_comp = 7
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)

    # Finite passing 3-component org (with SymFiniteRel so Z3 paths run when finite fast-path bypassed)
    d_org = _make_simple_ext_or_sym_org(
        "D_t11c",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(4)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"]) for i in range(3)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag(f"u{i}", f"u{i + 1}"))) for i in range(3)],
    )
    e_org = _make_simple_ext_or_sym_org(
        "E_t11c",
        [PortDecl(port_id=f"w{i}", sort=b01) for i in range(4)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(3)],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag(f"w{i}", f"w{i + 1}"))) for i in range(3)],
    )
    t_org = _make_transport(
        "t_t11c",
        d_org,
        e_org,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(4)],
    )
    co_d, co_e = validate_static_and_algebra(d_org), validate_static_and_algebra(e_org)

    # 1. Direct calls on empty and passing raw_subsets
    assert extract_minimal_failing_subset(co_d, co_e, t_org, [], "1", "b0", "1", "b0") == (None, None, False)
    assert extract_minimal_failing_subset(co_d, co_e, t_org, ["k0"], "1", "b0", "1", "b0") == (None, None, False)
    assert extract_minimal_failing_subset(co_d, co_e, t_org, ["k0", "k1", "k2"], "1", "b0", "1", "b0") == (None, None, False)

    # 2. Timeout during shrinker must return non-None list[str] for schema-valid TimeoutDiagnostic
    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_check_f1_single_subset_compiled", lambda **kwargs: (None, "timeout_forward", None))
        for raw_sub in (["k0"], ["k0", "k1", "k2"]):
            u_to, cex_to, timed_out = extract_minimal_failing_subset(co_d, co_e, t_org, raw_sub, "1", "b0", "1", "b0")
            assert timed_out is True
            assert isinstance(u_to, list) and len(u_to) >= 1
            assert cex_to is None
            td = TimeoutDiagnostic(
                kind="timeout_diagnostic",
                stage="f1_shrink_forward",
                elapsed_ms=1.0,
                limit_ms=10.0,
                partial_subset_checked=u_to,
            )
            assert td.partial_subset_checked == u_to

    dummy_cex = F1Counterexample(
        kind="f1_counterexample",
        subset_U=["k0", "k1", "k2"],
        raw_subset=["k0", "k1", "k2"],
        edit_id="1",
        boundary_id="b0",
        direction="backward",
        y_witness=[],
        z_witness=None,
    )

    # 3a. Spurious Stage 1 return -> verify_f1_portfolio does NOT use fwd_cex and does NOT set stage1_certified_fwd=True
    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_stage1_folded_forward", lambda *a, **kw: (False, ["k0", "k1", "k2"], dummy_cex))
        v_s1 = verify_f1_portfolio(co_d, co_e, t_org, ["k0", "k1", "k2"], [("1", "b0")])
        assert v_s1.status == "certified"

    # 3b. Spurious Stage 4 finite MBQI return on |C_r|=4 -> falls through to stage4_per_subset and certifies
    d_org4 = _make_simple_ext_or_sym_org(
        "D_t11c_4",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(5)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"]) for i in range(4)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag(f"u{i}", f"u{i + 1}"))) for i in range(4)],
    )
    e_org4 = _make_simple_ext_or_sym_org(
        "E_t11c_4",
        [PortDecl(port_id=f"w{i}", sort=b01) for i in range(5)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(4)],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag(f"w{i}", f"w{i + 1}"))) for i in range(4)],
    )
    t_org4 = _make_transport(
        "t_t11c_4",
        d_org4,
        e_org4,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(4)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(5)],
    )
    co_d4, co_e4 = validate_static_and_algebra(d_org4), validate_static_and_algebra(e_org4)
    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_stage4_finite_mbqi_cluster", lambda *a, **kw: (False, ["k0", "k1", "k2"], dummy_cex))
        v_s4f = verify_f1_portfolio(co_d4, co_e4, t_org4, ["k0", "k1", "k2", "k3"], [("1", "b0")])
        assert v_s4f.status == "certified"
        assert "stage4_per_subset" in json.loads(v_s4f.details_json)["stages_used"]

    # 3c. Spurious Stage 4 LRA CEGAR return on |C_r|=7 -> falls through to stage4_lra_per_subset_qe and certifies
    d_lra = _make_simple_ext_or_sym_org(
        "D_t11c_lra",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(n_comp + 1)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"]) for i in range(n_comp)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (1, 1)))) for i in range(n_comp)],
    )
    e_lra = _make_simple_ext_or_sym_org(
        "E_t11c_lra",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n_comp + 1)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(n_comp)],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"w{i}", (0, 1), (1, 1)))) for i in range(n_comp)],
    )
    t_lra = _make_transport(
        "t_t11c_lra",
        d_lra,
        e_lra,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n_comp)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n_comp + 1)],
    )
    co_dl, co_el = validate_static_and_algebra(d_lra), validate_static_and_algebra(e_lra)
    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_stage4_lra_cegar_cluster", lambda *a, **kw: (False, ["k0", "k1", "k2"], dummy_cex))
        v_s4l = verify_f1_portfolio(co_dl, co_el, t_lra, [f"k{i}" for i in range(n_comp)], [("1", "b0")])
        assert v_s4l.status == "certified"
        assert "stage4_lra_per_subset_qe" in json.loads(v_s4l.details_json)["stages_used"]


# ---------------------------------------------------------------------------
# T1-1d (Option 1 / STAGE1_ANYPORT_TRAP / BUG-03 / 8 Stage-4 fragments / QE guard)
# ---------------------------------------------------------------------------


def test_t1_1d_stage1_anyport_trap_and_stage4_forward_checks(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Option 1 / BUG-03.1 & 03.2 / STAGE1_ANYPORT_TRAP / 8 Stage 4 fragments + QE leak guard."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)

    # 1. STAGE1_ANYPORT_TRAP (SymFiniteRel & QF_LRA): D(u1==0, u2==0) vs E(k1(w1), k2(w2), k_bg(w1==w2))
    for use_lra in (False, True):
        sort_t = rs if use_lra else b01
        d_tr = _make_simple_ext_or_sym_org(
            "D_trap",
            [PortDecl(port_id="u1", sort=sort_t), PortDecl(port_id="u2", sort=sort_t)],
            [CompDecl(comp_id="j1", footprint=["u1"]), CompDecl(comp_id="j2", footprint=["u2"])],
            [
                RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_eq_real_dag("u1", 0)) if use_lra else SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u1", 0))),
                RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_eq_real_dag("u2", 0)) if use_lra else SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u2", 0))),
            ],
        )
        e_tr = _make_simple_ext_or_sym_org(
            "E_trap",
            [PortDecl(port_id="w1", sort=sort_t), PortDecl(port_id="w2", sort=sort_t)],
            [CompDecl(comp_id="k1", footprint=["w1"]), CompDecl(comp_id="k2", footprint=["w2"]), CompDecl(comp_id="k_bg", footprint=["w1", "w2"])],
            [
                RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_eq_real_dag("w1", 0)) if use_lra else SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w1", 0))),
                RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_eq_real_dag("w2", 0)) if use_lra else SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w2", 0))),
                RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_eq_dag("w1", "w2")) if use_lra else SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag("w1", "w2"))),
            ],
        )
        t_tr = _make_transport(
            "t_trap",
            d_tr,
            e_tr,
            [AnchorMapEntry(model_comp="k1", target_comps=["j1"]), AnchorMapEntry(model_comp="k2", target_comps=["j2"])],
            [PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1")), PortMapEntry(target_port="w2", source_ports=["u2"], value_map=None, expr_map=_var_dag("u2"))],
        )
        v_tr = verify_f1_portfolio(
            validate_static_and_algebra(d_tr),
            validate_static_and_algebra(e_tr),
            t_tr,
            ["k1", "k2"],
            [("1", "b0")],
            subnetwork_background=["k_bg"],
        )
        assert v_tr.status == "certified"

    # 2. BUG-03.1 (has_ext_bg_ports=True, |U|=3 forward fail ONLY — singletons & pairs pass):
    #    2a. Finite MBQI |C_r|=3 (has_ext_bg_ports=True, |U|=3 forward fail)
    d_b31_f = _make_simple_ext_or_sym_org(
        "D_b31_fin",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(3)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(3)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(f"u{i}", 1))) for i in range(3)],
    )
    b_f31 = ExprBuilder()
    b_f31.and_(
        b_f31.eq(b_f31.var("w_ext"), b_f31.int_const(1)),
        b_f31.not_(b_f31.and_(b_f31.eq(b_f31.var("w0"), b_f31.int_const(1)), b_f31.and_(b_f31.eq(b_f31.var("w1"), b_f31.int_const(1)), b_f31.eq(b_f31.var("w2"), b_f31.int_const(1))))),
    )
    e_b31_f = _make_simple_ext_or_sym_org(
        "E_b31_fin",
        [PortDecl(port_id=f"w{i}", sort=b01) for i in range(3)] + [PortDecl(port_id="w_ext", sort=b01)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(3)] + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w_ext"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(f"w{i}", 1))) for i in range(3)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_f31.build()))],
    )
    t_b31_f = _make_transport(
        "t_b31_fin",
        d_b31_f,
        e_b31_f,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)],
    )
    v_b31_f = verify_f1_portfolio(
        validate_static_and_algebra(d_b31_f),
        validate_static_and_algebra(e_b31_f),
        t_b31_f,
        ["k0", "k1", "k2"],
        [("1", "b0")],
        subnetwork_background=["k_bg"],
    )
    assert v_b31_f.status == "refuted"
    assert isinstance(v_b31_f.counterexample, F1Counterexample)
    assert v_b31_f.counterexample.direction == "forward"
    assert v_b31_f.counterexample.subset_U == ["k0", "k1", "k2"]

    # 2b. BUG-03.1 QF_LRA CEGAR |C_r|=7 (has_ext_bg_ports=True, |U|=3 forward fail)
    #     u_i in [0, 2]; k_i in [0, 2]; bg(w0, w1, w2, w_ext): w0+w1+w2 <= 4 + w_ext & w_ext <= 1 (max sum = 5, while D allows (2,2,2)=6!)
    #     Wait: for any |U| <= 2, at most two of w0,w1,w2 are pinned (max sum <= 4 <= 5 -> PASSES!). For U={k0,k1,k2}, (2,2,2)=6 > 5 -> FAILS forward!
    def _hub_pair_dag(p1: str, p2: str) -> ExprDAG:
        b = ExprBuilder()
        b.and_(b.le(b.var(p1), b.real_const(2, 1)), b.le(b.var(p2), b.real_const(1, 1)))
        return b.build()

    n7 = 7
    b_l31 = ExprBuilder()
    b_l31.and_(
        b_l31.le(b_l31.var("w_ext"), b_l31.real_const(1, 1)),
        b_l31.le(
            b_l31.add(b_l31.var("w0"), b_l31.add(b_l31.var("w1"), b_l31.var("w2"))),
            b_l31.add(b_l31.real_const(4, 1), b_l31.var("w_ext")),
        ),
    )
    d_b31_l = _make_simple_ext_or_sym_org(
        "D_b31_lra_coupled",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(n7)] + [PortDecl(port_id="u_hub", sort=rs)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "u_hub"]) for i in range(n7)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_hub_pair_dag(f"u{i}", "u_hub"))) for i in range(n7)],
    )
    e_b31_l = _make_simple_ext_or_sym_org(
        "E_b31_lra_coupled",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n7)] + [PortDecl(port_id="w_hub", sort=rs), PortDecl(port_id="w_ext", sort=rs)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "w_hub"]) for i in range(n7)]
        + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w_ext"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_hub_pair_dag(f"w{i}", "w_hub"))) for i in range(n7)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_l31.build()))],
    )
    t_b31_l = _make_transport(
        "t_b31_lra_coupled",
        d_b31_l,
        e_b31_l,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n7)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n7)]
        + [PortMapEntry(target_port="w_hub", source_ports=["u_hub"], value_map=None, expr_map=_var_dag("u_hub"))],
    )
    v_b31_l = verify_f1_portfolio(
        validate_static_and_algebra(d_b31_l),
        validate_static_and_algebra(e_b31_l),
        t_b31_l,
        [f"k{i}" for i in range(n7)],
        [("1", "b0")],
        subnetwork_background=["k_bg"],
    )
    assert v_b31_l.status == "refuted"
    assert isinstance(v_b31_l.counterexample, F1Counterexample)
    assert v_b31_l.counterexample.direction == "forward"
    assert len(v_b31_l.counterexample.subset_U) == 3

    # Also test _stage4_lra_cegar_cluster directly with free_ports == [] (max_subset_size=None and 4)
    co_dl_np, co_el_np = validate_static_and_algebra(d_b31_l), validate_static_and_algebra(
        _make_simple_ext_or_sym_org(
            "E_b31_lra_nofree",
            [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n7)] + [PortDecl(port_id="w_hub", sort=rs)],
            [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "w_hub"]) for i in range(n7)]
            + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w3"])],
            [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_hub_pair_dag(f"w{i}", "w_hub"))) for i in range(n7)]
            + [
                RelationEntry(
                    comp_id="k_bg",
                    edit_id="1",
                    boundary_id="b0",
                    spec=SMTRel(
                        kind="smt_rel",
                        fragment="QF_LRA",
                        expr=(lambda b: (b.le(b.add(b.var("w0"), b.add(b.var("w1"), b.add(b.var("w2"), b.var("w3")))), b.real_const(5, 1)), b.build())[1])(ExprBuilder()),
                    ),
                )
            ],
        )
    )
    co_dl_np, co_el_np = f1_mod.ensure_shared_context(co_dl_np, co_el_np)
    y_nf, _, _ = co_el_np.make_fresh_port_env("__nf_y")
    for max_s in (None, 4):
        ok_nf, u_nf, cex_nf = _stage4_lra_cegar_cluster(
            co_dl_np,
            co_el_np,
            t_b31_l,
            [f"k{i}" for i in range(n7)],
            ["k_bg"],
            "1",
            "b0",
            "1",
            "b0",
            f1_mod.time.perf_counter(),
            KernelResourceCaps(),
            y_nf,
            max_subset_size=max_s,
        )
        assert ok_nf is False and cex_nf is not None and cex_nf.direction == "forward"
        assert u_nf is not None and 3 <= len(u_nf) <= (max_s or 7)

    # 3. BUG-03.2 (has_ext_bg_ports=False, sub_bg != [], pinned k_{n-1} bypasses Stage 1 bc_covered while {k0, k1, k2} fails forward!)
    #    Test both without and with w_{n-1} in k_bg.footprint (on k_{n-1} outside {k0, k1, k2}) so Stage 1 bc_covered directly fails to detect {k0, k1, k2}.
    for use_lra in (False, True):
        n_b32 = 7 if use_lra else 4
        sort_t = rs if use_lra else b01
        for bg_has_wn1 in (False, True):
            b_bg32 = ExprBuilder()
            if use_lra:
                b_bg32.le(b_bg32.add(b_bg32.var("w0"), b_bg32.add(b_bg32.var("w1"), b_bg32.var("w2"))), b_bg32.real_const(2, 1))
            else:
                b_bg32.not_(
                    b_bg32.and_(
                        b_bg32.eq(b_bg32.var("w0"), b_bg32.int_const(1)),
                        b_bg32.and_(b_bg32.eq(b_bg32.var("w1"), b_bg32.int_const(1)), b_bg32.eq(b_bg32.var("w2"), b_bg32.int_const(1))),
                    )
                )
            bg_fp = ["w0", "w1", "w2", f"w{n_b32 - 1}"] if bg_has_wn1 else ["w0", "w1", "w2"]
            e_b32 = _make_simple_ext_or_sym_org(
                f"E_b32_{use_lra}_{bg_has_wn1}",
                [PortDecl(port_id=f"w{i}", sort=sort_t) for i in range(n_b32)] + [PortDecl(port_id="w_hub", sort=sort_t)],
                [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "w_hub"]) for i in range(n_b32 - 1)]
                + [CompDecl(comp_id=f"k{n_b32 - 1}", footprint=["w0", f"w{n_b32 - 1}", "w_hub"])]
                + [CompDecl(comp_id="k_bg", footprint=bg_fp)],
                [
                    RelationEntry(
                        comp_id=f"k{i}",
                        edit_id="1",
                        boundary_id="b0",
                        spec=(
                            SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"w{i}", (0, 1), (1, 1)))
                            if use_lra
                            else FullRel(kind="full_rel")
                        ),
                    )
                    for i in range(n_b32 - 1)
                ]
                + [
                    RelationEntry(
                        comp_id=f"k{n_b32 - 1}",
                        edit_id="1",
                        boundary_id="b0",
                        spec=(
                            SMTRel(
                                kind="smt_rel",
                                fragment="QF_LRA",
                                expr=(lambda b: (b.and_(b.eq(b.var("w0"), b.real_const(0, 1)), b.eq(b.var(f"w{n_b32 - 1}"), b.real_const(0, 1))), b.build())[1])(ExprBuilder()),
                            )
                            if use_lra
                            else SymFiniteRel(
                                kind="sym_finite_rel",
                                expr=(lambda b: (b.and_(b.eq(b.var("w0"), b.int_const(0)), b.eq(b.var(f"w{n_b32 - 1}"), b.int_const(0))), b.build())[1])(ExprBuilder()),
                            )
                        ),
                    ),
                    RelationEntry(
                        comp_id="k_bg",
                        edit_id="1",
                        boundary_id="b0",
                        spec=(
                            SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_bg32.build())
                            if use_lra
                            else SymFiniteRel(kind="sym_finite_rel", expr=b_bg32.build())
                        ),
                    ),
                ],
            )
            d_b32_hub = _make_simple_ext_or_sym_org(
                f"D_b32_hub_{use_lra}_{bg_has_wn1}",
                [PortDecl(port_id=f"u{i}", sort=sort_t) for i in range(n_b32)] + [PortDecl(port_id="u_hub", sort=sort_t)],
                [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "u_hub"]) for i in range(n_b32 - 1)]
                + [CompDecl(comp_id=f"j{n_b32 - 1}", footprint=["u0", f"u{n_b32 - 1}", "u_hub"])],
                [
                    RelationEntry(
                        comp_id=f"j{i}",
                        edit_id="1",
                        boundary_id="b0",
                        spec=(
                            SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (1, 1)))
                            if use_lra
                            else SymFiniteRel(kind="sym_finite_rel", expr=_true_dag(f"u{i}"))
                        ),
                    )
                    for i in range(n_b32 - 1)
                ]
                + [
                    RelationEntry(
                        comp_id=f"j{n_b32 - 1}",
                        edit_id="1",
                        boundary_id="b0",
                        spec=(
                            SMTRel(
                                kind="smt_rel",
                                fragment="QF_LRA",
                                expr=(lambda b: (b.and_(b.eq(b.var("u0"), b.real_const(0, 1)), b.eq(b.var(f"u{n_b32 - 1}"), b.real_const(0, 1))), b.build())[1])(ExprBuilder()),
                            )
                            if use_lra
                            else SymFiniteRel(
                                kind="sym_finite_rel",
                                expr=(lambda b: (b.and_(b.eq(b.var("u0"), b.int_const(0)), b.eq(b.var(f"u{n_b32 - 1}"), b.int_const(0))), b.build())[1])(ExprBuilder()),
                            )
                        ),
                    )
                ],
            )
            t_b32 = _make_transport(
                f"t_b32_{use_lra}_{bg_has_wn1}",
                d_b32_hub,
                e_b32,
                [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n_b32)],
                [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n_b32)]
                + [PortMapEntry(target_port="w_hub", source_ports=["u_hub"], value_map=None, expr_map=_var_dag("u_hub"))],
            )
            v_b32 = verify_f1_portfolio(
                validate_static_and_algebra(d_b32_hub),
                validate_static_and_algebra(e_b32),
                t_b32,
                [f"k{i}" for i in range(n_b32)],
                [("1", "b0")],
                subnetwork_background=["k_bg"],
            )
            assert v_b32.status == "refuted"
            assert isinstance(v_b32.counterexample, F1Counterexample)
            assert v_b32.counterexample.direction == "forward"
            assert v_b32.counterexample.subset_U == ["k0", "k1", "k2"]

    # 4. Stage 4 remaining fragments & sorts with subnetwork_background:
    #    4a. BV(64) (FiniteSetSort(64), |C_r|=4) pass & forward fail
    bv64 = FiniteSetSort(kind="finite_set", universe_size=64)
    d_bv = _make_simple_ext_or_sym_org(
        "D_bv64",
        [PortDecl(port_id=f"u{i}", sort=bv64) for i in range(4)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "u0"]) if i > 0 else CompDecl(comp_id="j0", footprint=["u0"]) for i in range(4)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag(f"u{i}", f"u{i}"))) for i in range(4)],
    )
    e_bv_pass = _make_simple_ext_or_sym_org(
        "E_bv64_pass",
        [PortDecl(port_id=f"w{i}", sort=bv64) for i in range(4)] + [PortDecl(port_id="w_ext", sort=bv64)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "w0"]) if i > 0 else CompDecl(comp_id="k0", footprint=["w0"]) for i in range(4)]
        + [CompDecl(comp_id="k_bg", footprint=["w0", "w_ext"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")) for i in range(4)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_eq_dag("w0", "w_ext")))],
    )
    t_bv = _make_transport(
        "t_bv64",
        d_bv,
        e_bv_pass,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(4)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(4)],
    )
    assert verify_f1_portfolio(validate_static_and_algebra(d_bv), validate_static_and_algebra(e_bv_pass), t_bv, ["k0", "k1", "k2", "k3"], [("1", "b0")], subnetwork_background=["k_bg"]).status == "certified"

    b_bv_fail = ExprBuilder()
    b_bv_fail.and_(
        b_bv_fail.in_set(b_bv_fail.int_const(63), b_bv_fail.var("w_ext")),
        b_bv_fail.not_(
            b_bv_fail.and_(
                b_bv_fail.in_set(b_bv_fail.int_const(63), b_bv_fail.var("w0")),
                b_bv_fail.and_(
                    b_bv_fail.in_set(b_bv_fail.int_const(63), b_bv_fail.var("w1")),
                    b_bv_fail.in_set(b_bv_fail.int_const(63), b_bv_fail.var("w2")),
                ),
            )
        ),
    )
    d_bv_f = _make_simple_ext_or_sym_org(
        "D_bv64_fail",
        [PortDecl(port_id=f"u{i}", sort=bv64) for i in range(4)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(4)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=(lambda b, idx=i: (b.in_set(b.int_const(63), b.var(f"u{idx}")), b.build())[1])(ExprBuilder()))) for i in range(4)],
    )
    e_bv_f = _make_simple_ext_or_sym_org(
        "E_bv64_fail",
        [PortDecl(port_id=f"w{i}", sort=bv64) for i in range(4)] + [PortDecl(port_id="w_ext", sort=bv64)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(4)] + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w_ext"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=(lambda b, idx=i: (b.in_set(b.int_const(63), b.var(f"w{idx}")), b.build())[1])(ExprBuilder()))) for i in range(4)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_bv_fail.build()))],
    )
    t_bv_f = _make_transport(
        "t_bv64_fail",
        d_bv_f,
        e_bv_f,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(4)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(4)],
    )
    v_bvf = verify_f1_portfolio(validate_static_and_algebra(d_bv_f), validate_static_and_algebra(e_bv_f), t_bv_f, ["k0", "k1", "k2", "k3"], [("1", "b0")], subnetwork_background=["k_bg"])
    assert v_bvf.status == "refuted" and isinstance(v_bvf.counterexample, F1Counterexample) and v_bvf.counterexample.direction == "forward" and v_bvf.counterexample.subset_U == ["k0", "k1", "k2"]

    #    4b. TupleSort (Real, Bool) + Real ExprIte (Z3_OP_ITE) in QF_LRA |C_r|=7
    tup_rb = TupleSort(kind="tuple", field_sorts=[ScalarPortSort(sort=rs), ScalarPortSort(sort=BoolSort(kind="bool"))])
    b_pi_ite = ExprBuilder()
    b_pi_ite.ite(b_pi_ite.ge(b_pi_ite.var("u0"), b_pi_ite.real_const(1, 1)), b_pi_ite.real_const(1, 1), b_pi_ite.var("u0"))
    def _pair_range(p1: str, p2: str, lo: tuple[int, int], hi: tuple[int, int]) -> ExprDAG:
        b = ExprBuilder()
        b.and_(
            b.ge(b.var(p1), b.real_const(*lo)),
            b.and_(
                b.le(b.var(p1), b.real_const(*hi)),
                b.and_(b.ge(b.var(p2), b.real_const(*lo)), b.le(b.var(p2), b.real_const(*hi))),
            ),
        )
        return b.build()

    d_tup = _make_simple_ext_or_sym_org(
        "D_tup_ite",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(n7 + 1)] + [PortDecl(port_id="ut", sort=tup_rb)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"] + (["ut"] if i == 0 else [])) for i in range(n7)],
        [
            RelationEntry(
                comp_id="j0",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(
                    kind="smt_rel",
                    fragment="QF_LRA",
                    expr=(lambda b: (b.and_(b.ge(b.var("u0"), b.real_const(0, 1)), b.and_(b.le(b.var("u0"), b.real_const(2, 1)), b.and_(b.le(b.var("u1"), b.real_const(2, 1)), b.and_(b.eq(b.tuple_proj(b.var("ut"), 0), b.ite(b.ge(b.var("u0"), b.real_const(1, 1)), b.real_const(1, 1), b.var("u0"))), b.eq(b.tuple_proj(b.var("ut"), 1), b.const(True)))))), b.build())[1])(ExprBuilder()),
                ),
            )
        ]
        + [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_pair_range(f"u{i}", f"u{i + 1}", (0, 1), (2, 1)))) for i in range(1, n7)],
    )
    e_tup = _make_simple_ext_or_sym_org(
        "E_tup_ite",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n7 + 1)] + [PortDecl(port_id="wt", sort=tup_rb), PortDecl(port_id="w_ext", sort=rs)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"] + (["wt"] if i == 0 else [])) for i in range(n7)]
        + [CompDecl(comp_id="k_bg", footprint=["wt", "w_ext"])],
        [
            RelationEntry(
                comp_id="k0",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(
                    kind="smt_rel",
                    fragment="QF_LRA",
                    expr=(lambda b: (b.and_(b.ge(b.var("w0"), b.real_const(0, 1)), b.and_(b.le(b.var("w0"), b.real_const(1, 1)), b.and_(b.le(b.var("w1"), b.real_const(2, 1)), b.and_(b.eq(b.tuple_proj(b.var("wt"), 0), b.var("w0")), b.eq(b.tuple_proj(b.var("wt"), 1), b.const(True)))))), b.build())[1])(ExprBuilder()),
                ),
            )
        ]
        + [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_pair_range(f"w{i}", f"w{i + 1}", (0, 1), (2, 1)))) for i in range(1, n7)]
        + [
            RelationEntry(
                comp_id="k_bg",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(
                    kind="smt_rel",
                    fragment="QF_LRA",
                    expr=(lambda b: (b.eq(b.var("w_ext"), b.ite(b.tuple_proj(b.var("wt"), 1), b.tuple_proj(b.var("wt"), 0), b.real_const(0, 1))), b.build())[1])(ExprBuilder()),
                ),
            )
        ],
    )
    t_tup = _make_transport(
        "t_tup_ite",
        d_tup,
        e_tup,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n7)],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=b_pi_ite.build())]
        + [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(1, n7 + 1)]
        + [PortMapEntry(target_port="wt", source_ports=["ut"], value_map=None, expr_map=_var_dag("ut"))],
    )
    assert verify_f1_portfolio(
        validate_static_and_algebra(d_tup),
        validate_static_and_algebra(e_tup),
        t_tup,
        [f"k{i}" for i in range(n7)],
        [("1", "b0")],
        subnetwork_background=["k_bg"],
    ).status == "certified"

    #    4c. QF_NRA sqrt(2) (u0^2 == 2, |C_r|=3) pass & forward fail with ext_vars
    b_nra_d0 = ExprBuilder()
    b_nra_d0.eq(b_nra_d0.mul(b_nra_d0.var("u0"), b_nra_d0.var("u0")), b_nra_d0.real_const(2, 1))
    d_nra = _make_simple_ext_or_sym_org(
        "D_nra",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(3)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(3)],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=b_nra_d0.build()))]
        + [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_range_real_dag(f"u{i}", (0, 1), (2, 1)))) for i in (1, 2)],
    )
    b_nra_bg_pass = ExprBuilder()
    b_nra_bg_pass.eq(b_nra_bg_pass.mul(b_nra_bg_pass.var("w0"), b_nra_bg_pass.var("w_ext")), b_nra_bg_pass.real_const(2, 1))
    b_nra_bg_fail = ExprBuilder()
    b_nra_bg_fail.and_(
        b_nra_bg_fail.eq(b_nra_bg_fail.mul(b_nra_bg_fail.var("w0"), b_nra_bg_fail.var("w_ext")), b_nra_bg_fail.real_const(2, 1)),
        b_nra_bg_fail.le(b_nra_bg_fail.add(b_nra_bg_fail.var("w1"), b_nra_bg_fail.var("w2")), b_nra_bg_fail.real_const(3, 1)),
    )
    for bg_expr, expected_status in ((b_nra_bg_pass.build(), "certified"), (b_nra_bg_fail.build(), "refuted")):
        e_nra = _make_simple_ext_or_sym_org(
            f"E_nra_{expected_status}",
            [PortDecl(port_id=f"w{i}", sort=rs) for i in range(3)] + [PortDecl(port_id="w_ext", sort=rs)],
            [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(3)] + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w_ext"])],
            [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=(lambda b: (b.eq(b.mul(b.var("w0"), b.var("w0")), b.real_const(2, 1)), b.build())[1])(ExprBuilder())))]
            + [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_range_real_dag(f"w{i}", (0, 1), (2, 1)))) for i in (1, 2)]
            + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=bg_expr))],
        )
        t_nra = _make_transport(
            "t_nra",
            d_nra,
            e_nra,
            [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
            [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)],
        )
        v_nra = verify_f1_portfolio(
            validate_static_and_algebra(d_nra),
            validate_static_and_algebra(e_nra),
            t_nra,
            ["k0", "k1", "k2"],
            [("1", "b0")],
            subnetwork_background=["k_bg"],
        )
        assert v_nra.status == expected_status
        if expected_status == "refuted":
            assert isinstance(v_nra.counterexample, F1Counterexample)
            assert v_nra.counterexample.direction == "forward"

    #    4d. QF_LIA (IntSort + negative-divisor mod(u0, -3), |C_r|=3) pass & forward fail
    isrt = IntSort(kind="int", lower_bound=-4, upper_bound=4)
    b_mod = ExprBuilder()
    b_mod.eq(b_mod.mod(b_mod.var("u0"), b_mod.int_const(-3)), b_mod.int_const(1))

    def _int_r2(p: str) -> ExprDAG:
        b = ExprBuilder()
        b.and_(b.ge(b.var(p), b.int_const(-2)), b.le(b.var(p), b.int_const(2)))
        return b.build()

    d_lia = _make_simple_ext_or_sym_org(
        "D_lia",
        [PortDecl(port_id=f"u{i}", sort=isrt) for i in range(3)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(3)],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_mod.build()))]
        + [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=_int_r2(f"u{i}"))) for i in (1, 2)],
    )
    b_emod = ExprBuilder()
    b_emod.eq(b_emod.mod(b_emod.var("w0"), b_emod.int_const(-3)), b_emod.int_const(1))
    e_lia = _make_simple_ext_or_sym_org(
        "E_lia",
        [PortDecl(port_id=f"w{i}", sort=isrt) for i in range(3)] + [PortDecl(port_id="w_ext", sort=isrt)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(3)] + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w_ext"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_emod.build()))]
        + [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=_int_r2(f"w{i}"))) for i in (1, 2)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=(lambda b: (b.eq(b.add(b.var("w1"), b.var("w2")), b.var("w_ext")), b.build())[1])(ExprBuilder())))],
    )
    t_lia = _make_transport(
        "t_lia",
        d_lia,
        e_lia,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)],
    )
    assert verify_f1_portfolio(validate_static_and_algebra(d_lia), validate_static_and_algebra(e_lia), t_lia, ["k0", "k1", "k2"], [("1", "b0")], subnetwork_background=["k_bg"]).status == "certified"

    e_lia_f = _make_simple_ext_or_sym_org(
        "E_lia_fail",
        [PortDecl(port_id=f"w{i}", sort=isrt) for i in range(3)] + [PortDecl(port_id="w_ext", sort=isrt)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(3)] + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w_ext"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_emod.build()))]
        + [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=_int_r2(f"w{i}"))) for i in (1, 2)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=(lambda b: (b.and_(b.eq(b.var("w_ext"), b.int_const(0)), b.le(b.add(b.var("w1"), b.var("w2")), b.int_const(3))), b.build())[1])(ExprBuilder())))],
    )
    t_lia_f = _make_transport("t_lia_f", d_lia, e_lia_f, [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)], [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)])
    v_lia_f = verify_f1_portfolio(validate_static_and_algebra(d_lia), validate_static_and_algebra(e_lia_f), t_lia_f, ["k0", "k1", "k2"], [("1", "b0")], subnetwork_background=["k_bg"])
    assert v_lia_f.status == "refuted" and isinstance(v_lia_f.counterexample, F1Counterexample) and v_lia_f.counterexample.direction == "forward"

    # 5. _collect_qe_result: uneliminated quantifier rejection & Skolem leak vs user port "k!0"
    ctx_q = z3.Context()
    user_k0 = z3.Real("k!0", ctx=ctx_q)
    skolem_int_k0 = z3.Const(0, z3.RealSort(ctx_q))
    skolem_other = z3.Real("k!99", ctx=ctx_q)
    ex_z = z3.Real("ex_z", ctx=ctx_q)
    g_ok = z3.Goal(ctx=ctx_q)
    g_ok.add(user_k0 >= 0)
    res_ok = z3.Tactic("simplify", ctx=ctx_q)(g_ok)
    assert _collect_qe_result(res_ok, ctx_q, {user_k0.get_id()}) is not None

    g_q = z3.Goal(ctx=ctx_q)
    g_q.add(z3.Exists([ex_z], z3.And(ex_z >= 0, user_k0 == ex_z)))
    res_unelim = z3.Tactic("skip", ctx=ctx_q)(g_q)
    assert _collect_qe_result(res_unelim, ctx_q, {user_k0.get_id()}) is None

    g_sk = z3.Goal(ctx=ctx_q)
    g_sk.add(skolem_other >= 1)
    res_sk = z3.Tactic("skip", ctx=ctx_q)(g_sk)
    assert _collect_qe_result(res_sk, ctx_q, {user_k0.get_id()}) is None

    # Int-indexed Z3 Skolem z3.Const(0, RealSort) prints identically as "k!0" yet has a distinct AST ID.
    assert str(skolem_int_k0) == "k!0" and not z3.eq(user_k0, skolem_int_k0)
    g_sk_int = z3.Goal(ctx=ctx_q)
    g_sk_int.add(skolem_int_k0 >= 1)
    res_sk_int = z3.Tactic("skip", ctx=ctx_q)(g_sk_int)
    assert _collect_qe_result(res_sk_int, ctx_q, {user_k0.get_id()}) is None

    # 6. TupleSort (IntRange, Enum) inside Stage 4 finite MBQI (|C_r|=4) + sub_bg component-wise If
    es_t = EnumSort(kind="enum", symbols=["on", "off"])
    tup_ie = TupleSort(kind="tuple", field_sorts=[ScalarPortSort(sort=b01), ScalarPortSort(sort=es_t)])
    b_ie_d = ExprBuilder()
    b_ie_d.eq(b_ie_d.tuple_proj(b_ie_d.var("ut"), 0), b_ie_d.int_const(1))
    d_ie = _make_simple_ext_or_sym_org(
        "D_tup_fin_ie",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(4)] + [PortDecl(port_id="ut", sort=tup_ie)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "ut"] if i == 0 else [f"u{i}", "u0"]) for i in range(4)],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_ie_d.build()))]
        + [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_true_dag(f"u{i}"))) for i in range(1, 4)],
    )
    b_ie_bg = ExprBuilder()
    b_ie_bg.and_(b_ie_bg.eq(b_ie_bg.tuple_proj(b_ie_bg.var("wt"), 0), b_ie_bg.var("w_ext")), b_ie_bg.eq(b_ie_bg.var("w_ext"), b_ie_bg.int_const(1)))
    e_ie = _make_simple_ext_or_sym_org(
        "E_tup_fin_ie",
        [PortDecl(port_id=f"w{i}", sort=b01) for i in range(4)] + [PortDecl(port_id="wt", sort=tup_ie), PortDecl(port_id="w_ext", sort=b01)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "wt"] if i == 0 else [f"w{i}", "w0"]) for i in range(4)] + [CompDecl(comp_id="k_bg", footprint=["wt", "w_ext"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=(lambda b: (b.eq(b.tuple_proj(b.var("wt"), 0), b.int_const(1)), b.build())[1])(ExprBuilder())))]
        + [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")) for i in range(1, 4)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_ie_bg.build()))],
    )
    t_ie = _make_transport(
        "t_tup_fin_ie",
        d_ie,
        e_ie,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(4)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(4)]
        + [PortMapEntry(target_port="wt", source_ports=["ut"], value_map=None, expr_map=_var_dag("ut"))],
    )
    assert verify_f1_portfolio(validate_static_and_algebra(d_ie), validate_static_and_algebra(e_ie), t_ie, ["k0", "k1", "k2", "k3"], [("1", "b0")], subnetwork_background=["k_bg"]).status == "certified"

    # 7. TryFor Z3Exception / uneliminated Exists inside check_f1_single_subset returns None cleanly
    d_q1 = _make_simple_ext_or_sym_org(
        "D_qex",
        [PortDecl(port_id="u0", sort=rs)],
        [CompDecl(comp_id="j0", footprint=["u0"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u0", (0, 1), (1, 1))))],
    )
    e_q1 = _make_simple_ext_or_sym_org(
        "E_qex",
        [PortDecl(port_id="w0", sort=rs)],
        [CompDecl(comp_id="k0", footprint=["w0"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w0", (0, 1), (1, 1))))],
    )
    t_q1 = _make_transport("t_qex", d_q1, e_q1, [AnchorMapEntry(model_comp="k0", target_comps=["j0"])], [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))])
    co_dq1, co_eq1 = validate_static_and_algebra(d_q1), validate_static_and_algebra(e_q1)

    def _raise_tryfor(tac: Any, ms: int) -> Any:
        def _runner(g: Any) -> Any:
            raise z3.Z3Exception("canceled")

        return _runner

    with monkeypatch.context() as mp:
        mp.setattr(z3, "TryFor", _raise_tryfor)
        ok_ex, dir_ex, cex_ex = check_f1_single_subset(co_dq1, co_eq1, t_q1, ["k0"], "1", "b0", "1", "b0")
        assert (ok_ex, dir_ex, cex_ex) == (None, "timeout_backward", None)


# ---------------------------------------------------------------------------
# T1-1e (BUG-04 / BUG-05): strict_baseline clustering & |Gamma| == 1 bg
# ---------------------------------------------------------------------------


def test_t1_1e_strict_baseline_cluster_coupling_and_singleton_bg() -> None:
    """BUG-04 & BUG-05: strict_baseline couples hit clusters and exempts |U|=1 from sub_bg."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    # 1. BUG-04: k_bg touches ONLY k1 (and optional external port w_ext); k2 is disjoint from k_bg!
    for ext_bg in (False, True):
        for symbolic in (False, True):
            d_org = _make_simple_ext_or_sym_org(
                f"D_b04_{ext_bg}_{symbolic}",
                [PortDecl(port_id="u1", sort=b01), PortDecl(port_id="u2", sort=b01)],
                [CompDecl(comp_id="j1", footprint=["u1"]), CompDecl(comp_id="j2", footprint=["u2"])],
                [
                    RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u1", 1)) if symbolic else ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
                    RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_true_dag("u2")) if symbolic else FullRel(kind="full_rel")),
                ],
            )
            e_ports = [PortDecl(port_id="w1", sort=b01), PortDecl(port_id="w2", sort=b01)] + ([PortDecl(port_id="w_ext", sort=b01)] if ext_bg else [])
            e_comps = [
                CompDecl(comp_id="k1", footprint=["w1"]),
                CompDecl(comp_id="k2", footprint=["w2"]),
                CompDecl(comp_id="k_bg", footprint=["w1", "w_ext"] if ext_bg else ["w1"]),
            ]
            bg_expr = eq_const_dag("w1", 0)
            e_org = _make_simple_ext_or_sym_org(
                f"E_b04_{ext_bg}_{symbolic}",
                e_ports,
                e_comps,
                [
                    RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w1", 1)) if symbolic else ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
                    RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
                    RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=bg_expr) if symbolic else (ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)]]) if ext_bg else ExtRel(kind="ext_rel", rows=[[int_val(0)]]))),
                ],
            )
            t_org = _make_transport(
                "t_b04",
                d_org,
                e_org,
                [AnchorMapEntry(model_comp="k1", target_comps=["j1"]), AnchorMapEntry(model_comp="k2", target_comps=["j2"])],
                [PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1")), PortMapEntry(target_port="w2", source_ports=["u2"], value_map=None, expr_map=_var_dag("u2"))],
            )
            co_d, co_e = validate_static_and_algebra(d_org), validate_static_and_algebra(e_org)
            assert connected_clusters_gamma(co_d, co_e, t_org, ["k1", "k2"], ["k_bg"], cfs_semantics_mode="strengthened_v1") == [["k1"], ["k2"]]
            assert connected_clusters_gamma(co_d, co_e, t_org, ["k1", "k2"], ["k_bg"], cfs_semantics_mode="strict_baseline") == [["k1", "k2"]]
            v_str = verify_f1_portfolio(co_d, co_e, t_org, ["k1", "k2"], [("1", "b0")], subnetwork_background=["k_bg"], cfs_semantics_mode="strict_baseline")
            assert v_str.status == "refuted"
            assert isinstance(v_str.counterexample, F1Counterexample)
            assert v_str.counterexample.subset_U == ["k1", "k2"]
            assert v_str.counterexample.direction == "forward"

    # Disconnected sub_bg stays decoupled even under strict_baseline
    d_dc = _make_simple_ext_or_sym_org(
        "D_dc",
        [PortDecl(port_id="u1", sort=b01), PortDecl(port_id="u2", sort=b01)],
        [CompDecl(comp_id="j1", footprint=["u1"]), CompDecl(comp_id="j2", footprint=["u2"])],
        [RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")), RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    e_dc = _make_simple_ext_or_sym_org(
        "E_dc",
        [PortDecl(port_id="w1", sort=b01), PortDecl(port_id="w2", sort=b01), PortDecl(port_id="w_ext", sort=b01)],
        [CompDecl(comp_id="k1", footprint=["w1"]), CompDecl(comp_id="k2", footprint=["w2"]), CompDecl(comp_id="k_bg", footprint=["w_ext"])],
        [RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")), RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")), RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[]))],
    )
    t_dc = _make_transport(
        "t_dc",
        d_dc,
        e_dc,
        [AnchorMapEntry(model_comp="k1", target_comps=["j1"]), AnchorMapEntry(model_comp="k2", target_comps=["j2"])],
        [PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1")), PortMapEntry(target_port="w2", source_ports=["u2"], value_map=None, expr_map=_var_dag("u2"))],
    )
    co_ddc, co_edc = validate_static_and_algebra(d_dc), validate_static_and_algebra(e_dc)
    assert connected_clusters_gamma(co_ddc, co_edc, t_dc, ["k1", "k2"], ["k_bg"], cfs_semantics_mode="strict_baseline") == [["k1"], ["k2"]]

    # 2. BUG-05: |Gamma| == 1 with sub_bg under strict_baseline -> certified (SymFiniteRel & ExtRel)
    for symbolic in (False, True):
        d_s1 = _make_simple_ext_or_sym_org(
            f"D_b05_{symbolic}",
            [PortDecl(port_id="u0", sort=b01)],
            [CompDecl(comp_id="j0", footprint=["u0"])],
            [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u0", 1)) if symbolic else ExtRel(kind="ext_rel", rows=[[int_val(1)]]))],
        )
        e_s1 = _make_simple_ext_or_sym_org(
            f"E_b05_{symbolic}",
            [PortDecl(port_id="w0", sort=b01)],
            [CompDecl(comp_id="k0", footprint=["w0"]), CompDecl(comp_id="k_bg", footprint=["w0"])],
            [
                RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w0", 1)) if symbolic else ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
                RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w0", 0)) if symbolic else ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            ],
        )
        t_s1 = _make_transport(
            "t_b05",
            d_s1,
            e_s1,
            [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
            [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))],
        )
        co_ds1, co_es1 = validate_static_and_algebra(d_s1), validate_static_and_algebra(e_s1)
        assert verify_f1_portfolio(co_ds1, co_es1, t_s1, ["k0"], [("1", "b0")], subnetwork_background=["k_bg"], cfs_semantics_mode="strict_baseline").status == "certified"
        v_enh = verify_f1_portfolio(co_ds1, co_es1, t_s1, ["k0"], [("1", "b0")], subnetwork_background=["k_bg"], cfs_semantics_mode="strengthened_v1")
        assert v_enh.status == "refuted"
        assert isinstance(v_enh.counterexample, F1Counterexample) and v_enh.counterexample.subset_U == ["k0"]

        # Direct _stage1_folded_forward defense-in-depth under strict_baseline with |Gamma| == 1
        co_ds1s, co_es1s = f1_mod.ensure_shared_context(co_ds1, co_es1)
        ze, _, _ = co_ds1s.make_fresh_port_env("__z5")
        pe, pd = compile_port_map_with_defs(co_ds1s, co_es1s, t_s1, ze, target_ports_e=["w0"])
        ok_d, _, _ = _stage1_folded_forward(co_ds1s, co_es1s, t_s1, ["k0"], ["k_bg"], "1", "b0", "1", "b0", "strict_baseline", 200, ze, pe, pd)
        assert ok_d is True

        # Duplicate subset=["k0", "k0"] under strict_baseline deduplicates to singleton |U| == 1 (exempt from sub_bg)
        assert check_f1_single_subset(co_ds1, co_es1, t_s1, ["k0", "k0"], "1", "b0", "1", "b0", subnetwork_background=["k_bg"], cfs_semantics_mode="strict_baseline", timeout_ms=100) == (True, "pass", None)
        assert check_f1_single_subset(co_ds1, co_es1, t_s1, ["k0", "k0"], "1", "b0", "1", "b0", subnetwork_background=["k_bg"], cfs_semantics_mode="strict_baseline", timeout_ms=50) == (True, "pass", None)
        assert extract_minimal_failing_subset(co_ds1, co_es1, t_s1, ["k0", "k0"], "1", "b0", "1", "b0", subnetwork_background=["k_bg"], cfs_semantics_mode="strict_baseline") == (None, None, False)


# ---------------------------------------------------------------------------
# T1-1f (BUG-06): Global cardinality minimality across directions & clusters
# ---------------------------------------------------------------------------


def test_t1_1f_global_cardinality_minimality_across_directions_and_clusters(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """BUG-06: Portfolio always emits minimum-cardinality witness across directions and clusters."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)

    # 1. finite_eval cross-direction & cross-cluster: cluster 0 = {k1, k2} fails sz=2 forward, cluster 1 = {k0} fails sz=1 backward
    d_fe2 = _make_simple_ext_or_sym_org(
        "D_fe_min2",
        [PortDecl(port_id=p, sort=b01) for p in ("u0", "u1", "u2")],
        [CompDecl(comp_id="j0", footprint=["u0"]), CompDecl(comp_id="j1", footprint=["u1"]), CompDecl(comp_id="j2", footprint=["u2"])],
        [
            RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
        ],
    )
    e_fe2 = _make_simple_ext_or_sym_org(
        "E_fe_min2",
        [PortDecl(port_id=p, sort=b01) for p in ("w0", "w1", "w2")],
        [CompDecl(comp_id="k0", footprint=["w0"]), CompDecl(comp_id="k1", footprint=["w1"]), CompDecl(comp_id="k2", footprint=["w2"]), CompDecl(comp_id="k_bg", footprint=["w1", "w2"])],
        [
            RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
        ],
    )
    t_fe2 = _make_transport(
        "t_fe_min2",
        d_fe2,
        e_fe2,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)],
    )
    v_fe2 = verify_f1_portfolio(
        validate_static_and_algebra(d_fe2),
        validate_static_and_algebra(e_fe2),
        t_fe2,
        ["k0", "k1", "k2"],
        [("1", "b0")],
        subnetwork_background=["k_bg"],
    )
    assert v_fe2.status == "refuted"
    assert isinstance(v_fe2.counterexample, F1Counterexample)
    assert v_fe2.counterexample.subset_U == ["k0"]
    assert v_fe2.counterexample.direction == "backward"

    # 2. Z3 Stage 3 cross-direction & cross-cluster: cluster 0={k1, k2} fails sz=2 forward via k_bg,
    #    cluster 1={k0} fails sz=1 backward in QF_LRA (and verify strict_baseline cross-cluster too).
    d_z3 = _make_simple_ext_or_sym_org(
        "D_z3_min2",
        [PortDecl(port_id=p, sort=rs) for p in ("u0", "u1", "u2")],
        [CompDecl(comp_id="j0", footprint=["u0"]), CompDecl(comp_id="j1", footprint=["u1"]), CompDecl(comp_id="j2", footprint=["u2"])],
        [
            RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_eq_real_dag("u0", 0))),
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u1", (0, 1), (1, 1)))),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u2", (0, 1), (1, 1)))),
        ],
    )
    e_z3 = _make_simple_ext_or_sym_org(
        "E_z3_min2",
        [PortDecl(port_id=p, sort=rs) for p in ("w0", "w1", "w2")],
        [CompDecl(comp_id="k0", footprint=["w0"]), CompDecl(comp_id="k1", footprint=["w1"]), CompDecl(comp_id="k2", footprint=["w2"]), CompDecl(comp_id="k_bg", footprint=["w1", "w2"])],
        [
            RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w0", (0, 1), (1, 1)))),
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w1", (0, 1), (1, 1)))),
            RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w2", (0, 1), (1, 1)))),
            RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=(lambda b: (b.le(b.add(b.var("w1"), b.var("w2")), b.real_const(1, 1)), b.build())[1])(ExprBuilder()))),
        ],
    )
    t_z3 = _make_transport(
        "t_z3_min2",
        d_z3,
        e_z3,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)],
    )
    co_dz3, co_ez3 = validate_static_and_algebra(d_z3), validate_static_and_algebra(e_z3)
    v_z3 = verify_f1_portfolio(co_dz3, co_ez3, t_z3, ["k0", "k1", "k2"], [("1", "b0")], subnetwork_background=["k_bg"])
    assert v_z3.status == "refuted"
    assert isinstance(v_z3.counterexample, F1Counterexample)
    assert v_z3.counterexample.subset_U == ["k0"]
    assert v_z3.counterexample.direction == "backward"

    # Also test Stage 1 size-2 witness yielding to Stage 3 size-1, AND Stage 1 size-3 skipping Stage 4
    s1_cex2 = F1Counterexample(kind="f1_counterexample", subset_U=["k1", "k2"], raw_subset=["k1", "k2"], edit_id="1", boundary_id="b0", direction="forward", y_witness=[], z_witness=[])
    s1_cex3 = F1Counterexample(kind="f1_counterexample", subset_U=["k0", "k1", "k2"], raw_subset=["k0", "k1", "k2"], edit_id="1", boundary_id="b0", direction="forward", y_witness=[], z_witness=[])
    d_z3_nobg = _make_simple_ext_or_sym_org(
        "D_z3_nbg",
        [PortDecl(port_id=p, sort=rs) for p in ("u0", "u1", "u2")],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(3)],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_eq_real_dag("u0", 0)))]
        + [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (1, 1)))) for i in (1, 2)],
    )
    e_z3_nobg = _make_simple_ext_or_sym_org(
        "E_z3_nbg",
        [PortDecl(port_id=p, sort=rs) for p in ("w0", "w1", "w2")],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(3)],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"w{i}", (0, 1), (1, 1)))) for i in range(3)],
    )
    co_dz3n, co_ez3n = validate_static_and_algebra(d_z3_nobg), validate_static_and_algebra(e_z3_nobg)
    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_stage1_folded_forward", lambda *a, **kw: (False, ["k1", "k2"], s1_cex2))
        mp.setattr(f1_mod, "extract_minimal_failing_subset", lambda *a, **kw: (["k1", "k2"], s1_cex2, False))
        v_s1_2 = verify_f1_portfolio(co_dz3n, co_ez3n, t_z3, ["k0", "k1", "k2"], [("1", "b0")])
        assert v_s1_2.status == "refuted"
        assert isinstance(v_s1_2.counterexample, F1Counterexample) and v_s1_2.counterexample.subset_U == ["k0"]

    d_z3_pass = _make_simple_ext_or_sym_org(
        "D_z3_p3",
        [PortDecl(port_id=p, sort=rs) for p in ("u0", "u1", "u2")],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(3)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (1, 1)))) for i in range(3)],
    )
    co_dz3p = validate_static_and_algebra(d_z3_pass)
    stage4_called = {"n": 0}
    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_stage1_folded_forward", lambda *a, **kw: (False, ["k0", "k1", "k2"], s1_cex3))
        mp.setattr(f1_mod, "extract_minimal_failing_subset", lambda *a, **kw: (["k0", "k1", "k2"], s1_cex3, False))
        mp.setattr(f1_mod, "_stage4_finite_mbqi_cluster", lambda *a, **kw: (stage4_called.__setitem__("n", 1) or (True, None, None)))
        v_s1_3 = verify_f1_portfolio(co_dz3p, co_ez3n, t_z3, ["k0", "k1", "k2"], [("1", "b0")])
        assert v_s1_3.status == "refuted"
        assert isinstance(v_s1_3.counterexample, F1Counterexample) and v_s1_3.counterexample.subset_U == ["k0", "k1", "k2"]
        assert stage4_called["n"] == 0

    # 3. Stage 4 iterative tightening: |C_r|=5 finite MBQI having BOTH a size-4 failure ({k1,k2,k3,k4} or {k0..k3}) AND size-3 failure!
    #    Let k_0..k_4 have w_i in {0, 1}: {k0,k1,k2} fails at w0=w1=w2=1 (size 3) AND {k0,k2,k3,k4} fails (size 4),
    #    and simulate Stage 4 returning the size-4 subset first (then tightening to max_subset_size=3 finds size 3!).
    b_not3 = ExprBuilder()
    b_not3.not_(b_not3.and_(b_not3.eq(b_not3.var("w0"), b_not3.int_const(1)), b_not3.and_(b_not3.eq(b_not3.var("w1"), b_not3.int_const(1)), b_not3.eq(b_not3.var("w2"), b_not3.int_const(1)))))
    b_not4 = ExprBuilder()
    b_not4.not_(
        b_not4.and_(
            b_not4.eq(b_not4.var("w1"), b_not4.int_const(1)),
            b_not4.and_(b_not4.eq(b_not4.var("w2"), b_not4.int_const(1)), b_not4.and_(b_not4.eq(b_not4.var("w3"), b_not4.int_const(1)), b_not4.eq(b_not4.var("w4"), b_not4.int_const(1)))),
        )
    )
    # Couple k0..k4 into one cluster via u_hub / w_hub:
    d_5c = _make_simple_ext_or_sym_org(
        "D_s4_tight5c",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(5)] + [PortDecl(port_id="u_h", sort=b01)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "u_h"]) for i in range(5)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(f"u{i}", 1))) for i in range(5)],
    )
    e_5c = _make_simple_ext_or_sym_org(
        "E_s4_tight5c",
        [PortDecl(port_id=f"w{i}", sort=b01) for i in range(5)] + [PortDecl(port_id="w_h", sort=b01)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "w_h"]) for i in range(5)]
        + [CompDecl(comp_id="bg3", footprint=["w0", "w1", "w2"]), CompDecl(comp_id="bg4", footprint=["w1", "w2", "w3", "w4"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(f"w{i}", 1))) for i in range(5)]
        + [
            RelationEntry(comp_id="bg3", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_not3.build())),
            RelationEntry(comp_id="bg4", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_not4.build())),
        ],
    )
    t_5c = _make_transport(
        "t_s4_tight5c",
        d_5c,
        e_5c,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(5)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(5)]
        + [PortMapEntry(target_port="w_h", source_ports=["u_h"], value_map=None, expr_map=_var_dag("u_h"))],
    )
    co_d5, co_e5 = validate_static_and_algebra(d_5c), validate_static_and_algebra(e_5c)
    orig_mbqi = f1_mod._stage4_finite_mbqi_cluster
    seen_max_sizes: list[int | None] = []

    def _wrapped_mbqi(*args: Any, **kwargs: Any) -> Any:
        seen_max_sizes.append(kwargs.get("max_subset_size"))
        if kwargs.get("max_subset_size") is None:
            return (
                False,
                ["k1", "k2", "k3", "k4"],
                F1Counterexample(
                    kind="f1_counterexample",
                    subset_U=["k1", "k2", "k3", "k4"],
                    raw_subset=["k1", "k2", "k3", "k4"],
                    edit_id="1",
                    boundary_id="b0",
                    direction="forward",
                    y_witness=[],
                    z_witness=[],
                ),
            )
        return orig_mbqi(*args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_stage4_finite_mbqi_cluster", _wrapped_mbqi)
        v_t5 = verify_f1_portfolio(co_d5, co_e5, t_5c, [f"k{i}" for i in range(5)], [("1", "b0")], subnetwork_background=["bg3", "bg4"])
    assert v_t5.status == "refuted"
    assert isinstance(v_t5.counterexample, F1Counterexample)
    assert len(v_t5.counterexample.subset_U) == 3
    assert seen_max_sizes == [None, 3]

    # 3b. Multi-cluster Stage 4 per-subset: Cluster 0 (size-4 fail) vs Cluster 1 (size-3 fail) -> returns Cluster 1 size-3!
    isrt_m = IntSort(kind="int", lower_bound=0, upper_bound=2)
    b_c0_not4 = ExprBuilder()
    b_c0_not4.not_(
        b_c0_not4.and_(
            b_c0_not4.eq(b_c0_not4.var("w0"), b_c0_not4.int_const(1)),
            b_c0_not4.and_(
                b_c0_not4.eq(b_c0_not4.var("w1"), b_c0_not4.int_const(1)),
                b_c0_not4.and_(b_c0_not4.eq(b_c0_not4.var("w2"), b_c0_not4.int_const(1)), b_c0_not4.eq(b_c0_not4.var("w3"), b_c0_not4.int_const(1))),
            ),
        )
    )
    b_c1_not3 = ExprBuilder()
    b_c1_not3.not_(
        b_c1_not3.and_(
            b_c1_not3.eq(b_c1_not3.var("w4"), b_c1_not3.int_const(1)),
            b_c1_not3.and_(b_c1_not3.eq(b_c1_not3.var("w5"), b_c1_not3.int_const(1)), b_c1_not3.eq(b_c1_not3.var("w6"), b_c1_not3.int_const(1))),
        )
    )
    d_mc = _make_simple_ext_or_sym_org(
        "D_mc_s4",
        [PortDecl(port_id=f"u{i}", sort=isrt_m) for i in range(7)] + [PortDecl(port_id="uh0", sort=isrt_m), PortDecl(port_id="uh1", sort=isrt_m)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "uh0"]) for i in range(4)] + [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "uh1"]) for i in range(4, 7)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=(lambda b, idx=i: (b.and_(b.eq(b.var(f"u{idx}"), b.int_const(1)), b.eq(b.var("uh0" if idx < 4 else "uh1"), b.int_const(0))), b.build())[1])(ExprBuilder()))) for i in range(7)],
    )
    e_mc = _make_simple_ext_or_sym_org(
        "E_mc_s4",
        [PortDecl(port_id=f"w{i}", sort=isrt_m) for i in range(7)] + [PortDecl(port_id="wh0", sort=isrt_m), PortDecl(port_id="wh1", sort=isrt_m)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "wh0"]) for i in range(4)]
        + [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "wh1"]) for i in range(4, 7)]
        + [CompDecl(comp_id="bg_c0", footprint=["w0", "w1", "w2", "w3"]), CompDecl(comp_id="bg_c1", footprint=["w4", "w5", "w6"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=(lambda b, idx=i: (b.and_(b.eq(b.var(f"w{idx}"), b.int_const(1)), b.eq(b.var("wh0" if idx < 4 else "wh1"), b.int_const(0))), b.build())[1])(ExprBuilder()))) for i in range(7)]
        + [
            RelationEntry(comp_id="bg_c0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_c0_not4.build())),
            RelationEntry(comp_id="bg_c1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=b_c1_not3.build())),
        ],
    )
    t_mc = _make_transport(
        "t_mc_s4",
        d_mc,
        e_mc,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(7)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(7)]
        + [PortMapEntry(target_port="wh0", source_ports=["uh0"], value_map=None, expr_map=_var_dag("uh0")), PortMapEntry(target_port="wh1", source_ports=["uh1"], value_map=None, expr_map=_var_dag("uh1"))],
    )
    v_mc = verify_f1_portfolio(validate_static_and_algebra(d_mc), validate_static_and_algebra(e_mc), t_mc, [f"k{i}" for i in range(7)], [("1", "b0")], subnetwork_background=["bg_c0", "bg_c1"])
    assert v_mc.status == "refuted" and isinstance(v_mc.counterexample, F1Counterexample)
    assert v_mc.counterexample.subset_U == ["k4", "k5", "k6"]

    # 3c. QF_LRA CEGAR (|C_r|=7) iterative tightening (size 4 -> size 3)
    def _hub02(p1: str, p2: str) -> ExprDAG:
        b = ExprBuilder()
        b.and_(b.le(b.var(p1), b.real_const(2, 1)), b.le(b.var(p2), b.real_const(1, 1)))
        return b.build()

    d_lc = _make_simple_ext_or_sym_org(
        "D_lc_t",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(7)] + [PortDecl(port_id="u_h", sort=rs)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "u_h"]) for i in range(7)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_hub02(f"u{i}", "u_h"))) for i in range(7)],
    )
    e_lc = _make_simple_ext_or_sym_org(
        "E_lc_t",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(7)] + [PortDecl(port_id="w_h", sort=rs)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "w_h"]) for i in range(7)]
        + [CompDecl(comp_id="bg3", footprint=["w0", "w1", "w2"]), CompDecl(comp_id="bg4", footprint=["w3", "w4", "w5", "w6"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_hub02(f"w{i}", "w_h"))) for i in range(7)]
        + [
            RelationEntry(comp_id="bg3", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=(lambda b: (b.le(b.add(b.var("w0"), b.add(b.var("w1"), b.var("w2"))), b.real_const(5, 1)), b.build())[1])(ExprBuilder()))),
            RelationEntry(comp_id="bg4", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=(lambda b: (b.le(b.add(b.var("w3"), b.add(b.var("w4"), b.add(b.var("w5"), b.var("w6")))), b.real_const(7, 1)), b.build())[1])(ExprBuilder()))),
        ],
    )
    t_lc = _make_transport(
        "t_lc_t",
        d_lc,
        e_lc,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(7)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(7)]
        + [PortMapEntry(target_port="w_h", source_ports=["u_h"], value_map=None, expr_map=_var_dag("u_h"))],
    )
    co_dlc, co_elc = validate_static_and_algebra(d_lc), validate_static_and_algebra(e_lc)
    orig_cegar = f1_mod._stage4_lra_cegar_cluster
    seen_lra_max: list[int | None] = []

    def _wrapped_cegar(*args: Any, **kwargs: Any) -> Any:
        seen_lra_max.append(kwargs.get("max_subset_size"))
        if kwargs.get("max_subset_size") is None:
            return (
                False,
                ["k3", "k4", "k5", "k6"],
                F1Counterexample(kind="f1_counterexample", subset_U=["k3", "k4", "k5", "k6"], raw_subset=["k3", "k4", "k5", "k6"], edit_id="1", boundary_id="b0", direction="forward", y_witness=[], z_witness=[]),
            )
        return orig_cegar(*args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod, "_stage4_lra_cegar_cluster", _wrapped_cegar)
        v_lc = verify_f1_portfolio(co_dlc, co_elc, t_lc, [f"k{i}" for i in range(7)], [("1", "b0")], subnetwork_background=["bg3", "bg4"])
    assert v_lc.status == "refuted" and isinstance(v_lc.counterexample, F1Counterexample) and v_lc.counterexample.subset_U == ["k0", "k1", "k2"]
    assert seen_lra_max == [None, 3]

    # 4. Timeout during Stage 3 minimality search when best_u is already set MUST return 'timeout', never 'refuted'
    with monkeypatch.context() as mp:
        orig_sub = f1_mod._check_f1_single_subset_compiled

        def _timeout_stage3(**kwargs: Any) -> Any:
            if len(kwargs["subset"]) == 1 and kwargs["subset"] == ("k0",):
                return None, "timeout_backward", None
            return orig_sub(**kwargs)

        mp.setattr(f1_mod, "_stage1_folded_forward", lambda *a, **kw: (False, ["k1", "k2"], s1_cex2))
        mp.setattr(f1_mod, "extract_minimal_failing_subset", lambda *a, **kw: (["k1", "k2"], s1_cex2, False))
        mp.setattr(f1_mod, "_check_f1_single_subset_compiled", _timeout_stage3)
        v_to = verify_f1_portfolio(co_dz3p, co_ez3n, t_z3, ["k0", "k1", "k2"], [("1", "b0")])
        assert v_to.status == "timeout"
        assert isinstance(v_to.counterexample, TimeoutDiagnostic)


# ---------------------------------------------------------------------------
# T1-1g (BUG-07): exposure_complete=True on ALL post-exposure (F1) refutations
# ---------------------------------------------------------------------------


def test_t1_1g_exposure_complete_telemetry_on_all_f1_refutations() -> None:
    """BUG-07: All post-exposure (F1) refutations emit exposure_complete=True; ExposureDefect emits False."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    isrt = IntSort(kind="int", lower_bound=0, upper_bound=2)
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)

    # 1. Pre-exposure ExposureDefect -> exposure_complete=False
    d0 = _make_simple_ext_or_sym_org(
        "D_exp",
        [PortDecl(port_id="u0", sort=b01)],
        [CompDecl(comp_id="j0", footprint=["u0"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    e0 = _make_simple_ext_or_sym_org(
        "E_exp",
        [PortDecl(port_id="w0", sort=b01)],
        [CompDecl(comp_id="k0", footprint=["w0"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    t_empty = _make_transport("t_empty", d0, e0, [], [])
    v_exp = verify_f1_portfolio(validate_static_and_algebra(d0), validate_static_and_algebra(e0), t_empty, ["k0"], [("1", "b0")])
    assert v_exp.status == "refuted"
    assert isinstance(v_exp.counterexample, ExposureDefect)
    assert json.loads(v_exp.details_json)["exposure_complete"] is False

    # 2. Finite fast-path refutation + check_account ExposureComplete == True (W3-01a)
    d_w, e_w, q_w, cand_w = build_w3_01a_obs_table()
    co_dw, co_ew = validate_static_and_algebra(d_w), validate_static_and_algebra(e_w)
    v_f1_w = verify_f1_portfolio(co_dw, co_ew, cand_w.transport, cand_w.active_gamma, q_w.contract_pairs)
    assert v_f1_w.status == "refuted"
    assert json.loads(v_f1_w.details_json)["exposure_complete"] is True
    v_acc_w = check_account(co_dw, co_ew, q_w, cand_w)
    assert json.loads(v_acc_w.details_json)["ExposureComplete"] is True

    # 3. Z3 Stage 1 (|U|=1), Stage 3 (|U|=2), Stage 4 finite MBQI, Stage 4 LRA CEGAR, Stage 4 per-subset LIA
    # Stage 1 |U|=1 forward fail on SymFiniteRel
    d_s1 = _make_simple_ext_or_sym_org(
        "D_g_s1",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(4)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(4)],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u0", 1)))]
        + [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")) for i in range(1, 4)],
    )
    e_s1 = _make_simple_ext_or_sym_org(
        "E_g_s1",
        [PortDecl(port_id=f"w{i}", sort=b01) for i in range(4)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(4)],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w0", 0)))]
        + [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")) for i in range(1, 4)],
    )
    t_s1 = _make_transport(
        "t_g_s1",
        d_s1,
        e_s1,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(4)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(4)],
    )
    v_s1 = verify_f1_portfolio(validate_static_and_algebra(d_s1), validate_static_and_algebra(e_s1), t_s1, [f"k{i}" for i in range(4)], [("1", "b0")])
    assert v_s1.status == "refuted" and json.loads(v_s1.details_json)["exposure_complete"] is True

    # Stage 3 |U|=1 backward fail (IntSort avoids finite fast path)
    d_s3b = _make_simple_ext_or_sym_org(
        "D_g_s3b",
        [PortDecl(port_id="u0", sort=isrt)],
        [CompDecl(comp_id="j0", footprint=["u0"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=eq_const_dag("u0", 0)))],
    )
    e_s3b = _make_simple_ext_or_sym_org(
        "E_g_s3b",
        [PortDecl(port_id="w0", sort=isrt)],
        [CompDecl(comp_id="k0", footprint=["w0"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    t_s3b = _make_transport("t_s3b", d_s3b, e_s3b, [AnchorMapEntry(model_comp="k0", target_comps=["j0"])], [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))])
    v_s3 = verify_f1_portfolio(validate_static_and_algebra(d_s3b), validate_static_and_algebra(e_s3b), t_s3b, ["k0"], [("1", "b0")])
    assert v_s3.status == "refuted" and json.loads(v_s3.details_json)["exposure_complete"] is True

    # Stage 4 per-subset LIA (|C_r|=3 backward fail ONLY on size 3)
    d_s4_3lia = _make_simple_ext_or_sym_org(
        "D_s4_3lia",
        [PortDecl(port_id=f"u{i}", sort=isrt) for i in range(3)] + [PortDecl(port_id="u_lat", sort=isrt)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "u_lat"]) for i in range(3)],
        [
            RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=(lambda b: (b.and_(b.eq(b.var("u0"), b.int_const(0)), b.or_(b.eq(b.var("u_lat"), b.int_const(0)), b.eq(b.var("u_lat"), b.int_const(1)))), b.build())[1])(ExprBuilder()))),
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=(lambda b: (b.and_(b.eq(b.var("u1"), b.int_const(0)), b.or_(b.eq(b.var("u_lat"), b.int_const(1)), b.eq(b.var("u_lat"), b.int_const(2)))), b.build())[1])(ExprBuilder()))),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=(lambda b: (b.and_(b.eq(b.var("u2"), b.int_const(0)), b.or_(b.eq(b.var("u_lat"), b.int_const(0)), b.eq(b.var("u_lat"), b.int_const(2)))), b.build())[1])(ExprBuilder()))),
        ],
    )
    b_wh0 = ExprBuilder()
    b_wh0.int_const(0)
    e_s4_3lia = _make_simple_ext_or_sym_org(
        "E_s4_3lia",
        [PortDecl(port_id=f"w{i}", sort=isrt) for i in range(3)] + [PortDecl(port_id="w_h", sort=isrt)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "w_h"]) for i in range(3)],
        [
            RelationEntry(
                comp_id=f"k{i}",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(
                    kind="smt_rel",
                    fragment="QF_LIA",
                    expr=(lambda b, idx=i: (b.and_(b.eq(b.var(f"w{idx}"), b.int_const(0)), b.eq(b.var("w_h"), b.int_const(0))), b.build())[1])(ExprBuilder()),
                ),
            )
            for i in range(3)
        ],
    )
    t_s4_3lia = _make_transport(
        "t_s4_3lia",
        d_s4_3lia,
        e_s4_3lia,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)]
        + [PortMapEntry(target_port="w_h", source_ports=["u_lat"], value_map=None, expr_map=b_wh0.build())],
    )
    v_s4_lia = verify_f1_portfolio(validate_static_and_algebra(d_s4_3lia), validate_static_and_algebra(e_s4_3lia), t_s4_3lia, ["k0", "k1", "k2"], [("1", "b0")])
    assert v_s4_lia.status == "refuted"
    assert isinstance(v_s4_lia.counterexample, F1Counterexample) and len(v_s4_lia.counterexample.subset_U) == 3
    assert json.loads(v_s4_lia.details_json)["exposure_complete"] is True

    # Stage 4 QF_LRA |C_r|=7 refutation (from T1-1d BUG-03.1) -> exposure_complete=True
    n7 = 7
    d_l7 = _make_simple_ext_or_sym_org(
        "D_l7_g",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(n7 + 1)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"]) for i in range(n7)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (2, 1)))) for i in range(n7)],
    )
    b_l7_bg = ExprBuilder()
    b_l7_bg.le(b_l7_bg.add(b_l7_bg.var("w0"), b_l7_bg.add(b_l7_bg.var("w1"), b_l7_bg.var("w2"))), b_l7_bg.real_const(5, 1))
    e_l7 = _make_simple_ext_or_sym_org(
        "E_l7_g",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n7 + 1)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(n7)]
        + [CompDecl(comp_id="k_bg", footprint=["w0", "w1", "w2", "w3"])],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"w{i}", (0, 1), (2, 1)))) for i in range(n7)]
        + [RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_l7_bg.build()))],
    )
    t_l7 = _make_transport(
        "t_l7_g",
        d_l7,
        e_l7,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n7)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n7 + 1)],
    )
    v_l7 = verify_f1_portfolio(
        validate_static_and_algebra(d_l7),
        validate_static_and_algebra(e_l7),
        t_l7,
        [f"k{i}" for i in range(n7)],
        [("1", "b0")],
        subnetwork_background=["k_bg"],
    )
    assert v_l7.status == "refuted" and json.loads(v_l7.details_json)["exposure_complete"] is True


# ---------------------------------------------------------------------------
# T1-1h-f1 ([F-10]): subnetwork_background & component validation
# ---------------------------------------------------------------------------


def test_t1_1h_f1_subnetwork_background_and_component_validation() -> None:
    """[F-10]: Unknown subnetwork_background/subset raises CFSIRError (never raw KeyError)."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    d0 = _make_simple_ext_or_sym_org(
        "D_f10",
        [PortDecl(port_id="u0", sort=b01)],
        [CompDecl(comp_id="j0", footprint=["u0"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    e0 = _make_simple_ext_or_sym_org(
        "E_f10",
        [PortDecl(port_id="w0", sort=b01)],
        [CompDecl(comp_id="k0", footprint=["w0"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    t0 = _make_transport(
        "t_f10",
        d0,
        e0,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))],
    )
    co_d, co_e = validate_static_and_algebra(d0), validate_static_and_algebra(e0)

    # Unknown subnetwork_background -> CFSIRError everywhere
    with pytest.raises(CFSIRError):
        verify_f1_portfolio(co_d, co_e, t0, ["k0"], [("1", "b0")], subnetwork_background=["missing_bg"])
    with pytest.raises(CFSIRError):
        connected_clusters_gamma(co_d, co_e, t0, ["k0"], subnetwork_background=["missing_bg"])
    with pytest.raises(CFSIRError):
        check_f1_single_subset(co_d, co_e, t0, ["k0"], "1", "b0", "1", "b0", subnetwork_background=["missing_bg"])
    with pytest.raises(CFSIRError):
        extract_minimal_failing_subset(co_d, co_e, t0, ["k0"], "1", "b0", "1", "b0", subnetwork_background=["missing_bg"])
    with pytest.raises(CFSIRError):
        extract_minimal_failing_subset(co_d, co_e, t0, [], "1", "b0", "1", "b0", subnetwork_background=["missing_bg"])

    # Unknown subset / active_gamma in direct helpers -> CFSIRError
    with pytest.raises(CFSIRError):
        connected_clusters_gamma(co_d, co_e, t0, ["missing_k"])
    with pytest.raises(CFSIRError):
        check_f1_single_subset(co_d, co_e, t0, ["missing_k"], "1", "b0", "1", "b0")
    with pytest.raises(CFSIRError):
        extract_minimal_failing_subset(co_d, co_e, t0, ["missing_k"], "1", "b0", "1", "b0")
    with pytest.raises(CFSIRError):
        classify_f1_domain(co_d, co_e, t0, ["missing_k"], [], "1", "b0", "1", "b0")
    with pytest.raises(CFSIRError):
        classify_f1_domain(co_d, co_e, t0, ["k0"], ["missing_bg"], "1", "b0", "1", "b0")

    # Unknown anchor target_comps -> CFSIRError in direct helpers (both finite fast-path and Z3 path)
    t_bad_anc = _make_transport(
        "t_f10_bad_anc",
        d0,
        e0,
        [AnchorMapEntry(model_comp="k0", target_comps=["missing_j"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))],
    )
    with pytest.raises(CFSIRError):
        check_f1_single_subset(co_d, co_e, t_bad_anc, ["k0"], "1", "b0", "1", "b0", timeout_ms=100)
    with pytest.raises(CFSIRError):
        check_f1_single_subset(co_d, co_e, t_bad_anc, ["k0"], "1", "b0", "1", "b0", timeout_ms=50)
    with pytest.raises(CFSIRError):
        extract_minimal_failing_subset(co_d, co_e, t_bad_anc, ["k0"], "1", "b0", "1", "b0")
    with pytest.raises(CFSIRError):
        classify_f1_domain(co_d, co_e, t_bad_anc, ["k0"], [], "1", "b0", "1", "b0")

    # Unknown active_gamma / anchor target_comps in verify_f1_portfolio still routes through check_exposure_completeness -> ExposureDefect
    for tr_exp, gamma_exp in ((t0, ["missing_k"]), (t_bad_anc, ["k0"])):
        v_exp = verify_f1_portfolio(co_d, co_e, tr_exp, gamma_exp, [("1", "b0")])
        assert v_exp.status == "refuted"
        assert isinstance(v_exp.counterexample, ExposureDefect)
        assert json.loads(v_exp.details_json)["exposure_complete"] is False

    # Unknown edit_a, bnd_b, tau_a, sig_b -> CFSIRError on finite fast-path (>=100), Z3 path (<100), shrinker, and classify_f1_domain
    for bad_eb in (
        ("no_edit", "b0", "1", "b0"),
        ("1", "no_bnd", "1", "b0"),
        ("1", "b0", "no_edit", "b0"),
        ("1", "b0", "1", "no_bnd"),
    ):
        ea, bb, ta, sb = bad_eb
        with pytest.raises(CFSIRError):
            check_f1_single_subset(co_d, co_e, t0, ["k0"], ea, bb, ta, sb, timeout_ms=100)
        with pytest.raises(CFSIRError):
            check_f1_single_subset(co_d, co_e, t0, ["k0"], ea, bb, ta, sb, timeout_ms=50)
        with pytest.raises(CFSIRError):
            extract_minimal_failing_subset(co_d, co_e, t0, ["k0"], ea, bb, ta, sb)
        with pytest.raises(CFSIRError):
            classify_f1_domain(co_d, co_e, t0, ["k0"], [], ea, bb, ta, sb)

    # verify_f1_portfolio raises CFSIRError (never KeyError) on unmapped or invalidly mapped contract pairs
    t_bad_map_edit = TransportIR(
        transport_id="t_f10_bad_me",
        src_org_id="D_f10",
        dst_org_id="E_f10",
        tau=[EditMapEntry(src_edit="1", dst_edit="no_e_edit")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        pi=[PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))],
    )
    t_bad_map_bnd = TransportIR(
        transport_id="t_f10_bad_mb",
        src_org_id="D_f10",
        dst_org_id="E_f10",
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="no_e_bnd")],
        lam=[AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        pi=[PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))],
    )
    for bad_caps in (KernelResourceCaps(), KernelResourceCaps(per_call_timeout_ms=50, per_loop_timeout_ms=80)):
        with pytest.raises(CFSIRError):
            verify_f1_portfolio(co_d, co_e, t0, ["k0"], [("no_edit", "b0")], caps=bad_caps)
        with pytest.raises(CFSIRError):
            verify_f1_portfolio(co_d, co_e, t0, ["k0"], [("1", "no_bnd")], caps=bad_caps)
        with pytest.raises(CFSIRError):
            verify_f1_portfolio(co_d, co_e, t_bad_map_edit, ["k0"], [("1", "b0")], caps=bad_caps)
        with pytest.raises(CFSIRError):
            verify_f1_portfolio(co_d, co_e, t_bad_map_bnd, ["k0"], [("1", "b0")], caps=bad_caps)

    # Unknown PortMapEntry.source_ports ('missing_sp') -> CFSIRError across direct helpers (never KeyError) and ExposureDefect in verify_f1_portfolio
    t_bad_sp_expr = _make_transport(
        "t_f10_bsp_e",
        d0,
        e0,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w0", source_ports=["missing_sp"], value_map=None, expr_map=_var_dag("missing_sp"))],
    )
    t_bad_sp_vmap = _make_transport(
        "t_f10_bsp_v",
        d0,
        e0,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w0", source_ports=["missing_sp"], value_map=[([int_val(0)], int_val(0))], expr_map=None)],
    )
    for t_bsp in (t_bad_sp_expr, t_bad_sp_vmap):
        with pytest.raises(CFSIRError):
            classify_f1_domain(co_d, co_e, t_bsp, ["k0"], [], "1", "b0", "1", "b0")
        with pytest.raises(CFSIRError):
            check_f1_single_subset(co_d, co_e, t_bsp, ["k0"], "1", "b0", "1", "b0", timeout_ms=100)
        with pytest.raises(CFSIRError):
            check_f1_single_subset(co_d, co_e, t_bsp, ["k0"], "1", "b0", "1", "b0", timeout_ms=50)
        with pytest.raises(CFSIRError):
            extract_minimal_failing_subset(co_d, co_e, t_bsp, ["k0"], "1", "b0", "1", "b0")
        for cap_bsp in (KernelResourceCaps(), KernelResourceCaps(per_call_timeout_ms=50, per_loop_timeout_ms=80)):
            v_bsp = verify_f1_portfolio(co_d, co_e, t_bsp, ["k0"], [("1", "b0")], caps=cap_bsp)
            assert v_bsp.status == "refuted"
            assert isinstance(v_bsp.counterexample, ExposureDefect)
            assert "missing_sp" in v_bsp.counterexample.offending_source_ports

    # subnetwork_background component with unanchored/missing lam(k_bg) target_comps certifies identically across ExtRel, Z3, empty gamma, and direct helpers
    for sym_bg in (False, True):
        d_sbg = _make_simple_ext_or_sym_org(
            f"D_sbg_{sym_bg}",
            [PortDecl(port_id="u0", sort=b01)],
            [CompDecl(comp_id="j0", footprint=["u0"])],
            [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u0", 0)) if sym_bg else ExtRel(kind="ext_rel", rows=[[int_val(0)]]))],
        )
        e_sbg = _make_simple_ext_or_sym_org(
            f"E_sbg_{sym_bg}",
            [PortDecl(port_id="w0", sort=b01)],
            [CompDecl(comp_id="k0", footprint=["w0"]), CompDecl(comp_id="k_bg", footprint=["w0"])],
            [
                RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w0", 0)) if sym_bg else ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
                RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w0", 0)) if sym_bg else ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            ],
        )
        t_sbg = _make_transport(
            f"t_sbg_{sym_bg}",
            d_sbg,
            e_sbg,
            [AnchorMapEntry(model_comp="k0", target_comps=["j0"]), AnchorMapEntry(model_comp="k_bg", target_comps=["missing_j_bg"])],
            [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))],
        )
        co_dsbg, co_esbg = validate_static_and_algebra(d_sbg), validate_static_and_algebra(e_sbg)
        assert connected_clusters_gamma(co_dsbg, co_esbg, t_sbg, ["k0"], ["k_bg"]) == [["k0"]]
        assert classify_f1_domain(co_dsbg, co_esbg, t_sbg, ["k0"], ["k_bg"], "1", "b0", "1", "b0") == "finite"
        assert check_f1_single_subset(co_dsbg, co_esbg, t_sbg, ["k0"], "1", "b0", "1", "b0", subnetwork_background=["k_bg"], timeout_ms=100) == (True, "pass", None)
        assert check_f1_single_subset(co_dsbg, co_esbg, t_sbg, ["k0"], "1", "b0", "1", "b0", subnetwork_background=["k_bg"], timeout_ms=50) == (True, "pass", None)
        assert extract_minimal_failing_subset(co_dsbg, co_esbg, t_sbg, ["k0"], "1", "b0", "1", "b0", subnetwork_background=["k_bg"]) == (None, None, False)
        assert verify_f1_portfolio(co_dsbg, co_esbg, t_sbg, ["k0"], [("1", "b0")], subnetwork_background=["k_bg"]).status == "certified"
        assert verify_f1_portfolio(co_dsbg, co_esbg, t_sbg, ["k0"], [("1", "b0")], subnetwork_background=["k_bg"], caps=KernelResourceCaps(per_call_timeout_ms=50, per_loop_timeout_ms=80)).status == "certified"
        assert verify_f1_portfolio(co_dsbg, co_esbg, t_sbg, [], [("1", "b0")], subnetwork_background=["k_bg"]).status == "certified"

    # Invalid / out-of-sort PortMapEntry.value_map parity between ExtRel finite fast-path and Z3
    d_ext0 = _make_simple_ext_or_sym_org(
        "D_f10_ext",
        [PortDecl(port_id="u0", sort=b01)],
        [CompDecl(comp_id="j0", footprint=["u0"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]]))],
    )
    e_ext0 = _make_simple_ext_or_sym_org(
        "E_f10_ext",
        [PortDecl(port_id="w0", sort=b01)],
        [CompDecl(comp_id="k0", footprint=["w0"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]]))],
    )
    co_de0, co_ee0 = validate_static_and_algebra(d_ext0), validate_static_and_algebra(e_ext0)
    t_real_vmap = _make_transport(
        "t_f10_real",
        d_ext0,
        e_ext0,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=[([real_val(1, 2)], int_val(0))], expr_map=None)],
    )
    t_oob_vmap = _make_transport(
        "t_f10_oob",
        d_ext0,
        e_ext0,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=[([int_val(0)], int_val(0)), ([int_val(1)], int_val(99))], expr_map=None)],
    )
    t_bad_src_vmap = _make_transport(
        "t_f10_bsrc",
        d_ext0,
        e_ext0,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=[([bool_val(True)], int_val(0))], expr_map=_var_dag("u0"))],
    )
    for t_bad_vm in (t_real_vmap, t_oob_vmap, t_bad_src_vmap):
        with pytest.raises(FragmentViolationError):
            verify_f1_portfolio(co_de0, co_ee0, t_bad_vm, ["k0"], [("1", "b0")], caps=KernelResourceCaps(per_call_timeout_ms=3000, per_loop_timeout_ms=5000))
        with pytest.raises(FragmentViolationError):
            verify_f1_portfolio(co_de0, co_ee0, t_bad_vm, ["k0"], [("1", "b0")], caps=KernelResourceCaps(per_call_timeout_ms=50, per_loop_timeout_ms=80))
        with pytest.raises(FragmentViolationError):
            check_f1_single_subset(co_de0, co_ee0, t_bad_vm, ["k0"], "1", "b0", "1", "b0", timeout_ms=100)
        with pytest.raises(FragmentViolationError):
            check_f1_single_subset(co_de0, co_ee0, t_bad_vm, ["k0"], "1", "b0", "1", "b0", timeout_ms=50)
        with pytest.raises(FragmentViolationError):
            extract_minimal_failing_subset(co_de0, co_ee0, t_bad_vm, ["k0"], "1", "b0", "1", "b0")
        with pytest.raises(FragmentViolationError):
            classify_f1_domain(co_de0, co_ee0, t_bad_vm, ["k0"], [], "1", "b0", "1", "b0")

    # Sort-mismatched expr_map on empty ExtRel raises FragmentViolationError identically across fast-path and Z3
    d_bool_empty = _make_simple_ext_or_sym_org(
        "D_f10_be",
        [PortDecl(port_id="u0", sort=BoolSort(kind="bool"))],
        [CompDecl(comp_id="j0", footprint=["u0"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[]))],
    )
    e_int_empty = _make_simple_ext_or_sym_org(
        "E_f10_ie",
        [PortDecl(port_id="w0", sort=b01)],
        [CompDecl(comp_id="k0", footprint=["w0"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[]))],
    )
    t_expr_mis = _make_transport(
        "t_f10_emis",
        d_bool_empty,
        e_int_empty,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))],
    )
    co_dbe, co_eie = validate_static_and_algebra(d_bool_empty), validate_static_and_algebra(e_int_empty)
    with pytest.raises(FragmentViolationError):
        verify_f1_portfolio(co_dbe, co_eie, t_expr_mis, ["k0"], [("1", "b0")], caps=KernelResourceCaps(per_call_timeout_ms=3000, per_loop_timeout_ms=5000))
    with pytest.raises(FragmentViolationError):
        verify_f1_portfolio(co_dbe, co_eie, t_expr_mis, ["k0"], [("1", "b0")], caps=KernelResourceCaps(per_call_timeout_ms=50, per_loop_timeout_ms=80))
    with pytest.raises(FragmentViolationError):
        check_f1_single_subset(co_dbe, co_eie, t_expr_mis, ["k0"], "1", "b0", "1", "b0", timeout_ms=100)
    with pytest.raises(FragmentViolationError):
        check_f1_single_subset(co_dbe, co_eie, t_expr_mis, ["k0"], "1", "b0", "1", "b0", timeout_ms=50)


# ---------------------------------------------------------------------------
# T1-3c (BUG-08): Exact timeout budgets, FakeClock, z3.unknown & telemetry
# ---------------------------------------------------------------------------


def test_t1_3c_exact_timeout_budgets_fake_clock_and_telemetry(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """BUG-08: Zero 100ms clamps, unbroken per-call/per-loop budgets, z3.unknown propagation, & telemetry."""
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)

    # 1. Verify tight_caps(1, 1) on finite coupled pass returns 'timeout' cleanly with telemetry
    d8, e8, t8, g8, p8 = build_finite_coupled_pass(8)
    co_d8, co_e8 = validate_static_and_algebra(d8), validate_static_and_algebra(e8)
    tight_caps = KernelResourceCaps(per_call_timeout_ms=1, per_loop_timeout_ms=1)
    v_tight = verify_f1_portfolio(co_d8, co_e8, t8, g8, p8, caps=tight_caps)
    assert v_tight.status == "timeout"
    assert isinstance(v_tight.counterexample, TimeoutDiagnostic)
    assert v_tight.counterexample.limit_ms == 1.0
    det_tight = json.loads(v_tight.details_json)
    assert det_tight["per_call_timeout_ms"] == 1
    assert det_tight["per_loop_timeout_ms"] == 1
    assert isinstance(det_tight["elapsed_ms"], float)

    # 2. Spy on z3.Solver.set("timeout", ...) across Stage 3, Stage 4 finite MBQI, Stage 4 per-subset QE, Stage 4 LRA CEGAR
    #    with caps=(15, 20) — assert ZERO >= 100 clamps!
    caps_15_20 = KernelResourceCaps(per_call_timeout_ms=15, per_loop_timeout_ms=20)
    recorded_timeouts: list[int] = []
    orig_set = z3.Solver.set
    orig_check = z3.Solver.check
    orig_tryfor = z3.TryFor

    def _safe_tryfor(tac: Any, ms: int) -> Any:
        return orig_tryfor(tac, max(2000, int(ms)))

    def _spy_set(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            recorded_timeouts.append(int(args[1]))
        elif "timeout" in kwargs:
            recorded_timeouts.append(int(kwargs["timeout"]))
        return orig_set(self_s, *args, **kwargs)

    # 2a. Coupled finite 8 (Stage 1, Stage 3, Stage 4 finite MBQI)
    with monkeypatch.context() as mp:
        mp.setattr(z3.Solver, "set", _spy_set)
        v_fm = verify_f1_portfolio(co_d8, co_e8, t8, g8, p8, caps=caps_15_20)
        assert v_fm.status in ("certified", "timeout")
    assert recorded_timeouts and all(1 <= t <= 15 for t in recorded_timeouts), recorded_timeouts

    # 2b. LRA per-subset QE (|C_r|=4) & LRA CEGAR (|C_r|=7)
    for n_lra in (4, 7):
        d_l = _make_simple_ext_or_sym_org(
            f"D_b08_l{n_lra}",
            [PortDecl(port_id=f"u{i}", sort=rs) for i in range(n_lra + 1)],
            [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"]) for i in range(n_lra)],
            [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (1, 1)))) for i in range(n_lra)],
        )
        e_l = _make_simple_ext_or_sym_org(
            f"E_b08_l{n_lra}",
            [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n_lra + 1)],
            [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(n_lra)],
            [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"w{i}", (0, 1), (1, 1)))) for i in range(n_lra)],
        )
        t_l = _make_transport(
            f"t_b08_l{n_lra}",
            d_l,
            e_l,
            [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n_lra)],
            [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n_lra + 1)],
        )
        co_dl_b08, co_el_b08 = validate_static_and_algebra(d_l), validate_static_and_algebra(e_l)
        recorded_timeouts.clear()
        with monkeypatch.context() as mp:
            mp.setattr(z3.Solver, "set", _spy_set)
            verify_f1_portfolio(
                co_dl_b08,
                co_el_b08,
                t_l,
                [f"k{i}" for i in range(n_lra)],
                [("1", "b0")],
                caps=caps_15_20,
            )
        assert recorded_timeouts and all(1 <= t <= 15 for t in recorded_timeouts), recorded_timeouts

    # 3. stage1_folded_pair_subset_mbqi: FakeClock deduction & z3.unknown propagation (never fall through!)
    #    Use |Gamma|=3 finite SymFiniteRel with >=100 ms caps so stage1_folded_pair_subset_mbqi enters
    e3c = _make_simple_ext_or_sym_org(
        "E_fold_toc",
        [PortDecl(port_id=f"w{i}", sort=b01) for i in range(3)] + [PortDecl(port_id="wh", sort=b01)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", "wh"]) for i in range(3)],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(f"w{i}", 0))) for i in range(3)],
    )
    d3c = _make_simple_ext_or_sym_org(
        "D_fold_toc",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(3)] + [PortDecl(port_id="uh", sort=b01)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "uh"]) for i in range(3)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(f"u{i}", 0))) for i in range(3)],
    )
    t3c = _make_transport(
        "t_fold_toc",
        d3c,
        e3c,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)]
        + [PortMapEntry(target_port="wh", source_ports=["uh"], value_map=None, expr_map=_var_dag("uh"))],
    )
    co_d3c, co_e3c = validate_static_and_algebra(d3c), validate_static_and_algebra(e3c)
    caps_fold = KernelResourceCaps(per_call_timeout_ms=100, per_loop_timeout_ms=150)

    for unknown_at_call in (1, 2):  # 1 = sf_fold returns unknown; 2 = sb_fold returns unknown
        check_count = {"n": 0}
        clock = _FakeClock()

        def _check_unk(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
            check_count["n"] += 1
            clock.advance(40.0)
            if check_count["n"] == unknown_at_call:
                return z3.unknown
            return z3.unsat

        fold_tos: list[int] = []

        def _spy_fold_set(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
            if len(args) >= 2 and args[0] == "timeout":
                fold_tos.append(int(args[1]))
                return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
            if "timeout" in kwargs:
                fold_tos.append(int(kwargs["timeout"]))
                return orig_set(self_s, *args, **{**kwargs, "timeout": max(2000, int(kwargs["timeout"]))})
            return orig_set(self_s, *args, **kwargs)

        with monkeypatch.context() as mp:
            mp.setattr(f1_mod.time, "perf_counter", clock)
            mp.setattr(z3.Solver, "check", _check_unk)
            mp.setattr(z3.Solver, "set", _spy_fold_set)
            v_unk = verify_f1_portfolio(co_d3c, co_e3c, t3c, ["k0", "k1", "k2"], [("1", "b0")], caps=caps_fold)
        assert v_unk.status == "timeout"
        assert isinstance(v_unk.counterexample, TimeoutDiagnostic)
        assert v_unk.counterexample.stage == "f1_stage1_folded_pair_subset_mbqi"
        assert check_count["n"] == unknown_at_call  # Zero fallthrough to Stage 1-3!
        assert v_unk.counterexample.limit_ms == 100.0  # elapsed 40/80 < 150 -> per_call limit_ms!
        det_u = json.loads(v_unk.details_json)
        assert det_u["per_call_timeout_ms"] == 100
        assert det_u["per_loop_timeout_ms"] == 150
        if unknown_at_call == 2:
            assert fold_tos == [100, 100]  # 150 - 40 = 110 -> min(100, 110) = 100

    # Verify t0_fold carries into idx_pair == 0 Stage 1 when sf_fold returns sat
    d_fail_f = _make_simple_ext_or_sym_org(
        "D_fold_sat",
        [PortDecl(port_id=f"u{i}", sort=b01) for i in range(3)] + [PortDecl(port_id="uh", sort=b01)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", "uh"]) for i in range(3)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag(f"u{i}", 1))) for i in range(3)],
    )
    t_fail_f = _make_transport(
        "t_fold_sat",
        d_fail_f,
        e3c,
        [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
        [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)]
        + [PortMapEntry(target_port="wh", source_ports=["uh"], value_map=None, expr_map=_var_dag("uh"))],
    )
    clock_sat = _FakeClock()
    stage1_tos: list[int] = []

    def _check_sat_clock(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
        clock_sat.advance(60.0)
        return orig_check(self_s, *args)

    def _spy_sat_set(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            stage1_tos.append(int(args[1]))
            return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
        if "timeout" in kwargs:
            stage1_tos.append(int(kwargs["timeout"]))
            return orig_set(self_s, *args, **{**kwargs, "timeout": max(2000, int(kwargs["timeout"]))})
        return orig_set(self_s, *args, **kwargs)

    co_d_fail_f = validate_static_and_algebra(d_fail_f)
    with monkeypatch.context() as mp:
        mp.setattr(f1_mod.time, "perf_counter", clock_sat)
        mp.setattr(z3.Solver, "check", _check_sat_clock)
        mp.setattr(z3.Solver, "set", _spy_sat_set)
        mp.setattr(z3, "TryFor", _safe_tryfor)
        verify_f1_portfolio(
            co_d_fail_f,
            co_e3c,
            t_fail_f,
            ["k0", "k1", "k2"],
            [("1", "b0")],
            caps=caps_fold,
        )
    # sf_fold got 100 (advanced clock by 60), so Stage 1 received <= 90 (150 - 60), NOT 100!
    assert len(stage1_tos) >= 2 and stage1_tos[0] == 100 and stage1_tos[1] <= 90

    # 4. _check_f1_single_subset_compiled: sequential budget subtraction across sf -> TryFor(qe) -> sb
    d_qe = _make_simple_ext_or_sym_org(
        "D_qe_b",
        [PortDecl(port_id="u0", sort=rs)],
        [CompDecl(comp_id="j0", footprint=["u0"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u0", (0, 1), (1, 1))))],
    )
    e_qe = _make_simple_ext_or_sym_org(
        "E_qe_b",
        [PortDecl(port_id="w0", sort=rs)],
        [CompDecl(comp_id="k0", footprint=["w0"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w0", (0, 1), (1, 1))))],
    )
    t_qe = _make_transport("t_qe_b", d_qe, e_qe, [AnchorMapEntry(model_comp="k0", target_comps=["j0"])], [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0"))])
    co_dqe, co_eqe = f1_mod.ensure_shared_context(validate_static_and_algebra(d_qe), validate_static_and_algebra(e_qe))
    ze_q, _, _ = co_dqe.make_fresh_port_env("__qebz")
    ye_q, _, _ = co_eqe.make_fresh_port_env("__qeby")
    pe_q, pd_q = compile_port_map_with_defs(co_dqe, co_eqe, t_qe, ze_q, target_ports_e=["w0"])

    clk_sub = _FakeClock()
    sub_tos: list[tuple[str, int]] = []

    def _spy_tryfor(tac: Any, ms: int) -> Any:
        sub_tos.append(("TryFor", int(ms)))
        clk_sub.advance(7.0)
        return orig_tryfor(tac, max(2000, int(ms)))

    def _check_sub_clk(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
        clk_sub.advance(8.0)
        return z3.unsat

    def _set_sub_clk(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            sub_tos.append(("Solver.set", int(args[1])))
            return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
        if "timeout" in kwargs:
            sub_tos.append(("Solver.set", int(kwargs["timeout"])))
            return orig_set(self_s, *args, **{**kwargs, "timeout": max(2000, int(kwargs["timeout"]))})
        return orig_set(self_s, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod.time, "perf_counter", clk_sub)
        mp.setattr(z3.Solver, "set", _set_sub_clk)
        mp.setattr(z3.Solver, "check", _check_sub_clk)
        mp.setattr(z3, "TryFor", _spy_tryfor)
        ok_sub, _, _ = _check_f1_single_subset_compiled(
            co_dqe, co_eqe, t_qe, ["k0"], (), "1", "b0", "1", "b0", "strengthened_v1", "lra", 25, False, ze_q, ye_q, pe_q, pd_q
        )
    assert ok_sub is True
    assert sub_tos == [("Solver.set", 25), ("TryFor", 17), ("Solver.set", 10)]

    # 5. extract_minimal_failing_subset respects per_loop_timeout_ms under FakeClock
    clk_shr = _FakeClock(step_ms=10.0)

    def _set_safe(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
        return orig_set(self_s, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod.time, "perf_counter", clk_shr)
        mp.setattr(z3.Solver, "set", _set_safe)
        mp.setattr(z3.Solver, "check", lambda self_s, *a: z3.unsat)
        u_s, _, to_s = extract_minimal_failing_subset(
            co_d3c, co_e3c, t3c, ["k0", "k1", "k2"], "1", "b0", "1", "b0", timeout_ms=15, per_loop_timeout_ms=25
        )
        assert to_s is True and isinstance(u_s, list) and len(u_s) >= 1

    # 6. _stage4_lra_cegar_cluster treats chk.check() == z3.unknown as timeout (None, None, None)
    d7 = _make_simple_ext_or_sym_org(
        "D_cegar_unk",
        [PortDecl(port_id=f"u{i}", sort=rs) for i in range(8)],
        [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"u{i + 1}"]) for i in range(7)],
        [RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (1, 1)))) for i in range(7)],
    )
    e7 = _make_simple_ext_or_sym_org(
        "E_cegar_unk",
        [PortDecl(port_id=f"w{i}", sort=rs) for i in range(8)],
        [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(7)],
        [RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"w{i}", (0, 1), (1, 1)))) for i in range(7)],
    )
    t7 = _make_transport("t_cegar_unk", d7, e7, [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(7)], [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(8)])
    co_d7, co_e7 = f1_mod.ensure_shared_context(validate_static_and_algebra(d7), validate_static_and_algebra(e7))
    ye7, _, _ = co_e7.make_fresh_port_env("__cu_y")
    chk_calls = {"n": 0}

    def _chk_unk(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
        chk_calls["n"] += 1
        if chk_calls["n"] == 2:  # 1=outer, 2=first u_grow chk!
            return z3.unknown
        return orig_check(self_s, *args)

    with monkeypatch.context() as mp:
        mp.setattr(z3.Solver, "check", _chk_unk)
        ok_cu, u_cu, cex_cu = _stage4_lra_cegar_cluster(
            co_d7, co_e7, t7, [f"k{i}" for i in range(7)], (), "1", "b0", "1", "b0", f1_mod.time.perf_counter(), KernelResourceCaps(), ye7, skip_forward=True
        )
        assert (ok_cu, u_cu, cex_cu) == (None, None, None)

    # 7. TimeoutDiagnostic.limit_ms distinguishes per_call_timeout_ms (15.0) vs per_loop_timeout_ms (20.0)
    co_d7s, co_e7s = validate_static_and_algebra(d7), validate_static_and_algebra(e7)
    for advance_ms, expected_limit in ((5.0, 15.0), (25.0, 20.0)):
        clk_lim = _FakeClock()

        def _chk_lim(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
            clk_lim.advance(advance_ms)
            return z3.unknown

        with monkeypatch.context() as mp:
            mp.setattr(f1_mod.time, "perf_counter", clk_lim)
            mp.setattr(z3.Solver, "check", _chk_lim)
            v_lim = verify_f1_portfolio(co_d7s, co_e7s, t7, [f"k{i}" for i in range(7)], [("1", "b0")], caps=caps_15_20)
        assert v_lim.status == "timeout"
        assert isinstance(v_lim.counterexample, TimeoutDiagnostic)
        assert v_lim.counterexample.limit_ms == expected_limit
        det_lim = json.loads(v_lim.details_json)
        assert det_lim["per_call_timeout_ms"] == 15
        assert det_lim["per_loop_timeout_ms"] == 20
        assert det_lim["elapsed_ms"] == v_lim.counterexample.elapsed_ms

    # 8. Fractional-ms remainder throttling: caps=(15, 20), Stage 1 spends 12.9 ms (unsat) -> Stage 3 gets Solver.set("timeout", 7)
    #    and times out at 7.0 ms (elapsed_diag=19.9 < 20.0), emitting limit_ms == 20.0 (NOT 15.0).
    d2_lra = _make_simple_ext_or_sym_org(
        "D_frac_2lra",
        [PortDecl(port_id="u0", sort=rs), PortDecl(port_id="u1", sort=rs)],
        [CompDecl(comp_id="j0", footprint=["u0"]), CompDecl(comp_id="j1", footprint=["u1"])],
        [
            RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u0", (0, 1), (1, 1)))),
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u1", (0, 1), (1, 1)))),
        ],
    )
    e2_lra = _make_simple_ext_or_sym_org(
        "E_frac_2lra",
        [PortDecl(port_id="w0", sort=rs), PortDecl(port_id="w1", sort=rs)],
        [CompDecl(comp_id="k0", footprint=["w0"]), CompDecl(comp_id="k1", footprint=["w1"])],
        [
            RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w0", (0, 1), (1, 1)))),
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w1", (0, 1), (1, 1)))),
        ],
    )
    t2_lra = _make_transport(
        "t_frac_2lra",
        d2_lra,
        e2_lra,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"]), AnchorMapEntry(model_comp="k1", target_comps=["j1"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0")), PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1"))],
    )
    co_d2l, co_e2l = validate_static_and_algebra(d2_lra), validate_static_and_algebra(e2_lra)

    clk_frac = _FakeClock()
    frac_tos: list[int] = []
    frac_calls = {"n": 0}

    def _chk_frac(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
        frac_calls["n"] += 1
        if frac_calls["n"] == 1:
            clk_frac.advance(12.9)
            return z3.unsat
        clk_frac.advance(7.0)
        return z3.unknown

    def _set_frac(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            frac_tos.append(int(args[1]))
            return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
        if "timeout" in kwargs:
            frac_tos.append(int(kwargs["timeout"]))
            return orig_set(self_s, *args, **{**kwargs, "timeout": max(2000, int(kwargs["timeout"]))})
        return orig_set(self_s, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod.time, "perf_counter", clk_frac)
        mp.setattr(z3.Solver, "check", _chk_frac)
        mp.setattr(z3.Solver, "set", _set_frac)
        mp.setattr(z3, "TryFor", _safe_tryfor)
        v_frac = verify_f1_portfolio(co_d2l, co_e2l, t2_lra, ["k0", "k1"], [("1", "b0")], caps=caps_15_20)
    assert frac_tos == [15, 7]
    assert v_frac.status == "timeout"
    assert isinstance(v_frac.counterexample, TimeoutDiagnostic)
    assert v_frac.counterexample.stage == "f1_stage3_bfs_le2"
    assert abs(v_frac.counterexample.elapsed_ms - 19.9) < 1e-6
    assert v_frac.counterexample.limit_ms == 20.0

    # 8b. Fractional-ms remainder propagation into extract_minimal_failing_subset (f1_shrink_forward)
    d2_fail_lra = _make_simple_ext_or_sym_org(
        "D_frac_shrink",
        [PortDecl(port_id="u0", sort=rs), PortDecl(port_id="u1", sort=rs)],
        [CompDecl(comp_id="j0", footprint=["u0"]), CompDecl(comp_id="j1", footprint=["u1"])],
        [
            RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u0", (0, 1), (2, 1)))),
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u1", (0, 1), (2, 1)))),
        ],
    )
    co_d2fl = validate_static_and_algebra(d2_fail_lra)
    clk_shr_f = _FakeClock()
    shr_f_tos: list[int] = []
    shr_f_calls = {"n": 0}

    def _chk_shr_f(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
        shr_f_calls["n"] += 1
        if shr_f_calls["n"] == 1:
            clk_shr_f.advance(12.9)
            return orig_check(self_s, *args)
        clk_shr_f.advance(7.0)
        return z3.unknown

    def _set_shr_f(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            shr_f_tos.append(int(args[1]))
            return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
        if "timeout" in kwargs:
            shr_f_tos.append(int(kwargs["timeout"]))
            return orig_set(self_s, *args, **{**kwargs, "timeout": max(2000, int(kwargs["timeout"]))})
        return orig_set(self_s, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod.time, "perf_counter", clk_shr_f)
        mp.setattr(z3.Solver, "check", _chk_shr_f)
        mp.setattr(z3.Solver, "set", _set_shr_f)
        mp.setattr(z3, "TryFor", _safe_tryfor)
        v_shr_f = verify_f1_portfolio(co_d2fl, co_e2l, t2_lra, ["k0", "k1"], [("1", "b0")], caps=caps_15_20)
    assert shr_f_tos == [15, 7]
    assert v_shr_f.status == "timeout"
    assert isinstance(v_shr_f.counterexample, TimeoutDiagnostic)
    assert v_shr_f.counterexample.stage == "f1_shrink_forward"
    assert abs(v_shr_f.counterexample.elapsed_ms - 19.9) < 1e-6
    assert v_shr_f.counterexample.limit_ms == 20.0

    # 9. stage1_folded_pair_subset_mbqi: sf_fold spends 104/105 ms -> sb_fold gets 1 ms and limit_ms == 105.0
    caps_100_105 = KernelResourceCaps(per_call_timeout_ms=100, per_loop_timeout_ms=105)
    clk_104 = _FakeClock()
    tos_104: list[int] = []
    calls_104 = {"n": 0}

    def _chk_104(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
        calls_104["n"] += 1
        if calls_104["n"] == 1:
            clk_104.advance(104.0)
            return z3.unsat
        clk_104.advance(0.5)
        return z3.unknown

    def _set_104(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            tos_104.append(int(args[1]))
            return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
        if "timeout" in kwargs:
            tos_104.append(int(kwargs["timeout"]))
            return orig_set(self_s, *args, **{**kwargs, "timeout": max(2000, int(kwargs["timeout"]))})
        return orig_set(self_s, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod.time, "perf_counter", clk_104)
        mp.setattr(z3.Solver, "check", _chk_104)
        mp.setattr(z3.Solver, "set", _set_104)
        v_104 = verify_f1_portfolio(co_d3c, co_e3c, t3c, ["k0", "k1", "k2"], [("1", "b0")], caps=caps_100_105)
    assert tos_104 == [100, 1]
    assert v_104.status == "timeout"
    assert isinstance(v_104.counterexample, TimeoutDiagnostic)
    assert v_104.counterexample.stage == "f1_stage1_folded_pair_subset_mbqi"
    assert abs(v_104.counterexample.elapsed_ms - 104.5) < 1e-6
    assert v_104.counterexample.limit_ms == 105.0

    # 10. Multi-pair idx == 1 receives fresh per_call budget (15 ms) and fresh budget_state after idx == 0 spends 18 ms
    d_mp = _make_simple_ext_or_sym_org(
        "D_mp_b",
        [PortDecl(port_id="u0", sort=rs), PortDecl(port_id="u1", sort=rs)],
        [CompDecl(comp_id="j0", footprint=["u0"]), CompDecl(comp_id="j1", footprint=["u1"])],
        [
            RelationEntry(comp_id="j0", edit_id="1", boundary_id=bnd, spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u0", (0, 1), (1, 1))))
            for bnd in ("b0", "b1")
        ]
        + [
            RelationEntry(comp_id="j1", edit_id="1", boundary_id=bnd, spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("u1", (0, 1), (1, 1))))
            for bnd in ("b0", "b1")
        ],
        boundaries=["b0", "b1"],
    )
    e_mp = _make_simple_ext_or_sym_org(
        "E_mp_b",
        [PortDecl(port_id="w0", sort=rs), PortDecl(port_id="w1", sort=rs)],
        [CompDecl(comp_id="k0", footprint=["w0"]), CompDecl(comp_id="k1", footprint=["w1"])],
        [
            RelationEntry(comp_id="k0", edit_id="1", boundary_id=bnd, spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w0", (0, 1), (1, 1))))
            for bnd in ("b0", "b1")
        ]
        + [
            RelationEntry(comp_id="k1", edit_id="1", boundary_id=bnd, spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag("w1", (0, 1), (1, 1))))
            for bnd in ("b0", "b1")
        ],
        boundaries=["b0", "b1"],
    )
    t_mp = _make_transport(
        "t_mp_b",
        d_mp,
        e_mp,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"]), AnchorMapEntry(model_comp="k1", target_comps=["j1"])],
        [PortMapEntry(target_port="w0", source_ports=["u0"], value_map=None, expr_map=_var_dag("u0")), PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1"))],
        pairs=[("1", "b0"), ("1", "b1")],
    )
    co_dmp, co_emp = validate_static_and_algebra(d_mp), validate_static_and_algebra(e_mp)
    clk_mp = _FakeClock()
    mp_tos: list[int] = []
    mp_calls = {"n": 0}

    def _chk_mp(self_s: z3.Solver, *args: Any) -> z3.CheckSatResult:
        mp_calls["n"] += 1
        if mp_calls["n"] == 1:  # Pair 0 Stage 1 spends 18ms -> Pair 0 Stage 3 singletons get 2ms
            clk_mp.advance(18.0)
            return z3.unsat
        if mp_calls["n"] <= 3:  # Pair 0 Stage 3 k0/k1 backward checks pass cleanly
            return z3.unsat
        # Pair 1 Stage 1 starts with fresh 15ms budget and times out after 5ms -> limit_ms must be 15.0!
        clk_mp.advance(5.0)
        return z3.unknown

    def _set_mp(self_s: z3.Solver, *args: Any, **kwargs: Any) -> Any:
        if len(args) >= 2 and args[0] == "timeout":
            mp_tos.append(int(args[1]))
            return orig_set(self_s, args[0], max(2000, int(args[1])), *args[2:], **kwargs)
        if "timeout" in kwargs:
            mp_tos.append(int(kwargs["timeout"]))
            return orig_set(self_s, *args, **{**kwargs, "timeout": max(2000, int(kwargs["timeout"]))})
        return orig_set(self_s, *args, **kwargs)

    with monkeypatch.context() as mp:
        mp.setattr(f1_mod.time, "perf_counter", clk_mp)
        mp.setattr(z3.Solver, "check", _chk_mp)
        mp.setattr(z3.Solver, "set", _set_mp)
        mp.setattr(z3, "TryFor", _safe_tryfor)
        v_mp = verify_f1_portfolio(co_dmp, co_emp, t_mp, ["k0", "k1"], [("1", "b0"), ("1", "b1")], caps=caps_15_20)
    assert mp_tos == [15, 2, 2, 15]
    assert v_mp.status == "timeout"
    assert isinstance(v_mp.counterexample, TimeoutDiagnostic)
    assert v_mp.counterexample.stage == "f1_stage1_folded_forward"
    assert v_mp.counterexample.limit_ms == 15.0


# ---------------------------------------------------------------------------
# T1-3e-f1 (BUG-09): Canonical GroundVal keys in compile_port_map_with_defs
# ---------------------------------------------------------------------------


def test_t1_3e_f1_canonical_ground_val_keys_in_port_map() -> None:
    """BUG-09: compile_port_map_with_defs canonicalizes GroundReal/GroundBitSet/GroundTuple."""
    rs = RealSort(kind="real", nonnegative=False, strictly_positive=False)
    isrt = IntRangeSort(kind="int_range", lo=0, hi=5)
    bv4 = FiniteSetSort(kind="finite_set", universe_size=4)
    bs = BoolSort(kind="bool")
    es = EnumSort(kind="enum", symbols=["True", "False"])
    tup_rb = TupleSort(kind="tuple", field_sorts=[ScalarPortSort(sort=rs), ScalarPortSort(sort=bv4)])

    # 1. Conflicting unreduced GroundReal, unordered GroundBitSet, and nested GroundTuple raise CFSIRError
    d_r = _make_simple_ext_or_sym_org(
        "D_b09",
        [PortDecl(port_id="ur", sort=rs), PortDecl(port_id="ub", sort=bv4), PortDecl(port_id="ut", sort=tup_rb), PortDecl(port_id="ubool", sort=bs), PortDecl(port_id="uint", sort=isrt), PortDecl(port_id="uenum", sort=es)],
        [CompDecl(comp_id="j0", footprint=["ur", "ub", "ut", "ubool", "uint", "uenum"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=_true_dag("ur"))) if False else RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    e_r = _make_simple_ext_or_sym_org(
        "E_b09",
        [PortDecl(port_id="wr", sort=rs), PortDecl(port_id="wt", sort=tup_rb), PortDecl(port_id="wb", sort=isrt), PortDecl(port_id="we", sort=es)],
        [CompDecl(comp_id="k0", footprint=["wr", "wt", "wb", "we"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))],
    )
    co_d, co_e = f1_mod.ensure_shared_context(validate_static_and_algebra(d_r), validate_static_and_algebra(e_r))
    ze, _, _ = co_d.make_fresh_port_env("__b09z")

    conflict_pms = [
        PortMapEntry(target_port="wr", source_ports=["ur"], value_map=[([real_val(1, 2)], real_val(1, 1)), ([real_val(2, 4)], real_val(2, 1))], expr_map=None),
        PortMapEntry(target_port="wr", source_ports=["ub"], value_map=[([bitset_val(0, 1)], real_val(1, 1)), ([bitset_val(1, 0)], real_val(2, 1))], expr_map=None),
        PortMapEntry(
            target_port="wr",
            source_ports=["ut"],
            value_map=[([tuple_val(real_val(1, 2), bitset_val(1, 0))], real_val(1, 1)), ([tuple_val(real_val(2, 4), bitset_val(0, 1, 0))], real_val(2, 1))],
            expr_map=None,
        ),
    ]
    for bad_pm in conflict_pms:
        t_bad = _make_transport(
            "t_bad",
            d_r,
            e_r,
            [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
            [bad_pm],
        )
        with pytest.raises(CFSIRError):
            compile_port_map_with_defs(co_d, co_e, t_bad, ze, target_ports_e=["wr"])

    # 2. Equivalent unreduced dst_vals deduplicate cleanly, and Bool(True)/Int(1)/Enum("True") stay distinct
    t_ok = _make_transport(
        "t_ok",
        d_r,
        e_r,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [
            PortMapEntry(
                target_port="wr",
                source_ports=["ur"],
                value_map=[([real_val(1, 2)], real_val(1, 3)), ([real_val(2, 4)], real_val(2, 6))],
                expr_map=None,
            ),
            PortMapEntry(
                target_port="wt",
                source_ports=["ub"],
                value_map=[
                    ([bitset_val(0, 1)], tuple_val(real_val(1, 3), bitset_val(2, 1))),
                    ([bitset_val(1, 0, 1)], tuple_val(real_val(2, 6), bitset_val(1, 2))),
                ],
                expr_map=None,
            ),
            PortMapEntry(target_port="wb", source_ports=["ubool"], value_map=[([bool_val(True)], int_val(1)), ([bool_val(False)], int_val(0))], expr_map=None),
            PortMapEntry(target_port="we", source_ports=["uenum"], value_map=[([enum_val("True")], enum_val("True")), ([enum_val("False")], enum_val("False"))], expr_map=None),
        ],
    )
    pi_e, pi_d = compile_port_map_with_defs(co_d, co_e, t_ok, ze, target_ports_e=["wr", "wt", "wb", "we"])
    assert set(pi_e) == {"wr", "wt", "wb", "we"} and set(pi_d) == {"wr", "wt", "wb", "we"}

    # 3. Non-tuple dst_val for TupleSort raises FragmentViolationError (a CFSIRError, not AttributeError)
    t_nontup = _make_transport(
        "t_nt",
        d_r,
        e_r,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="wt", source_ports=["ur"], value_map=[([real_val(1, 2)], int_val(1))], expr_map=None)],
    )
    with pytest.raises(FragmentViolationError):
        compile_port_map_with_defs(co_d, co_e, t_nontup, ze, target_ports_e=["wt"])

    # 4. Unknown source_ports raises CFSIRError (not KeyError)
    t_unksp = _make_transport(
        "t_usp",
        d_r,
        e_r,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="wr", source_ports=["missing_sp"], value_map=[([real_val(1, 2)], real_val(1, 2))], expr_map=None)],
    )
    with pytest.raises(CFSIRError):
        compile_port_map_with_defs(co_d, co_e, t_unksp, ze, target_ports_e=["wr"])

    # 5. End-to-end verify_f1_portfolio with unreduced/unsorted value_map passes cleanly
    d_e2e = _make_simple_ext_or_sym_org(
        "D_e2e_b09_v",
        [PortDecl(port_id="u", sort=bv4)],
        [CompDecl(comp_id="j0", footprint=["u"])],
        [RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[bitset_val(0, 1)]]))],
    )
    e_e2e = _make_simple_ext_or_sym_org(
        "E_e2e_b09_v",
        [PortDecl(port_id="w", sort=bv4)],
        [CompDecl(comp_id="k0", footprint=["w"])],
        [RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[bitset_val(1, 0)]]))],
    )
    t_e2e = _make_transport(
        "t_e2e_b09",
        d_e2e,
        e_e2e,
        [AnchorMapEntry(model_comp="k0", target_comps=["j0"])],
        [PortMapEntry(target_port="w", source_ports=["u"], value_map=[([bitset_val(0, 1)], bitset_val(1, 0)), ([bitset_val(1, 0)], bitset_val(0, 1))], expr_map=None)],
    )
    assert verify_f1_portfolio(validate_static_and_algebra(d_e2e), validate_static_and_algebra(e_e2e), t_e2e, ["k0"], [("1", "b0")]).status == "certified"


# ---------------------------------------------------------------------------
# Exhaustive-Set-Oracle Differential Fuzzing (ExtRel, SymFiniteRel, QF_LRA)
# ---------------------------------------------------------------------------


def test_exhaustive_set_oracle_differential_fuzzing() -> None:
    """30 randomized multi-cluster/sub_bg cases verified against brute-force 2^|Gamma|-1 oracle."""
    rng = random.Random(20261207)
    b01 = IntRangeSort(kind="int_range", lo=0, hi=1)
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)

    for trial in range(30):
        mode = "strengthened_v1" if trial % 2 == 0 else "strict_baseline"
        use_lra = trial % 6 == 5
        n_active = rng.choice([2, 3, 4])
        n_bg = rng.randint(0, 3)

        if not use_lra:
            # Generate discrete boolean/0-1 instances for BOTH ExtRel (finite_eval) and SymFiniteRel (Z3)
            d_ports = [PortDecl(port_id=f"u{i}", sort=b01) for i in range(n_active)]
            e_ports = [PortDecl(port_id=f"w{i}", sort=b01) for i in range(n_active)] + [
                PortDecl(port_id="w_ext", sort=b01)
            ]

            d_comps: list[CompDecl] = []
            d_rels_ext: list[RelationEntry] = []
            d_rels_sym: list[RelationEntry] = []
            e_comps: list[CompDecl] = []
            e_rels_ext: list[RelationEntry] = []
            e_rels_sym: list[RelationEntry] = []

            for i in range(n_active):
                fp_d = [f"u{i}"]
                fp_e = [f"w{i}"]
                if i > 0 and rng.random() < 0.45:
                    fp_d.append(f"u{i - 1}")
                    fp_e.append(f"w{i - 1}")
                d_comps.append(CompDecl(comp_id=f"j{i}", footprint=fp_d))
                e_comps.append(CompDecl(comp_id=f"k{i}", footprint=fp_e))

                all_tuples = list(itertools.product([0, 1], repeat=len(fp_d)))
                d_pick = [tup for tup in all_tuples if rng.random() < 0.65] or [rng.choice(all_tuples)]
                e_pick = [tup for tup in all_tuples if rng.random() < 0.7] or [rng.choice(all_tuples)]

                d_rels_ext.append(
                    RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(x) for x in t] for t in d_pick]))
                )
                e_rels_ext.append(
                    RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(x) for x in t] for t in e_pick]))
                )

                def _tuples_to_sym(fp: list[str], tups: list[tuple[int, ...]]) -> SymFiniteRel:
                    b = ExprBuilder()
                    disj = []
                    for t in tups:
                        conj = [b.eq(b.var(p), b.int_const(v)) for p, v in zip(fp, t)]
                        node = conj[0]
                        for c in conj[1:]:
                            node = b.and_(node, c)
                        disj.append(node)
                    root = disj[0]
                    for d in disj[1:]:
                        root = b.or_(root, d)
                    return SymFiniteRel(kind="sym_finite_rel", expr=b.build())

                d_rels_sym.append(RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=_tuples_to_sym(fp_d, d_pick)))
                e_rels_sym.append(RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=_tuples_to_sym(fp_e, e_pick)))

            sub_bg_ids: list[str] = []
            avail_e_ports = [f"w{i}" for i in range(n_active)] + ["w_ext"]
            for bi in range(n_bg):
                bg_id = f"bg{bi}"
                sub_bg_ids.append(bg_id)
                fp_bg = rng.sample(avail_e_ports, k=min(2, len(avail_e_ports)))
                e_comps.append(CompDecl(comp_id=bg_id, footprint=fp_bg))
                all_bg = list(itertools.product([0, 1], repeat=len(fp_bg)))
                bg_pick = [tup for tup in all_bg if rng.random() < 0.7] or [rng.choice(all_bg)]
                e_rels_ext.append(RelationEntry(comp_id=bg_id, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(x) for x in t] for t in bg_pick])))
                b = ExprBuilder()
                disj = []
                for t in bg_pick:
                    conj = [b.eq(b.var(p), b.int_const(v)) for p, v in zip(fp_bg, t)]
                    node = conj[0]
                    for c in conj[1:]:
                        node = b.and_(node, c)
                    disj.append(node)
                root = disj[0]
                for d in disj[1:]:
                    root = b.or_(root, d)
                e_rels_sym.append(RelationEntry(comp_id=bg_id, edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b.build())))

            gamma = [f"k{i}" for i in range(n_active)]
            d_ext = _make_simple_ext_or_sym_org(f"D_fz_ext_{trial}", d_ports, d_comps, d_rels_ext)
            e_ext = _make_simple_ext_or_sym_org(f"E_fz_ext_{trial}", e_ports, e_comps, e_rels_ext)
            d_sym = _make_simple_ext_or_sym_org(f"D_fz_sym_{trial}", d_ports, d_comps, d_rels_sym)
            e_sym = _make_simple_ext_or_sym_org(f"E_fz_sym_{trial}", e_ports, e_comps, e_rels_sym)
            lam = [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n_active)]
            pi = [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n_active)]
            t_ext = _make_transport(f"t_ext_{trial}", d_ext, e_ext, lam, pi)
            t_sym = _make_transport(f"t_sym_{trial}", d_sym, e_sym, lam, pi)

            oracle_ok, oracle_min_sz = _exhaustive_f1_oracle(
                d_ext, e_ext, t_ext, gamma, [("1", "b0")], sub_bg=sub_bg_ids, cfs_semantics_mode=mode
            )
            v_ext = verify_f1_portfolio(
                validate_static_and_algebra(d_ext),
                validate_static_and_algebra(e_ext),
                t_ext,
                gamma,
                [("1", "b0")],
                subnetwork_background=sub_bg_ids,
                cfs_semantics_mode=mode,  # type: ignore[arg-type]
            )
            v_sym = verify_f1_portfolio(
                validate_static_and_algebra(d_sym),
                validate_static_and_algebra(e_sym),
                t_sym,
                gamma,
                [("1", "b0")],
                subnetwork_background=sub_bg_ids,
                cfs_semantics_mode=mode,  # type: ignore[arg-type]
            )
            assert (v_ext.status == "certified") == oracle_ok
            assert (v_sym.status == "certified") == oracle_ok
            assert json.loads(v_ext.details_json)["exposure_complete"] is True
            assert json.loads(v_sym.details_json)["exposure_complete"] is True
            if not oracle_ok:
                assert isinstance(v_ext.counterexample, F1Counterexample)
                assert isinstance(v_sym.counterexample, F1Counterexample)
                assert len(v_ext.counterexample.subset_U) == oracle_min_sz
                assert len(v_sym.counterexample.subset_U) == oracle_min_sz
        else:
            # Small QF_LRA interval instances (n_active=3, optional bg)
            d_l = _make_simple_ext_or_sym_org(
                f"D_fz_lra_{trial}",
                [PortDecl(port_id=f"u{i}", sort=rs) for i in range(3)],
                [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}"]) for i in range(3)],
                [
                    RelationEntry(
                        comp_id=f"j{i}",
                        edit_id="1",
                        boundary_id="b0",
                        spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"u{i}", (0, 1), (rng.randint(1, 2), 1))),
                    )
                    for i in range(3)
                ],
            )
            e_l = _make_simple_ext_or_sym_org(
                f"E_fz_lra_{trial}",
                [PortDecl(port_id=f"w{i}", sort=rs) for i in range(3)] + [PortDecl(port_id="w_ext", sort=rs)],
                [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}"]) for i in range(3)] + [CompDecl(comp_id="bg0", footprint=["w0", "w1", "w_ext"])],
                [
                    RelationEntry(
                        comp_id=f"k{i}",
                        edit_id="1",
                        boundary_id="b0",
                        spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=_range_real_dag(f"w{i}", (0, 1), (rng.randint(1, 2), 1))),
                    )
                    for i in range(3)
                ]
                + [
                    RelationEntry(
                        comp_id="bg0",
                        edit_id="1",
                        boundary_id="b0",
                        spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=(lambda b: (b.le(b.add(b.var("w0"), b.var("w1")), b.add(b.real_const(2, 1), b.var("w_ext"))), b.build())[1])(ExprBuilder())),
                    )
                ],
            )
            t_l = _make_transport(
                f"t_lra_fz_{trial}",
                d_l,
                e_l,
                [AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(3)],
                [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(3)],
            )
            sub_bg_l = ["bg0"] if n_bg > 0 else []
            oracle_ok, oracle_min_sz = _exhaustive_f1_oracle(
                d_l, e_l, t_l, ["k0", "k1", "k2"], [("1", "b0")], sub_bg=sub_bg_l, cfs_semantics_mode=mode
            )
            v_l = verify_f1_portfolio(
                validate_static_and_algebra(d_l),
                validate_static_and_algebra(e_l),
                t_l,
                ["k0", "k1", "k2"],
                [("1", "b0")],
                subnetwork_background=sub_bg_l,
                cfs_semantics_mode=mode,  # type: ignore[arg-type]
            )
            assert (v_l.status == "certified") == oracle_ok
            assert json.loads(v_l.details_json)["exposure_complete"] is True
            if not oracle_ok:
                assert isinstance(v_l.counterexample, F1Counterexample)
                assert len(v_l.counterexample.subset_U) == oracle_min_sz
