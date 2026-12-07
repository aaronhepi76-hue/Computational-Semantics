import z3
import tests.fable_harness.m2_witness_builders as B
import tests.fable_harness.test_w4_kernel as T
from fable_harness.ir import GroundBool
from fable_harness.ir.organization import RelationEntry
from fable_harness.kernel import validate_static_and_algebra
from fable_harness.ir import SymFiniteRel, ExprBuilder
orig = B.build_deriv9_par_vs_pri_or
def mutant():
    d_par, d_pri = orig()
    b = ExprBuilder(); b.eq(b.var("u1"), b.not_(b.var("x1"))); dag = b.build()
    rels = []
    for r in d_pri.relations:
        if r.comp_id == "cu1" and r.edit_id == "1":
            r = RelationEntry(comp_id="cu1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=dag))
        rels.append(r)
    d_pri = d_pri.model_copy(update={"relations": rels})
    return d_par, d_pri
# baseline I/O tables
d_par, d_pri = mutant()
for name, d in (("par", d_par), ("pri_mut", d_pri)):
    co = validate_static_and_algebra(d)
    tab = {}
    for a in (False, True):
        for c in (False, True):
            s = z3.Solver(ctx=co.ctx); s.add(co.sol_formula("1","b0"))
            s.add(co.eq_port_val("x1", GroundBool(kind="bool", value=a)))
            s.add(co.eq_port_val("x2", GroundBool(kind="bool", value=c)))
            assert s.check()==z3.sat
            tab[(a,c)] = co.decode_port_val(s.model(),"y").value
    print(name, tab)
T.build_deriv9_par_vs_pri_or = mutant
T.test_w4_01_derivation9_parallel_vs_priority_or_wiring()
print("test_w4_01 PASSED on mutant")
