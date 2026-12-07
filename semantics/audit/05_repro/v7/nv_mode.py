import sys, json
sys.path.insert(0, "/home/user/Computational-Semantics")
from fable_harness.kernel import validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import check_account
from tests.fable_harness.m2_witness_builders import build_w3_03a_p_because_p
_, (d, e, q, cand) = build_w3_03a_p_because_p()
q2 = q.model_copy(update={"cfs_semantics_mode": "strict_baseline"})
co_d = validate_static_and_algebra(d); co_e = validate_static_and_algebra(e)
print("question mode strict, cand mode", cand.cfs_semantics_mode)
v = check_account(co_d, co_e, q2, cand)
print("no override ->", v.status, v.cfs_semantics_mode, json.loads(v.details_json).get("warnings"))
v = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
print("override strict ->", v.status, v.cfs_semantics_mode)
for s in getattr(v, "sub_verdicts", []) or []:
    print("  sub", getattr(s, "claim_name", None), s.cfs_semantics_mode)
print([f for f in type(v).model_fields])
