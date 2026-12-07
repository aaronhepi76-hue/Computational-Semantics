from functools import lru_cache
from fable_harness.ir import MCP_TOOLS, audit_json_schema_invariants
def resolved_object_depth(schema):
    defs = schema.get("$defs", {})
    def d(node, stack):
        if isinstance(node, dict):
            if "$ref" in node:
                name = node["$ref"].split("/")[-1]
                if name in stack: return 0
                return d(defs[name], stack | {name})
            best = 0
            for k, v in node.items():
                if k == "$defs": continue
                best = max(best, d(v, stack))
            return best + (1 if node.get("type") == "object" else 0)
        if isinstance(node, list):
            return max([d(v, stack) for v in node] or [0])
        return 0
    return d(schema, frozenset())
for name,(i,o) in MCP_TOOLS.items():
    s=i.model_json_schema()
    print(f"{name:28s} audit.max_static_depth={audit_json_schema_invariants(s)['max_static_depth']:2d}  ref-resolved object nesting={resolved_object_depth(s):2d}")
