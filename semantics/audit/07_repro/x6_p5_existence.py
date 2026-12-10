"""Experiment 6: existence test on the simplest probe reading (P5, Q3-G-glm-5.3-flash-1).
Run from the repository root: python3 semantics/audit/07_repro/x6_p5_existence.py

6a: stated behaviours (spec_X: x_nec and (a_det <-> x_nec); node_n: alt <-> not a_det; spec_Y: free_f <-> alt;
    verdict: consistent <-> free_f), edits identity / T2_inject_chance / T5_rewire_cause / T6_restrict_F,
    query production on consistent, Gamma = {spec_X, spec_Y}, node_n and verdict in assembly_background, sub_bg empty.
6b: as 6a with node_n and verdict in Gamma (no background).
6c: as 6a with node_n and verdict in subnetwork_background (as the probe had them).
6d: the probe's original behaviours (spec_X: a_det <-> x_nec, the other three full_rel), node_n and verdict in
    assembly_background.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402
import _nc as N  # noqa: E402
from x3_clamp_case_by_case import logging_finite  # noqa: E402

BASE = ["spec_X", "spec_Y"]
RUNS = {
    "6a": dict(draft="stated", gamma=BASE, sub_bg=[], asm_bg=["node_n", "verdict"]),
    "6b": dict(draft="stated", gamma=BASE + ["node_n", "verdict"], sub_bg=[], asm_bg=[]),
    "6c": dict(draft="stated", gamma=BASE, sub_bg=["node_n", "verdict"], asm_bg=[]),
    "6d": dict(draft="original", gamma=BASE, sub_bg=[], asm_bg=["node_n", "verdict"]),
}


def build(cfg):
    if cfg["draft"] == "stated":
        draft, built = H.q3_draft_variant("3A-2")
    else:
        built = H.ER.ENCODERS["Q3-G-glm-5.3-flash-1"]()
        draft = built["draft"]
    query = built["question"].query
    case = H.draft_case(draft, query, cfg["gamma"], cfg["sub_bg"], cfg["asm_bg"], name="P5-" + cfg["draft"])
    return case, draft


def main():
    res = {}
    for name, cfg in RUNS.items():
        case, draft = build(cfg)
        en = N.NC(case)
        er = en.run("cur", baseline_wording=True)
        rec = {"config": cfg, "query": [p for p in case.q.query.target_ports],
               "contract_pairs": [list(p) for p in case.q.contract_pairs],
               "scope_exclusions": [x.model_dump() for x in case.q.scope_exclusions],
               "edit_ids": draft.edit_ids(), "baseline_answer_on_D": N._ans_json(en.target_answer(en.id_d, en.b0)),
               "codomain": N._ans_json(set(en.codomain())),
               "answer_profile_on_D": {f"{a},{b}": N._ans_json(en.target_answer(a, b)) for (a, b) in en.pairs}}
        rec["kernel_nc"] = {}
        rec["check_account"] = {}
        rec["finite_closure_log"] = {}
        for m in (H.ModeS, H.ModeB):
            log = []
            with logging_finite(log):
                rec["kernel_nc"][m] = H.guarded(H.eval_nc, case, m)
            rec["finite_closure_log"][m] = log
            ca = H.guarded(H.check_acct, case, m)
            rec["check_account"][m] = ca if "error" in ca else {**H.six(ca), "counterexample": ca.get("counterexample"),
                                                                "given": ca.get("given"), "unsettled_reasons": ca.get("unsettled_reasons")}
        rec["enumeration"] = er
        res[name] = rec
        print("=" * 100)
        print(name, json.dumps(cfg))
        print(" baseline answer on D:", rec["baseline_answer_on_D"], "| codomain:", rec["codomain"])
        print(" answer profile on D:", json.dumps(rec["answer_profile_on_D"]))
        for m in (H.ModeS, H.ModeB):
            k = rec["kernel_nc"][m]
            print(f" eval_noncircular {m}: status={k.get('status')} clause={k.get('failed_clause')} branch={k.get('branch')} "
                  f"factor={k.get('factor_comps')} clamps={k.get('clamping_comps')} warnings={k.get('warnings')}")
            if k.get("reason"):
                print("    reason:", k["reason"])
            ca = rec["check_account"][m]
            print(f" check_account {m}:", json.dumps(H.six(ca) if "status" in ca else ca))
            if ca.get("counterexample"):
                print("    counterexample:", json.dumps(ca["counterexample"])[:1800])
        fr = er["factors"][0]
        print(" enumeration: clamps", fr["clamp_set"], "| verdict strengthened_v1:", er["predicted_strengthened_v1"],
              "| strict:", {k: v for k, v in er["predicted_strict_baseline"].items() if k in ("status", "clause", "warnings")})
        for cd in fr["clamps_detail"]:
            print(f"    clamp query {cd['k']}: model={cd['model_parts']} answer={cd['answer_of_model']} is_clamp={cd['is_clamp']}")
        for pr in fr["pairs"]:
            if pr.get("skipped"):
                print(f"    pair {pr['pair']}: skipped ({pr['skipped']})")
            else:
                print(f"    pair {pr['pair']}: replaces={pr['Repl_inter_Gamma_Qi']} edited={pr['answer_under_factor_restricted_edit']['answer']} "
                      f"unedited={pr['answer_of_unedited_model_at_boundary']['answer']} differ={pr['answers_differ']} "
                      f"touches_only_clamps={pr['touches_only_clamps']} variation={pr['counts_as_variation']} NC3={pr['counts_as_NC3_witness']}")
        print(f"    V_aux={fr['V_aux']} varies={fr['aux_port_varies']} upstream clause={fr['upstream_port_set_clause']}")
    H.write_json("x6_p5_existence", res)
    print("=" * 100)
    print("SUMMARY (values only)")
    for name, r in res.items():
        s, b = r["check_account"][H.ModeS], r["check_account"][H.ModeB]
        f = lambda c: {k: c.get(k) for k in ("status", "F1", "F2", "A", "NonCircular", "NonVacuous", "ExposureComplete", "Account", "nc_failed_clause")}
        print(name, "strengthened_v1:", f(s), "| strict_baseline:", f(b))


if __name__ == "__main__":
    main()
