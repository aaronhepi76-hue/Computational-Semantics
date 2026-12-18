"""Lead 92 (M9, 8.2 "72 rows in cross order"): a world-side draw of G1 with its brood rows reversed, put through the
shape checks test_draw_shapes makes (rows, young per row, survivors at most marked, G1's zero cells by cross).
Nothing is written. Run from the repository root:
    PYTHONPATH=src python3 semantics/audit/17_leads_on_the_built_milestones/scripts/m9_brood_order.py
"""
import json
import os
import sys

FX = os.path.join(os.getcwd(), "tests", "fable_constructor", "fixtures")
for d in ("m2", "m4", "m6", "m9"):
    sys.path.insert(0, os.path.join(FX, d))
import lang_m9 as L5  # noqa: E402
import runner_m9 as R  # noqa: E402

EXP = json.load(open(os.path.join(FX, "m9", "expected_m9.json")))
s, design = EXP["draw_shapes"], EXP["design"]
g1 = next(b for b in L5.parse(open(os.path.join(FX, "m9", "m9.l5")).read()) if b.id == "G1").parsed
rec = R.draw(g1, design, 1)["record"]
changed = dict(rec, broods=list(reversed(rec["broods"])))


def shape_checks(r):
    ok = len(r["broods"]) == s["rows"]
    ok &= all(sum(c.values()) == s["young"] for _km, _kf, c in r["broods"])
    ok &= all(0 <= v <= s["marked"] for v in r["survival"].values())
    for km, kf, c in r["broods"]:
        for zkm, zkf, zk in s["G1_zero"]:
            if (km, kf) == (zkm, zkf):
                ok &= c[zk] == 0
    return ok


print("first two crosses as drawn:", [tuple(b[:2]) for b in rec["broods"][:9:8]],
      "| after reversal:", [tuple(b[:2]) for b in changed["broods"][:9:8]])
print("the test's shape checks pass on the draw as made:", shape_checks(rec))
print("the test's shape checks pass with the rows reversed:", shape_checks(changed))
