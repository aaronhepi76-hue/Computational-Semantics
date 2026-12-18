"""M7's driver (11_m7_checker_share_specification.md, sections 3.5, 3.7, 4, 5 and 6): files the sources, the inputs,
the variants (stated, and the footprint rule's under readings a and b), the job sets, the compiles and the checks into
one record; derives each cell's outcome, pair, what it turned on, M1's world-state readings, `no_receipt`, the runner's
verdicts and whether it is settled under each reading; counts; and writes the report. Also derives, from the filed
per-cell expectations alone and before any checker call, the expected counts (`expected_count_table`).

Fixture code: it knows this case. The package code it uses is fable_constructor's record, cells, derive and footprint.

Writer: the M7 build agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import json
import os
import sys
import time
from fractions import Fraction as F
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
for p in (HERE, os.path.join(FIX, "m4"), os.path.join(FIX, "m2")):
    if p not in sys.path:
        sys.path.insert(0, p)

import compile_m7 as C  # noqa: E402

from fable_constructor import cells as CL  # noqa: E402
from fable_constructor.derive import no_receipt_of_spec  # noqa: E402
from fable_constructor.footprint import footprint_anchors  # noqa: E402
from fable_constructor.record import Record, RecordError, content_digest, file_sha256, input_payload  # noqa: E402

DRIVER = os.path.abspath(__file__)
INPUTS_F, TRANSPORTS_F, EXPECTED_F = (os.path.join(HERE, n) for n in ("inputs_m7.json", "transports_m7.json", "expected_m7.json"))
X009_L3 = os.path.join(FIX, "m4", "x009.l3")
INPUTS = json.load(open(INPUTS_F))
TRANSPORTS = json.load(open(TRANSPORTS_F))
ALTS = INPUTS["run"]["value"]["alternatives"]
ACCOUNTS = {"spec": ["Gm", "Gl", "Gh"], "x010": ["Gm4", "Gl", "Gh"]}
LABELS = ("stated", "rule a", "rule b")
W = INPUTS["writers"]
TAG = INPUTS["boundary_tag"]
NOT_TRUE = (False, None, "not decided", "vacuous")


def expected() -> dict:
    return json.load(open(EXPECTED_F))


def rel(path: str) -> str:
    return os.path.relpath(path, REPO)


def ref(name: str, path: str, data: tuple = ()) -> dict:
    out = {"name": name, "file": rel(path), "sha256": file_sha256(path)}
    if data:
        out["data_files"] = [{"file": rel(p), "sha256": file_sha256(p)} for p in data]
    return out


COMPILER = ref("compile_m7", os.path.join(HERE, "compile_m7.py"),
               data=(C.RUN_PY, C.RUN_V4_PY, TRANSPORTS_F, INPUTS_F, DRIVER))
CONTROL_COMPILER = ref("x010_run_v4.build_spec", C.RUN_V4_PY, data=(os.path.join(HERE, "compile_m7.py"), DRIVER))


# ------------------------------------------------------------------------------------------------ the maps (section 4)

def variant_templates() -> list[tuple[str, str, str, dict]]:
    """(name, form, kind, template): the stated maps of transports_m7.json and the rule's expected maps."""
    out = []
    for key, v in expected()["variants"].items():
        if key.startswith("_"):
            continue
        t = v["template"] if "template" in v else TRANSPORTS[v["stated_in"]][v["kind"]]
        out.append((v["name"], v["form"], v["kind"], t))
    return out


def name_of(form: str, kind: str, lam: dict) -> str:
    for name, f, k, t in variant_templates():
        if f == form and k == kind and C.instantiate(t, list(lam)) == lam:
            return name
    return f"unnamed:{form}:{kind}"


def labelled_maps(tag: str, form: str, base: str, kind: str, at_state: bool = False) -> dict:
    """The three labelled maps of one account for one target: stated (instantiated), and the rule's under a and b."""
    o = C.Org(tag, base, "box", form, at_state)
    pre = ("Gm" if kind == "Gm4" else kind) + "_"
    target, tw = o.build("", "true")
    model, mw = o.build(pre, kind)
    pm = {p: p[len(pre):] for p in model["ports"]}
    stated = C.instantiate(TRANSPORTS[f"{form}_form"][kind], list(model["components"]))
    return {"stated": stated,
            "rule a": footprint_anchors(target, model, tw, mw, pm, "a"),
            "rule b": footprint_anchors(target, model, tw, mw, pm, "b"),
            "_rule_input": {"target_components": target["components"], "model_components": model["components"],
                            "target_writes": tw, "model_writes": mw, "port_map": pm}}


def variants_of(tag: str, form: str, base: str, kind: str, at_state: bool = False) -> list[dict]:
    """Decision 11: maps equal as lists are one variant, checked once and reported under every label naming it."""
    m = labelled_maps(tag, form, base, kind, at_state)
    out: list[dict] = []
    for lab in LABELS:
        hit = next((v for v in out if v["lam"] == m[lab]), None)
        if hit:
            hit["labels"].append(lab)
        else:
            out.append({"lam": m[lab], "labels": [lab], "name": name_of(form, kind, m[lab]), "kind": kind})
    return out


# ------------------------------------------------------------------------------------------------ provenance

def x009_run_state(text: str | None = None) -> dict:
    """Decision 14: whether X009's account (by name) reads the run's state, from M4's parse of x009.l3 (or of the
    text given, as a record's source event holds it)."""
    import lang_m4 as L3
    blocks = {b.id: b for b in L3.parse(open(X009_L3).read() if text is None else text)}
    return {a: any(L3.reads_run(t) for t in blocks[a].parsed["quantities"].values()) for a in ("Gm", "Gl", "Gh")}


# ------------------------------------------------------------------------------------------------ a check (M7's cell)

def _run_keep_subset(spec: dict, call: dict, subsets: list) -> dict:
    """cells._run_spec as M3 built it, and the F1 counterexample's subset kept beside the result (ruling 7: in M7's
    own cell, so that the result itself is read_verdict's and replay compares it unchanged)."""
    from fable_harness.ir import load_compact_spec
    from fable_harness.kernel import check_account
    b = load_compact_spec(json.loads(json.dumps(spec)))
    kw = CL._call_kwargs(call)
    if call["indices_passed"]:
        if b.indices.model_dump(mode="json") != call["indices"]:
            raise RecordError("indices_differ", "the loader's indices for the stored spec are not the recorded ones")
        kw["indices"] = b.indices
    v = check_account(b.target_org, b.candidate.model_org, b.question, b.candidate, **kw)
    ce = v.counterexample.model_dump(mode="json") if v.counterexample is not None else {}
    subsets.append(ce.get("subset_U"))
    return CL.read_verdict(v)


def file_check_m7(rec: Record, comp: dict, call: dict, checker: dict, rerun: bool = True) -> dict:
    p = comp["payload"]
    if content_digest("spec", p["spec"]) != p["spec_content_digest"]:
        raise RecordError("content_digest", "the stored spec no longer has its recorded digest", comp["seq"])
    subsets: list = []
    fn = lambda: _run_keep_subset(p["spec"], call, subsets)  # noqa: E731
    if rerun:
        first, again = CL.with_rerun(fn)
    else:
        # the long cap is run once by design; the call says so (15 specification, C2)
        call = {**call, "rerun_on_timeout": False}
        first, again = CL._timed(fn), None
    subsets += [None] * (1 + (again is not None) - len(subsets))
    js = [r for r in comp["reads"] if rec.get(r)["kind"] == "job_set"]
    form = rec.get(js[0])["payload"]["form"] if js else None   # the job set's form (15 specification, C2)
    payload = {"form": form, "label": None, "result": first, "rerun": again, "call": call, "checker": checker,
               "judgment": None, "context": CL.context(),
               "m7_subset": {"result": subsets[0], "rerun": subsets[1] if again is not None else None,
                             "why": "F1Counterexample.subset_U, kept by M7's cell (ruling 7); read_verdict drops it"}}
    return rec.append("check", CL.CHECKER_WRITER, payload, reads=[comp["digest"]])


# ------------------------------------------------------------------------------------------------ filing (decision 8)

def _plain(v):
    if isinstance(v, F):
        return str(v)
    if isinstance(v, dict):
        return {k: _plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_plain(x) for x in v]
    return v


def world_value(tag: str) -> dict:
    w = C.WORLDS[tag] if tag != "base" else C.BASE
    return {"tag": tag, "x010_id": w["id"], "start": _plain(w["start"]), "wA": _plain(w["wA"]), "wB": _plain(w["wB"]),
            "r": _plain(w["r"])}


class Filer:
    def __init__(self, path: str, checker: dict, caps: dict, say=None):
        self.rec = Record(path)
        self.checker, self.caps = checker, caps
        self.say = say or (lambda *_: None)
        self.ev: dict = {}

    def inp(self, role: str, writer: dict, value, reads=()) -> dict:
        return self.rec.append("input", writer, input_payload(role, value), reads=list(reads), boundary=TAG)

    def common(self) -> list[str]:
        return [self.ev[k]["digest"] for k in ("job_family", "base_world", "run", "resource_caps", "query",
                                                 "contract_provenance", "port_naming")] + \
            [e["digest"] for e in self.ev["bound_setting"]]

    def file_sources_and_inputs(self) -> None:
        rec = self.rec
        for key, path, wkey, lang in (("run.py", C.RUN_PY, "x010", "python"), ("run_v4.py", C.RUN_V4_PY, "x010", "python"),
                                      ("x009.l3", X009_L3, "x009_l3", "L3"),
                                      ("transports_m7.json", TRANSPORTS_F, "m7", "json")):
            raw = open(path, "rb").read()
            self.ev[key] = rec.append("source", W[wkey], {"file": rel(path), "text": raw.decode("utf-8"),
                                                          "sha256": file_sha256(path), "language": lang}, boundary=TAG)
        src = [self.ev["run.py"]["digest"]]
        self.ev["base_world"] = self.inp("base_world", W["x010"], {"x010_base": world_value("base"),
                                                                 "from": "run.py worlds()"}, src)
        self.ev["job_family"] = self.inp("job_family", W["x010"], {"from": "run.py worlds()",
                                                                  "world_list": [world_value(t) for t in C.TAGS]}, src)
        self.ev["bound_setting"] = [self.inp("bound_setting", W["m7"], b) for b in INPUTS["bound_setting"]["value"]]
        for k in ("run", "resource_caps", "query", "contract_provenance", "port_naming"):
            self.ev[k] = self.inp(INPUTS[k]["role"], W[INPUTS[k]["writer"]], INPUTS[k]["value"], src if k == "query" else ())

    def file_variants(self, targets: list[tuple[str, str, str, bool]]) -> dict:
        """For each (form, base, tag, at_state): the writer assignments the rule reads (an `assignment` input), then
        every labelled map as a `variant` input (stated: the stated writer; rule a, b: the operator). Returns, per
        (form, base, tag, at_state, kind), the variants with the digests of the inputs that state them."""
        out = {}
        for form, base, tag, at in targets:
            for kind in ACCOUNTS[form]:
                m = labelled_maps(tag, form, base, kind, at)
                asg = self.inp("assignment", W["m7"], {"form": form, "base": base, "target": tag, "at_state": at,
                                                       "account": kind, **m["_rule_input"]},
                               [self.ev["run.py"]["digest"]])
                tr_src = self.ev["transports_m7.json"]["digest"]
                vs = variants_of(tag, form, base, kind, at)
                for v in vs:
                    v["inputs"] = []
                    for lab in v["labels"]:
                        if lab == "stated":
                            wr = TRANSPORTS[f"{form}_form"]["_writer"]
                            reads = [tr_src, self.ev["port_naming"]["digest"]]
                        else:
                            wr = {"name": W["operator"]["name"].format(reading=lab[-1]), "as": "operator"}
                            reads = [self.ev["run.py"]["digest"], asg["digest"], self.ev["port_naming"]["digest"]]
                        e = self.inp("variant", wr, {"account": kind, "form": form, "base": base, "target": tag,
                                                     "at_state": at, "label": lab, "variant": v["name"], "lam": v["lam"]},
                                     reads)
                        v["inputs"].append(e["digest"])
                out[(form, base, tag, at, kind)] = vs
        return out

    def job_set(self, form: str, payload_extra: dict, target: dict, reads: list[str]) -> dict:
        wr = dict(W["driver"])
        return self.rec.append("job_set", wr, {"form": form, "target_content_digest": content_digest("target", target),
                                               **payload_extra}, reads=reads)

    def compile_and_check(self, spec: dict, js: dict, reads: list[str], args: dict, compiler: dict = COMPILER,
                          caps: dict | None = None, rerun: bool = True) -> dict:
        from fable_harness.ir import load_compact_spec
        b = load_compact_spec(json.loads(json.dumps(spec)))
        comp = CL.file_compile(self.rec, spec, compiler, args, [js["digest"], *reads], meta=args)
        call = CL.call_record(b.indices.model_dump(mode="json"), True, caps or self.caps)
        return file_check_m7(self.rec, comp, call, self.checker, rerun=rerun)


# ------------------------------------------------------------------------------------------------ reading a cell

def outcome_of(res: dict) -> str:
    st = res.get("status")
    if st in ("timeout", "error"):
        return st
    ce = res.get("counterexample") or {}
    if ce.get("kind") == "ExposureDefect":
        return "exposure"
    if ce.get("kind") == "F1Counterexample":
        return "F1@id" if ce.get("pair") == "id" else "F1@e"
    if st == "certified":
        return "certified"
    conj = res.get("conjunct_status") or {}
    if st == "refuted" and conj.get("F1") == "true" and conj.get("NonCircular") == "false":
        return "NC"
    return "other"


def nc_of(res: dict) -> str | None:
    conj = res.get("conjunct_status") or {}
    if "NonCircular" not in conj:
        return None
    return "true" if conj["NonCircular"] == "true" else (res.get("nc_failed_clause") or "false")


def _frac(s: str) -> F:
    return F(s)


def point_reading(side: dict, cands: list[str]) -> object:
    """(r1)/(r1'): true iff some candidate world agrees with the point on every state variable it carries;
    "vacuous" when the point carries no state variable (ruling 6, counted apart)."""
    carried = {v: _frac(side[v]) for v in C.STATE_VARS if v in side}
    if not carried:
        return "vacuous"
    for t in cands:
        wv = C.world_values(t)
        if all(wv[v] == val for v, val in carried.items()):
            return True
    return False


def pair_dependence(spec: dict, subset: list | None, pair: str) -> bool | None:
    """Ruling 2: whether the subset's two sides change between the contract's pairs at all: some component of U, or of
    its anchors, is replaced by the world's edit."""
    if not subset:
        return None
    cand = spec["candidate"]
    lam = cand["transport"]["lam"]
    m_rep = {c for e in cand["model_org"]["edits"] if isinstance(e, dict) for c in e.get("repl", [])}
    t_rep = {c for e in spec["target_org"]["edits"] if isinstance(e, dict) for c in e.get("repl", [])}
    anchors = {a for u in subset for a in lam.get(u, [])}
    return bool(set(subset) & m_rep or anchors & t_rep)


def no_receipt(spec: dict, kind: str, run_state: dict) -> dict:
    pre = ("Gm" if kind == "Gm4" else kind) + "_"
    lam = spec["candidate"]["transport"]["lam"]
    textual = any(no_receipt_of_spec(spec, {"target": t, "candidate": u, "prefix": pre})
                  for u in INPUTS["update_components"][kind] for t in lam.get(u, [])
                  if t in spec["target_org"]["relations"])
    rs = run_state[INPUTS["x009_account_of"][kind]]
    return {"textual": textual, "run_state": rs, "no_receipt": bool(textual or rs)}


def world_at_pair(alt: str, tag: str, pair: str) -> str | None:
    if pair != "id":
        return tag
    if ALTS[alt]["base"] == "world":
        return C.base_of(tag, "world")[0]
    return None   # X010's base: not one of the ten worlds (C1)


def atstate_value(out: str | None) -> object:
    return {"witness": True, "no_witness": False, "exposure": False, "timeout": "not decided", None: None}.get(out, None)


def at_outcome(res: dict) -> str:
    o = outcome_of(res)
    if o in ("F1@id", "F1@e"):
        return "witness"
    if o in ("timeout", "error", "exposure"):
        return o
    conj = res.get("conjunct_status") or {}
    return "no_witness" if conj.get("F1") == "true" else "other"


def turned_on(c: dict) -> str:
    o = c["outcome"]
    if o in ("timeout", "error"):
        return o
    if o == "exposure":
        return "exposure"
    if o in ("F1@id", "F1@e"):
        return "claim_at_world_state" if c["r2"] is True else "claim_off_world_state"
    if o == "NC":
        return "contrast_does_not_move_query"
    if o == "certified":
        return "no_receipt" if c["no_receipt"]["no_receipt"] else "claim_certified"
    return "other_conjunct"


def settled(c: dict, reading: str, runner: str) -> object:
    """Decision 15 with ruling 6: True, False, or "vacuous" where S1/S1' would hold only by a point carrying no
    state variable (counted apart)."""
    holds = c["runner"][runner]
    o = c["outcome"]
    if o == "certified":
        return holds and not c["no_receipt"]["no_receipt"]
    if o not in ("F1@id", "F1@e"):
        return False
    if holds:
        return False
    cond = {"S0": True, "S1": c["r1"], "S1'": c["r1p"], "S2": c["r2"], "S3": c["r3"],
            "S2W": c["r2"] if c.get("world_at_pair") == c["world"] else False}[reading]
    if cond == "vacuous":
        return "vacuous"
    return cond is True


# ------------------------------------------------------------------------------------------------ the run

def at_key(form: str, variant: str, tag: str, bound: str) -> tuple:
    return (form, variant, tag, bound)


def build_record(path: str, say=None) -> dict:
    """Everything of sections 3 to 6 in one record: sources, inputs, variants, job sets, then compiles and checks."""
    say = say or (lambda *_: None)
    checker = CL.checker_provenance(REPO)
    fl = Filer(path, checker, C.CAPS, say)
    fl.file_sources_and_inputs()
    run_state = x009_run_state()
    targets = sorted({(a["form"], a["base"], t, False) for a in ALTS.values() for t in a["targets"]} |
                     {("spec", "x010", t, True) for t in C.TAGS} | {("x010", "x010", t, True) for t in C.TAGS})
    V = fl.file_variants(targets)
    common = fl.common()
    t0 = time.time()
    # ---- job sets (all before the first check)
    js = {}
    for alt, a in ALTS.items():
        for tag in a["targets"]:
            for bound in a["bounds"]:
                tgt = C.Org(tag, a["base"], bound, a["form"]).build("", "true")[0]
                js[(alt, tag, bound)] = fl.job_set("compile_down", {
                    "alternative": alt, "world": tag, "bound": bound, "base": C.base_of(tag, a["base"])[0],
                    "jobs": [{"job": f"q_{tag}", "contract_pairs": C.question(tag, a["order"], False)["contract_pairs"],
                              "question": C.question(tag, a["order"], False)}]},   # 15 specification, C9 and P3
                    tgt, [fl.ev["job_family"]["digest"], fl.ev["base_world"]["digest"]])
    for form in ("spec", "x010"):
        for tag in C.TAGS:
            for bound in (("box", "state") if form == "spec" else ("state",)):
                tgt = C.Org(tag, "x010", bound, form, True).build("", "true")[0]
                js[("at", form, tag, bound)] = fl.job_set("at_state", {
                    "form": "at_state", "target_form": form, "world": tag, "bound": bound,
                    "jobs": [{"job": "q_at_state", "contract_pairs": ["id"], "question": C.question(tag, "ie", True)}]},
                    tgt, [fl.ev["job_family"]["digest"]])
    for tag in C.TAGS:
        tgt = C.control_spec(tag, "Gm")["target_org"]
        js[("control", tag)] = fl.job_set("compile_down", {"alternative": "control", "world": tag,
                                                           "jobs": [{"job": f"q_{C.WORLDS[tag]['id']}_1",
                                                                     "question": C.control_spec(tag, "Gm")["question"]}]},
                                          tgt, [fl.ev["job_family"]["digest"], fl.ev["base_world"]["digest"],
                                                fl.ev["run_v4.py"]["digest"]])
    # ---- main and alternative cells
    cells = []
    for alt, a in ALTS.items():
        for tag in a["targets"]:
            for bound in a["bounds"]:
                for kind in ACCOUNTS[a["form"]]:
                    for v in V[(a["form"], a["base"], tag, False, kind)]:
                        spec = C.cell_spec(tag, a["form"], a["base"], a["order"], bound, kind, v["lam"], v["name"])
                        args = {"alternative": alt, "world": tag, "bound": bound, "variant": v["name"], "kind": kind,
                                "form": a["form"], "base": a["base"], "order": a["order"]}
                        say(f"{alt} {tag} {bound} {v['name']}")
                        ch = fl.compile_and_check(spec, js[(alt, tag, bound)], v["inputs"] + common, args)
                        cells.append(read_cell(ch, spec, args, v, run_state))
    # ---- at-state cells: the main form's in full; X010's form's where its main cell needs them (section 5.3)
    at = {}
    for tag in C.TAGS:
        for bound in ("box", "state"):
            for kind in ACCOUNTS["spec"]:
                for v in V[("spec", "x010", tag, True, kind)]:
                    at[at_key("spec", v["name"], tag, bound)] = _at_cell(fl, js, "spec", tag, bound, kind, v, common, say)
    shared = {k[1] for k in at}
    for c in cells:
        if c["alternative"] == "A3" and c["outcome"] in ("F1@id", "F1@e") and c["variant"] not in shared:
            for t in {c["world"], world_at_pair(c["alternative"], c["world"], c["pair"]) or c["world"]}:
                key = at_key("x010", c["variant"], t, c["bound"])
                if key not in at:
                    v = next(x for x in V[("x010", "x010", t, True, c["kind"])] if x["name"] == c["variant"])
                    at[key] = _at_cell(fl, js, "x010", t, c["bound"], c["kind"], v, common, say)
    for c in cells:
        derive_readings(c, at)
    # ---- the control (decision 16)
    control = []
    for tag in C.TAGS:
        for acc in INPUTS["control_accounts"]:
            spec = C.control_spec(tag, acc)
            say(f"control {tag} {acc}")
            ch = fl.compile_and_check(spec, js[("control", tag)], [fl.ev["run_v4.py"]["digest"], *common],
                                      {"alternative": "control", "world": tag, "account": acc}, CONTROL_COMPILER)
            control.append(read_control(ch, tag, acc))
    # ---- fix round 1: the like-for-like control (ruling 3) and Gm4-B with the bound over v4's ports (ruling 4)
    extra = INPUTS["run"]["value"]["fix_round_1_cells"]
    control_step, gm4_bv = [], []
    for tag in C.TAGS:
        spec = C.control_step_spec(tag, extra["control_step"]["Gm_M"])
        say(f"control_step {tag}")
        ch = fl.compile_and_check(spec, js[("control", tag)], [fl.ev["run_v4.py"]["digest"], *common],
                                  {"alternative": "control_step", "world": tag, "account": "Gm"}, CONTROL_COMPILER)
        control_step.append(dict(read_control(ch, tag, "Gm"), alternative="control_step"))
    for tag in C.TAGS:
        v = next(x for x in V[("x010", "x010", tag, False, "Gm4")] if x["name"] == extra["gm4_bv"]["lam_as"])
        spec = C.cell_spec(tag, "x010", "x010", "ie", "state", "Gm4", v["lam"], "Gm4-Bv",
                           extra_m=extra["gm4_bv"]["conjuncts"])
        say(f"gm4_bv {tag}")
        args = {"alternative": "A3", "world": tag, "bound": "state", "variant": "Gm4-Bv", "kind": "Gm4",
                "form": "x010", "base": "x010", "order": "ie"}
        ch = fl.compile_and_check(spec, js[("A3", tag, "state")], v["inputs"] + common, args)
        gm4_bv.append(read_extra(ch, args))
    secs = round(time.time() - t0, 1)
    return {"rec": fl.rec, "cells": cells, "at": at, "control": control, "control_step": control_step,
            "gm4_bv": gm4_bv, "variants": V, "checker": checker, "run_state": run_state, "secs": secs, "js": js}


def read_extra(ch: dict, args: dict) -> dict:
    """A cell of fix round 1's Gm4-Bv: outcome, clause, pair, direction, subset and witness; no readings."""
    p = ch["payload"]
    eff = CL.effective(p["result"], p["rerun"])
    ce = eff.get("counterexample") or {}
    o = outcome_of(eff)
    sub = p["m7_subset"]["rerun"] if (p["rerun"] is not None and p["result"]["status"] == "timeout") else p["m7_subset"]["result"]
    return {**{k: args[k] for k in ("alternative", "world", "bound", "variant", "kind")}, "status": eff.get("status"),
            "outcome": o, "nc": nc_of(eff), "conjuncts": eff.get("conjunct_status"), "ce_kind": ce.get("kind"),
            "pair": ce.get("pair") if o.startswith("F1") else None, "direction": ce.get("direction"),
            "subset": sub if o.startswith("F1") else None, "y": ce.get("y"), "z": ce.get("z"),
            "first_status": p["result"]["status"], "read_through_rerun": p["result"]["status"] == "timeout" and o != "timeout",
            "secs": [p["result"].get("secs"), (p["rerun"] or {}).get("secs")],
            "timeout_stage": (ce.get("raw") or {}).get("stage") if o == "timeout" else None, "check": ch["digest"],
            "provenance": "provenance"}


def _at_cell(fl: Filer, js: dict, form: str, tag: str, bound: str, kind: str, v: dict, common: list, say) -> dict:
    spec = C.cell_spec(tag, form, "x010", "ie", bound, kind, v["lam"], v["name"], at_state=True)
    say(f"at-state {form} {tag} {bound} {v['name']}")
    args = {"at_state": True, "form": form, "world": tag, "bound": bound, "variant": v["name"], "kind": kind}
    ch = fl.compile_and_check(spec, js[("at", form, tag, bound)], v["inputs"] + common, args)
    p = ch["payload"]
    eff = CL.effective(p["result"], p["rerun"])
    return {"form": form, "world": tag, "bound": bound, "variant": v["name"], "kind": kind, "outcome": at_outcome(eff),
            "first_status": p["result"]["status"], "read_through_rerun": p["result"]["status"] == "timeout" and
            eff.get("status") != "timeout", "secs": [p["result"].get("secs"), (p["rerun"] or {}).get("secs")],
            "check": ch["digest"], "counterexample": eff.get("counterexample"), "provenance": "provenance"}


def read_cell(ch: dict, spec: dict, args: dict, v: dict, run_state: dict) -> dict:
    p = ch["payload"]
    eff = CL.effective(p["result"], p["rerun"])
    sub = p["m7_subset"]["rerun"] if (p["rerun"] is not None and p["result"]["status"] == "timeout") else p["m7_subset"]["result"]
    ce = eff.get("counterexample") or {}
    o = outcome_of(eff)
    c = {**{k: args[k] for k in ("alternative", "world", "bound", "variant", "kind", "form", "base", "order")},
         "labels": list(v["labels"]), "status": eff.get("status"), "outcome": o, "nc": nc_of(eff),
         "conjuncts": eff.get("conjunct_status"), "conjuncts_computed": eff.get("conjunct_status") is not None,
         "ce_kind": ce.get("kind"), "pair": ce.get("pair") if o.startswith("F1") else None, "subset": sub if o.startswith("F1") else None,
         "y": ce.get("y"), "z": ce.get("z"),
         "exposure": ({k: (ce.get("raw") or {}).get(k) for k in ("model_comp", "target_port", "offending_source_ports")}
                      if o == "exposure" else None),
         "timeout_stage": (ce.get("raw") or {}).get("stage") if o == "timeout" else None,
         "first_status": p["result"]["status"], "read_through_rerun": p["result"]["status"] == "timeout" and o != "timeout",
         "secs": [p["result"].get("secs"), (p["rerun"] or {}).get("secs")], "check": ch["digest"],
         "runner": C.runner_verdicts(args["world"]), "no_receipt": no_receipt(spec, args["kind"], run_state),
         "pair_dependent": None, "lam_update": {u: spec["candidate"]["transport"]["lam"].get(u)
                                               for u in INPUTS["update_components"][args["kind"]]},
         "provenance": "provenance"}
    c["runner"] = {r: c["runner"][r][C.ACCOUNT_KINDS[args["kind"]]] for r in ("pA", "grain")}
    if o.startswith("F1"):
        c["pair_dependent"] = pair_dependence(spec, sub, ce.get("pair"))
        pre = ("Gm" if args["kind"] == "Gm4" else args["kind"]) + "_"
        y = {k[len(pre):]: val for k, val in (ce.get("y") or {}).items()}
        z = dict(ce.get("z") or {})
        c["sides_disagree"] = sorted(k for k in set(y) & set(z) if F(y[k]) != F(z[k]))
        cands = C.candidates(args["world"], args["base"])
        c["candidates"] = cands
        c["r1"] = point_reading({**y, **z}, cands)
        c["r1p"] = point_reading(y, cands)
    return c


def derive_readings(c: dict, at: dict) -> None:
    c.setdefault("r1", None)
    c.setdefault("r1p", None)
    c["r2"] = c["r3"] = None
    c["world_at_pair"] = None
    if c["outcome"] in ("F1@id", "F1@e"):
        form_at = "spec" if any(k[0] == "spec" and k[1] == c["variant"] for k in at) else "x010"
        wp = world_at_pair(c["alternative"], c["world"], c["pair"])
        c["world_at_pair"] = wp if wp is not None else "X010's base (not one of the ten worlds)"
        c["r2"] = atstate_value((at.get(at_key(form_at, c["variant"], wp, c["bound"])) or {}).get("outcome")) if wp else None
        c["r3"] = atstate_value((at.get(at_key(form_at, c["variant"], c["world"], c["bound"])) or {}).get("outcome"))
    c["turned_on"] = turned_on(c)
    c["settled"] = {f"{s}/{r}": settled(c, s, r) for s in ("S0", "S1", "S1'", "S2", "S2W", "S3") for r in ("pA", "grain")}


def read_control(ch: dict, tag: str, acc: str) -> dict:
    p = ch["payload"]
    eff = CL.effective(p["result"], p["rerun"])
    ce = eff.get("counterexample") or {}
    o = outcome_of(eff)
    sub = p["m7_subset"]["rerun"] if (p["rerun"] is not None and p["result"]["status"] == "timeout") else p["m7_subset"]["result"]
    return {"world": tag, "account": acc, "status": eff.get("status"), "outcome": o, "nc": nc_of(eff),
            "pair": ce.get("pair") if o.startswith("F1") else None, "direction": ce.get("direction"),
            "subset": sub if o.startswith("F1") else None, "y": ce.get("y"), "z": ce.get("z"),
            "first_status": p["result"]["status"], "read_through_rerun": p["result"]["status"] == "timeout" and o != "timeout",
            "secs": [p["result"].get("secs"), (p["rerun"] or {}).get("secs")],
            "timeout_stage": (ce.get("raw") or {}).get("stage") if o == "timeout" else None,
            "runner": {r: C.runner_verdicts(tag)[r][acc] for r in ("pA", "grain")},
            "conjuncts": eff.get("conjunct_status"), "ce_kind": ce.get("kind"), "check": ch["digest"],
            "provenance": "provenance"}


# ------------------------------------------------------------------------------------------------ the long second cap

def run_longcap(path: str, say=None) -> dict:
    """Ruling 4: A0's Gm-A cells once more at a longer cap (inputs_m7.json, resource_caps.long_second_cap), once,
    without a re-run, in a record of their own."""
    say = say or (lambda *_: None)
    checker = CL.checker_provenance(REPO)
    caps = INPUTS["resource_caps"]["value"]["long_second_cap"]
    caps = {k: caps[k] for k in ("per_call_timeout_ms", "per_loop_timeout_ms")}
    fl = Filer(path, checker, caps, say)
    fl.file_sources_and_inputs()
    a = ALTS["A0"]
    V = fl.file_variants([("spec", "x010", t, False) for t in a["targets"]])
    common = fl.common()
    out = []
    for tag in a["targets"]:
        for bound in a["bounds"]:
            tgt = C.Org(tag, "x010", bound, "spec").build("", "true")[0]
            js = fl.job_set("compile_down", {"alternative": "A0, long second cap", "world": tag, "bound": bound,
                                             "jobs": [{"job": f"q_{tag}", "question": C.question(tag, "ie", False)}]}, tgt,
                            [fl.ev["job_family"]["digest"], fl.ev["base_world"]["digest"]])
            v = next(x for x in V[("spec", "x010", tag, False, "Gm")] if x["name"] == "Gm-A")
            spec = C.cell_spec(tag, "spec", "x010", "ie", bound, "Gm", v["lam"], v["name"])
            say(f"long cap {tag} {bound}")
            ch = fl.compile_and_check(spec, js, v["inputs"] + common,
                                      {"alternative": "A0", "world": tag, "bound": bound, "variant": "Gm-A",
                                       "kind": "Gm", "form": "spec", "base": "x010", "order": "ie", "long_cap": True},
                                      caps=caps, rerun=False)
            r = ch["payload"]["result"]
            ce = r.get("counterexample") or {}
            out.append({"world": tag, "bound": bound, "variant": "Gm-A", "caps": caps, "status": r.get("status"),
                        "outcome": outcome_of(r), "secs": r.get("secs"), "timeout_stage": (ce.get("raw") or {}).get("stage"),
                        "partial_subset_checked": (ce.get("raw") or {}).get("partial_subset_checked"),
                        "check": ch["digest"]})
    head = {"seq": fl.rec.events[-1]["seq"], "digest": fl.rec.events[-1]["digest"]}
    return {"cells": out, "checker": checker, "head": head}


# ------------------------------------------------------------------------------------------------ counts

COUNT_KEYS = ("cells", "certified", "refuted", "timeout", "exposure", "F1 false", "decided at id", "decided at e",
              "NC defect (F1 true)", "pair independent", "r1 true", "r1 vacuous", "r1' true", "r1' vacuous",
              "r2 true", "r3 true", "read through re-run",
              "turned on: claim_at_world_state", "turned on: claim_off_world_state",
              "turned on: contrast_does_not_move_query", "turned on: exposure", "turned on: no_receipt",
              "turned on: claim_certified", "turned on: other_conjunct", "turned on: timeout") + tuple(
    f"settled {s}/{r}" for s in ("S0", "S1", "S1'", "S2", "S2W", "S3") for r in ("pA", "grain")) + tuple(
    f"settled {s}/{r} by vacuity only" for s in ("S1", "S1'") for r in ("pA", "grain"))


def indicators(c: dict) -> dict:
    o = c["outcome"]
    f1 = o in ("F1@id", "F1@e")
    d = {"cells": 1, "certified": o == "certified", "refuted": c["status"] == "refuted", "timeout": o == "timeout",
         "exposure": o == "exposure", "F1 false": f1, "decided at id": o == "F1@id", "decided at e": o == "F1@e",
         "NC defect (F1 true)": o == "NC", "pair independent": c.get("pair_dependent") is False,
         "r1 true": c.get("r1") is True, "r1 vacuous": c.get("r1") == "vacuous",
         "r1' true": c.get("r1p") is True, "r1' vacuous": c.get("r1p") == "vacuous",
         "r2 true": c.get("r2") is True, "r3 true": c.get("r3") is True,
         "read through re-run": bool(c.get("read_through_rerun"))}
    for t in ("claim_at_world_state", "claim_off_world_state", "contrast_does_not_move_query", "exposure", "no_receipt",
              "claim_certified", "other_conjunct", "timeout"):
        d[f"turned on: {t}"] = c["turned_on"] == t
    for k, v in c["settled"].items():
        d[f"settled {k}"] = v is True
    for s in ("S1", "S1'"):
        for r in ("pA", "grain"):
            d[f"settled {s}/{r} by vacuity only"] = c["settled"][f"{s}/{r}"] == "vacuous"
    return {k: int(bool(v)) for k, v in d.items()}


APART = "Gm4-B"   # fix round 1, ruling 4: off the simplex; every count that includes its cells is also given without them
NOT_ASSERTED = ("timeout", "turned on: timeout", "read through re-run")   # ruling 1: the machine's, asserted by nothing


def cell_key(c: dict) -> str:
    return f"{c['alternative']}|{c['world']}|{c['bound']}|{c['variant']}"


def count_groups(cells: list[dict]) -> dict:
    """Per alternative, label and bound: every count of COUNT_KEYS; for the groups holding Gm4-B's cells, also the
    same group without them (key suffix `|without Gm4-B`)."""
    out: dict = {}
    for c in cells:
        for lab in c["labels"]:
            key = f"{c['alternative']}|{lab}|{c['bound']}"
            keys = [key] + ([] if c["variant"] == APART else [key + "|without " + APART])
            for k2 in keys:
                g = out.setdefault(k2, {k: 0 for k in COUNT_KEYS})
                for k, v in indicators(c).items():
                    g[k] += v
    apart_groups = {f"{c['alternative']}|{lab}|{c['bound']}" for c in cells if c["variant"] == APART for lab in c["labels"]}
    return {k: v for k, v in sorted(out.items()) if "|without " not in k or k.split("|without ")[0] in apart_groups}


def settled_cells(cells: list[dict]) -> list[dict]:
    return [c for c in cells if c["outcome"] != "timeout"]


def assertable(counts: dict) -> dict:
    return {g: {k: v for k, v in cs.items() if k not in NOT_ASSERTED} for g, cs in counts.items()}


# ------------------------------------------------------------------------------------------------ expected counts

def rule_for(rules: list[dict], **cell) -> list[dict]:
    hits = []
    for r in rules:
        if all(r.get(k, "*") == "*" or cell.get(k) == r[k] or (isinstance(r[k], list) and cell.get(k) in r[k])
               for k in ("alternative", "form", "variant", "bound", "world", "account")):
            hits.append(r)
    return hits


SPEC_AT_VARIANTS = ("Gm-A", "Gl-B", "Gl-A", "Gh-N", "Gh-R")


def at_form(variant: str) -> str:
    """5.3: A3's variants that A0 has too read A0's at-state cells (form spec); A3's own read X010's form's."""
    return "spec" if variant in SPEC_AT_VARIANTS else "x010"


def expected_count_table(timed_out: frozenset = frozenset(), at_timed_out: frozenset = frozenset()) -> dict:
    """From the filed per-cell expectations alone (no checker call), over the cells that settle (ruling 1): each
    count's least and greatest value, a cell counted with the outcome it must have if it settles (`settles_as`) and
    every value its unpredicted readings can take. `timed_out` names the main cells that did not settle in a run
    (`cell_key`), `at_timed_out` the at-state cells (form, variant, world, bound): a reading resting on one is not
    derived. With both empty, every cell settles: the table filed in expected_m7.json."""
    exp = expected()
    run_state = x009_run_state()
    lo: dict = {}
    hi: dict = {}
    for alt, a in ALTS.items():
        for tag in a["targets"]:
            for bound in a["bounds"]:
                for kind in ACCOUNTS[a["form"]]:
                    for v in variants_of(tag, a["form"], a["base"], kind):
                        if f"{alt}|{tag}|{bound}|{v['name']}" in timed_out:
                            continue
                        rr = rule_for(exp["cells"], alternative=alt, variant=v["name"], bound=bound, world=tag)
                        if len(rr) != 1:
                            raise ValueError(f"{alt} {tag} {bound} {v['name']}: {len(rr)} rules")
                        r = rr[0]
                        o = r["settles_as"]
                        spec = C.cell_spec(tag, a["form"], a["base"], a["order"], bound, kind, v["lam"], v["name"])
                        f1 = o.startswith("F1")
                        pair = {"F1@id": "id", "F1@e": f"e_{tag}"}.get(o)
                        base_c = {"alternative": alt, "world": tag, "bound": bound, "variant": v["name"], "kind": kind,
                                  "form": a["form"], "labels": v["labels"], "outcome": o,
                                  "status": {"certified": "certified"}.get(o, "refuted"), "pair": pair,
                                  "read_through_rerun": False, "no_receipt": no_receipt(spec, kind, run_state),
                                  "runner": {q: C.runner_verdicts(tag)[q][C.ACCOUNT_KINDS[kind]] for q in ("pA", "grain")},
                                  "pair_dependent": r.get("pair_dependent") if f1 else None}
                        r1s = ([r["r1"]] if r.get("r1") is not None else [True, False]) if f1 else [None]
                        r1ps = ([r["r1p"]] if r.get("r1p") is not None else [True, False]) if f1 else [None]
                        wp = world_at_pair(alt, tag, pair) if f1 else None
                        r2s = _at_options(exp, v["name"], wp, bound, at_timed_out) if wp else [None]
                        r3s = _at_options(exp, v["name"], tag, bound, at_timed_out) if f1 else [None]
                        options = []
                        for r1, r1p, r2, r3 in product(r1s, r1ps, r2s, r3s):
                            c = dict(base_c, r1=r1, r1p=r1p, r2=r2, r3=r3, world_at_pair=wp)
                            c["turned_on"] = turned_on(c)
                            c["settled"] = {f"{s}/{q}": settled(c, s, q) for s in ("S0", "S1", "S1'", "S2", "S2W", "S3")
                                            for q in ("pA", "grain")}
                            options.append(indicators(c))
                        for lab in v["labels"]:
                            key = f"{alt}|{lab}|{bound}"
                            for k2 in [key] + ([] if v["name"] == APART else [key + "|without " + APART]):
                                gl = lo.setdefault(k2, {k: 0 for k in COUNT_KEYS})
                                gh = hi.setdefault(k2, {k: 0 for k in COUNT_KEYS})
                                for k in COUNT_KEYS:
                                    gl[k] += min(op[k] for op in options)
                                    gh[k] += max(op[k] for op in options)
    has_apart = set()
    for alt, a in ALTS.items():
        for tag in a["targets"]:
            for bound in a["bounds"]:
                for kind in ACCOUNTS[a["form"]]:
                    for v in variants_of(tag, a["form"], a["base"], kind):
                        if v["name"] == APART and f"{alt}|{tag}|{bound}|{v['name']}" not in timed_out:
                            has_apart |= {f"{alt}|{lab}|{bound}" for lab in v["labels"]}
    keys = [k for k in sorted(lo) if "|without " not in k or k.split("|without ")[0] in has_apart]
    return {key: {k: [lo[key][k], hi[key][k]] for k in COUNT_KEYS} for key in keys}


def _at_options(exp: dict, variant: str, tag: str, bound: str, at_timed_out: frozenset) -> list:
    form = at_form(variant)
    if (form, variant, tag, bound) in at_timed_out:
        return ["not decided"]
    rr = rule_for(exp["atstate"], variant=variant, bound=bound, world=tag, form=form)
    if len(rr) != 1:
        raise ValueError(f"at-state {form} {variant} {tag} {bound}: {len(rr)} rules")
    return [atstate_value(rr[0]["settles_as"])]


# ------------------------------------------------------------------------------------------------ the report

RUNS_ON_HAND = os.path.join(HERE, "runs_on_hand_m7.json")
PINNED = os.path.join(HERE, "pinned_from_run_of_record.json")
DIGESTS = os.path.join(HERE, "compiled_digests_m7.json")
FIXED_ZERO = ("r2 true", "settled S2/pA", "settled S2/grain", "settled S2W/pA", "settled S2W/grain",
              "turned on: claim_at_world_state")


def provenance_block(checker: dict) -> dict:
    """Ruling 6: what every stored file and every cell (by the key "provenance") refers to."""
    return {"mode": "strengthened_v1", "checker": checker, "caps": dict(C.CAPS),
            "rerun": "a timed-out call is re-run once and the cell read through the re-run",
            "long_second_cap": dict(C.LONG_CAPS, on="A0's Gm-A cells, once, no re-run")}


def run_entries(data: dict) -> dict:
    """Per cell of a stored m7_cells.json: outcome, timeout stage and seconds (ruling 2)."""
    out = {}
    for c in data["cells"]:
        out[cell_key(c)] = c
    for c in data["at_state"]:
        out["at|" + "|".join(c["key"])] = c
    for c in data["control"]:
        out[f"control|{c['world']}|{c['account']}"] = c
    for c in data.get("control_step", []):
        out[f"control_step|{c['world']}"] = c
    for c in data.get("gm4_bv", []):
        out[f"gm4_bv|{c['world']}"] = c
    return {k: {"outcome": c["outcome"], "stage": c.get("timeout_stage"), "secs": c["secs"]} for k, c in out.items()}


def runs_on_hand(current: dict | None = None) -> tuple[list[str], dict]:
    """The runs on hand (runs_on_hand_m7.json) and, if given, this run's entries, as (run names, per cell per run)."""
    d = json.load(open(RUNS_ON_HAND)) if os.path.exists(RUNS_ON_HAND) else {"runs": {}, "cells": {}}
    names = list(d["runs"])
    cells = {k: dict(v) for k, v in d["cells"].items()}
    if current is not None:
        names.append("this run")
        for k, v in current.items():
            cells.setdefault(k, {})["this run"] = v
    return names, cells


def moved(names: list[str], cells: dict) -> dict:
    """Cells whose outcome is not the same in every run on hand that ran them."""
    return {k: v for k, v in cells.items() if len({e["outcome"] for e in v.values()}) > 1}


def moved_against_pins(cells: list[dict]) -> list[tuple]:
    if not os.path.exists(PINNED):
        return []
    pins = json.load(open(PINNED))["cells"]
    return [(cell_key(c), pins[cell_key(c)]["outcome"], c["outcome"]) for c in cells
            if cell_key(c) in pins and pins[cell_key(c)]["outcome"] != c["outcome"]]


def count_mark(group: str, key: str) -> str:
    alt = group.split("|")[0]
    if key in NOT_ASSERTED:
        return " [this machine's at these caps; asserted by nothing]"
    if alt in ("A0", "A3") and key in FIXED_ZERO:
        return " [0 fixed before the run by how A0 and A3 are written: id first, X010's base is no world's state]"
    if key == "exposure" and "|rule a|" in group + "|":
        return " [fixed before the run: reading a leaves a read port unexposed]"
    if key == "r1' vacuous":
        return " [fixed before the run for Gl by the state variables]"
    if key == "NC defect (F1 true)":
        return " [NC-2b where F1 holds and the edit is r alone: fixed before the run]"
    return ""


def _conj(c: dict) -> str:
    cs = c.get("conjuncts") or {}
    return ",".join(f"{k}={v}" for k, v in cs.items()) or "none"


def _outcomes(cs: list[dict], by=lambda c: c["world"]) -> str:
    return ", ".join(f"{by(c)} {c['outcome']}" + (f" [{c['nc']}]" if c["outcome"] == "NC" else "") +
                     f" ({c['secs'][0]} s" + (f", re-run {c['secs'][1]} s" if c['secs'][1] is not None else "") + ")"
                     for c in cs)


def report(b: dict) -> dict:
    cells, at, control = b["cells"], b["at"], b["control"]
    cstep, bv = b.get("control_step", []), b.get("gm4_bv", [])
    counts = count_groups(cells)
    lines = list(expected()["report_head"]) + [""]
    # ---- block 2: what timed out in this run, what moved between runs, what moved against the pins (ruling 1)
    to = [cell_key(c) for c in cells if c["outcome"] == "timeout"]
    ato = [" ".join(k) for k, c in sorted(at.items()) if c["outcome"] == "timeout"]
    cto = [f"{c['world']} {c['account']}" for c in control if c["outcome"] == "timeout"]
    sto = [c["world"] for c in cstep if c["outcome"] == "timeout"]
    bto = [c["world"] for c in bv if c["outcome"] == "timeout"]
    lines += [f"TIMEOUTS IN THIS RUN: {len(to)} of {len(cells)} main cells; {len(ato)} of {len(at)} at-state cells; "
              f"{len(cto)} of {len(control)} control cells; {len(sto)} of {len(cstep)} like-for-like control cells; "
              f"{len(bto)} of {len(bv)} Gm4-Bv cells.",
              "  main: " + (", ".join(to) or "none"), "  at-state: " + (", ".join(ato) or "none"),
              "  control: " + (", ".join(cto) or "none"), "  like-for-like control: " + (", ".join(sto) or "none"),
              "  Gm4-Bv: " + (", ".join(bto) or "none")]
    names, oh = runs_on_hand(run_entries(stored_form(b)))
    mv = moved(names, oh)
    lines.append(f"CELLS THAT MOVED IN THE RUNS ON HAND ({', '.join(names)}): {len(mv)}")
    for k, v in sorted(mv.items()):
        lines.append(f"  {k}: " + "; ".join(f"{n} {v[n]['outcome']}" for n in names if n in v))
    mp = moved_against_pins(cells)
    lines.append(f"CELLS WHOSE OUTCOME MOVED AGAINST THE PINS OF RUN 2 (not compared by the pin test): {len(mp)}")
    lines += [f"  {k}: pinned {p}, this run {o}" for k, p, o in mp]
    lines.append("")
    # ---- the first result on two-locus worlds (rulings 3, 4)
    lines += ["FIRST RESULT ON TWO-LOCUS WORLDS: showing the many-to-one identity through the step does not settle "
              "at these caps under either encoding.",
              "  Gm-A (this specification's form, Gm_M -> [P1, G0_0, G0_1]): " + "; ".join(
                  f"{alt}: " + ", ".join(f"{o} {n}" for o, n in sorted(
                      {(c['outcome'], sum(1 for d in cells if d['variant'] == 'Gm-A' and d['alternative'] == alt and
                                          d['outcome'] == c['outcome']))
                       for c in cells if c["variant"] == "Gm-A" and c["alternative"] == alt}))
                  for alt in ("A0", "A1", "A2")),
              "  the like-for-like control (X010's encoding as run_v4.py writes it, Gm_M -> [P1, G0_0, G0_1, P0]): " +
              (_outcomes(cstep) or "not run"),
              "  the control's Gm (X010's encoding, Gm_M <- PM by its glossary: checked against PM, a copy of itself, "
              "which is another question): " + _outcomes([c for c in control if c["account"] == "Gm"]),
              "  the long second cap on A0's Gm-A: m7_longcap.json of the run of record (60000 / 120000 ms, once).",
              "GM4-B (A3, rule b), REPORTED APART: off the simplex: says nothing about the account. " + ", ".join(
                  f"{c['world']} {c['outcome']} {c['subset']}" for c in cells if c["variant"] == APART),
              "GM4-BV (Gm4-B with the bound written over v4's own ports; under no label): " + (", ".join(
                  f"{c['world']} {c['outcome']} {c['subset']} {c['direction']}" for c in bv) or "not run"),
              "",
              "Cells read through a re-run (first call timed out, re-run settled): " + (", ".join(
                  cell_key(c) for c in cells if c["read_through_rerun"]) or "none"),
              "Control cells read through a re-run: " + (", ".join(
                  f"{c['world']} {c['account']}" for c in control + cstep if c["read_through_rerun"]) or "none"),
              "At-state cells read through a re-run: " + (", ".join(
                  " ".join(k) for k, c in sorted(at.items()) if c["read_through_rerun"]) or "none"),
              "",
              "Cells: alternative world bound variant labels | status outcome NC | conjuncts | counterexample kind | pair "
              "subset pair-dependent | r1 r1' r2 r3 | runner pA/grain | no_receipt | turned on | settled (S0 S1 S1' S2 S2W "
              "S3, pA/grain) | witness | secs"]
    for c in cells:
        st = " ".join(f"{s_}:{'T' if c['settled'][s_ + '/pA'] is True else ('v' if c['settled'][s_ + '/pA'] == 'vacuous' else '-')}"
                      f"/{'T' if c['settled'][s_ + '/grain'] is True else ('v' if c['settled'][s_ + '/grain'] == 'vacuous' else '-')}"
                      for s_ in ("S0", "S1", "S1'", "S2", "S2W", "S3"))
        wit = "m7_cells.json, this cell's y (model side) and z (target side)" if c["outcome"].startswith("F1") else "none"
        lines.append(
            f"{c['alternative']} {c['world']} {c['bound']} {c['variant']} {'/'.join(c['labels'])} | {c['status']} "
            f"{c['outcome']} {c['nc']} | {_conj(c)} | {c['ce_kind']} | {c['pair']} {c['subset']} {c['pair_dependent']} | "
            f"{c['r1']} {c['r1p']} {c['r2']} {c['r3']} | {c['runner']['pA']}/{c['runner']['grain']} | "
            f"{c['no_receipt']['no_receipt']} | {c['turned_on']} | {st} | {wit} | {c['secs']}")
    lines += ["", "At-state cells: form world bound variant | outcome | secs"]
    for k, c in sorted(at.items()):
        lines.append(f"{k[0]} {k[2]} {k[3]} {k[1]} | {c['outcome']} | {c['secs']}")
    lines += ["", "Control (run_v4.build_spec, unchanged): world account | outcome nc | conjuncts | pair subset direction | secs"]
    for c in control:
        lines.append(f"{c['world']} {c['account']} | {c['outcome']} {c['nc']} | {_conj(c)} | {c['pair']} {c['subset']} "
                     f"{c['direction']} | {c['secs']}")
    lines += ["", "Like-for-like control (fix round 1, ruling 3): world | outcome nc | conjuncts | pair subset direction | secs"]
    for c in cstep:
        lines.append(f"{c['world']} | {c['outcome']} {c['nc']} | {_conj(c)} | {c['pair']} {c['subset']} {c['direction']} | "
                     f"{c['secs']}")
    lines += ["", "Gm4-Bv (fix round 1, ruling 4): world | outcome nc | conjuncts | pair subset direction | secs"]
    for c in bv:
        lines.append(f"{c['world']} | {c['outcome']} {c['nc']} | {_conj(c)} | {c['pair']} {c['subset']} {c['direction']} | "
                     f"{c['secs']}")
    lines += ["", "Counts per alternative | label | bound, over all cells (a count fixed before the run is marked so; "
                  "the test asserts the counts over the settled cells, without the marked machine's counts):"]
    for key, g in counts.items():
        lines.append(f"{key}: " + "; ".join(f"{k} {v}{count_mark(key, k)}" for k, v in g.items()))
    return {"lines": lines, "counts": counts, "secs": b["secs"], "moved_against_pins": mp, "moved": mv}


def stored_form(b: dict) -> dict:
    """The cells as m7_cells.json stores them."""
    return {"cells": b["cells"], "at_state": [dict(v, key=list(k)) for k, v in sorted(b["at"].items())],
            "control": b["control"], "control_step": b.get("control_step", []), "gm4_bv": b.get("gm4_bv", [])}


def write_report(b: dict, rep: dict, out_dir: str) -> None:
    """The report, the cells (with the provenance block every cell names) and the record, compressed (ruling 6)."""
    import lzma
    os.makedirs(out_dir, exist_ok=True)
    rec = b["rec"]
    with open(os.path.join(out_dir, "m7_report.txt"), "w") as f:
        f.write("\n".join(rep["lines"]) + "\n")
    data = {"provenance": provenance_block(b["checker"]), **stored_form(b), "counts": rep["counts"],
            "checker": b["checker"], "run_state": b["run_state"], "secs_of_checks": b["secs"],
            "variants": {"|".join(map(str, k)): [{x: v[x] for x in ("name", "labels", "lam")} for v in vs]
                         for k, vs in b["variants"].items()},
            "head": {"seq": rec.events[-1]["seq"], "digest": rec.events[-1]["digest"], "events": len(rec.events),
                     "record": "m7_record.jsonl.xz"}}
    with open(os.path.join(out_dir, "m7_cells.json"), "w") as f:
        json.dump(data, f, indent=1, default=str)
        f.write("\n")
    with open(rec.path, "rb") as src, lzma.open(os.path.join(out_dir, "m7_record.jsonl.xz"), "wb", preset=9) as dst:
        dst.write(src.read())


def load_record_xz(path: str, work_dir: str, head: dict) -> Record:
    """A kept record, loaded as M3's Record.load reads a log: with `head` (seq and digest, as the stored cells file
    gives it) as the head file, so that the stored head is checked against the record."""
    import lzma
    out = os.path.join(work_dir, os.path.basename(path)[:-3])
    with lzma.open(path, "rb") as src, open(out, "wb") as dst:
        dst.write(src.read())
    with open(out + ".head", "w") as f:
        json.dump({"seq": head["seq"], "digest": head["digest"]}, f)
    return Record.load(out)


def cells_from_record(rec: Record) -> dict:
    """Ruling 6: the cells derived again from a kept record, with no checker call: each check event's result and kept
    subset, its compile's spec and arguments, and the labels of the variant inputs the compile reads."""
    src = {e["payload"]["file"]: e for e in rec.of_kind("source")}
    l3 = next(e for f, e in src.items() if f.endswith("x009.l3"))
    run_state = x009_run_state(l3["payload"]["text"])
    cells, at, control, cstep, bv = [], {}, [], [], []
    for ch in rec.of_kind("check"):
        comp = rec.get(ch["reads"][0])
        spec, args = comp["payload"]["spec"], comp["payload"]["args"]
        if args.get("long_cap"):
            continue
        labels = [rec.get(r)["payload"]["value"]["label"] for r in comp["reads"]
                  if rec.get(r)["kind"] == "input" and rec.get(r)["payload"]["role"] == "variant"]
        if args.get("at_state"):
            p = ch["payload"]
            eff = CL.effective(p["result"], p["rerun"])
            at[at_key(args["form"], args["variant"], args["world"], args["bound"])] = {
                "form": args["form"], "world": args["world"], "bound": args["bound"], "variant": args["variant"],
                "kind": args["kind"], "outcome": at_outcome(eff), "first_status": p["result"]["status"],
                "read_through_rerun": p["result"]["status"] == "timeout" and eff.get("status") != "timeout",
                "secs": [p["result"].get("secs"), (p["rerun"] or {}).get("secs")], "check": ch["digest"],
                "counterexample": eff.get("counterexample"), "provenance": "provenance"}
        elif args.get("alternative") == "control":
            control.append(read_control(ch, args["world"], args["account"]))
        elif args.get("alternative") == "control_step":
            cstep.append(dict(read_control(ch, args["world"], args["account"]), alternative="control_step"))
        elif args.get("variant") == "Gm4-Bv":
            bv.append(read_extra(ch, args))
        else:
            cells.append(read_cell(ch, spec, args, {"labels": labels}, run_state))
    for c in cells:
        derive_readings(c, at)
    return {"cells": cells, "at_state": [dict(v, key=list(k)) for k, v in sorted(at.items())], "control": control,
            "control_step": cstep, "gm4_bv": bv}


def provenance_from_record(rec: Record) -> dict:
    """What a kept record says of the mode, the checker and the caps of every check in it."""
    modes = {rec.get(ch["reads"][0])["payload"]["spec"]["question"]["cfs_semantics_mode"] for ch in rec.of_kind("check")}
    checkers = {json.dumps(ch["payload"]["checker"], sort_keys=True) for ch in rec.of_kind("check")}
    caps = {json.dumps(ch["payload"]["call"]["caps"]["values"], sort_keys=True) for ch in rec.of_kind("check")}
    return {"modes": sorted(modes), "checkers": [json.loads(x) for x in sorted(checkers)],
            "caps": [json.loads(x) for x in sorted(caps)]}


def compiled_specs():
    """Every spec M7 compiles, with the caps it is called with, by a key (ruling 5's digests)."""
    for alt, a in ALTS.items():
        for tag in a["targets"]:
            for bound in a["bounds"]:
                for kind in ACCOUNTS[a["form"]]:
                    for v in variants_of(tag, a["form"], a["base"], kind):
                        yield (f"{alt}|{tag}|{bound}|{v['name']}",
                               C.cell_spec(tag, a["form"], a["base"], a["order"], bound, kind, v["lam"], v["name"]), C.CAPS)
    for form in ("spec", "x010"):
        for tag in C.TAGS:
            for bound in ("box", "state"):
                for kind in ACCOUNTS[form]:
                    for v in variants_of(tag, form, "x010", kind, True):
                        yield (f"at|{form}|{v['name']}|{tag}|{bound}",
                               C.cell_spec(tag, form, "x010", "ie", bound, kind, v["lam"], v["name"], at_state=True), C.CAPS)
    extra = INPUTS["run"]["value"]["fix_round_1_cells"]
    for tag in C.TAGS:
        for acc in INPUTS["control_accounts"]:
            yield f"control|{tag}|{acc}", C.control_spec(tag, acc), C.CAPS
        yield f"control_step|{tag}", C.control_step_spec(tag, extra["control_step"]["Gm_M"]), C.CAPS
        v = next(x for x in variants_of(tag, "x010", "x010", "Gm4") if x["name"] == extra["gm4_bv"]["lam_as"])
        yield (f"gm4_bv|{tag}", C.cell_spec(tag, "x010", "x010", "ie", "state", "Gm4", v["lam"], "Gm4-Bv",
                                            extra_m=extra["gm4_bv"]["conjuncts"]), C.CAPS)
    for tag in ALTS["A0"]["targets"]:
        for bound in ALTS["A0"]["bounds"]:
            v = next(x for x in variants_of(tag, "spec", "x010", "Gm") if x["name"] == "Gm-A")
            yield (f"longcap|{tag}|{bound}", C.cell_spec(tag, "spec", "x010", "ie", bound, "Gm", v["lam"], v["name"]),
                   C.LONG_CAPS)


def spec_digests() -> dict:
    return {k: content_digest("m7_compiled_cell", {"spec": spec, "caps": caps}) for k, spec, caps in compiled_specs()}


def load_cells_file(path: str) -> dict:
    import lzma
    if path.endswith(".xz"):
        with lzma.open(path, "rt") as f:
            return json.load(f)
    return json.load(open(path))


def write_runs_on_hand(runs: list[dict], out_path: str = RUNS_ON_HAND) -> None:
    """Ruling 2: per cell, the outcome, timeout stage and seconds in each run on hand. `runs` gives, per run, its
    name, the stored cells file it is read from, its writer, and when it ran."""
    out = {"_what": "Fix round 1, ruling 2: per cell (main: alternative|world|bound|variant; at|form|variant|world|bound; "
                    "control|world|account; control_step|world; gm4_bv|world), its outcome, timeout stage and seconds "
                    "(first call, re-run) in each run on hand, read from the stored cells file named under `runs`.",
           "_writer": "the M7 build agent (LLM-assisted), 2026-12-17, fix round 1 (m7_driver.py runs-on-hand)",
           "runs": {}, "cells": {}}
    for r in runs:
        out["runs"][r["name"]] = {k: r[k] for k in ("file", "writer", "when", "sha256")}
        for k, v in run_entries(load_cells_file(r["path"])).items():
            out["cells"].setdefault(k, {})[r["name"]] = v
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


def pin_from_report(cells_path: str, out_path: str, run_name: str) -> None:
    """After the run of record: what the solver chose (subset, pair, readings) per cell, marked as taken from it."""
    data = json.load(open(cells_path))
    out = {"_what": "Taken from the run of record (" + run_name + "), not foreseen: per cell the outcome, and the subset, "
                    "pair and world-state readings the solver's witness gave. test_m7.py compares them where a cell's "
                    "outcome is the pinned one (11_m7_checker_share_specification.md, 5.3 and 6.4; ruling 6).",
           "_from": {"run": run_name, "head": data["head"]},
           "cells": {f"{c['alternative']}|{c['world']}|{c['bound']}|{c['variant']}":
                     {k: c[k] for k in ("outcome", "subset", "pair", "r1", "r1p", "r2", "r3")} for c in data["cells"]}}
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    import tempfile
    what = sys.argv[1] if len(sys.argv) > 1 else "expected-counts"
    if what == "expected-counts":
        print(json.dumps(expected_count_table(), indent=1))
    elif what == "longcap":
        out = sys.argv[2]
        d = tempfile.mkdtemp()
        res = run_longcap(os.path.join(d, "m7_longcap.jsonl"), say=lambda m: print(m, flush=True))
        with open(out, "w") as f:
            json.dump(res, f, indent=1, default=str)
            f.write("\n")
    elif what == "pin":
        pin_from_report(sys.argv[2], sys.argv[3], sys.argv[4])
    elif what == "runs-on-hand":   # ruling 2: a JSON list of runs (name, path, file, writer, when) as argv[2]
        runs = json.load(open(sys.argv[2]))
        for r in runs:
            r["sha256"] = file_sha256(r["path"])
        write_runs_on_hand(runs)
    elif what == "digests":   # ruling 5: taken from the code after it was written
        out = {"_what": "Fix round 1, ruling 5: a content digest of every spec M7 compiles, with the caps it is called "
                        "with, taken from the code (compile_m7.py, m7_driver.py) after it was written, not foreseen; "
                        "test_m7.py recomputes each and compares.",
               "_writer": "the M7 build agent (LLM-assisted), 2026-12-17, fix round 1", "digests": spec_digests()}
        with open(DIGESTS, "w") as f:
            json.dump(out, f, indent=1)
            f.write("\n")
    elif what == "provenance":   # ruling 6: what a kept record says, as a sidecar of files written before round 1
        d = tempfile.mkdtemp()
        rec = load_record_xz(sys.argv[2], d, json.load(open(sys.argv[4]))["head"])
        out = {"_what": "Fix round 1, ruling 6: the mode, checker and caps of every check, read from the kept record "
                        + os.path.basename(sys.argv[2]) + "; the files beside it were written before round 1 and name "
                        "only the checker.", "provenance": provenance_from_record(rec)}
        with open(sys.argv[3], "w") as f:
            json.dump(out, f, indent=1)
            f.write("\n")
