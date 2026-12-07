import time
from fable_harness.ir.verdicts import TrajectoryBoundT2
def T(l,e,e0,n): return TrajectoryBoundT2(metric_name="m", lipschitz_lambda=l, step_defect_eps=e, initial_error_e0=e0, steps_n=n, reactive_step_index=None)
for args in [(10.0,1.0,1.0,400),(2.0,1.0,1.0,2000),(1e200,1.0,1e200,1)]:
    try: print(args, T(*args).compute_bound())
    except Exception as ex: print(args, type(ex).__name__, ex)
t=time.time(); T(1.0,1.0,1.0,20_000_000).compute_bound(); print("n=2e7 secs", round(time.time()-t,2))
