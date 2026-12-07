import time
import z3
from common import *
from fable_harness.kernel.roles import projections_equal
def run(name, co, ports, f1, f2, **kw):
    t = time.perf_counter()
    try:
        r = projections_equal(co, ports, f1, f2, **kw)
        print(name, 'RETURNED', r, round((time.perf_counter() - t) * 1000, 1), 'ms')
    except TimeoutError as ex:
        print(name, 'TIMEOUT', round((time.perf_counter() - t) * 1000, 1), 'ms', str(ex)[:70])
for budget in (200, 2000, 20000):
    co = make_co([('e', EnumSort(kind='enum', symbols=[f's{k}' for k in range(64)])), ('i', IntSort(kind='int', lower_bound=0, upper_bound=None))])
    ev, iv = co.port_vars['e'][0], co.port_vars['i'][0]
    f = z3.And(ev == co.enum_constructors['e']['s0'], (iv % -3) == 1)
    for k in range(2000):
        f = z3.Or(f, iv < -100 - k)
    run(f'or2k budget={budget}', co, ['i'], f, f, timeout_ms=budget)
for budget in (1, 50, 5000):
    co = make_co([('bv', FiniteSetSort(kind='finite_set', universe_size=10)), ('u', BoolSort(kind='bool'))])
    bv, u = co.port_vars['bv'][0], co.port_vars['u'][0]
    ch = z3.And(u, z3.Extract(0, 0, bv) == 1)
    for _ in range(20000): ch = z3.Not(ch)
    run(f'bv20k budget={budget}', co, ['u'], ch, ch, max_qf_proj_enum=0, timeout_ms=budget)
print('---- not20k cases')
for budget in (1, 5000):
    e4 = [(f'e{k}', EnumSort(kind='enum', symbols=['a', 'b', 'c', 'd'])) for k in range(3)]
    co = make_co(e4 + [('u', BoolSort(kind='bool'))])
    f = z3.And(co.port_vars['e0'][0] == co.enum_constructors['e0']['a'], co.port_vars['u'][0])
    for _ in range(20000): f = z3.Not(f)
    run(f'not20k_bool budget={budget}', co, ['u'], f, f, max_qf_proj_enum=0, timeout_ms=budget)
