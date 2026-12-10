"""Experiment 2: controlled contrast on a constructed case.

Run from the repository root: python3 semantics/audit/06_repro/e2_contrast.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _common as C  # noqa: E402
import _case2 as K  # noqa: E402

CONDITIONS = {
    "2a": dict(unconstrained=(), rep_f_full=False),
    "2b": dict(unconstrained=("cw", "cv"), rep_f_full=False),
    "2c": dict(unconstrained=("ch",), rep_f_full=False),
    "2d": dict(unconstrained=("cf",), rep_f_full=False),
    "2e": dict(unconstrained=("cf", "ch", "cw", "cv"), rep_f_full=True),
}


def run_all(label, gamma, sub_bg):
    out = {}
    for name, cfg in CONDITIONS.items():
        d, e, q, cand = K.make_case(f"{label}{name}", gamma=gamma, sub_bg=sub_bg, **cfg)
        rec = C.standard_set(d, e, q, cand)
        rec["condition"] = name
        rec["config"] = {"unconstrained_at_baseline": list(cfg["unconstrained"]), "rep_f_new_relation_full": cfg["rep_f_full"],
                         "gamma": list(gamma), "subnetwork_background": list(sub_bg)}
        rec["profile_same_at_all_pairs_that_set_no_queried_port"] = C.profile_constant_at_no_queried_set_pairs(rec)
        print("=" * 100)
        print(f"{label or 'main'} condition {name}: unconstrained={cfg['unconstrained']} rep_f_full={cfg['rep_f_full']} "
              f"gamma={gamma} sub_bg={sub_bg}")
        print(C.brief(rec))
        print("profile same set at every pair whose edit sets no queried port:",
              rec["profile_same_at_all_pairs_that_set_no_queried_port"])
        out[name] = rec
    return out


def main():
    res = {"main": run_all("", ("cf", "ch", "cw", "cv"), ("cu",))}
    a = res["main"]["2a"].get("check_account") or {}
    if a.get("status") != "certified":
        print("\n2a is not certified; fallback (allowed once): move k_cu from subnetwork_background into Gamma\n")
        res["fallback"] = run_all("fb_", ("cu", "cf", "ch", "cw", "cv"), ())
    else:
        print("\n2a returned certified; the fallback is not used.")
    C.write_json("e2_contrast", res)
    print("=" * 100)
    print("SUMMARY")
    for part, conds in res.items():
        for name, rec in conds.items():
            ca = rec.get("check_account") or {}
            n1 = rec.get("nc_strengthened_v1") or {}
            n2 = rec.get("nc_strict_baseline") or {}
            print(f"{part} {name}: status={ca.get('status')} NonCircular={ca.get('NonCircular')} "
                  f"nc_clause={ca.get('nc_failed_clause')} branch={n1.get('branch')} "
                  f"strict_baseline={n2.get('status')}/{n2.get('failed_clause')}")


if __name__ == "__main__":
    main()
