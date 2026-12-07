import json
from fable_harness.ir import MCP_TOOLS, MCP_PHASE_SCHEDULE, audit_json_schema_invariants, ExprDAG
def count_anyof(node):
    c=0
    if isinstance(node, dict):
        if "anyOf" in node: c+=1
        for v in node.values(): c+=count_anyof(v)
    elif isinstance(node, list):
        for v in node: c+=count_anyof(v)
    return c
rows=[]
for name,(i,o) in MCP_TOOLS.items():
    s=i.model_json_schema(); so=o.model_json_schema()
    st=audit_json_schema_invariants(s,name)
    sto=audit_json_schema_invariants(so,name)
    print(f"{name:30s} in_bytes={st['bytes']:6d} opt={st['opt']} unions={st['union_param_count']} anyOf_nodes={count_anyof(s)} bounds={st['numeric_string_constraints']} raw={st['anthropic_raw_strict_ok']} | out={o.__name__} bytes={sto['bytes']} unions={sto['union_param_count']} depth_in={st['max_static_depth']}")
s=ExprDAG.model_json_schema(); st=audit_json_schema_invariants(s,"ExprDAG")
print("ExprDAG", st['bytes'], st['defs_count'], st['oneOf_count'], st['anyOf_count'], st['has_ref_cycle'], st['numeric_string_constraints'], st['max_static_depth'], st['union_param_count'])
