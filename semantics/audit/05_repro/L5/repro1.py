"""Repro: IR validation gaps."""
from pydantic import ValidationError
from fable_harness.ir import *
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.roles import infer_respect

def show(label, fn):
    try:
        r = fn()
        print(f"[ACCEPTED] {label}: {r!r}"[:300])
    except ValidationError as e:
        print(f"[REJECTED-ValidationError] {label}: {e.errors()[0]['msg'][:160]}")
    except Exception as e:
        print(f"[RAISED {type(e).__name__}] {label}: {str(e)[:200]}")

# 1. rel_replace with repl == [] (spec: len(repl) >= 1 required)
ports=[PortDecl(port_id="x", sort=BoolSort(kind="bool")), PortDecl(port_id="y", sort=BoolSort(kind="bool"))]
comps=[CompDecl(comp_id="cx", footprint=["x"]), CompDecl(comp_id="cxy", footprint=["x","y"])]
rels=[RelationEntry(comp_id="cx", edit_id="1", boundary_id="b0", spec=FullRel(kind="full_rel")),
      RelationEntry(comp_id="cxy", edit_id="1", boundary_id="b0", spec=SymFiniteRel(kind="sym_finite_rel", expr=eq_var_dag("x","y")))]
def mk_org():
    return OrganizationIR(org_id="D", ports=ports, components=comps, boundaries=["b0"], identity_edit="1",
        edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity")),
               EditDecl(edit_id="noop", repl=[], edit_tag=EditRelationReplaceTag(kind="rel_replace"))],
        compose_table=[], relations=rels)
show("OrganizationIR rel_replace with repl=[]", lambda: mk_org().edits[1])
co = validate_static_and_algebra(mk_org(), reparameterizations=[])
print("validate_static_and_algebra accepted; infer_respect(QProd(['y']), C={1,noop}) =",
      infer_respect(QProd(kind="production", target_ports=["y"], partition_map=None), co, [("1","b0"),("noop","b0")]))
print("  vs C={1} only:", infer_respect(QProd(kind="production", target_ports=["y"], partition_map=None), co, [("1","b0")]))

# 2. partition_map duplicate keys with conflicting labels (I-05 requires key uniqueness)
show("QProd partition_map duplicate key", lambda: QProd(kind="production", target_ports=["y"],
     partition_map=[([bool_val(True)], "HIGH"), ([bool_val(True)], "LOW")]))
# 3. value_map duplicate conflicting keys
show("PortMapEntry value_map duplicate key", lambda: PortMapEntry(target_port="w", source_ports=["x"],
     value_map=[([bool_val(True)], bool_val(True)), ([bool_val(True)], bool_val(False))], expr_map=None))
# 4. VerdictEnvelope inconsistent status/payload
idx = DeclaredIndices(grain_l="g", boundary_beta="b", continuity_omega="o", contract_id="C", standard_or_metric=None)
show("VerdictEnvelope status=timeout counterexample=None", lambda: VerdictEnvelope(claim_name="x", status="timeout", indices=idx, cfs_semantics_mode="strengthened_v1", given=[], unsettled_reasons=[], counterexample=None, details_json="").status)
show("VerdictEnvelope status=refuted counterexample=None", lambda: VerdictEnvelope(claim_name="x", status="refuted", indices=idx, cfs_semantics_mode="strengthened_v1", given=[], unsettled_reasons=[], counterexample=None, details_json="").status)
show("VerdictEnvelope status=unsettled unsettled_reasons=[]", lambda: VerdictEnvelope(claim_name="x", status="unsettled", indices=idx, cfs_semantics_mode="strengthened_v1", given=[], unsettled_reasons=[], counterexample=None, details_json="").status)
show("VerdictEnvelope status=conditional_certified given=[]", lambda: VerdictEnvelope(claim_name="x", status="conditional_certified", indices=idx, cfs_semantics_mode="strengthened_v1", given=[], unsettled_reasons=[], counterexample=None, details_json="").status)
show("VerdictEnvelope status=certified with TimeoutDiagnostic", lambda: VerdictEnvelope(claim_name="x", status="certified", indices=idx, cfs_semantics_mode="strengthened_v1", given=[], unsettled_reasons=[], counterexample=TimeoutDiagnostic(kind="timeout_diagnostic", stage="s", elapsed_ms=1, limit_ms=1, partial_subset_checked=[]), details_json="").status)
show("VerdictEnvelope details_json not JSON", lambda: VerdictEnvelope(claim_name="", status="certified", indices=idx, cfs_semantics_mode="strengthened_v1", given=[], unsettled_reasons=[], counterexample=None, details_json="{not json").details_json)
# 5. QId obs_value arity; QRule query_state arity
show("QId obs_value arity mismatch (2 ports, 1 value)", lambda: QId(kind="identification", obs_ports=["x","y"], feature_expr=eq_var_dag("x","y"), obs_value=[bool_val(True)], mode="fibre").obs_value)
# 6. AnchorMapEntry empty target comps; duplicate source ports
show("AnchorMapEntry target_comps=[]", lambda: AnchorMapEntry(model_comp="k", target_comps=[]))
show("AnchorMapEntry target_comps duplicates", lambda: AnchorMapEntry(model_comp="k", target_comps=["a","a"]))
show("PortMapEntry source_ports duplicates", lambda: PortMapEntry(target_port="w", source_ports=["x","x"], value_map=None, expr_map=eq_var_dag("x","x")).source_ports)
# 7. contract_pairs duplicates in QuestionIR
show("QuestionIR duplicate contract_pairs + target_ports dupes", lambda: QuestionIR(question_id="q", org_handle="h", baseline_boundary="b0", contract_pairs=[("1","b0"),("1","b0")], scope_exclusions=[], query=QProd(kind="production", target_ports=["y","y"], partition_map=None), obligations_O=[], contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1").contract_pairs)
# 8. Whitespace-only identifiers accepted in some places, rejected in others
show("ExprVar port_id='  '", lambda: ExprVar(kind="var", port_id="  "))
show("OrganizationIR boundary ' ' and org_id ''", lambda: OrganizationIR(org_id="", ports=ports, components=[CompDecl(comp_id="cx", footprint=["x"])], boundaries=[" "], identity_edit="1", edits=[EditDecl(edit_id="1", repl=[], edit_tag=EditIdentityTag(kind="identity"))], compose_table=[], relations=[RelationEntry(comp_id="cx", edit_id="1", boundary_id=" ", spec=FullRel(kind="full_rel"))]).boundaries)
# 9. EditCompDeleteTag duplicates
show("EditCompDeleteTag duplicate ids", lambda: EditCompDeleteTag(kind="comp_delete", deleted_comp_ids=["cx","cx"]))
# 10. TrajectoryBoundT2 reactive_step_index > steps_n / negative
show("TrajectoryBoundT2 reactive_step_index=-5", lambda: TrajectoryBoundT2(metric_name="m", lipschitz_lambda=1.0, step_defect_eps=0.0, initial_error_e0=0.0, steps_n=2, reactive_step_index=-5).reactive_step_index)
# 11. ReplayLogEntry non-hex sha
show("ReplayLogEntry non-hex sha256", lambda: ReplayLogEntry(seq_no=0, timestamp_utc="x", tool_name="t", cfs_semantics_mode="strengthened_v1", input_sha256="z"*64, input_payload_json="", output_sha256="z"*64, output_handle="", verdict_status="handle_ok", is_error=False, random_seed=None, runtime_versions="").input_sha256[:8])
# 12. ToolHandleOutput is_error True with non-empty handle
show("ToolHandleOutput is_error=True handle=org_sha256:...", lambda: ToolHandleOutput(handle="org_sha256:"+"0"*64, is_error=True, summary="", echo_json="").is_error)
