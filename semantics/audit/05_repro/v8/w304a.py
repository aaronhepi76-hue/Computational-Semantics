import json
from tests.fable_harness.m2_witness_builders import build_w3_04a_silent_narrowing
from fable_harness.kernel import validate_static_and_algebra, check_account
import fable_harness.kernel as K
print([n for n in dir(K) if "eval_" in n])
d, e, q, cand = build_w3_04a_silent_narrowing()
co_d = validate_static_and_algebra(d); co_e = validate_static_and_algebra(e)
v = check_account(co_d, co_e, q, cand)
print(v.status, type(v.counterexample).__name__, getattr(v.counterexample, "failed_clause", None))
print(json.loads(v.details_json))
nc = K.eval_noncircular(co_d, co_e, q, cand)
print("NC:", nc.status, type(nc.counterexample).__name__, getattr(nc.counterexample,"failed_clause",None))
nv = K.eval_nonvacuous(co_d, co_e, q, cand)
print("NV:", nv.counterexample)
print("d edits", [x.edit_id for x in d.edits])
print("q", q.model_dump() if hasattr(q,"model_dump") else q)
