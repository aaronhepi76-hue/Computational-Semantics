"""Z3 non-separable NC++ branch: whole-answer compare + touches_factor_i can still credit another factor's variation.
Tide factor: k_d(d) source, k_tide(q,d) clamps q=1 for every d. Edit combo (rel_replace) sets k_d to d=0 AND k_rope to rope=0.
Projection on q is unchanged by combo; only bell changes."""
import json, sys
sys.path.insert(0, "/home/user/Computational-Semantics/src")
from fable_harness.ir import *
from fable_harness.kernel import validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import check_account
import fable_harness.kernel.f2_a_nc_nv as f2m
pi_kind = sys.argv[1]            # "expr" or "vmap" (pi(rope) as value_map)
force_z3 = len(sys.argv) > 2 and sys.argv[2] == "z3"
bs = IntRangeSort(kind="int_range", lo=0, hi=1)
eq_rows = [[int_val(0), int_val(0)], [int_val(1), int_val(1)]]
def var(p):
    b = ExprBuilder(); b.var(p); return b.build()
def org(oid, pre):
    t, dd, r, bl = f"{pre}_tide", f"{pre}_d", f"{pre}_rope", f"{pre}_bell"
    eds = [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
           EditDecl(edit_id="combo", repl=[dd, r], edit_tag=EditRelationReplaceTag(kind="rel_replace")),
           EditDecl(edit_id="del_tide", repl=[t], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=[t]))]
    rels = [RelationEntry(comp_id=t, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id=dd, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id=dd, edit_id="combo", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id=r, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id=r, edit_id="combo", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id=bl, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=eq_rows))]
    return OrganizationIR(org_id=oid, ports=[PortDecl(port_id=p, sort=bs) for p in ("q", "d", "rope", "bell")],
        components=[CompDecl(comp_id=t, footprint=["q", "d"]), CompDecl(comp_id=dd, footprint=["d"]),
                    CompDecl(comp_id=r, footprint=["rope"]), CompDecl(comp_id=bl, footprint=["rope", "bell"])],
        boundaries=["b0"], identity_edit="1", edits=eds, compose_table=[], relations=rels)
d = org("D_c", "j"); e = org("E_c", "k")
edits = ["1", "combo", "del_tide"]
q = QuestionIR(question_id="q_c", org_handle="D_c", baseline_boundary="b0",
    contract_pairs=[(a, "b0") for a in edits], scope_exclusions=[],
    query=QProd(kind="production", target_ports=["q", "bell"], partition_map=None),
    obligations_O=["explain_tide_and_bell"], contract_provenance="declared", inferred_respect="production",
    cfs_semantics_mode="strengthened_v1")
rope_pm = (PortMapEntry(target_port="rope", source_ports=["rope"], value_map=[([int_val(0)], int_val(0)), ([int_val(1)], int_val(1))], expr_map=None)
           if pi_kind == "vmap" else PortMapEntry(target_port="rope", source_ports=["rope"], value_map=None, expr_map=var("rope")))
t = TransportIR(transport_id="t_c", src_org_id="D_c", dst_org_id="E_c",
    tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in edits], sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
    lam=[AnchorMapEntry(model_comp=f"k_{n}", target_comps=[f"j_{n}"]) for n in ("tide", "d", "rope", "bell")],
    pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=var(p)) for p in ("q", "d", "bell")] + [rope_pm])
cand = CandidateAccountIR(candidate_id="cand_c", question_handle="q_c", model_org=e, transport=t,
    active_gamma=["k_tide", "k_d", "k_rope", "k_bell"], subnetwork_background=[], assembly_background=[],
    boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode="strengthened_v1")
if force_z3:
    f2m.try_finite_eval_noncircular_answers = lambda *a, **k: None
co_d = validate_static_and_algebra(d); co_e = validate_static_and_algebra(e)
v = check_account(co_d, co_e, q, cand)
print(f"pi(rope)={pi_kind} force_z3={force_z3} Account={v.status}", json.dumps({k: json.loads(v.details_json).get(k) for k in ("F1","F2","A","NonCircular","NonVacuous","nc_failed_clause")}))
if v.counterexample is not None: print("  ", str(v.counterexample)[:300])
