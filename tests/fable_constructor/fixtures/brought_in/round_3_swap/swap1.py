"""Swap trial 1. Copy of round_2/try/anchored.py with three switches.
Run: cd /home/user/Computational-Semantics && PYTHONPATH=src .venv/bin/python .superpowers/bridge/round_3/swap/run/swap1.py MODE boundgen LAM PORT TRANSPORT
LAM: comma list of target components for O_Gen's anchor; PORT: port|noport; TRANSPORT: anchor|glossary"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
LAM = sys.argv[3].split(","); PORT = sys.argv[4] == "port"; TRANS = sys.argv[5]
sys.argv = sys.argv[:3]
import one_target as T
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account
COMPO = {k: c for k, c in T.COMP.items() if k != "t"}
KEYS = ["p0", "p1", "sAA", "sAa", "saa"] + (["t"] if PORT else [])

def org_o():
    x = lambda n: "O_" + n
    P = x("p0")
    rel = (f"{x('p1')} * ({P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')} + (1-{P})*(1-{P})*{x('saa')})"
           f" == {P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')}*(1/2)")
    if T.BOUNDGEN:
        rel = f"({rel}) and " + " and ".join(f"{x(k)} >= 0 and {x(k)} <= 1" for k in ["p0", "sAA", "sAa", "saa"])
    ports = {x(k): "real" for k in KEYS}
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
    return {"org_id": "ORG_O2", "identity_edit": "id", "ports": ports, "components": comps, "edits": edits, "relations": rels}

def check(w):
    if TRANS == "anchor":
        tr = {"transport_id": "tr_O2", "tau": {"id": "id", **{"e" + v: "O_e" + v for v in T.WORLDS}},
              "lam": {"O_Gen": LAM, **{"O_" + c: [c] for c in COMPO.values()}},
              "pi": {"O_" + k: k for k in KEYS}}
    else:
        tr = {"glossary": {"port_glossary": {n: "O_" + n for n in KEYS},
                           "comp_glossary": {c: "O_" + c for c in list(COMPO.values()) + ["Gen"]},
                           "edit_glossary": {"id": "id", **{"e" + v: "O_e" + v for v in T.WORLDS}}}}
    mo = org_o()
    ag = ["O_" + c for c in COMPO.values()] + ["O_Gen"]
    if os.environ.get("X008O"):  # O exactly as one_target.py writes X008's O (t port, Kt component), anchors added
        mo = T.org("O_", False)
        for e in mo["edits"]:
            if isinstance(e, dict): e["edit_id"] = e["edit_id"]
        tr["lam"]["O_Kt"] = ["Kt"]
        tr["pi"]["O_t"] = "t"
        ag = ag + ["O_Kt"]
    cand = {"candidate_id": "cand_O2", "cfs_semantics_mode": T.MODE, "model_org": mo, "transport": tr,
            "active_gamma": ag}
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
    return v.status, {k: d.get("conjunct_status", {}).get(k) for k in ("F1", "F2", "NonCircular", "NonVacuous")}, wit

print("mode", T.MODE, "boundgen", T.BOUNDGEN, "lam", LAM, "port", PORT, "transport", TRANS)
for w in T.WORLDS:
    try:
        print("O", w, *check(w))
    except Exception as e:
        print("O", w, "error", f"{type(e).__name__}: {e}"[:400])
