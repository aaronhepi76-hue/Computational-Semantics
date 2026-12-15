"""F2 (kind A): the answer rides on the query's reading of the pair.

LLM-assisted audit script. Run: .venv/bin/python f2_pair_reading_query.py

Line 348 allows the reading nu_p to 'also read the pair'. Ports: w in {0,1}.
  g : footprint (w,), relation w = 0; assigns w. Gamma = {g}.
  Contract: (1,b0), (e,b0) where e replaces g by w = 1.
  Query: nu(z,(a,b)) = 1 if a == e else 0 ; answer = set of readings.
  The query reads no port. The answer is read off the edit's name, not computed
  by any component; g does no work for it.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ncd import *

ok = True
o = Org({"w": (0, 1)}, {"g": ("w",)}, {"w": "g"}, {"g": {(0,)}})
edits = {ID: {}, "e": {"g": frozenset({(1,)})}}
pairs = [(ID, "b0"), ("e", "b0")]
q = Query([], lambda z, pair: int(pair[0] == "e"))
gam = {"g"}

ok &= claim("answer at (1,b0) is {0} and at (e,b0) is {1}",
            q.ans(o, edits, (ID, "b0")) == {0} and q.ans(o, edits, ("e", "b0")) == {1})
ok &= claim("R1 holds vacuously (query reads no port)", r1(o, q))
ok &= claim("R2 holds", r2(o, edits, pairs))
ok &= claim("(e,b0) meets the block witness", witnesses(o, edits, gam, pairs, q) == [("e", "b0")])
for rd in ("single", "constrains", "determines"):
    ok &= claim(f"machine verdict PASS, 'fixes' read as {rd}", verdict(o, edits, gam, pairs, q, rd) == "PASS")
# the answer does not depend on the organization at all
ok &= claim("deleting every component leaves every answer unchanged",
            all(q.ans(o, edits, pr, extra={"g": o.full("g")}) == q.ans(o, edits, pr) for pr in pairs))
ok &= claim("Gamma never matters to the answer at any pair", not gamma_ever_matters(o, edits, gam, pairs, q))
sys.exit(0 if ok else 1)
