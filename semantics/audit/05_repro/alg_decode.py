import z3
from common import *
from fable_harness.ir import real_val
co = make_co([('h', RealSort(kind='real', nonnegative=True, strictly_positive=False))])
h = co.port_vars['h'][0]
s = z3.Solver(ctx=co.ctx); s.add(h * h == 2, h >= 0); print(s.check())
m = s.model(); print('model value', m.eval(h), type(m.eval(h)).__name__)
gv = co.decode_port_val(m, 'h'); print('decoded', gv)
s2 = z3.Solver(ctx=co.ctx); s2.add(h * h == 2, co.eq_port_val('h', gv)); print('decoded witness satisfies h*h==2 ?', s2.check())
