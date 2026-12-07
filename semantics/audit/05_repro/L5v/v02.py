from fable_harness.ir import *
from fable_harness.ir.mcp_schemas import PoseQuestionInput
from fable_harness.ir.builders import eq_var_dag
def tryit(label, f):
    try:
        f(); print(label, "ACCEPTED")
    except Exception as e:
        print(label, "REJECTED", type(e).__name__, str(e)[:100])
T=GroundBool(kind="bool", value=True); F=GroundBool(kind="bool", value=False)
tryit("QProd dup partition_map", lambda: QProd(kind="production", target_ports=["x"], partition_map=[([T],"HIGH"),([T],"LOW")]))
tryit("PortMapEntry conflicting value_map", lambda: PortMapEntry(target_port="y", source_ports=["x"], value_map=[([T],T),([T],F)], expr_map=None))
h1=HistoryRecord(history_id="h", events=["a","b"], precedes=[CausalEdge(before_event="a", after_event="b")], active_routes=[])
h2=HistoryRecord(history_id="h", events=["a","b"], precedes=[CausalEdge(before_event="b", after_event="a")], active_routes=[])
o1=OccurrenceThetaRecord(occ_id="o1", production_org_id="P1", current_org_id="C", grain_l="g", boundary_beta="b", continuity_omega="w", provenance_source="theta_given")
o2=o1.model_copy(update={"production_org_id":"P2"})
tryit("Theta dup history_id/occ_id", lambda: ThetaInterface(occurrences=[o1,o2], histories=[h1,h2], selection_episodes=[], construction_witnesses=[], induction_episodes=[], deployments=[]))
se=ScopeExclusion(edit_id="a", reason_kind="physical_scope", rationale="r")
di=DeclaredIndices(grain_l="g", boundary_beta="b", continuity_omega="w", contract_id="C1", standard_or_metric=None)
tryit("ScopeLedgerEntry dup scope_exclusions", lambda: ScopeLedgerEntry(entry_id="e", timestamp_event="t", indices=di, contract_pairs=[("1","b0")], scope_exclusions=[se,se], normal_conditions_desc="", failure_events_preceding=[]))
q=QProd(kind="production", target_ports=["x"], partition_map=None)
tryit("QuestionIR dup contract_pairs", lambda: QuestionIR(question_id="q", org_handle="h", baseline_boundary="b0", contract_pairs=[("1","b0"),("1","b0")], scope_exclusions=[], query=q, obligations_O=[], contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1"))
tryit("QuestionIR dup scope_exclusions", lambda: QuestionIR(question_id="q", org_handle="h", baseline_boundary="b0", contract_pairs=[("1","b0")], scope_exclusions=[se,se], query=q, obligations_O=[], contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1"))
tryit("PoseQuestionInput dup scope_exclusions", lambda: PoseQuestionInput(org_handle="h", question_id="q", baseline_boundary="b0", contract_pairs=[("1","b0")], scope_exclusions=[se,se], query=q, obligations_O=[], contract_provenance="declared", cfs_semantics_mode="strengthened_v1"))
