"""Strict-mode NC: does a timeout in the diagnostic NC++ override an already-decided strict verdict?
Uses a fake clock advancing 1 ms per perf_counter() call inside f2_a_nc_nv."""
import sys, json
sys.path.insert(0, "/home/user/Computational-Semantics")
import fable_harness.kernel.f2_a_nc_nv as f2m
from fable_harness.kernel import validate_static_and_algebra, KernelResourceCaps
from tests.fable_harness.m2_witness_builders import build_w3_03a_p_because_p
_, (d, e, q, cand) = build_w3_03a_p_because_p()
co_d = validate_static_and_algebra(d); co_e = validate_static_and_algebra(e)
force_z3 = len(sys.argv) > 1 and sys.argv[1] == "z3"
if force_z3:
    f2m.try_finite_eval_noncircular_answers = lambda *a, **k: None
class FakeTime:
    def __init__(self): self.t = 0.0; self.calls = 0
    def perf_counter(self):
        self.calls += 1; self.t += 0.001; return self.t
    def __getattr__(self, n):
        import time; return getattr(time, n)
seen = {}
for loop in range(1, 60):
    ft = FakeTime(); f2m.time = ft
    caps = KernelResourceCaps(per_call_timeout_ms=1000, per_loop_timeout_ms=loop)
    v = f2m.eval_noncircular(co_d, co_e, q, cand, cfs_semantics_mode="strict_baseline", caps=caps)
    st = v.status; stage = getattr(v.counterexample, "stage", None)
    key = (st, stage)
    if key not in seen:
        seen[key] = loop
        print(f"loop_cap={loop}ms perf_calls={ft.calls} status={st} stage={stage} details={v.details_json}")
