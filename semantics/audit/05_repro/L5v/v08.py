from fable_harness.ir import MCP_TOOLS, audit_json_schema_invariants
def cnt(node, key, pred=lambda v: True):
    c=0
    if isinstance(node, dict):
        if key in node and pred(node[key]): c+=1
        for v in node.values(): c+=cnt(v,key,pred)
    elif isinstance(node,list):
        for v in node: c+=cnt(v,key,pred)
    return c
for name,(i,o) in MCP_TOOLS.items():
    s=i.model_json_schema(); st=audit_json_schema_invariants(s,name)
    print(f"{name:28s} raw_ok={st['anthropic_raw_strict_ok']!s:5s} maxItems={cnt(s,'maxItems')} minItems>1={cnt(s,'minItems',lambda v: isinstance(v,int) and v>1)} prefixItems={cnt(s,'prefixItems')}")
