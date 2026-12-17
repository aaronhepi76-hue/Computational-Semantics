"""Try (round 2, text-and-code finding 5): one target holding every parameter of X008's two-allele copying
worlds as a component at W0's value, one joint edit per world, one question per world with contract
{id, e_W}; one model and one transport per variant (G reads the passing share t; O passes 1/2), the same
across every job, as line 437 requires. Computes the text's Pres(F) from check_account verdicts.
Run: cd /home/user/Computational-Semantics && PYTHONPATH=src .venv/bin/python .superpowers/bridge/round_2/try/one_target.py [mode] [bounded]
Parameters are X008's (printed by params.py)."""
import json, sys
from fable_harness.ir import load_compact_spec
from fable_harness.kernel import check_account

MODE = sys.argv[1] if len(sys.argv) > 1 else "strengthened_v1"
BOUNDED = len(sys.argv) > 2 and sys.argv[2] == "bounded"
BOUNDGEN = len(sys.argv) > 2 and sys.argv[2] == "boundgen"  # bounds written into each Gen relation, both sides
BASE = dict(p0="1/10", sAA="1", sAa="1", saa="1", t="1/2")
WORLDS = {
    "W1": dict(p0="1/10", sAA="1/2", sAa="1", saa="1", t="1/2"),
    "W2": dict(p0="1/10", sAA="1", sAa="1", saa="1", t="9/10"),
    "W3": dict(p0="1/10", sAA="1/2", sAa="1", saa="1", t="9/10"),
    "W4": dict(p0="1/20", sAA="1/2", sAa="1", saa="1", t="11/20"),
    "W5": dict(p0="1/10", sAA="7/10", sAa="1", saa="4/5", t="1/2"),
}
COMP = {"p0": "Init", "sAA": "KsAA", "sAa": "KsAa", "saa": "Ksaa", "t": "Kt"}


def org(prefix, reads_t):
    x = lambda n: prefix + n
    P = x("p0")
    tt = x("t") if reads_t else "(1/2)"
    rel = (f"{x('p1')} * ({P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')} + (1-{P})*(1-{P})*{x('saa')})"
           f" == {P}*{P}*{x('sAA')} + 2*{P}*(1-{P})*{x('sAa')}*{tt}")
    if BOUNDGEN:
        rng = " and ".join(f"{x(k)} >= 0 and {x(k)} <= 1" for k in ["p0", "sAA", "sAa", "saa"] + (["t"] if reads_t else []))
        rel = f"({rel}) and {rng}"
    ports = {x(k): "real" for k in ["p0", "p1", "sAA", "sAa", "saa", "t"]}
    rels = {prefix + "Gen": rel}
    for k, c in COMP.items():
        rels[prefix + c] = f"{x(k)} == {BASE[k]}"
    edits = ["id"]
    for w, vals in WORLDS.items():
        changed = [k for k in COMP if vals[k] != BASE[k]]
        edits.append({"edit_id": x("e" + w), "kind": "rel_replace", "repl": [prefix + COMP[k] for k in changed]})
        for k in changed:
            rels[f"{prefix}{COMP[k]}@{x('e' + w)}"] = f"{x(k)} == {vals[k]}"
    comps = {prefix + c: [x(k)] for k, c in COMP.items()}
    gen_fp = [x(k) for k in ["p0", "p1", "sAA", "sAa", "saa"]] + ([x("t")] if reads_t else [])
    comps[prefix + "Gen"] = gen_fp
    if BOUNDED:
        for k in ["p0", "sAA", "sAa", "saa", "t"]:
            if k == "t" and not reads_t and prefix:
                pass
            rels[prefix + "Lo_" + k] = f"{x(k)} >= 0"
            rels[prefix + "Hi_" + k] = f"{x(k)} <= 1"
            comps[prefix + "Lo_" + k] = [x(k)]
            comps[prefix + "Hi_" + k] = [x(k)]
    o = {"org_id": "ORG_" + (prefix or "T"), "identity_edit": "id", "ports": ports, "components": comps,
         "edits": edits, "relations": rels}
    if MODE == "strengthened_v2":
        o["assigns"] = {x("p1"): prefix + "Gen", **{x(k): prefix + c for k, c in COMP.items()}}
    return o


def check(variant, reads_t, w):
    pre = variant + "_"
    names = ["p0", "p1", "sAA", "sAa", "saa", "t"]
    DOM = [f"{h}_{k}" for k in ["p0", "sAA", "sAa", "saa", "t"] for h in ("Lo", "Hi")]
    comps = list(COMP.values()) + ["Gen"] + (DOM if BOUNDED else [])
    cand = {
        "candidate_id": "cand_" + variant, "cfs_semantics_mode": MODE,
        "model_org": org(pre, reads_t),
        "transport": {"glossary": {
            "port_glossary": {n: pre + n for n in names} if reads_t else {n: pre + n for n in names},
            "comp_glossary": {c: pre + c for c in comps},
            "edit_glossary": {"id": "id", **{"e" + v: pre + "e" + v for v in WORLDS}},
        }},
        "active_gamma": [pre + c for c in list(COMP.values()) + ["Gen"]],
    }
    if BOUNDED:
        cand["subnetwork_background"] = [pre + c for c in DOM]
    if MODE == "strengthened_v2":
        cand["restatement_judgment"] = [{"judgment": "no_component_restates", "stated_by": "try script (not a person)",
                                          "statement": "stated only to run the mode; not a judgment anyone made",
                                          "restating_components": []}]
    spec = {"target_org": org("", True),
            "question": {"question_id": "q_" + w, "cfs_semantics_mode": MODE,
                         "query": {"kind": "production", "target_ports": ["p1"]},
                         "contract_pairs": ["id", "e" + w], "auto_exclude_other_edits": True},
            "candidate": cand}
    if BOUNDED:
        spec["target_org"]["components"]  # present
    b = load_compact_spec(spec)
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, indices=b.indices)
    d = json.loads(v.details_json) if v.details_json else {}
    ce = v.counterexample.model_dump() if v.counterexample is not None else None
    wit = None
    if ce:
        wit = {"kind": type(v.counterexample).__name__, "subset": ce.get("subset_U"), "pair": ce.get("pair") or ce.get("edit_id"),
               "y": [(z["port_id"], f"{z['value']['num']}/{z['value']['den']}") for z in ce.get("y_witness", []) or []],
               "x": [(z["port_id"], f"{z['value']['num']}/{z['value']['den']}") for z in ce.get("x_witness", []) or []]}
    return v.status, d.get("conjunct_status"), wit


if __name__ == "__main__":
    print("mode", MODE, "bounded", BOUNDED, "boundgen", BOUNDGEN)
    res = {}
    for var, rt in (("G", True), ("O", False)):
        for w in WORLDS:
            try:
                st, cs, wit = check(var, rt, w)
            except Exception as e:
                st, cs, wit = "error", None, f"{type(e).__name__}: {e}"[:400]
            res[(var, w)] = st
            print(var, w, st, cs, wit)
    F = list(WORLDS)
    pres = [v for v in ("G", "O") if all(res[(v, w)] == "certified" for w in F)]
    print("Pres(F) over", F, "=", pres)
    for w in F:
        print(" Pres({%s}) =" % w, [v for v in ("G", "O") if res[(v, w)] == "certified"])
