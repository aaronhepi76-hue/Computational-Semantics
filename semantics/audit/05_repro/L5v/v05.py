import json, sys
from fable_harness.ir import *
from fable_harness.ir.mcp_schemas import RegisterThetaInput
print("recursionlimit", sys.getrecursionlimit())
def chain(n):
    ev=[f"e{i}" for i in range(n)]
    return dict(history_id="h", events=ev, precedes=[dict(before_event=ev[i], after_event=ev[i+1]) for i in range(n-1)], active_routes=[])
for n in (900, 1000, 5000):
    try:
        HistoryRecord.model_validate(chain(n)); print(n,"accepted")
    except RecursionError as e: print(n,"RecursionError")
    except Exception as e: print(n, type(e).__name__)
print(RegisterThetaInput.model_fields.keys())
payload=json.dumps({"theta":{"occurrences":[],"histories":[chain(3000)],"selection_episodes":[],"construction_witnesses":[],"induction_episodes":[],"deployments":[]}})
try:
    RegisterThetaInput.model_validate_json(payload); print("json accepted")
except RecursionError: print("json RecursionError (not ValidationError)")
except Exception as e: print("json", type(e).__name__)
