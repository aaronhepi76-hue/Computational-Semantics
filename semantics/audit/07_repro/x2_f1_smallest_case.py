"""Experiment 2: (F1), the smallest failing case. Run from the repository root:
    python3 semantics/audit/07_repro/x2_f1_smallest_case.py

Reduction of P2 (counterexample k_method_X, do_z0) and P6 (counterexample k_causal_C + k_freedom_Y, identity) by
single removals, then single changes on the reduced case. (F1) is evaluated with verify_f1_portfolio only (it does not
read the question); the reduced case therefore carries a placeholder production query on its first remaining port.
"""

from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402


class Spec:
    """A reducible case: a Draft (ports, parts, edits, behaviours) plus the Gamma and sub_bg lists (D names)."""

    def __init__(self, draft, gamma, sub_bg, asm_bg=(), kind_overrides=None):
        self.draft = draft
        self.gamma = list(gamma)
        self.sub_bg = list(sub_bg)
        self.asm_bg = list(asm_bg)

    def copy(self):
        return Spec(copy.deepcopy(self.draft), self.gamma, self.sub_bg, self.asm_bg)

    def case(self):
        dr = self.draft
        query = H.ER.prod(dr.ports[0][0])
        case = H.draft_case(dr, query, self.gamma, self.sub_bg, self.asm_bg, name=dr.name)
        return case

    def f1(self, mode=H.ModeS):
        return H.kernel_f1(self.case(), mode)

    def summary(self):
        dr = self.draft
        return {"ports": [p for p, _ in dr.ports], "parts": [c for c, _ in dr.comps],
                "edits": dr.edit_ids(), "gamma": self.gamma, "sub_bg": self.sub_bg, "asm_bg": self.asm_bg}


def f1_key(res):
    if "status" not in res:
        return {"status": "ERROR", "error": res.get("error"), "traceback": res.get("traceback")}
    cex = res.get("counterexample")
    if cex is None:
        return {"status": res["status"], "counterexample": None, "details": res.get("details")}
    return {"status": res["status"], "subset_U": cex["subset_U"], "edit_id": cex["edit_id"],
            "boundary_id": cex["boundary_id"], "direction": cex["direction"],
            "z_witness": H.gv_dict(cex["z_witness"]), "details": res.get("details")}


def remove_edit(sp, edit_id):
    n = sp.copy()
    n.draft.edits = [e for e in n.draft.edits if e[0] != edit_id]
    return n


def remove_part(sp, comp):
    n = sp.copy()
    dr = n.draft
    if any(comp in (e[2] if e[1] == "rel_replace" else (e[2][0],)) for e in dr.edits):
        return None  # an edit still refers to this part
    dr.comps = [c for c in dr.comps if c[0] != comp]
    dr.base.pop(comp, None)
    n.gamma = [c for c in n.gamma if c != comp]
    n.sub_bg = [c for c in n.sub_bg if c != comp]
    return n


def remove_port(sp, port):
    n = sp.copy()
    dr = n.draft
    if any(port in fp for _, fp in dr.comps):
        return None
    dr.ports = [p for p in dr.ports if p[0] != port]
    return n


def reduce(sp, keep_edits, keep_parts, log):
    changed = True
    while changed:
        changed = False
        # (a) edits
        for e in list(sp.draft.edit_ids()):
            if e == "id" or e in keep_edits:
                continue
            cand = remove_edit(sp, e)
            r = H.guarded(cand.f1)
            log.append({"try": f"remove edit {e}", "status": r.get("status", r.get("error"))})
            if r.get("status") == "refuted":
                sp, changed = cand, True
                log[-1]["kept"] = True
                break
        if changed:
            continue
        # (b) parts
        for c, _ in list(sp.draft.comps):
            if c in keep_parts:
                continue
            cand = remove_part(sp, c)
            if cand is None:
                log.append({"try": f"remove part {c}", "status": "not attempted: an edit still refers to it"})
                continue
            r = H.guarded(cand.f1)
            log.append({"try": f"remove part {c}", "status": r.get("status", r.get("error"))})
            if r.get("status") == "refuted":
                sp, changed = cand, True
                log[-1]["kept"] = True
                break
        if changed:
            continue
        # (c) ports
        for p, _ in list(sp.draft.ports):
            cand = remove_port(sp, p)
            if cand is None:
                continue
            r = H.guarded(cand.f1)
            log.append({"try": f"remove port {p}", "status": r.get("status", r.get("error"))})
            if r.get("status") == "refuted":
                sp, changed = cand, True
                log[-1]["kept"] = True
                break
    return sp


def final_description(sp):
    dr = sp.draft
    d, e = dr.to_org("D_x", ""), dr.to_org("E_x", "k_")
    behaviours = {}
    for r in d.relations:
        sk = r.spec.kind
        if sk == "ext_rel":
            val = [[C_gv(g) for g in row] for row in r.spec.rows]
        elif sk == "sym_finite_rel":
            val = "expression DAG with %d nodes" % len(r.spec.expr.nodes)
        else:
            val = None
        behaviours[f"{r.comp_id}@{r.edit_id}"] = {"kind": sk, "value": val}
    return {"ports": [(p, s.kind) for p, s in dr.ports], "parts": {c: fp for c, fp in dr.comps},
            "edits": dr.edit_ids(), "gamma": sp.gamma, "sub_bg": sp.sub_bg, "relations_in_D": behaviours}


def C_gv(g):
    return g.value if hasattr(g, "value") else g


def run_changes(final, role_part, kind):
    """kind = 'P2' or 'P6'. role_part is the D name of the part in the role of k_z_in."""
    out = {}
    base = final.f1()
    out["start"] = f1_key(base)

    # (i) role part moved from sub_bg to asm_bg
    s = final.copy()
    s.sub_bg = [c for c in s.sub_bg if c != role_part]
    s.asm_bg = s.asm_bg + [role_part]
    out["i_to_asm_bg"] = f1_key(H.guarded(s.f1))
    # (ii) into Gamma
    s = final.copy()
    s.sub_bg = [c for c in s.sub_bg if c != role_part]
    s.gamma = s.gamma + [role_part]
    out["ii_into_gamma"] = f1_key(H.guarded(s.f1))
    # (iii) removed from sub_bg, kept in E in no list
    s = final.copy()
    s.sub_bg = [c for c in s.sub_bg if c != role_part]
    r = f1_key(H.guarded(s.f1))
    # the same case through check_account, to see whether a component in no list is accepted at all
    ca = H.guarded(H.check_acct, s.case(), H.ModeS)
    r["check_account_with_part_in_no_list"] = ca if "error" in ca else H.six(ca)
    if "error" in ca:
        r["check_account_with_part_in_no_list"] = {"error": ca["error"]}
    out["iii_in_no_list"] = r
    if kind == "P2":
        # (iv) do_z0 removed from the contract and the organisations
        s = remove_edit(final, "do_z0")
        out["iv_do_z0_removed"] = f1_key(H.guarded(s.f1))
        # (v) relation of z_in under do_z0 replaced by full_rel in D and E
        # (v-a) the edit keeps its port_set tag; only the stored relation is replaced
        case = final.case()
        d, e = case.d, case.e

        def swap(org, prefix):
            rels = []
            for r_ in org.relations:
                if r_.comp_id == prefix + "z_in" and r_.edit_id == "do_z0":
                    r_ = r_.model_copy(update={"spec": H.C.FullRel(kind="full_rel")})
                rels.append(r_)
            return org.model_copy(update={"relations": rels})
        va = H.Case("v-a", swap(d, ""), swap(e, "k_"), case.q, case.cand)
        out["v_a_full_rel_keep_port_set_tag"] = f1_key(H.guarded(H.kernel_f1, va))
        # (v-b) the edit becomes a plain relation replacement whose new relation is full_rel
        s = final.copy()
        s.draft.edits = [(eid, "rel_replace", {"z_in": H.ER.R_full()}) if eid == "do_z0" else (eid, k, sp_)
                         for (eid, k, sp_) in s.draft.edits]
        out["v_b_full_rel_as_rel_replace_edit"] = f1_key(H.guarded(s.f1))
    else:
        out["iv_do_z0_removed"] = {"note": "not applicable: P6 has no do_z0 and its counterexample edit is the identity; "
                                           "the reduction already removed every other edit"}
        s = final.copy()
        s.draft.base[role_part] = H.ER.R_full()
        out["v_omega_P_full_rel_at_identity"] = f1_key(H.guarded(s.f1))
    out["vi_strict_baseline"] = f1_key(H.guarded(final.f1, H.ModeB))
    return out


def run_one(label, cell, gamma_keep, role_part, kind):
    case, built = H.probe_case(cell)
    draft = built["draft"]
    gamma = [c[2:] for c in case.cand.active_gamma]
    sub_bg = [c[2:] for c in case.cand.subnetwork_background]
    sp = Spec(copy.deepcopy(draft), gamma, sub_bg)
    start = sp.f1()
    rec = {"start": f1_key(start), "start_structure": sp.summary()}
    print("=" * 100)
    print(label, "start:", json.dumps({k: v for k, v in rec["start"].items() if k != "details"}))
    log = []
    keep_edits = {"do_z0"} if kind == "P2" else set()
    keep_parts = set(gamma_keep) | {role_part}
    final = reduce(sp, keep_edits, keep_parts, log)
    rec["reduction_log"] = log
    rec["kept_removals_in_order"] = [x["try"] for x in log if x.get("kept")]
    rec["final_structure"] = final.summary()
    rec["final_description"] = final_description(final)
    print("kept removals in order:", rec["kept_removals_in_order"])
    print("n tries:", len(log), " final structure:", json.dumps(rec["final_structure"]))
    print("final relations (D):", json.dumps(rec["final_description"]["relations_in_D"]))
    rec["changes"] = run_changes(final, role_part, kind)
    for k, v in rec["changes"].items():
        vv = {kk: vi for kk, vi in v.items() if kk != "details"}
        print(f"  {k}: {json.dumps(vv)}")
    return rec


def main():
    res = {}
    res["P2"] = run_one("P2 Q1-S-kimi-k3.1-pro-3", "Q1-S-kimi-k3.1-pro-3", ["method_X"], "z_in", "P2")
    res["P6"] = run_one("P6 Q3-G-kimi-k3-3", "Q3-G-kimi-k3-3", ["causal_C", "freedom_Y"], "omega_P", "P6")
    H.write_json("x2_f1_smallest_case", res)


if __name__ == "__main__":
    main()
