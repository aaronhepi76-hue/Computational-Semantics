"""F1 (kind A): a restating component that 'fixes' no single port.

LLM-assisted audit script. Run: .venv/bin/python f1_restater_not_fixing.py

Case 1 (two-port restater). Ports u, v in {0,1}, y in {0,1}.
  G : footprint (u, v, y), relation y = [u == v]; assigns y.   (the 'law')
  R : footprint (u, v), relation u == v; assigns u and v.      (the restater)
  Gamma = {G, R}. Query reads y; answer = set of values of y; claimed single value 1.
  R's relation is exactly the set of (u, v) at which G gives the answer 1:
  it is 'answer = true' written in the coordinates u, v.
  Contract: (1,b0), (delR,b0) R deleted, (flipR,b0) R replaced by u != v.
Case 2 (one-port restater). Ports u in {0,1,2}, y in {0,1}.
  G : y = [u >= 1]; R : u in {1, 2}. Same contract shape.
Case 0 (the canonical trick, for comparison): u in {0,1}, G: y = u, R: u = 1.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncd import *

ok = True
pairs = [(ID, "b0"), ("delR", "b0"), ("flipR", "b0")]
q = port_query("y")

# Case 1
o1 = Org({"u": (0, 1), "v": (0, 1), "y": (0, 1)},
         {"G": ("u", "v", "y"), "R": ("u", "v")},
         {"y": "G", "u": "R", "v": "R"},
         {"G": {(u, v, int(u == v)) for u in (0, 1) for v in (0, 1)},
          "R": {(0, 0), (1, 1)}})
e1 = {ID: {}, "delR": {"R": o1.full("R")}, "flipR": {"R": frozenset({(0, 1), (1, 0)})}}
g1 = {"G", "R"}
pull = {(u, v) for u in (0, 1) for v in (0, 1) if int(u == v) == 1}
ok &= claim("case1: R's relation equals the preimage of answer 1 under G", set(o1.base["R"]) == pull)
ok &= claim("case1: baseline answer is the single value 1", q.ans(o1, e1, (ID, "b0")) == {1})
ok &= claim("case1: every contract pair that moves the answer replaces R",
            all("R" in e1[a] for a, b in pairs if q.ans(o1, e1, (a, b)) != {1}))
ok &= claim("case1: R1 (query port assigned)", r1(o1, q))
ok &= claim("case1: R2 (each assigner constrains what it assigns)", r2(o1, e1, pairs))
ok &= claim("case1: witness pairs are delR and flipR",
            witnesses(o1, e1, g1, pairs, q) == [("delR", "b0"), ("flipR", "b0")])
for rd in ("single", "constrains", "determines"):
    ok &= claim(f"case1: judgment clause not reached, 'fixes' read as {rd}",
                not carve(o1, e1, ("delR", "b0"), q, rd) and not carve(o1, e1, ("flipR", "b0"), q, rd))
    ok &= claim(f"case1: machine verdict PASS, 'fixes' read as {rd}",
                verdict(o1, e1, g1, pairs, q, rd) == "PASS")
ok &= claim("case1: judgment clause reached only if 'a port' is read as 'the ports it fixes, jointly' (constrains reading)",
            verdict(o1, e1, g1, pairs, q, "constrains", joint=True) == "UNSETTLED")

# Case 2
o2 = Org({"u": (0, 1, 2), "y": (0, 1)},
         {"G": ("u", "y"), "R": ("u",)},
         {"y": "G", "u": "R"},
         {"G": {(u, int(u >= 1)) for u in (0, 1, 2)}, "R": {(1,), (2,)}})
e2 = {ID: {}, "delR": {"R": o2.full("R")}, "flipR": {"R": frozenset({(0,)})}}
g2 = {"G", "R"}
ok &= claim("case2: R's relation equals the preimage of answer 1 under G",
            set(o2.base["R"]) == {(u,) for u in (0, 1, 2) if u >= 1})
ok &= claim("case2: every contract pair that moves the answer replaces R",
            all("R" in e2[a] for a, b in pairs if q.ans(o2, e2, (a, b)) != {1}))
ok &= claim("case2: machine verdict PASS, 'fixes' read as single", verdict(o2, e2, g2, pairs, q, "single") == "PASS")
ok &= claim("case2: machine verdict PASS, 'fixes' read as determines", verdict(o2, e2, g2, pairs, q, "determines") == "PASS")
ok &= claim("case2: verdict UNSETTLED (sent to judgment), 'fixes' read as constrains",
            verdict(o2, e2, g2, pairs, q, "constrains") == "UNSETTLED")

# Case 0
o0 = Org({"u": (0, 1), "y": (0, 1)}, {"G": ("u", "y"), "R": ("u",)}, {"y": "G", "u": "R"},
         {"G": {(0, 0), (1, 1)}, "R": {(1,)}})
e0 = {ID: {}, "delR": {"R": o0.full("R")}, "flipR": {"R": frozenset({(0,)})}}
for rd in ("single", "constrains", "determines"):
    ok &= claim(f"case0 (u = 1): sent to judgment under every reading ({rd})",
                verdict(o0, e0, {"G", "R"}, pairs, q, rd) == "UNSETTLED")

sys.exit(0 if ok else 1)
