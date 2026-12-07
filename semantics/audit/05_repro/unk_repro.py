import random, time, os
os.environ['DEPTH'] = '4'
import z3, fuzz_mixed as F
from common import *
from fable_harness.kernel.roles import projections_equal
names = ['r', 'q', 'a', 'x', 'e']
F.AVAIL = set(names); F.NONLIN = False
rng = random.Random(1097)
f1 = F.gen(rng, 4); f2 = F.gen(rng, 4)
if rng.random() < 0.4: f2 = ('or', f1, ('and', f2, ('not', f2)))
if rng.random() < 0.2: f2 = ('and', f1, ('or', f2, ('not', f2)))
proj = rng.sample(names, rng.randint(1, 3))
specs = [sp for sp in F.SPECS if sp[0] in names]
co0 = make_co(specs)
print('proj', proj, 'oracle', F.oracle(co0, f1, f2, proj, names))
for budget in (20000, 60000):
    co = make_co(specs); V = {n: co.port_vars[n][0] for n in names}
    p1 = z3.And(co.all_domain_constraints(), F.toz(f1, V, co)); p2 = z3.And(co.all_domain_constraints(), F.toz(f2, V, co))
    t = time.perf_counter()
    try:
        print(budget, projections_equal(co, proj, p1, p2, max_qf_proj_enum=0, timeout_ms=budget))
    except TimeoutError as ex:
        print('budget', budget, 'TimeoutError after', round((time.perf_counter() - t) * 1000), 'ms:', ex)
