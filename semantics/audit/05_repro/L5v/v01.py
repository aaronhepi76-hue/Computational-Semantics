from fable_harness.ir import *
from fable_harness.ir.builders import ExprBuilder, eq_var_dag
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.roles import infer_respect
ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool")), PortDecl(port_id="y", sort=BoolSort(kind="bool"))]
b=ExprBuilder(); b.neq(b.var("x"), b.var("y")); neq=b.build()
def mk(repl, extra=None):
    rels=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
          RelationEntry(comp_id="cxy", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_var_dag("x","y"))),
          RelationEntry(comp_id="cxy", edit_id="m", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=neq))]
    return OrganizationIR(org_id="D", ports=ports,
      components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="cxy", footprint=["x","y"])],
      boundaries=["b0"], identity_edit="1",
      edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
             EditDecl(edit_id="m", repl=repl, edit_tag=EditRelationReplaceTag(kind="rel_replace"))],
      compose_table=[], relations=rels)
for repl in ([], ["cx"], ["cxy"]):
    org=mk(repl)
    co=validate_static_and_algebra(org, reparameterizations=[])
    eff=co.get_effective_rel_spec("cxy","m","b0")
    q=QProd(kind="production", target_ports=["y"], partition_map=None)
    print("repl=",repl,"accepted; dead entry:", eff==co.get_effective_rel_spec("cxy","1","b0"),
          "respect {1,m}:", infer_respect(q, co, [("1","b0"),("m","b0")])[0],
          "respect {1}:", infer_respect(q, co, [("1","b0")])[0])
