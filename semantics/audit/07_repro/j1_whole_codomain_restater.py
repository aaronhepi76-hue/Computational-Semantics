"""Judging-pass supplementary check (not part of the step-2 scripts): a whole-codomain analogue of the padded
'p because p'. One part ky on (y, d) is full at the baseline, so the answer on y is the whole codomain; the only
edit rep_k overwrites ky with y = 1. Gamma = {ky}. Also the unpadded form (ky on y alone).
Records the kernel's eval_noncircular in both modes and the enumeration under D-cur and D-proper."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402
import _nc as N  # noqa: E402
C = H.C


def ext(rows):
    return C.ExtRel(kind="ext_rel", rows=[[C.int_val(v) for v in row] for row in rows])


def make_org(org_id, prefix, padded):
    sort = C.IntRangeSort(kind="int_range", lo=0, hi=1)
    ports = ["y", "d"] if padded else ["y"]
    fp = ports
    rep_rows = [(1, dv) for dv in (0, 1)] if padded else [(1,)]
    edits = [C.EditDecl(edit_id="1", repl=[], edit_tag=C.EditIdentityTag(kind="identity")),
             C.EditDecl(edit_id="rep_k", repl=[prefix + "ky"], edit_tag=C.EditRelationReplaceTag(kind="rel_replace"))]
    rels = [C.RelationEntry(comp_id=prefix + "ky", edit_id="1", boundary_id="b0", spec=C.FullRel(kind="full_rel")),
            C.RelationEntry(comp_id=prefix + "ky", edit_id="rep_k", boundary_id="b0", spec=ext(rep_rows))]
    return C.OrganizationIR(org_id=org_id, ports=[C.PortDecl(port_id=p, sort=sort) for p in ports],
                            components=[C.CompDecl(comp_id=prefix + "ky", footprint=fp)],
                            boundaries=["b0"], identity_edit="1", edits=edits, compose_table=[], relations=rels), ports


def make_case(name, padded):
    d, ports = make_org(f"D_{name}", "", padded)
    e, _ = make_org(f"E_{name}", "k_", padded)
    q = C.QuestionIR(question_id=f"q_{name}", org_handle=d.org_id, baseline_boundary="b0",
                     contract_pairs=[("1", "b0"), ("rep_k", "b0")], scope_exclusions=[],
                     query=C.QProd(kind="production", target_ports=["y"], partition_map=None),
                     obligations_O=["explain_answer"], contract_provenance="declared", inferred_respect="production",
                     cfs_semantics_mode="strengthened_v1")
    pi = []
    for p in ports:
        bb = C.ExprBuilder()
        bb.var(p)
        pi.append(C.PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=bb.build()))
    t = C.TransportIR(transport_id=f"t_{name}", src_org_id=d.org_id, dst_org_id=e.org_id,
                      tau=[C.EditMapEntry(src_edit=i, dst_edit=i) for i in ("1", "rep_k")],
                      sigma=[C.BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
                      lam=[C.AnchorMapEntry(model_comp="k_ky", target_comps=["ky"])], pi=pi)
    cand = C.CandidateAccountIR(candidate_id=f"cand_{name}", question_handle=q.question_id, model_org=e, transport=t,
                                active_gamma=["k_ky"], subnetwork_background=[], assembly_background=[],
                                boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode="strengthened_v1")
    return H.Case(name, d, e, q, cand)


for name, padded in (("free_restater_unpadded", False), ("free_restater_padded", True)):
    case = make_case(name, padded)
    print("=" * 80)
    print(name)
    for m in (H.ModeS, H.ModeB):
        k = H.guarded(H.eval_nc, case, m)
        print(f" kernel eval_noncircular {m}: status={k.get('status')} clause={k.get('failed_clause')} "
              f"branch={k.get('branch')} clamps={k.get('clamping_comps')} warnings={k.get('warnings')} err={k.get('error')}")
        ca = H.guarded(H.check_acct, case, m)
        print(f" kernel check_account {m}:", H.six(ca) if "status" in ca else ca.get("error"))
    en = N.NC(case)
    for dfn in ("cur", "proper"):
        r = en.run(dfn)
        fr = r["factors"][0] if r["factors"] else {}
        print(f" enumeration D-{dfn}: answer={r['target_baseline_answer']} clamps={fr.get('clamp_set')} "
              f"V_aux={fr.get('V_aux')} aux_varies={fr.get('aux_port_varies')} verdict={r['predicted_strengthened_v1']}")
