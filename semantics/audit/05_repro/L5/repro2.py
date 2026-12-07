import sys, time, json
from pydantic import ValidationError
from fable_harness.ir import *
print("recursionlimit", sys.getrecursionlimit())
for n in (900, 1000, 5000):
    evs=[f"e{i}" for i in range(n)]
    edges=[CausalEdge(before_event=evs[i], after_event=evs[i+1]) for i in range(n-1)]
    try:
        h=HistoryRecord(history_id="h", events=evs, precedes=edges, active_routes=[])
        print(n, "accepted")
    except ValidationError as e:
        print(n, "ValidationError", str(e)[:120])
    except RecursionError as e:
        print(n, "RecursionError (uncaught by pydantic):", str(e)[:80])
# JSON path through the MCP input model
n=3000
payload={"theta":{"occurrences":[],"selection_episodes":[],"construction_witnesses":[],"induction_episodes":[],"deployments":[],
  "histories":[{"history_id":"h","events":[f"e{i}" for i in range(n)],"precedes":[{"before_event":f"e{i}","after_event":f"e{i+1}"} for i in range(n-1)],"active_routes":[]}]}}
try:
    RegisterThetaInput.model_validate_json(json.dumps(payload)); print("RegisterThetaInput accepted")
except ValidationError as e: print("RegisterThetaInput ValidationError")
except RecursionError: print("RegisterThetaInput.model_validate_json -> RecursionError (not a ValidationError)")

# TrajectoryBoundT2.compute_bound
for lam, n in ((10.0, 400), (2.0, 2000)):
    t=TrajectoryBoundT2(metric_name="m", lipschitz_lambda=lam, step_defect_eps=0.1, initial_error_e0=1.0, steps_n=n, reactive_step_index=None)
    try: print(lam, n, "bound=", t.compute_bound())
    except Exception as e: print(lam, n, type(e).__name__, e)
t=TrajectoryBoundT2(metric_name="m", lipschitz_lambda=1e308, step_defect_eps=0.0, initial_error_e0=1.0, steps_n=1, reactive_step_index=None)
print("lam=1e308,n=1 ->", t.compute_bound())
t=TrajectoryBoundT2(metric_name="m", lipschitz_lambda=1e200, step_defect_eps=0.0, initial_error_e0=1e200, steps_n=1, reactive_step_index=None)
print("lam=1e200,e0=1e200,n=1 ->", t.compute_bound())
t=TrajectoryBoundT2(metric_name="m", lipschitz_lambda=0.5, step_defect_eps=0.1, initial_error_e0=1.0, steps_n=20_000_000, reactive_step_index=None)
t0=time.perf_counter(); v=t.compute_bound(); print("n=2e7 took %.2fs -> %r"%(time.perf_counter()-t0, v))
