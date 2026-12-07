"""W4-01 mutation probe: give D_pri a different baseline I/O table (u1 = NOT x1) and rerun the W4-01 test body."""
import sys
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
import z3
from fable_harness.ir import ExprBuilder, RelationEntry, SymFiniteRel, GroundBool
from fable_harness.kernel import validate_static_and_algebra
import tests.fable_harness.m2_witness_builders as mb
import tests.fable_harness.test_w4_kernel as w4

orig = mb.build_deriv9_par_vs_pri_or
def mutant():
    d_par, d_pri = orig()
    b = ExprBuilder(); b.eq(b.var("u1"), b.not_(b.var("x1")))
    rels = [r if not (r.comp_id == "cu1" and r.edit_id == "1") else
            RelationEntry(comp_id="cu1", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=b.build()))
            for r in d_pri.relations]
    return d_par, d_pri.model_copy(update={"relations": rels})

# Show the mutant's baseline I/O really differs from D_par at (x1=1, x2=0)
d_par, d_pri = mutant()
for name, d in (("par", d_par), ("pri_mutant", d_pri)):
    co = validate_static_and_algebra(d)
    s = z3.Solver(ctx=co.ctx); s.add(co.sol_formula("1", "b0"))
    s.add(co.eq_port_val("x1", GroundBool(kind="bool", value=True)), co.eq_port_val("x2", GroundBool(kind="bool", value=False)))
    assert s.check() == z3.sat
    print(name, "baseline y at (x1=T,x2=F):", co.decode_port_val(s.model(), "y").value)

w4.build_deriv9_par_vs_pri_or = mutant
w4.test_w4_01_derivation9_parallel_vs_priority_or_wiring()
print("test_w4_01 PASSED on mutant whose baseline I/O table differs from D_par")
