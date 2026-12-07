import json, pickle, sys, collections
sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra, verify_f1_portfolio
from gen import f1_oracle, f1_subset
found = pickle.load(open(sys.argv[1], "rb"))
stats = collections.Counter(); ex = []
for idx, (inst, mode) in enumerate(found):
    ok_or, fails = f1_oracle(inst, mode)
    for pc, pl in ((1, 5), (5, 20), (20, 60), (50, 150), (99, 300)):
        co_d = validate_static_and_algebra(inst.d_org); co_e = validate_static_and_algebra(inst.e_org)
        try:
            v = verify_f1_portfolio(co_d, co_e, inst.transport, inst.gamma, inst.pairs, subnetwork_background=inst.sub_bg,
                                    cfs_semantics_mode=mode, caps=KernelResourceCaps(per_call_timeout_ms=pc, per_loop_timeout_ms=pl))
        except Exception as e:
            stats["error"] += 1; ex.append(("err", idx, repr(e)[:200])); continue
        if v.status == "timeout": stats[("timeout", pc)] += 1; continue
        got = v.status == "certified"
        stats[("ok" if got == ok_or else "MISMATCH", pc)] += 1
        if got != ok_or: ex.append((idx, mode, pc, ok_or, v.details_json[:200]))
        elif not got:
            c = v.counterexample
            if f1_subset(inst, list(c.subset_U), c.edit_id, c.boundary_id, mode)[0]: stats["bad_cex"] += 1
            elif len(c.subset_U) != min(len(u) for _, u, _ in fails): stats[("nonmin", pc)] += 1
print(sorted(stats.items(), key=str)); [print(e) for e in ex[:10]]
