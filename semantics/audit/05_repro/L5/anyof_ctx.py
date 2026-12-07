import json
from collections import Counter
from fable_harness.ir import MCP_TOOLS, transform_schema_for_anthropic
def walk(node, path, out):
    if isinstance(node, dict):
        if "anyOf" in node:
            other = set(node) - {"anyOf","title","description"}
            out.append((path, sorted(other)))
        for k,v in node.items(): walk(v, path+[k], out)
    elif isinstance(node, list):
        for i,v in enumerate(node): walk(v, path+[str(i)], out)
for name,(i,o) in MCP_TOOLS.items():
    s=i.model_json_schema()
    out=[]; walk(s, [], out)
    items_level=[p for p,_ in out if p and p[-1]=="items" or (len(p)>=1 and "items" in p[-1:])]
    colocated=[(p,o) for p,o in out if o]
    props=[p for p,_ in out if len(p)>=2 and p[-2]=="properties"]
    print(f"{name:28s} anyOf_total={len(out):2d} as-property={len(props):2d} under-items/other={len(out)-len(props):2d} colocated_with_other_keywords={colocated[:2]}")
