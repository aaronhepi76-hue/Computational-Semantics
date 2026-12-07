import json, pickle, sys, collections, time, itertools
sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")
import z3
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra
from fable_harness.kernel.f1_portfolio import (_stage4_finite_mbqi_cluster, _stage4_lra_cegar_cluster, _stage1_folded_forward,
    compile_port_map_with_defs, ensure_shared_context, _intersecting_subnetwork_bg, _check_f1_single_subset_compiled)
from gen import f1_subset
found = pickle.load(open(sys.argv[1], "rb"))
stats = collections.Counter(); ex = []
caps = KernelResourceCaps(per_call_timeout_ms=20000, per_loop_timeout_ms=60000)
for idx, (inst, mode) in enumerate(found):
    co_d, co_e = ensure_shared_context(validate_static_and_algebra(inst.d_org), validate_static_and_algebra(inst.e_org))
    z_env, _, _ = co_d.make_fresh_port_env("__zz"); y_env, _, _ = co_e.make_fresh_port_env("__yy")
    v_g = sorted({w for k in inst.gamma for w in co_e.comps[k].footprint})
    pi_e, pi_d = compile_port_map_with_defs(co_d, co_e, inst.transport, z_env, target_ports_e=v_g)
    cl = inst.gamma
    sbc = _intersecting_subnetwork_bg(co_e, cl, inst.sub_bg)
    # oracle: any |U|>=3 failing (bg rule for |U|>=3 same in both modes)
    big_fail = [U for sz in range(3, len(cl)+1) for U in itertools.combinations(cl, sz) if not f1_subset(inst, list(U), "1", "b0", mode)[0]]
    fwd_fail = [U for sz in range(3, len(cl)+1) for U in itertools.combinations(cl, sz) if f1_subset(inst, list(U), "1", "b0", mode)[1] == "forward"]
    for name, fn in (("mbqi", _stage4_finite_mbqi_cluster), ("cegar", _stage4_lra_cegar_cluster)):
        t0 = time.perf_counter()
        try:
            if name == "mbqi":
                ok, u, cex = fn(co_d, co_e, inst.transport, cl, sbc, "1", "b0", "1", "b0", 20000, z_env, y_env, pi_e, pi_d, t0_loop=t0, caps=caps)
            else:
                ok, u, cex = fn(co_d, co_e, inst.transport, cl, sbc, "1", "b0", "1", "b0", t0, caps, y_env, z_env=z_env, pi_exprs=pi_e, pi_def_map=pi_d)
        except Exception as e:
            stats[(name, "error")] += 1; ex.append((name, idx, repr(e)[:200])); continue
        if ok is None: stats[(name, "timeout")] += 1; continue
        exp = not big_fail
        if ok != exp:
            stats[(name, "MISMATCH")] += 1; ex.append((name, "mismatch", idx, mode, ok, big_fail[:3], sbc)); continue
        if not ok:
            okU, d = f1_subset(inst, list(u), "1", "b0", mode)
            if okU or len(u) < 3:
                stats[(name, "BAD_U")] += 1; ex.append((name, "badU", idx, mode, u, cex.direction, big_fail[:3]))
            else:
                stats[(name, "ok_fail")] += 1
                if cex.direction != d and not (cex.direction == "backward" and d == "forward"):
                    stats[(name, "dir_diff")] += 1; ex.append((name, "dir", idx, u, cex.direction, d))
        else:
            stats[(name, "ok_pass")] += 1
    # stage1 (only valid without bg)
    if not inst.sub_bg:
        ok1, u1, _ = _stage1_folded_forward(co_d, co_e, inst.transport, cl, [], "1", "b0", "1", "b0", mode, 20000, z_env, pi_e, pi_d)
        all_fwd = [U for sz in range(1, len(cl)+1) for U in itertools.combinations(cl, sz) if f1_subset(inst, list(U), "1", "b0", mode)[1] == "forward"]
        if ok1 != (not all_fwd): stats[("stage1", "MISMATCH")] += 1; ex.append(("stage1", idx, ok1, all_fwd[:3]))
        elif not ok1:
            if f1_subset(inst, u1, "1", "b0", mode)[1] != "forward": stats[("stage1","BAD_U")] += 1; ex.append(("s1bad", idx, u1))
            else: stats[("stage1","ok_fail")] += 1
        else: stats[("stage1","ok_pass")] += 1
print(sorted(stats.items(), key=str))
for e in ex[:20]: print(e)
