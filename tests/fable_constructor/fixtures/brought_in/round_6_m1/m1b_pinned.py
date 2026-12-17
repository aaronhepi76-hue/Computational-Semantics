"""Round 6 evidence reader: ask the checker, not arithmetic, whether a refutation exists with every parameter
pinned to one world's state (readings r2 and r3 of M1). Pins are added as conjuncts of each Gen relation (both
sides; t only on sides that read t), the way m1b.py adds bounds. Each call has a single-pair contract so that a pin
cannot contradict the other pair's Kt. Run with PYTHONPATH=src. Writes out_pinned_<MODE>.json."""
import json, os, sys, time
MODE = sys.argv[1] if len(sys.argv) > 1 else "strengthened_v1"
sys.argv = [sys.argv[0], MODE, "all", "probes"]
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import m1b as M
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account
import lang1 as L
PIN = {}
orig_gen_rel = M.gen_rel
def pinned_gen_rel(x, reads_t):
    rel = orig_gen_rel(x, reads_t)
    keys = ["p0", "sAA", "sAa", "saa"] + (["t"] if reads_t else [])
    return rel + "".join(f" and {x(k)} == {PIN[k]}" for k in keys) if PIN else rel
M.gen_rel = pinned_gen_rel
def run(variant, amap, w, pair, pin_world):
    PIN.clear(); PIN.update(M.BASE if pin_world == "W0" else M.WORLDS[pin_world])
    target, _ = M.org("", True)
    cand, _, _ = M.candidate(variant, amap)
    spec = {"target_org": target,
            "question": {"question_id": "q_" + w, "cfs_semantics_mode": MODE,
                         "query": {"kind": "production", "target_ports": ["p1"]},
                         "contract_pairs": [pair], "auto_exclude_other_edits": True},
            "candidate": cand}
    t0 = time.time()
    try:
        b = load_compact_spec(spec)
        v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
        d = L.verdict_details(v)
        fr = lambda z: f"{z['value']['num']}/{z['value']['den']}" if isinstance(z.get("value"), dict) and "num" in z["value"] else str(z.get("value"))
        raw = v.counterexample.model_dump() if v.counterexample is not None else {}
        zw = {z["port_id"]: fr(z) for z in (raw.get("z_witness") or [])}
        ce = d.get("counterexample") or {}
        ce["z"] = zw; ce["direction"] = raw.get("direction")
        return {"status": v.status, "F1": (d.get("conjunct_status") or {}).get("F1"), "ce": ce if raw else None,
                "secs": round(time.time() - t0, 2)}
    except Exception as e:
        return {"status": "error", "error": f"{type(e).__name__}: {e}"[:300]}
out = []
maps = {"G": None, **{k: (v if v != "glossary" else "glossary") for k, v in M.MAPS_ALL.items() if not k.startswith("_")}}
for name, amap in maps.items():
    variant = "G" if name == "G" else "O"
    for w in M.WORLDS:
        for pair, pin_world in (("id", "W0"), ("e" + w, w)):
            r = run(variant, amap, w, pair, pin_world)
            r.update({"variant": name, "job": w, "pair": pair, "pinned_to": pin_world})
            out.append(r)
            ce = r.get("ce") or {}
            print(f"{name:13s} job {w:3s} pair {pair:4s} pinned {pin_world:3s}: {r['status']:9s} F1={r.get('F1')} "
                  f"at={ce.get('pair')} dir={ce.get('direction')} y={ce.get('y')} z={ce.get('z')} {r.get('error','')}", flush=True)
json.dump(out, open(os.path.join(HERE, f"out_pinned_{MODE}.json"), "w"), indent=1, default=str)
