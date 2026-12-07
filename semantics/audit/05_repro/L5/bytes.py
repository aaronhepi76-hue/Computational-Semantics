import json, pydantic, jsonschema, sys
from fable_harness.ir import MCP_TOOLS, ExprDAG, ToolHandleOutput, VerdictEnvelope
print(sys.version, pydantic.VERSION, jsonschema.__version__ if hasattr(jsonschema,'__version__') else '')
def b(s): return len(json.dumps(s)), len(json.dumps(s,separators=(",",":"))), len(json.dumps(s, sort_keys=True, separators=(",",":")))
for name,(i,o) in MCP_TOOLS.items():
    print(name, b(i.model_json_schema()))
print("ExprDAG", b(ExprDAG.model_json_schema()), len(ExprDAG.model_json_schema()["$defs"]))
print("ToolHandleOutput", b(ToolHandleOutput.model_json_schema()))
print("VerdictEnvelope", b(VerdictEnvelope.model_json_schema()))
