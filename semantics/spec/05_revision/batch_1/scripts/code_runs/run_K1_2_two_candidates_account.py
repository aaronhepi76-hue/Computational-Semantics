"""K1.2: A-02 case 2, two candidates on the same target through check_account, both modes.

LLM-assisted. Target D: port u in {0,1}, component j with relation {0} at the identity
and at set0 (set u to 0). Candidate E_bg: port w, component k with {0,1} at the identity
and {0} at set0, plus subnetwork background kbg {0}. Candidate E_nb: port w, component k2
with {0} at both edits, no background. Same anchor {j}, same pi, same contract
{(1,b0), (set0,b0)}, same question (production on u). Mirrors case_derivation2 of
semantics/audit/12_later_text_audit/scripts/scratch_audit_A/audit_a_cases.py.
"""
import cr_common  # noqa: F401
from cr_common import MODES, show_verdict

from fable_harness.ir import (
    AnchorMapEntry, BoundaryMapEntry, CandidateAccountIR, CompDecl, EditDecl, EditIdentityTag,
    EditMapEntry, EditPortSetTag, ExtRel, IntRangeSort, OrganizationIR, PortDecl, PortMapEntry,
    QProd, QuestionIR, RelationEntry, TransportIR, int_val,
)
from fable_harness.ir.builders import ExprBuilder
from fable_harness.kernel import check_account, validate_static_and_algebra

bs = IntRangeSort(kind="int_range", lo=0, hi=1)


def var_dag(p):
    b = ExprBuilder()
    b.var(p)
    return b.build()


def rel(rows):
    return ExtRel(kind="ext_rel", rows=[[int_val(r)] for r in rows])


def org(org_id, port, comps, set_comp):
    """comps: list of (comp_id, identity_rows, set0_rows or None). set0 replaces set_comp."""
    rels = []
    for c, idr, s0 in comps:
        rels.append(RelationEntry(comp_id=c, edit_id="1", boundary_id="b0", spec=rel(idr)))
        if s0 is not None:
            rels.append(RelationEntry(comp_id=c, edit_id="set0", boundary_id="b0", spec=rel(s0)))
    return OrganizationIR(
        org_id=org_id,
        ports=[PortDecl(port_id=port, sort=bs)],
        components=[CompDecl(comp_id=c, footprint=[port]) for c, _, _ in comps],
        boundaries=["b0"],
        identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set0", repl=[set_comp],
                     edit_tag=EditPortSetTag(kind="port_set", port_id=port, assigned_comp_id=set_comp,
                                             target_values=[int_val(0)])),
        ],
        compose_table=[],
        relations=rels,
    )


def build(mode):
    d = org("D_k12", "u", [("j", [0], [0])], "j")
    e_bg = org("E_k12_bg", "w", [("k", [0, 1], [0]), ("kbg", [0], None)], "k")
    e_nb = org("E_k12_nb", "w", [("k2", [0], [0])], "k2")
    q = QuestionIR(
        question_id="q_k12", org_handle=d.org_id, baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set0", "b0")], scope_exclusions=[],
        query=QProd(kind="production", target_ports=["u"], partition_map=None),
        obligations_O=[], contract_provenance="declared", inferred_respect="production",
        cfs_semantics_mode=mode,
    )

    def t(tid, e, k):
        return TransportIR(
            transport_id=tid, src_org_id=d.org_id, dst_org_id=e.org_id,
            tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="set0", dst_edit="set0")],
            sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
            lam=[AnchorMapEntry(model_comp=k, target_comps=["j"])],
            pi=[PortMapEntry(target_port="w", source_ports=["u"], value_map=None, expr_map=var_dag("u"))],
        )

    c_bg = CandidateAccountIR(
        candidate_id="cand_bg", question_handle="q_k12", model_org=e_bg, transport=t("t_bg", e_bg, "k"),
        active_gamma=["k"], subnetwork_background=["kbg"], assembly_background=[],
        boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode=mode)
    c_nb = CandidateAccountIR(
        candidate_id="cand_nb", question_handle="q_k12", model_org=e_nb, transport=t("t_nb", e_nb, "k2"),
        active_gamma=["k2"], subnetwork_background=[], assembly_background=[],
        boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode=mode)
    return d, q, [("candidate WITH background (k, kbg)", e_bg, c_bg), ("candidate WITHOUT background (k2)", e_nb, c_nb)]


def run_literal():
  for mode in MODES:
    print(f"\n=== LITERAL case (audit case 2, one port per side), mode {mode} ===")
    d, q, cands = build(mode)
    co_d = validate_static_and_algebra(d)
    for name, e, c in cands:
        print(f" -- {name}")
        co_e = validate_static_and_algebra(e)
        v = check_account(co_d, co_e, q, c, cfs_semantics_mode=mode)
        show_verdict(v, f"{mode} {c.candidate_id}")


# ---------------------------------------------------------------------------
# Variant with an input component, added because the literal case cannot be certified for a reason
# that has nothing to do with background: the answer never moves, so non-circularity fails (NC-2b / NC-3).
# Target D: x in {0,1} (input component jx, full), u in {0,1,2}, component j on (x,u) with u = x.
# Edit set_x1 sets x to 1 (replaces jx). Query: production on u. Baseline answer {0,1} is a strict subset
# of the codomain, so the NC-F whole-codomain case does not arise.
# Candidate WITH background: kx on xe (full); k on (xe,w) full (6 rows); subnetwork background kbg on (xe,w)
# with w = xe. k alone is NOT j's relation; k joined with kbg is.
# Candidate WITHOUT: kx2 full; k2 on (xe,w) with w = xe.
# ---------------------------------------------------------------------------
s2 = IntRangeSort(kind="int_range", lo=0, hi=2)


def rel2(rows):
    return ExtRel(kind="ext_rel", rows=[[int_val(a), int_val(b)] for a, b in rows])


def rel1(rows):
    return ExtRel(kind="ext_rel", rows=[[int_val(a)] for a in rows])


ID2 = [(0, 0), (1, 1)]
FULL6 = [(a, b) for a in (0, 1) for b in (0, 1, 2)]


def org2(org_id, xp, up, inp, mid, mid_rows, bg=None):
    comps = [CompDecl(comp_id=inp, footprint=[xp]), CompDecl(comp_id=mid, footprint=[xp, up])]
    rels = [
        RelationEntry(comp_id=inp, edit_id="1", boundary_id="b0", spec=rel1([0, 1])),
        RelationEntry(comp_id=inp, edit_id="set_x1", boundary_id="b0", spec=rel1([1])),
        RelationEntry(comp_id=mid, edit_id="1", boundary_id="b0", spec=rel2(mid_rows)),
    ]
    if bg:
        comps.append(CompDecl(comp_id=bg, footprint=[xp, up]))
        rels.append(RelationEntry(comp_id=bg, edit_id="1", boundary_id="b0", spec=rel2(ID2)))
    return OrganizationIR(
        org_id=org_id,
        ports=[PortDecl(port_id=xp, sort=IntRangeSort(kind="int_range", lo=0, hi=1)), PortDecl(port_id=up, sort=s2)],
        components=comps, boundaries=["b0"], identity_edit="1",
        edits=[
            EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
            EditDecl(edit_id="set_x1", repl=[inp],
                     edit_tag=EditPortSetTag(kind="port_set", port_id=xp, assigned_comp_id=inp,
                                             target_values=[int_val(1)])),
        ],
        compose_table=[], relations=rels)


def build_input_variant(mode):
    d = org2("D_k12i", "x", "u", "jx", "j", ID2)
    e_bg = org2("E_k12i_bg", "xe", "w", "kx", "k", FULL6, bg="kbg")
    e_nb = org2("E_k12i_nb", "xe", "w", "kx2", "k2", ID2)
    q = QuestionIR(
        question_id="q_k12i", org_handle=d.org_id, baseline_boundary="b0",
        contract_pairs=[("1", "b0"), ("set_x1", "b0")], scope_exclusions=[],
        query=QProd(kind="production", target_ports=["u"], partition_map=None),
        obligations_O=[], contract_provenance="declared", inferred_respect="production",
        cfs_semantics_mode=mode)

    def t(tid, e, kin, kmid):
        return TransportIR(
            transport_id=tid, src_org_id=d.org_id, dst_org_id=e.org_id,
            tau=[EditMapEntry(src_edit="1", dst_edit="1"), EditMapEntry(src_edit="set_x1", dst_edit="set_x1")],
            sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
            lam=[AnchorMapEntry(model_comp=kin, target_comps=["jx"]), AnchorMapEntry(model_comp=kmid, target_comps=["j"])],
            pi=[PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=var_dag("x")),
                PortMapEntry(target_port="w", source_ports=["u"], value_map=None, expr_map=var_dag("u"))])

    c_bg = CandidateAccountIR(
        candidate_id="cand_bg_i", question_handle="q_k12i", model_org=e_bg, transport=t("t_bg_i", e_bg, "kx", "k"),
        active_gamma=["kx", "k"], subnetwork_background=["kbg"], assembly_background=[],
        boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode=mode)
    c_nb = CandidateAccountIR(
        candidate_id="cand_nb_i", question_handle="q_k12i", model_org=e_nb, transport=t("t_nb_i", e_nb, "kx2", "k2"),
        active_gamma=["kx2", "k2"], subnetwork_background=[], assembly_background=[],
        boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode=mode)
    return d, q, [("candidate WITH background (kx, k, kbg)", e_bg, c_bg), ("candidate WITHOUT background (kx2, k2)", e_nb, c_nb)]


def run_variant():
  for mode in MODES:
    print(f"\n=== INPUT-COMPONENT VARIANT, mode {mode} ===")
    d, q, cands = build_input_variant(mode)
    co_d = validate_static_and_algebra(d)
    for name, e, c in cands:
        print(f" -- {name}")
        co_e = validate_static_and_algebra(e)
        v = check_account(co_d, co_e, q, c, cfs_semantics_mode=mode)
        show_verdict(v, f"{mode} {c.candidate_id}")


run_literal()
run_variant()
