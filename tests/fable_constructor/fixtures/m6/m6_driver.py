"""The case of M6 of the constructor bridge (semantics/spec/06_constructor_bridge/09_m6_operators_specification.md,
"the M6 specification"): files the sources, statements and inputs, has the family of operators applied in the guarded
process, files every output (statement, duplicate or refusal), refuses the directed operator, files the two families
of variants, runs the checker cells (M3's L2 route, both configurations) and the runner cells (runner_m6), files the
pair families, replays the statements and runner cells, and derives the report from the record with
fable_constructor.retention and fable_constructor.variation.

Fixture code for a test. It imports M2's, M3's and M4's fixture code read-only. Writer: the M6 build agent
(LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
SRC_DIR = os.path.join(REPO, "src")
for p in (os.path.join(FIX, "m4"), os.path.join(FIX, "m3"), os.path.join(FIX, "m2"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import lang_m6 as L4  # noqa: E402
import runner_m6 as R6  # noqa: E402

from fable_constructor import derive, retention as RT, variation as V  # noqa: E402
from fable_constructor.origin import origin  # noqa: E402
from fable_constructor.record import Record, file_sha256, input_payload  # noqa: E402
from fable_constructor.replay import replay  # noqa: E402

TAG = "inside_beta"   # stated by the M6 build agent for every person or model event; not a judgment
DRIVER = os.path.abspath(__file__)
X008 = os.path.join(FIX, "brought_in", "x008")
X003 = os.path.join(FIX, "brought_in", "x003")
SRC = {"statements.l1": os.path.join(X008, "statements.l1"), "accounts_m2.l2": os.path.join(FIX, "m2", "accounts_m2.l2"),
       "x009.l3": os.path.join(FIX, "m4", "x009.l3"), "m6.l4": os.path.join(HERE, "m6.l4"),
       "ill_formed_m6.l4": os.path.join(HERE, "ill_formed_m6.l4")}
ORDER = ["statements.l1", "accounts_m2.l2", "x009.l3", "m6.l4", "ill_formed_m6.l4"]
X003_FILES = {"run.py": os.path.join(X003, "run.py"), "run_v2_low_pD.py": os.path.join(X003, "run_v2_low_pD.py")}
EXPECTED = os.path.join(HERE, "expected_m6.json")

M6_ONE = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1", "Wc", "Wt"]
M6_TWO = ["E0", "L0", "L001", "L01", "L05", "H0", "H001", "H01", "H05", "N", "XD"]
M6W = M6_ONE + M6_TWO
X9 = M6_TWO[:-1]
JOBS = ["W1", "W2", "W3", "W4", "W5"]
PROBES = ["Wc", "Wt"]
BASE = "W0"
CONFIGS = [("strengthened_v1", "pos"), ("strengthened_v2_assigned", "pos")]

W_X008 = {"name": "X008 (build session 6)", "as": "model"}
W_X009 = {"name": "X009 (build session 7), stated in L3 by the M4 build agent", "as": "model"}
W_M6 = {"name": "the M6 build agent", "as": "model"}
W_NS = {"name": "the fifteenth session's move 2 (S15), written as options in L4 by the M6 build agent", "as": "model"}
W_X003 = {"name": "X003 (build session 3)", "as": "model"}
W_PARSER = {"name": "lang_m6.parse", "as": "script"}
W_SCRIPT = {"name": "the M6 variation script (m6_driver.py)", "as": "script"}
W_RUNNER = {"name": "runner_m6", "as": "runner"}
W_TOL = {"name": "X009 (build session 7)", "as": "model"}
TOLERANCE = "1/1000000000"
STOPPED_EXIT = 97          # guarded_apply.STOPPED

FROM_L1 = ["P1", "W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
FROM_M2 = ["P1t", "Wc", "Wt", "Gu", "O_anch"]
FROM_X9 = ["PX9"] + X9
FROM_M6 = ["P6", "XD", "NS"]

POOL = ["start(D)", "survive(DD)", "survive(Dd)", "survive(dd)", "pass(Dd,D)"]
STEPS = [
    {"step": 1, "operator": "cross", "kind": "blind", "sources": ["NS"], "args": {}},
    {"step": 2, "operator": "transport", "kind": "blind", "sources": ["O_anch"], "args": {"pool": POOL}},
    {"step": 3, "operator": "drop", "kind": "blind", "sources": {"outputs_of_step": 1}, "args": {}},
    {"step": 4, "operator": "mirror", "kind": "blind", "sources": {"outputs_of_step": 1}, "args": {"roles": [["A", "B"]]}},
    {"step": 5, "operator": "stretch", "kind": "blind", "sources": {"outputs_of_step": 1},
     "args": {"grains": ["locus A", "locus B", "stretch A-B"]}},
    {"step": 6, "operator": "span", "kind": "blind", "sources": {"outputs_of_step": 1}, "args": {"spans": [1, 5, 20]}},
    {"step": 7, "operator": "transport_towards", "kind": "directed", "sources": ["O_anch"], "args": {}},
]
FAMILY = {"name": "M6-ops", "steps": STEPS, "small_edits": ["drop", "mirror", "stretch", "span", "transport"],
          "starts": {"runner": "the outputs of step 1", "checker": ["Gu", "O_anch"]}, "not_applied": {"transport": ["Gu"]}}

S16_BASE = [(1, 2, 3, 4), (5, 1, 1, 3), (2, 2, 1, 5), (1, 7, 3, 2), (3, 1, 4, 1), (6, 5, 2, 1), (1, 1, 1, 1),
            (9, 2, 6, 5), (2, 3, 5, 7), (4, 4, 1, 9), (7, 1, 8, 2), (1, 8, 2, 8), (3, 9, 2, 6), (5, 3, 5, 8),
            (2, 9, 7, 1), (8, 6, 3, 4)]
S24_EXTRA = [("1/80", "1/80", "39/80", "39/80"), ("1/100", "1/25", "19/100", "19/25"),
             ("9/200", "1/200", "151/200", "39/200"), ("1/20", "1/20", "9/20", "9/20"),
             ("3/200", "17/200", "17/200", "163/200"), ("9/200", "21/200", "51/200", "119/200"),
             ("19/200", "11/200", "121/200", "49/200"), ("33/400", "17/400", "167/400", "183/400")]


def S16() -> list[list[str]]:
    return [[str(Fraction(v, sum(b))) for v in b] for b in S16_BASE]


def S24() -> list[list[str]]:
    return S16() + [list(s) for s in S24_EXTRA]


def rel(path: str) -> str:
    return os.path.relpath(path, REPO)


def ref(name: str, path: str, data: tuple = (), **extra) -> dict:
    out = {"name": name, "file": rel(path), "sha256": file_sha256(path), **extra}
    if data:
        out["data_files"] = [{"file": rel(p), "sha256": file_sha256(p)} for p in data]
    return out


PARSER = ref("lang_m6", os.path.join(HERE, "lang_m6.py"),
             data=(os.path.join(FIX, "m4", "lang_m4.py"), os.path.join(FIX, "m2", "lang_m2.py"), DRIVER),
             version=L4.PARSER_VERSION)
RUNNER = ref("runner_m6", os.path.join(HERE, "runner_m6.py"), data=(os.path.join(FIX, "m4", "runner_m4.py"), DRIVER),
             arithmetic="binary64")


def expected() -> dict:
    return json.load(open(EXPECTED))


# ------------------------------------------------------------------------------------------------ sources and statements

def writer_of(src: str, bid: str) -> dict:
    import m3_driver as M3
    if src == "statements.l1":
        return W_X008
    if src == "x009.l3":
        return W_X009
    if src == "accounts_m2.l2":
        st = M3.M2_INPUTS["statements"]
        name = {"P1t": M3.M2_INPUTS["job_family"]["writer"], "Wc": st["worlds_Wc_Wt"]["writer"],
                "Wt": st["worlds_Wc_Wt"]["writer"], "Gu": st["Gu"]["writer"]}.get(bid, st["O_variants"]["writer"])
        return M3.W(name)
    return W_NS if bid == "NS" else W_M6


def file_statement(rec: Record, b, writer: dict, source_digest: str | None, extra: dict | None = None,
                   reads: list[str] = ()) -> dict:
    payload = {"text": b.text, "language": b.reader, "parser": PARSER, "id": b.id, "name": b.name,
               "block_kind": b.kind, "content": L4._plain(L4._content(b)), "content_digest": L4.identity(b)}
    if source_digest is not None:
        payload["source"] = source_digest
        reads = [source_digest, *[r for r in reads if r != source_digest]]   # the 15 specification, 3.4
    payload.update(extra or {})
    return rec.append("statement", writer, payload, reads=list(reads), boundary=TAG)


def inp(rec: Record, role: str, value, writer: dict, reads=()) -> dict:
    return rec.append("input", writer, input_payload(role, value), reads=list(reads), boundary=TAG)


# ------------------------------------------------------------------------------------------------ the guarded process

def guarded(steps: list[dict], sources: dict[str, str], module_path: str | None = None, module: str = "operators_m6",
            python: str | None = None) -> dict:
    """B2 (fix round 1, ruling 1): apply the family in a fresh process (-I -B) whose hook is installed before the
    module is imported and ends the process at the first event it does not allow. Returns {stopped, stopped_at,
    phase, events: {import: [...], apply: [...]}, loaded (the modules loaded before the hook), outputs, calls, error}; `stopped` True means the process was ended
    by the hook, and then nothing it wrote to standard output is read."""
    module_path = module_path or os.path.join(HERE, "operators_m6.py")
    req = {"paths": [os.path.dirname(module_path)], "module": module, "module_path": module_path,
           "applier_path": os.path.join(SRC_DIR, "fable_constructor", "applier.py"), "steps": steps, "sources": sources}
    py = python or sys.executable
    res = subprocess.run([py, "-I", "-B", os.path.join(HERE, "guarded_apply.py")], input=json.dumps(req),
                         capture_output=True, text=True, timeout=600)
    events: dict = {"setup": [], "import": [], "apply": []}
    phase, stopped_at, stopped_phase = "setup", None, None
    loaded: list[str] = []
    for ln in res.stderr.splitlines():
        if ln.startswith("--- loaded "):
            loaded = ln[len("--- loaded "):].split()
            continue
        if ln.startswith("--- "):
            phase = ln[4:].strip()
            continue
        if ln.startswith("ok ") or ln.startswith("STOPPED "):
            ok, rest = ln.split(" ", 1)
            ev = {"event": rest.split(" ", 1)[0], "args": rest.split(" ", 1)[1] if " " in rest else ""}
            events.setdefault(phase, []).append(ev)
            if ok == "STOPPED" and stopped_at is None:
                stopped_at, stopped_phase = ev, phase
    out = {"stopped": res.returncode == STOPPED_EXIT, "stopped_at": stopped_at, "phase": stopped_phase,
           "events": events, "loaded": loaded, "outputs": None, "calls": None, "error": None,
           "returncode": res.returncode}
    if res.returncode == 0:
        body = json.loads(res.stdout)
        out.update(outputs=body["outputs"], calls=body["calls"])
    elif not out["stopped"]:
        out["error"] = res.stderr[-2000:]
    return out


# ------------------------------------------------------------------------------------------------ building

def directed_names(family: dict) -> list[str]:
    """The directed operators the family declares: the operators of its steps of kind directed."""
    return [st["operator"] for st in family["steps"] if st.get("kind") == "directed"]


def file_outputs(rec: Record, outputs: list[dict], stmt_of: dict[str, str], fam_d: str, pool: list) -> list[dict]:
    """File the guarded process's outputs in order (8.1): an operator's own refusal (text None) as a refusal; a text
    the parser refuses as a refusal; else a statement, marked same_content_as an earlier statement of the same
    content. `stmt_of` maps a source id to its statement's digest and is extended with each statement filed."""
    filed = []
    earlier = {e["payload"]["content_digest"]: e["digest"] for e in rec.of_kind("statement")}
    out_pool = list(pool)
    for o in outputs:
        meta = {"name": o["operator"], "kind": "blind", "sources": [stmt_of[o["source"]]], "args": o["args"],
                "tag": o["tag"], "step": o["step"]}
        w = {"name": o["operator"], "as": "operator"}
        reads = [stmt_of[o["source"]], fam_d]
        if o["text"] is None:
            e = rec.append("refusal", w, {"operator": meta, "kind": "blind", "source": stmt_of[o["source"]], "args": o["args"],
                                          "tag": o["tag"], "step": o["step"], "text": None, "parser": None,
                                          "refusals": [{"block": o["id"], "line_no": None, "line": None, "code": o["code"],
                                                        "reason": o["reason"]}]}, reads=reads)
            filed.append(e)
            continue
        bs = L4.parse(o["text"])
        L4.resolve(out_pool + [("out", bs)])
        out_pool.append(("out:" + o["id"], bs))
        b = bs[0]
        if len(bs) != 1 or b.refusals or b.id != o["id"]:
            e = rec.append("refusal", w, {"operator": meta, "kind": "blind", "source": stmt_of[o["source"]], "args": o["args"],
                                          "tag": o["tag"], "step": o["step"], "text": o["text"], "parser": PARSER,
                                          "refusals": L4._plain([r.as_dict() for x in bs for r in x.refusals])}, reads=reads)
            filed.append(e)
            continue
        extra = {"operator": meta}
        cd = L4.identity(b)
        if cd in earlier:
            extra["same_content_as"] = cd
        e = file_statement(rec, b, w, None, extra, reads)
        earlier.setdefault(cd, e["digest"])
        stmt_of[o["id"]] = e["digest"]
        filed.append(e)
    return filed


def build_record(path: str, progress=None, with_checks: bool = True) -> dict:
    say = progress or (lambda *_: None)
    import m3_driver as M3
    import compile_m2 as CM
    rec = Record(path)
    ev: dict = {"src": {}, "stmt": {}, "refusal": {}, "out": [], "family": {}, "checks": [], "cells": []}

    # 1. sources (ruling 2: each reference resolves against an earlier source)
    for k in ORDER:
        raw = open(SRC[k], "rb").read()
        lang = {"statements.l1": "L1", "accounts_m2.l2": "L2", "x009.l3": "L3"}.get(k, "L4")
        ev["src"][k] = rec.append("source", writer_of(k, ""), {"file": rel(SRC[k]), "text": raw.decode("utf-8"),
                                                               "sha256": file_sha256(SRC[k]), "language": lang},
                                  boundary=TAG)
    for k, pth in X003_FILES.items():
        ev["src"][k] = rec.append("source", W_X003, {"file": rel(pth), "text": open(pth, "rb").read().decode("utf-8"),
                                                     "sha256": file_sha256(pth), "language": "python"}, boundary=TAG)
    pool = [(k, L4.parse(open(SRC[k]).read())) for k in ORDER]
    L4.resolve(pool)
    blocks = {k: {b.id: b for b in bs} for k, bs in pool}

    # 2. statements and refusals
    S = ev["stmt"]
    for k, ids in (("statements.l1", FROM_L1), ("accounts_m2.l2", FROM_M2), ("x009.l3", FROM_X9), ("m6.l4", FROM_M6)):
        for bid in ids:
            b = blocks[k][bid]
            assert not b.refusals, f"{bid} is refused: {[r.code for r in b.refusals]}"
            S[bid] = file_statement(rec, b, writer_of(k, bid), ev["src"][k]["digest"])
    for bid, b in blocks["ill_formed_m6.l4"].items():
        ev["refusal"][bid] = rec.append("refusal", W_PARSER, {
            "block": bid, "parser": PARSER, "reader": b.reader, "refusals": L4._plain([r.as_dict() for r in b.refusals])},
            reads=[ev["src"]["ill_formed_m6.l4"]["digest"]])

    # 3. inputs
    ev["family_ops"] = inp(rec, "operator_family", FAMILY, W_M6, [S["NS"]["digest"], S["O_anch"]["digest"], S["Gu"]["digest"]])
    ev["S16"] = inp(rec, "state_family", {"name": "S16", "order": ["D-B", "D-b", "d-B", "d-b"], "states": S16(),
                                          "from": "X002's states2(), as X003's run.py reads it"},
                    {"name": "X002 (build session 2), reused by X003; transcribed by the M6 build agent", "as": "model"},
                    [ev["src"]["run.py"]["digest"]])
    ev["S24"] = inp(rec, "state_family", {"name": "S24", "order": ["D-B", "D-b", "d-B", "d-b"], "states": S24(),
                                          "from": "S16 and X003's low_states() (run_v2_low_pD.py)"},
                    {"name": "X003 (run_v2_low_pD.py); transcribed by the M6 build agent", "as": "model"},
                    [ev["src"]["run.py"]["digest"], ev["src"]["run_v2_low_pD.py"]["digest"]])
    ev["contrary"] = inp(rec, "contrary", {"runner": ["W3", "XD"], "checker": ["W3"]}, W_M6,
                         [S["W3"]["digest"], S["XD"]["digest"]])
    ev["contrary_L0"] = inp(rec, "contrary", {"runner": ["L0"], "for": "every start, asked at L0; only the locus-grain starts fail there",
                                              "designated_after_results_known": True}, W_M6, [S["L0"]["digest"]])
    ev["runner"] = inp(rec, "runner", RUNNER, {"name": "the M6 build agent's driver (m6_driver.py)", "as": "script"})
    ev["tolerance"] = inp(rec, "tolerance", TOLERANCE, W_TOL)

    # 4. operator outputs, made in the guarded process
    say("operators")
    texts = {"NS": S["NS"]["payload"]["text"], "O_anch": S["O_anch"]["payload"]["text"]}
    g = guarded(STEPS, texts)
    ev["guarded"] = g
    # ruling 3: nothing is filed unless the process ended normally with no event refused
    assert not g["stopped"] and g["error"] is None and g["outputs"] is not None, (g["stopped_at"], g["error"])
    stmt_of = {"NS": S["NS"]["digest"], "O_anch": S["O_anch"]["digest"]}
    fam_d = ev["family_ops"]["digest"]
    ev["out"] = file_outputs(rec, g["outputs"], stmt_of, fam_d, list(pool))

    # 5. the steps not applied (ruling 5): each directed step and each step of another kind refused by name
    ev["unapplied"] = []
    for st in V.unapplied_steps(STEPS):
        ans = (V.refuse_directed(rec, st["operator"], directed_names(FAMILY)) if st.get("kind") == "directed"
               else V.refuse_step(st))
        ev["unapplied"].append(rec.append("refusal", {"name": "m6 variation", "as": "script"}, ans, reads=[fam_d]))
    ev["directed"] = ev["unapplied"][0]

    # 6. families of variants
    members = [e for e in ev["out"] if e["kind"] == "statement" and "same_content_as" not in e["payload"]]
    rn = [e for e in members if e["payload"]["operator"]["step"] in (1, 3, 4, 5, 6)]
    ck = [S["Gu"], S["O_anch"]] + [e for e in members if e["payload"]["operator"]["step"] == 2]
    for name, evs in (("V_rn", rn), ("V_ck", ck)):
        ev["family"][name] = inp(rec, "family", {"members": [{"name": e["payload"]["id"], "event": e["digest"]} for e in evs]},
                                 W_SCRIPT, [e["digest"] for e in evs])
    S.update({e["payload"]["id"]: e for e in members})

    # 7a. checker inputs (M3's L2 route, with M1's restatement judgment passed: ruling 3)
    say("checker inputs")
    m2i = M3.M2_INPUTS
    p1t = S["P1t"]["payload"]["content"]
    jobs = p1t["families"][m2i["job_family"]["family"]]
    ev["base"] = inp(rec, "base_world", {"id": "W0", "statement": S["W0"]["digest"]}, M3.W(m2i["base_world"]["writer"]),
                     [S["W0"]["digest"]])
    ev["job_family"] = inp(rec, "job_family", {"problem": "P1t", "family": m2i["job_family"]["family"],
                                               "base": S["W0"]["digest"],
                                               "worlds": [{"id": w, "statement": S[w]["digest"]} for w in jobs]},
                           M3.W(m2i["job_family"]["writer"]), [S[w]["digest"] for w in ["P1t", "W0"] + jobs])
    ev["target"] = inp(rec, "target", M3.M2_TARGET_UPDATE_INPUT, M3.W(m2i["target"]["writer"]))
    prefixes = {"Gu": "G_", "O_anch": "O_", **{e["payload"]["id"]: "O_" for e in ck[2:]}}
    ev["prefixes"] = inp(rec, "prefixes", prefixes,
                         {"name": "the M6 build agent: M2's prefixes, each transport output with its source's", "as": "model"})
    ev["runs"] = inp(rec, "run", m2i["runs"]["values"], M3.W(m2i["runs"]["writer"]))
    ev["bounds"] = inp(rec, "bound_setting", {"values": m2i["bound_settings"]["values"]}, M3.W(m2i["bound_settings"]["writer"]))
    ev["exclusion"] = inp(rec, "scope_exclusion", M3.INPUTS["scope_exclusions"], M3.W(M3.INPUTS["scope_exclusions"]["writer"]))
    ev["query"] = inp(rec, "query", CM.QUERY, M3.W("the M2 specification, section 2.9 (compile_m2.QUERY)"))
    ev["provenance"] = inp(rec, "contract_provenance", "declared", M3.W("the M2 specification, section 2.9 (compile_m2.question)"))
    ev["judgment"] = inp(rec, "restatement_judgment", M3.INPUTS["restatement_judgment"],
                         {"name": M3.INPUTS["restatement_judgment"]["stated_by"], "as": "script"})
    common = [ev["target"]["digest"], ev["prefixes"]["digest"], ev["runs"]["digest"], ev["bounds"]["digest"],
              ev["judgment"]["digest"]]
    js_reads = [ev["job_family"]["digest"], ev["exclusion"]["digest"], ev["query"]["digest"], ev["provenance"]["digest"],
                ev["bounds"]["digest"], ev["runs"]["digest"]]
    from fable_constructor.cells import call_record, checker_provenance, file_check, file_compile
    checker = checker_provenance(REPO)
    ev["job_sets"] = {}
    for run, bound in (CONFIGS if with_checks else []):
        first = [rec.get(r) for r in [S["Gu"]["digest"], *common]]
        probe = {j: m6_spec({"run": run, "bound": bound, "job": j}, rec, first, [rec.get(r) for r in js_reads])[0]
                 for j in jobs}
        js = M3.job_set(rec, "one_target", probe[jobs[0]]["target_org"], [(j, probe[j]["question"]) for j in jobs], js_reads)
        ev["job_sets"][f"{run}/{bound}"] = js
        for e in ck:
            a = e["payload"]["id"]
            say(f"checker {run} {a}")
            for j in jobs:
                args = {"run": run, "bound": bound, "job": j}
                reads = [js["digest"], e["digest"], *common]
                spec, prefix = m6_spec(args, rec, [rec.get(r) for r in reads], [rec.get(r) for r in js_reads])
                comp = file_compile(rec, spec, M3.COMPILE_M2, args, reads,
                                    update_component={"target": "Gen", "candidate": prefix + "Gen", "prefix": prefix})
                call = call_record(comp["payload"]["loader_record"]["loaded"]["indices"], indices_passed=True)
                ev["checks"].append(file_check(rec, comp, call, checker, reads_extra=[ev["family"]["V_ck"]["digest"]],
                                               judgment=judgment_of(rec, run), form="one_target",
                                               label={"variant": a, "job": j, "run": run, "bound": bound}))

    # 7b. runner cells
    say("runner cells")
    for e in rn:
        for w in M6W:
            ev["cells"].append(file_cell(rec, ev, e, S[w]))

    # 8. pair families of the checker, filed after the checks
    ev["pairs"] = {}
    gu = S["Gu"]
    for e in ck[1:]:
        name = "Gu+" + e["payload"]["id"]
        ev["pairs"][name] = rec.append("input", {"name": "the M6 driver (M5's pair families, 09 specification 11.3)",
                                                 "as": "script"},
                                       input_payload("family", {"members": [{"name": "Gu", "event": gu["digest"]},
                                                                            {"name": e["payload"]["id"], "event": e["digest"]}]}),
                                       reads=[gu["digest"], e["digest"]])
    return {"rec": rec, "ev": ev, "blocks": blocks}


def judgment_of(rec: Record, run: str) -> dict | None:
    """As M1 records it: the judgment where the run is assigned, marked as stated by a script."""
    import m3_driver as M3
    if not M3.M2_INPUTS["runs"]["values"][run][1]:
        return None
    j = rec.inputs("restatement_judgment")[0]["payload"]["value"]
    return {"judgment": j["judgment"], "stated_by": j["stated_by"], "script_stated": True}


def m6_spec(args: dict, rec: Record, evs: list[dict], js_evs: list[dict]) -> tuple[dict, str]:
    """m3_driver._m2_spec, with the restatement judgment the compile reads passed (ruling 3)."""
    import m3_driver as M3
    import compile_m2 as CM
    import lang_m2 as L2
    acc = next(e for e in evs if e["kind"] == "statement" and e["payload"]["block_kind"] == "account")
    role = {e["payload"]["role"]: e["payload"]["value"] for e in evs if e["kind"] == "input"}
    js_role = {e["payload"]["role"]: e["payload"]["value"] for e in js_evs if e["kind"] == "input"}
    fam = js_role["job_family"]
    base_world = M3.world_of_content(rec.get(fam["base"])["payload"]["content"])
    worlds = {w["id"]: M3.world_of_content(rec.get(w["statement"])["payload"]["content"]) for w in fam["worlds"]}
    CM.same_locus(base_world, worlds)
    states = {w: CM.state(v) for w, v in worlds.items()}
    acc_id = acc["payload"]["id"]
    mode, assigned = role["run"][args["run"]]
    prefix = role["prefixes"][acc_id]
    spec = CM.compile_spec(L2.read_update(role["target"]["update"])[0], acc_id, acc["payload"]["content"], prefix, mode,
                           assigned, role["restatement_judgment"], acc["boundary"], base_world, CM.state(base_world),
                           states, args["bound"], args["job"], js_role["scope_exclusion"])
    return spec, prefix


def file_cell(rec: Record, ev: dict, a: dict, wd: dict) -> dict:
    out = R6.run_cell(wd["payload"]["content"], a["payload"]["content"], 0, TOLERANCE)
    claim = a["payload"]["content"]["claims"][0]
    return rec.append("runner_cell", W_RUNNER, {
        "account": a["payload"]["id"], "claim": claim, "world": wd["payload"]["id"], "runner": RUNNER,
        "runner_part": out["runner_part"], "args": {"account": a["payload"]["id"], "claim_index": 0}, **out["result"]},
        reads=[wd["digest"], a["digest"], ev["runner"]["digest"], ev["tolerance"]["digest"]])


# ------------------------------------------------------------------------------------------------ replay

def _stmt(rec: Record, cell: dict, kind: str) -> dict:
    ss = [e for e in derive.reads_of(rec, cell, "statement") if e["payload"]["block_kind"] == kind]
    assert len(ss) == 1
    return ss[0]


def runner_from_record(args: dict, rec: Record, cell: dict) -> dict:
    w = _stmt(rec, cell, "world")["payload"]["content"]
    a = _stmt(rec, cell, "account")["payload"]["content"]
    tol = derive.reads_of(rec, cell, "input", "tolerance")[0]["payload"]["value"]
    out = R6.run_cell(w, a, args["claim_index"], tol)
    return {**out["result"], "runner_part": out["runner_part"]}


# R1 of the 15 specification: the kinds this replay leaves out, with the reason
LEFT_OUT_KINDS = {"compiles": "section 10 item 9: statements and runner cells are replayed; compiles are not re-run",
                  "checks": "section 10 item 9: statements and runner cells are replayed; checks are not re-run"}


def run_replay(rec: Record) -> dict:
    """Section 10 item 9: statements and runner cells replayed (the checks are not re-run)."""
    rev, _ = replay(rec, REPO, parsers={"lang_m6": L4.parse_identity}, runners={"runner_m6": runner_from_record},
                    only=lambda e: e["kind"] in ("statement", "runner_cell"), left_out_kinds=LEFT_OUT_KINDS)
    return rev


# ------------------------------------------------------------------------------------------------ derived tables

def members_of(rec: Record, fam: str) -> list[str]:
    e = next(x for x in rec.inputs("family") if x["digest"] == fam)
    return [m["name"] for m in e["payload"]["value"]["members"]]


def runner_tables(rec: Record, fam_digest: str) -> dict:
    """Section 11.2: M5's runner relation on the two sources, from the record's runner cells."""
    names = members_of(rec, fam_digest)
    evs = [e for e in rec.of_kind("runner_cell") if e["payload"]["account"] in names]
    cells = RT.runner_cells_of(rec, evs)
    out = {}
    for src, ws in (("M6_one", M6_ONE), ("M6_two", M6_TWO)):
        subsets = [list(c) for r in range(1, len(ws) + 1) for c in combinations(ws, r)]
        cs = [c for c in cells if c["world"] in ws]
        out[src] = {"subsets": subsets, "rel": RT.runner_relation(cs, names, ws, subsets)}
    return {"cells": cells, "names": names, "sources": out}


def states_of(runner: dict) -> dict[str, dict[str, str]]:
    """Per member, per world of M6W, under reading (i) (both readings agree: one claim each)."""
    st: dict[str, dict[str, str]] = {a: {} for a in runner["names"]}
    for src in runner["sources"].values():
        per = src["rel"]["readings"]["i"]["per_world"]
        for a, ws in per.items():
            st[a].update(ws)
    return st


def checker_tables(rec: Record, ev: dict, checker_lists: list[list[str]]) -> dict:
    """Section 11.1 and 11.3: M5's checker relation over V_ck and each pair family, both configurations."""
    vck = ev["family"]["V_ck"]["digest"]
    names = members_of(rec, vck)
    out = {}
    for conf, js in ev["job_sets"].items():
        cells, meta = RT.checker_cells_of_job_set(rec, js["digest"], vck)
        fams = {"V_ck": RT.checker_relation(cells, names, JOBS, checker_lists, PROBES)}
        for pname, pe in ev["pairs"].items():
            pm = [m["name"] for m in pe["payload"]["value"]["members"]]
            fams[pname] = RT.checker_relation(RT.restrict(cells, pm), pm, JOBS, checker_lists, PROBES)
        out[conf] = {**meta, "cells": cells, "families": fams}
    return out


def neighbourhoods(rec: Record) -> dict[str, list[str]]:
    fam = rec.inputs("operator_family")[0]["payload"]["value"]
    by_digest = {e["digest"]: e["payload"]["id"] for e in rec.of_kind("statement")}
    starts = [e for e in rec.of_kind("statement")
              if (e["payload"].get("operator") or {}).get("step") == 1] + \
             [e for e in rec.of_kind("statement") if e["payload"].get("id") == "O_anch" and "operator" not in e["payload"]]
    return {by_digest[s["digest"]]: [by_digest[d] for d in V.neighbourhood(rec, s["digest"], fam["small_edits"])]
            for s in starts}


def drive_reading_at_XD(rec: Record) -> dict:
    """Reported (section 3): the stretch members' failures at XD with `share` read under the drive weights."""
    S = {e["payload"]["id"]: e for e in rec.of_kind("statement")}
    xd = S["XD"]["payload"]["content"]
    out = {}
    for m in members_of(rec, rec.inputs("family")[0]["digest"]):
        a = S[m]["payload"]["content"]
        if a["replicator"]["form"] == "stretch":
            r = R6.run_cell(xd, a, 0, TOLERANCE, share_reading="drive")["result"]
            out[m] = {"verdict": r["verdict"], "failures": r["failures"], "checks": (r["counts"] or {}).get("checks")}
    return out


__all__ = ["build_record", "run_replay", "runner_tables", "checker_tables", "states_of", "neighbourhoods", "guarded",
           "drive_reading_at_XD", "origin"]
