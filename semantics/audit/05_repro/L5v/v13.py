from fable_harness.ir import *
from fable_harness.ir.builders import ExprBuilder
from fable_harness.ir.schema_adapters import compute_ir_handle
b=ExprBuilder(); b.and_(b.var("x"), b.var("y")) if hasattr(b,"and_") else b.neq(b.var("x"), b.var("y")); d=b.build()
h0=compute_ir_handle("org", d)
print(type(d.nodes[2]).__name__, d.nodes[2].model_fields.keys())
try:
    d.nodes[2].left = 7; print("mutation accepted silently")
except Exception as e: print("mutation rejected", type(e).__name__)
print("handle changed:", compute_ir_handle("org", d)!=h0)
try: ExprDAG.model_validate(d); print("revalidate (instance) ok")
except Exception as e: print("revalidate instance rejects:", type(e).__name__)
try: ExprDAG.model_validate(d.model_dump()); print("revalidate dump ok")
except Exception as e: print("revalidate dump rejects:", type(e).__name__)
