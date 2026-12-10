"""Experiment 4: does every part become a clamp exactly when the baseline answer is the whole codomain?
Run from the repository root: python3 semantics/audit/07_repro/x4_whole_codomain.py

Five mirror cases V1..V5 (ports u, m, y; parts cu, cf, ch; edit rep_f replaces cf by m = 1; contract {(1,b0),(rep_f,b0)};
Gamma = {cu, cf, ch}; no background). Only the port domain and the baseline relation of cu vary.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402
import _nc as N  # noqa: E402
from x3_clamp_case_by_case import logging_finite  # noqa: E402

C = H.C

VARIANTS = {
    "V1": dict(hi=1, cu=[0]),
    "V2": dict(hi=1, cu=[0, 1]),
    "V3": dict(hi=1, cu=[1]),
    "V4": dict(hi=2, cu=[0, 1]),
    "V5": dict(hi=2, cu=[0, 1, 2]),
}


def ext(rows):
    return C.ExtRel(kind="ext_rel", rows=[[C.int_val(v) for v in row] for row in rows])


def make_org(org_id, prefix, hi, cu_vals):
    sort = C.IntRangeSort(kind="int_range", lo=0, hi=hi)
    dom = list(range(hi + 1))
    eq = [(v, v) for v in dom]
    rep = [(v, 1) for v in dom]
    edits = [C.EditDecl(edit_id="1", repl=[], edit_tag=C.EditIdentityTag(kind="identity")),
             C.EditDecl(edit_id="rep_f", repl=[prefix + "cf"], edit_tag=C.EditRelationReplaceTag(kind="rel_replace"))]
    rels = [C.RelationEntry(comp_id=prefix + "cu", edit_id="1", boundary_id="b0", spec=ext([(v,) for v in cu_vals])),
            C.RelationEntry(comp_id=prefix + "cf", edit_id="1", boundary_id="b0", spec=ext(eq)),
            C.RelationEntry(comp_id=prefix + "ch", edit_id="1", boundary_id="b0", spec=ext(eq)),
            C.RelationEntry(comp_id=prefix + "cf", edit_id="rep_f", boundary_id="b0", spec=ext(rep))]
    return C.OrganizationIR(
        org_id=org_id, ports=[C.PortDecl(port_id=p, sort=sort) for p in ("u", "m", "y")],
        components=[C.CompDecl(comp_id=prefix + "cu", footprint=["u"]), C.CompDecl(comp_id=prefix + "cf", footprint=["u", "m"]),
                    C.CompDecl(comp_id=prefix + "ch", footprint=["m", "y"])],
        boundaries=["b0"], identity_edit="1", edits=edits, compose_table=[], relations=rels)


def make_case(name, hi, cu_vals):
    d = make_org(f"D_{name}", "", hi, cu_vals)
    e = make_org(f"E_{name}", "k_", hi, cu_vals)
    q = C.QuestionIR(question_id=f"q_{name}", org_handle=d.org_id, baseline_boundary="b0",
                     contract_pairs=[("1", "b0"), ("rep_f", "b0")], scope_exclusions=[],
                     query=C.QProd(kind="production", target_ports=["y"], partition_map=None),
                     obligations_O=["explain_answer"], contract_provenance="declared", inferred_respect="production",
                     cfs_semantics_mode="strengthened_v1")
    b = C.ExprBuilder
    pi = []
    for p in ("u", "m", "y"):
        bb = b()
        bb.var(p)
        pi.append(C.PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=bb.build()))
    t = C.TransportIR(transport_id=f"t_{name}", src_org_id=d.org_id, dst_org_id=e.org_id,
                      tau=[C.EditMapEntry(src_edit=i, dst_edit=i) for i in ("1", "rep_f")],
                      sigma=[C.BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
                      lam=[C.AnchorMapEntry(model_comp="k_" + c, target_comps=[c]) for c in ("cu", "cf", "ch")], pi=pi)
    cand = C.CandidateAccountIR(candidate_id=f"cand_{name}", question_handle=q.question_id, model_org=e, transport=t,
                                active_gamma=["k_cu", "k_cf", "k_ch"], subnetwork_background=[], assembly_background=[],
                                boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode="strengthened_v1")
    return H.Case(name, d, e, q, cand)


def main():
    res = {}
    for name, cfg in VARIANTS.items():
        case = make_case(name, cfg["hi"], cfg["cu"])
        en = N.NC(case)
        er = en.run("cur")
        base = [list(t) for t in sorted(en.target_answer("1", "b0"))]
        codomain = [list(t) for t in en.codomain()]
        rec = {"config": cfg, "baseline_answer_D": base, "codomain_of_y": codomain,
               "baseline_is_whole_codomain": base == codomain,
               "answer_on_D_at_rep_f": [list(t) for t in sorted(en.target_answer("rep_f", "b0"))]}
        rec["kernel_nc"] = {}
        logs = {}
        for m in (H.ModeS, H.ModeB):
            logs[m] = []
            with logging_finite(logs[m]):
                rec["kernel_nc"][m] = H.guarded(H.eval_nc, case, m)
        rec["finite_closure_log"] = logs
        # a certified verdict carries no clamping_comps; the finite-path closure log gives the clamp queries
        rec["kernel_clamp_list_from_closure_log(strengthened_v1)"] = sorted({x["k"] for x in logs[H.ModeS]
                                                                           if x["event"] == "clamp_query" and x["result"]})
        rec["n_clamp_queries_in_closure_log(strengthened_v1)"] = sum(1 for x in logs[H.ModeS] if x["event"] == "clamp_query")
        rec["kernel_clamp_list_strengthened_v1"] = rec["kernel_nc"][H.ModeS].get("clamping_comps")
        rec["check_account"] = {}
        for m in (H.ModeS, H.ModeB):
            ca = H.guarded(H.check_acct, case, m)
            rec["check_account"][m] = ca if "error" in ca else {**H.six(ca), "counterexample": ca.get("counterexample")}
        rec["enumeration"] = er
        rec["enumeration_clamp_list"] = er["factors"][0]["clamp_set"]
        rec["clamp_lists_equal(kernel, enumeration)"] = rec["kernel_clamp_list_from_closure_log(strengthened_v1)"] == er["factors"][0]["clamp_set"]
        res[name] = rec
        print("=" * 100)
        print(name, cfg)
        print(" baseline answer on D:", base, "| codomain:", codomain, "| whole codomain:", rec["baseline_is_whole_codomain"],
              "| answer at rep_f on D:", rec["answer_on_D_at_rep_f"])
        for m in (H.ModeS, H.ModeB):
            k = rec["kernel_nc"][m]
            print(f" eval_noncircular {m}: status={k.get('status')} clause={k.get('failed_clause')} branch={k.get('branch')} "
                  f"clamps={k.get('clamping_comps')} warnings={k.get('warnings')}")
            print(f"    reason: {k.get('reason')}")
        for m in (H.ModeS, H.ModeB):
            ca = rec["check_account"][m]
            print(f" check_account {m}:", json.dumps(H.six(ca) if "status" in ca else ca))
        print(" kernel clamp list (verdict field):", rec["kernel_clamp_list_strengthened_v1"], "| from closure log:",
              rec["kernel_clamp_list_from_closure_log(strengthened_v1)"], f"({rec['n_clamp_queries_in_closure_log(strengthened_v1)']} clamp queries)", "| enumeration clamp list:", rec["enumeration_clamp_list"],
              "| equal:", rec["clamp_lists_equal(kernel, enumeration)"])
        for cd in er["factors"][0]["clamps_detail"]:
            print(f"    clamp query {cd['k']}: answer={cd['answer_of_model']} is_clamp={cd['is_clamp']}")
        for pr in er["factors"][0]["pairs"]:
            if pr.get("skipped"):
                print(f"    pair {pr['pair']}: skipped ({pr['skipped']})")
            else:
                print(f"    pair {pr['pair']}: edited={pr['answer_under_factor_restricted_edit']['answer']} "
                      f"unedited={pr['answer_of_unedited_model_at_boundary']['answer']} differ={pr['answers_differ']} "
                      f"touches_only_clamps={pr['touches_only_clamps']} variation={pr['counts_as_variation']} NC3={pr['counts_as_NC3_witness']}")
        fr = er["factors"][0]
        print(f"    aux ports: {fr['aux_port_values_across_C']} varies={fr['aux_port_varies']}")
        print("    enumeration verdicts: strengthened_v1", er["predicted_strengthened_v1"],
              "| strict", {k: v for k, v in er["predicted_strict_baseline"].items() if k in ("status", "clause", "warnings")})
    H.write_json("x4_whole_codomain", res)
    print("=" * 100)
    print("SUMMARY (values only)")
    for name, r in res.items():
        k1, k2 = r["kernel_nc"][H.ModeS], r["kernel_nc"][H.ModeB]
        print(f"{name}: baseline={r['baseline_answer_D']} whole={r['baseline_is_whole_codomain']} clamps={r['kernel_clamp_list_from_closure_log(strengthened_v1)']} "
              f"strengthened_v1={k1.get('status')}/{k1.get('failed_clause')}/{k1.get('branch')} "
              f"strict={k2.get('status')}/{k2.get('failed_clause')} warnings={k2.get('warnings')}")


if __name__ == "__main__":
    main()
