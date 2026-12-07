from fable_harness.ir import *
from fable_harness.ir.verdicts import VerdictEnvelope, TimeoutDiagnostic, NonVacuityDefect
from fable_harness.ir.mcp_schemas import ToolHandleOutput
di=DeclaredIndices(grain_l="g", boundary_beta="b", continuity_omega="w", contract_id="C1", standard_or_metric=None)
td=TimeoutDiagnostic(kind="timeout_diagnostic", stage="s", elapsed_ms=1, limit_ms=1, partial_subset_checked=[])
def V(status, cex=None, unsettled=None, given=None, dj="{}"):
    return VerdictEnvelope(claim_name="c", status=status, indices=di, cfs_semantics_mode="strengthened_v1", given=given or [], unsettled_reasons=unsettled or [], counterexample=cex, details_json=dj)
for lab,f in [("timeout no diag",lambda:V("timeout")),("refuted no cex",lambda:V("refuted")),("unsettled no reasons",lambda:V("unsettled")),("cond_cert no given",lambda:V("conditional_certified")),("certified w/ timeout diag",lambda:V("certified",td)),("bad details_json",lambda:V("certified",dj="{not json")),
  ("THO error with handle",lambda:ToolHandleOutput(handle="org_sha256:"+"0"*64,is_error=True,summary="",echo_json="")),("THO ok with garbage handle",lambda:ToolHandleOutput(handle="xyz",is_error=False,summary="",echo_json=""))]:
    try: f(); print(lab,"ACCEPTED")
    except Exception as e: print(lab,"REJECTED",type(e).__name__)
