"""NC++ cross-factor shielding: an edit that empties the bell factor makes the circular tide factor 'vary'."""
import json, sys
from fable_harness.ir import *
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import check_account, eval_noncircular
import fable_harness.kernel.f2_a_nc_nv as f2m

with_kill = (sys.argv[1] == "kill") if len(sys.argv) > 1 else True
force_z3 = len(sys.argv) > 2 and sys.argv[2] == "z3"
bs = IntRangeSort(kind="int_range", lo=0, hi=1)
eq_rows = [[int_val(0), int_val(0)], [int_val(1), int_val(1)]]
def var(p):
    b = ExprBuilder(); b.var(p); return b.build()

def org(oid, pre):
    t, r, bl = f"{pre}_tide", f"{pre}_rope", f"{pre}_bell"
    eds = [EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
           EditDecl(edit_id="pull_0", repl=[r], edit_tag=EditPortSetTag(kind="port_set", port_id="rope", assigned_comp_id=r, target_values=[int_val(0)])),
           EditDecl(edit_id="del_tide", repl=[t], edit_tag=EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=[t]))]
    rels = [RelationEntry(comp_id=t, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1), int_val(0)], [int_val(1), int_val(1)]])),
            RelationEntry(comp_id=r, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(1)]])),
            RelationEntry(comp_id=r, edit_id="pull_0", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[[int_val(0)]])),
            RelationEntry(comp_id=bl, edit_id="1", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=eq_rows))]
    if with_kill:
        eds.append(EditDecl(edit_id="kill", repl=[bl], edit_tag=EditRelationReplaceTag(kind="rel_replace")))
        rels.append(RelationEntry(comp_id=bl, edit_id="kill", boundary_id="b0", spec=ExtRel(kind="ext_rel", rows=[])))
    return OrganizationIR(org_id=oid, ports=[PortDecl(port_id=p, sort=bs) for p in ("q", "d", "rope", "bell")],
        components=[CompDecl(comp_id=t, footprint=["q", "d"]), CompDecl(comp_id=r, footprint=["rope"]), CompDecl(comp_id=bl, footprint=["rope", "bell"])],
        boundaries=["b0"], identity_edit="1", edits=eds, compose_table=[], relations=rels)

d = org("D_sh", "j"); e = org("E_sh", "k")
edits = ["1", "pull_0", "del_tide"] + (["kill"] if with_kill else [])
q = QuestionIR(question_id="q_sh", org_handle="D_sh", baseline_boundary="b0",
    contract_pairs=[(a, "b0") for a in edits], scope_exclusions=[],
    query=QProd(kind="production", target_ports=["q", "bell"], partition_map=None),
    obligations_O=["explain_tide_and_bell"], contract_provenance="declared", inferred_respect="production",
    cfs_semantics_mode="strengthened_v1")
t = TransportIR(transport_id="t_sh", src_org_id="D_sh", dst_org_id="E_sh",
    tau=[EditMapEntry(src_edit=a, dst_edit=a) for a in edits], sigma=[BoundaryMapEntry(src_boundary="b0", dst_boundary="b0")],
    lam=[AnchorMapEntry(model_comp=f"k_{n}", target_comps=[f"j_{n}"]) for n in ("tide", "rope", "bell")],
    pi=[PortMapEntry(target_port=p, source_ports=[p], value_map=None, expr_map=var(p)) for p in ("q", "d", "bell")]
       + [PortMapEntry(target_port="rope", source_ports=["rope"], value_map=[([int_val(0)], int_val(0)), ([int_val(1)], int_val(1))], expr_map=None)])
cand = CandidateAccountIR(candidate_id="cand_sh", question_handle="q_sh", model_org=e, transport=t,
    active_gamma=["k_tide", "k_rope", "k_bell"], subnetwork_background=[], assembly_background=[],
    boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode="strengthened_v1")
if force_z3:
    f2m.try_finite_eval_noncircular_answers = lambda *a, **k: None
co_d = validate_static_and_algebra(d); co_e = validate_static_and_algebra(e)
v = check_account(co_d, co_e, q, cand)
print("with_kill=", with_kill, "force_z3_nc=", force_z3, "Account status:", v.status)
print(json.dumps(json.loads(v.details_json), sort_keys=True))
if v.counterexample is not None: print(v.counterexample)
