from fable_harness.ir import *
from fable_harness.ir.builders import eq_var_dag
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.roles import infer_respect
ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool")), PortDecl(port_id="y", sort=BoolSort(kind="bool"))]
same=SymFiniteRel(kind="sym_finite_rel", expr=eq_var_dag("x","y"))
org=OrganizationIR(org_id="D", ports=ports, components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="cxy", footprint=["x","y"])],
  boundaries=["b0"], identity_edit="1",
  edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")), EditDecl(edit_id="m", repl=["cxy"], edit_tag=EditRelationReplaceTag(kind="rel_replace"))],
  compose_table=[], relations=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
    RelationEntry(comp_id="cxy", edit_id="1", boundary_id="b0", spec=same), RelationEntry(comp_id="cxy", edit_id="m", boundary_id="b0", spec=same)])
co=validate_static_and_algebra(org, reparameterizations=[])
print("rel_replace identical to baseline -> respect:", infer_respect(QProd(kind="production", target_ports=["y"], partition_map=None), co, [("1","b0"),("m","b0")]))
