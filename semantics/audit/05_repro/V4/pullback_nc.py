import runpy, sys, io, contextlib
sys.argv=["x"]
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    g=runpy.run_path("/tmp/claude-0/s/926410731695/scratchpad/audit/l4_pullback.py")
from fable_harness.kernel.f2_a_nc_nv import eval_noncircular
from fable_harness.kernel.algebra_checks import validate_static_and_algebra
co_d, co_e = validate_static_and_algebra(g["d"]), validate_static_and_algebra(g["e"])
for m in ("strengthened_v1","strict_baseline"):
    v = eval_noncircular(co_d, co_e, g["q"], g["cand"], cfs_semantics_mode=m)
    cx=v.counterexample
    print(m, v.status, type(cx).__name__, getattr(cx,"failed_clause",None), getattr(cx,"reason",None) or getattr(cx,"defect_kind",None))
