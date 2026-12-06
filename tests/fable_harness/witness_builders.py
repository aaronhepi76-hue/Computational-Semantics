"""Reusable witness fixture builders for Milestone M1 (and future M2-M4) tests."""

from __future__ import annotations

from fable_harness.ir import (
    AlgebraicReparamDecl,
    CompDecl,
    ComposeEntry,
    EditCompositeTag,
    EditDecl,
    EditIdentityTag,
    EditPortSetTag,
    EditRelationReplaceTag,
    EditReportingTag,
    ExprBuilder,
    ExprDAG,
    ExtRel,
    FiniteSetSort,
    FullRel,
    GroundInt,
    IntRangeSort,
    IntSort,
    OrganizationIR,
    PortDecl,
    RealSort,
    RelationEntry,
    ScopeExclusion,
    SMTRel,
    SymFiniteRel,
    bitset_val,
    bool_val,
    enum_val,
    eq_const_dag,
    eq_real_dag,
    int_val,
    real_val,
)
from fable_harness.ir.sorts import BoolSort


def _sens_step_dag(p1: str, p2: str, m_occ: str, occ: str) -> ExprDAG:
    """Build BitVec(6) ExprFiniteForAll sensor law for a single time step."""
    b = ExprBuilder()

    def _body(sb: ExprBuilder) -> int:
        c = sb.var("c")
        in_occ = sb.in_set(c, sb.var(occ))
        at_p1 = sb.eq(sb.var(p1), c)
        at_p2 = sb.eq(sb.var(p2), c)
        either_pos = sb.or_(at_p1, at_p2)
        not_occluded = sb.not_(sb.in_set(c, sb.var(m_occ)))
        visible = sb.and_(either_pos, not_occluded)
        return sb.iff(in_occ, visible)

    b.finite_forall("c", 0, 5, _body)
    return b.build()


def _bounded_kin_dag(p0: str, v0: str, p1: str, v1: str, p2: str) -> ExprDAG:
    """Bounded inertial kinematics: p1 == p0 + v0 and p2 == p1 + v1."""
    b = ExprBuilder()
    step1 = b.eq(b.var(p1), b.add(b.var(p0), b.var(v0)))
    step2 = b.eq(b.var(p2), b.add(b.var(p1), b.var(v1)))
    b.and_(step1, step2)
    return b.build()


def _clamp_expr(sb: ExprBuilder, raw_expr: int) -> int:
    """Clamp an integer expression into [0, 5]."""
    zero = sb.int_const(0)
    five = sb.int_const(5)
    return sb.ite(
        sb.lt(raw_expr, zero),
        zero,
        sb.ite(sb.gt(raw_expr, five), five, raw_expr),
    )


def _clamped_kin_dag(p0: str, v0: str, p1: str, v1: str, p2: str) -> ExprDAG:
    """Hard-wall clamped kinematics on [0, 5]."""
    b = ExprBuilder()
    raw1 = b.add(b.var(p0), b.var(v0))
    clamped1 = _clamp_expr(b, raw1)
    eq1 = b.eq(b.var(p1), clamped1)
    raw2 = b.add(b.var(p1), b.var(v1))
    clamped2 = _clamp_expr(b, raw2)
    eq2 = b.eq(b.var(p2), clamped2)
    b.and_(eq1, eq2)
    return b.build()


def _mod6_kin_dag(p0: str, v0: str, p1: str, v1: str, p2: str) -> ExprDAG:
    """Modulo-6 ring wraparound kinematics on {0..5}."""
    b = ExprBuilder()
    six = b.int_const(6)
    step1 = b.eq(b.var(p1), b.mod(b.add(b.var(p0), b.var(v0)), six))
    step2 = b.eq(b.var(p2), b.mod(b.add(b.var(p1), b.var(v1)), six))
    b.and_(step1, step2)
    return b.build()


def _vel_inertial_dag(v0: str, v1: str) -> ExprDAG:
    b = ExprBuilder()
    b.eq(b.var(v1), b.var(v0))
    return b.build()


def _and_two_eq_dag(p_a: str, v_a: int, p_b: str, v_b: int) -> ExprDAG:
    b = ExprBuilder()
    e1 = b.eq(b.var(p_a), b.int_const(v_a))
    e2 = b.eq(b.var(p_b), b.int_const(v_b))
    b.and_(e1, e2)
    return b.build()


def _sens_blind_cell3_dag(p1: str, p2: str, m_occ: str, occ: str) -> ExprDAG:
    """Reporting-relation edit on sens_2 that also blinds cell 3 without changing p1/p2."""
    b = ExprBuilder()

    def _body(sb: ExprBuilder) -> int:
        c = sb.var("c")
        in_occ = sb.in_set(c, sb.var(occ))
        at_p1 = sb.eq(sb.var(p1), c)
        at_p2 = sb.eq(b_var := sb.var(p2), c)
        del b_var
        either_pos = sb.or_(at_p1, at_p2)
        not_occluded = sb.not_(sb.in_set(c, sb.var(m_occ)))
        not_cell3 = sb.neq(c, sb.int_const(3))
        visible = sb.and_(either_pos, not_occluded, not_cell3)
        return sb.iff(in_occ, visible)

    b.finite_forall("c", 0, 5, _body)
    return b.build()


def _build_derivation10_with_kin_mode(
    kin_mode: str = "bounded",
    include_set_occ: bool = False,
) -> tuple[OrganizationIR, list[tuple[str, str]], list[ScopeExclusion]]:
    """Build Derivation 10 6-cell organization with selectable boundary kinematics."""
    ports = [
        PortDecl(port_id="p1_0", sort=IntRangeSort(kind="int_range", lo=0, hi=5)),
        PortDecl(port_id="p1_1", sort=IntRangeSort(kind="int_range", lo=0, hi=5)),
        PortDecl(port_id="p1_2", sort=IntRangeSort(kind="int_range", lo=0, hi=5)),
        PortDecl(port_id="v1_0", sort=IntRangeSort(kind="int_range", lo=-1, hi=1)),
        PortDecl(port_id="v1_1", sort=IntRangeSort(kind="int_range", lo=-1, hi=1)),
        PortDecl(port_id="p2_0", sort=IntRangeSort(kind="int_range", lo=0, hi=5)),
        PortDecl(port_id="p2_1", sort=IntRangeSort(kind="int_range", lo=0, hi=5)),
        PortDecl(port_id="p2_2", sort=IntRangeSort(kind="int_range", lo=0, hi=5)),
        PortDecl(port_id="v2_0", sort=IntRangeSort(kind="int_range", lo=-1, hi=1)),
        PortDecl(port_id="v2_1", sort=IntRangeSort(kind="int_range", lo=-1, hi=1)),
        PortDecl(port_id="m_occ", sort=FiniteSetSort(kind="finite_set", universe_size=6)),
        PortDecl(port_id="occ_0", sort=FiniteSetSort(kind="finite_set", universe_size=6)),
        PortDecl(port_id="occ_1", sort=FiniteSetSort(kind="finite_set", universe_size=6)),
        PortDecl(port_id="occ_2", sort=FiniteSetSort(kind="finite_set", universe_size=6)),
    ]
    components = [
        CompDecl(comp_id="init_pos_1", footprint=["p1_0"]),
        CompDecl(comp_id="init_vel_1", footprint=["v1_0"]),
        CompDecl(comp_id="vel_step_1", footprint=["v1_0", "v1_1"]),
        CompDecl(comp_id="kin_1", footprint=["p1_0", "p1_1", "p1_2", "v1_0", "v1_1"]),
        CompDecl(comp_id="init_pos_2", footprint=["p2_0"]),
        CompDecl(comp_id="init_vel_2", footprint=["v2_0"]),
        CompDecl(comp_id="vel_step_2", footprint=["v2_0", "v2_1"]),
        CompDecl(comp_id="kin_2", footprint=["p2_0", "p2_1", "p2_2", "v2_0", "v2_1"]),
        CompDecl(comp_id="occ_mask", footprint=["m_occ"]),
        CompDecl(comp_id="sens_0", footprint=["p1_0", "p2_0", "m_occ", "occ_0"]),
        CompDecl(comp_id="sens_1", footprint=["p1_1", "p2_1", "m_occ", "occ_1"]),
        CompDecl(comp_id="sens_2", footprint=["p1_2", "p2_2", "m_occ", "occ_2"]),
    ]

    if kin_mode == "bounded":
        kin_fn = _bounded_kin_dag
        org_id = "P_bounded_6cell"
    elif kin_mode == "clamp":
        kin_fn = _clamped_kin_dag
        org_id = "P_clamp_6cell"
    elif kin_mode == "mod6":
        kin_fn = _mod6_kin_dag
        org_id = "P_mod6_6cell"
    else:
        raise ValueError(f"Unsupported kin_mode {kin_mode!r}")

    edits: list[EditDecl] = [
        EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
        EditDecl(edit_id="occlude(2)", repl=["occ_mask"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        EditDecl(edit_id="occlude(3)", repl=["occ_mask"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        EditDecl(
            edit_id="swap",
            repl=["init_pos_1", "init_vel_1", "init_pos_2", "init_vel_2"],
            edit_tag=EditRelationReplaceTag(kind="rel_replace"),
        ),
    ]
    relations: list[RelationEntry] = [
        RelationEntry(
            comp_id="init_pos_1",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("p1_0", 1)),
        ),
        RelationEntry(
            comp_id="init_vel_1",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v1_0", 1)),
        ),
        RelationEntry(
            comp_id="vel_step_1",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=_vel_inertial_dag("v1_0", "v1_1")),
        ),
        RelationEntry(
            comp_id="kin_1",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=kin_fn("p1_0", "v1_0", "p1_1", "v1_1", "p1_2")),
        ),
        RelationEntry(
            comp_id="init_pos_2",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("p2_0", 5)),
        ),
        RelationEntry(
            comp_id="init_vel_2",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v2_0", 0)),
        ),
        RelationEntry(
            comp_id="vel_step_2",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=_vel_inertial_dag("v2_0", "v2_1")),
        ),
        RelationEntry(
            comp_id="kin_2",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=kin_fn("p2_0", "v2_0", "p2_1", "v2_1", "p2_2")),
        ),
        RelationEntry(
            comp_id="occ_mask",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("m_occ", bitset_val())),
        ),
        RelationEntry(
            comp_id="sens_0",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=_sens_step_dag("p1_0", "p2_0", "m_occ", "occ_0")),
        ),
        RelationEntry(
            comp_id="sens_1",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=_sens_step_dag("p1_1", "p2_1", "m_occ", "occ_1")),
        ),
        RelationEntry(
            comp_id="sens_2",
            edit_id="1",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=_sens_step_dag("p1_2", "p2_2", "m_occ", "occ_2")),
        ),
        # Overrides for occlude(2), occlude(3), swap
        RelationEntry(
            comp_id="occ_mask",
            edit_id="occlude(2)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("m_occ", bitset_val(2))),
        ),
        RelationEntry(
            comp_id="occ_mask",
            edit_id="occlude(3)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("m_occ", bitset_val(3))),
        ),
        RelationEntry(
            comp_id="init_pos_1",
            edit_id="swap",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("p1_0", 5)),
        ),
        RelationEntry(
            comp_id="init_vel_1",
            edit_id="swap",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v1_0", 0)),
        ),
        RelationEntry(
            comp_id="init_pos_2",
            edit_id="swap",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("p2_0", 1)),
        ),
        RelationEntry(
            comp_id="init_vel_2",
            edit_id="swap",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v2_0", 1)),
        ),
    ]

    for x in range(6):
        e1 = f"displace(1,{x})"
        e2 = f"displace(2,{x})"
        edits.append(
            EditDecl(
                edit_id=e1,
                repl=["init_pos_1"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="p1_0",
                    assigned_comp_id="init_pos_1",
                    target_values=[int_val(x)],
                ),
            )
        )
        edits.append(
            EditDecl(
                edit_id=e2,
                repl=["init_pos_2"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="p2_0",
                    assigned_comp_id="init_pos_2",
                    target_values=[int_val(x)],
                ),
            )
        )
        relations.append(
            RelationEntry(
                comp_id="init_pos_1",
                edit_id=e1,
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("p1_0", x)),
            )
        )
        relations.append(
            RelationEntry(
                comp_id="init_pos_2",
                edit_id=e2,
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("p2_0", x)),
            )
        )

    for v in (-1, 0, 1):
        e1_0 = f"set_vel(1,0,{v})"
        e2_0 = f"set_vel(2,0,{v})"
        edits.append(
            EditDecl(
                edit_id=e1_0,
                repl=["init_vel_1"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="v1_0",
                    assigned_comp_id="init_vel_1",
                    target_values=[int_val(v)],
                ),
            )
        )
        edits.append(
            EditDecl(
                edit_id=e2_0,
                repl=["init_vel_2"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="v2_0",
                    assigned_comp_id="init_vel_2",
                    target_values=[int_val(v)],
                ),
            )
        )
        relations.append(
            RelationEntry(
                comp_id="init_vel_1",
                edit_id=e1_0,
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v1_0", v)),
            )
        )
        relations.append(
            RelationEntry(
                comp_id="init_vel_2",
                edit_id=e2_0,
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v2_0", v)),
            )
        )

        e1_1 = f"set_vel(1,1,{v})"
        e2_1 = f"set_vel(2,1,{v})"
        edits.append(
            EditDecl(
                edit_id=e1_1,
                repl=["vel_step_1"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="v1_1",
                    assigned_comp_id="vel_step_1",
                    target_values=[int_val(v)],
                ),
            )
        )
        edits.append(
            EditDecl(
                edit_id=e2_1,
                repl=["vel_step_2"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="v2_1",
                    assigned_comp_id="vel_step_2",
                    target_values=[int_val(v)],
                ),
            )
        )
        relations.append(
            RelationEntry(
                comp_id="vel_step_1",
                edit_id=e1_1,
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v1_1", v)),
            )
        )
        relations.append(
            RelationEntry(
                comp_id="vel_step_2",
                edit_id=e2_1,
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v2_1", v)),
            )
        )

    # Composite edits: occlude(2) o set_vel(1,1,0), occlude(2) o set_vel(2,1,0), displace(1,0) o set_vel(1,0,-1)
    edits.append(
        EditDecl(
            edit_id="occlude(2) o set_vel(1,1,0)",
            repl=["occ_mask", "vel_step_1"],
            edit_tag=EditCompositeTag(
                kind="composite",
                sub_tags=[
                    EditRelationReplaceTag(kind="rel_replace"),
                    EditPortSetTag(
                        kind="port_set",
                        port_id="v1_1",
                        assigned_comp_id="vel_step_1",
                        target_values=[int_val(0)],
                    ),
                ],
            ),
        )
    )
    relations.append(
        RelationEntry(
            comp_id="occ_mask",
            edit_id="occlude(2) o set_vel(1,1,0)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("m_occ", bitset_val(2))),
        )
    )
    relations.append(
        RelationEntry(
            comp_id="vel_step_1",
            edit_id="occlude(2) o set_vel(1,1,0)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v1_1", 0)),
        )
    )

    edits.append(
        EditDecl(
            edit_id="occlude(2) o set_vel(2,1,0)",
            repl=["occ_mask", "vel_step_2"],
            edit_tag=EditCompositeTag(
                kind="composite",
                sub_tags=[
                    EditRelationReplaceTag(kind="rel_replace"),
                    EditPortSetTag(
                        kind="port_set",
                        port_id="v2_1",
                        assigned_comp_id="vel_step_2",
                        target_values=[int_val(0)],
                    ),
                ],
            ),
        )
    )
    relations.append(
        RelationEntry(
            comp_id="occ_mask",
            edit_id="occlude(2) o set_vel(2,1,0)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("m_occ", bitset_val(2))),
        )
    )
    relations.append(
        RelationEntry(
            comp_id="vel_step_2",
            edit_id="occlude(2) o set_vel(2,1,0)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v2_1", 0)),
        )
    )

    edits.append(
        EditDecl(
            edit_id="displace(1,0) o set_vel(1,0,-1)",
            repl=["init_pos_1", "init_vel_1"],
            edit_tag=EditCompositeTag(
                kind="composite",
                sub_tags=[
                    EditPortSetTag(
                        kind="port_set",
                        port_id="p1_0",
                        assigned_comp_id="init_pos_1",
                        target_values=[int_val(0)],
                    ),
                    EditPortSetTag(
                        kind="port_set",
                        port_id="v1_0",
                        assigned_comp_id="init_vel_1",
                        target_values=[int_val(-1)],
                    ),
                ],
            ),
        )
    )
    relations.append(
        RelationEntry(
            comp_id="init_pos_1",
            edit_id="displace(1,0) o set_vel(1,0,-1)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("p1_0", 0)),
        )
    )
    relations.append(
        RelationEntry(
            comp_id="init_vel_1",
            edit_id="displace(1,0) o set_vel(1,0,-1)",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("v1_0", -1)),
        )
    )

    # Reporting edit on sens_2 for IsObservation check (leaves p1_0..v2_1 invariant)
    edits.append(
        EditDecl(
            edit_id="sensor_blind_2",
            repl=["sens_2"],
            edit_tag=EditReportingTag(
                kind="reporting_edit",
                reported_port_id="occ_2",
                source_port_id="p1_0",
                reporting_comp_id="sens_2",
            ),
        )
    )
    relations.append(
        RelationEntry(
            comp_id="sens_2",
            edit_id="sensor_blind_2",
            boundary_id="b0",
            spec=SymFiniteRel(
                kind="sym_finite_rel",
                expr=_sens_blind_cell3_dag("p1_2", "p2_2", "m_occ", "occ_2"),
            ),
        )
    )

    if include_set_occ:
        edits.append(
            EditDecl(
                edit_id="set_occ2_empty",
                repl=["sens_2"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="occ_2",
                    assigned_comp_id="sens_2",
                    target_values=[bitset_val(5)],
                ),
            )
        )
        relations.append(
            RelationEntry(
                comp_id="sens_2",
                edit_id="set_occ2_empty",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("occ_2", bitset_val(5))),
            )
        )

    compose_table = [
        ComposeEntry(second_edit="swap", first_edit="swap", result_edit="1"),
        ComposeEntry(second_edit="occlude(2)", first_edit="set_vel(1,1,0)", result_edit="occlude(2) o set_vel(1,1,0)"),
        ComposeEntry(second_edit="set_vel(1,1,0)", first_edit="occlude(2)", result_edit="occlude(2) o set_vel(1,1,0)"),
        ComposeEntry(second_edit="occlude(2)", first_edit="set_vel(2,1,0)", result_edit="occlude(2) o set_vel(2,1,0)"),
        ComposeEntry(second_edit="set_vel(2,1,0)", first_edit="occlude(2)", result_edit="occlude(2) o set_vel(2,1,0)"),
        ComposeEntry(second_edit="displace(1,0)", first_edit="set_vel(1,0,-1)", result_edit="displace(1,0) o set_vel(1,0,-1)"),
        ComposeEntry(second_edit="set_vel(1,0,-1)", first_edit="displace(1,0)", result_edit="displace(1,0) o set_vel(1,0,-1)"),
    ]

    org = OrganizationIR(
        org_id=org_id,
        ports=ports,
        components=components,
        boundaries=["b0"],
        identity_edit="1",
        edits=edits,
        compose_table=compose_table,
        relations=relations,
    )

    c_ext_edits = [
        "1",
        "displace(1,0)",
        "displace(1,1)",
        "displace(1,2)",
        "displace(1,3)",
        "displace(2,5)",
        "displace(2,4)",
        "displace(2,3)",
        "displace(2,2)",
        "set_vel(1,0,0)",
        "set_vel(1,0,1)",
        "set_vel(1,1,0)",
        "set_vel(1,1,1)",
        "set_vel(2,0,0)",
        "set_vel(2,0,-1)",
        "set_vel(2,1,0)",
        "set_vel(2,1,-1)",
        "occlude(2)",
        "occlude(3)",
        "swap",
        "occlude(2) o set_vel(1,1,0)",
        "occlude(2) o set_vel(2,1,0)",
    ]
    if include_set_occ:
        c_ext_edits.append("set_occ2_empty")

    contract_pairs = [(a, "b0") for a in c_ext_edits]
    oob_edits = {
        "displace(1,4)",
        "displace(1,5)",
        "set_vel(1,0,-1)",
        "displace(1,0) o set_vel(1,0,-1)",
        "set_vel(2,0,1)",
        "set_vel(2,1,1)",
    }
    in_c = set(c_ext_edits)
    exclusions = [
        ScopeExclusion(
            edit_id=e.edit_id,
            reason_kind="physical_scope" if e.edit_id in oob_edits else "formal_scope",
            rationale=(
                "out-of-bounds transition outside bounded 6-cell line {0..5}"
                if e.edit_id in oob_edits
                else "excluded from symmetric Derivation 10 contract slice"
            ),
        )
        for e in edits
        if e.edit_id not in in_c
    ]
    return org, contract_pairs, exclusions


def build_derivation10_P(
    include_set_occ: bool = False,
) -> tuple[OrganizationIR, list[tuple[str, str]], list[ScopeExclusion]]:
    """Build Derivation 10 bounded 6-cell {0..5} organization, contract pairs, and exclusions."""
    return _build_derivation10_with_kin_mode(kin_mode="bounded", include_set_occ=include_set_occ)


def build_derivation10_clamp() -> tuple[OrganizationIR, list[tuple[str, str]], list[ScopeExclusion]]:
    """Build Derivation 10 hard-wall clamp variant on {0..5} (CFS-S06 comparison)."""
    return _build_derivation10_with_kin_mode(kin_mode="clamp", include_set_occ=False)


def build_derivation10_mod6() -> tuple[OrganizationIR, list[tuple[str, str]], list[ScopeExclusion]]:
    """Build Derivation 10 modulo-6 ring wraparound variant on {0..5} (CFS-S06 comparison)."""
    return _build_derivation10_with_kin_mode(kin_mode="mod6", include_set_occ=False)


def _xor_eq_dag(out_p: str, in_a: str, in_b: str) -> ExprDAG:
    b = ExprBuilder()
    b.iff(b.var(out_p), b.xor(b.var(in_a), b.var(in_b)))
    return b.build()


def _bool_eq_dag(p_a: str, p_b: str) -> ExprDAG:
    b = ExprBuilder()
    b.iff(b.var(p_a), b.var(p_b))
    return b.build()


def build_xor_masker() -> tuple[OrganizationIR, list[tuple[str, str]]]:
    """Build W4-06 XOR masker organization w = u xor up and contract."""
    org = OrganizationIR(
        org_id="xor_masker",
        ports=[
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="up", sort=BoolSort(kind="bool")),
            PortDecl(port_id="w", sort=BoolSort(kind="bool")),
        ],
        components=[
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cup", footprint=["up"]),
            CompDecl(comp_id="cw", footprint=["u", "up", "w"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u_1",
                repl=["cu"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="u",
                    assigned_comp_id="cu",
                    target_values=[bool_val(True)],
                ),
            ),
            EditDecl(
                edit_id="set_up_0",
                repl=["cup"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="up",
                    assigned_comp_id="cup",
                    target_values=[bool_val(False)],
                ),
            ),
            EditDecl(
                edit_id="set_w_0",
                repl=["cw"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="w",
                    assigned_comp_id="cw",
                    target_values=[bool_val(False)],
                ),
            ),
            EditDecl(
                edit_id="set_u1_up0",
                repl=["cu", "cup"],
                edit_tag=EditCompositeTag(
                    kind="composite",
                    sub_tags=[
                        EditPortSetTag(
                            kind="port_set",
                            port_id="u",
                            assigned_comp_id="cu",
                            target_values=[bool_val(True)],
                        ),
                        EditPortSetTag(
                            kind="port_set",
                            port_id="up",
                            assigned_comp_id="cup",
                            target_values=[bool_val(False)],
                        ),
                    ],
                ),
            ),
        ],
        compose_table=[
            ComposeEntry(second_edit="set_u_1", first_edit="set_up_0", result_edit="set_u1_up0"),
            ComposeEntry(second_edit="set_up_0", first_edit="set_u_1", result_edit="set_u1_up0"),
        ],
        relations=[
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cup", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="cw",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_xor_eq_dag("w", "u", "up")),
            ),
            RelationEntry(
                comp_id="cu",
                edit_id="set_u_1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True)),
            ),
            RelationEntry(
                comp_id="cup",
                edit_id="set_up_0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("up", False)),
            ),
            RelationEntry(
                comp_id="cw",
                edit_id="set_w_0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False)),
            ),
            RelationEntry(
                comp_id="cu",
                edit_id="set_u1_up0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True)),
            ),
            RelationEntry(
                comp_id="cup",
                edit_id="set_u1_up0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("up", False)),
            ),
        ],
    )
    c_xor = [("1", "b0"), ("set_u_1", "b0"), ("set_up_0", "b0"), ("set_w_0", "b0"), ("set_u1_up0", "b0")]
    return org, c_xor


def build_collider_trap() -> tuple[OrganizationIR, list[tuple[str, str]]]:
    """Build W4-06 collider bias trap: up = u xor v, w = v."""
    org = OrganizationIR(
        org_id="collider_trap",
        ports=[
            PortDecl(port_id="u", sort=BoolSort(kind="bool")),
            PortDecl(port_id="v", sort=BoolSort(kind="bool")),
            PortDecl(port_id="up", sort=BoolSort(kind="bool")),
            PortDecl(port_id="w", sort=BoolSort(kind="bool")),
        ],
        components=[
            CompDecl(comp_id="cu", footprint=["u"]),
            CompDecl(comp_id="cv", footprint=["v"]),
            CompDecl(comp_id="cup", footprint=["u", "v", "up"]),
            CompDecl(comp_id="cw", footprint=["v", "w"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_u_1",
                repl=["cu"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="u",
                    assigned_comp_id="cu",
                    target_values=[bool_val(True)],
                ),
            ),
            EditDecl(
                edit_id="set_up_0",
                repl=["cup"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="up",
                    assigned_comp_id="cup",
                    target_values=[bool_val(False)],
                ),
            ),
            EditDecl(
                edit_id="set_w_0",
                repl=["cw"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="w",
                    assigned_comp_id="cw",
                    target_values=[bool_val(False)],
                ),
            ),
            EditDecl(
                edit_id="set_u1_up0",
                repl=["cu", "cup"],
                edit_tag=EditCompositeTag(
                    kind="composite",
                    sub_tags=[
                        EditPortSetTag(
                            kind="port_set",
                            port_id="u",
                            assigned_comp_id="cu",
                            target_values=[bool_val(True)],
                        ),
                        EditPortSetTag(
                            kind="port_set",
                            port_id="up",
                            assigned_comp_id="cup",
                            target_values=[bool_val(False)],
                        ),
                    ],
                ),
            ),
        ],
        compose_table=[
            ComposeEntry(second_edit="set_u_1", first_edit="set_up_0", result_edit="set_u1_up0"),
            ComposeEntry(second_edit="set_up_0", first_edit="set_u_1", result_edit="set_u1_up0"),
        ],
        relations=[
            RelationEntry(comp_id="cu", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cv", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(
                comp_id="cup",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_xor_eq_dag("up", "u", "v")),
            ),
            RelationEntry(
                comp_id="cw",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=_bool_eq_dag("w", "v")),
            ),
            RelationEntry(
                comp_id="cu",
                edit_id="set_u_1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True)),
            ),
            RelationEntry(
                comp_id="cup",
                edit_id="set_up_0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("up", False)),
            ),
            RelationEntry(
                comp_id="cw",
                edit_id="set_w_0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("w", False)),
            ),
            RelationEntry(
                comp_id="cu",
                edit_id="set_u1_up0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u", True)),
            ),
            RelationEntry(
                comp_id="cup",
                edit_id="set_u1_up0",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("up", False)),
            ),
        ],
    )
    c_col = [("1", "b0"), ("set_u_1", "b0"), ("set_up_0", "b0"), ("set_w_0", "b0"), ("set_u1_up0", "b0")]
    return org, c_col


def build_shadow_qfnra() -> tuple[
    OrganizationIR,
    list[AlgebraicReparamDecl],
    list[tuple[str, str]],
    list[tuple[str, str]],
]:
    """Build W5-06 continuous QF_NRA shadow organization s = h * c (c = cot theta > 0)."""
    b_law = ExprBuilder()
    b_law.eq(b_law.var("s"), b_law.mul(b_law.var("h"), b_law.var("c")))
    law_dag = b_law.build()

    org = OrganizationIR(
        org_id="shadow_qfnra",
        ports=[
            PortDecl(port_id="h", sort=RealSort(kind="real", nonnegative=False, strictly_positive=True)),
            PortDecl(port_id="c", sort=RealSort(kind="real", nonnegative=False, strictly_positive=True)),
            PortDecl(port_id="s", sort=RealSort(kind="real", nonnegative=False, strictly_positive=True)),
        ],
        components=[
            CompDecl(comp_id="comp_h", footprint=["h"]),
            CompDecl(comp_id="comp_c", footprint=["c"]),
            CompDecl(comp_id="comp_shadow", footprint=["h", "c", "s"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_h_6",
                repl=["comp_h"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="h",
                    assigned_comp_id="comp_h",
                    target_values=[real_val(6, 1)],
                ),
            ),
            EditDecl(
                edit_id="set_c_2",
                repl=["comp_c"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="c",
                    assigned_comp_id="comp_c",
                    target_values=[real_val(2, 1)],
                ),
            ),
            EditDecl(
                edit_id="set_s_10",
                repl=["comp_shadow"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="s",
                    assigned_comp_id="comp_shadow",
                    target_values=[real_val(10, 1)],
                ),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="comp_h",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_real_dag("h", 3, 1)),
            ),
            RelationEntry(
                comp_id="comp_c",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_real_dag("c", 1, 1)),
            ),
            RelationEntry(
                comp_id="comp_shadow",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=law_dag),
            ),
            RelationEntry(
                comp_id="comp_h",
                edit_id="set_h_6",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_real_dag("h", 6, 1)),
            ),
            RelationEntry(
                comp_id="comp_c",
                edit_id="set_c_2",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_real_dag("c", 2, 1)),
            ),
            RelationEntry(
                comp_id="comp_shadow",
                edit_id="set_s_10",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_NRA", expr=eq_real_dag("s", 10, 1)),
            ),
        ],
    )
    reparams = [
        AlgebraicReparamDecl(
            orig_expr_desc="s = h * cot(theta), h > 0, 0 < theta < pi/2",
            auxiliary_port_id="c",
            monotonic_domain_guard="0 < theta < pi/2 <-> c in (0, +inf) strict order-reversing",
            isomorphism_rationale="cot is strictly decreasing bijection on (0, pi/2) -> (0, +inf)",
        )
    ]
    c_prod = [("1", "b0"), ("set_h_6", "b0"), ("set_c_2", "b0"), ("set_s_10", "b0")]
    c_id = [("1", "b0"), ("set_s_10", "b0")]
    return org, reparams, c_prod, c_id


def build_shadow_discrete() -> tuple[OrganizationIR, list[tuple[str, str]], list[tuple[str, str]]]:
    """Build discrete finite-domain W5-06 D_shadow organization."""
    shadow_rows = [
        [int_val(hv), int_val(cv), int_val(hv * cv)]
        for hv in (2, 3)
        for cv in (1, 2)
    ]
    set_s_6_rows = [
        [int_val(hv), int_val(cv), int_val(6)]
        for hv in (2, 3)
        for cv in (1, 2)
    ]

    org = OrganizationIR(
        org_id="D_shadow",
        ports=[
            PortDecl(port_id="h", sort=IntRangeSort(kind="int_range", lo=2, hi=3)),
            PortDecl(port_id="c", sort=IntRangeSort(kind="int_range", lo=1, hi=2)),
            PortDecl(port_id="s", sort=IntRangeSort(kind="int_range", lo=2, hi=6)),
        ],
        components=[
            CompDecl(comp_id="comp_h", footprint=["h"]),
            CompDecl(comp_id="comp_c", footprint=["c"]),
            CompDecl(comp_id="comp_shadow", footprint=["h", "c", "s"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="set_h_3",
                repl=["comp_h"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="h",
                    assigned_comp_id="comp_h",
                    target_values=[int_val(3)],
                ),
            ),
            EditDecl(
                edit_id="set_c_2",
                repl=["comp_c"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="c",
                    assigned_comp_id="comp_c",
                    target_values=[int_val(2)],
                ),
            ),
            EditDecl(
                edit_id="set_s_6",
                repl=["comp_shadow"],
                edit_tag=EditPortSetTag(
                    kind="port_set",
                    port_id="s",
                    assigned_comp_id="comp_shadow",
                    target_values=[int_val(6)],
                ),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="comp_h",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("h", 2)),
            ),
            RelationEntry(
                comp_id="comp_c",
                edit_id="1",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("c", 1)),
            ),
            RelationEntry(
                comp_id="comp_shadow",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=shadow_rows),
            ),
            RelationEntry(
                comp_id="comp_h",
                edit_id="set_h_3",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("h", 3)),
            ),
            RelationEntry(
                comp_id="comp_c",
                edit_id="set_c_2",
                boundary_id="b0",
                spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("c", 2)),
            ),
            RelationEntry(
                comp_id="comp_shadow",
                edit_id="set_s_6",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=set_s_6_rows),
            ),
        ],
    )
    c_prod = [("1", "b0"), ("set_h_3", "b0"), ("set_c_2", "b0"), ("set_s_6", "b0")]
    c_id = [("1", "b0"), ("set_s_6", "b0")]
    return org, c_prod, c_id


def build_two_balance_qflra() -> tuple[OrganizationIR, list[tuple[str, str]]]:
    """Build W5-01 two-balance QF_LRA organization with (I4) repeat/calibration edits."""
    b_a = ExprBuilder()
    b_a.eq(b_a.var("y1"), b_a.add(b_a.var("x"), b_a.var("bA")))
    dag_a = b_a.build()

    b_b = ExprBuilder()
    b_b.eq(b_b.var("y2"), b_b.add(b_b.var("x"), b_b.var("bB")))
    dag_b = b_b.build()

    b_rep = ExprBuilder()
    b_rep.eq(b_rep.var("y3"), b_rep.add(b_rep.var("x"), b_rep.var("bA")))
    dag_rep = b_rep.build()

    b_cal = ExprBuilder()
    b_cal.eq(b_cal.var("y3"), b_cal.var("bB"))
    dag_cal = b_cal.build()

    org = OrganizationIR(
        org_id="two_balance_qflra",
        ports=[
            PortDecl(port_id="x", sort=RealSort(kind="real", nonnegative=True, strictly_positive=False)),
            PortDecl(port_id="bA", sort=RealSort(kind="real", nonnegative=True, strictly_positive=False)),
            PortDecl(port_id="bB", sort=RealSort(kind="real", nonnegative=True, strictly_positive=False)),
            PortDecl(port_id="y1", sort=RealSort(kind="real", nonnegative=True, strictly_positive=False)),
            PortDecl(port_id="y2", sort=RealSort(kind="real", nonnegative=True, strictly_positive=False)),
            PortDecl(port_id="y3", sort=RealSort(kind="real", nonnegative=True, strictly_positive=False)),
        ],
        components=[
            CompDecl(comp_id="bal_A", footprint=["x", "bA", "y1"]),
            CompDecl(comp_id="bal_B", footprint=["x", "bB", "y2"]),
            CompDecl(comp_id="cal_B", footprint=["x", "bA", "bB", "y3"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="repeat_row1", repl=["cal_B"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="independent_cal", repl=["cal_B"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="bal_A", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=dag_a)),
            RelationEntry(comp_id="bal_B", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=dag_b)),
            RelationEntry(comp_id="cal_B", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="cal_B", edit_id="repeat_row1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=dag_rep)),
            RelationEntry(comp_id="cal_B", edit_id="independent_cal", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=dag_cal)),
        ],
    )
    contract = [("1", "b0"), ("repeat_row1", "b0"), ("independent_cal", "b0")]
    return org, contract


def build_mod5_or_mod3_qflia() -> tuple[OrganizationIR, OrganizationIR]:
    """Build W5-02 mod-3 23-token QF_LIA obstruction org and divisible QF_LRA contrast org."""
    # Single-step token-transfer transition relation + mod-3 invariant in QF_LIA
    b_step = ExprBuilder()
    z_vars = [b_step.var(f"z{i}") for i in range(3)]
    zp_vars = [b_step.var(f"zp{i}") for i in range(3)]
    one = b_step.int_const(1)

    transfer_clauses: list[int] = []
    for src in range(3):
        for dst in range(3):
            if src == dst:
                continue
            other = 3 - src - dst
            cond = b_step.ge(z_vars[src], one)
            eq_src = b_step.eq(zp_vars[src], b_step.sub(z_vars[src], one))
            eq_dst = b_step.eq(zp_vars[dst], b_step.add(z_vars[dst], one))
            eq_oth = b_step.eq(zp_vars[other], z_vars[other])
            transfer_clauses.append(b_step.and_(cond, eq_src, eq_dst, eq_oth))
    b_step.or_(*transfer_clauses)
    step_dag = b_step.build()

    b_inv = ExprBuilder()
    three = b_inv.int_const(3)
    sum_z = b_inv.add(b_inv.add(b_inv.var("z0"), b_inv.var("z1")), b_inv.var("z2"))
    sum_zp = b_inv.add(b_inv.add(b_inv.var("zp0"), b_inv.var("zp1")), b_inv.var("zp2"))
    b_inv.eq(b_inv.mod(sum_z, three), b_inv.mod(sum_zp, three))
    inv_dag = b_inv.build()

    b_goal_int = ExprBuilder()
    s_int = b_goal_int.add(b_goal_int.add(b_goal_int.var("z0"), b_goal_int.var("z1")), b_goal_int.var("z2"))
    b_goal_int.and_(
        b_goal_int.eq(s_int, b_goal_int.int_const(23)),
        b_goal_int.eq(b_goal_int.var("z0"), b_goal_int.var("z1")),
        b_goal_int.eq(b_goal_int.var("z1"), b_goal_int.var("z2")),
    )
    goal_int_dag = b_goal_int.build()

    int_ports = [
        PortDecl(port_id=f"z{i}", sort=IntSort(kind="int", lower_bound=0, upper_bound=None))
        for i in range(3)
    ] + [
        PortDecl(port_id=f"zp{i}", sort=IntSort(kind="int", lower_bound=0, upper_bound=None))
        for i in range(3)
    ]
    org_qflia = OrganizationIR(
        org_id="mod3_23_tokens_qflia",
        ports=int_ports,
        components=[
            CompDecl(comp_id="transfer_step", footprint=["z0", "z1", "z2", "zp0", "zp1", "zp2"]),
            CompDecl(comp_id="inv_mod3", footprint=["z0", "z1", "z2", "zp0", "zp1", "zp2"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="check_goal_split", repl=["transfer_step", "inv_mod3"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="transfer_step", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=step_dag)),
            RelationEntry(comp_id="inv_mod3", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=inv_dag)),
            RelationEntry(comp_id="transfer_step", edit_id="check_goal_split", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LIA", expr=goal_int_dag)),
            RelationEntry(comp_id="inv_mod3", edit_id="check_goal_split", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )

    b_goal_real = ExprBuilder()
    s_real = b_goal_real.add(b_goal_real.add(b_goal_real.var("r0"), b_goal_real.var("r1")), b_goal_real.var("r2"))
    b_goal_real.and_(
        b_goal_real.eq(s_real, b_goal_real.real_const(23, 1)),
        b_goal_real.eq(b_goal_real.var("r0"), b_goal_real.var("r1")),
        b_goal_real.eq(b_goal_real.var("r1"), b_goal_real.var("r2")),
    )
    goal_real_dag = b_goal_real.build()

    org_qflra = OrganizationIR(
        org_id="divisible_23_tokens_qflra",
        ports=[
            PortDecl(port_id=f"r{i}", sort=RealSort(kind="real", nonnegative=True, strictly_positive=False))
            for i in range(3)
        ],
        components=[CompDecl(comp_id="equal_split", footprint=["r0", "r1", "r2"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="equal_split",
                edit_id="1",
                boundary_id="b0",
                spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=goal_real_dag),
            )
        ],
    )

    return org_qflia, org_qflra


__all__ = [
    "build_derivation10_P",
    "build_derivation10_clamp",
    "build_derivation10_mod6",
    "build_xor_masker",
    "build_collider_trap",
    "build_shadow_qfnra",
    "build_shadow_discrete",
    "build_two_balance_qflra",
    "build_mod5_or_mod3_qflia",
]
