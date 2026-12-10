"""Experiment 1: (F1) case by case. Run from the repository root: python3 semantics/audit/07_repro/x1_f1_case_by_case.py

For each case: kernel (F1) verdict and counterexample; independent enumeration of L1, L2, R1, R2-direct, R2-chain,
R2-all at the counterexample; the three re-runs of verify_f1_portfolio; and for passing cases the step-3 listing for
every (U, a) with |U| <= 2. The enumeration does not call any kernel function that decides (F1).
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402

FAIL_CASES = ["Q1-S-kimi-k3.1-pro-3", "Q2-G-deepseek-v4-pro:0813-3", "Q3-G-kimi-k3-3"]
PASS_CASES = ["Q1-S-glm-5.3-flash-2", "Q2-G-mimo-v2.6-flash-3", "Q3-G-glm-5.3-flash-1"]


def all_cases():
    out = []
    for cell in FAIL_CASES:
        out.append((cell, H.probe_case(cell)[0]))
    out.append(("E2-main 2a", H.e2_case("m", "2a")))
    out.append(("E2-main 2d", H.e2_case("m", "2d")))
    for lab in ("3A-1", "3A-2", "3B-1", "3B-2"):
        dr, qy, act, bg = H.case_3x(lab)
        out.append((lab, H.draft_case(dr, qy, act, bg, name=lab)))
    return out


def sets_at(case, U, a, b):
    """Independent enumeration at (U, a, b). Returns dict of projected sets over V_U."""
    cand, d, e = case.cand, case.d, case.e
    sub_bg = list(cand.subnetwork_background)
    asm_bg = list(cand.assembly_background)
    ports = H.v_of(e, U)                     # V_U (pi is the identity on every case here)
    lamU = H.lam_of(cand, U)
    assert H.v_of(d, lamU) == ports, "lam(U) footprints differ from V_U"
    direct = H.direct_bg(e, U, sub_bg)
    chain = H.chain_bg(e, U, sub_bg)
    chain_twins = H.lam_of(cand, chain)
    out = {"V_U": ports, "lam_U": lamU, "R2_direct_parts": direct, "R2_chain_parts": chain,
           "R2_chain_twins": chain_twins}
    out["L1"] = H.proj(H.solve(d, lamU, a, b, ports), ports)
    out["L2"] = H.proj(H.solve(d, lamU + chain_twins, a, b, ports), ports)
    out["R1"] = H.proj(H.solve(e, U, a, b, ports), ports)
    out["R2_direct"] = H.proj(H.solve(e, U + direct, a, b, ports), ports)
    out["R2_chain"] = H.proj(H.solve(e, U + chain, a, b, ports), ports)
    out["R2_all"] = H.proj(H.solve(e, U + sub_bg + asm_bg, a, b, ports), ports)
    non_full = {}
    for c in chain:
        non_full[c] = H.spec_kind(e, c, a, b)
    out["R2_chain_effective_kinds"] = non_full
    out["R2_chain_not_full_rel"] = [c for c, k in non_full.items() if k != "full_rel"]
    out["R2_direct_not_full_rel"] = [c for c in direct if non_full.get(c, H.spec_kind(e, c, a, b)) != "full_rel"]
    return out


def compare(x, y):
    return {"equal": x == y, "x_minus_y": H.sset(x - y), "y_minus_x": H.sset(y - x)}


def comparisons(s):
    return {"(L1,R1)": compare(s["L1"], s["R1"]),
            "(L1,R2-direct)": compare(s["L1"], s["R2_direct"]),
            "(L1,R2-chain)": compare(s["L1"], s["R2_chain"]),
            "(L1,R2-all)": compare(s["L1"], s["R2_all"]),
            "(L2,R2-chain)": compare(s["L2"], s["R2_chain"]),
            "(R2-direct,R2-chain)": compare(s["R2_direct"], s["R2_chain"])}


def jsonable_sets(s):
    r = dict(s)
    for k in ("L1", "L2", "R1", "R2_direct", "R2_chain", "R2_all"):
        r[k] = H.sset(s[k])
    return r


def fkey(res):
    cex = res["counterexample"]
    if cex is None:
        return {"status": res["status"], "counterexample": None}
    return {"status": res["status"], "subset_U": cex["subset_U"], "raw_subset": cex["raw_subset"],
            "edit_id": cex["edit_id"], "boundary_id": cex["boundary_id"], "direction": cex["direction"],
            "y_witness": H.gv_dict(cex["y_witness"]), "z_witness": H.gv_dict(cex["z_witness"])}


def independent_sweep(case, maxU=None):
    """For every nonempty U subset of Gamma and every contract pair: L1 vs R2-chain, both directions.
    Records counts per (U, a) (set contents only for the first 6 unequal rows, to keep the file small)."""
    gamma = list(case.cand.active_gamma)
    n = 0
    n_direct_chain = 0
    diffs = []
    size_max = len(gamma) if maxU is None else maxU
    for r in range(1, size_max + 1):
        for U in itertools.combinations(gamma, r):
            for (a, b) in case.q.contract_pairs:
                s = sets_at(case, list(U), a, b)
                n += 1
                if s["R2_direct"] != s["R2_chain"]:
                    n_direct_chain += 1
                if s["L1"] != s["R2_chain"]:
                    row = {"U": list(U), "edit": a, "n_forward_violators(L1-R2chain)": len(s["L1"] - s["R2_chain"]),
                           "n_backward_violators(R2chain-L1)": len(s["R2_chain"] - s["L1"]),
                           "not_full_rel_joined": s["R2_chain_not_full_rel"]}
                    if len(diffs) < 6:
                        row["forward_violators"] = H.sset(s["L1"] - s["R2_chain"])[:40]
                    diffs.append(row)
    return {"n_checked": n, "n_unequal": len(diffs),
            "n_pairs_where_R2_direct_projection_differs_from_R2_chain": n_direct_chain,
            "min_size_of_unequal_U": min((len(x["U"]) for x in diffs), default=None),
            "n_unequal_by_size_of_U": {str(k): sum(1 for x in diffs if len(x["U"]) == k) for k in range(1, len(gamma) + 1)},
            "unequal": diffs}


def parts_non_full_at_any_pair(case, bg):
    out = []
    for c in bg:
        if any(H.spec_kind(case.e, c, a, b) != "full_rel" for (a, b) in case.q.contract_pairs):
            out.append(c)
    return out


def main():
    res = {}
    print("kernel versions are not recorded; mode strengthened_v1 unless stated")
    for name, case in all_cases():
        rec = {"gamma": list(case.cand.active_gamma), "sub_bg": list(case.cand.subnetwork_background),
               "asm_bg": list(case.cand.assembly_background)}
        k = H.guarded(H.kernel_f1, case)
        rec["kernel_f1_strengthened_v1_full"] = k
        print("=" * 100)
        print(name, "gamma", rec["gamma"], "sub_bg", rec["sub_bg"])
        if "error" in k:
            print("ERROR", k["error"])
            res[name] = rec
            continue
        rec["kernel_f1_strengthened_v1"] = fkey(k)
        print("kernel F1 (strengthened_v1):", json.dumps(rec["kernel_f1_strengthened_v1"]))
        print("details:", json.dumps(k["details"])[:600])
        cex = k["counterexample"]
        if cex is not None and cex.get("kind") == "f1_counterexample":
            U, a, b = list(cex["raw_subset"]), cex["edit_id"], cex["boundary_id"]
            s = sets_at(case, U, a, b)
            cmp_ = comparisons(s)
            zw = H.gv_dict(cex["z_witness"])
            zt = tuple(zw[p] for p in s["V_U"])
            rec["independent_at_counterexample"] = {"U": U, "edit": a, "boundary": b, "sets": jsonable_sets(s),
                                                    "comparisons": cmp_,
                                                    "kernel_z_witness_over_V_U": list(zt),
                                                    "z_witness_in_L1": zt in s["L1"],
                                                    "z_witness_in_R2_chain": zt in s["R2_chain"],
                                                    "z_witness_in_R1": zt in s["R1"]}
            print("U", U, "edit", a, "V_U", s["V_U"])
            print("R2-direct parts:", s["R2_direct_parts"], "R2-chain parts:", s["R2_chain_parts"])
            print("effective kinds of chain parts:", s["R2_chain_effective_kinds"])
            for kk in ("L1", "L2", "R1", "R2_direct", "R2_chain", "R2_all"):
                print(f"  {kk}: {H.sset(s[kk])}")
            for kk, v in cmp_.items():
                print(f"  {kk}: equal={v['equal']} first-minus-second={v['x_minus_y']} second-minus-first={v['y_minus_x']}")
            print("  kernel z_witness over V_U:", zt, "in L1:", zt in s["L1"], "in R2-chain:", zt in s["R2_chain"])
            # step 4 re-runs
            not_full = s["R2_chain_not_full_rel"]
            gamma = list(case.cand.active_gamma)
            sub_bg = list(case.cand.subnetwork_background)
            runs = {}
            runs["i_all_sub_bg_to_asm_bg"] = H.guarded(H.kernel_f1, case, H.ModeS, gamma, [])
            runs["ii_not_full_rel_into_gamma"] = H.guarded(
                H.kernel_f1, case, H.ModeS, gamma + [c for c in not_full if c not in gamma],
                [c for c in sub_bg if c not in not_full])
            runs["iii_strict_baseline"] = H.guarded(H.kernel_f1, case, H.ModeB)
            # EXTRA (not in the hand-off): move every sub_bg part that is non-full_rel at ANY contract pair into Gamma
            allpairs = parts_non_full_at_any_pair(case, sub_bg)
            rec["extra_parts_non_full_rel_at_some_pair"] = allpairs
            runs["extra_ii_all_pairs_not_full_rel_into_gamma"] = H.guarded(
                H.kernel_f1, case, H.ModeS, gamma + [c for c in allpairs if c not in gamma],
                [c for c in sub_bg if c not in allpairs])
            rec["step4_parts_moved_into_gamma_in_ii"] = not_full
            rec["step4_runs"] = {}
            for rn, rr in runs.items():
                rec["step4_runs"][rn] = fkey(rr) if "error" not in rr else rr
                rec["step4_runs"][rn]["details"] = rr.get("details")
                print(f"  step4 {rn}: {json.dumps({k_: v_ for k_, v_ in rec['step4_runs'][rn].items() if k_ != 'details'})}")
        # independent kernel-free sweep over all (U, a): where L1 != R2-chain
        rec["independent_sweep_all_U"] = independent_sweep(case)
        sw = rec["independent_sweep_all_U"]
        print(f"  independent sweep (all nonempty U subset of Gamma, all pairs): checked {sw['n_checked']}, "
              f"L1 != R2-chain at {sw['n_unequal']}")
        print("   by |U|:", sw["n_unequal_by_size_of_U"], "min |U|:", sw["min_size_of_unequal_U"],
              "pairs where R2-direct projection != R2-chain projection:",
              sw["n_pairs_where_R2_direct_projection_differs_from_R2_chain"])
        for u in sw["unequal"][:3]:
            print("    ", json.dumps(u)[:260])
        res[name] = rec

    # step 5: passing probe cases, every (U, a) with |U| <= 2
    res["step5"] = {}
    for cell in PASS_CASES:
        case = H.probe_case(cell)[0]
        k = H.guarded(H.kernel_f1, case)
        gamma = list(case.cand.active_gamma)
        sub_bg = list(case.cand.subnetwork_background)
        rows = []
        any_inside = False
        any_semantic = False
        for r in (1, 2):
            for U in itertools.combinations(gamma, r):
                for (a, b) in case.q.contract_pairs:
                    s = sets_at(case, list(U), a, b)
                    vu = set(s["V_U"])
                    fps = H.fp_map(case.e)
                    inside = [c for c in s["R2_chain_not_full_rel"] if set(fps[c]) <= vu]
                    changes = s["R2_chain"] != s["R1"]
                    any_inside = any_inside or bool(inside)
                    any_semantic = any_semantic or changes
                    rows.append({"U": list(U), "edit": a, "R2_direct_parts": s["R2_direct_parts"],
                                 "R2_chain_parts": s["R2_chain_parts"],
                                 "joined_not_full_rel": s["R2_chain_not_full_rel"],
                                 "joined_not_full_rel_with_footprint_wholly_inside_V_U": inside,
                                 "joined_part_changes_projection_on_V_U(R2chain != R1)": changes,
                                 "L1_equals_R2_chain": s["L1"] == s["R2_chain"]})
        summ = {"kernel_F1_status": k.get("status") if "error" not in k else k,
                "n_UxA": len(rows),
                "n_rows_with_joined_not_full_rel": sum(1 for x in rows if x["joined_not_full_rel"]),
                "n_rows_with_such_part_wholly_inside_V_U": sum(1 for x in rows if x["joined_not_full_rel_with_footprint_wholly_inside_V_U"]),
                "n_rows_where_joining_changes_projection": sum(1 for x in rows if x["joined_part_changes_projection_on_V_U(R2chain != R1)"]),
                "n_rows_L1_unequal_R2_chain": sum(1 for x in rows if not x["L1_equals_R2_chain"]),
                "rows_with_joined_not_full_rel": [x for x in rows if x["joined_not_full_rel"]][:40]}
        sw = independent_sweep(case)
        summ["independent_sweep_all_U_n_checked"] = sw["n_checked"]
        summ["independent_sweep_all_U_n_unequal(L1!=R2chain)"] = sw["n_unequal"]
        res["step5"][cell] = summ
        print("=" * 100)
        print("STEP 5", cell, "kernel F1:", summ["kernel_F1_status"], "(U,a) rows:", summ["n_UxA"])
        for kk in list(summ)[2:6] + ["independent_sweep_all_U_n_checked", "independent_sweep_all_U_n_unequal(L1!=R2chain)"]:
            print(f"  {kk}: {summ[kk]}")
        for x in summ["rows_with_joined_not_full_rel"][:8]:
            print("   ", json.dumps(x))
    H.write_json("x1_f1_case_by_case", res)


if __name__ == "__main__":
    main()
