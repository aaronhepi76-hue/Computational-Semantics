"""M3 fixture: the case the record is shown on (06_m3_record_as_built.md, choices B1 to B14).

- `build_m1_record`: M1's runs made once more with the record on (M2 specification, section 4.1): sources,
  statements, inputs, M1's refusals, job sets, one compile per cell's spec (captured at M1's loader call) and the
  check run from the stored spec by fable_constructor, and runner cells.
- `m1_tables`: M1's tables rebuilt from the record (cells, inputs and readings derived from the log), from the
  recorded results or from a replay's.
- `parsers`, `recompilers`, `runners`, `derive_readings`: what replay is handed.
- `run_vary_w3p`: the vary of M3 (b), S3.
- `record_derivation10`: decision 17, M3 (e).

Fixture code for a test. It imports M1's and M2's fixture code read-only.
"""
from __future__ import annotations

import contextlib
import copy
import json
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
M1 = os.path.join(FIX, "m1")
M2 = os.path.join(FIX, "m2")
X008 = os.path.join(FIX, "brought_in", "x008")
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
for p in (M2, M1, X008):
    if p not in sys.path:
        sys.path.insert(0, p)

import fable_harness.ir as _ir  # noqa: E402

import compile_a  # noqa: E402
import compile_b  # noqa: E402
import compile_m2 as CM  # noqa: E402
import lang1_m1 as L  # noqa: E402
import lang1b as LB  # noqa: E402
import lang_m2 as L2  # noqa: E402
import m1_common as C  # noqa: E402
from readings import r1, r1_model_side  # noqa: E402

from fable_constructor.cells import call_record, checker_provenance, file_check, file_compile, built_ir_value  # noqa: E402
from fable_constructor.derive import no_receipt, reads_of  # noqa: E402
from fable_constructor.record import Record, content_digest, file_sha256  # noqa: E402

TAG = "inside_beta"   # stated by the M3 build agent for every person or model event (choice B4); not a judgment
INPUTS = C.load_json("inputs.json")
M2_INPUTS = json.load(open(os.path.join(M2, "compile_inputs.json")))
SRC = {"statements.l1": os.path.join(X008, "statements.l1"), "statements_b.l1": os.path.join(X008, "statements_b.l1"),
       "accounts_m2.l2": os.path.join(M2, "accounts_m2.l2"), "w3prime.l2": os.path.join(HERE, "w3prime.l2")}
F1 = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
JOBS = ["W1", "W2", "W3", "W4", "W5", "Wc", "Wt"]
ALL8 = ["W0"] + JOBS
PARAMS = compile_b.PARAMS


def rel(path: str) -> str:
    return os.path.relpath(path, REPO)


def ref(name: str, path: str, **extra) -> dict:
    return {"name": name, "file": rel(path), "sha256": file_sha256(path), **extra}


def as_of(writer: str) -> str:
    """Choice B4: M1's fixture script is a script; every other writer on file is a session or round agent."""
    return "script" if "script" in writer else "model"


def W(name: str) -> dict:
    return {"name": name, "as": as_of(name)}


def plain(x):
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, float):
        return x if x == x and x not in (float("inf"), float("-inf")) else str(x)
    if isinstance(x, dict):
        return {str(k): plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [plain(v) for v in x]
    return x


PARSER = ref("lang_m2", os.path.join(M2, "lang_m2.py"), version=L2.PARSER_VERSION)
COMPILE_B = ref("compile_b", os.path.join(M1, "compile_b.py"))
COMPILE_DOWN = ref("compile_down", os.path.join(M1, "lang1_m1.py"))
AT_STATE_A = ref("at_state_call", os.path.join(M1, "compile_a.py"))
RUNNER_A = ref("x008_runner", os.path.join(M1, "lang1_m1.py"))
RUNNER_B = ref("lang1b", os.path.join(X008, "lang1b.py"))


# ------------------------------------------------------------------------------------------------ capture

class _Captured(Exception):
    pass


@contextlib.contextmanager
def capturing(module, attr: str = "load_compact_spec"):
    """Replace a loader with a capture that raises (no checker is called), as test_m2.py does."""
    got: list[dict] = []

    def cap(spec):
        got.append(copy.deepcopy(spec))
        raise _Captured()
    real = getattr(module, attr)
    setattr(module, attr, cap)
    try:
        yield got
    finally:
        setattr(module, attr, real)


def spec_b(args: dict) -> dict:
    """compile_b's spec for one cell, captured at its loader call."""
    with capturing(compile_b) as got:
        try:
            if args["form"] == "one_target":
                compile_b.Build(args["run"], args["bound"], args["base"], args["worlds"]).check(args["variant"], args["job"])
            else:
                st = args["state"]
                compile_b.Build(args["run"], args["bound"], st, {}, pins=st).check(args["variant"], None)
        except _Captured:
            pass
    return got[0]


def compile_down_specs(world_id: str, world: dict, base: dict, mode: str) -> tuple[dict, dict]:
    """compile_down's specs (G then O), captured at the loader it imports inside the function; the error record
    it then writes is discarded (choice B5)."""
    with capturing(_ir) as got:
        cd = L.compile_down(world_id, world, base, compile_a.CLAIM_Q, mode=mode)
    if not cd.get("compiled"):
        return cd, {}
    accs = [a for a in compile_a.CLAIM_Q if cd["verdicts"].get(a, {}).get("status") != "not compiled"]
    return cd, dict(zip(accs, got))


def spec_at_state_a(args: dict) -> dict:
    with capturing(compile_a) as got:
        try:
            compile_a.at_state_call(args["state"], args["account"], args["mode"])
        except _Captured:
            pass
    return got[0]


def _l1_worlds() -> dict:
    blocks = L.parse(open(SRC["statements.l1"]).read())
    return {b.id: b.parsed for b in blocks if not b.refusals and b.kind == "world"}


def recompile_down(args: dict) -> dict:
    ws = _l1_worlds()
    _, specs = compile_down_specs(args["world"], ws[args["world"]], ws["W0"], args["mode"])
    return specs[args["account"]]


def recompilers() -> dict:
    return {"compile_b": spec_b, "compile_down": recompile_down, "at_state_call": spec_at_state_a}


def parsers() -> dict:
    def parse_identity(text: str) -> str:
        bs = L2.parse(text)
        return L2.identity(bs[0]) if len(bs) == 1 else "not one block"
    return {"lang_m2": parse_identity}


# ------------------------------------------------------------------------------------------------ runners

def runner_A(args: dict) -> dict:
    blocks = {b.id: b for b in L.parse(open(SRC["statements.l1"]).read()) if not b.refusals}
    worlds = {i: b.parsed for i, b in blocks.items() if b.kind == "world"}
    c = blocks[args["account"]].parsed["claims"][args["claim_index"]]
    w = worlds[args["world"]]
    r = L.CHECKS[c["kind"]](c, w, L.run_world(w))
    out = {"verdict": r["verdict"], "counts": None, "failures": None, "first_failures": None}
    if c["kind"] == "follows" and r["verdict"] != "not applicable":
        out.update(counts={"generations_checked": r["generations_checked"],
                           "checks": r["generations_checked"] * len(w.get("alleles", [1]))},
                   failures=r["failures"], first_failures=plain(r["first_failures"]))
    elif c["kind"] == "knowledge-of":
        out["read"] = plain(r.get("variants"))
    return out


def runner_B(args: dict) -> dict:
    worlds = _l1_worlds()
    bby = {b.id: b for b in LB.parse(open(SRC["statements_b.l1"]).read()) if not b.refusals}
    a = bby[args["account"]].parsed
    c = a["claims"][args["claim_index"]]
    r = LB.check_follows_defined(c, a, worlds[args["world"]])
    return {"verdict": r["verdict"], "counts": {"checks": r.get("checks")}, "failures": r.get("failures"),
            "first_failures": plain(r.get("first_failures"))}


def runners() -> dict:
    return {"x008_runner": runner_A, "lang1b": runner_B}


def runner_part(acc: str, claim: dict | None) -> dict:
    """Choice B13: M1's text of the runner part, and the part the claim's quantity is read from beside the
    runner's step (decision 14 compares the two)."""
    if claim is None:
        return {"text": "the account's own quantity, evaluated by lang1b on step_copying's state",
                "quantity_from": "the account's quantity line (lang1b)", "runner_step": "step_copying"}
    o = compile_a.runner_origin(acc, claim)
    if claim["kind"] == "follows" and "copies" in (claim["q1"], claim["q2"]):
        q = "step_copying"
    elif claim["kind"] == "follows":
        q = "organism_next (carriers)"
    elif claim["kind"] == "fades":
        q = "run_blending: mean"
    else:
        q = "knowledge_of: re-runs"
    return {"text": o["runner_part"], "quantity_from": q, "runner_step": "step_copying"}


# ------------------------------------------------------------------------------------------------ states

def state_of_content(content: dict) -> dict[str, str]:
    """A world statement's state by the port naming of M2 (section 2.5), read from the filed content."""
    w = {"heredity": content["heredity"], "alleles": content["alleles"], "genotypes": content["genotypes"],
         "survive": {g: Fraction(v) for g, v in content["survive"].items()},
         "pass": {g: (a, Fraction(s)) for g, (a, s) in content["pass"].items()},
         "start": {a: Fraction(v) for a, v in content["start"].items()}}
    return CM.state(w)


def family_states(rec: Record, fam_ev: dict) -> tuple[dict, dict]:
    v = fam_ev["payload"]["value"]
    base = state_of_content(rec.get(v["base"])["payload"]["content"])
    worlds = {w["id"]: state_of_content(rec.get(w["statement"])["payload"]["content"]) for w in v["worlds"]}
    return base, worlds


# ------------------------------------------------------------------------------------------------ building the record

def statement(rec: Record, b, writer: str, source_ev: dict) -> dict:
    return rec.append("statement", W(writer), {
        "text": b.text, "language": "L2", "parser": PARSER, "id": b.id, "name": b.name,
        "content": L2._plain(L2._content(b)), "content_digest": L2.identity(b), "source": source_ev["digest"]},
        reads=[], boundary=TAG)


def source(rec: Record, key: str, language: str, writer: str) -> dict:
    text = open(SRC[key]).read()
    return rec.append("source", W(writer), {"file": rel(SRC[key]), "text": text, "sha256": file_sha256(SRC[key]),
                                            "language": language}, boundary=TAG)


def inp(rec: Record, role: str, value, writer: str, reads=()) -> dict:
    return rec.append("input", W(writer), {"role": role, "value": value}, reads=list(reads), boundary=TAG)


def _judgment(run: str) -> dict | None:
    if not compile_b.RUNS[run][1]:
        return None
    j = INPUTS["restatement_judgment"]
    return {"judgment": j["judgment"], "stated_by": j["stated_by"], "script_stated": True}


def file_cell(rec, ctx, spec, compiler, args, reads, prefix, form, label, family=None, meta=None, judgment=None):
    comp = file_compile(rec, spec, compiler, args, reads,
                        update_component={"target": "Gen", "candidate": prefix + "Gen", "prefix": prefix}, meta=meta)
    indices = comp["payload"]["loader_record"]["loaded"]["indices"]
    call = call_record(indices, indices_passed=True)
    extra = [family] if family else []
    return file_check(rec, comp, call, ctx["checker"], reads_extra=extra, judgment=judgment, form=form, label=label)


def job_set(rec, form, spec_target, jobs, reads) -> dict:
    return rec.append("job_set", {"name": "the M3 driver, filing the job set of M1's compile", "as": "script"},
                      {"form": form, "target_content_digest": content_digest("target", spec_target),
                       "jobs": [{"job": j, "question": q} for j, q in jobs]}, reads=reads)


def build_m1_record(path: str, progress=None) -> dict:
    """Section 4.1: M1's runs made once more with the record on."""
    rec = Record(path)
    ctx: dict = {"checker": checker_provenance(REPO), "ev": {}}
    ev = ctx["ev"]
    say = progress or (lambda *_: None)

    # sources and statements
    ev["src_l1"] = source(rec, "statements.l1", "L1", "X008 (build session 6)")
    ev["src_l1b"] = source(rec, "statements_b.l1", "L1b", "X008 (build session 6)")
    ev["src_m2"] = source(rec, "accounts_m2.l2", "L2", "the M2 build agent (accounts_m2.l2)")
    pool = [(k, L2.parse(open(SRC[k]).read())) for k in ("statements.l1", "statements_b.l1", "accounts_m2.l2")]
    L2.resolve(pool)
    blocks = {k: {b.id: b for b in bs} for k, bs in pool}
    ev["stmt"] = {}
    for wid in F1:
        ev["stmt"][wid] = statement(rec, blocks["statements.l1"][wid], "X008 (build session 6)", ev["src_l1"])
    for wid in ("Wc", "Wt"):
        ev["stmt"][wid] = statement(rec, blocks["accounts_m2.l2"][wid], INPUTS["worlds"][wid]["writer"]
                                    + "; written as a world block by the M2 build agent", ev["src_m2"])

    # M1's refusals (choice B13)
    ev["refusals"] = {}
    for b in L.parse(open(SRC["statements.l1"]).read()):
        if b.refusals:
            ev["refusals"][b.id] = rec.append("refusal", {"name": "M1's copy of X008's parser (lang1_m1.parse)", "as": "script"},
                                              {"block": b.id, "parser": ref("lang1_m1.parse", os.path.join(M1, "lang1_m1.py")),
                                               "refusals": plain([r.as_dict() for r in b.refusals])}, reads=[ev["src_l1"]["digest"]])
    for b in LB.parse(open(SRC["statements_b.l1"]).read()):
        if b.refusals:
            ev["refusals"][b.id] = rec.append("refusal", {"name": "lang1b.parse", "as": "script"},
                                              {"block": b.id, "parser": ref("lang1b.parse", os.path.join(X008, "lang1b.py")),
                                               "refusals": plain([r.as_dict() for r in b.refusals])}, reads=[ev["src_l1b"]["digest"]])

    # inputs of M1 (b)
    S = ev["stmt"]
    ev["base"] = inp(rec, "base_world", {"id": "W0", "statement": S["W0"]["digest"]}, INPUTS["base_world"]["writer"], [S["W0"]["digest"]])
    ev["job_family"] = inp(rec, "job_family", {"base": S["W0"]["digest"], "worlds": [{"id": w, "statement": S[w]["digest"]} for w in JOBS]},
                           M2_INPUTS["job_family"]["writer"], [S[w]["digest"] for w in ["W0"] + JOBS])
    ev["variant"] = {}
    for v in compile_b.VARIANTS:
        ev["variant"][v] = inp(rec, "variant", {"name": v, **INPUTS["variants"][v]}, INPUTS["variants"][v]["writer"])
    ev["family"] = inp(rec, "family", {"members": [{"name": v, "event": ev["variant"][v]["digest"]} for v in compile_b.VARIANTS]},
                       "M1 (b)'s variants as M1's inputs.json lists them", [e["digest"] for e in ev["variant"].values()])
    ev["target_b"] = inp(rec, "target", INPUTS["target"], INPUTS["target"]["writer"])
    ev["target_a"] = inp(rec, "target", {"writer": compile_a.TARGET_ORIGIN["target_writer"],
                                         "written_from": compile_a.TARGET_ORIGIN["target_written_from"]}, "X008 (build session 6)")
    ev["query"] = inp(rec, "query", {"kind": "production", "target_ports": ["p1"]},
                      "M1 (b)'s compile (compile_b.py), as M1's script")
    ev["provenance"] = inp(rec, "contract_provenance", "declared", "M1 (b)'s compile (compile_b.py), as M1's script")
    ev["exclusion"] = inp(rec, "scope_exclusion", INPUTS["scope_exclusions"], INPUTS["scope_exclusions"]["writer"])
    ev["judgment"] = inp(rec, "restatement_judgment", INPUTS["restatement_judgment"], INPUTS["restatement_judgment"]["stated_by"])
    ev["assignment"] = inp(rec, "assignment", INPUTS["assignment"], INPUTS["assignment"]["writer"])
    ev["bounds"] = inp(rec, "bound_setting", INPUTS["bound_settings"], INPUTS["bound_settings"]["writer"])
    ev["runs"] = inp(rec, "run", {k: list(v) for k, v in compile_b.RUNS.items()}, "M1 specification, decision 5 (the M1 build agent)")
    ev["runner_a"] = inp(rec, "runner", RUNNER_A, "X008 (build session 6), M1's copy of its library")
    ev["runner_b"] = inp(rec, "runner", RUNNER_B, "X008 (build session 6)")

    # the states, from the filed statements, against compile_b's (choice B3)
    base, worlds = family_states(rec, ev["job_family"])
    b0, w0 = compile_b.states()
    assert (base, worlds) == (b0, w0), "the states read from the filed statements are not compile_b's"
    all_states = {"W0": base, **worlds}
    ctx.update(base=base, worlds=worlds, all_states=all_states)

    # compile (b)
    common = [ev["runs"]["digest"], ev["bounds"]["digest"], ev["query"]["digest"], ev["provenance"]["digest"]]
    ctx["b_checks"], ctx["b_at_state"], ctx["b_job_sets"] = [], [], []
    for run in compile_b.RUNS:
        assigned = compile_b.RUNS[run][1]
        jreads = [ev["judgment"]["digest"], ev["assignment"]["digest"]] if assigned else []
        for bound in compile_b.BOUNDS:
            say(f"(b) {run}/{bound}")
            for X, st in all_states.items():
                specs = {v: spec_b({"form": "at_state", "run": run, "bound": bound, "variant": v, "state": st})
                         for v in compile_b.VARIANTS}
                js = job_set(rec, "at_state", specs["G"]["target_org"], [("at:" + X, specs["G"]["question"])],
                             [S[X]["digest"], *common, *jreads])
                for v, spec in specs.items():
                    args = {"form": "at_state", "run": run, "bound": bound, "variant": v, "world": X, "state": st}
                    ctx["b_at_state"].append(file_cell(
                        rec, ctx, spec, COMPILE_B, args, [js["digest"], ev["variant"][v]["digest"], ev["target_b"]["digest"], *jreads],
                        "G_" if v == "G" else "O_", "at_state", {"variant": v, "job": "at:" + X, "world": X, "run": run, "bound": bound},
                        judgment=_judgment(run)))
            specs = {(v, j): spec_b({"form": "one_target", "run": run, "bound": bound, "variant": v, "job": j,
                                     "base": base, "worlds": worlds}) for v in compile_b.VARIANTS for j in JOBS}
            js = job_set(rec, "one_target", specs[("G", "W1")]["target_org"], [(j, specs[("G", j)]["question"]) for j in JOBS],
                         [ev["job_family"]["digest"], ev["exclusion"]["digest"], *common, *jreads])
            ctx["b_job_sets"].append(js["digest"])
            for (v, j), spec in specs.items():
                args = {"form": "one_target", "run": run, "bound": bound, "variant": v, "job": j, "base": base, "worlds": worlds}
                ctx["b_checks"].append(file_cell(
                    rec, ctx, spec, COMPILE_B, args, [js["digest"], ev["variant"][v]["digest"], ev["target_b"]["digest"], *jreads],
                    "G_" if v == "G" else "O_", "one_target", {"variant": v, "job": j, "run": run, "bound": bound},
                    family=ev["family"]["digest"], judgment=_judgment(run)))

    # compile (a): X008's compile_down, and the at-state calls in X008's encoding
    say("(a)")
    l1w = _l1_worlds()
    ctx["a_checks"], ctx["a_at_state"], ctx["a_not_compiled"] = [], [], []
    for mode in compile_a.MODES:
        for X, st in all_states.items():
            specs = {acc: spec_at_state_a({"state": st, "account": acc, "mode": mode}) for acc in compile_a.CLAIM_Q}
            js = job_set(rec, "at_state", specs["G"]["target_org"], [("at:" + X, specs["G"]["question"])],
                         [S[X]["digest"], ev["src_l1"]["digest"]])
            for acc, spec in specs.items():
                ctx["a_at_state"].append(file_cell(
                    rec, ctx, spec, AT_STATE_A, {"state": st, "account": acc, "mode": mode, "world": X},
                    [js["digest"], ev["src_l1"]["digest"], ev["target_a"]["digest"]], acc + "_", "at_state",
                    {"variant": acc, "job": "at:" + X, "world": X, "mode": mode}))
        for wid in F1:
            cd, specs = compile_down_specs(wid, l1w[wid], l1w["W0"], mode)
            if not specs:
                why = cd.get("why") or next(iter(c.get("why") for c in cd.get("verdicts", {}).values()), None)
                ctx["a_not_compiled"].append(rec.append("refusal", {"name": "compile_down (M1's copy of X008's compile)", "as": "script"},
                                                        {"block": wid, "mode": mode, "code": "not_one_target", "reason": why},
                                                        reads=[ev["src_l1"]["digest"], S[wid]["digest"]]))
                continue
            js = job_set(rec, "compile_down", specs["G"]["target_org"], [(wid, specs["G"]["question"])],
                         [ev["src_l1"]["digest"], S[wid]["digest"], ev["target_a"]["digest"]])
            meta = {"knobs": cd["knobs"], "constants": cd["constants"]}
            for acc, spec in specs.items():
                ctx["a_checks"].append(file_cell(
                    rec, ctx, spec, COMPILE_DOWN, {"mode": mode, "world": wid, "account": acc},
                    [js["digest"], ev["src_l1"]["digest"], ev["target_a"]["digest"]], acc + "_", "compile_down",
                    {"variant": acc, "job": wid, "mode": mode}, meta=meta))

    # runner cells
    say("runner")
    ctx["runner"] = []
    blocks1 = {b.id: b for b in L.parse(open(SRC["statements.l1"]).read()) if not b.refusals}
    for acc in ("G", "O"):
        for i, c in enumerate(blocks1[acc].parsed["claims"]):
            name = c["kind"] if c["kind"] != "fades" else "fades-without-copying"
            for wid in F1:
                args = {"part": "A", "account": acc, "claim_index": i, "world": wid}
                r = runner_A(args)
                ctx["runner"].append(rec.append("runner_cell", {"name": "X008's runner (M1's copy, lang1_m1)", "as": "runner"},
                                                {"part": "A", "key": f"{acc}/{name}/{wid}", "account": acc, "claim": c["line"],
                                                 "world": wid, **r, "runner": RUNNER_A, "runner_part": runner_part(acc, c), "args": args},
                                                reads=[ev["src_l1"]["digest"], S[wid]["digest"], ev["runner_a"]["digest"]]))
    bby = {b.id: b for b in LB.parse(open(SRC["statements_b.l1"]).read()) if not b.refusals}
    for acc in ("Gb", "Ob", "Cb"):
        a = bby[acc].parsed
        for i, c in enumerate(a["claims"]):
            for wid in bby["P2"].parsed["families"][c["family"]]:
                args = {"part": "B", "account": acc, "claim_index": i, "world": wid}
                r = runner_B(args)
                ctx["runner"].append(rec.append("runner_cell", {"name": "lang1b (X008 part B)", "as": "runner"},
                                                {"part": "B", "key": f"{acc}/{wid}", "account": acc, "world": wid, **r,
                                                 "runner": RUNNER_B, "runner_part": runner_part(acc, None), "args": args},
                                                reads=[ev["src_l1b"]["digest"], ev["src_l1"]["digest"], S[wid]["digest"], ev["runner_b"]["digest"]]))
    return {"rec": rec, "ctx": ctx}


# ------------------------------------------------------------------------------------------------ readings (derived)

def _ce_view(ce):
    return None if not ce else {k: ce.get(k) for k in ("kind", "pair", "direction", "y", "z")}


def _origin(rec: Record, chk: dict) -> dict:
    comp = reads_of(rec, chk, "compile")[0]
    tgt = [e for e in reads_of(rec, comp, "input", "target")][0]["payload"]["value"]
    return {"target_writer": tgt["writer"], "target_written_from": tgt["written_from"], "no_receipt": no_receipt(rec, chk)}


def readings_b(e: dict, variant: str, job: str, worlds: dict, all_states: dict, ats: dict, run: str, bound: str) -> dict:
    """compile_b.run's readings (M1 specification, decisions 10 to 14), from a cell's effective result."""
    cs = e.get("conjunct_status") or {}
    ce = e.get("counterexample")
    if cs.get("F1") != "false":
        why = "not asked: F1 holds" if cs.get("F1") == "true" else f"not asked: F1 is {cs.get('F1')}"
        return {k: {"value": None, "why": why} for k in ("r1", "r1_model_side", "r2", "r3")}
    if not ce or ce.get("kind") != "F1Counterexample":
        why = "not asked: the envelope's counterexample is not F1's"
        return {k: {"value": None, "why": why} for k in ("r1", "r1_model_side", "r2", "r3")}
    pre = "G_" if variant == "G" else "O_"
    pm = {pre + n: n for n in PARAMS + ["p1"]}
    out = {"r1": r1(ce, pm, variant == "G", all_states), "r1_model_side": r1_model_side(ce, pm, all_states)}
    pair = ce.get("pair")
    pw = "W0" if pair == "id" else (pair[1:] if pair and pair[1:] in worlds else None)
    out["r2"] = {"value": ats.get((run, bound, variant, pw)) if pw else None, "pair_world": pw}
    r3w = {X: ats.get((run, bound, variant, X)) for X in ("W0", job)}
    val = True if any(v is True for v in r3w.values()) else (None if any(v is None for v in r3w.values()) else False)
    out["r3"] = {"value": val, "contract_worlds": r3w}
    return out


def readings_a(e: dict, acc: str, mode: str, meta: dict, all_states: dict, ats: dict) -> tuple[dict, dict]:
    """compile_a.run's readings of (a)'s cells, from a cell's effective result and the compile's knobs."""
    pstates = compile_a.pair_states(meta) if meta.get("knobs") else {}
    pworld = {p: compile_a.world_of(st, all_states) for p, st in pstates.items()}
    cs = e.get("conjunct_status") or {}
    ece = e.get("counterexample")
    if cs.get("F1") != "false" or not ece or ece.get("kind") != "F1Counterexample":
        why = "not asked: F1 holds" if cs.get("F1") == "true" else f"not asked: F1 is {cs.get('F1')} or no F1 witness"
        return {k: {"value": None, "why": why} for k in ("r1", "r1_model_side", "r2", "r3")}, pworld
    pm = {f"{acc}_{k}": k for k in ("p0", "p1", "sAA", "sAa", "saa", "t")}
    out = {"r1": r1(ece, pm, compile_a.CLAIM_Q[acc] == "copies", all_states, constants=meta["constants"]),
           "r1_model_side": r1_model_side(ece, pm, all_states, constants=meta["constants"])}
    pw = pworld.get(ece.get("pair"))
    out["r2"] = ({"value": ats.get((mode, acc, pw)), "pair_world": pw} if pw else
                 {"value": None, "pair_world": None, "why": "no world at the pair"})
    cw = {p: w for p, w in pworld.items() if w}
    if not cw:
        out["r3"] = {"value": None, "contract_worlds": {}, "why": "no world at any pair of the contract"}
    else:
        vals = {w: ats.get((mode, acc, w)) for w in cw.values()}
        val = True if any(v is True for v in vals.values()) else (None if any(v is None for v in vals.values()) else False)
        out["r3"] = {"value": val, "contract_worlds": vals}
    return out, pworld


def _eff(rec: Record, chk: dict, eff: dict | None) -> dict:
    if eff is not None and chk["digest"] in eff:
        return eff[chk["digest"]]
    p = chk["payload"]
    return p["rerun"] if (p["result"].get("status") == "timeout" and p["rerun"]) else p["result"]


def tables(rec: Record, b_checks, b_at, a_checks, a_at, all_states, worlds, eff: dict | None = None) -> dict:
    """M1's tables rebuilt from the log: cells read from the recorded results, or from `eff` (a replay's
    effective results by check digest), with origin and readings derived."""
    ats_b, at_b = {}, {}
    for c in b_at:
        lab = c["payload"]["label"]
        e = _eff(rec, c, eff)
        w = compile_b.witness_at_state(e)
        ats_b[(lab["run"], lab["bound"], lab["variant"], lab["world"])] = w
        at_b[f"{lab['run']}/{lab['bound']}/{lab['variant']}/{lab['world']}"] = {
            "status": e.get("status"), "conjunct_status": e.get("conjunct_status"),
            "counterexample": _ce_view(e.get("counterexample")), "witness_at_state": w}
    cells_b = {}
    for c in b_checks:
        lab = c["payload"]["label"]
        e = _eff(rec, c, eff)
        cells_b[f"{lab['run']}/{lab['bound']}/{lab['variant']}/{lab['job']}"] = {
            "status": e.get("status"), "conjunct_status": e.get("conjunct_status"), "nc_failed_clause": e.get("nc_failed_clause"),
            "counterexample": _ce_view(e.get("counterexample")), "origin": _origin(rec, c),
            **readings_b(e, lab["variant"], lab["job"], worlds, all_states, ats_b, lab["run"], lab["bound"])}
    ats_a, at_a = {}, {}
    for c in a_at:
        lab = c["payload"]["label"]
        e = _eff(rec, c, eff)
        w = compile_a.witness_at_state(e)
        ats_a[(lab["mode"], lab["variant"], lab["world"])] = w
        at_a[f"{lab['mode']}/{lab['variant']}/{lab['world']}"] = {
            "status": e.get("status"), "conjunct_status": e.get("conjunct_status"),
            "counterexample": _ce_view(e.get("counterexample")), "witness_at_state": w}
    cells_a = {}
    for c in a_checks:
        lab = c["payload"]["label"]
        e = _eff(rec, c, eff)
        meta = reads_of(rec, c, "compile")[0]["payload"]["meta"]
        rd, _ = readings_a(e, lab["variant"], lab["mode"], meta, all_states, ats_a)
        cells_a[f"{lab['mode']}/{lab['variant']}/{lab['job']}"] = {
            "status": e.get("status"), "conjunct_status": e.get("conjunct_status"), "nc_failed_clause": e.get("nc_failed_clause"),
            "counterexample": _ce_view(e.get("counterexample")), "origin": _origin(rec, c), **rd}
    return {"b": cells_b, "b_at_state": at_b, "a": cells_a, "a_at_state": at_a}


def runner_table(rec: Record, runner_events, results: dict | None = None) -> dict:
    out = {}
    for c in runner_events:
        p = dict(c["payload"])
        if results is not None and c["digest"] in results:
            p.update(results[c["digest"]])
        o = {"runner_part": p["runner_part"]["text"], "no_receipt": no_receipt(rec, c)}
        row = {"verdict": p["verdict"], "origin": o}
        if p.get("failures") is not None:
            row["failures"] = p["failures"]
            row["checks"] = (p.get("counts") or {}).get("checks")
        out[(p["part"], p["key"])] = row
    return out


def derive_readings(rec: Record, ctx: dict):
    """What replay is handed: the readings and at-state witnesses, recomputed from effective results."""
    def derive(eff: dict) -> dict:
        t = tables(rec, ctx["b_checks"], ctx["b_at_state"], ctx["a_checks"], ctx["a_at_state"], ctx["all_states"],
                   ctx["worlds"], eff=eff)
        out = {}
        for grp in ("b", "a"):
            out[f"readings_{grp}"] = {k: [c[r] for r in ("r1", "r1_model_side", "r2", "r3")] for k, c in t[grp].items()}
        for grp in ("b_at_state", "a_at_state"):
            out[f"witness_{grp}"] = {k: c["witness_at_state"] for k, c in t[grp].items()}
        return out
    return derive


# ------------------------------------------------------------------------------------------------ comparison with M1

def compare_with_m1(t: dict, runner: dict, rec: Record, ctx: dict) -> list[str]:
    """Field by field against M1's run of record (m1_cells.json) and pinned_from_run_2.json."""
    R = json.load(open(os.path.join(M1, "report", "m1_cells.json")))
    P = C.load_json("pinned_from_run_2.json")
    bad: list[str] = []

    def eq(name, got, want):
        if got != want:
            bad.append(f"{name}: got {json.dumps(got, default=str)[:300]}, M1 {json.dumps(want, default=str)[:300]}")

    m1b = {f"{c['run']}/{c['bound']}/{c['variant']}/{c['world']}": c for c in R["b"]["cells"]}
    eq("b cells", sorted(t["b"]), sorted(m1b))
    for k, c in m1b.items():
        g = t["b"].get(k, {})
        for f in ("status", "conjunct_status", "nc_failed_clause", "origin", "r1", "r1_model_side", "r2", "r3"):
            eq(f"b {k} {f}", g.get(f), c.get(f))
        eq(f"b {k} counterexample", g.get("counterexample"), _ce_view(c.get("counterexample")))
    m1bat = {f"{c['run']}/{c['bound']}/{c['variant']}/{c['world']}": c for c in R["b"]["at_state"]}
    eq("b at-state cells", sorted(t["b_at_state"]), sorted(m1bat))
    for k, c in m1bat.items():
        g = t["b_at_state"].get(k, {})
        for f in ("status", "conjunct_status", "witness_at_state"):
            eq(f"b at {k} {f}", g.get(f), c.get(f))
        eq(f"b at {k} counterexample", g.get("counterexample"), _ce_view(c.get("counterexample")))
    eq("a cells", sorted(t["a"]), sorted(R["a"]["compile"]))
    for k, c in R["a"]["compile"].items():
        g = t["a"].get(k, {})
        for f in ("status", "conjunct_status", "nc_failed_clause", "origin", "r1", "r1_model_side", "r2", "r3"):
            eq(f"a {k} {f}", g.get(f), c.get(f))
        eq(f"a {k} counterexample", g.get("counterexample"), _ce_view(c.get("counterexample")))
    m1aat = {f"{c['mode']}/{c['variant']}/{c['world']}": c for c in R["a"]["at_state"]}
    eq("a at-state cells", sorted(t["a_at_state"]), sorted(m1aat))
    for k, c in m1aat.items():
        g = t["a_at_state"].get(k, {})
        for f in ("status", "conjunct_status", "witness_at_state"):
            eq(f"a at {k} {f}", g.get(f), c.get(f))
        eq(f"a at {k} counterexample", g.get("counterexample"), _ce_view(c.get("counterexample")))
    # runner
    for part, grp in (("A", "runner_A"), ("B", "runner_B")):
        eq(f"runner {part} cells", sorted(k for p, k in runner if p == part), sorted(R["a"][grp]))
        for k, c in R["a"][grp].items():
            g = runner.get((part, k), {})
            eq(f"runner {part} {k} verdict", g.get("verdict"), c.get("verdict"))
            eq(f"runner {part} {k} failures/checks", (g.get("failures"), g.get("checks")), (c.get("failures"), c.get("checks")))
            eq(f"runner {part} {k} origin", g.get("origin"), {"runner_part": c["origin"]["runner_part"], "no_receipt": c["origin"]["no_receipt"]})
    # refusals
    ref_got = {e["payload"]["block"]: [r["line_no"] for r in e["payload"]["refusals"]] for e in ctx["ev"]["refusals"].values()}
    eq("refused blocks", sorted(ref_got), sorted(R["a"]["refused"]))
    for k, v in R["a"]["refused"].items():
        eq(f"refusal lines {k}", ref_got.get(k), [r["line_no"] for r in v])
    nc = sorted({e["payload"]["block"] for e in ctx["a_not_compiled"]})
    eq("not compiled", nc, sorted(R["a"]["not_compiled"]))
    # pinned
    for grp, got in (("a", t["a"]), ("b", t["b"])):
        eq(f"pinned {grp} cells", sorted(got), sorted(P[grp]))
        for k, w in P[grp].items():
            g = got.get(k, {})
            for f in ("status", "conjunct_status", "nc_failed_clause", "counterexample", "origin"):
                eq(f"pinned {grp} {k} {f}", g.get(f), w[f])
    return bad


# ------------------------------------------------------------------------------------------------ vary with W3' (S3)

def run_vary_w3p(rec: Record, ctx: dict, progress=None) -> dict:
    say = progress or (lambda *_: None)
    ev = ctx["ev"]
    n_before = len(rec.events)
    src = source(rec, "w3prime.l2", "L2", "the M3 build agent (w3prime.l2)")
    blocks = L2.parse(open(SRC["w3prime.l2"]).read())
    pool = [("statements.l1", L2.parse(open(SRC["statements.l1"]).read())), ("w3prime.l2", blocks)]
    L2.resolve(pool)
    b = blocks[0]
    assert not b.refusals, b.refusals
    s_w3p = statement(rec, b, "the M3 build agent, from M3's text (W3 with passing 6/10 for 9/10)", src)
    S = dict(ev["stmt"], W3p=s_w3p)
    jobs8 = JOBS + ["W3p"]
    fam8 = inp(rec, "job_family", {"base": S["W0"]["digest"], "worlds": [{"id": w, "statement": S[w]["digest"]} for w in jobs8]},
               "the M3 build agent: M1 (b)'s job family with W3' added (M3 (b))", [S[w]["digest"] for w in ["W0"] + jobs8])
    base, worlds = family_states(rec, fam8)
    all9 = {"W0": base, **worlds}
    common = [ev["runs"]["digest"], ev["bounds"]["digest"], ev["query"]["digest"], ev["provenance"]["digest"]]
    new_checks, new_at, job_sets, reused = [], [], [], []
    old_at = {(c["payload"]["label"]["run"], c["payload"]["label"]["bound"], c["payload"]["label"]["variant"],
               c["payload"]["label"]["world"]): c for c in ctx["b_at_state"]}
    for run in compile_b.RUNS:
        assigned = compile_b.RUNS[run][1]
        jreads = [ev["judgment"]["digest"], ev["assignment"]["digest"]] if assigned else []
        for bound in compile_b.BOUNDS:
            say(f"vary {run}/{bound}")
            # at-state: reuse what does not depend on the job family; W3' is new (choice B11)
            for X, st in all9.items():
                if X != "W3p":
                    for v in compile_b.VARIANTS:
                        spec = spec_b({"form": "at_state", "run": run, "bound": bound, "variant": v, "state": st})
                        old = old_at[(run, bound, v, X)]
                        oc = reads_of(rec, old, "compile")[0]
                        assert content_digest("spec", spec) == oc["payload"]["spec_content_digest"], (run, bound, v, X)
                        reused.append(old)
                    continue
                specs = {v: spec_b({"form": "at_state", "run": run, "bound": bound, "variant": v, "state": st}) for v in compile_b.VARIANTS}
                js = job_set(rec, "at_state", specs["G"]["target_org"], [("at:" + X, specs["G"]["question"])], [S[X]["digest"], *common, *jreads])
                for v, spec in specs.items():
                    args = {"form": "at_state", "run": run, "bound": bound, "variant": v, "world": X, "state": st}
                    new_at.append(file_cell(rec, ctx, spec, COMPILE_B, args,
                                            [js["digest"], ev["variant"][v]["digest"], ev["target_b"]["digest"], *jreads],
                                            "G_" if v == "G" else "O_", "at_state",
                                            {"variant": v, "job": "at:" + X, "world": X, "run": run, "bound": bound}, judgment=_judgment(run)))
            specs = {(v, j): spec_b({"form": "one_target", "run": run, "bound": bound, "variant": v, "job": j, "base": base, "worlds": worlds})
                     for v in compile_b.VARIANTS for j in jobs8}
            js = job_set(rec, "one_target", specs[("G", "W1")]["target_org"], [(j, specs[("G", j)]["question"]) for j in jobs8],
                         [fam8["digest"], ev["exclusion"]["digest"], *common, *jreads])
            job_sets.append(js["digest"])
            for (v, j), spec in specs.items():
                args = {"form": "one_target", "run": run, "bound": bound, "variant": v, "job": j, "base": base, "worlds": worlds}
                new_checks.append(file_cell(rec, ctx, spec, COMPILE_B, args,
                                            [js["digest"], ev["variant"][v]["digest"], ev["target_b"]["digest"], *jreads],
                                            "G_" if v == "G" else "O_", "one_target", {"variant": v, "job": j, "run": run, "bound": bound},
                                            family=ev["family"]["digest"], judgment=_judgment(run)))

    def key(c):
        lab = c["payload"]["label"]
        fam = reads_of(rec, reads_of(rec, reads_of(rec, c, "compile")[0], "job_set")[0], "input", "job_family")[0]
        stmt = {w["id"]: w["statement"] for w in fam["payload"]["value"]["worlds"]}[lab["job"]]
        return (lab["variant"], rec.get(stmt)["payload"]["content_digest"], lab["run"], lab["bound"])
    from fable_constructor.replay import vary_event
    vev = vary_event(rec, ev["job_family"], fam8, ctx["b_checks"], new_checks, key)
    return {"n_before": n_before, "new_checks": new_checks, "new_at": new_at, "reused_at": reused, "job_sets": job_sets,
            "vary": vev, "all_states": all9, "worlds": worlds, "family8": fam8, "w3p": s_w3p}


# ------------------------------------------------------------------------------------------------ Derivation 10 (decision 17)

def derivation10_calls() -> dict:
    from tests.fable_harness.m2_witness_builders import (build_derivation10_K1_criticism, build_derivation10_S1_variant,
                                                         build_derivation10_swap_and_recoded)
    d, e, q, c = build_derivation10_K1_criticism()
    p2, s2, c2, q2, _, _ = build_derivation10_S1_variant("2comp_bg")
    p3, s3, c3, q3, _, qs = build_derivation10_S1_variant("3comp")
    pp, sw, csw, crec, qe, _ = build_derivation10_swap_and_recoded()
    return {"W1-03c": (d, e, q, c), "W1-04a": (p2, s2, q2, c2), "W1-04b": (p3, s3, q3, c3),
            "W1-06a": (p3, s3, qs, c3), "W1-06b": (p3, sw, qs, csw), "W1-06c": (pp, sw, qe, csw), "W1-06d": (pp, sw, qe, crec)}


D10_WRITER = ("Derivation 10 (Draft lines 835 to 847), encoded by the harness build agents "
              "(tests/fable_harness/m2_witness_builders.py)")


def record_derivation10(rec: Record, checker: dict) -> dict:
    out = {}
    for name, (t, m, q, c) in derivation10_calls().items():
        i = inp(rec, "built_ir", {"witness": name, **built_ir_value({"target": t, "model": m, "question": q, "candidate": c})},
                D10_WRITER)
        call = call_record(None, indices_passed=False)
        out[name] = file_check(rec, i, call, checker, form="built_ir", label={"witness": name})
    return out
