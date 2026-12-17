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

def x009_run_state() -> dict:
    """Decision 14: whether X009's account (by name) reads the run's state, from M4's parse of x009.l3."""
    import lang_m4 as L3
    blocks = {b.id: b for b in L3.parse(open(X009_L3).read())}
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
        first, again = CL._timed(fn), None
    subsets += [None] * (1 + (again is not None) - len(subsets))
    payload = {"form": None, "label": None, "result": first, "rerun": again, "call": call, "checker": checker,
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
                    "jobs": [{"job": f"q_{tag}", "contract_pairs": C.question(tag, a["order"], False)["contract_pairs"]}]},
                    tgt, [fl.ev["job_family"]["digest"], fl.ev["base_world"]["digest"]])
    for form in ("spec", "x010"):
        for tag in C.TAGS:
            for bound in (("box", "state") if form == "spec" else ("state",)):
                tgt = C.Org(tag, "x010", bound, form, True).build("", "true")[0]
                js[("at", form, tag, bound)] = fl.job_set("at_state", {
                    "form": "at_state", "target_form": form, "world": tag, "bound": bound,
                    "jobs": [{"job": "q_at_state", "contract_pairs": ["id"]}]}, tgt, [fl.ev["job_family"]["digest"]])
    for tag in C.TAGS:
        tgt = C.control_spec(tag, "Gm")["target_org"]
        js[("control", tag)] = fl.job_set("compile_down", {"alternative": "control", "world": tag,
                                                           "jobs": [{"job": f"q_{C.WORLDS[tag]['id']}_1"}]},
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
    secs = round(time.time() - t0, 1)
    return {"rec": fl.rec, "cells": cells, "at": at, "control": control, "variants": V, "checker": checker,
            "run_state": run_state, "secs": secs, "js": js}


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
            "check": ch["digest"], "counterexample": eff.get("counterexample")}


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
                                               for u in INPUTS["update_components"][args["kind"]]}}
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
            "runner": {r: C.runner_verdicts(tag)[r][acc] for r in ("pA", "grain")}}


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
                                             "jobs": [{"job": f"q_{tag}"}]}, tgt,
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


def count_groups(cells: list[dict]) -> dict:
    """Per alternative, label and bound: every count of COUNT_KEYS."""
    out: dict = {}
    for c in cells:
        for lab in c["labels"]:
            key = f"{c['alternative']}|{lab}|{c['bound']}"
            g = out.setdefault(key, {k: 0 for k in COUNT_KEYS})
            for k, v in indicators(c).items():
                g[k] += v
    return out


# ------------------------------------------------------------------------------------------------ expected counts

def rule_for(rules: list[dict], **cell) -> list[dict]:
    hits = []
    for r in rules:
        if all(r.get(k, "*") == "*" or cell.get(k) == r[k] or (isinstance(r[k], list) and cell.get(k) in r[k])
               for k in ("alternative", "form", "variant", "bound", "world", "account")):
            hits.append(r)
    return hits


def expected_count_table() -> dict:
    """From the filed per-cell expectations alone (no checker call): each count's least and greatest value over every
    allowed outcome of each cell, its at-state cells and its unpredicted readings. Least == greatest where the
    expectations fix the count."""
    exp = expected()
    run_state = x009_run_state()
    lo: dict = {}
    hi: dict = {}
    for alt, a in ALTS.items():
        for tag in a["targets"]:
            for bound in a["bounds"]:
                for kind in ACCOUNTS[a["form"]]:
                    for v in variants_of(tag, a["form"], a["base"], kind):
                        rr = rule_for(exp["cells"], alternative=alt, variant=v["name"], bound=bound, world=tag)
                        if len(rr) != 1:
                            raise ValueError(f"{alt} {tag} {bound} {v['name']}: {len(rr)} rules")
                        r = rr[0]
                        spec = C.cell_spec(tag, a["form"], a["base"], a["order"], bound, kind, v["lam"], v["name"])
                        options = []
                        for o in r["allowed"]:
                            base_c = {"alternative": alt, "world": tag, "bound": bound, "variant": v["name"], "kind": kind,
                                      "form": a["form"], "labels": v["labels"], "outcome": o,
                                      "status": {"timeout": "timeout", "certified": "certified"}.get(o, "refuted"),
                                      "pair": {"F1@id": "id", "F1@e": f"e_{tag}"}.get(o),
                                      "read_through_rerun": False, "no_receipt": no_receipt(spec, kind, run_state),
                                      "runner": {q: C.runner_verdicts(tag)[q][C.ACCOUNT_KINDS[kind]] for q in ("pA", "grain")},
                                      "pair_dependent": r.get("pair_dependent") if o.startswith("F1") else None}
                            r1s = [r.get("r1", None)] if r.get("r1") is not None else ([True, False] if o.startswith("F1") else [None])
                            r1ps = [r.get("r1p", None)] if r.get("r1p") is not None else ([True, False] if o.startswith("F1") else [None])
                            if not o.startswith("F1"):
                                r1s, r1ps = [None], [None]
                            wp = world_at_pair(alt, tag, {"F1@id": "id", "F1@e": f"e_{tag}"}.get(o, "id")) if o.startswith("F1") else None
                            r2s = _at_options(exp, a["form"], v["name"], wp, bound) if wp else [None]
                            r3s = _at_options(exp, a["form"], v["name"], tag, bound) if o.startswith("F1") else [None]
                            for r1, r1p, r2, r3 in product(r1s, r1ps, r2s, r3s):
                                c = dict(base_c, r1=r1, r1p=r1p, r2=r2, r3=r3, world_at_pair=wp)
                                c["turned_on"] = turned_on(c)
                                c["settled"] = {f"{s}/{q}": settled(c, s, q) for s in ("S0", "S1", "S1'", "S2", "S2W", "S3")
                                                for q in ("pA", "grain")}
                                options.append(indicators(c))
                        for lab in v["labels"]:
                            key = f"{alt}|{lab}|{bound}"
                            gl, gh = lo.setdefault(key, {k: 0 for k in COUNT_KEYS}), hi.setdefault(key, {k: 0 for k in COUNT_KEYS})
                            for k in COUNT_KEYS:
                                gl[k] += min(op[k] for op in options)
                                # which calls time out first and settle on the re-run changes between runs on this
                                # machine (stage_2.md, from M6b): any cell may be read through a re-run
                                gh[k] += 1 if k == "read through re-run" else max(op[k] for op in options)
    return {key: {k: [lo[key][k], hi[key][k]] for k in COUNT_KEYS} for key in sorted(lo)}


def _at_options(exp: dict, form: str, variant: str, tag: str, bound: str) -> list:
    rr = rule_for(exp["atstate"], variant=variant, bound=bound, world=tag, form=form)
    if not rr:
        rr = rule_for(exp["atstate"], variant=variant, bound=bound, world=tag, form="spec")
    if len(rr) != 1:
        raise ValueError(f"at-state {form} {variant} {tag} {bound}: {len(rr)} rules")
    return [atstate_value(o) for o in rr[0]["allowed"]]


# ------------------------------------------------------------------------------------------------ the report

def report(b: dict) -> dict:
    cells, at, control = b["cells"], b["at"], b["control"]
    counts = count_groups(cells)
    gm = [c for c in cells if c["variant"] in ("Gm-A",) and c["alternative"] == "A0"]
    lines = [
        "M7: how much of a claim the present checker can settle (11_m7_checker_share_specification.md).",
        "No person took part; the transports labelled stated were written by an LLM agent holding the gene-level answer "
        "(A3's stated maps are X010's own glossary, also a model's). Every world is a conjecture and unadmitted.",
        "",
        "FIRST RESULT ON TWO-LOCUS WORLDS (ruling 4): Gm written with the many-to-one anchor list "
        "Gm_M -> [P1, G0_0, G0_1] (variant Gm-A):",
        f"  A0 cells: {len(gm)}; effective outcomes: " + ", ".join(
            f"{o} {sum(1 for c in gm if c['outcome'] == o)}" for o in sorted({c['outcome'] for c in gm})),
        f"  caps: {C.CAPS} with one re-run of a timed-out call; the long second cap is in m7_longcap.json "
        f"({INPUTS['resource_caps']['value']['long_second_cap']['per_call_timeout_ms']} / "
        f"{INPUTS['resource_caps']['value']['long_second_cap']['per_loop_timeout_ms']} ms, once).",
        "  beside it, the control (X010's v4 Gm, a glossary to PM, word for word): " + ", ".join(
            f"{c['world']} {c['outcome']} ({c['secs'][0]} s)" for c in control if c["account"] == "Gm"),
        "",
        "Cells read through a re-run (first call timed out, re-run settled): " + (", ".join(
            f"{c['alternative']} {c['world']} {c['bound']} {c['variant']}" for c in cells if c["read_through_rerun"]) or "none"),
        "Control cells read through a re-run: " + (", ".join(
            f"{c['world']} {c['account']}" for c in control if c["read_through_rerun"]) or "none"),
        "At-state cells read through a re-run: " + (", ".join(
            f"{k[0]} {k[2]} {k[3]} {k[1]}" for k, c in at.items() if c["read_through_rerun"]) or "none"),
        "",
        "Cells: alternative world bound variant labels | status outcome NC | pair subset pair-dependent | r1 r1' r2 r3 | "
        "runner pA/grain | no_receipt | turned on | secs"]
    for c in cells:
        lines.append(
            f"{c['alternative']} {c['world']} {c['bound']} {c['variant']} {'/'.join(c['labels'])} | {c['status']} "
            f"{c['outcome']} {c['nc']} | {c['pair']} {c['subset']} {c['pair_dependent']} | {c['r1']} {c['r1p']} "
            f"{c['r2']} {c['r3']} | {c['runner']['pA']}/{c['runner']['grain']} | {c['no_receipt']['no_receipt']} | "
            f"{c['turned_on']} | {c['secs']}")
    lines += ["", "At-state cells: form world bound variant | outcome | secs"]
    for k, c in sorted(at.items()):
        lines.append(f"{k[0]} {k[2]} {k[3]} {k[1]} | {c['outcome']} | {c['secs']}")
    lines += ["", "Control (run_v4.build_spec, unchanged): world account | outcome nc pair subset | secs"]
    for c in control:
        lines.append(f"{c['world']} {c['account']} | {c['outcome']} {c['nc']} {c['pair']} {c['subset']} | {c['secs']}")
    lines += ["", "Counts per alternative | label | bound:"]
    for key, g in counts.items():
        lines.append(f"{key}: " + "; ".join(f"{k} {v}" for k, v in g.items()))
    return {"lines": lines, "counts": counts, "secs": b["secs"]}


def write_report(b: dict, rep: dict, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    rec = b["rec"]
    with open(os.path.join(out_dir, "m7_report.txt"), "w") as f:
        f.write("\n".join(rep["lines"]) + "\n")
    data = {"cells": b["cells"], "at_state": [dict(v, key=list(k)) for k, v in sorted(b["at"].items())],
            "control": b["control"], "counts": rep["counts"], "checker": b["checker"], "run_state": b["run_state"],
            "secs_of_checks": b["secs"],
            "variants": {"|".join(map(str, k)): [{x: v[x] for x in ("name", "labels", "lam")} for v in vs]
                         for k, vs in b["variants"].items()},
            "head": {"seq": rec.events[-1]["seq"], "digest": rec.events[-1]["digest"], "events": len(rec.events)}}
    with open(os.path.join(out_dir, "m7_cells.json"), "w") as f:
        json.dump(data, f, indent=1, default=str)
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
