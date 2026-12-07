import json, pickle, sys, hashlib
sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")
import fable_harness.kernel.f1_portfolio as f1_mod
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra, verify_f1_portfolio
found = pickle.load(open(sys.argv[1], "rb"))
pad = [object() for _ in range(int(sys.argv[2]))]  # perturb id() values
f1_mod.try_finite_verify_f1_portfolio = lambda *a, **k: None
out = []
for idx, (inst, mode) in enumerate(found):
    co_d = validate_static_and_algebra(inst.d_org); co_e = validate_static_and_algebra(inst.e_org)
    v = verify_f1_portfolio(co_d, co_e, inst.transport, inst.gamma, inst.pairs, subnetwork_background=inst.sub_bg,
                            cfs_semantics_mode=mode, caps=KernelResourceCaps(per_call_timeout_ms=20000, per_loop_timeout_ms=60000))
    out.append((idx, v.status, v.counterexample.model_dump_json() if v.counterexample else None, v.details_json))
for o in out: print(json.dumps(o))
