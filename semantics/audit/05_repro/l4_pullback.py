"""Scope-restricted pi: D has y and a faithful sensor ys (ys = y, never edited in C).
E models y through the sensor reading. On every solution in C, pi is injective on y,
but ker(pi) is not inside ker(psi_Q) over all of X_D."""
import json, sys
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
from fable_harness.ir import *  # noqa
from tests.fable_harness.m2_witness_builders import int_val, _var_dag
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import check_query_fidelity, check_account
bs = IntRangeSort(kind="int_range", lo=0, hi=1)
R = lambda c, e, rows: RelationEntry(comp_id=c, edit_id=e, boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(v) for v in r] for r in rows]))
d = OrganizationIR(org_id="D", ports=[PortDecl(port_id=p, sort=bs) for p in ("x","y","ys")],
    components=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="claw", footprint=["x","y"]), CompDecl(comp_id="csens", footprint=["y","ys"])],
    boundaries=["b0"], identity_edit="1",
    edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
           EditDecl(edit_id="set_x1", repl=["cx"], edit_tag=EditPortSetTag(kind="port_set", port_id="x", assigned_comp_id="cx", target_values=[int_val(1)]))],
    compose_table=[], relations=[R("cx","1",[[0]]), R("cx","set_x1",[[1]]), R("claw","1",[[0,0],[1,1]]), R("csens","1",[[0,0],[1,1]])])
q = QuestionIR(question_id="q", org_handle="D", baseline_boundary="b0", contract_pairs=[("1","b0"),("set_x1","b0")], scope_exclusions=[],
    query=QProd(kind="production", target_ports=["y"], partition_map=None), obligations_O=["o"], contract_provenance="declared",
    inferred_respect="production", cfs_semantics_mode="strengthened_v1")
e = OrganizationIR(org_id="E", ports=[PortDecl(port_id=p, sort=bs) for p in ("xe","ye")],
    components=[CompDecl(comp_id="kx", footprint=["xe"]), CompDecl(comp_id="ky", footprint=["xe","ye"])],
    boundaries=["b0"], identity_edit="1",
    edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
           EditDecl(edit_id="set_x1", repl=["kx"], edit_tag=EditPortSetTag(kind="port_set", port_id="xe", assigned_comp_id="kx", target_values=[int_val(1)]))],
    compose_table=[], relations=[R("kx","1",[[0]]), R("kx","set_x1",[[1]]), R("ky","1",[[0,0],[1,1]])])
t = TransportIR(transport_id="t", src_org_id="D", dst_org_id="E",
    tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in ("1","set_x1")], sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
    lam=[AnchorMapEntry(model_comp="kx", target_comps=["cx"]), AnchorMapEntry(model_comp="ky", target_comps=["claw","csens"])],
    pi=[PortMapEntry(target_port="xe", source_ports=["x"], value_map=None, expr_map=_var_dag("x")),
        PortMapEntry(target_port="ye", source_ports=["ys"], value_map=None, expr_map=_var_dag("ys"))])
for mode in ("strengthened_v1", "strict_baseline"):
    cand = CandidateAccountIR(candidate_id="c", question_handle="q", model_org=e, transport=t, active_gamma=["kx","ky"],
        subnetwork_background=[], assembly_background=[], boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode=mode)
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
    v = check_query_fidelity(co_d, co_e, q, cand)
    print(mode, "(A):", v.status, type(v.counterexample).__name__, getattr(v.counterexample, "defect_kind", None),
          getattr(v.counterexample, "z1_witness", None), getattr(v.counterexample, "z2_witness", None))
    va = check_account(co_d, co_e, q, cand)
    print("   check_account:", va.status, {k: json.loads(va.details_json).get(k) for k in ("F1","F2","A","NonCircular","NonVacuous")})
