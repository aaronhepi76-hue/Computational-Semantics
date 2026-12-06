"""CFS-IR golden witness builders for Milestone M2 verification suites (W1-W5)."""

from __future__ import annotations

from typing import Literal

from fable_harness.ir import (
    AnchorMapEntry,
    BoolSort,
    BoundaryMapEntry,
    CandidateAccountIR,
    CompDecl,
    ComposeEntry,
    DeclaredIndices,
    EditCompDeleteTag,
    EditCompositeTag,
    EditDecl,
    EditIdentityTag,
    EditMapEntry,
    EditPortSetTag,
    EditRelationReplaceTag,
    EditReportingTag,
    EnumSort,
    ExprBuilder,
    ExprDAG,
    ExtRel,
    FiniteSetSort,
    FullRel,
    IntRangeSort,
    OrganizationIR,
    PortDecl,
    PortMapEntry,
    QId,
    QProd,
    QRule,
    QuestionIR,
    RealSort,
    RelationEntry,
    ScopeAndNormalLedger,
    ScopeExclusion,
    ScopeLedgerEntry,
    SMTRel,
    SymFiniteRel,
    TransportIR,
    bitset_val,
    bool_val,
    enum_val,
    eq_const_dag,
    int_val,
    real_val,
)
from tests.fable_harness.witness_builders import build_derivation10_P


def _var_dag(port_id: str) -> ExprDAG:
    b = ExprBuilder()
    b.var(port_id)
    return b.build()


def _d10_indices(contract_id: str = "d10_ext") -> DeclaredIndices:
    return DeclaredIndices(
        grain_l="6cell_track_l",
        boundary_beta="b0",
        continuity_omega="vel_step",
        contract_id=contract_id,
        standard_or_metric=None,
    )


def _s1_cont_dag(
    p0: str,
    v0: str,
    p1: str,
    v1: str,
    p2: str,
    vel1_override: int | None = None,
) -> ExprDAG:
    """Merged (vel_step_i + kin_i) SymFiniteRel DAG on {0..5}."""
    b = ExprBuilder()
    eq1 = b.eq(b.var(p1), b.add(b.var(p0), b.var(v0)))
    eq2 = b.eq(b.var(p2), b.add(b.var(p1), b.var(v1)))
    if vel1_override is None:
        v_cond = b.eq(b.var(v1), b.var(v0))
    else:
        v_cond = b.eq(b.var(v1), b.int_const(vel1_override))
    b.and_(v_cond, eq1, eq2)
    return b.build()


def _s1_sens_dag(p1_var: str, p2_var: str, m_occ_var: str, occ_var: str) -> ExprDAG:
    """Symbolic 6-cell occupancy sensor law on BitVec(6)."""
    b = ExprBuilder()

    def _body(sb: ExprBuilder) -> int:
        c = sb.var("c")
        in_occ = sb.in_set(c, sb.var(occ_var))
        at_p1 = sb.eq(sb.var(p1_var), c)
        at_p2 = sb.eq(sb.var(p2_var), c)
        either = sb.or_(at_p1, at_p2)
        not_masked = sb.not_(sb.in_set(c, sb.var(m_occ_var)))
        return sb.iff(in_occ, sb.and_(either, not_masked))

    b.finite_forall("c", 0, 5, _body)
    return b.build()


def _build_s1_org_and_maps(
    p_org: OrganizationIR,
    org_id: str,
    init_p1: int = 1,
    init_v1: int = 1,
    init_p2: int = 5,
    init_v2: int = 0,
    swap_p1: int = 5,
    swap_v1: int = 0,
    swap_p2: int = 1,
    swap_v2: int = 1,
) -> tuple[OrganizationIR, dict[str, str]]:
    """Build S1 model organization with factored init/mask/sens + merged persistence k1, k2."""
    ports = [
        PortDecl(port_id=f"m{p.port_id}", sort=p.sort)
        for p in p_org.ports
    ]
    components = [
        CompDecl(comp_id="s_init_pos_1", footprint=["mp1_0"]),
        CompDecl(comp_id="s_init_vel_1", footprint=["mv1_0"]),
        CompDecl(comp_id="k1", footprint=["mp1_0", "mp1_1", "mp1_2", "mv1_0", "mv1_1"]),
        CompDecl(comp_id="s_init_pos_2", footprint=["mp2_0"]),
        CompDecl(comp_id="s_init_vel_2", footprint=["mv2_0"]),
        CompDecl(comp_id="k2", footprint=["mp2_0", "mp2_1", "mp2_2", "mv2_0", "mv2_1"]),
        CompDecl(comp_id="s_occ_mask", footprint=["mm_occ"]),
        CompDecl(comp_id="k_sens_0", footprint=["mp1_0", "mp2_0", "mm_occ", "mocc_0"]),
        CompDecl(comp_id="k_sens_1", footprint=["mp1_1", "mp2_1", "mm_occ", "mocc_1"]),
        CompDecl(comp_id="k_sens_2", footprint=["mp1_2", "mp2_2", "mm_occ", "mocc_2"]),
    ]
    p_to_e_comp = {
        "init_pos_1": "s_init_pos_1",
        "init_vel_1": "s_init_vel_1",
        "vel_step_1": "k1",
        "kin_1": "k1",
        "init_pos_2": "s_init_pos_2",
        "init_vel_2": "s_init_vel_2",
        "vel_step_2": "k2",
        "kin_2": "k2",
        "occ_mask": "s_occ_mask",
        "sens_0": "k_sens_0",
        "sens_1": "k_sens_1",
        "sens_2": "k_sens_2",
    }

    edits: list[EditDecl] = []
    for ed in p_org.edits:
        repl_e = list(dict.fromkeys(p_to_e_comp[j] for j in ed.repl))
        if ed.edit_id == p_org.identity_edit:
            tag = EditIdentityTag(kind="identity")
        elif ed.edit_id.startswith("set_vel(") or " o set_vel(" in ed.edit_id:
            # Merged k1/k2 holds kin_i + vel_step_i, so vel_step_i intervention is relation replace.
            if ed.edit_id.startswith("set_vel(1,0,") or ed.edit_id.startswith("set_vel(2,0,"):
                assert isinstance(ed.edit_tag, EditPortSetTag)
                tag = EditPortSetTag(
                    kind="port_set",
                    port_id=f"m{ed.edit_tag.port_id}",
                    assigned_comp_id=p_to_e_comp[ed.edit_tag.assigned_comp_id],
                    target_values=list(ed.edit_tag.target_values),
                )
            else:
                tag = EditRelationReplaceTag(kind="rel_replace")
        elif isinstance(ed.edit_tag, EditPortSetTag):
            tag = EditPortSetTag(
                kind="port_set",
                port_id=f"m{ed.edit_tag.port_id}",
                assigned_comp_id=p_to_e_comp[ed.edit_tag.assigned_comp_id],
                target_values=list(ed.edit_tag.target_values),
            )
        elif isinstance(ed.edit_tag, EditReportingTag):
            tag = EditReportingTag(
                kind="reporting_edit",
                reported_port_id=f"m{ed.edit_tag.reported_port_id}",
                source_port_id=f"m{ed.edit_tag.source_port_id}",
                reporting_comp_id=p_to_e_comp[ed.edit_tag.reporting_comp_id],
            )
        elif isinstance(ed.edit_tag, EditCompositeTag):
            sub_tags = []
            for st in ed.edit_tag.sub_tags:
                if isinstance(st, EditPortSetTag):
                    sub_tags.append(
                        EditPortSetTag(
                            kind="port_set",
                            port_id=f"m{st.port_id}",
                            assigned_comp_id=p_to_e_comp[st.assigned_comp_id],
                            target_values=list(st.target_values),
                        )
                    )
                else:
                    sub_tags.append(st)
            tag = EditCompositeTag(kind="composite", sub_tags=sub_tags)
        else:
            tag = EditRelationReplaceTag(kind="rel_replace")
        edits.append(EditDecl(edit_id=ed.edit_id, repl=repl_e, edit_tag=tag))

    relations: list[RelationEntry] = [
        RelationEntry(comp_id="s_init_pos_1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mp1_0", init_p1))),
        RelationEntry(comp_id="s_init_vel_1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mv1_0", init_v1))),
        RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_cont_dag("mp1_0", "mv1_0", "mp1_1", "mv1_1", "mp1_2"))),
        RelationEntry(comp_id="s_init_pos_2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mp2_0", init_p2))),
        RelationEntry(comp_id="s_init_vel_2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mv2_0", init_v2))),
        RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_cont_dag("mp2_0", "mv2_0", "mp2_1", "mv2_1", "mp2_2"))),
        RelationEntry(comp_id="s_occ_mask", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mm_occ", bitset_val()))),
        RelationEntry(comp_id="k_sens_0", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_sens_dag("mp1_0", "mp2_0", "mm_occ", "mocc_0"))),
        RelationEntry(comp_id="k_sens_1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_sens_dag("mp1_1", "mp2_1", "mm_occ", "mocc_1"))),
        RelationEntry(comp_id="k_sens_2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_sens_dag("mp1_2", "mp2_2", "mm_occ", "mocc_2"))),
        # Occlusions
        RelationEntry(comp_id="s_occ_mask", edit_id="occlude(2)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mm_occ", bitset_val(2)))),
        RelationEntry(comp_id="s_occ_mask", edit_id="occlude(3)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mm_occ", bitset_val(3)))),
        # Swap
        RelationEntry(comp_id="s_init_pos_1", edit_id="swap", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mp1_0", swap_p1))),
        RelationEntry(comp_id="s_init_vel_1", edit_id="swap", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mv1_0", swap_v1))),
        RelationEntry(comp_id="s_init_pos_2", edit_id="swap", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mp2_0", swap_p2))),
        RelationEntry(comp_id="s_init_vel_2", edit_id="swap", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mv2_0", swap_v2))),
    ]

    for x in range(6):
        relations.append(RelationEntry(comp_id="s_init_pos_1", edit_id=f"displace(1,{x})", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mp1_0", x))))
        relations.append(RelationEntry(comp_id="s_init_pos_2", edit_id=f"displace(2,{x})", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mp2_0", x))))

    for v in (-1, 0, 1):
        relations.append(RelationEntry(comp_id="s_init_vel_1", edit_id=f"set_vel(1,0,{v})", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mv1_0", v))))
        relations.append(RelationEntry(comp_id="s_init_vel_2", edit_id=f"set_vel(2,0,{v})", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mv2_0", v))))
        relations.append(RelationEntry(comp_id="k1", edit_id=f"set_vel(1,1,{v})", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_cont_dag("mp1_0", "mv1_0", "mp1_1", "mv1_1", "mp1_2", vel1_override=v))))
        relations.append(RelationEntry(comp_id="k2", edit_id=f"set_vel(2,1,{v})", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_cont_dag("mp2_0", "mv2_0", "mp2_1", "mv2_1", "mp2_2", vel1_override=v))))

    # Composite relations
    relations.extend([
        RelationEntry(comp_id="s_occ_mask", edit_id="occlude(2) o set_vel(1,1,0)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mm_occ", bitset_val(2)))),
        RelationEntry(comp_id="k1", edit_id="occlude(2) o set_vel(1,1,0)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_cont_dag("mp1_0", "mv1_0", "mp1_1", "mv1_1", "mp1_2", vel1_override=0))),
        RelationEntry(comp_id="s_occ_mask", edit_id="occlude(2) o set_vel(2,1,0)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mm_occ", bitset_val(2)))),
        RelationEntry(comp_id="k2", edit_id="occlude(2) o set_vel(2,1,0)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=_s1_cont_dag("mp2_0", "mv2_0", "mp2_1", "mv2_1", "mp2_2", vel1_override=0))),
        RelationEntry(comp_id="s_init_pos_1", edit_id="displace(1,0) o set_vel(1,0,-1)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mp1_0", 0))),
        RelationEntry(comp_id="s_init_vel_1", edit_id="displace(1,0) o set_vel(1,0,-1)", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("mv1_0", -1))),
    ])

    # Reporting edit copied cleanly so all edits in P exist in S1.
    b_blind = ExprBuilder()

    def _blind_body(sb: ExprBuilder) -> int:
        c = sb.var("c")
        in_occ = sb.in_set(c, sb.var("mocc_2"))
        at_p1 = sb.eq(sb.var("mp1_2"), c)
        at_p2 = sb.eq(sb.var("mp2_2"), c)
        either = sb.or_(at_p1, at_p2)
        not_masked = sb.not_(sb.in_set(c, sb.var("mm_occ")))
        not_cell3 = sb.neq(c, sb.int_const(3))
        return sb.iff(in_occ, sb.and_(either, not_masked, not_cell3))

    b_blind.finite_forall("c", 0, 5, _blind_body)
    relations.append(
        RelationEntry(
            comp_id="k_sens_2",
            edit_id="sensor_blind_2",
            boundary_id="b0",
            spec=SymFiniteRel(kind="sym_finite_rel", expr=b_blind.build()),
        )
    )

    s1_org = OrganizationIR(
        org_id=org_id,
        ports=ports,
        components=components,
        boundaries=["b0"],
        identity_edit="1",
        edits=edits,
        compose_table=list(p_org.compose_table),
        relations=relations,
    )
    return s1_org, p_to_e_comp


def build_derivation10_S1_variant(
    variant: Literal["2comp_bg", "3comp"] = "2comp_bg",
) -> tuple[
    OrganizationIR,
    OrganizationIR,
    CandidateAccountIR,
    QuestionIR,
    list[tuple[str, str]],
    QuestionIR,
]:
    """Build W1-04a (S1_2comp_bg) or W1-04b (S1_3comp) + C_ext and C_sens questions."""
    p_org, c_ext_pairs, ext_excl = build_derivation10_P(include_set_occ=False)
    s1_org, _ = _build_s1_org_and_maps(p_org, f"S1_{variant}")

    if variant == "2comp_bg":
        gamma = ["k1", "k2"]
        lam = [
            AnchorMapEntry(model_comp="k1", target_comps=["vel_step_1", "kin_1"]),
            AnchorMapEntry(model_comp="k2", target_comps=["vel_step_2", "kin_2"]),
        ]
    else:
        gamma = ["k1", "k2", "k_sens_2"]
        lam = [
            AnchorMapEntry(model_comp="k1", target_comps=["vel_step_1", "kin_1"]),
            AnchorMapEntry(model_comp="k2", target_comps=["vel_step_2", "kin_2"]),
            AnchorMapEntry(model_comp="k_sens_2", target_comps=["sens_2"]),
        ]
    asm_bg = [c.comp_id for c in s1_org.components if c.comp_id not in gamma]

    pi = [
        PortMapEntry(
            target_port=f"m{p.port_id}",
            source_ports=[p.port_id],
            value_map=None,
            expr_map=_var_dag(p.port_id),
        )
        for p in p_org.ports
    ]
    tau = [EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in p_org.edits]
    sigma = [BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")]
    transport = TransportIR(
        transport_id=f"t1_{variant}",
        src_org_id=p_org.org_id,
        dst_org_id=s1_org.org_id,
        tau=tau,
        sigma=sigma,
        lam=lam,
        pi=pi,
    )

    cand = CandidateAccountIR(
        candidate_id=f"cand_{variant}",
        question_handle="q_ext",
        model_org=s1_org,
        transport=transport,
        active_gamma=gamma,
        subnetwork_background=[],
        assembly_background=asm_bg,
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    q_ext = QuestionIR(
        question_id="q_ext",
        org_handle="d10_P",
        baseline_boundary="b0",
        contract_pairs=c_ext_pairs,
        scope_exclusions=ext_excl,
        query=QProd(kind="production", target_ports=["occ_0", "occ_1", "occ_2"], partition_map=None),
        obligations_O=["re_emergence_after_occlusion"],
        contract_provenance="constructed",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )

    c_sens_pairs = [("1", "b0"), ("occlude(2)", "b0"), ("swap", "b0")]
    in_sens = {a for a, _ in c_sens_pairs}
    sens_excl = [
        ScopeExclusion(
            edit_id=e.edit_id,
            reason_kind="normal_condition",
            rationale="excluded from sensory-only contract C_sens",
        )
        for e in p_org.edits
        if e.edit_id not in in_sens
    ]
    q_sens_last = QuestionIR(
        question_id="q_sens_last",
        org_handle="d10_P",
        baseline_boundary="b0",
        contract_pairs=c_sens_pairs,
        scope_exclusions=sens_excl,
        query=QProd(kind="production", target_ports=["occ_2"], partition_map=None),
        obligations_O=["predict_occ_2_sensory"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    return p_org, s1_org, cand, q_ext, c_sens_pairs, q_sens_last


def build_derivation10_swap_and_recoded() -> tuple[
    OrganizationIR,
    OrganizationIR,
    CandidateAccountIR,
    CandidateAccountIR,
    QuestionIR,
    QuestionIR,
]:
    """Build W1-06a..d: t_swap (unswapped tau) and t1_recoded (Derivation 8 equivariant)."""
    p_org, s1_3c, cand_3c, q_ext, _, q_sens_last = build_derivation10_S1_variant("3comp")
    s1_swap, _ = _build_s1_org_and_maps(
        p_org,
        "S1_swap",
        init_p1=5,
        init_v1=0,
        init_p2=1,
        init_v2=1,
        swap_p1=1,
        swap_v1=1,
        swap_p2=5,
        swap_v2=0,
    )

    swap_port = {
        "mp1_0": "p2_0", "mp1_1": "p2_1", "mp1_2": "p2_2", "mv1_0": "v2_0", "mv1_1": "v2_1",
        "mp2_0": "p1_0", "mp2_1": "p1_1", "mp2_2": "p1_2", "mv2_0": "v1_0", "mv2_1": "v1_1",
        "mm_occ": "m_occ", "mocc_0": "occ_0", "mocc_1": "occ_1", "mocc_2": "occ_2",
    }
    pi_swapped = [
        PortMapEntry(target_port=w, source_ports=[src], value_map=None, expr_map=_var_dag(src))
        for w, src in swap_port.items()
    ]
    lam_swapped = [
        AnchorMapEntry(model_comp="k1", target_comps=["vel_step_2", "kin_2"]),
        AnchorMapEntry(model_comp="k2", target_comps=["vel_step_1", "kin_1"]),
        AnchorMapEntry(model_comp="k_sens_2", target_comps=["sens_2"]),
    ]

    t_swap = TransportIR(
        transport_id="t_swap",
        src_org_id=p_org.org_id,
        dst_org_id=s1_swap.org_id,
        tau=[EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in p_org.edits],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=lam_swapped,
        pi=pi_swapped,
    )
    cand_swap = CandidateAccountIR(
        candidate_id="cand_swap",
        question_handle="q_ext",
        model_org=s1_swap,
        transport=t_swap,
        active_gamma=list(cand_3c.active_gamma),
        subnetwork_background=[],
        assembly_background=list(cand_3c.assembly_background),
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    tau_rec: list[EditMapEntry] = []
    for e in p_org.edits:
        aid = e.edit_id
        if aid == "displace(1,0) o set_vel(1,0,-1)":
            # Outside C_ext; map cleanly to itself.
            dst = aid
        elif "(1," in aid:
            dst = aid.replace("(1,", "(2,")
        elif "(2," in aid:
            dst = aid.replace("(2,", "(1,")
        else:
            dst = aid
        tau_rec.append(EditMapEntry(src_edit=aid, dst_edit=dst))

    t_recoded = TransportIR(
        transport_id="t1_recoded",
        src_org_id=p_org.org_id,
        dst_org_id=s1_swap.org_id,
        tau=tau_rec,
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=lam_swapped,
        pi=pi_swapped,
    )
    cand_recoded = CandidateAccountIR(
        candidate_id="cand_recoded",
        question_handle="q_ext",
        model_org=s1_swap,
        transport=t_recoded,
        active_gamma=list(cand_3c.active_gamma),
        subnetwork_background=[],
        assembly_background=list(cand_3c.assembly_background),
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return p_org, s1_swap, cand_swap, cand_recoded, q_ext, q_sens_last


def build_derivation10_K1_criticism() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """Build W1-03c separate (K1) criticism (D_delta, E_kappa)."""
    bin_sort = IntRangeSort(kind="int_range", lo=0, hi=1)
    crit_rows = [
        [int_val(ld), int_val(pr), int_val(1 if (ld == 1 and pr == 0) else 0)]
        for ld in (0, 1)
        for pr in (0, 1)
    ]
    crit_drop_rows = [
        [int_val(ld), int_val(pr), int_val(0)]
        for ld in (0, 1)
        for pr in (0, 1)
    ]

    d_delta = OrganizationIR(
        org_id="D_delta_K1",
        ports=[
            PortDecl(port_id="latent_diff", sort=bin_sort),
            PortDecl(port_id="pop_reads_latent", sort=bin_sort),
            PortDecl(port_id="defect_holds", sort=bin_sort),
        ],
        components=[
            CompDecl(comp_id="j_diff", footprint=["latent_diff"]),
            CompDecl(comp_id="j_pop", footprint=["pop_reads_latent"]),
            CompDecl(comp_id="j_crit", footprint=["latent_diff", "pop_reads_latent", "defect_holds"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="remove_hidden_diff", repl=["j_diff"], edit_tag=EditPortSetTag(kind="port_set", port_id="latent_diff", assigned_comp_id="j_diff", target_values=[int_val(0)])),
            EditDecl(edit_id="enrich_population", repl=["j_pop"], edit_tag=EditPortSetTag(kind="port_set", port_id="pop_reads_latent", assigned_comp_id="j_pop", target_values=[int_val(1)])),
            EditDecl(edit_id="drop_crit_law", repl=["j_crit"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="j_diff", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="j_pop", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="j_crit", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=crit_rows)),
            RelationEntry(comp_id="j_diff", edit_id="remove_hidden_diff", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="j_pop", edit_id="enrich_population", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="j_crit", edit_id="drop_crit_law", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=crit_drop_rows)),
        ],
    )

    e_kappa = OrganizationIR(
        org_id="E_kappa",
        ports=[
            PortDecl(port_id="m_diff", sort=bin_sort),
            PortDecl(port_id="m_pop", sort=bin_sort),
            PortDecl(port_id="m_defect", sort=bin_sort),
        ],
        components=[
            CompDecl(comp_id="k_diff", footprint=["m_diff"]),
            CompDecl(comp_id="k_pop", footprint=["m_pop"]),
            CompDecl(comp_id="k_crit", footprint=["m_diff", "m_pop", "m_defect"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="remove_hidden_diff", repl=["k_diff"], edit_tag=EditPortSetTag(kind="port_set", port_id="m_diff", assigned_comp_id="k_diff", target_values=[int_val(0)])),
            EditDecl(edit_id="enrich_population", repl=["k_pop"], edit_tag=EditPortSetTag(kind="port_set", port_id="m_pop", assigned_comp_id="k_pop", target_values=[int_val(1)])),
            EditDecl(edit_id="drop_crit_law", repl=["k_crit"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_diff", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_pop", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_crit", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=crit_rows)),
            RelationEntry(comp_id="k_diff", edit_id="remove_hidden_diff", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_pop", edit_id="enrich_population", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_crit", edit_id="drop_crit_law", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=crit_drop_rows)),
        ],
    )

    pairs = [(e.edit_id, "b0") for e in d_delta.edits]
    q_delta = QuestionIR(
        question_id="q_k1_crit",
        org_handle="D_delta_K1",
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["defect_holds"], partition_map=None),
        obligations_O=["diagnose_structural_defect_of_S0_on_T_occ"],
        contract_provenance="constructed",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_kappa = TransportIR(
        transport_id="t_kappa",
        src_org_id=d_delta.org_id,
        dst_org_id=e_kappa.org_id,
        tau=[EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in d_delta.edits],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_diff", target_comps=["j_diff"]),
            AnchorMapEntry(model_comp="k_pop", target_comps=["j_pop"]),
            AnchorMapEntry(model_comp="k_crit", target_comps=["j_crit"]),
        ],
        pi=[
            PortMapEntry(target_port="m_diff", source_ports=["latent_diff"], value_map=None, expr_map=_var_dag("latent_diff")),
            PortMapEntry(target_port="m_pop", source_ports=["pop_reads_latent"], value_map=None, expr_map=_var_dag("pop_reads_latent")),
            PortMapEntry(target_port="m_defect", source_ports=["defect_holds"], value_map=None, expr_map=_var_dag("defect_holds")),
        ],
    )
    cand_kappa = CandidateAccountIR(
        candidate_id="cand_kappa",
        question_handle="q_k1_crit",
        model_org=e_kappa,
        transport=t_kappa,
        active_gamma=["k_diff", "k_pop", "k_crit"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d_delta, e_kappa, q_delta, cand_kappa


# ---------------------------------------------------------------------------
# Suite W2 Builders
# ---------------------------------------------------------------------------


def build_part_v_3comp_and_deriv11() -> tuple[
    OrganizationIR,
    OrganizationIR,
    TransportIR,
    OrganizationIR,
    TransportIR,
    TransportIR,
    TransportIR,
    list[tuple[str, str]],
    list[tuple[str, str]],
]:
    """Build W2-01, W2-02, and W2-04 Part V 3-component grouping + Derivation 11 orgs."""
    d_3 = OrganizationIR(
        org_id="D_3comp",
        ports=[PortDecl(port_id="u", sort=IntRangeSort(kind="int_range", lo=0, hi=2))],
        components=[
            CompDecl(comp_id="j1", footprint=["u"]),
            CompDecl(comp_id="j2", footprint=["u"]),
            CompDecl(comp_id="j3", footprint=["u"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="del3", repl=["j3"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["j3"])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)], [int_val(1)]])),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)], [int_val(2)]])),
            RelationEntry(comp_id="j3", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
        ],
    )
    e_coarse = OrganizationIR(
        org_id="E_coarse",
        ports=[PortDecl(port_id="w", sort=EnumSort(kind="enum", symbols=["a", "b"]))],
        components=[
            CompDecl(comp_id="k1", footprint=["w"]),
            CompDecl(comp_id="k2", footprint=["w"]),
            CompDecl(comp_id="k3", footprint=["w"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="del3", repl=["k3"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["k3"])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("a")], [enum_val("b")]])),
            RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("a")], [enum_val("b")]])),
            RelationEntry(comp_id="k3", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("b")]])),
        ],
    )
    t_coarse = TransportIR(
        transport_id="t_coarse",
        src_org_id=d_3.org_id,
        dst_org_id=e_coarse.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="del3", dst_edit="del3")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k1", target_comps=["j1"]),
            AnchorMapEntry(model_comp="k2", target_comps=["j2"]),
            AnchorMapEntry(model_comp="k3", target_comps=["j3"]),
        ],
        pi=[
            PortMapEntry(
                target_port="w",
                source_ports=["u"],
                value_map=[
                    ([int_val(0)], enum_val("a")),
                    ([int_val(1)], enum_val("b")),
                    ([int_val(2)], enum_val("a")),
                ],
                expr_map=None,
            )
        ],
    )
    t_fine = TransportIR(
        transport_id="t_fine",
        src_org_id=d_3.org_id,
        dst_org_id=d_3.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="del3", dst_edit="del3")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="j1", target_comps=["j1"]),
            AnchorMapEntry(model_comp="j2", target_comps=["j2"]),
            AnchorMapEntry(model_comp="j3", target_comps=["j3"]),
        ],
        pi=[PortMapEntry(target_port="u", source_ports=["u"], value_map=None, expr_map=_var_dag("u"))],
    )

    f_merged = OrganizationIR(
        org_id="F_merged",
        ports=[PortDecl(port_id="z", sort=EnumSort(kind="enum", symbols=["p", "q"]))],
        components=[
            CompDecl(comp_id="m12", footprint=["z"]),
            CompDecl(comp_id="m3", footprint=["z"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="del3", repl=["m3"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["m3"])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="m12", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("p")], [enum_val("q")]])),
            RelationEntry(comp_id="m3", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("q")]])),
        ],
    )
    t_prime = TransportIR(
        transport_id="t_prime",
        src_org_id=e_coarse.org_id,
        dst_org_id=f_merged.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="del3", dst_edit="del3")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="m12", target_comps=["k1", "k2"]),
            AnchorMapEntry(model_comp="m3", target_comps=["k3"]),
        ],
        pi=[
            PortMapEntry(
                target_port="z",
                source_ports=["w"],
                value_map=[
                    ([enum_val("a")], enum_val("p")),
                    ([enum_val("b")], enum_val("q")),
                ],
                expr_map=None,
            )
        ],
    )
    t_comp = TransportIR(
        transport_id="t_comp",
        src_org_id=d_3.org_id,
        dst_org_id=f_merged.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="del3", dst_edit="del3")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="m12", target_comps=["j1", "j2"]),
            AnchorMapEntry(model_comp="m3", target_comps=["j3"]),
        ],
        pi=[
            PortMapEntry(
                target_port="z",
                source_ports=["u"],
                value_map=[
                    ([int_val(0)], enum_val("p")),
                    ([int_val(1)], enum_val("q")),
                    ([int_val(2)], enum_val("p")),
                ],
                expr_map=None,
            )
        ],
    )
    c_base = [("1", "b0")]
    c_del = [("1", "b0"), ("del3", "b0")]
    return d_3, e_coarse, t_coarse, f_merged, t_prime, t_comp, t_fine, c_base, c_del


def build_b3_partition_queries() -> dict[str, QProd]:
    """All Bell number B_3 = 5 partitions of {0, 1, 2} for W2-04 QRange_C(t)."""
    return {
        "discrete_{{0},{1},{2}}": QProd(
            kind="production",
            target_ports=["u"],
            partition_map=[([int_val(0)], "0"), ([int_val(1)], "1"), ([int_val(2)], "2")],
        ),
        "sep0_{{0},{1,2}}": QProd(
            kind="production",
            target_ports=["u"],
            partition_map=[([int_val(0)], "0"), ([int_val(1)], "12"), ([int_val(2)], "12")],
        ),
        "sep1_{{0,2},{1}}": QProd(
            kind="production",
            target_ports=["u"],
            partition_map=[([int_val(0)], "02"), ([int_val(1)], "1"), ([int_val(2)], "02")],
        ),
        "sep2_{{0,1},{2}}": QProd(
            kind="production",
            target_ports=["u"],
            partition_map=[([int_val(0)], "01"), ([int_val(1)], "01"), ([int_val(2)], "2")],
        ),
        "trivial_{{0,1,2}}": QProd(
            kind="production",
            target_ports=["u"],
            partition_map=[([int_val(0)], "all"), ([int_val(1)], "all"), ([int_val(2)], "all")],
        ),
    }


def build_deriv11_faithful_fails_account() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W2-03: Faithful (F1)&(F2) composition D2->E2->F2 failing (A), NC, and Account."""
    r02 = IntRangeSort(kind="int_range", lo=0, hi=2)
    par_sort = EnumSort(kind="enum", symbols=["even", "odd"])

    d2 = OrganizationIR(
        org_id="D2_fine",
        ports=[PortDecl(port_id="x", sort=r02), PortDecl(port_id="y", sort=r02)],
        components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="claw", footprint=["x", "y"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x2", repl=["cx"], edit_tag=EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="cx", target_values=[int_val(2)])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cx", edit_id="set_x2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="claw", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(i), int_val(i)] for i in range(3)])),
        ],
    )
    f2 = OrganizationIR(
        org_id="F2_coarse",
        ports=[PortDecl(port_id="xf", sort=par_sort), PortDecl(port_id="yf", sort=par_sort)],
        components=[CompDecl(comp_id="mx", footprint=["xf"]), CompDecl(comp_id="mlaw", footprint=["xf", "yf"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x2", repl=["mx"], edit_tag=EditPortSetTag(kind="port_set", port_id="xf", assigned_comp_id="mx", target_values=[enum_val("even")])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="mx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("even")]])),
            RelationEntry(comp_id="mx", edit_id="set_x2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("even")]])),
            RelationEntry(comp_id="mlaw", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[enum_val("even"), enum_val("even")], [enum_val("odd"), enum_val("odd")]])),
        ],
    )
    vmap = [
        ([int_val(0)], enum_val("even")),
        ([int_val(1)], enum_val("odd")),
        ([int_val(2)], enum_val("even")),
    ]
    t_d2f2 = TransportIR(
        transport_id="t_d2f2",
        src_org_id=d2.org_id,
        dst_org_id=f2.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="set_x2", dst_edit="set_x2")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="mx", target_comps=["cx"]), AnchorMapEntry(model_comp="mlaw", target_comps=["claw"])],
        pi=[
            PortMapEntry(target_port="xf", source_ports=["x"], value_map=vmap, expr_map=None),
            PortMapEntry(target_port="yf", source_ports=["y"], value_map=vmap, expr_map=None),
        ],
    )
    q_fine = QuestionIR(
        question_id="q_d2_y",
        org_handle=d2.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_x2", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=["predict_fine_y"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_d2f2 = CandidateAccountIR(
        candidate_id="cand_d2f2",
        question_handle="q_d2_y",
        model_org=f2,
        transport=t_d2f2,
        active_gamma=["mx", "mlaw"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d2, f2, q_fine, cand_d2f2


# ---------------------------------------------------------------------------
# Suite W3 Builders (All Part V Classic Non-Accounts + NC++ / NV Probes)
# ---------------------------------------------------------------------------


def build_w3_binary_causal_D() -> tuple[OrganizationIR, QuestionIR]:
    """Target D_binary_causal (x -> y) for W3-01a, W3-01b, W3-03a/a'/c, W3-04a."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    d = OrganizationIR(
        org_id="D_binary_causal",
        ports=[PortDecl(port_id="x", sort=bs), PortDecl(port_id="y", sort=bs)],
        components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="claw", footprint=["x", "y"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=["cx"], edit_tag=EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="cx", target_values=[int_val(1)])),
            EditDecl(edit_id="break_law", repl=["claw"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cx", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="claw", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="claw", edit_id="break_law", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(0)]])),
        ],
    )
    q = QuestionIR(
        question_id="q_bin_y",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_x1", "b0"), ("break_law", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=["predict_y_under_x_interventions"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    return d, q


def build_w3_01a_obs_table() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W3-01a: E_obs_table ignoring set_x1."""
    d, q = build_w3_binary_causal_D()
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    e_obs = OrganizationIR(
        org_id="E_obs_table",
        ports=[PortDecl(port_id="xe", sort=bs), PortDecl(port_id="ye", sort=bs)],
        components=[CompDecl(comp_id="k_obs", footprint=["xe", "ye"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=[], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="break_law", repl=["k_obs"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_obs", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)]])),
            RelationEntry(comp_id="k_obs", edit_id="break_law", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)]])),
        ],
    )
    t_obs = TransportIR(
        transport_id="t_obs",
        src_org_id=d.org_id,
        dst_org_id=e_obs.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_x1", "break_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k_obs", target_comps=["cx", "claw"])],
        pi=[
            PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
            PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
        ],
    )
    cand = CandidateAccountIR(
        candidate_id="cand_obs",
        question_handle=q.question_id,
        model_org=e_obs,
        transport=t_obs,
        active_gamma=["k_obs"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d, e_obs, q, cand


def build_w3_01b_resp_table() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W3-01b: Intervention-complete response table E_resp_table."""
    d, q = build_w3_binary_causal_D()
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    e_resp = OrganizationIR(
        org_id="E_resp_table",
        ports=[PortDecl(port_id="xe", sort=bs), PortDecl(port_id="ye", sort=bs)],
        components=[CompDecl(comp_id="kx", footprint=["xe"]), CompDecl(comp_id="k_resp", footprint=["xe", "ye"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=["kx"], edit_tag=EditPortSetTag(kind="port_set", port_id="xe", assigned_comp_id="kx", target_values=[int_val(1)])),
            EditDecl(edit_id="break_law", repl=["k_resp"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="kx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="kx", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_resp", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="k_resp", edit_id="break_law", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(0)]])),
        ],
    )
    t_resp = TransportIR(
        transport_id="t_resp",
        src_org_id=d.org_id,
        dst_org_id=e_resp.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_x1", "break_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="kx", target_comps=["cx"]), AnchorMapEntry(model_comp="k_resp", target_comps=["claw"])],
        pi=[
            PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
            PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
        ],
    )
    cand = CandidateAccountIR(
        candidate_id="cand_resp",
        question_handle=q.question_id,
        model_org=e_resp,
        transport=t_resp,
        active_gamma=["kx", "k_resp"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d, e_resp, q, cand


def build_w3_02a_rev_on_prod() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W3-02a: Reversed h = s / c presented on production contract C_prod."""
    sh = IntRangeSort(kind="int_range", lo=1, hi=3)
    sc = IntRangeSort(kind="int_range", lo=1, hi=2)
    ss = IntRangeSort(kind="int_range", lo=1, hi=6)
    base_triples = [[int_val(hv), int_val(cv), int_val(hv * cv)] for hv in (1, 2, 3) for cv in (1, 2)]
    s6_triples = [[int_val(hv), int_val(cv), int_val(6)] for hv in (1, 2, 3) for cv in (1, 2)]

    d_p = OrganizationIR(
        org_id="D_shad_prod",
        ports=[PortDecl(port_id="h", sort=sh), PortDecl(port_id="c", sort=sc), PortDecl(port_id="s", sort=ss)],
        components=[CompDecl(comp_id="ch", footprint=["h"]), CompDecl(comp_id="cc", footprint=["c"]), CompDecl(comp_id="cshad", footprint=["h", "c", "s"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_h_3", repl=["ch"], edit_tag=EditPortSetTag(kind="port_set", port_id="h", assigned_comp_id="ch", target_values=[int_val(3)])),
            EditDecl(edit_id="set_c_2", repl=["cc"], edit_tag=EditPortSetTag(kind="port_set", port_id="c", assigned_comp_id="cc", target_values=[int_val(2)])),
            EditDecl(edit_id="set_s_6", repl=["cshad"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cshad", target_values=[int_val(6)])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="ch", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="cc", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="cshad", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=base_triples)),
            RelationEntry(comp_id="ch", edit_id="set_h_3", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(3)]])),
            RelationEntry(comp_id="cc", edit_id="set_c_2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="cshad", edit_id="set_s_6", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=s6_triples)),
        ],
    )
    e_rev = OrganizationIR(
        org_id="E_rev_on_prod",
        ports=[PortDecl(port_id="he", sort=sh), PortDecl(port_id="ce", sort=sc), PortDecl(port_id="se", sort=ss)],
        components=[CompDecl(comp_id="ks", footprint=["se"]), CompDecl(comp_id="kc", footprint=["ce"]), CompDecl(comp_id="krev", footprint=["he", "ce", "se"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_h_3", repl=[], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="set_c_2", repl=["kc"], edit_tag=EditPortSetTag(kind="port_set", port_id="ce", assigned_comp_id="kc", target_values=[int_val(2)])),
            EditDecl(edit_id="set_s_6", repl=["ks"], edit_tag=EditPortSetTag(kind="port_set", port_id="se", assigned_comp_id="ks", target_values=[int_val(6)])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="ks", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="kc", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="krev", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=base_triples)),
            RelationEntry(comp_id="kc", edit_id="set_c_2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="ks", edit_id="set_s_6", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(6)]])),
        ],
    )
    pairs = [(e.edit_id, "b0") for e in d_p.edits]
    q_prod = QuestionIR(
        question_id="q_shad_prod",
        org_handle=d_p.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["s"], partition_map=None),
        obligations_O=["predict_shadow_s"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_rev = TransportIR(
        transport_id="t_rev_p",
        src_org_id=d_p.org_id,
        dst_org_id=e_rev.org_id,
        tau=[EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in d_p.edits],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="kc", target_comps=["cc"]), AnchorMapEntry(model_comp="krev", target_comps=["cshad"])],
        pi=[
            PortMapEntry(target_port="he", source_ports=["h"], value_map=None, expr_map=_var_dag("h")),
            PortMapEntry(target_port="ce", source_ports=["c"], value_map=None, expr_map=_var_dag("c")),
            PortMapEntry(target_port="se", source_ports=["s"], value_map=None, expr_map=_var_dag("s")),
        ],
    )
    cand = CandidateAccountIR(
        candidate_id="cand_rev_prod",
        question_handle="q_shad_prod",
        model_org=e_rev,
        transport=t_rev,
        active_gamma=["kc", "krev"],
        subnetwork_background=[],
        assembly_background=["ks"],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d_p, e_rev, q_prod, cand


def build_w3_02b_rev_on_id() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W3-02b: Reversed h = s / c on identification contract C_id."""
    sh = IntRangeSort(kind="int_range", lo=1, hi=3)
    sc = IntRangeSort(kind="int_range", lo=1, hi=2)
    ss = IntRangeSort(kind="int_range", lo=1, hi=6)
    base_triples = [[int_val(hv), int_val(cv), int_val(hv * cv)] for hv in (1, 2, 3) for cv in (1, 2)]
    alt_triples = [[int_val(1), int_val(cv), int_val(sv)] for cv in (1, 2) for sv in range(1, 7)]

    d_id = OrganizationIR(
        org_id="D_shad_id",
        ports=[PortDecl(port_id="h", sort=sh), PortDecl(port_id="c", sort=sc), PortDecl(port_id="s", sort=ss)],
        components=[CompDecl(comp_id="cs", footprint=["s"]), CompDecl(comp_id="cc", footprint=["c"]), CompDecl(comp_id="cshad", footprint=["h", "c", "s"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="obs_s_3", repl=["cs"], edit_tag=EditPortSetTag(kind="port_set", port_id="s", assigned_comp_id="cs", target_values=[int_val(3)])),
            EditDecl(edit_id="obs_c_2", repl=["cc"], edit_tag=EditPortSetTag(kind="port_set", port_id="c", assigned_comp_id="cc", target_values=[int_val(2)])),
            EditDecl(edit_id="alt_rule", repl=["cshad"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cs", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="cc", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="cshad", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=base_triples)),
            RelationEntry(comp_id="cs", edit_id="obs_s_3", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(3)]])),
            RelationEntry(comp_id="cc", edit_id="obs_c_2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="cshad", edit_id="alt_rule", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=alt_triples)),
        ],
    )
    e_rev = OrganizationIR(
        org_id="E_rev_on_id",
        ports=[PortDecl(port_id="he", sort=sh), PortDecl(port_id="ce", sort=sc), PortDecl(port_id="se", sort=ss)],
        components=[CompDecl(comp_id="ks", footprint=["se"]), CompDecl(comp_id="kc", footprint=["ce"]), CompDecl(comp_id="krev", footprint=["he", "ce", "se"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="obs_s_3", repl=["ks"], edit_tag=EditPortSetTag(kind="port_set", port_id="se", assigned_comp_id="ks", target_values=[int_val(3)])),
            EditDecl(edit_id="obs_c_2", repl=["kc"], edit_tag=EditPortSetTag(kind="port_set", port_id="ce", assigned_comp_id="kc", target_values=[int_val(2)])),
            EditDecl(edit_id="alt_rule", repl=["krev"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="ks", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="kc", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="krev", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=base_triples)),
            RelationEntry(comp_id="ks", edit_id="obs_s_3", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(3)]])),
            RelationEntry(comp_id="kc", edit_id="obs_c_2", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(2)]])),
            RelationEntry(comp_id="krev", edit_id="alt_rule", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=alt_triples)),
        ],
    )
    pairs = [(e.edit_id, "b0") for e in d_id.edits]
    q_id = QuestionIR(
        question_id="q_shad_id",
        org_handle=d_id.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QId(kind="identification", obs_ports=["h"], feature_expr=_var_dag("h"), obs_value=None, mode="fibre"),
        obligations_O=["identify_height_h"],
        contract_provenance="declared",
        inferred_respect="identification",
        cfs_semantics_mode="strengthened_v1",
    )
    t_rev = TransportIR(
        transport_id="t_rev_id",
        src_org_id=d_id.org_id,
        dst_org_id=e_rev.org_id,
        tau=[EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in d_id.edits],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="ks", target_comps=["cs"]),
            AnchorMapEntry(model_comp="kc", target_comps=["cc"]),
            AnchorMapEntry(model_comp="krev", target_comps=["cshad"]),
        ],
        pi=[
            PortMapEntry(target_port="he", source_ports=["h"], value_map=None, expr_map=_var_dag("h")),
            PortMapEntry(target_port="ce", source_ports=["c"], value_map=None, expr_map=_var_dag("c")),
            PortMapEntry(target_port="se", source_ports=["s"], value_map=None, expr_map=_var_dag("s")),
        ],
    )
    cand = CandidateAccountIR(
        candidate_id="cand_rev_id",
        question_handle="q_shad_id",
        model_org=e_rev,
        transport=t_rev,
        active_gamma=["ks", "kc", "krev"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d_id, e_rev, q_id, cand


def build_w3_03a_p_because_p() -> tuple[
    tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR],
    tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR],
]:
    """W3-03a: E_p_because_p and p_because_p_with_law_deletion (Theorem NC-1)."""
    d, q = build_w3_binary_causal_D()
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    e_pbp = OrganizationIR(
        org_id="E_p_because_p",
        ports=[PortDecl(port_id="ye", sort=bs)],
        components=[CompDecl(comp_id="k_law", footprint=["ye"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=["k_law"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="break_law", repl=["k_law"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_law", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_law", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_law", edit_id="break_law", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
        ],
    )
    t_pbp = TransportIR(
        transport_id="t_pbp",
        src_org_id=d.org_id,
        dst_org_id=e_pbp.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_x1", "break_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k_law", target_comps=["cx", "claw"])],
        pi=[PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y"))],
    )
    cand_pbp = CandidateAccountIR(
        candidate_id="cand_pbp",
        question_handle=q.question_id,
        model_org=e_pbp,
        transport=t_pbp,
        active_gamma=["k_law"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    d_del = OrganizationIR(
        org_id="D_p_because_p_del",
        ports=[PortDecl(port_id="q", sort=bs)],
        components=[CompDecl(comp_id="j_sys", footprint=["q"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="del_law", repl=["j_sys"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["j_sys"])),
        ],
        compose_table=[],
        relations=[RelationEntry(comp_id="j_sys", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]]))],
    )
    e_pdel = OrganizationIR(
        org_id="p_because_p_with_law_deletion",
        ports=[PortDecl(port_id="q", sort=bs)],
        components=[CompDecl(comp_id="k_law", footprint=["q"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="del_law", repl=["k_law"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["k_law"])),
        ],
        compose_table=[],
        relations=[RelationEntry(comp_id="k_law", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]]))],
    )
    q_del = QuestionIR(
        question_id="q_p_del",
        org_handle=d_del.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("del_law", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["q"], partition_map=None),
        obligations_O=["explain_q"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_del = TransportIR(
        transport_id="t_p_del",
        src_org_id=d_del.org_id,
        dst_org_id=e_pdel.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="del_law", dst_edit="del_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k_law", target_comps=["j_sys"])],
        pi=[PortMapEntry(target_port="q", source_ports=["q"], value_map=None, expr_map=_var_dag("q"))],
    )
    cand_del = CandidateAccountIR(
        candidate_id="cand_p_del",
        question_handle="q_p_del",
        model_org=e_pdel,
        transport=t_del,
        active_gamma=["k_law"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return (d, e_pbp, q, cand_pbp), (d_del, e_pdel, q_del, cand_del)


def build_w3_03a_prime_dummy_port() -> tuple[
    tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR],
    tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR],
]:
    """W3-03a': Cand_dummy_port_lump (constant de=0) and dummy_port_padded_p_because_p."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    d_bin, q_bin = build_w3_binary_causal_D()

    e_dum_lump = OrganizationIR(
        org_id="Cand_dummy_port_lump",
        ports=[PortDecl(port_id="ye", sort=bs), PortDecl(port_id="de", sort=bs)],
        components=[CompDecl(comp_id="k1", footprint=["ye", "de"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=["k1"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="break_law", repl=["k1"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)]])),
            RelationEntry(comp_id="k1", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)]])),
            RelationEntry(comp_id="k1", edit_id="break_law", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)]])),
        ],
    )
    b0_const = ExprBuilder()
    b0_const.int_const(0)
    t_dum_lump = TransportIR(
        transport_id="t_dummy_lump",
        src_org_id=d_bin.org_id,
        dst_org_id=e_dum_lump.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_x1", "break_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=["cx", "claw"])],
        pi=[
            PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
            PortMapEntry(target_port="de", source_ports=["x", "y"], value_map=None, expr_map=b0_const.build()),
        ],
    )
    cand_dum_lump = CandidateAccountIR(
        candidate_id="Cand_dummy_port_lump",
        question_handle=q_bin.question_id,
        model_org=e_dum_lump,
        transport=t_dum_lump,
        active_gamma=["k1"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    d_pad = OrganizationIR(
        org_id="D_dummy_pad",
        ports=[PortDecl(port_id="q", sort=bs), PortDecl(port_id="d", sort=bs)],
        components=[CompDecl(comp_id="j_sys", footprint=["q", "d"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="del_law", repl=["j_sys"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["j_sys"])),
        ],
        compose_table=[],
        relations=[RelationEntry(comp_id="j_sys", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)], [int_val(1), int_val(1)]]))],
    )
    e_pad = OrganizationIR(
        org_id="dummy_port_padded_p_because_p",
        ports=[PortDecl(port_id="q", sort=bs), PortDecl(port_id="d", sort=bs)],
        components=[CompDecl(comp_id="k_law", footprint=["q", "d"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="del_law", repl=["k_law"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["k_law"])),
        ],
        compose_table=[],
        relations=[RelationEntry(comp_id="k_law", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)], [int_val(1), int_val(1)]]))],
    )
    q_pad = QuestionIR(
        question_id="q_dummy_pad",
        org_handle=d_pad.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("del_law", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["q"], partition_map=None),
        obligations_O=["explain_q"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_pad = TransportIR(
        transport_id="t_dummy_pad",
        src_org_id=d_pad.org_id,
        dst_org_id=e_pad.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="del_law", dst_edit="del_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k_law", target_comps=["j_sys"])],
        pi=[
            PortMapEntry(target_port="q", source_ports=["q"], value_map=None, expr_map=_var_dag("q")),
            PortMapEntry(target_port="d", source_ports=["d"], value_map=None, expr_map=_var_dag("d")),
        ],
    )
    cand_pad = CandidateAccountIR(
        candidate_id="cand_dummy_pad",
        question_handle="q_dummy_pad",
        model_org=e_pad,
        transport=t_pad,
        active_gamma=["k_law"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return (d_bin, e_dum_lump, q_bin, cand_dum_lump), (d_pad, e_pad, q_pad, cand_pad)


def build_w3_03b_bell_beside_tide() -> tuple[
    tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR],
    tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR],
]:
    """W3-03b: Bell beside tide (single q w/ del_tide AND joint (q, bell) w/o del_tide)."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    eq_rows = [[int_val(0), int_val(0)], [int_val(1), int_val(1)]]

    d_single = OrganizationIR(
        org_id="D_bell_tide_single",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("x", "y", "bx", "by")],
        components=[
            CompDecl(comp_id="cx", footprint=["x"]),
            CompDecl(comp_id="claw", footprint=["x", "y"]),
            CompDecl(comp_id="cbx", footprint=["bx"]),
            CompDecl(comp_id="cbell", footprint=["bx", "by"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=["cx"], edit_tag=EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="cx", target_values=[int_val(1)])),
            EditDecl(edit_id="ring_bell", repl=["cbx"], edit_tag=EditPortSetTag(kind="port_set", port_id="bx", assigned_comp_id="cbx", target_values=[int_val(1)])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cx", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="claw", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=eq_rows)),
            RelationEntry(comp_id="cbx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="cbx", edit_id="ring_bell", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="cbell", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=eq_rows)),
        ],
    )
    e_single = OrganizationIR(
        org_id="E_bell_beside_tide_single",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("ye", "bxe", "bye")],
        components=[
            CompDecl(comp_id="k_tide", footprint=["ye"]),
            CompDecl(comp_id="k_bx", footprint=["bxe"]),
            CompDecl(comp_id="k_bell", footprint=["bxe", "bye"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=["k_tide"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="ring_bell", repl=["k_bx"], edit_tag=EditPortSetTag(kind="port_set", port_id="bxe", assigned_comp_id="k_bx", target_values=[int_val(1)])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_tide", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_tide", edit_id="set_x1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_bx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_bx", edit_id="ring_bell", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_bell", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=eq_rows)),
        ],
    )
    q_single = QuestionIR(
        question_id="q_bt_single",
        org_handle=d_single.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_x1", "b0"), ("ring_bell", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=["explain_tide_y"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_single = TransportIR(
        transport_id="t_bt_single",
        src_org_id=d_single.org_id,
        dst_org_id=e_single.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "set_x1", "ring_bell")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_tide", target_comps=["cx", "claw"]),
            AnchorMapEntry(model_comp="k_bx", target_comps=["cbx"]),
            AnchorMapEntry(model_comp="k_bell", target_comps=["cbell"]),
        ],
        pi=[
            PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
            PortMapEntry(target_port="bxe", source_ports=["bx"], value_map=None, expr_map=_var_dag("bx")),
            PortMapEntry(target_port="bye", source_ports=["by"], value_map=None, expr_map=_var_dag("by")),
        ],
    )
    cand_single = CandidateAccountIR(
        candidate_id="cand_bt_single",
        question_handle="q_bt_single",
        model_org=e_single,
        transport=t_single,
        active_gamma=["k_tide", "k_bx", "k_bell"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    d_joint = OrganizationIR(
        org_id="D_bt_joint",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("q", "rope", "bell")],
        components=[CompDecl(comp_id="j_tide", footprint=["q"]), CompDecl(comp_id="j_rope", footprint=["rope"]), CompDecl(comp_id="j_bell", footprint=["rope", "bell"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="pull_0", repl=["j_rope"], edit_tag=EditPortSetTag(kind="port_set", port_id="rope", assigned_comp_id="j_rope", target_values=[int_val(0)])),
            EditDecl(edit_id="del_tide", repl=["j_tide"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["j_tide"])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="j_tide", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="j_rope", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="j_rope", edit_id="pull_0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="j_bell", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=eq_rows)),
        ],
    )
    e_joint = OrganizationIR(
        org_id="E_bt_joint",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("q", "rope", "bell")],
        components=[CompDecl(comp_id="k_tide", footprint=["q"]), CompDecl(comp_id="k_rope", footprint=["rope"]), CompDecl(comp_id="k_bell", footprint=["rope", "bell"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="pull_0", repl=["k_rope"], edit_tag=EditPortSetTag(kind="port_set", port_id="rope", assigned_comp_id="k_rope", target_values=[int_val(0)])),
            EditDecl(edit_id="del_tide", repl=["k_tide"], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["k_tide"])),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k_tide", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_rope", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_rope", edit_id="pull_0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_bell", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=eq_rows)),
        ],
    )
    q_joint = QuestionIR(
        question_id="q_bt_joint",
        org_handle=d_joint.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("pull_0", "b0")],
        scope_exclusions=[ScopeExclusion(edit_id="del_tide", reason_kind="formal_scope", rationale="not part of bell-rope test slice")],
        query=QProd(kind="production", target_ports=["q", "bell"], partition_map=None),
        obligations_O=["explain_tide_and_bell"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_joint = TransportIR(
        transport_id="t_bt_joint",
        src_org_id=d_joint.org_id,
        dst_org_id=e_joint.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1", "pull_0", "del_tide")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_tide", target_comps=["j_tide"]),
            AnchorMapEntry(model_comp="k_rope", target_comps=["j_rope"]),
            AnchorMapEntry(model_comp="k_bell", target_comps=["j_bell"]),
        ],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("q", "rope", "bell")],
    )
    cand_joint = CandidateAccountIR(
        candidate_id="cand_bt_joint",
        question_handle="q_bt_joint",
        model_org=e_joint,
        transport=t_joint,
        active_gamma=["k_tide", "k_rope", "k_bell"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return (d_single, e_single, q_single, cand_single), (d_joint, e_joint, q_joint, cand_joint)


def build_w3_03c_boundary_copy() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W3-03c: boundary_copy_tautology with queried port in boundary_ans_ports_e."""
    d, e_resp, q, cand = build_w3_01b_resp_table()
    cand_bnd = CandidateAccountIR(
        candidate_id="boundary_copy_tautology",
        question_handle=q.question_id,
        model_org=e_resp,
        transport=cand.transport,
        active_gamma=cand.active_gamma,
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=["ye"],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d, e_resp, q, cand_bnd


def build_w3_04a_silent_narrowing() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W3-04a: Silently narrowed contract C = [(1, b0)] missing ScopeExclusions."""
    d, e_resp, q, cand = build_w3_01b_resp_table()
    q_silent = QuestionIR(
        question_id="q_silent_narrow",
        org_handle=d.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0")],
        scope_exclusions=[],
        query=q.query,
        obligations_O=["predict_y"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    return d, e_resp, q_silent, cand


def build_w3_04b_relabelling_and_ledger() -> tuple[
    OrganizationIR,
    OrganizationIR,
    QuestionIR,
    CandidateAccountIR,
    ScopeAndNormalLedger,
    ScopeLedgerEntry,
]:
    """W3-04b: Relabelling-only contract and ScopeAndNormalLedger post-failure narrowing."""
    d, e_resp, q, cand = build_w3_01b_resp_table()
    # Add reporting edit on y (relabelling/reporting only, does not replace gamma meaningfully)
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    d_rel = OrganizationIR(
        org_id="D_relab_only",
        ports=[PortDecl(port_id="x", sort=bs), PortDecl(port_id="y", sort=bs)],
        components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="claw", footprint=["x", "y"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(
                edit_id="relab",
                repl=["claw"],
                edit_tag=EditReportingTag(kind="reporting_edit", reported_port_id="y", source_port_id="x", reporting_comp_id="claw"),
            ),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="claw", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id="claw", edit_id="relab", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)], [int_val(1), int_val(0)]])),
        ],
    )
    q_relab = QuestionIR(
        question_id="q_relab_only",
        org_handle=d_rel.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("relab", "b0")],
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=["predict_y"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_relab = TransportIR(
        transport_id="t_relab",
        src_org_id=d_rel.org_id,
        dst_org_id=e_resp.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="relab", dst_edit="break_law")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="kx", target_comps=["cx"]), AnchorMapEntry(model_comp="k_resp", target_comps=["claw"])],
        pi=[
            PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
            PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
        ],
    )
    cand_relab = CandidateAccountIR(
        candidate_id="cand_relab",
        question_handle="q_relab_only",
        model_org=e_resp,
        transport=t_relab,
        active_gamma=["kx", "k_resp"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )

    idx_same = DeclaredIndices(
        grain_l="l0",
        boundary_beta="b0",
        continuity_omega="om0",
        contract_id="c_full",
        standard_or_metric=None,
    )
    e0 = ScopeLedgerEntry(
        entry_id="L0",
        timestamp_event="t0",
        indices=idx_same,
        contract_pairs=[("1", "b0"), ("set_x1", "b0"), ("break_law", "b0")],
        scope_exclusions=[],
        normal_conditions_desc="initial full contract",
        failure_events_preceding=[],
    )
    e1_bad = ScopeLedgerEntry(
        entry_id="L1",
        timestamp_event="t1",
        indices=idx_same,
        contract_pairs=[("1", "b0"), ("set_x1", "b0")],
        scope_exclusions=[ScopeExclusion(edit_id="break_law", reason_kind="normal_condition", rationale="post-failure exclusion")],
        normal_conditions_desc="narrowed after break_law failed",
        failure_events_preceding=["fail_break_law"],
    )
    ledger = ScopeAndNormalLedger([e0])
    return d_rel, e_resp, q_relab, cand_relab, ledger, e1_bad


# ---------------------------------------------------------------------------
# Suite W4 Builders (W4-01, W4-07, W4-08, W4-09 Scaling)
# ---------------------------------------------------------------------------


def build_deriv9_par_vs_pri_or() -> tuple[OrganizationIR, OrganizationIR]:
    """W4-01: Derivation 9 parallel vs priority OR-wiring."""
    bs = BoolSort(kind="bool")

    b_u1 = ExprBuilder()
    b_u1.eq(b_u1.var("u1"), b_u1.var("x1"))
    u1_dag = b_u1.build()

    b_u2_par = ExprBuilder()
    b_u2_par.eq(b_u2_par.var("u2"), b_u2_par.var("x2"))
    u2_par_dag = b_u2_par.build()

    b_u2_pri = ExprBuilder()
    b_u2_pri.eq(b_u2_pri.var("u2"), b_u2_pri.and_(b_u2_pri.var("x2"), b_u2_pri.not_(b_u2_pri.var("x1"))))
    u2_pri_dag = b_u2_pri.build()

    b_y = ExprBuilder()
    b_y.eq(b_y.var("y"), b_y.or_(b_y.var("u1"), b_y.var("u2")))
    y_dag = b_y.build()

    ports = [PortDecl(port_id=p, sort=bs) for p in ("x1", "x2", "u1", "u2", "y")]
    comps = [
        CompDecl(comp_id="cx1", footprint=["x1"]),
        CompDecl(comp_id="cx2", footprint=["x2"]),
        CompDecl(comp_id="cu1", footprint=["x1", "u1"]),
        CompDecl(comp_id="cu2", footprint=["x1", "x2", "u2"]),
        CompDecl(comp_id="cy", footprint=["u1", "u2", "y"]),
    ]
    edits = [
        EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
        EditDecl(edit_id="hold_u1_false", repl=["cu1"], edit_tag=EditPortSetTag(kind="port_set", port_id="u1", assigned_comp_id="cu1", target_values=[bool_val(False)])),
        EditDecl(edit_id="set_x1_true_x2_true", repl=["cx1", "cx2"], edit_tag=EditCompositeTag(kind="composite", sub_tags=[
            EditPortSetTag(kind="port_set", port_id="x1", assigned_comp_id="cx1", target_values=[bool_val(True)]),
            EditPortSetTag(kind="port_set", port_id="x2", assigned_comp_id="cx2", target_values=[bool_val(True)]),
        ])),
    ]
    base_cx_rels = [
        RelationEntry(comp_id="cx1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="cx2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="cx1", edit_id="set_x1_true_x2_true", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("x1", True))),
        RelationEntry(comp_id="cx2", edit_id="set_x1_true_x2_true", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("x2", True))),
        RelationEntry(comp_id="cu1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=u1_dag)),
        RelationEntry(comp_id="cu1", edit_id="hold_u1_false", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_const_dag("u1", False))),
        RelationEntry(comp_id="cy", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=y_dag)),
    ]

    d_par = OrganizationIR(
        org_id="D_par_or",
        ports=ports,
        components=comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=edits,
        compose_table=[],
        relations=base_cx_rels + [RelationEntry(comp_id="cu2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=u2_par_dag))],
    )
    d_pri = OrganizationIR(
        org_id="D_pri_or",
        ports=ports,
        components=comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=edits,
        compose_table=[],
        relations=base_cx_rels + [RelationEntry(comp_id="cu2", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=u2_pri_dag))],
    )
    return d_par, d_pri


def build_finite_coupled_fail(
    n: int = 3,
) -> tuple[OrganizationIR, OrganizationIR, TransportIR, list[str], list[tuple[str, str]]]:
    """W4-07 Theorem CA-2 witness: (F2)+tau and singletons pass, {k0, k1} fails backward (F1)."""
    r02 = IntRangeSort(kind="int_range", lo=0, hi=2)
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    d_ports = [PortDecl(port_id="u", sort=r02)] + [PortDecl(port_id=f"a{i}", sort=r01) for i in range(n)]
    e_ports = [PortDecl(port_id="w", sort=r01)] + [PortDecl(port_id=f"b{i}", sort=r01) for i in range(n)]
    d_comps = [CompDecl(comp_id=f"j{i}", footprint=["u", f"a{i}"]) for i in range(n)]
    e_comps = [CompDecl(comp_id=f"k{i}", footprint=["w", f"b{i}"]) for i in range(n)]

    d_rels = [
        RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(u), int_val(a)] for u in (0, 1) for a in (0, 1)])),
        RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(u), int_val(a)] for u in (1, 2) for a in (0, 1)])),
    ]
    e_rels = [
        RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
    ]
    for i in range(2, n):
        d_rels.append(RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)]])))
        e_rels.append(RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)]])))

    d_org = OrganizationIR(
        org_id=f"D_finite_coupled_fail_n{n}",
        ports=d_ports,
        components=d_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=d_rels,
    )
    e_org = OrganizationIR(
        org_id=f"E_finite_coupled_fail_n{n}",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=e_rels,
    )

    bw = ExprBuilder()
    bw.ite(bw.eq(bw.var("u"), bw.int_const(1)), bw.int_const(1), bw.int_const(0))
    pi = [PortMapEntry(target_port="w", source_ports=["u"], value_map=None, expr_map=bw.build())]
    for i in range(n):
        pi.append(PortMapEntry(target_port=f"b{i}", source_ports=[f"a{i}"], value_map=None, expr_map=_var_dag(f"a{i}")))

    gamma = [f"k{i}" for i in range(n)]
    transport = TransportIR(
        transport_id=f"t_finite_coupled_fail_n{n}",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n)],
        pi=pi,
    )
    return d_org, e_org, transport, gamma, [("1", "b0")]


def build_finite_coupled_pass(
    n: int,
) -> tuple[OrganizationIR, OrganizationIR, TransportIR, list[str], list[tuple[str, str]]]:
    """W4-09 coupled finite passing chain (u_{i+1} == (u_i + 2*h_i) mod 4, w_i == u_i mod 2)."""
    r03 = IntRangeSort(kind="int_range", lo=0, hi=3)
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    d_ports = [PortDecl(port_id=f"u{i}", sort=r03) for i in range(n + 1)] + [PortDecl(port_id=f"h{i}", sort=r01) for i in range(n)]
    e_ports = [PortDecl(port_id=f"w{i}", sort=r01) for i in range(n + 1)]
    d_comps = [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"h{i}", f"u{i + 1}"]) for i in range(n)]
    e_comps = [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(n)]

    d_rels = []
    e_rels = []
    for i in range(n):
        bd = ExprBuilder()
        step = bd.mod(bd.add(bd.var(f"u{i}"), bd.mul(bd.int_const(2), bd.var(f"h{i}"))), bd.int_const(4))
        bd.eq(step, bd.var(f"u{i + 1}"))
        d_rels.append(RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=bd.build())))

        be = ExprBuilder()
        be.eq(be.var(f"w{i}"), be.var(f"w{i + 1}"))
        e_rels.append(RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=be.build())))

    d_org = OrganizationIR(
        org_id=f"D_finite_coupled_pass_n{n}",
        ports=d_ports,
        components=d_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=d_rels,
    )
    e_org = OrganizationIR(
        org_id=f"E_finite_coupled_pass_n{n}",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=e_rels,
    )
    pi = []
    for i in range(n + 1):
        bp = ExprBuilder()
        bp.mod(bp.var(f"u{i}"), bp.int_const(2))
        pi.append(PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=bp.build()))

    gamma = [f"k{i}" for i in range(n)]
    transport = TransportIR(
        transport_id=f"t_finite_coupled_pass_n{n}",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n)],
        pi=pi,
    )
    return d_org, e_org, transport, gamma, [("1", "b0")]


def build_finite_decoupled_pass(
    n: int,
) -> tuple[OrganizationIR, OrganizationIR, TransportIR, list[str], list[tuple[str, str]]]:
    """W4-09 decoupled finite benchmark at |Gamma|=n (<=2 components per cluster)."""
    r03 = IntRangeSort(kind="int_range", lo=0, hi=3)
    r01 = IntRangeSort(kind="int_range", lo=0, hi=1)

    d_ports: list[PortDecl] = []
    e_ports: list[PortDecl] = []
    d_comps: list[CompDecl] = []
    e_comps: list[CompDecl] = []
    d_rels: list[RelationEntry] = []
    e_rels: list[RelationEntry] = []
    lam: list[AnchorMapEntry] = []
    pi: list[PortMapEntry] = []

    i = 0
    c_idx = 0
    while i < n:
        if i + 1 < n:
            u0, u1, u2 = f"c{c_idx}_u0", f"c{c_idx}_u1", f"c{c_idx}_u2"
            h0, h1 = f"c{c_idx}_h0", f"c{c_idx}_h1"
            w0, w1, w2 = f"c{c_idx}_w0", f"c{c_idx}_w1", f"c{c_idx}_w2"
            for pu in (u0, u1, u2):
                d_ports.append(PortDecl(port_id=pu, sort=r03))
            for ph in (h0, h1):
                d_ports.append(PortDecl(port_id=ph, sort=r01))
            for pw in (w0, w1, w2):
                e_ports.append(PortDecl(port_id=pw, sort=r01))
            for idx_k, (ua, ha, ub, wa, wb) in ((i, (u0, h0, u1, w0, w1)), (i + 1, (u1, h1, u2, w1, w2))):
                d_comps.append(CompDecl(comp_id=f"j{idx_k}", footprint=[ua, ha, ub]))
                e_comps.append(CompDecl(comp_id=f"k{idx_k}", footprint=[wa, wb]))
                bd = ExprBuilder()
                bd.eq(bd.mod(bd.add(bd.var(ua), bd.mul(bd.int_const(2), bd.var(ha))), bd.int_const(4)), bd.var(ub))
                d_rels.append(RelationEntry(comp_id=f"j{idx_k}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=bd.build())))
                be = ExprBuilder()
                be.eq(be.var(wa), be.var(wb))
                e_rels.append(RelationEntry(comp_id=f"k{idx_k}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=be.build())))
                lam.append(AnchorMapEntry(model_comp=f"k{idx_k}", target_comps=[f"j{idx_k}"]))
            for wn, un in ((w0, u0), (w1, u1), (w2, u2)):
                bp = ExprBuilder()
                bp.mod(bp.var(un), bp.int_const(2))
                pi.append(PortMapEntry(target_port=wn, source_ports=[un], value_map=None, expr_map=bp.build()))
            i += 2
        else:
            ui, wi = f"c{c_idx}_u0", f"c{c_idx}_w0"
            d_ports.append(PortDecl(port_id=ui, sort=r03))
            e_ports.append(PortDecl(port_id=wi, sort=r01))
            d_comps.append(CompDecl(comp_id=f"j{i}", footprint=[ui]))
            e_comps.append(CompDecl(comp_id=f"k{i}", footprint=[wi]))
            bd = ExprBuilder()
            bd.ge(bd.var(ui), bd.int_const(0))
            d_rels.append(RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=bd.build())))
            be = ExprBuilder()
            be.ge(be.var(wi), be.int_const(0))
            e_rels.append(RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=be.build())))
            lam.append(AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]))
            bp = ExprBuilder()
            bp.mod(bp.var(ui), bp.int_const(2))
            pi.append(PortMapEntry(target_port=wi, source_ports=[ui], value_map=None, expr_map=bp.build()))
            i += 1
        c_idx += 1

    d_org = OrganizationIR(
        org_id=f"D_finite_decoupled_n{n}",
        ports=d_ports,
        components=d_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=d_rels,
    )
    e_org = OrganizationIR(
        org_id=f"E_finite_decoupled_n{n}",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=e_rels,
    )
    gamma = [f"k{i}" for i in range(n)]
    transport = TransportIR(
        transport_id=f"t_finite_decoupled_n{n}",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=lam,
        pi=pi,
    )
    return d_org, e_org, transport, gamma, [("1", "b0")]


def _real_bounds_dag(port_id: str, lo: int, hi: int) -> ExprDAG:
    b = ExprBuilder()
    b.and_(
        b.ge(b.var(port_id), b.real_const(lo, 1)),
        b.le(b.var(port_id), b.real_const(hi, 1)),
    )
    return b.build()


def build_lra_coupled_pass(
    n: int,
) -> tuple[OrganizationIR, OrganizationIR, TransportIR, list[str], list[tuple[str, str]]]:
    """W4-09 QF_LRA coupled chain of length n with continuous slack h_i in [0, 1]."""
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)
    d_ports = [PortDecl(port_id=f"u{i}", sort=rs) for i in range(n + 1)] + [PortDecl(port_id=f"h{i}", sort=rs) for i in range(n)]
    e_ports = [PortDecl(port_id=f"w{i}", sort=rs) for i in range(n + 1)]
    d_comps = [CompDecl(comp_id=f"j{i}", footprint=[f"u{i}", f"h{i}", f"u{i + 1}"]) for i in range(n)]
    e_comps = [CompDecl(comp_id=f"k{i}", footprint=[f"w{i}", f"w{i + 1}"]) for i in range(n)]

    d_rels = []
    e_rels = []
    for i in range(n):
        bd = ExprBuilder()
        c_u0 = bd.le(bd.var(f"u{i}"), bd.real_const(10, 1))
        c_u1 = bd.le(bd.var(f"u{i + 1}"), bd.real_const(10, 1))
        c_h = bd.le(bd.var(f"h{i}"), bd.real_const(1, 1))
        c_eq = bd.eq(bd.var(f"u{i + 1}"), bd.add(bd.var(f"u{i}"), bd.var(f"h{i}")))
        bd.and_(c_u0, c_u1, c_h, c_eq)
        d_rels.append(RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=bd.build())))

        be = ExprBuilder()
        w0 = be.var(f"w{i}")
        w1 = be.var(f"w{i + 1}")
        be.and_(
            be.le(w0, be.real_const(10, 1)),
            be.le(w1, be.real_const(10, 1)),
            be.ge(w1, w0),
            be.le(w1, be.add(w0, be.real_const(1, 1))),
        )
        e_rels.append(RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=be.build())))

    d_org = OrganizationIR(
        org_id=f"D_lra_pass_n{n}",
        ports=d_ports,
        components=d_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=d_rels,
    )
    e_org = OrganizationIR(
        org_id=f"E_lra_pass_n{n}",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=e_rels,
    )
    pi = [PortMapEntry(target_port=f"w{i}", source_ports=[f"u{i}"], value_map=None, expr_map=_var_dag(f"u{i}")) for i in range(n + 1)]
    gamma = [f"k{i}" for i in range(n)]
    transport = TransportIR(
        transport_id=f"t_lra_pass_n{n}",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n)],
        pi=pi,
    )
    return d_org, e_org, transport, gamma, [("1", "b0")]


def build_lra_coupled_fail(
    n: int = 10,
) -> tuple[OrganizationIR, OrganizationIR, TransportIR, list[str], list[tuple[str, str]]]:
    """W4-09 QF_LRA coupled fail trap: singletons and whole pass, {k0, k1} fails at w=10."""
    rs = RealSort(kind="real", nonnegative=True, strictly_positive=False)
    d_ports = [PortDecl(port_id="x", sort=rs), PortDecl(port_id="y_lat", sort=rs)] + [PortDecl(port_id=f"a{i}", sort=rs) for i in range(n)]
    e_ports = [PortDecl(port_id="w", sort=rs)] + [PortDecl(port_id=f"b{i}", sort=rs) for i in range(n)]
    d_comps = [
        CompDecl(comp_id="j0", footprint=["x", "y_lat", "a0"]),
        CompDecl(comp_id="j1", footprint=["x", "y_lat", "a1"]),
    ] + [CompDecl(comp_id=f"j{i}", footprint=["x", f"a{i}"]) for i in range(2, n)]
    e_comps = [CompDecl(comp_id=f"k{i}", footprint=["w", f"b{i}"]) for i in range(n)]

    b_j0 = ExprBuilder()
    b_j0.and_(
        b_j0.le(b_j0.var("x"), b_j0.real_const(10, 1)),
        b_j0.le(b_j0.var("y_lat"), b_j0.real_const(1, 1)),
        b_j0.eq(b_j0.var("a0"), b_j0.real_const(0, 1)),
    )
    b_j1 = ExprBuilder()
    b_j1.and_(
        b_j1.le(b_j1.var("x"), b_j1.real_const(10, 1)),
        b_j1.le(b_j1.var("y_lat"), b_j1.real_const(10, 1)),
        b_j1.le(b_j1.sub(b_j1.var("x"), b_j1.var("y_lat")), b_j1.real_const(5, 1)),
        b_j1.eq(b_j1.var("a1"), b_j1.real_const(0, 1)),
    )
    b_k0 = ExprBuilder()
    b_k0.and_(b_k0.le(b_k0.var("w"), b_k0.real_const(10, 1)), b_k0.eq(b_k0.var("b0"), b_k0.real_const(0, 1)))
    b_k1 = ExprBuilder()
    b_k1.and_(b_k1.le(b_k1.var("w"), b_k1.real_const(10, 1)), b_k1.eq(b_k1.var("b1"), b_k1.real_const(0, 1)))

    d_rels = [
        RelationEntry(comp_id="j0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_j0.build())),
        RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_j1.build())),
    ]
    e_rels = [
        RelationEntry(comp_id="k0", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_k0.build())),
        RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=b_k1.build())),
    ]
    for i in range(2, n):
        bd = ExprBuilder()
        bd.and_(bd.le(bd.var("x"), bd.real_const(4, 1)), bd.eq(bd.var(f"a{i}"), bd.real_const(0, 1)))
        d_rels.append(RelationEntry(comp_id=f"j{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=bd.build())))
        be = ExprBuilder()
        be.and_(be.le(be.var("w"), be.real_const(4, 1)), be.eq(be.var(f"b{i}"), be.real_const(0, 1)))
        e_rels.append(RelationEntry(comp_id=f"k{i}", edit_id="1", boundary_id="b0", spec=SMTRel(kind="smt_rel", fragment="QF_LRA", expr=be.build())))

    d_org = OrganizationIR(
        org_id=f"D_lra_fail_n{n}",
        ports=d_ports,
        components=d_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=d_rels,
    )
    e_org = OrganizationIR(
        org_id=f"E_lra_fail_n{n}",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=e_rels,
    )
    pi = [PortMapEntry(target_port="w", source_ports=["x"], value_map=None, expr_map=_var_dag("x"))] + [
        PortMapEntry(target_port=f"b{i}", source_ports=[f"a{i}"], value_map=None, expr_map=_var_dag(f"a{i}")) for i in range(n)
    ]
    gamma = [f"k{i}" for i in range(n)]
    transport = TransportIR(
        transport_id=f"t_lra_fail_n{n}",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp=f"k{i}", target_comps=[f"j{i}"]) for i in range(n)],
        pi=pi,
    )
    return d_org, e_org, transport, gamma, [("1", "b0")]


def build_bg_cex() -> tuple[
    OrganizationIR,
    OrganizationIR,
    TransportIR,
    list[str],
    list[str],
    list[tuple[str, str]],
]:
    """W4-08 bg_cex: singletons pass even under projected bg, pair {k1, k2} fails forward."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    d_org = OrganizationIR(
        org_id="D_bg_cex",
        ports=[PortDecl(port_id="u1", sort=bs), PortDecl(port_id="u2", sort=bs)],
        components=[CompDecl(comp_id="j1", footprint=["u1"]), CompDecl(comp_id="j2", footprint=["u2"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    b_eq = ExprBuilder()
    b_eq.eq(b_eq.var("w1"), b_eq.var("w2"))
    e_org = OrganizationIR(
        org_id="E_bg_cex",
        ports=[PortDecl(port_id="w1", sort=bs), PortDecl(port_id="w2", sort=bs)],
        components=[
            CompDecl(comp_id="k1", footprint=["w1"]),
            CompDecl(comp_id="k2", footprint=["w2"]),
            CompDecl(comp_id="k_bg", footprint=["w1", "w2"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k_bg", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b_eq.build())),
        ],
    )
    t_bg = TransportIR(
        transport_id="t_bg_cex",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=["j1"]), AnchorMapEntry(model_comp="k2", target_comps=["j2"])],
        pi=[
            PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1")),
            PortMapEntry(target_port="w2", source_ports=["u2"], value_map=None, expr_map=_var_dag("u2")),
        ],
    )
    return d_org, e_org, t_bg, ["k1", "k2"], ["k_bg"], [("1", "b0")]


def build_empty_mask_edge_case() -> tuple[
    OrganizationIR,
    OrganizationIR,
    TransportIR,
    list[str],
    list[tuple[str, str]],
]:
    """W4-08 empty_mask_edge_case: k1 empty masks k2 failure when evaluated via unfactored union."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    bf = ExprBuilder()
    bf.const(False)
    false_dag = bf.build()

    d_org = OrganizationIR(
        org_id="D_empty_mask",
        ports=[PortDecl(port_id="u1", sort=bs), PortDecl(port_id="u2", sort=bs)],
        components=[CompDecl(comp_id="j1", footprint=["u1"]), CompDecl(comp_id="j2", footprint=["u2"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="j1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=false_dag)),
            RelationEntry(comp_id="j2", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
        ],
    )
    e_org = OrganizationIR(
        org_id="E_empty_mask",
        ports=[PortDecl(port_id="w1", sort=bs), PortDecl(port_id="w2", sort=bs)],
        components=[CompDecl(comp_id="k1", footprint=["w1"]), CompDecl(comp_id="k2", footprint=["w2"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=false_dag)),
            RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    t = TransportIR(
        transport_id="t_empty_mask",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=["j1"]), AnchorMapEntry(model_comp="k2", target_comps=["j2"])],
        pi=[
            PortMapEntry(target_port="w1", source_ports=["u1"], value_map=None, expr_map=_var_dag("u1")),
            PortMapEntry(target_port="w2", source_ports=["u2"], value_map=None, expr_map=_var_dag("u2")),
        ],
    )
    return d_org, e_org, t, ["k1", "k2"], [("1", "b0")]


def build_separator_injectivity_refutation() -> tuple[
    OrganizationIR,
    OrganizationIR,
    TransportIR,
    list[str],
    list[tuple[str, str]],
]:
    """W4-08 Theorem C-2: E 2-bag tree ({k1},{k2}) with sep {w}, identity pi, fails {k1,k2} backward."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    d_org = OrganizationIR(
        org_id="D_sep_refute",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("w", "w1", "w2", "h")],
        components=[CompDecl(comp_id="j1", footprint=["w", "w1", "h"]), CompDecl(comp_id="j2", footprint=["w", "w2", "h"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(
                comp_id="j1",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(wv), int_val(u1), int_val(u1)] for wv in (0, 1) for u1 in (0, 1)]),
            ),
            RelationEntry(
                comp_id="j2",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(wv), int_val(u2), int_val(u2)] for wv in (0, 1) for u2 in (0, 1)]),
            ),
        ],
    )
    e_org = OrganizationIR(
        org_id="E_sep_refute",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("w", "w1", "w2")],
        components=[CompDecl(comp_id="k1", footprint=["w", "w1"]), CompDecl(comp_id="k2", footprint=["w", "w2"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="k1", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
            RelationEntry(comp_id="k2", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
        ],
    )
    t = TransportIR(
        transport_id="t_sep_refute",
        src_org_id=d_org.org_id,
        dst_org_id=e_org.org_id,
        tau=[EditMapEntry(src_edit="1", dst_edit="1")],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="k1", target_comps=["j1"]), AnchorMapEntry(model_comp="k2", target_comps=["j2"])],
        pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var_dag(p)) for p in ("w", "w1", "w2")],
    )
    return d_org, e_org, t, ["k1", "k2"], [("1", "b0")]


# ---------------------------------------------------------------------------
# Suite W5 Builders (W5-03, W5-04, W5-05)
# ---------------------------------------------------------------------------


def build_w5_03_eliminative_explanation() -> tuple[
    OrganizationIR,
    QuestionIR,
    CandidateAccountIR,
    CandidateAccountIR,
]:
    """W5-03: Eliminative explanation D_elim -> E_zero_coupling (Account=True) vs E_deleted_comp (False)."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    rival_rows = [[int_val(xv), int_val(kv), int_val(xv * kv)] for xv in (0, 1) for kv in (0, 1)]
    id_rows = [[int_val(0), int_val(0)], [int_val(1), int_val(1)]]

    d_elim = OrganizationIR(
        org_id="D_elim",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("x", "kappa", "blocker", "m", "y")],
        components=[
            CompDecl(comp_id="in_x", footprint=["x"]),
            CompDecl(comp_id="j_blk", footprint=["blocker", "kappa"]),
            CompDecl(comp_id="j_rival", footprint=["x", "kappa", "m"]),
            CompDecl(comp_id="j_eff", footprint=["m", "y"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="switch_on", repl=["j_blk"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
            EditDecl(edit_id="set_x0_switch", repl=["in_x", "j_blk"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="in_x", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="j_blk", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)]])),
            RelationEntry(comp_id="j_rival", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=rival_rows)),
            RelationEntry(comp_id="j_eff", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=id_rows)),
            RelationEntry(comp_id="j_blk", edit_id="switch_on", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)]])),
            RelationEntry(comp_id="in_x", edit_id="set_x0_switch", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="j_blk", edit_id="set_x0_switch", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)]])),
        ],
    )
    e_ports = [PortDecl(port_id=p, sort=bs) for p in ("xe", "kappae", "blockere", "me", "ye")]
    e_comps = [
        CompDecl(comp_id="kx", footprint=["xe"]),
        CompDecl(comp_id="k_blk", footprint=["blockere", "kappae"]),
        CompDecl(comp_id="k_rival", footprint=["xe", "kappae", "me"]),
        CompDecl(comp_id="k_eff", footprint=["me", "ye"]),
    ]
    e_edits = [
        EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
        EditDecl(edit_id="switch_on", repl=["k_blk"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        EditDecl(edit_id="set_x0_switch", repl=["kx", "k_blk"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
    ]
    e_zero_rels = [
        RelationEntry(comp_id="kx", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
        RelationEntry(comp_id="k_blk", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)]])),
        RelationEntry(comp_id="k_rival", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=rival_rows)),
        RelationEntry(comp_id="k_eff", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=id_rows)),
        RelationEntry(comp_id="k_blk", edit_id="switch_on", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)]])),
        RelationEntry(comp_id="kx", edit_id="set_x0_switch", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
        RelationEntry(comp_id="k_blk", edit_id="set_x0_switch", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0), int_val(1)]])),
    ]
    e_zero = OrganizationIR(
        org_id="E_zero_coupling",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=e_edits,
        compose_table=[],
        relations=e_zero_rels,
    )
    e_del_rels = [
        r if r.comp_id != "k_rival" else RelationEntry(comp_id="k_rival", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel"))
        for r in e_zero_rels
    ]
    e_del = OrganizationIR(
        org_id="E_deleted_comp",
        ports=e_ports,
        components=e_comps,
        boundaries=["b0"],
        identity_edit="1",
        edits=e_edits,
        compose_table=[],
        relations=e_del_rels,
    )
    pairs = [(e.edit_id, "b0") for e in d_elim.edits]
    q_elim = QuestionIR(
        question_id="q_elim_y",
        org_handle=d_elim.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["y"], partition_map=None),
        obligations_O=["explain_eliminative_y"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    pi_elim = [
        PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
        PortMapEntry(target_port="kappae", source_ports=["kappa"], value_map=None, expr_map=_var_dag("kappa")),
        PortMapEntry(target_port="blockere", source_ports=["blocker"], value_map=None, expr_map=_var_dag("blocker")),
        PortMapEntry(target_port="me", source_ports=["m"], value_map=None, expr_map=_var_dag("m")),
        PortMapEntry(target_port="ye", source_ports=["y"], value_map=None, expr_map=_var_dag("y")),
    ]
    lam_elim = [
        AnchorMapEntry(model_comp="kx", target_comps=["in_x"]),
        AnchorMapEntry(model_comp="k_blk", target_comps=["j_blk"]),
        AnchorMapEntry(model_comp="k_rival", target_comps=["j_rival"]),
        AnchorMapEntry(model_comp="k_eff", target_comps=["j_eff"]),
    ]
    t_zero = TransportIR(
        transport_id="t_zero",
        src_org_id=d_elim.org_id,
        dst_org_id=e_zero.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a, _ in pairs],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=lam_elim,
        pi=pi_elim,
    )
    t_del = TransportIR(
        transport_id="t_del",
        src_org_id=d_elim.org_id,
        dst_org_id=e_del.org_id,
        tau=[EditMapEntry(src_edit=a, dst_edit=a) for a, _ in pairs],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=lam_elim,
        pi=pi_elim,
    )
    cand_zero = CandidateAccountIR(
        candidate_id="cand_zero_coupling",
        question_handle="q_elim_y",
        model_org=e_zero,
        transport=t_zero,
        active_gamma=["kx", "k_blk", "k_rival", "k_eff"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    cand_del = CandidateAccountIR(
        candidate_id="cand_deleted_comp",
        question_handle="q_elim_y",
        model_org=e_del,
        transport=t_del,
        active_gamma=["kx", "k_blk", "k_rival", "k_eff"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d_elim, q_elim, cand_zero, cand_del


def build_w5_04_skew3_formal() -> tuple[OrganizationIR, OrganizationIR, QuestionIR, CandidateAccountIR]:
    """W5-04: Formal 3x3 skew-symmetric contract D_skew_formal -> E_leibniz_expansion."""
    bs = IntRangeSort(kind="int_range", lo=0, hi=1)
    leib_rows = [
        [int_val(ov), int_val(sv), int_val(1 if (ov == 1 and sv == 1) else 0)]
        for ov in (0, 1)
        for sv in (0, 1)
    ]
    inv_rows = [[int_val(1), int_val(0)], [int_val(0), int_val(1)]]

    d_sk = OrganizationIR(
        org_id="D_skew_formal",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("odd", "skew", "cancel", "inv_exists")],
        components=[
            CompDecl(comp_id="c_odd", footprint=["odd"]),
            CompDecl(comp_id="c_skew", footprint=["skew"]),
            CompDecl(comp_id="c_leibniz", footprint=["odd", "skew", "cancel"]),
            CompDecl(comp_id="c_det", footprint=["cancel", "inv_exists"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="rm_skew", repl=["c_skew"], edit_tag=EditPortSetTag(kind="port_set", port_id="skew", assigned_comp_id="c_skew", target_values=[int_val(0)])),
            EditDecl(edit_id="rm_odd", repl=["c_odd"], edit_tag=EditPortSetTag(kind="port_set", port_id="odd", assigned_comp_id="c_odd", target_values=[int_val(0)])),
            EditDecl(edit_id="rm_both", repl=["c_odd", "c_skew"], edit_tag=EditCompositeTag(kind="composite", sub_tags=[
                EditPortSetTag(kind="port_set", port_id="odd", assigned_comp_id="c_odd", target_values=[int_val(0)]),
                EditPortSetTag(kind="port_set", port_id="skew", assigned_comp_id="c_skew", target_values=[int_val(0)]),
            ])),
        ],
        compose_table=[
            ComposeEntry(second_edit="rm_skew", first_edit="rm_odd", result_edit="rm_both"),
            ComposeEntry(second_edit="rm_odd", first_edit="rm_skew", result_edit="rm_both"),
        ],
        relations=[
            RelationEntry(comp_id="c_odd", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="c_skew", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="c_leibniz", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=leib_rows)),
            RelationEntry(comp_id="c_det", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=inv_rows)),
            RelationEntry(comp_id="c_skew", edit_id="rm_skew", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="c_odd", edit_id="rm_odd", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="c_odd", edit_id="rm_both", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="c_skew", edit_id="rm_both", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
        ],
    )
    e_sk = OrganizationIR(
        org_id="E_leibniz_expansion",
        ports=[PortDecl(port_id=p, sort=bs) for p in ("e_odd", "e_skew", "e_cancel", "e_inv")],
        components=[
            CompDecl(comp_id="k_odd", footprint=["e_odd"]),
            CompDecl(comp_id="k_skew", footprint=["e_skew"]),
            CompDecl(comp_id="k_leibniz", footprint=["e_odd", "e_skew", "e_cancel"]),
            CompDecl(comp_id="k_det", footprint=["e_cancel", "e_inv"]),
        ],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="rm_skew", repl=["k_skew"], edit_tag=EditPortSetTag(kind="port_set", port_id="e_skew", assigned_comp_id="k_skew", target_values=[int_val(0)])),
            EditDecl(edit_id="rm_odd", repl=["k_odd"], edit_tag=EditPortSetTag(kind="port_set", port_id="e_odd", assigned_comp_id="k_odd", target_values=[int_val(0)])),
            EditDecl(edit_id="rm_both", repl=["k_odd", "k_skew"], edit_tag=EditCompositeTag(kind="composite", sub_tags=[
                EditPortSetTag(kind="port_set", port_id="e_odd", assigned_comp_id="k_odd", target_values=[int_val(0)]),
                EditPortSetTag(kind="port_set", port_id="e_skew", assigned_comp_id="k_skew", target_values=[int_val(0)]),
            ])),
        ],
        compose_table=list(d_sk.compose_table),
        relations=[
            RelationEntry(comp_id="k_odd", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_skew", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id="k_leibniz", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=leib_rows)),
            RelationEntry(comp_id="k_det", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=inv_rows)),
            RelationEntry(comp_id="k_skew", edit_id="rm_skew", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_odd", edit_id="rm_odd", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_odd", edit_id="rm_both", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="k_skew", edit_id="rm_both", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
        ],
    )
    pairs = [(e.edit_id, "b0") for e in d_sk.edits]
    q_sk = QuestionIR(
        question_id="q_skew_formal",
        org_handle=d_sk.org_id,
        baseline_boundary="b0",
        contract_pairs=pairs,
        scope_exclusions=[],
        query=QProd(kind="production", target_ports=["inv_exists"], partition_map=None),
        obligations_O=["explain_formal_singularity_of_odd_skew_matrix"],
        contract_provenance="declared",
        inferred_respect="production",
        cfs_semantics_mode="strengthened_v1",
    )
    t_sk = TransportIR(
        transport_id="t_sk",
        src_org_id=d_sk.org_id,
        dst_org_id=e_sk.org_id,
        tau=[EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in d_sk.edits],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[
            AnchorMapEntry(model_comp="k_odd", target_comps=["c_odd"]),
            AnchorMapEntry(model_comp="k_skew", target_comps=["c_skew"]),
            AnchorMapEntry(model_comp="k_leibniz", target_comps=["c_leibniz"]),
            AnchorMapEntry(model_comp="k_det", target_comps=["c_det"]),
        ],
        pi=[
            PortMapEntry(target_port="e_odd", source_ports=["odd"], value_map=None, expr_map=_var_dag("odd")),
            PortMapEntry(target_port="e_skew", source_ports=["skew"], value_map=None, expr_map=_var_dag("skew")),
            PortMapEntry(target_port="e_cancel", source_ports=["cancel"], value_map=None, expr_map=_var_dag("cancel")),
            PortMapEntry(target_port="e_inv", source_ports=["inv_exists"], value_map=None, expr_map=_var_dag("inv_exists")),
        ],
    )
    cand_sk = CandidateAccountIR(
        candidate_id="cand_sk",
        question_handle="q_skew_formal",
        model_org=e_sk,
        transport=t_sk,
        active_gamma=["k_odd", "k_skew", "k_leibniz", "k_det"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d_sk, e_sk, q_sk, cand_sk


def build_w5_05_constitutive_rule() -> tuple[
    OrganizationIR,
    QuestionIR,
    CandidateAccountIR,
    list[tuple[str, str]],
    list[tuple[str, str]],
]:
    """W5-05: Constitutive Rule <= Z x Sigma (world-edit invariant, rule-edit variable)."""
    z_sort = IntRangeSort(kind="int_range", lo=0, hi=2)
    sig_sort = EnumSort(kind="enum", symbols=["valid", "invalid"])
    d_rule = OrganizationIR(
        org_id="D_constitutive_rule",
        ports=[PortDecl(port_id="z", sort=z_sort), PortDecl(port_id="sigma", sort=sig_sort)],
        components=[CompDecl(comp_id="world_z", footprint=["z"]), CompDecl(comp_id="rule", footprint=["z", "sigma"])],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="world_1", repl=["world_z"], edit_tag=EditPortSetTag(kind="port_set", port_id="z", assigned_comp_id="world_z", target_values=[int_val(1)])),
            EditDecl(edit_id="rule_flip", repl=["rule"], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
        ],
        compose_table=[],
        relations=[
            RelationEntry(comp_id="world_z", edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id="world_z", edit_id="world_1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(
                comp_id="rule",
                edit_id="1",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("valid")], [int_val(1), enum_val("invalid")], [int_val(2), enum_val("invalid")]]),
            ),
            RelationEntry(
                comp_id="rule",
                edit_id="rule_flip",
                boundary_id="b0",
                spec=ExtRel(kind="ext_rel", rows=[[int_val(0), enum_val("invalid")], [int_val(1), enum_val("valid")], [int_val(2), enum_val("valid")]]),
            ),
        ],
    )
    c_world = [("1", "b0"), ("world_1", "b0")]
    c_rule = [("1", "b0"), ("rule_flip", "b0")]
    q_rule = QuestionIR(
        question_id="q_const_rule",
        org_handle=d_rule.org_id,
        baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("world_1", "b0"), ("rule_flip", "b0")],
        scope_exclusions=[],
        query=QRule(kind="rule_status", rule_comp="rule", state_ports=["z"], status_ports=["sigma"], query_state=[int_val(0)]),
        obligations_O=["assess_rule_status_at_z0"],
        contract_provenance="declared",
        inferred_respect="rule_status",
        cfs_semantics_mode="strengthened_v1",
    )
    t_id = TransportIR(
        transport_id="t_rule_id",
        src_org_id=d_rule.org_id,
        dst_org_id=d_rule.org_id,
        tau=[EditMapEntry(src_edit=e.edit_id, dst_edit=e.edit_id) for e in d_rule.edits],
        sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[AnchorMapEntry(model_comp="world_z", target_comps=["world_z"]), AnchorMapEntry(model_comp="rule", target_comps=["rule"])],
        pi=[
            PortMapEntry(target_port="z", source_ports=["z"], value_map=None, expr_map=_var_dag("z")),
            PortMapEntry(target_port="sigma", source_ports=["sigma"], value_map=None, expr_map=_var_dag("sigma")),
        ],
    )
    cand_rule = CandidateAccountIR(
        candidate_id="cand_rule",
        question_handle="q_const_rule",
        model_org=d_rule,
        transport=t_id,
        active_gamma=["world_z", "rule"],
        subnetwork_background=[],
        assembly_background=[],
        boundary_ans_ports_e=[],
        author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1",
    )
    return d_rule, q_rule, cand_rule, c_world, c_rule
