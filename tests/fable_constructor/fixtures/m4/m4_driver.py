"""M4 fixture driver (07_m4_grain_span_and_origin_specification.md, section 5): parses the sources with L3, files
the statements, refusals, the runner and tolerance inputs and the runner cells into a record, replays it, and
compares what replay does not (the runner part, the origin under both readings, `no_receipt`).

Fixture code for a test. It imports M2's parser read-only (through lang_m4) and the package fable_constructor.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
X008 = os.path.join(FIX, "brought_in", "x008")
X009 = os.path.join(FIX, "brought_in", "x009")
M2 = os.path.join(FIX, "m2")
for p in (HERE, M2):
    if p not in sys.path:
        sys.path.insert(0, p)

import lang_m4 as L3  # noqa: E402
import runner_m4 as RM  # noqa: E402

from fable_constructor.derive import no_receipt, reads_of, world_status  # noqa: E402
from fable_constructor.origin import READINGS, origin  # noqa: E402
from fable_constructor.record import Record, file_sha256, input_payload  # noqa: E402
from fable_constructor.replay import replay  # noqa: E402

TAG = "inside_beta"   # stated by the M4 build agent for every model event (decision 19); not a judgment
SRC = {"statements.l1": os.path.join(X008, "statements.l1"), "x009.l3": os.path.join(HERE, "x009.l3"),
       "one_locus.l3": os.path.join(HERE, "one_locus.l3"), "ill_formed_m4.l3": os.path.join(HERE, "ill_formed_m4.l3")}
ORDER = ["statements.l1", "x009.l3", "one_locus.l3", "ill_formed_m4.l3"]
DRIVER = os.path.abspath(__file__)
X9 = ["E0", "L0", "L001", "L01", "L05", "H0", "H001", "H01", "H05", "N"]
F1 = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
X009_BLOCKS = {"PX9", *X9, "Gm", "Gl", "Gh"}
FROM_L1 = {"P1", *F1}
W_X009 = {"name": "X009 (build session 7), stated in L3 by the M4 build agent", "as": "model"}
W_M4 = {"name": "the M4 build agent", "as": "model"}
W_X008 = {"name": "X008 (build session 6)", "as": "model"}
W_TOL = {"name": "X009 (build session 7)", "as": "model"}
W_SCRIPT = {"name": "the M4 build agent's driver (m4_driver.py)", "as": "script"}
W_RUNNER = {"name": "runner_m4", "as": "runner"}
W_PARSER = {"name": "lang_m4.parse", "as": "script"}
TOLERANCE = "1/1000000000"


def rel(path: str) -> str:
    return os.path.relpath(path, REPO)


def ref(name: str, path: str, data: tuple = (), **extra) -> dict:
    out = {"name": name, "file": rel(path), "sha256": file_sha256(path), **extra}
    if data:
        out["data_files"] = [{"file": rel(p), "sha256": file_sha256(p)} for p in data]
    return out


PARSER = ref("lang_m4", os.path.join(HERE, "lang_m4.py"), data=(os.path.join(M2, "lang_m2.py"), DRIVER),
             version=L3.PARSER_VERSION)
RUNNER = ref("runner_m4", os.path.join(HERE, "runner_m4.py"), data=(DRIVER,), arithmetic="binary64")


def parse_all() -> dict[str, dict]:
    """Every source parsed by lang_m4 and resolved in the filing order; blocks by id, per source."""
    sources = [(k, L3.parse(open(SRC[k]).read())) for k in ORDER]
    L3.resolve(sources)
    return {k: {b.id: b for b in bs} for k, bs in sources}


def writer_of(src: str, bid: str) -> dict:
    if src == "statements.l1":
        return W_X008
    if src == "x009.l3" and bid in X009_BLOCKS:
        return W_X009
    return W_M4


# ------------------------------------------------------------------------------------------------ building

def build_record(path: str) -> dict:
    """Section 5.1. Returns the record and the events by name."""
    rec = Record(path)
    blocks = parse_all()
    ev: dict = {"src": {}, "stmt": {}, "refusal": {}, "cells": []}
    for k in ORDER:
        raw = open(SRC[k], "rb").read()
        ev["src"][k] = rec.append("source", writer_of(k, "") if k != "x009.l3" else W_X009,
                                  {"file": rel(SRC[k]), "text": raw.decode("utf-8"), "sha256": file_sha256(SRC[k]),
                                   "language": "L1" if k == "statements.l1" else "L3"}, boundary=TAG)
    for k in ORDER:
        for bid, b in blocks[k].items():
            if k == "statements.l1" and bid not in FROM_L1:
                continue
            if b.refusals:
                ev["refusal"][bid] = rec.append("refusal", W_PARSER, {
                    "block": bid, "parser": PARSER, "reader": b.reader,
                    "refusals": L3._plain([r.as_dict() for r in b.refusals])}, reads=[ev["src"][k]["digest"]])
                continue
            ev["stmt"][bid] = rec.append("statement", writer_of(k, bid), {
                "text": b.text, "language": b.reader, "parser": PARSER, "id": b.id, "name": b.name,
                "block_kind": b.kind, "content": L3._plain(L3._content(b)), "content_digest": L3.identity(b),
                "source": ev["src"][k]["digest"]}, reads=[ev["src"][k]["digest"]], boundary=TAG)   # 15, 3.4
    ev["runner"] = rec.append("input", W_SCRIPT, input_payload("runner", RUNNER), boundary=TAG)
    ev["tolerance"] = rec.append("input", W_TOL, input_payload("tolerance", TOLERANCE), boundary=TAG)
    plan = [(a, X9) for a in ("Gm", "Gl", "Gh", "Gr", "Gl5", "Gh5", "Gl20", "Gh20")] + [(a, F1) for a in ("Gc", "Gcm")]
    for acc, worlds in plan:
        for w in worlds:
            ev["cells"].append(file_cell(rec, ev, acc, w))
    return {"rec": rec, "ev": ev, "blocks": blocks}


def file_cell(rec: Record, ev: dict, acc: str, w: str) -> dict:
    a, wd = ev["stmt"][acc], ev["stmt"][w]
    out = RM.run_cell(wd["payload"]["content"], a["payload"]["content"], 0, TOLERANCE)
    claim = a["payload"]["content"]["claims"][0]
    return rec.append("runner_cell", W_RUNNER, {
        "account": acc, "claim": claim, "world": w, "runner": RUNNER, "runner_part": out["runner_part"],
        "args": {"account": acc, "claim_index": 0}, **out["result"]},
        reads=[wd["digest"], a["digest"], ev["runner"]["digest"], ev["tolerance"]["digest"]])


# ------------------------------------------------------------------------------------------------ replay

def _stmt(rec: Record, cell: dict, kind: str) -> dict:
    ss = [e for e in reads_of(rec, cell, "statement") if e["payload"]["block_kind"] == kind]
    assert len(ss) == 1, f"event {cell['seq']} reads {len(ss)} {kind} statements"
    return ss[0]


def runner_from_record(args: dict, rec: Record, cell: dict) -> dict:
    """What replay calls: world, account and tolerance taken from the events the cell reads."""
    w = _stmt(rec, cell, "world")["payload"]["content"]
    a = _stmt(rec, cell, "account")["payload"]["content"]
    tol = reads_of(rec, cell, "input", "tolerance")[0]["payload"]["value"]
    out = RM.run_cell(w, a, args["claim_index"], tol)
    return {**out["result"], "runner_part": out["runner_part"]}


def parse_identity(text: str) -> str:
    bs = L3.parse(text)
    return L3.identity(bs[0]) if len(bs) == 1 else "not one block"


def derived(cell_payload: dict, runner_part: dict) -> dict:
    return {"origin_T1": origin(cell_payload, "T1"), "origin_T2": origin(cell_payload, "T2"),
            "no_receipt": runner_part["quantity_from"] == runner_part["runner_step"]}


def run_replay(rec: Record) -> dict:
    """Section 5.3: replay compares every non-meta field; this compares the runner part and the derived values."""
    rev, results = replay(rec, REPO, parsers={"lang_m4": parse_identity}, runners={"runner_m4": runner_from_record})
    rows = []
    for c in rec.of_kind("runner_cell"):
        got = results.get(c["digest"])
        if got is None:
            rows.append({"event": c["digest"], "outcome": "not replayed"})
            continue
        old = {**derived(c["payload"], c["payload"]["runner_part"]), "runner_part": c["payload"]["runner_part"],
               "no_receipt_package": no_receipt(rec, c)}
        new = {**derived(got, got["runner_part"]), "runner_part": got["runner_part"],
               "no_receipt_package": derived(got, got["runner_part"])["no_receipt"]}
        diff = sorted(k for k in old if old[k] != new[k])
        rows.append({"event": c["digest"], "outcome": "same" if not diff else "different", "fields": diff})
    return {"replay": rev, "driver": rows}


# ------------------------------------------------------------------------------------------------ tables

def cells_by(rec: Record) -> dict:
    return {(c["payload"]["account"], c["payload"]["world"]): c for c in rec.of_kind("runner_cell")}


def report(rec: Record) -> dict:
    """What the test reports and does not assert: origins that differ between readings, the span counts, Gr's."""
    cb = cells_by(rec)
    out = {"origin_by_reading": {}, "span_failures": {}, "Gr_failures": {}, "max_errors": {}}
    for (a, w), c in sorted(cb.items()):
        p = c["payload"]
        o1, o2 = origin(c, "T1"), origin(c, "T2")
        if o1 != o2:
            out["origin_by_reading"][f"{a} {w}"] = {"T1": o1, "T2": o2}
        if a in ("Gl5", "Gh5", "Gl20", "Gh20"):
            out["span_failures"][f"{a} {w}"] = f"{p['failures']}/{p['counts']['checks'] if p['counts'] else None}"
        if a == "Gr":
            out["Gr_failures"][w] = f"{p['failures']}/{p['counts']['checks']}"
        if a in ("Gm", "Gl", "Gh", "Gc", "Gcm") and p["max_error"] is not None:
            out["max_errors"][f"{a} {w}"] = p["max_error"]
    return out


def worlds_status(rec: Record) -> dict:
    return {w: world_status(rec, rec_stmt["payload"]["content_digest"])
            for w, rec_stmt in ((w, next(e for e in rec.of_kind("statement") if e["payload"]["id"] == w)) for w in X9)}


__all__ = ["build_record", "run_replay", "parse_all", "report", "cells_by", "worlds_status", "READINGS", "Fraction"]
