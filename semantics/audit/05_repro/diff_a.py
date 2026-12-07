import json, random, sys, collections, itertools
sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")
import fable_harness.kernel.f2_a_nc_nv as f2_mod
from fable_harness.ir import QuestionIR, QProd, CandidateAccountIR
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import check_query_fidelity
from gen import gen_faithful, gen_instance, sol, apply_pi
N = int(sys.argv[1]); rng = random.Random(int(sys.argv[2])); sym = bool(int(sys.argv[3]))
orig = f2_mod.try_finite_query_fidelity
stats = collections.Counter(); ex = []

def oracle(inst, T, e_comps):
    v_e = sorted({w for k in e_comps for w in inst.e_fp[k]})
    xd = [dict(zip(inst.d_dom, vals)) for vals in itertools.product(*inst.d_dom.values())]
    pre = {}
    for z in xd:
        y = apply_pi(inst, z, v_e)
        if y is None: continue
        pre.setdefault(y, set()).add(tuple(z[t] for t in T))
    if any(len(s) > 1 for s in pre.values()):
        return False, "factorization_collapse"
    for a, b in inst.pairs:
        sd = sol(inst.d_dom, inst.d_fp, inst.d_rel, inst.d_repl, list(inst.d_fp), list(inst.d_dom), a, b)
        ans_p = {tuple(z[t] for t in T) for z in sd}
        se = sol(inst.e_dom, inst.e_fp, inst.e_rel, inst.e_repl, e_comps, v_e, inst.tau[a], inst.sig[b])
        ans_e = set()
        for y in se:
            yt = tuple(y[w] for w in v_e)
            if yt not in pre: return False, "answer_mismatch(unmapped)"
            ans_e |= pre[yt]
        if ans_e != ans_p: return False, "answer_mismatch"
    return True, None

cases = 0
while cases < N:
    inst = gen_faithful(rng, max_k=4, sym=sym, p_perturb=0.1) if rng.random() < 0.7 else gen_instance(rng, max_k=4, sym=sym, partial_pi=False)
    if inst is None: continue
    try:
        co_d = validate_static_and_algebra(inst.d_org); co_e = validate_static_and_algebra(inst.e_org)
    except Exception: continue
    T = sorted(rng.sample(list(inst.d_dom), rng.randint(1, 2)))
    q = QuestionIR(question_id="q", org_handle=inst.d_org.org_id, baseline_boundary="b0", contract_pairs=inst.pairs,
                   scope_exclusions=[], query=QProd(kind="production", target_ports=T, partition_map=None), obligations_O=["o"],
                   contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1")
    cand = CandidateAccountIR(candidate_id="c", question_handle="q", model_org=inst.e_org, transport=inst.transport,
                              active_gamma=inst.gamma, subnetwork_background=[], assembly_background=inst.sub_bg,
                              boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode="strengthened_v1")
    cases += 1
    ok_or, why = oracle(inst, T, inst.gamma + inst.sub_bg)
    for use_fast in (True, False):
        if not use_fast: f2_mod.try_finite_query_fidelity = lambda *a, **k: None
        try:
            v = check_query_fidelity(co_d, co_e, q, cand, caps=KernelResourceCaps(per_call_timeout_ms=20000, per_loop_timeout_ms=60000))
        except Exception as e:
            stats[("error", use_fast)] += 1; ex.append(("err", use_fast, repr(e)[:300])); continue
        finally:
            f2_mod.try_finite_query_fidelity = orig
        if v.status == "timeout": stats["timeout"] += 1; continue
        got = v.status == "certified"
        stats[("ok" if got == ok_or else "MISMATCH", use_fast, ok_or)] += 1
        if got != ok_or: ex.append((cases, use_fast, ok_or, why, T, v.details_json[:300]))
print(sorted(stats.items(), key=str))
for e in ex[:12]: print(e)
