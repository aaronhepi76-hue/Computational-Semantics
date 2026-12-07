import json
from jsonschema import Draft202012Validator
from fable_harness.ir import *
from fable_harness.ir.schema_adapters import desugar_prefix_items
import fable_harness.ir.schema_adapters as sa
print([n for n in dir(sa) if not n.startswith("_")])
s=desugar_prefix_items(QuestionIR.model_json_schema())
Draft202012Validator.check_schema(s)
q=QuestionIR(question_id="q", org_handle="h", baseline_boundary="b0", contract_pairs=[("1","b0")], scope_exclusions=[], query=QProd(kind="production", target_ports=["x"], partition_map=None), obligations_O=[], contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1")
wire=q.model_dump(mode="json")
print("model wire vs desugared schema errors:", len(list(Draft202012Validator(s).iter_errors(wire))))
d=dict(wire); d["contract_pairs"]=[{"edit_id":"1","boundary_id":"b0"}]
print("desugared instance vs desugared schema errors:", len(list(Draft202012Validator(s).iter_errors(d))))
try: QuestionIR.model_validate(d); print("model accepts desugared instance")
except Exception as e: print("model rejects desugared instance:", str(e).splitlines()[0])
# history_pairs naming
from fable_harness.ir.mcp_schemas import RegisterThetaInput
s2=desugar_prefix_items(RegisterThetaInput.model_json_schema())
print(json.dumps(s2["$defs"]["SelectionThetaRecord"]["properties"]["history_pairs"])[:300])
