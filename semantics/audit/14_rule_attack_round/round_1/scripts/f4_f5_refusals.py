"""F4, F5 (kind B): genuine accounts the rule refuses, not named at line 729.

LLM-assisted audit script. Run: .venv/bin/python f4_f5_refusals.py

F4. Production question with interventions on an input held as assembly
background (line 127 lists 'input' components as assembly background).
  Ports x, y in {0,1}. Ix : x = 1, assigns x, assembly background.
  G : y = x, assigns y. Gamma = {G}. Query reads y.
  Contract: (1,b0), (setx0,b0) where setx0 replaces Ix by x in {0} (sets x alone,
  so x is an input by line 133).
F5. Rule-application question whose contrasts edit the rule that assigns the
  queried port. Ports x, y in {0,1}. Ix : x = 1 (active). G : y = x, assigns y.
  Gamma = {Ix, G}. Contract: (1,b0), (rule,b0) where rule replaces G by y = 1 - x.
F5b. Equilibrium price. p, q in {0..4}. S : q = p ; Dm : q = 4 - p.
  Contract: baseline (p = 2), demand shift Dm -> q = 2 - p (p = 1),
  supply shift S -> q = p - 2 (p = 3). Query reads p. Both assignments tried.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncd import *

ok = True
q = port_query("y")
B = [(0, 0), (1, 1)]

# F4
o = Org({"x": (0, 1), "y": (0, 1)}, {"Ix": ("x",), "G": ("x", "y")}, {"x": "Ix", "y": "G"},
        {"Ix": {(1,)}, "G": B})
ed = {ID: {}, "setx0": {"Ix": frozenset({(0,)})}}
pairs = [(ID, "b0"), ("setx0", "b0")]
ok &= claim("F4: setting x moves the answer from {1} to {0}",
            q.ans(o, ed, pairs[0]) == {1} and q.ans(o, ed, pairs[1]) == {0})
ok &= claim("F4: G does work: with G deleted, setting x no longer moves the answer",
            q.ans(o, ed, pairs[0], extra={"G": o.full("G")}) == q.ans(o, ed, pairs[1], extra={"G": o.full("G")}))
ok &= claim("F4: R1 and R2 hold", r1(o, q) and r2(o, ed, pairs))
ok &= claim("F4: verdict FAIL with Gamma = {G} (input in background)", verdict(o, ed, {"G"}, pairs, q) == "FAIL")
ok &= claim("F4: same organization with Ix moved into Gamma is only UNSETTLED",
            verdict(o, ed, {"G", "Ix"}, pairs, q) == "UNSETTLED")

# F5
ed5 = {ID: {}, "rule": {"G": frozenset({(0, 1), (1, 0)})}}
pairs5 = [(ID, "b0"), ("rule", "b0")]
ok &= claim("F5: editing the rule moves the answer from {1} to {0}",
            q.ans(o, ed5, pairs5[0]) == {1} and q.ans(o, ed5, pairs5[1]) == {0})
ok &= claim("F5: verdict FAIL (the only contrast replaces the assigner of y)",
            verdict(o, ed5, {"G", "Ix"}, pairs5, q) == "FAIL")
ok &= claim("F5: G assigns y (so this is not line 729's 'constrains ... without assigning it')",
            o.assign["y"] == "G")

# F5b
P = tuple(range(5))
for assign in ({"p": "S", "q": "Dm"}, {"p": "Dm", "q": "S"}):
    oe = Org({"p": P, "q": P}, {"S": ("p", "q"), "Dm": ("p", "q")}, assign,
             {"S": {(p, p) for p in P}, "Dm": {(p, 4 - p) for p in P}})
    ede = {ID: {}, "dshift": {"Dm": frozenset((p, 2 - p) for p in P if 0 <= 2 - p <= 4)},
           "sshift": {"S": frozenset((p, p - 2) for p in P if 0 <= p - 2 <= 4)}}
    pe = [(ID, "b0"), ("dshift", "b0"), ("sshift", "b0")]
    qp = port_query("p")
    tag = f"F5b (p assigned by {assign['p']})"
    ok &= claim(f"{tag}: answers are {{2}}, {{1}}, {{3}}",
                [qp.ans(oe, ede, pr) for pr in pe] == [{2}, {1}, {3}])
    ok &= claim(f"{tag}: verdict FAIL", verdict(oe, ede, {"S", "Dm"}, pe, qp) == "FAIL")
sys.exit(0 if ok else 1)
