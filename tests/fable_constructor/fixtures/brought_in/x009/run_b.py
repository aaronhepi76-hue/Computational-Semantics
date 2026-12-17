"""X009 part B (session S07): iterate each grain's predictor k generations and compare p_A at t = k with the
run; check rule-claim R (haplotype grain when r*k < 0.1, locus grain when r*k > 1). Writes output_b.json and
appends to record.jsonl."""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run as A  # noqa: E402

HERE = A.HERE


def iterate_true(x, wA, wB, r, k):
    for _ in range(k):
        x, _, _ = A.step(x, wA, wB, r)
    return A.pA(x)


def iterate_Gl(p, wA, k):
    for _ in range(k):
        p = A.pred_Gl(p, wA)
    return p


def iterate_Gh(x, wA, wB, k):
    for _ in range(k):
        x, _, _ = A.step(x, wA, wB, 0.0)
    return A.pA(x)


def main():
    neutral = [1.0, 1.0, 1.0]
    good_B = [1.0, 1.2, 1.44]
    bad_A = [1.0, 0.95, 0.9025]
    starts = {
        "L": ([0.1, 0.0, 0.0, 0.9], neutral, good_B),
        "H": ([0.05, 0.0, 0.0, 0.95], bad_A, good_B),
        "N": ([0.1, 0.0, 0.0, 0.9], bad_A, neutral),
    }
    rows = []
    for wname, (x0, wA, wB) in starts.items():
        for r in (0.0, 0.001, 0.01, 0.1, 0.5):
            for k in (1, 5, 20, 100):
                true = iterate_true(x0, wA, wB, r, k)
                eGl = abs(iterate_Gl(A.pA(x0), wA, k) - true)
                eGh = abs(iterate_Gh(x0, wA, wB, k) - true)
                rk = r * k
                pick = "Gh" if rk < 0.1 else ("Gl" if rk > 1 else None)
                better = "Gh" if eGh < eGl - 1e-12 else ("Gl" if eGl < eGh - 1e-12 else "tie")
                verdict = None if pick is None else ("holds" if better in (pick, "tie") else "fails")
                rows.append({"world": wname, "r": r, "k": k, "true_pA": round(true, 6),
                             "err_Gl": float(f"{eGl:.3g}"), "err_Gh": float(f"{eGh:.3g}"),
                             "R_picks": pick, "better": better, "R": verdict})
    with open(os.path.join(HERE, "output_b.json"), "w") as fh:
        json.dump(rows, fh, indent=1)
    with open(os.path.join(HERE, "record.jsonl"), "a") as fh:
        fh.write(json.dumps({"session": "S07", "experiment": "X009 part B", "event": "rule-claim R checked",
                             "fails": [f'{x["world"]} r={x["r"]} k={x["k"]}' for x in rows if x["R"] == "fails"],
                             "unchecked": "R beyond these 3 starts, 5 r values, 4 spans; R between 0.1 and 1"}) + "\n")
    for x in rows:
        print(f'{x["world"]} r={x["r"]:<6} k={x["k"]:<4} true {x["true_pA"]:<9} errGl {x["err_Gl"]:<9} '
              f'errGh {x["err_Gh"]:<9} R picks {str(x["R_picks"]):5} better {x["better"]:4} R {x["R"]}')


if __name__ == "__main__":
    main()
