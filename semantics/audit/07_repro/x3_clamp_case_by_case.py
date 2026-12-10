"""Experiment 3: the clamp rule, case by case. Run from the repository root:
    python3 semantics/audit/07_repro/x3_clamp_case_by_case.py

Kernel side (eval_noncircular in both modes; the finite-path closures logged by a run-time wrapper whose return value is
passed through unchanged) and an independent enumeration (_nc.py) of spec 03 section 4.3 / rule NC-F and of the wording
of CFS Part V (line 325). Cases: E2-fb 2d, E2-main 2d, 3B-1, the tabulated twin of 3B-1, and two encoding variants of 3B-1.
"""

from __future__ import annotations

import contextlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402
import _nc as N  # noqa: E402

import fable_harness.kernel.f2_a_nc_nv as F2  # noqa: E402


@contextlib.contextmanager
def logging_finite(log):
    """Wrap F2.try_finite_eval_noncircular_answers: log the closures' calls, pass every value through unchanged."""
    orig = F2.try_finite_eval_noncircular_answers

    def wrapped(*a, **kw):
        res = orig(*a, **kw)
        log.append({"event": "try_finite_eval_noncircular_answers", "returned_none": res is None})
        if res is None:
            return None
        flag, clamp, pair = res

        def clamp_w(k, v_q_i, factor_comps):
            r = clamp(k, v_q_i, factor_comps)
            log.append({"event": "clamp_query", "k": k, "v_q_i": list(v_q_i),
                        "factor_parts": sorted(factor_comps), "result": r})
            return r

        def pair_w(ta, t1, sb, v_q_i, factor_comps):
            r = pair(ta, t1, sb, v_q_i, factor_comps)
            log.append({"event": "pair_query", "ta": ta, "t1": t1, "sb": sb, "v_q_i": list(v_q_i),
                        "factor_parts": None if factor_comps is None else sorted(factor_comps),
                        "result_answers_equal": r})
            return r
        return flag, clamp_w, pair_w

    F2.try_finite_eval_noncircular_answers = wrapped
    try:
        yield
    finally:
        F2.try_finite_eval_noncircular_answers = orig


def kernel_side(case, with_log=True):
    out = {}
    for mode in (H.ModeS, H.ModeB):
        log = []
        with logging_finite(log):
            r = H.guarded(H.eval_nc, case, mode)
        r["wrapper_log"] = log
        n_none = sum(1 for x in log if x.get("returned_none"))
        n_closure = sum(1 for x in log if x["event"] in ("clamp_query", "pair_query"))
        r["oracle_summary"] = {
            "try_finite_returned_none(=> Z3 oracle)": any(x.get("returned_none") for x in log),
            "try_finite_called": sum(1 for x in log if x["event"] == "try_finite_eval_noncircular_answers"),
            "n_closure_calls_logged": n_closure,
            "note": "a closure that declines would raise inside the kernel and be logged as an exception here"
                    if False else "closure results logged as returned; None would mean the finite oracle declined"}
        r["any_closure_result_None"] = any((x.get("result") is None and x["event"] == "clamp_query") or
                                           (x.get("result_answers_equal") is None and x["event"] == "pair_query")
                                           for x in log)
        out[mode] = r
    return out


def compare_kernel_enum(ks, enum_rec):
    """Compare (values only) the kernel's clamp list, verdict and logged closure results with the enumeration."""
    res = {}
    for mode, enum_key in ((H.ModeS, "predicted_strengthened_v1"), (H.ModeB, "predicted_strict_baseline")):
        k = ks[mode]
        e = enum_rec[enum_key]
        res[mode] = {"kernel_status": k.get("status"), "kernel_clause": k.get("failed_clause"),
                     "enum_status": e.get("status"), "enum_clause": e.get("clause"),
                     "status_equal": k.get("status") == e.get("status"),
                     "clause_equal": k.get("failed_clause") == e.get("clause"),
                     "kernel_warnings": k.get("warnings"), "enum_warnings": e.get("warnings")}
    fr_clamps = sorted({c for fr in enum_rec["factors"] for c in fr["clamp_set"]})
    res["clamp_list_kernel(strengthened_v1)"] = sorted(ks[H.ModeS].get("clamping_comps") or [])
    res["clamp_list_enum"] = fr_clamps
    res["clamp_lists_equal"] = res["clamp_list_kernel(strengthened_v1)"] == fr_clamps
    # logged closure queries versus the enumeration (finite path only)
    qlog = [x for x in ks[H.ModeS]["wrapper_log"] if x["event"] in ("clamp_query", "pair_query")]
    cmp_ = []
    for x in qlog:
        if x["event"] == "clamp_query":
            for fr in enum_rec["factors"]:
                for cd in fr["clamps_detail"]:
                    if cd["k"] == x["k"] and sorted(fr["factor_parts"]) == x["factor_parts"]:
                        cmp_.append({"event": "clamp", "k": x["k"], "kernel": x["result"], "enum": cd["is_clamp"],
                                     "equal": x["result"] == cd["is_clamp"]})
        else:
            for fr in enum_rec["factors"]:
                if x["factor_parts"] is None or sorted(fr["factor_parts"]) != x["factor_parts"]:
                    continue
                for pr in fr["pairs"]:
                    if pr.get("skipped") is None and pr["pair"][0] == x["ta"] and pr["pair"][1] == x["sb"]:
                        cmp_.append({"event": "pair", "ta": x["ta"], "kernel_answers_equal": x["result_answers_equal"],
                                     "enum_answers_equal": not pr["answers_differ"],
                                     "equal": x["result_answers_equal"] == (not pr["answers_differ"])})
    res["closure_query_comparison"] = cmp_
    res["all_logged_closure_queries_agree_with_enum"] = all(c["equal"] for c in cmp_) if cmp_ else None
    res["n_logged_closure_queries_compared"] = len(cmp_)
    return res


def brief_kernel(k):
    return (f"status={k.get('status')} clause={k.get('failed_clause')} branch={k.get('branch')} "
            f"factor_comps={k.get('factor_comps')} clamping_comps={k.get('clamping_comps')} warnings={k.get('warnings')} "
            f"mode_in_envelope={k.get('mode_in_envelope')}")


def brief_enum(r):
    fr = r["factors"]
    return (f"clamps={[f['clamp_set'] for f in fr]} strengthened_v1={r['predicted_strengthened_v1']} "
            f"strict={ {k: v for k, v in r['predicted_strict_baseline'].items() if k in ('status', 'clause', 'warnings')} }")


def run_case(label, case, res, twin_note=None, accounts=False):
    print("=" * 100)
    print(label)
    rec = {"label": label, "gamma": list(case.cand.active_gamma), "sub_bg": list(case.cand.subnetwork_background),
           "asm_bg": list(case.cand.assembly_background)}
    ks = kernel_side(case)
    rec["kernel"] = ks
    for mode in (H.ModeS, H.ModeB):
        print(f"  kernel {mode}: {brief_kernel(ks[mode])}")
        print(f"     oracle summary: {ks[mode]['oracle_summary']}  n logged: {len(ks[mode]['wrapper_log'])}")
    en = N.NC(case)
    er = en.run("cur", baseline_wording=True)
    rec["enumeration"] = er
    print("  enumeration:", brief_enum(er))
    rec["comparison_kernel_vs_enumeration"] = compare_kernel_enum(ks, er)
    cmp_ = rec["comparison_kernel_vs_enumeration"]
    print("  compare: clamp lists equal:", cmp_["clamp_lists_equal"], "| strengthened status/clause equal:",
          cmp_[H.ModeS]["status_equal"], cmp_[H.ModeS]["clause_equal"], "| strict status/clause equal:",
          cmp_[H.ModeB]["status_equal"], cmp_[H.ModeB]["clause_equal"], "| closure queries compared:",
          cmp_["n_logged_closure_queries_compared"], "all agree:", cmp_["all_logged_closure_queries_agree_with_enum"])
    fr = er["factors"][0]
    print("  target baseline answer:", er["target_baseline_answer"], "codomain:", er["codomain_of_queried_ports"])
    for cd in fr["clamps_detail"]:
        print(f"    clamp query k={cd['k']}: model={cd['model_parts']} answer={cd['answer_of_model']} unmapped={cd['unmapped']} "
              f"is_clamp={cd['is_clamp']}")
    for pr in fr["pairs"]:
        if pr.get("skipped"):
            print(f"    pair {pr['pair']}: skipped ({pr['skipped']})")
        else:
            print(f"    pair {pr['pair']}: repl={pr['edit_replaces']} Repl&Gamma_Q={pr['Repl_inter_Gamma_Qi']} "
                  f"edited={pr['answer_under_factor_restricted_edit']['answer']} unedited={pr['answer_of_unedited_model_at_boundary']['answer']} "
                  f"differ={pr['answers_differ']} touches_only_clamps={pr['touches_only_clamps']} "
                  f"variation={pr['counts_as_variation']} NC3={pr['counts_as_NC3_witness']}")
    print(f"    V_aux={fr['V_aux']} aux values={fr['aux_port_values_across_C']} varies={fr['aux_port_varies']}")
    print(f"    upstream port-set clause: {fr['upstream_port_set_clause']}")
    bw = er["baseline_wording"]
    print("  baseline wording (a) pairs satisfying the existential clause:", bw["a_pairs_satisfying"])
    print("  baseline wording (b) each part alone equals baseline answer:",
          {c: v["equals_baseline_answer"] for c, v in bw["b_each_part_alone"].items()})
    print("  baseline wording (b) answers:", {c: v["answer"] for c, v in bw["b_each_part_alone"].items()})
    print("  baseline wording (c) background alone:", bw["c_background_alone"])
    print("  baseline wording (d) queried ports in boundary_ans_ports_e:", bw["d_queried_ports_in_boundary_ans_ports_e"])
    if accounts:
        rec["check_account"] = {}
        for mode in (H.ModeS, H.ModeB):
            ca = H.guarded(H.check_acct, case, mode)
            rec["check_account"][mode] = ca if "error" in ca else {**H.six(ca), "counterexample": ca.get("counterexample")}
            print(f"  check_account {mode}:", json.dumps(H.six(ca) if "error" not in ca else ca["error"]))
    res[label] = rec
    return rec


def case_3b1():
    dr, qy, act, bg = H.case_3x("3B-1")
    return H.draft_case(dr, qy, act, bg, name="3B-1")



def case_3b1_reduced():
    """3B-1 without budget2 and its port ok2 (8 ports instead of 9), conjunct ok2 dropped from success_rule.
    Built because the kernel's finite path declines any organisation with more than 8 ports (finite_eval.can_use_finite_single_org)."""
    dr, qy, act, bg = H.case_3x("3B-1")
    dr.ports = [p for p in dr.ports if p[0] != "ok2"]
    dr.comps = [c for c in dr.comps if c[0] != "budget2"]
    dr.base.pop("budget2", None)
    sr_fp = [p for c, fp in dr.comps if c == "success_rule" for p in fp if p != "ok2"]
    dr.comps = [(c, [p for p in fp if p != "ok2"]) if c == "success_rule" else (c, fp) for c, fp in dr.comps]
    dr.base["success_rule"] = H.sym(lambda b: b.iff(b.var("succ"), b.and_(b.var("phi1"), b.var("phi2"), b.var("ok1"), b.var("psi"))))
    act = [c for c in act if c != "budget2"]
    return H.draft_case(dr, qy, act, bg, name="3B-1-reduced")

def main():
    res = {}
    run_case("E2-fb 2d", H.e2_case("m", "2d", fallback=True), res)
    run_case("E2-main 2d", H.e2_case("m", "2d"), res)
    c3 = case_3b1()
    r3 = run_case("3B-1", c3, res, accounts=True)

    # step 3: tabulated twin
    twin, tinfo = H.tabulate_case(c3)
    print("=" * 100)
    print("3B-1 tabulated twin:", tinfo)
    tk = kernel_side(twin)
    orig_k = r3["kernel"]
    same = {}
    for mode in (H.ModeS, H.ModeB):
        a, b = orig_k[mode], tk[mode]
        same[mode] = {"status_equal": a.get("status") == b.get("status"),
                      "clause_equal": a.get("failed_clause") == b.get("failed_clause"),
                      "clamping_comps_equal": a.get("clamping_comps") == b.get("clamping_comps"),
                      "factor_comps_equal": a.get("factor_comps") == b.get("factor_comps"),
                      "warnings_equal": a.get("warnings") == b.get("warnings"),
                      "reason_equal": a.get("reason") == b.get("reason"),
                      "original": brief_kernel(a), "twin": brief_kernel(b)}
        print(f"  {mode}: twin equals original in status/clause/clamps/factor/warnings/reason:",
              [same[mode][k] for k in ("status_equal", "clause_equal", "clamping_comps_equal", "factor_comps_equal",
                                       "warnings_equal", "reason_equal")])
    twin_all_equal = all(all(v for k, v in same[m].items() if k.endswith("_equal")) for m in same)
    rec_t = {"tabulation": tinfo, "twin_vs_original": same, "twin_equals_original_everywhere": twin_all_equal,
             "kernel_twin": tk}
    if twin_all_equal:
        en = N.NC(twin)
        er = en.run("cur", baseline_wording=True)
        rec_t["enumeration_twin"] = er
        rec_t["comparison_kernel_vs_enumeration"] = compare_kernel_enum(tk, er)
        cmp_ = rec_t["comparison_kernel_vs_enumeration"]
        print("  twin: step 2 applied. oracle summary strengthened_v1:", tk[H.ModeS]["oracle_summary"])
        print("  twin: clamp queries and pair queries logged:")
        for x in tk[H.ModeS]["wrapper_log"]:
            print("     ", json.dumps(x))
        print("  twin: strict_baseline log:")
        for x in tk[H.ModeB]["wrapper_log"]:
            print("     ", json.dumps(x))
        print("  twin: compare clamp lists equal:", cmp_["clamp_lists_equal"], "closure queries compared:",
              cmp_["n_logged_closure_queries_compared"], "all agree:", cmp_["all_logged_closure_queries_agree_with_enum"])
    else:
        print("  twin differs from the original; step 2 skipped for 3B-1 (difference recorded)")
    res["3B-1 tabulated twin"] = rec_t


    # step 3 (continued): the finite path declines 3B-1 and its twin (9 ports > 8). Closest runnable thing: an 8-port
    # reduction of 3B-1 (budget2 and ok2 removed), original and tabulated, with the same wrapper.
    red = case_3b1_reduced()
    run_case("3B-1-reduced (8 ports, relations as symbolic expressions)", red, res)
    red_tw, rinfo = H.tabulate_case(red)
    print("=" * 100)
    print("3B-1-reduced tabulated twin:", rinfo)
    rk = kernel_side(red_tw)
    ro = res["3B-1-reduced (8 ports, relations as symbolic expressions)"]["kernel"]
    rsame = {m: {k: ro[m].get(k) == rk[m].get(k) for k in ("status", "failed_clause", "clamping_comps", "factor_comps", "warnings", "reason")}
             for m in (H.ModeS, H.ModeB)}
    print("  reduced twin equals reduced original (status, clause, clamps, factor, warnings, reason):", rsame)
    ren = N.NC(red_tw).run("cur", baseline_wording=True)
    rcmp = compare_kernel_enum(rk, ren)
    print("  reduced twin: oracle summary strengthened_v1:", rk[H.ModeS]["oracle_summary"])
    for mode in (H.ModeS, H.ModeB):
        print(f"  reduced twin {mode}: {brief_kernel(rk[mode])}")
        for x in rk[mode]["wrapper_log"]:
            print("     ", json.dumps(x))
    print("  reduced twin enumeration:", brief_enum(ren))
    print("  reduced twin compare: clamp lists equal:", rcmp["clamp_lists_equal"], "closure queries compared:",
          rcmp["n_logged_closure_queries_compared"], "all agree:", rcmp["all_logged_closure_queries_agree_with_enum"])
    for cd in ren["factors"][0]["clamps_detail"]:
        print(f"    clamp k={cd['k']}: model={cd['model_parts']} answer={cd['answer_of_model']} is_clamp={cd['is_clamp']}")
    for pr in ren["factors"][0]["pairs"]:
        if pr.get("skipped"):
            print(f"    pair {pr['pair']}: skipped ({pr['skipped']})")
        else:
            print(f"    pair {pr['pair']}: differ={pr['answers_differ']} touches_only_clamps={pr['touches_only_clamps']} variation={pr['counts_as_variation']} NC3={pr['counts_as_NC3_witness']}")
    res["3B-1-reduced tabulated twin"] = {"tabulation": rinfo, "twin_vs_reduced_original_equal": rsame, "kernel_twin": rk,
                                          "enumeration_twin": ren, "comparison_kernel_vs_enumeration": rcmp}

    # the finite-path logs for the two 2d cases are in their records (kernel -> mode -> wrapper_log); print them
    for lab in ("E2-fb 2d", "E2-main 2d"):
        print("=" * 100)
        print(f"{lab}: finite-path closure log (strengthened_v1)")
        for x in res[lab]["kernel"][H.ModeS]["wrapper_log"]:
            print("   ", json.dumps(x))
        print(f"{lab}: finite-path closure log (strict_baseline)")
        for x in res[lab]["kernel"][H.ModeB]["wrapper_log"]:
            print("   ", json.dumps(x))

    # step 6: encoding variants of 3B-1
    gam = list(c3.cand.active_gamma)
    v1 = c3.clone_with(subnetwork_background=[], assembly_background=["k_blk_in", "k_accept", "k_success_rule"])
    run_case("3B-1 variant (i): blk_in, accept, success_rule in assembly_background (sub_bg empty)", v1, res, accounts=True)
    v2 = c3.clone_with(active_gamma=gam + ["k_success_rule"], subnetwork_background=["k_blk_in", "k_accept"])
    run_case("3B-1 variant (ii): success_rule in Gamma; blk_in, accept in sub_bg", v2, res, accounts=True)
    H.write_json("x3_clamp_case_by_case", res)


if __name__ == "__main__":
    main()
