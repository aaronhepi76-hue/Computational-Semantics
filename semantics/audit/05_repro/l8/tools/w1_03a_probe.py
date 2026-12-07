"""W1-03a probe: is S_0's 'surprise at occlude(2)' derived, or does the fitted g admit the observed occ_2 too?"""
import sys
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
import z3
from fable_harness.kernel import validate_static_and_algebra
from tests.fable_harness.witness_builders import build_derivation10_P
import tests.fable_harness.test_w1_deriv10 as w1

org, _, _ = build_derivation10_P(include_set_occ=False)
co = validate_static_and_algebra(org)
h0 = ["1","displace(1,0)","displace(1,1)","displace(1,2)","displace(1,3)","set_vel(1,0,0)","set_vel(1,0,1)"]
mask = lambda els: sum(1 << e for e in els)
seqs = {e: w1._solve_occ_sequence(co, e) for e in h0 + ["occlude(2)"]}
s = z3.Solver(); g = z3.Function("g", z3.IntSort(), z3.IntSort(), z3.IntSort())
for e in h0:
    o0, o1, o2 = (mask(x) for x in seqs[e]); s.add(g(o0, o1) == o2)
print("H0 inputs (occ_0, occ_1):", sorted({(tuple(seqs[e][0]), tuple(seqs[e][1])) for e in h0}))
print("occlude(2) inputs:", seqs["occlude(2)"][:2], "observed occ_2:", seqs["occlude(2)"][2])
o0, o1, o2 = (mask(x) for x in seqs["occlude(2)"])
s.push(); s.add(g(o0, o1) == o2); print("S_0 fitted on H0 can ALSO predict the observed occ_2 (no surprise):", s.check()); s.pop()
s.push(); s.add(g(o0, o1) == mask([5])); print("S_0 fitted on H0 can predict (5,):", s.check()); s.pop()
print("test assertion evaluated:", (5,) != tuple(seqs["occlude(2)"][2]))
