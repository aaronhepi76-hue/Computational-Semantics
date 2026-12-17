"""Round 6 evidence reader: does the checker find a refutation with every parameter pinned to one world's state?
(M1's readings r2 and r3, asked of the checker rather than of arithmetic.) For each world X, the target and the
candidate are built as in m1b.py but with X as the base and no other edit, so the single pair (identity) is X's
state; every parameter is also pinned as a conjunct of each Gen relation (t only on sides that read t), the way
m1b.py adds bounds. A first attempt that kept the original target and a one-edit contract put the pins in
conflict with Kt at the identity pair, which the checker adds; its output is kept as pinned_twopair_attempt_*.txt
and is not used. Run from the repository root with PYTHONPATH=src. Writes out_atstate_<MODE>.json."""
import json, os, sys, time
MODE = sys.argv[1] if len(sys.argv) > 1 else "strengthened_v1"
sys.argv = [sys.argv[0], MODE, "all", "probes"]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import m1b as M
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account
import lang1 as L
ALL = {"W0": dict(M.BASE), **{k: dict(v) for k, v in M.WORLDS.items()}}
PIN = {}
orig = M.gen_rel
M.gen_rel = lambda x, reads_t: orig(x, reads_t) + "".join(
    f" and {x(k)} == {PIN[k]}" for k in ["p0", "sAA", "sAa", "saa"] + (["t"] if reads_t else []))
fr = lambda z: f"{z['value']['num']}/{z['value']['den']}" if isinstance(z.get("value"), dict) and "num" in z["value"] else str(z.get("value"))
def run(variant, amap, X):
    PIN.clear(); PIN.update(ALL[X])
    M.BASE = dict(ALL[X]); M.WORLDS = {}
    target, _ = M.org("", True)
    cand, _, _ = M.candidate(variant, amap)
    spec = {"target_org": target,
            "question": {"question_id": "q_" + X, "cfs_semantics_mode": MODE,
                         "query": {"kind": "production", "target_ports": ["p1"]}, "contract_pairs": ["id"]},
            "candidate": cand}
    t0 = time.time()
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
    d = L.verdict_details(v)
    raw = v.counterexample.model_dump() if v.counterexample is not None else {}
    return {"status": v.status, "conj": d.get("conjunct_status"), "direction": raw.get("direction"),
            "y": {z["port_id"]: fr(z) for z in (raw.get("y_witness") or [])},
            "z": {z["port_id"]: fr(z) for z in (raw.get("z_witness") or [])}, "secs": round(time.time() - t0, 2)}
out = []
maps = {"G": None, **{k: v for k, v in M.MAPS_ALL.items() if not k.startswith("_")}}
for name, amap in maps.items():
    for X in ALL:
        try:
            r = run("G" if name == "G" else "O", amap, X)
        except Exception as e:
            r = {"status": "error", "error": f"{type(e).__name__}: {e}"[:300]}
        r.update({"variant": name, "world": X}); out.append(r)
        print(f"{name:13s} {X:3s} {r['status']:9s} F1={(r.get('conj') or {}).get('F1')} dir={r.get('direction')} "
              f"y={r.get('y')} z={r.get('z')} {r.get('error','')}", flush=True)
json.dump(out, open(os.path.join(HERE, f"out_atstate_{MODE}.json"), "w"), indent=1, default=str)
