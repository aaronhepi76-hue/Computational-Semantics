import json, pickle, sys, collections
sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")
import fable_harness.kernel.f1_portfolio as f1_mod
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra, verify_f1_portfolio
from fable_harness.ir.verdicts import F1Counterexample
from gen import f1_oracle, f1_subset
found = pickle.load(open(sys.argv[1], "rb"))
orig = f1_mod.try_finite_verify_f1_portfolio
stats = collections.Counter(); ex = []
for idx, (inst, mode) in enumerate(found):
    ok_or, fails = f1_oracle(inst, mode)
    for use_fast in (True, False):
        co_d = validate_static_and_algebra(inst.d_org); co_e = validate_static_and_algebra(inst.e_org)
        if not use_fast: f1_mod.try_finite_verify_f1_portfolio = lambda *a, **k: None
        try:
            v = verify_f1_portfolio(co_d, co_e, inst.transport, inst.gamma, inst.pairs, subnetwork_background=inst.sub_bg,
                                    cfs_semantics_mode=mode, caps=KernelResourceCaps(per_call_timeout_ms=20000, per_loop_timeout_ms=60000))
        except Exception as e:
            stats["error"] += 1; ex.append(("err", idx, mode, use_fast, repr(e)[:200])); continue
        finally:
            f1_mod.try_finite_verify_f1_portfolio = orig
        if v.status == "timeout": stats["timeout"] += 1; continue
        got = v.status == "certified"
        d = json.loads(v.details_json)
        stats[("ok" if got == ok_or else "MISMATCH", use_fast, ok_or)] += 1
        if got != ok_or:
            ex.append(("mismatch", idx, mode, use_fast, ok_or, fails[:2], d)); continue
        if not got:
            c = v.counterexample; U = list(c.subset_U)
            okU, _ = f1_subset(inst, U, c.edit_id, c.boundary_id, mode)
            mn = min(len(u) for _, u, _ in fails)
            if okU: stats["bad_cex"] += 1; ex.append(("bad_cex", idx, mode, use_fast, U))
            elif len(U) != mn: stats["nonmin"] += 1; ex.append(("nonmin", idx, mode, use_fast, U, mn, d.get("minimal_subset")))
            else: stats[("min_ok_size", len(U))] += 1
print(sorted(stats.items(), key=str))
for e in ex[:20]: print(e)
