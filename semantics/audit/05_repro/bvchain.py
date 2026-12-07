import time, sys
import z3
from common import *
from fable_harness.kernel.roles import projections_equal
co = make_co([('bv', FiniteSetSort(kind='finite_set', universe_size=10)), ('u', BoolSort(kind='bool'))])
bv10, u10 = co.port_vars['bv'][0], co.port_vars['u'][0]
ch = z3.And(u10, z3.Extract(0, 0, bv10) == 1)
for _ in range(20000):
    ch = z3.Not(ch)
outs = []
for k in range(int(sys.argv[1])):
    co = make_co([('bv', FiniteSetSort(kind='finite_set', universe_size=10)), ('u', BoolSort(kind='bool'))], ctx=None)
    # rebuild in new ctx
    bv10, u10 = co.port_vars['bv'][0], co.port_vars['u'][0]
    ch = z3.And(u10, z3.Extract(0, 0, bv10) == 1)
    for _ in range(20000):
        ch = z3.Not(ch)
    t = time.perf_counter()
    try:
        r = projections_equal(co, ['u'], ch, ch, max_qf_proj_enum=0, timeout_ms=int(sys.argv[2]))
        outs.append(('RETURNED', r, round((time.perf_counter() - t) * 1000, 1)))
    except TimeoutError as ex:
        outs.append(('TIMEOUT', str(ex)[:60], round((time.perf_counter() - t) * 1000, 1)))
for o in outs: print(o)
