import time, sys
import z3
from common import *
from fable_harness.kernel.roles import projections_equal
for budget in [50, 50, 50, 50, 50, 5000, 5000]:
    co = make_co([('bv', FiniteSetSort(kind='finite_set', universe_size=10)), ('u', BoolSort(kind='bool'))])
    bv10, u10 = co.port_vars['bv'][0], co.port_vars['u'][0]
    ch = z3.And(u10, z3.Extract(0, 0, bv10) == 1)
    for _ in range(20000):
        ch = z3.Not(ch)
    t = time.perf_counter()
    try:
        r = projections_equal(co, ['u'], ch, ch, max_qf_proj_enum=0, timeout_ms=budget)
        print(budget, 'RETURNED', r, round((time.perf_counter()-t)*1000,1))
    except TimeoutError as ex:
        print(budget, 'TIMEOUT', round((time.perf_counter()-t)*1000,1), str(ex)[:90])
