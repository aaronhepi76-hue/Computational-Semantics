import z3
import tests.fable_harness.test_w1_deriv10 as T
from tests.fable_harness.witness_builders import build_derivation10_P
from fable_harness.kernel import validate_static_and_algebra
p_org,_,_ = build_derivation10_P(include_set_occ=False)
co = validate_static_and_algebra(p_org)
h0 = ["1","displace(1,0)","displace(1,1)","displace(1,2)","displace(1,3)","set_vel(1,0,0)","set_vel(1,0,1)"]
mask = lambda els: sum(1<<e for e in els)
seqs = {e:[tuple(x) for x in T._solve_occ_sequence(co,e)] for e in h0+["occlude(2)"]}
for e in h0: print(e, seqs[e])
s = z3.Solver(); g = z3.Function("g", z3.IntSort(), z3.IntSort(), z3.IntSort())
for e in h0:
    o0,o1,o2 = (mask(x) for x in seqs[e]); s.add(g(o0,o1)==o2)
oc = [mask(x) for x in seqs["occlude(2)"]]
print("occlude(2) inputs", seqs["occlude(2)"][:2], "in H0 inputs?", any((mask(seqs[e][0]),mask(seqs[e][1]))==(oc[0],oc[1]) for e in h0))
for target, lab in ((oc[2],"observed (3,5)"),(mask((5,)),"(5,)")):
    s.push(); s.add(g(oc[0],oc[1])==target); print("g(occlude2 inputs) ==", lab, s.check()); s.pop()
