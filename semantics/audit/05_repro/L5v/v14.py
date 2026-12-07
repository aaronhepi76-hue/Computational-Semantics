from fable_harness.ir import *
from fable_harness.ir.builders import eq_var_dag
ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool")), PortDecl(port_id="y", sort=BoolSort(kind="bool"))]
for org_id,b in (("", " "),):
    try:
        OrganizationIR(org_id=org_id, ports=ports, components=[CompDecl(comp_id="c", footprint=["x","y"])], boundaries=[b], identity_edit="1",
          edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))], compose_table=[],
          relations=[RelationEntry(comp_id="c", edit_id="1", boundary_id=b, spec=FullRel(kind="full_rel"))]); print("org_id='' and boundary=' ' ACCEPTED")
    except Exception as e: print("REJECTED", e)
try: PortDecl(port_id=" ", sort=BoolSort(kind="bool")); print("port ' ' accepted")
except Exception as e: print("port ' ' rejected")
try:
    ExprFiniteForAll
except NameError:
    from fable_harness.ir.expr_dag import ExprFiniteForAll
import pydantic
try:
    ExprFiniteForAll.model_validate({"kind":"finite_forall","bound_var":"i","lo":5,"hi":1,"body_nodes":[{"kind":"const_bool","value":True}],"body_root":0})
except pydantic.ValidationError as e:
    print("forall range err:", e.errors()[0]["msg"][:80], "| ctx error type:", type(e.errors()[0].get("ctx",{}).get("error")).__name__)
except Exception as e: print(type(e).__name__, e)
