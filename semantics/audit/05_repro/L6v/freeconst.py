import z3
from common import *
from fable_harness.kernel.roles import projections_equal
for sort in (IntRangeSort(kind='int_range', lo=0, hi=1), IntSort(kind='int', lower_bound=None, upper_bound=None)):
    co = make_co([('x', sort)])
    x = co.port_vars['x'][0]
    k = z3.Int('k_nonport', co.ctx)   # free constant that is not a port
    dom = co.all_domain_constraints()
    for cap in (64, 0):
        r = projections_equal(co, ['x'], z3.And(dom, x == k), dom, max_qf_proj_enum=cap)
        print(type(sort).__name__, 'cap', cap, '->', r)
