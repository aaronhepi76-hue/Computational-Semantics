"""X003 second run (S03, LLM-assisted), written after a miss in run.py: guess 4 (weak drive, costly DD:
(A) flags D in some states, not all) failed with 0 flags. Every state in X002's state set has p_D >= 5/17,
above this world's internal equilibrium (p_D = 1/5), so D falls in all of them under both accounts.
This run adds 8 states with p_D from 1/40 to 3/20 (various S frequencies and linkage disequilibrium) and
reruns the designed worlds. run.py is left as it was.
"""
from __future__ import annotations
import json, sys
from fractions import Fraction as F
import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location('x003_run', pathlib.Path(__file__).resolve().parent / 'run.py')
X = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(X)

def low_states():
    out = []
    for pD, pS, ld in ((F(1, 40), F(1, 2), F(0)), (F(1, 20), F(1, 5), F(0)), (F(1, 20), F(4, 5), F(1, 200)),
                       (F(1, 10), F(1, 2), F(0)), (F(1, 10), F(1, 10), F(1, 200)), (F(3, 20), F(3, 10), F(0)),
                       (F(3, 20), F(7, 10), F(-1, 100)), (F(1, 8), F(1, 2), F(1, 50))):
        x = [pD * pS + ld, pD * (1 - pS) - ld, (1 - pD) * pS - ld, (1 - pD) * (1 - pS) + ld]
        assert all(v > 0 for v in x) and sum(x) == 1
        out.append(x)
    return out

if __name__ == "__main__":
    states = X.R.states2() + low_states()
    res = []
    for name, (v, sh) in (
        ("1 drive t=9/10, DD 1/2", X.designed(F(9, 10), X.HALF)),
        ("2 drive t=9/10, no cost", X.designed(F(9, 10), F(1))),
        ("3 no drive, DD 1/2", X.designed(X.HALF, X.HALF)),
        ("4 weak drive t=11/20, DD 1/2", X.designed(F(11, 20), X.HALF)),
        ("5 drive + suppressor (X002)", X.designed(F(9, 10), X.HALF, F(19, 20), suppress=True)),
    ):
        res.append(X.analyse(name, v, sh, states))
    json.dump(res, sys.stdout, indent=1, default=str); print()
