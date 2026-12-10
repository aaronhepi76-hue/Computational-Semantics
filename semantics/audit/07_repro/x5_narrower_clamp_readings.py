"""Experiment 5: the cases CFS-S01 was introduced to reject, under four clamp definitions.
Run from the repository root: python3 semantics/audit/07_repro/x5_narrower_clamp_readings.py

Diagnostic instruments only (not proposals). For every case the clamp set, the clause-3 outcome (variation outside clamps,
NC-3 witness) and the NC++ verdict are computed by the independent enumeration (_nc.py) under
  D-cur    rule NC-F as in spec 03 (chained sub_bg, outside parts kept, target answer);
  D-nobg   as D-cur with no background joined to k;
  D-own    the ccf8ba5 definition: k alone, projected on the factor's queried E ports, compared with the projection of
           the whole E model's own baseline solution set;
  D-proper as D-cur, and k is a clamp only if the target baseline answer is a proper subset of the codomain.
Features f1..f4 and the kernel's own verdict (eval_noncircular, strengthened_v1) are recorded next to the result.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _h as H  # noqa: E402
import _nc as N  # noqa: E402
from x3_clamp_case_by_case import case_3b1, logging_finite  # noqa: E402
import x4_whole_codomain as X4  # noqa: E402

from tests.fable_harness import m2_witness_builders as MB  # noqa: E402
from tests.fable_harness import nc_factor_models as NM  # noqa: E402

C = H.C
DEFS = ("cur", "nobg", "own", "proper")
DEF_NAMES = {"cur": "D-cur", "nobg": "D-nobg", "own": "D-own", "proper": "D-proper"}


def build_cases():
    out = []  # (label, group, expected, case)
    pairs = [
        ("W3-03a", "p_because_p (E_p_because_p)", "p_because_p_with_law_deletion", MB.build_w3_03a_p_because_p),
        ("W3-03a'", "Cand_dummy_port_lump", "dummy_port_padded_p_because_p", MB.build_w3_03a_prime_dummy_port),
        ("W3-03b", "bell_beside_tide single", "bell_beside_tide joint", MB.build_w3_03b_bell_beside_tide),
    ]
    for tag, n1, n2, fn in pairs:
        (a, b) = fn()
        for nm, (d, e, q, cand) in ((n1, a), (n2, b)):
            out.append((f"{tag} {nm}", "listed pathology (m2_witness_builders)", ("refuted", "NC-2b"), H.Case(nm, d, e, q, cand)))
    for nc in NM.all_fixed_cases() + NM.background_cases():
        grp = "nc_factor_models " + ("(refuted NC-2b)" if nc.expected == ("refuted", "NC-2b") else "(control, certified)")
        out.append((f"nc_factor_models {nc.name}", grp, nc.expected, H.Case(nc.name, nc.d, nc.e, nc.question, nc.cand)))
    out.append(("E2-fb 2d", "case under study", None, H.e2_case("m", "2d", fallback=True)))
    out.append(("E2-main 2d", "case under study", None, H.e2_case("m", "2d")))
    out.append(("3B-1", "case under study", None, case_3b1()))
    for name, cfg in X4.VARIANTS.items():
        if name in ("V1", "V2", "V4", "V5"):
            out.append((f"Exp4 {name}", "experiment 4 variant", None, X4.make_case(name, cfg["hi"], cfg["cu"])))
    return out


def features(en, rec_cur, fac_idx=0):
    """f1..f4 on the D-cur result of the (first) factor."""
    fr = rec_cur["factors"][fac_idx]
    base_t = en.target_answer(en.id_d, en.b0)
    f1 = len(base_t) == 1
    clamps = fr["clamp_set"]
    vq = set(fr["v_q_i"])
    info = {"clamp_parts": clamps}
    # f2: some clamp part, by its own relation, admits exactly one tuple on the queried ports it touches
    f2_parts = {}
    for k in clamps:
        touched = [p for p in en.e_fp[k] if p in vq]
        if not touched:
            f2_parts[k] = None
            continue
        sols = en.e_solutions([k], {k: en.t1}, en.sb0, touched)
        f2_parts[k] = len(sols) == 1
    f2 = any(v is True for v in f2_parts.values())
    # f3: the clamp model of D-cur admits exactly one value tuple on the queried ports (E side)
    f3_parts = {}
    for cd in fr["clamps_detail"]:
        if not cd["is_clamp"]:
            continue
        parts, ports = cd["model_parts"], sorted(set(fr["v_q_i"]))
        sols = en.e_solutions(parts, {c: en.t1 for c in parts}, en.sb0, ports)
        f3_parts[cd["k"]] = len(sols) == 1
    f3 = any(f3_parts.values())
    # f4: some clamp part's footprint consists of queried ports and ports constant over Sol_{E|Gamma} across C
    const = []
    for p in sorted({q for c in en.e_all for q in en.e_fp[c]}):
        vals = set()
        for (a, b) in en.pairs:
            for y in en.e_solutions(en.e_all, {c: en.tau[a] for c in en.e_all}, en.sig[b], [p]):
                vals.add(y[0])
        if len(vals) == 1:
            const.append(p)
    f4_parts = {k: all((p in vq) or (p in const) for p in en.e_fp[k]) for k in clamps}
    f4 = any(f4_parts.values())
    info.update({"f1_target_baseline_answer_has_exactly_one_element": f1,
                 "f2_some_clamp_part_admits_one_tuple_on_queried_ports_it_touches": f2, "f2_by_part": f2_parts,
                 "f3_some_clamp_model_admits_one_tuple_on_queried_ports": f3, "f3_by_part": f3_parts,
                 "f4_some_clamp_footprint_is_queried_or_constant_ports": f4, "f4_by_part": f4_parts,
                 "ports_constant_over_Sol_E_across_C": const,
                 "target_baseline_answer": N._ans_json(base_t)})
    return info


def short(rec):
    fr = rec["factors"][0] if rec["factors"] else {}
    v = rec["predicted_strengthened_v1"]
    return {"clamp_set": fr.get("clamp_set"), "variation_outside_clamps": fr.get("has_variation_outside_clamps"),
            "NC3_witness": fr.get("has_NC3_witness"), "verdict": v["status"], "clause": v.get("clause"),
            "branch": v.get("branch")}


def main():
    res = {}
    rows = []
    for label, grp, expected, case in build_cases():
        en = N.NC(case)
        rec = {"group": grp, "expected_in_tests": expected, "gamma": en.gamma, "sub_bg": en.sub_bg, "asm_bg": en.asm_bg,
               "queried_D_ports": en.q_d}
        runs = {d: en.run(d) for d in DEFS}
        rec["definitions"] = {DEF_NAMES[d]: short(runs[d]) for d in DEFS}
        rec["D-cur_clamp_details"] = [{k: v for k, v in cd.items() if k in ("k", "model_parts", "answer_of_model", "is_clamp")}
                                      for cd in runs["cur"]["factors"][0]["clamps_detail"]] if runs["cur"]["factors"] else []
        rec["target_baseline_answer"] = runs["cur"]["target_baseline_answer"]
        rec["codomain_size"] = len(runs["cur"]["codomain_of_queried_ports"])
        rec["features"] = features(en, runs["cur"]) if runs["cur"]["factors"] else None
        log = []
        with logging_finite(log):
            kv = H.guarded(H.eval_nc, case, H.ModeS)
        rec["kernel_strengthened_v1"] = {"status": kv.get("status"), "failed_clause": kv.get("failed_clause"),
                                         "branch": kv.get("branch"), "clamping_comps": kv.get("clamping_comps"),
                                         "error": kv.get("error")}
        rec["kernel_clamp_list_from_closure_log"] = (sorted({x["k"] for x in log if x["event"] == "clamp_query" and x["result"]})
                                                     if any(x["event"] == "clamp_query" for x in log) else None)
        rec["kernel_used_finite_path"] = not any(x.get("returned_none") for x in log) if log else None
        kl = rec["kernel_clamp_list_from_closure_log"]
        if kl is None:
            kl = kv.get("clamping_comps")
        enum_cur = sorted(runs["cur"]["factors"][0]["clamp_set"]) if runs["cur"]["factors"] else None
        rec["check"] = {"kernel_clamp_list_used": kl, "D-cur_clamp_set": enum_cur,
                        "clamp_lists_equal": (sorted(kl) == enum_cur) if kl is not None else None,
                        "kernel_verdict_equals_D-cur_verdict": (kv.get("status") == rec["definitions"]["D-cur"]["verdict"]
                                                                and (kv.get("failed_clause") == rec["definitions"]["D-cur"]["clause"]))}
        res[label] = rec
        rows.append((label, rec))
        print("=" * 100)
        print(label, "|", grp, "| expected in tests:", expected)
        print("  target baseline answer:", rec["target_baseline_answer"], "| codomain size:", rec["codomain_size"],
              "| gamma:", en.gamma, "sub_bg:", en.sub_bg, "asm_bg:", en.asm_bg)
        print("  kernel strengthened_v1:", rec["kernel_strengthened_v1"], "| clamp list from closure log:", rec["kernel_clamp_list_from_closure_log"],
              "| finite path:", rec["kernel_used_finite_path"])
        for dn, r in rec["definitions"].items():
            print(f"  {dn}: clamps={r['clamp_set']} variation_outside_clamps={r['variation_outside_clamps']} "
                  f"NC3={r['NC3_witness']} -> {r['verdict']} {r['clause']} {r['branch']}")
        f = rec["features"]
        if f:
            print(f"  features: f1={f['f1_target_baseline_answer_has_exactly_one_element']} "
                  f"f2={f['f2_some_clamp_part_admits_one_tuple_on_queried_ports_it_touches']} "
                  f"f3={f['f3_some_clamp_model_admits_one_tuple_on_queried_ports']} "
                  f"f4={f['f4_some_clamp_footprint_is_queried_or_constant_ports']}")
        print("  check:", rec["check"])
    H.write_json("x5_narrower_clamp_readings", res)

    print("=" * 100)
    print("SUMMARY TABLE (kernel verdict | D-cur / D-nobg / D-own / D-proper verdicts | f1 f2 f3 f4)")
    for label, rec in rows:
        ds = rec["definitions"]
        f = rec["features"] or {}
        fs = "".join("1" if f.get(k) else "0" for k in ("f1_target_baseline_answer_has_exactly_one_element",
                                                         "f2_some_clamp_part_admits_one_tuple_on_queried_ports_it_touches",
                                                         "f3_some_clamp_model_admits_one_tuple_on_queried_ports",
                                                         "f4_some_clamp_footprint_is_queried_or_constant_ports")) if f else "-"
        kv = rec["kernel_strengthened_v1"]
        print(f"{label[:62]:62s} kernel={str(kv['status'])[:4]}/{kv['failed_clause']} | "
              + " / ".join(f"{ds[n]['verdict'][:4]}:{ds[n]['clause'] or '-'}{ds[n]['branch'] or ''}" for n in ("D-cur", "D-nobg", "D-own", "D-proper"))
              + f" | f1f2f3f4={fs}")
    bad = [l for l, r in rows if r["check"]["clamp_lists_equal"] is False or not r["check"]["kernel_verdict_equals_D-cur_verdict"]]
    print("cases where the kernel's clamp list or verdict differs from the D-cur enumeration:", bad)


if __name__ == "__main__":
    main()
