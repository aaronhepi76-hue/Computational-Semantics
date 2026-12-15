"""F3 (kind C): the block witness need not show that active organization works.

LLM-assisted audit script. Run: .venv/bin/python f3_idle_active_set.py

Ports w in {0,1}, x in {0,1}, y in {0,1}.
  g  : footprint (w,), w = 0, assigns w.                 Gamma = {g} (active)
  Ix : footprint (x,), x = 1, assigns x.                 assembly background (input)
  Rd : footprint (x, y), y = x, assigns y.               assembly background (readout)
  Contract: (1,b0), (e,b0) where e replaces g by w = 1 and Ix by x = 0.
  Query reads y.
The witness replaces the block {g}; the answer moves because Ix is replaced.
Ix fixes x and y follows from x only through Rd, so the judgment clause is
reached; a judgment that 'no component merely restates the answer' (Ix is an
ordinary input, Rd an ordinary readout) then lets the account pass, though no
part of Gamma matters to the answer under any change in C.
Variant: Ix is x in {1,2} over {0,1,2}, Rd is y = [x >= 1], e sets Ix to x = 0;
the judgment clause is then not reached under the 'single' reading of 'fixes'.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncd import *

ok = True
pairs = [(ID, "b0"), ("e", "b0")]
q = port_query("y")
o = Org({"w": (0, 1), "x": (0, 1), "y": (0, 1)},
        {"g": ("w",), "Ix": ("x",), "Rd": ("x", "y")},
        {"w": "g", "x": "Ix", "y": "Rd"},
        {"g": {(0,)}, "Ix": {(1,)}, "Rd": {(0, 0), (1, 1)}})
edits = {ID: {}, "e": {"g": frozenset({(1,)}), "Ix": frozenset({(0,)})}}
gam = {"g"}
ok &= claim("main: R1 and R2 hold", r1(o, q) and r2(o, edits, pairs))
ok &= claim("main: (e,b0) meets the block witness", witnesses(o, edits, gam, pairs, q) == [("e", "b0")])
ok &= claim("main: verdict UNSETTLED (judgment clause reached)", verdict(o, edits, gam, pairs, q, "single") == "UNSETTLED")
ok &= claim("main: Gamma never matters to the answer at any pair of C", not gamma_ever_matters(o, edits, gam, pairs, q))

o2 = Org({"w": (0, 1), "x": (0, 1, 2), "y": (0, 1)},
         {"g": ("w",), "Ix": ("x",), "Rd": ("x", "y")},
         {"w": "g", "x": "Ix", "y": "Rd"},
         {"g": {(0,)}, "Ix": {(1,), (2,)}, "Rd": {(x, int(x >= 1)) for x in (0, 1, 2)}})
edits2 = {ID: {}, "e": {"g": frozenset({(1,)}), "Ix": frozenset({(0,)})}}
ok &= claim("variant: machine verdict PASS, 'fixes' read as single", verdict(o2, edits2, gam, pairs, q, "single") == "PASS")
ok &= claim("variant: Gamma never matters to the answer at any pair of C", not gamma_ever_matters(o2, edits2, gam, pairs, q))
sys.exit(0 if ok else 1)
