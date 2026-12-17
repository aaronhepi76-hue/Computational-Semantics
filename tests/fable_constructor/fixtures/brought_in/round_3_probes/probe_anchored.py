"""Try, second part: O written without a passing-share port, its update anchored by an anchor list to the
target's update AND the target's passing-share component (lam: O_Gen -> [Gen, Kt]), so that at each job's
pair the target side carries that world's passing share. Question: do the worlds then separate O's verdicts
(O agrees with the target where t = 1/2, W1 and W5, and not where passing is driven, W2 to W4)?
Run: cd /home/user/Computational-Semantics && PYTHONPATH=src .venv/bin/python .superpowers/bridge/round_2/try/anchored.py [mode] [boundgen]"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.argv = sys.argv[:1] + (sys.argv[1:] or ["strengthened_v1"])
import one_target as T
T.WORLDS = {"W2": T.WORLDS["W2"], "W3": T.WORLDS["W3"], "W3x": dict(p0="1/10", sAA="1/100", sAa="1", saa="1", t="9/10"), "Wc": dict(p0="1/10", sAA="1/100", sAa="1", saa="1", t="1/2"), "Wt": dict(p0="1/2", sAA="1", sAa="1", saa="1", t="51/100"), "Wsa": dict(p0="1/10", sAA="1", sAa="1/2", saa="1", t="1/2")}
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account

COMPO = {k: c for k, c in T.COMP.items() if k != "t"}


def org_o():
    x = lambda n: "O_" + n
    P = x("p0")
    rel = (f"{x('p1')} * ({P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')} + (1-{P})*(1-{P})*{x('saa')})"
           f" == {P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')}*(1/2)")
    if T.BOUNDGEN:
        rel = f"({rel}) and " + " and ".join(f"{x(k)} >= 0 and {x(k)} <= 1" for k in ["p0", "sAA", "sAa", "saa"])
    ports = {x(k): "real" for k in ["p0", "p1", "sAA", "sAa", "saa"]}
    rels = {"O_Gen": rel}
    for k, c in COMPO.items():
        rels["O_" + c] = f"{x(k)} == {T.BASE[k]}"
    edits = ["id"]
    for w, vals in T.WORLDS.items():
        changed = [k for k in COMPO if vals[k] != T.BASE[k]]
        if changed:
            edits.append({"edit_id": x("e" + w), "kind": "rel_replace", "repl": ["O_" + COMPO[k] for k in changed]})
            for k in changed:
                rels[f"O_{COMPO[k]}@{x('e' + w)}"] = f"{x(k)} == {vals[k]}"
        else:
            edits.append({"edit_id": x("e" + w), "kind": "no_op"})
    comps = {"O_" + c: [x(k)] for k, c in COMPO.items()}
    comps["O_Gen"] = [x(k) for k in ["p0", "p1", "sAA", "sAa", "saa"]]
    o = {"org_id": "ORG_O2", "identity_edit": "id", "ports": ports, "components": comps, "edits": edits, "relations": rels}
    if T.MODE == "strengthened_v2":
        o["assigns"] = {x("p1"): "O_Gen", **{x(k): "O_" + c for k, c in COMPO.items()}}
    return o


def check(w):
    cand = {
        "candidate_id": "cand_O2", "cfs_semantics_mode": T.MODE, "model_org": org_o(),
        "transport": {"transport_id": "tr_O2",
                      "tau": {"id": "id", **{"e" + v: "O_e" + v for v in T.WORLDS}},
                      "lam": {"O_Gen": ["Gen", "Kt"], **{"O_" + c: [c] for c in COMPO.values()}},
                      "pi": {"O_" + k: k for k in ["p0", "p1", "sAA", "sAa", "saa"]}},
        "active_gamma": ["O_" + c for c in COMPO.values()] + ["O_Gen"],
    }
    if T.MODE == "strengthened_v2":
        cand["restatement_judgment"] = [{"judgment": "no_component_restates", "stated_by": "try script (not a person)",
                                          "statement": "stated only to run the mode", "restating_components": []}]
    spec = {"target_org": T.org("", True),
            "question": {"question_id": "q_" + w, "cfs_semantics_mode": T.MODE,
                         "query": {"kind": "production", "target_ports": ["p1"]},
                         "contract_pairs": ["id", "e" + w], "auto_exclude_other_edits": True},
            "candidate": cand}
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
    d = json.loads(v.details_json) if v.details_json else {}
    ce = v.counterexample.model_dump() if v.counterexample is not None else None
    wit = None
    if ce:
        wit = {"kind": type(v.counterexample).__name__, "subset": ce.get("subset_U"), "pair": ce.get("pair") or ce.get("edit_id"),
               "y": [(z["port_id"], f"{z['value']['num']}/{z['value']['den']}") for z in ce.get("y_witness", []) or []]}
    return v.status, d.get("conjunct_status"), wit


print("mode", T.MODE, "boundgen", T.BOUNDGEN)
for w in T.WORLDS:
    try:
        print("O2", w, *check(w))
    except Exception as e:
        print("O2", w, "error", f"{type(e).__name__}: {e}"[:500])
