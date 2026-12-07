import time, z3
from common import *
from fable_harness.kernel.roles import projections_equal
co = make_co([('bv', FiniteSetSort(kind='finite_set', universe_size=12)), ('u', BoolSort(kind='bool'))])
bv, u = co.port_vars['bv'][0], co.port_vars['u'][0]
f1 = z3.And(u == (z3.Extract(0, 0, bv) == 1))
f2 = z3.And(u == (z3.Extract(1, 1, bv) == 1))
for rnd in range(4):
    t = time.perf_counter()
    for _ in range(500):
        projections_equal(co, ['u'], f1, f2, max_qf_proj_enum=0)
    print('after', (rnd + 1) * 500, 'calls: ctx registered names =', len(co.ctx._fable_used_var_names), 'env seq =', co.ctx._fable_env_seq, 'ms/call =', round((time.perf_counter() - t) * 1000 / 500, 2))
