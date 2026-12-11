"""K2.4: check_account on a case refuted by (F1), with resource caps small enough that a later stage times out.

Cases (both from the existing builders, both refuted by (F1) when uncapped):
  W3-01a  build_w3_01a_obs_table      (F1, F2, A, NonCircular all fail uncapped)
  W3-02a  build_w3_02a_rev_on_prod    (F1, F2, A, NonCircular all fail uncapped)
Caps: KernelResourceCaps(per_call_timeout_ms=PC, per_loop_timeout_ms=PL), other fields at their defaults. The
kernel's timeouts are wall-clock, so the stage that times out depends on machine speed and load; each setting
is therefore run TRIALS times and the outcomes are counted. A setting that is too small times out at (F1)
itself, before any refutation is recorded; the settings below were found by a sweep that is not part of this
script (the sweep is repeated here in coarse form by SWEEP=1 in the environment).
Both modes. LLM-assisted.
"""
import collections
import json
import os
import time

from k2_common import banner, MODES, show_verdict

from fable_harness.kernel import check_account, validate_static_and_algebra
from fable_harness.kernel.f1_portfolio import KernelResourceCaps
from tests.fable_harness.m2_witness_builders import build_w3_01a_obs_table, build_w3_02a_rev_on_prod

TRIALS = 15
cases = [("W3-01a", build_w3_01a_obs_table, [(100, 5), (30, 8)]),
         ("W3-02a", build_w3_02a_rev_on_prod, [(12, 12), (100, 12)])]


def one(builder, mode, caps):
    d, e, q, c = builder()
    co_d, co_e = validate_static_and_algebra(d), validate_static_and_algebra(e)
    t0 = time.perf_counter()
    v = check_account(co_d, co_e, q, c, cfs_semantics_mode=mode, caps=caps)
    return v, (time.perf_counter() - t0) * 1000.0


for name, builder, settings in cases:
    for mode in MODES:
        banner(f"{name} [{mode}] uncapped control")
        v, ms = one(builder, mode, None)
        show_verdict(f"{name} uncapped", v)
        print(f"elapsed_ms: {ms:.1f}")
        for pc, pl in settings:
            caps = KernelResourceCaps(per_call_timeout_ms=pc, per_loop_timeout_ms=pl)
            banner(f"{name} [{mode}] caps per_call={pc} ms, per_loop={pl} ms, {TRIALS} trials")
            tally = collections.Counter()
            example = None
            for _ in range(TRIALS):
                v, _ms = one(builder, mode, caps)
                det = json.loads(v.details_json)
                tally[(v.status, det.get("timed_out_stage"), det.get("F1"), det.get("A"), det.get("Account"))] += 1
                if v.status == "timeout" and det.get("timed_out_stage") not in (None, "F1") and example is None:
                    example = v
            print("(status, timed_out_stage, F1, A, Account): count")
            for k, n in sorted(tally.items(), key=lambda kv: -kv[1]):
                print(f"    {k}: {n}")
            if example is not None:
                show_verdict("first trial with a later-stage timeout", example)

if os.environ.get("SWEEP"):
    banner("coarse sweep, W3-01a, strengthened_v1")
    cnt = collections.Counter()
    for pc in (1, 3, 5, 12, 30, 100):
        for pl in (1, 3, 5, 8, 12, 50, 200):
            v, _ = one(build_w3_01a_obs_table, "strengthened_v1", KernelResourceCaps(per_call_timeout_ms=pc, per_loop_timeout_ms=pl))
            det = json.loads(v.details_json)
            cnt[(v.status, det.get("timed_out_stage"))] += 1
    print(dict(cnt))
