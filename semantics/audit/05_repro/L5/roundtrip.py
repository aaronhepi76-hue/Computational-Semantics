import json, sys
sys.path.insert(0, "/home/user/Computational-Semantics")
from jsonschema import Draft202012Validator
from pydantic import ValidationError
from fable_harness.ir import *
from tests.fable_harness import witness_builders as wb
orgs = []
orgs.append(wb.build_derivation10_P(include_set_occ=True)[0]); orgs.append(wb.build_derivation10_clamp()[0]); orgs.append(wb.build_derivation10_mod6()[0])
orgs.append(wb.build_xor_masker()[0]); orgs.append(wb.build_collider_trap()[0]); orgs.append(wb.build_shadow_qfnra()[0])
orgs.append(wb.build_shadow_discrete()[0]); orgs.append(wb.build_two_balance_qflra()[0]); orgs.extend(wb.build_mod5_or_mod3_qflia())
schema = OrganizationIR.model_json_schema()
v = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
tx = Draft202012Validator(transform_schema_for_anthropic(schema))
for o in orgs:
    js = json.loads(o.model_dump_json())
    errs = list(v.iter_errors(js)); txe = list(tx.iter_errors(js))
    rt = OrganizationIR.model_validate_json(o.model_dump_json()) == o
    print(f"{o.org_id:20s} schema_errs={len(errs)} transformed_errs={len(txe)} roundtrip_eq={rt} handle_stable={compute_ir_handle('org', OrganizationIR.model_validate(js))==compute_ir_handle('org', o)}")

# desugared schema vs model wire format
q = QuestionIR(question_id="q", org_handle="org_sha256:"+"0"*64, baseline_boundary="b0", contract_pairs=[("1","b0")],
    scope_exclusions=[], query=QProd(kind="production", target_ports=["y"], partition_map=[([bool_val(True)], "T")]),
    obligations_O=[], contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1")
ds = desugar_prefix_items(QuestionIR.model_json_schema())
inst = json.loads(q.model_dump_json())
print("model-wire instance vs desugared schema errors:", len(list(Draft202012Validator(ds).iter_errors(inst))))
# an LLM decoding under the desugared schema produces objects:
inst2 = dict(inst); inst2["contract_pairs"] = [{"edit_id":"1","boundary_id":"b0"}]
inst2["query"] = dict(inst["query"]); inst2["query"]["partition_map"] = [{"values":[{"kind":"bool","value":True}],"label":"T"}]
print("desugared-form instance vs desugared schema errors:", len(list(Draft202012Validator(ds).iter_errors(inst2))))
try:
    QuestionIR.model_validate(inst2); print("QuestionIR accepts desugared form")
except ValidationError as e:
    print("QuestionIR rejects desugared-form payload:", e.error_count(), "errors; first:", e.errors()[0]["loc"], e.errors()[0]["msg"])
import fable_harness.ir.schema_adapters as sa
print("public functions in schema_adapters:", [n for n in dir(sa) if not n.startswith("_") and callable(getattr(sa,n))])
