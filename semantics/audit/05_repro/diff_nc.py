import json, random, sys, collections
sys.path.insert(0, "/tmp/claude-0/s/926410731695/scratchpad/audit")
import fable_harness.kernel.f2_a_nc_nv as f2_mod
from fable_harness.ir import QuestionIR, QProd, CandidateAccountIR
from fable_harness.kernel import KernelResourceCaps, validate_static_and_algebra
from fable_harness.kernel.f2_a_nc_nv import eval_noncircular
from gen import gen_faithful, gen_instance
N = int(sys.argv[1]); rng = random.Random(int(sys.argv[2]))
orig = f2_mod.try_finite_eval_noncircular_answers
stats = collections.Counter(); ex = []
cases = 0
while cases < N:
    inst = gen_faithful(rng, max_k=4, p_perturb=0.1) if rng.random() < 0.6 else gen_instance(rng, max_k=4, partial_pi=False)
    if inst is None: continue
    # add a second non-identity edit pair sometimes to get variation
    try:
        co_d = validate_static_and_algebra(inst.d_org); co_e = validate_static_and_algebra(inst.e_org)
    except Exception: continue
    T = sorted(rng.sample(list(inst.d_dom), rng.randint(1, 2)))
    q = QuestionIR(question_id="q", org_handle=inst.d_org.org_id, baseline_boundary="b0", contract_pairs=inst.pairs,
                   scope_exclusions=[], query=QProd(kind="production", target_ports=T, partition_map=None), obligations_O=["o"],
                   contract_provenance="declared", inferred_respect="production", cfs_semantics_mode="strengthened_v1")
    cases += 1
    for mode in ("strengthened_v1", "strict_baseline"):
        cand = CandidateAccountIR(candidate_id="c", question_handle="q", model_org=inst.e_org, transport=inst.transport,
                                  active_gamma=inst.gamma, subnetwork_background=[], assembly_background=inst.sub_bg,
                                  boundary_ans_ports_e=[], author_boundary_tag="inside_beta", cfs_semantics_mode=mode)
        res = {}
        for use_fast in (True, False):
            if not use_fast: f2_mod.try_finite_eval_noncircular_answers = lambda *a, **k: None
            try:
                v = eval_noncircular(co_d, co_e, q, cand, caps=KernelResourceCaps(per_call_timeout_ms=20000, per_loop_timeout_ms=60000))
                res[use_fast] = (v.status, json.loads(v.details_json).get("failed_clause"), tuple(json.loads(v.details_json).get("warnings", [])))
            except Exception as e:
                res[use_fast] = ("error", repr(e)[:150], ())
            finally:
                f2_mod.try_finite_eval_noncircular_answers = orig
        same = res[True][0] == res[False][0]
        stats[(mode, "agree" if same else "DISAGREE", res[True][0])] += 1
        if not same: ex.append((cases, mode, T, res, [(w, inst.pi[w]) for w in inst.pi]))
print(sorted(stats.items(), key=str))
for e in ex[:8]: print(e)
