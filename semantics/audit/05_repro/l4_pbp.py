import json, sys
sys.path.insert(0, "/home/user/Computational-Semantics/src")
sys.path.insert(0, "/home/user/Computational-Semantics")
from tests.fable_harness.m2_witness_builders import build_w3_03a_p_because_p, build_w3_03b_bell_beside_tide
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import eval_noncircular, check_account
for name, b in (("p_because_p", build_w3_03a_p_because_p), ("bell_beside_tide", build_w3_03b_bell_beside_tide)):
    for (d, e, q, cand) in b():
        co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
        vs = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
        va = check_account(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline")
        det = json.loads(va.details_json)
        print(name, "strict NC status:", vs.status, "| strict check_account:", va.status, {k: det.get(k) for k in ("F1","F2","A","NonCircular","NonVacuous","Account")})
