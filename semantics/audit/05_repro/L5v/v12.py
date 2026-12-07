import sys; sys.path.insert(0,"/tmp/claude-0/s/926410731695/scratchpad/audit/L5v")
from fable_harness.ir import *
from fable_harness.ir.builders import ExprBuilder, eq_var_dag
ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool")), PortDecl(port_id="y", sort=BoolSort(kind="bool"))]
E=OrganizationIR(org_id="E", ports=ports, components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="cxy", footprint=["x","y"])],
  boundaries=["b0"], identity_edit="1", edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))], compose_table=[],
  relations=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")), RelationEntry(comp_id="cxy", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_var_dag("x","y")))])
T=GroundBool(kind="bool", value=True)
t=TransportIR(transport_id="t", src_org_id="D", dst_org_id="NOT_E",
  tau=[EditMapEntry(src_edit="1", dst_edit="GHOST_EDIT")], sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="GHOST_B")],
  lam=[AnchorMapEntry(model_comp="GHOST_COMP", target_comps=[]), AnchorMapEntry(model_comp="cx", target_comps=["k","k"])],
  pi=[PortMapEntry(target_port="GHOST_PORT", source_ports=["s","s"], value_map=[([T,T],T)], expr_map=None)])
try:
    c=CandidateAccountIR(candidate_id="c", question_handle="q", model_org=E, transport=t, active_gamma=["cx"], subnetwork_background=[], assembly_background=[], boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode="strengthened_v1")
    print("CandidateAccountIR ACCEPTED with dangling dst_org_id/tau/sigma/lam/pi and dup target_comps/source_ports")
except Exception as e: print("REJECTED", e)
b=ExprBuilder(); b.var("x"); fx=b.build()
try: QId(kind="identification", obs_ports=["x","y"], feature_expr=fx, obs_value=[T], mode="fibre"); print("QId arity mismatch ACCEPTED")
except Exception as e: print("QId REJECTED", e)
# expr_map free vars subset vs equality
try: PortMapEntry(target_port="w", source_ports=["x","y"], value_map=None, expr_map=fx); print("expr_map free vars {x} != source_ports {x,y} ACCEPTED")
except Exception as e: print("REJECTED", e)
