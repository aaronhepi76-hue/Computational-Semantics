"""The constructed case of Experiment 2 (also the start point of Experiment 4), built from public fable_harness.ir classes.

Ports u, m, y, w, v (int_range [0, 1]); components cu(u), cf(u, m), ch(m, y), cw(m, w), cv(w, v);
edits set_u1 (port_set on u, assigned cu), rep_f (relation replacement of cf), del_w (deletion of cw).
D uses no prefix, E mirrors D with the prefix k_.
"""

from __future__ import annotations

import _common as C

PORTS = ["u", "m", "y", "w", "v"]
COMPS = [("cu", ["u"]), ("cf", ["u", "m"]), ("ch", ["m", "y"]), ("cw", ["m", "w"]), ("cv", ["w", "v"])]
EQ = [(0, 0), (1, 1)]
BASE_ROWS = {"cu": [(0,)], "cf": EQ, "ch": EQ, "cw": EQ, "cv": EQ}
REP_F_ROWS = [(0, 1), (1, 1)]
ALL_PAIRS = [("1", "b0"), ("set_u1", "b0"), ("rep_f", "b0"), ("del_w", "b0")]


def _ext(rows):
    return C.ExtRel(kind="ext_rel", rows=[[C.int_val(v) for v in row] for row in rows])


def _full():
    return C.FullRel(kind="full_rel")


def _var(port):
    b = C.ExprBuilder()
    b.var(port)
    return b.build()


def make_org(org_id, prefix, unconstrained=(), rep_f_full=False):
    sort = C.IntRangeSort(kind="int_range", lo=0, hi=1)
    edits = [
        C.EditDecl(edit_id="1", repl=[], edit_tag=C.EditIdentityTag(kind="identity")),
        C.EditDecl(edit_id="set_u1", repl=[prefix + "cu"],
                   edit_tag=C.EditPortSetTag(kind="port_set", port_id="u", assigned_comp_id=prefix + "cu",
                                             target_values=[C.int_val(1)])),
        C.EditDecl(edit_id="rep_f", repl=[prefix + "cf"], edit_tag=C.EditRelationReplaceTag(kind="rel_replace")),
        C.EditDecl(edit_id="del_w", repl=[prefix + "cw"],
                   edit_tag=C.EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=[prefix + "cw"])),
    ]
    rels = []
    for c, _ in COMPS:
        spec = _full() if c in unconstrained else _ext(BASE_ROWS[c])
        rels.append(C.RelationEntry(comp_id=prefix + c, edit_id="1", boundary_id="b0", spec=spec))
    rels.append(C.RelationEntry(comp_id=prefix + "cu", edit_id="set_u1", boundary_id="b0", spec=_ext([(1,)])))
    rels.append(C.RelationEntry(comp_id=prefix + "cf", edit_id="rep_f", boundary_id="b0",
                                spec=_full() if rep_f_full else _ext(REP_F_ROWS)))
    return C.OrganizationIR(
        org_id=org_id,
        ports=[C.PortDecl(port_id=p, sort=sort) for p in PORTS],
        components=[C.CompDecl(comp_id=prefix + c, footprint=list(fp)) for c, fp in COMPS],
        boundaries=["b0"], identity_edit="1", edits=edits, compose_table=[], relations=rels)


def make_case(name, *, unconstrained=(), rep_f_full=False, gamma=("cf", "ch", "cw", "cv"), sub_bg=("cu",),
              pairs=None, scope_exclusions=None, omit_scope_exclusions_field=False, omit_obligations_field=False,
              query_ports=("y",)):
    d = make_org(f"D_{name}", "", unconstrained, rep_f_full)
    e = make_org(f"E_{name}", "k_", unconstrained, rep_f_full)
    ids = ["1", "set_u1", "rep_f", "del_w"]
    pairs = list(pairs) if pairs is not None else list(ALL_PAIRS)
    kwargs = dict(
        question_id=f"q_{name}", org_handle=d.org_id, baseline_boundary="b0", contract_pairs=pairs,
        query=C.QProd(kind="production", target_ports=list(query_ports), partition_map=None),
        contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1")
    if not omit_scope_exclusions_field:
        kwargs["scope_exclusions"] = list(scope_exclusions or [])
    if not omit_obligations_field:
        kwargs["obligations_O"] = ["explain_answer"]
    question = C.QuestionIR(**kwargs)
    transport = C.TransportIR(
        transport_id=f"t_{name}", src_org_id=d.org_id, dst_org_id=e.org_id,
        tau=[C.EditMapEntry(src_edit=i, dst_edit=i) for i in ids],
        sigma=[C.BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
        lam=[C.AnchorMapEntry(model_comp="k_" + c, target_comps=[c]) for c, _ in COMPS],
        pi=[C.PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=_var(p)) for p in PORTS])
    cand = C.CandidateAccountIR(
        candidate_id=f"cand_{name}", question_handle=question.question_id, model_org=e, transport=transport,
        active_gamma=["k_" + c for c in gamma], subnetwork_background=["k_" + c for c in sub_bg],
        assembly_background=[], boundary_ans_ports_e=[], author_boundary_tag="inside_beta",
        cfs_semantics_mode="strengthened_v1")
    return d, e, question, cand
