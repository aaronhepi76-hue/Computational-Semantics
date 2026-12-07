import json
from jsonschema import Draft202012Validator
from fable_harness.ir.base import StrictModel
from fable_harness.ir.schema_adapters import transform_schema_for_anthropic
from fable_harness.ir import MCP_TOOLS
class M(StrictModel):
    pattern: str
    maximum: int
t=transform_schema_for_anthropic(M.model_json_schema())
print(json.dumps(t)[:300])
try: Draft202012Validator.check_schema(t); print("schema ok")
except Exception as e: print("SchemaError:", str(e).splitlines()[0][:120])
KW={"minimum","maximum","exclusiveMinimum","exclusiveMaximum","multipleOf","minLength","maxLength","pattern","maxItems","minItems","description","type","additionalProperties"}
hits=set()
def walk(n):
    if isinstance(n,dict):
        for k,v in n.items():
            if k in ("properties","$defs") and isinstance(v,dict):
                hits.update(set(v)&KW)
            walk(v)
    elif isinstance(n,list):
        for v in n: walk(v)
for name,(i,o) in MCP_TOOLS.items():
    walk(i.model_json_schema()); walk(o.model_json_schema())
print("colliding names in current IR:", hits)
