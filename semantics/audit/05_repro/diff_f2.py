import json, random, sys, collections
sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")
import fable_harness.kernel.f2_a_nc_nv as f2_mod
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import check_f2_and_tau
from gen import gen_faithful, gen_instance, f2_oracle
N = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); sym = bool(int(sys.argv[3]))
orig = f2_mod.try_finite_f2_pairs
stats = collections.Counter(); ex = []
cases = 0
while cases < N:
    inst = gen_faithful(rng, max_k=4, sym=sym, p_perturb=0.1) if rng.random() < 0.7 else gen_instance(rng, max_k=4, sym=sym)
    if inst is None: continue
    try:
        co_d = validate_static_and_algebra(inst.d_org); co_e = validate_static_and_algebra(inst.e_org)
    except Exception: continue
    cases += 1
    # E side for F2: gamma + sub_bg (as assembly background)
    e_comps = inst.gamma + inst.sub_bg
    ok_or, pair, kind = f2_oracle(inst, e_comps)
    for use_fast in (True, False):
        if not use_fast: f2_mod.try_finite_f2_pairs = lambda *a, **k: None
        try:
            v = check_f2_and_tau(co_d, co_e, inst.transport, inst.gamma, inst.pairs, assembly_background=inst.sub_bg,
                                 caps=KernelResourceCaps(per_call_timeout_ms=20000, per_loop_timeout_ms=60000))
        except Exception as e:
            stats["error"] += 1; ex.append(("err", repr(e)[:200])); continue
        finally:
            f2_mod.try_finite_f2_pairs = orig
        if v.status == "timeout": stats["timeout"] += 1; continue
        got = v.status == "certified"
        stats[("ok" if got == ok_or else "MISMATCH", use_fast, ok_or)] += 1
        if got != ok_or: ex.append((use_fast, ok_or, pair, kind, v.details_json))
print(sorted(stats.items(), key=str))
for e in ex[:10]: print(e)
