import z3
import tests.fable_harness.m2_witness_builders as B
from fable_harness.ir import GroundBool
from fable_harness.kernel import validate_static_and_algebra
d_par, d_pri = B.build_deriv9_par_vs_pri_or()
for name, d in (("par", d_par), ("pri", d_pri)):
    co = validate_static_and_algebra(d)
    tab = {}
    for a in (False, True):
        for c in (False, True):
            s = z3.Solver(ctx=co.ctx); s.add(co.sol_formula("1","b0"))
            s.add(co.eq_port_val("x1", GroundBool(kind="bool", value=a)))
            s.add(co.eq_port_val("x2", GroundBool(kind="bool", value=c)))
            assert s.check()==z3.sat
            m = s.model(); y = co.decode_port_val(m,"y").value
            s.add(co.eq_port_val("y", GroundBool(kind="bool", value=not y)))
            tab[(a,c)] = (y, str(s.check()))
    print(name, tab)
