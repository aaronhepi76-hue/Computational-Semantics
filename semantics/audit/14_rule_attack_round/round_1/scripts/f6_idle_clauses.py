"""F6 (kind D): which clauses of the rule change a verdict, by exhaustive enumeration.

LLM-assisted audit script. Run: .venv/bin/python f6_idle_clauses.py

Family enumerated: ports u, y in {0,1}; two components k1, k2, each with any
nonempty footprint in {u}, {y}, {u,y} and any nonempty baseline relation on it;
every assignment of ports to components that have them in their footprint (or
to none); Gamma = {k1, k2}; contract = baseline plus one edit that replaces one
component by any relation on its footprint (empty and full included); one
boundary. Query reads y; answer = set of values of y. 'fixes' read as single.

For each clause, the verdict of the full rule is compared with the verdict of
the rule with that clause removed; the number of organizations on which they
differ is printed. Zero means the clause is idle on this family.
"""
import sys, os
from itertools import product, combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncd import *

PORTS = {"u": (0, 1), "y": (0, 1)}
FPS = [("u",), ("y",), ("u", "y")]


def subsets(fp, nonempty):
    full = list(product(*[PORTS[p] for p in fp]))
    out = []
    for r in range(0 if not nonempty else 1, len(full) + 1):
        out += [frozenset(c) for c in combinations(full, r)]
    return out


q = port_query("y")
clauses = ["R1", "R2", "assigns", "constrains", "solution", "block"]
diff = {c: 0 for c in clauses}
total = 0
for fp1, fp2 in product(FPS, FPS):
    comps = {"k1": fp1, "k2": fp2}
    owners = {p: [None] + [k for k in comps if p in comps[k]] for p in PORTS}
    for r1_, r2_ in product(subsets(fp1, True), subsets(fp2, True)):
        for ou, oy in product(owners["u"], owners["y"]):
            assign = {p: k for p, k in (("u", ou), ("y", oy)) if k}
            o = Org(PORTS, comps, assign, {"k1": r1_, "k2": r2_})
            for k in comps:
                for rep in subsets(comps[k], False):
                    ed = {ID: {}, "e": {k: rep}}
                    pairs = [(ID, "b0"), ("e", "b0")]
                    total += 1
                    v = verdict(o, ed, {"k1", "k2"}, pairs, q)
                    for c in clauses:
                        if verdict(o, ed, {"k1", "k2"}, pairs, q, drop=(c,)) != v:
                            diff[c] += 1

print(f"cases enumerated: {total}")
ok = True
ok &= claim("'replaces no component that assigns such a port' changes no verdict (idle)", diff["assigns"] == 0)
for c, name in (("R1", "'every port ... the query reads ... is assigned'"),
                ("R2", "'each component ... assigns only ports that it constrains'"),
                ("constrains", "'and none that constrains such a port'"),
                ("solution", "'the assembled candidate has a solution'")):
    ok &= claim(f"{name} changes some verdict ({diff[c]} cases)", diff[c] > 0)
ok &= claim(f"'a nonempty block of Gamma' changes no verdict when Gamma is every component ({diff['block']} cases)",
            diff["block"] == 0)
sys.exit(0 if ok else 1)
