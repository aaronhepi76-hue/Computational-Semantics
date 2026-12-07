import json
from jsonschema import Draft202012Validator
from fable_harness.ir.sorts import GroundInt, GroundBool
from fable_harness.ir.mcp_schemas import CheckAccountInput
from fable_harness.ir.schema_adapters import compute_ir_handle
def chk(M, payload):
    v=Draft202012Validator(M.model_json_schema()); ok=v.is_valid(payload)
    try: m=M.model_validate_json(json.dumps(payload)); res=repr(m.model_dump().get("value", "accepted"))
    except Exception as e: res="REJECTED"
    print(M.__name__, payload, "-> model:", res, "| schema-valid:", ok)
chk(GroundInt, {"kind":"int","value":"5"}); chk(GroundInt, {"kind":"int","value":True}); chk(GroundBool, {"kind":"bool","value":"off"}); chk(GroundBool, {"kind":"bool","value":0})
a=GroundInt.model_validate_json('{"kind":"int","value":"5"}'); b=GroundInt.model_validate_json('{"kind":"int","value":5}')
print("same handle:", compute_ir_handle("x",a)==compute_ir_handle("x",b))
print(list(CheckAccountInput.model_fields))
