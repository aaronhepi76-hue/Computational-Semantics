from fable_harness.ir import *
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.roles import infer_respect
ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool")), PortDecl(port_id="y", sort=BoolSort(kind="bool"))]
b=ExprBuilder(); b.neq(b.var("x"), b.var("y")); neq=b.build()
org=OrganizationIR(org_id="D", ports=ports,
    components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="cxy", footprint=["x","y"])],
    boundaries=["b0"], identity_edit="1",
    edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
           # intended: replace mechanism cxy (y = x  ->  y != x), but repl left empty
           EditDecl(edit_id="m", repl=[], edit_tag=EditRelationReplaceTag(kind="rel_replace"))],
    compose_table=[],
    relations=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
               RelationEntry(comp_id="cxy", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_var_dag("x","y"))),
               RelationEntry(comp_id="cxy", edit_id="m", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=neq))])
co = validate_static_and_algebra(org, reparameterizations=[])
eff = co.get_effective_rel_spec("cxy", "m", "b0")
print("IR + validate_static_and_algebra: ACCEPTED")
print("effective L_cxy(m,b0) is the baseline (x == y) relation, supplied (x != y) entry is dead:",
      eff == co.get_effective_rel_spec("cxy", "1", "b0"))
print("infer_respect(QProd(['y']), {(1,b0),(m,b0)}) ->", infer_respect(QProd(kind="production", target_ports=["y"], partition_map=None), co, [("1","b0"),("m","b0")])[0])
