import json, sys
sys.path.insert(0, "/home/user/Computational-Semantics")
from fable_harness.kernel import validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import eval_noncircular, check_account
from tests.fable_harness.m2_witness_builders import build_w3_03a_p_because_p
_, (d, e, q, cand) = build_w3_03a_p_because_p()
co_d = validate_static_and_algebra(d); co_e = validate_static_and_algebra(e)
print("E ports:", [p.port_id for p in e.ports], "query:", q.query)
for mode in ("strict_baseline", "strengthened_v1"):
    v = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode=mode)
    print(mode, v.status, v.cfs_semantics_mode, v.details_json)
v = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
print("check_account strict:", v.status, v.cfs_semantics_mode, v.details_json)
