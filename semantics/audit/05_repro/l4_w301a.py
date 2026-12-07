import json, sys
sys.path.insert(0, "/home/user/Computational-Semantics/src"); sys.path.insert(0, "/home/user/Computational-Semantics")
from tests.fable_harness.m2_witness_builders import build_w3_01a_obs_table
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import eval_noncircular
d, e, q, cand = build_w3_01a_obs_table()
co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
for m in ("strict_baseline", "strengthened_v1"):
    v = eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode=m)
    cx = v.counterexample
    print(m, v.status, getattr(cx, "failed_clause", None), getattr(cx, "clamping_comps", None), getattr(cx, "reason", None))
