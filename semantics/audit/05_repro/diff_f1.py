"""Differential test: verify_f1_portfolio (finite fast path and Z3 path) vs pure-python oracle."""

from __future__ import annotations

import json
import random
import sys
import traceback

sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")

import fable_harness.kernel.f1_portfolio as f1_mod
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra, verify_f1_portfolio
from fable_harness.ir.verdicts import F1Counterexample
from gen import f1_oracle, f1_subset, gen_faithful, gen_instance

N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
MAXK = int(sys.argv[3]) if len(sys.argv) > 3 else 4
FAITH = int(sys.argv[4]) if len(sys.argv) > 4 else 1
SYM = bool(int(sys.argv[5])) if len(sys.argv) > 5 else False

_orig_fin = f1_mod.try_finite_verify_f1_portfolio


def run(inst, mode, use_fast, sym):
    co_d = validate_static_and_algebra(inst.d_org)
    co_e = validate_static_and_algebra(inst.e_org)
    if not use_fast:
        f1_mod.try_finite_verify_f1_portfolio = lambda *a, **k: None
    try:
        v = verify_f1_portfolio(co_d, co_e, inst.transport, inst.gamma, inst.pairs,
                                subnetwork_background=inst.sub_bg, cfs_semantics_mode=mode,
                                caps=KernelResourceCaps(per_call_timeout_ms=20000, per_loop_timeout_ms=60000))
    finally:
        f1_mod.try_finite_verify_f1_portfolio = _orig_fin
    return v


rng = random.Random(SEED)
stats = {"cases": 0, "mismatch_status": 0, "bad_cex": 0, "nonminimal": 0, "errors": 0, "timeouts": 0, "refuted": 0}
examples = []
stage_ct = {}
i = 0
while stats["cases"] < N:
    i += 1
    inst = (gen_faithful(rng, max_k=MAXK, sym=SYM) if FAITH else gen_instance(rng, max_k=MAXK, sym=SYM))
    if inst is None:
        continue
    try:
        validate_static_and_algebra(inst.d_org)
        validate_static_and_algebra(inst.e_org)
    except Exception:
        continue
    stats["cases"] += 1
    for mode in ("strengthened_v1", "strict_baseline"):
        ok_or, fails = f1_oracle(inst, mode)
        for use_fast in (True, False):
            try:
                v = run(inst, mode, use_fast, False)
            except Exception as exc:  # noqa: BLE001
                stats["errors"] += 1
                examples.append(("error", i, mode, use_fast, repr(exc)[:300]))
                continue
            if v.status == "timeout":
                stats["timeouts"] += 1
                continue
            got_ok = v.status == "certified"
            for st in json.loads(v.details_json).get("stages_used", []):
                stage_ct[(use_fast, st, got_ok)] = stage_ct.get((use_fast, st, got_ok), 0) + 1
            if not got_ok:
                stats["refuted"] += 1
            if got_ok != ok_or:
                stats["mismatch_status"] += 1
                examples.append(("status", i, mode, use_fast, v.status, ok_or, fails[:3], v.details_json[:300]))
                continue
            if not got_ok:
                cex = v.counterexample
                if not isinstance(cex, F1Counterexample):
                    continue
                U = list(cex.subset_U)
                pair = (cex.edit_id, cex.boundary_id)
                okU, dU = f1_subset(inst, U, pair[0], pair[1], mode)
                if okU:
                    stats["bad_cex"] += 1
                    examples.append(("bad_cex", i, mode, use_fast, pair, U, cex.direction))
                    continue
                min_sz = min(len(u) for (p, u, d) in fails if p == pair)
                if len(U) != min_sz:
                    stats["nonminimal"] += 1
                    examples.append(("nonminimal", i, mode, use_fast, pair, U, min_sz, [(u, d) for (p, u, d) in fails if p == pair and len(u) == min_sz][:2]))

print(json.dumps(stats))
for k_, v_ in sorted(stage_ct.items(), key=str): print(k_, v_)
for e in examples[:25]:
    print(e)
