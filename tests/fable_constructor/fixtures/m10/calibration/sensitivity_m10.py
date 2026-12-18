"""Fix round 1, ruling 6 (review A6): how sensitive each right world's census is to its survival estimate.

    PYTHONPATH=src .venv/bin/python tests/fable_constructor/fixtures/m10/calibration/sensitivity_m10.py

For each right world of the criterion table (10.2), kinds renamed by the rule, and each state: 1/100 added to that
state's survival (capped at 1); the census shares of each kind over the 17 years are computed exactly (runner_m9's
series), and the largest change of a share is given in standard deviations of a count of 1000,
|delta| / sqrt(q (1 - q) / 1000) with q the unchanged share. Writes sensitivity.json beside this file and prints one
line a world. K1's stand-in rounds R1's estimates to 1/100 (calibrate_m10, round_to=100), so a world whose census
moves several standard deviations for a 1/100 change in one survival is one K1 often fails although it is right.

Writer: the M10 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import math
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
M10 = os.path.dirname(HERE)
for _p in (M10, os.path.join(M10, "..", "m9"), os.path.join(M10, "..", "m8")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import calibrate_m10 as K  # noqa: E402
import fill_m10 as F  # noqa: E402
import runner_m9 as R  # noqa: E402


def shares(p: dict) -> list[dict]:
    return R.series(p, R.Law(p))["kinds"][:17]


def largest_shift(p: dict, n: int = 1000) -> dict:
    base = shares(p)
    out = {}
    for s in p["states"]:
        q = dict(p)
        q["survive"] = dict(p["survive"])
        q["survive"][s] = min(Fraction(1), Fraction(p["survive"][s]) + Fraction(1, 100))
        new = shares(q)
        worst = 0.0
        for t in range(min(len(base), len(new))):
            for k, v in base[t].items():
                v = float(v)
                if 0 < v < 1:
                    worst = max(worst, abs(float(new[t][k]) - v) / math.sqrt(v * (1 - v) / n))
        out[s] = round(worst, 2)
    return out


def main() -> int:
    res = {}
    for where, wid in K.RIGHT:
        p = F.parse_one(K.renamed(K.source_text(where, wid)))
        sh = largest_shift(p)
        res[wid] = {"by_state": sh, "largest": max(sh.values())}
        print(wid, res[wid]["largest"], sh)
    with open(os.path.join(HERE, "sensitivity.json"), "w") as f:
        json.dump({"what": " ".join(__doc__.split("\n\n")[2].split()), "worlds": res}, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
