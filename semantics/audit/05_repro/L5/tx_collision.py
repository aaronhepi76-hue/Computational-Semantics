import json
from jsonschema import Draft202012Validator
from fable_harness.ir import StrictModel, transform_schema_for_anthropic, audit_json_schema_invariants
class Probe(StrictModel):
    pattern: str
    maximum: int
s = Probe.model_json_schema()
t = transform_schema_for_anthropic(s)
print("original properties:", list(s["properties"]), "required:", s["required"])
print("transformed properties:", json.dumps(t["properties"]))
try:
    Draft202012Validator.check_schema(t); print("metaschema ok")
except Exception as e:
    print("metaschema FAIL:", type(e).__name__, str(e).splitlines()[0])
# required still lists the removed properties -> instance can never carry them as typed fields
print("transformed required:", t["required"])
