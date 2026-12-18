"""The case of M6b of the constructor bridge (semantics/spec/06_constructor_bridge/10_m6b_separating_world_search_
specification.md, "the M6b specification"): files the sources, statements, the sets and the stated worlds, every
runner cell and checker cell, then per search the bits (an input), the sweep (fable_constructor.search, handed
positions and bits only, run in the guarded process of guarded_sweep.py, whose result is what is filed), the search
event and the found worlds; replays the statements and runner cells; and builds the report from the record. Also the
runner functions of decision 9 and the static check of section 6.5 (N1). Fix round 1: account blocks (ruling 2), every
filed sweep guarded (ruling 1), the report's first lines and fixed_before_run (ruling 5), `only_jobs` taken out (ruling 7).

Fixture code for a test. It imports M1's, M2's, M3's, M4's and M6's fixture code read-only. Writer: the M6b build
agent (LLM-assisted), 2026-12-17.
"""
from __future__ import annotations

import ast
import functools
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
SRC_DIR = os.path.join(REPO, "src")
for p in (os.path.join(FIX, "m6"), os.path.join(FIX, "m4"), os.path.join(FIX, "m3"), os.path.join(FIX, "m2"),
          os.path.join(FIX, "m1"), os.path.join(FIX, "brought_in", "x008"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import m3_driver as M3  # noqa: E402  (puts M1's and X008's folders on the path)
import compile_m2 as CM  # noqa: E402
import kinds_m6b as K  # noqa: E402
import lang1_m1 as L  # noqa: E402
import lang1b as LB  # noqa: E402
import lang_m6 as L4  # noqa: E402
import m6_driver as M6  # noqa: E402
import make_set  # noqa: E402
import runner_m6 as R6  # noqa: E402

from fable_constructor import derive, retention as RT, separation as SEP  # noqa: E402
from fable_constructor.cells import call_record, checker_provenance, effective, file_check, file_compile  # noqa: E402
from fable_constructor.record import Record, file_sha256, input_payload  # noqa: E402
from fable_constructor.replay import replay  # noqa: E402

TAG = "inside_beta"   # stated by the M6b build agent for every person or model event; not a judgment
DRIVER = os.path.abspath(__file__)
X008 = os.path.join(FIX, "brought_in", "x008")
SEARCH_PY = os.path.join(SRC_DIR, "fable_constructor", "search.py")
GUARD = os.path.join(HERE, "guarded_sweep.py")
GUARD_CONTROLS = os.path.join(HERE, "guard_controls")
STOPPED = 97
SRC = {"statements.l1": os.path.join(X008, "statements.l1"), "statements_b.l1": os.path.join(X008, "statements_b.l1"),
       "accounts_m2.l2": os.path.join(FIX, "m2", "accounts_m2.l2"), "x009.l3": os.path.join(FIX, "m4", "x009.l3"),
       "set_m6b.l2": os.path.join(HERE, "set_m6b.l2")}
L4_SOURCES = ["statements.l1", "accounts_m2.l2", "x009.l3", "set_m6b.l2"]
LANGUAGE = {"statements.l1": "L1", "statements_b.l1": "L1b", "accounts_m2.l2": "L2", "x009.l3": "L3", "set_m6b.l2": "L2"}
EXPECTED = os.path.join(HERE, "expected_m6b.json")

F1 = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
X9 = ["E0", "L0", "L001", "L01", "L05", "H0", "H001", "H01", "H05", "N"]
CK_JOBS = ["W1", "W2", "W3", "W4", "W5", "Wc", "Wt"]          # M1 (b)'s jobs: the stated worlds of T_ck
CONFIGS = [("strengthened_v1", "pos"), ("strengthened_v2_assigned", "pos")]
FROM = {"statements.l1": ["P1"] + F1, "accounts_m2.l2": ["P1t", "Wc", "Wt", "Gu", "O_anch"],
        "x009.l3": ["PX9"] + X9 + ["Gl", "Gh"]}

W_SET = {"name": "the M6b build agent (set of section 2, written out by make_set.py)", "as": "model"}
W_SETIN = {"name": "the M6b build agent (set of section 2)", "as": "model"}
W_STATED = {"name": "the M6b build agent (stated worlds of section 3.4, from M6b's text)", "as": "model"}
W_X008 = {"name": "X008 (build session 6)", "as": "model"}
W_PARSER = {"name": "lang_m6.parse", "as": "script"}
W_SCRIPT = {"name": "the M6b build agent's driver (m6b_driver.py)", "as": "script"}
W_BITS = {"name": "fable_constructor.separation (m6b driver)", "as": "script"}
W_RX = {"name": "X008's runner (M1's copy, lang1_m1), on a world statement (m6b_driver.run_x008)", "as": "runner"}
W_RB = {"name": "lang1b (X008 part B), on a world statement (m6b_driver.run_lang1b)", "as": "runner"}
W_R6 = {"name": "runner_m6", "as": "runner"}
W_BLOCK = {"name": "the M6b build agent's driver (m6b_driver.py), one account's block of a source by its parser", "as": "script"}
BLOCK_OF = {"G": ("statements.l1", "L1"), "O": ("statements.l1", "L1"), "Ob": ("statements_b.l1", "L1b")}


def W_SEARCH(sid: str) -> dict:
    return {"name": f"fable_constructor.search.sweep ({sid})", "as": "search"}


rel = M6.rel
ref = M6.ref
PARSER = ref("lang_m6", os.path.join(FIX, "m6", "lang_m6.py"),
             data=(os.path.join(FIX, "m4", "lang_m4.py"), os.path.join(FIX, "m2", "lang_m2.py"), DRIVER),
             version=L4.PARSER_VERSION)
RUNNER_X = ref("x008_runner_m6b", os.path.join(FIX, "m1", "lang1_m1.py"),
               data=(os.path.join(FIX, "m1", "compile_a.py"), os.path.join(FIX, "m3", "m3_driver.py"), DRIVER))
RUNNER_B = ref("lang1b_m6b", os.path.join(X008, "lang1b.py"),
               data=(os.path.join(X008, "lang1.py"), os.path.join(FIX, "m3", "m3_driver.py"), DRIVER))
RUNNER_6 = M6.RUNNER
COMPILE = ref("compile_m2", os.path.join(FIX, "m2", "compile_m2.py"),
              data=(os.path.join(FIX, "m2", "lang_m2.py"), os.path.join(FIX, "m6", "m6_driver.py"), DRIVER),
              route="m6_driver.m6_spec")
TOLERANCE = M6.TOLERANCE

# The stated worlds of section 3.4: (pair, side, list, worlds, left out, why)
LEFT_OUT_WHY = "known to separate the pair (M6b: tied by leaving out the F1 worlds that separate them)"
STATED = {
    "T_GO": (["G", "O"], "runner", "F1", ["W0", "W1", "W5", "B1"], ["W2", "W3", "W4", "W6"], LEFT_OUT_WHY),
    "T_ck": (["Gu", "O_anch"], "checker", "M1 (b) jobs", ["W1", "W5", "Wc"], ["W2", "W3", "W4", "Wt"],
             "known to separate the pair (M6b for W2 to W4; Wt, which M6b says already separates them, by this "
             "specification, section 12 item 3)"),
    "T_OOb": (["O", "Ob"], "runner", "F1", list(F1), [], None),
    "T_gl1": (["Gl", "Gh"], "runner", "F1 (one-locus lines)", list(F1), [], None),
    "T_gl2": (["Gl", "Gh"], "runner", "X9 (the family the claims are stated over)", list(X9), [], None),
}

# The searches of section 6.4
SEARCHES = [
    {"id": "R1", "pair": ["G", "O"], "side": "runner", "claims": "follows", "reading": "i", "set": "S_GO",
     "stated": "T_GO", "tie_key": "follows", "control": False},
    {"id": "R2", "pair": ["G", "O"], "side": "runner", "claims": "every claim", "reading": "ii", "set": "S_GO",
     "stated": "T_GO", "tie_key": "every claim (ii)", "control": False},
    {"id": "C1", "pair": ["Gu", "O_anch"], "side": "checker", "configuration": "strengthened_v1/pos", "set": "S_ck",
     "stated": "T_ck", "tie_key": "strengthened_v1/pos", "control": False},
    {"id": "C2", "pair": ["Gu", "O_anch"], "side": "checker", "configuration": "strengthened_v2_assigned/pos",
     "set": "S_ck", "stated": "T_ck", "tie_key": "strengthened_v2_assigned/pos", "control": False},
    {"id": "R3", "pair": ["O", "Ob"], "side": "runner", "claims": "one claim", "reading": "i", "set": "S_OOb",
     "stated": "T_OOb", "tie_key": "one claim", "control": False},
    {"id": "R4", "pair": ["Gl", "Gh"], "side": "runner", "claims": "one claim", "reading": "i", "set": "S_gl1",
     "stated": "T_gl1", "tie_key": "one claim", "control": True},
]
NOT_SEARCHED = [{"pair": ["G", "O"], "claims": "every claim", "reading": "i", "stated": "T_GO",
                 "tie_key": "every claim (i)"}]
# which set inputs a runner cell of an account reads, when the set lists its world (decision 11)
CELL_SETS = {"G": ["S_GO"], "O": ["S_GO", "S_OOb"], "Ob": ["S_OOb"], "Gl": ["S_gl1"], "Gh": ["S_gl1"]}
BASE_TRANSPORT = {
    "runner": ("none: each world is run from its own start lines", "none: runner claims"),
    "checker": ("W0 at the identity pair; each world one edit of M1 (b)'s components",
                {"Gu": "transport: glossary",
                 "O_anch": "transport: anchors update -> update pass(Dd,D); parameters -> same"}),
}
READINGS_TEXT = {
    "R1": "item 11: none needed (one claim each; (i) and (ii) checked equal); runner G and O by M1's copy of X008's library",
    "R2": "item 11 (ii)",
    "C1": "strengthened_v1, bound setting pos",
    "C2": "strengthened_v2 with M1's declared assignment and script-stated judgment, bound setting pos",
    "R3": "item 11 (i) and (ii), equal",
    "R4": "item 11 (i) and (ii), equal; tolerance 1e-9",
}


# Whether each search's outcome was fixed before the run, and by what (fix round 1, ruling 5; the review's 2.1)
_GO_BY = ("G holds in every copying world (C005), so a world's bit is whether O fails there and the outcome rests on "
          "O's verdicts alone; the grid's copies of W2, W3 and W4 (g242, g080, g076) are in S_GO and separate the pair "
          "on file, so something is found; and a world without a pass line cannot separate the pair (9.1's hand "
          "argument), so every found world adds pass het@1: (2)")
_CK_BY = ("how S_ck is built: every world's target has the background's components, so (2) cannot come out "
          "(decision 18); and the grid's copies of W2, W3 and W4 (g242, g080, g076) are in S_ck and separate the pair "
          "on file, so something is found: (1)")
FIXED_BEFORE_RUN = {
    "R1": {"fixed": True, "by": _GO_BY, "open": "the list of worlds of S_GO where O fails"},
    "R2": {"fixed": True, "by": _GO_BY, "open": "the list of worlds of S_GO where O fails"},
    "C1": {"fixed": True, "by": _CK_BY, "open": "the list of found worlds"},
    "C2": {"fixed": True, "by": _CK_BY, "open": "the list of found worlds"},
    "R3": {"fixed": True, "by": "the identity of 9.3: in every copying world the sign of carriers(R) - 1 is the sign of "
           "organism_next(R) - p(R), and both runners check on the same trajectory, so O and Ob agree on every world "
           "anyone could add: none found", "open": None},
    "R4": {"fixed": True, "by": "runner_m4.applies: every world of S_gl1 is one-locus, where Gh has no verdict, so no "
           "bit is True: none found", "open": None},
}


def not_shown(search_sha256: str) -> list[str]:
    """The report's first lines: M6b's own list of what the test does not show, and what the guard shows (fix round 1,
    rulings 1 and 5)."""
    return [
        "On its first case M6b tests search, record and report, not finding the unknown: every world, set, account, "
        "runner, target, line kind and expectation here was written by holders of the gene-level answer, and every "
        "world, found or not, is unadmitted.",
        "G holds in every copying world (C005), so for G and O reading only whether the verdicts differ cannot be told "
        "from aiming at O's failure; the outcome of every search was fixed before the run (each search's "
        "fixed_before_run says by what), and what was open was the list of worlds where O fails (R1, R2) and the list "
        "of found worlds (C1, C2).",
        "The passing share is a line the answer holder wrote (C018; C024 point 3), and Wt already separates Gu and "
        "O_anch on the checker.",
        "The checker cells cover one target's parameter edits (S-1).",
        "\"None found\" is relative to a set an answer holder wrote (C013); each result holds under one reading of "
        "item 11 and one transport; no found world is shown admissible.",
        "Every filed sweep ran in a guarded process that ends at the first event it does not allow, but a guard inside "
        "the same Python process is not a boundary against a search written to get round it. What is shown is that "
        f"the search as filed (src/fable_constructor/search.py, sha256 {search_sha256}) caused no refused event in "
        "any filed sweep, and that the routes tried against the guard (fixtures/m6b/guard_controls/) are stopped.",
    ]


class RefusedSearch(Exception):
    pass


def expected() -> dict:
    return json.load(open(EXPECTED))


# ------------------------------------------------------------------------------------------------ runner functions

@functools.lru_cache(maxsize=None)
def _l1_accounts(text: str) -> dict:
    return {b.id: b.parsed for b in L.parse(text) if not b.refusals and b.kind == "account"}


@functools.lru_cache(maxsize=None)
def _l1b_accounts(text: str) -> dict:
    return {b.id: b.parsed for b in LB.parse(text) if not b.refusals}


def l1_world(world_text: str) -> dict:
    """A world statement's text read by M1's copy of X008's library (decision 9)."""
    bs = [b for b in L.parse(world_text) if b.kind == "world"]
    if len(bs) != 1 or bs[0].refusals:
        raise ValueError(f"not one well-formed L1 world: {[r for b in bs for r in b.refusals]}")
    return bs[0].parsed


def run_x008(world_text: str, l1_text: str, account: str, claim_index: int) -> dict:
    """Decision 9: the claim checked as M3's _runner_A checks it, on the world statement's text."""
    c = _l1_accounts(l1_text)[account]["claims"][claim_index]
    w = l1_world(world_text)
    r = L.CHECKS[c["kind"]](c, w, L.run_world(w))
    out = {"verdict": r["verdict"], "counts": None, "failures": None, "first_failures": None}
    if c["kind"] == "follows" and r["verdict"] != "not applicable":
        out.update(counts={"generations_checked": r["generations_checked"],
                           "checks": r["generations_checked"] * len(w.get("alleles", [1]))},
                   failures=r["failures"], first_failures=M3.plain(r["first_failures"]))
    elif c["kind"] == "knowledge-of":
        out["read"] = M3.plain(r.get("variants"))
    return out


def run_lang1b(world_text: str, l1b_text: str, account: str, claim_index: int) -> dict:
    """Decision 9: lang1b's check, as M3's _runner_B, on the world statement's text."""
    a = _l1b_accounts(l1b_text)[account]
    c = a["claims"][claim_index]
    r = LB.check_follows_defined(c, a, l1_world(world_text))
    return {"verdict": r["verdict"], "counts": {"checks": r.get("checks")}, "failures": r.get("failures"),
            "first_failures": M3.plain(r.get("first_failures"))}


def _world_stmt(rec: Record, ev: dict) -> dict:
    ws = [e for e in derive.reads_of(rec, ev, "statement") if e["payload"]["block_kind"] == "world"]
    assert len(ws) == 1, f"event {ev['seq']} reads {len(ws)} world statements"
    return ws[0]


def _source(rec: Record, ev: dict, language: str) -> dict:
    return next(e for e in derive.reads_of(rec, ev, "source") if e["payload"]["language"] == language)


def replay_x008(args: dict, rec: Record, ev: dict) -> dict:
    return run_x008(_world_stmt(rec, ev)["payload"]["text"], _source(rec, ev, "L1")["payload"]["text"],
                    args["account"], args["claim_index"])


def replay_lang1b(args: dict, rec: Record, ev: dict) -> dict:
    return run_lang1b(_world_stmt(rec, ev)["payload"]["text"], _source(rec, ev, "L1b")["payload"]["text"],
                      args["account"], args["claim_index"])


RUNNERS = {"x008_runner_m6b": replay_x008, "lang1b_m6b": replay_lang1b, "runner_m6": M6.runner_from_record}


# ------------------------------------------------------------------------------------------------ filing

def file_statement(rec: Record, b, writer: dict, source_digest: str | None, reads=()) -> dict:
    payload = {"text": b.text, "language": b.reader, "parser": PARSER, "id": b.id, "name": b.name,
               "block_kind": b.kind, "content": L4._plain(L4._content(b)), "content_digest": L4.identity(b)}
    if source_digest is not None:
        payload["source"] = source_digest
        reads = [source_digest, *[r for r in reads if r != source_digest]]   # the 15 specification, 3.4
    return rec.append("statement", writer, payload, reads=list(reads), boundary=TAG)


def inp(rec: Record, role: str, value, writer: dict, reads=()) -> dict:
    return rec.append("input", writer, input_payload(role, value), reads=list(reads), boundary=TAG)


def build_record(path: str, progress=None, with_checks: bool = True) -> dict:
    """Files everything before the searches: sources, account blocks, statements, sets, stated worlds, runner and
    checker cells."""
    say = progress or (lambda *_: None)
    rec = Record(path)
    ev: dict = {"src": {}, "stmt": {}, "sets": {}, "stated": {}, "cells": [], "checks": {}, "ck_js": {}}
    for k in ["statements.l1", "statements_b.l1", "accounts_m2.l2", "x009.l3", "set_m6b.l2"]:
        raw = open(SRC[k], "rb").read()
        w = W_SET if k == "set_m6b.l2" else (W_X008 if k == "statements_b.l1" else M6.writer_of(k, ""))
        ev["src"][k] = rec.append("source", w, {"file": rel(SRC[k]), "text": raw.decode("utf-8"),
                                                "sha256": file_sha256(SRC[k]), "language": LANGUAGE[k]}, boundary=TAG)
    # one input per account of G, O and Ob naming its block of the source, so a search reads two accounts and not
    # the source, which also holds F1's worlds, those left out of the ties among them (fix round 1, ruling 2)
    ev["acc_block"] = {}
    for acc, (k, lang) in BLOCK_OF.items():
        parse = L.parse if lang == "L1" else LB.parse
        b = next(b for b in parse(ev["src"][k]["payload"]["text"]) if b.id == acc and b.kind == "account")
        ev["acc_block"][acc] = inp(rec, "account_block", {"account": acc, "source": ev["src"][k]["digest"],
                                                          "language": lang, "text": b.text},
                                   W_BLOCK, [ev["src"][k]["digest"]])
    pool = [(k, L4.parse(ev["src"][k]["payload"]["text"])) for k in L4_SOURCES]
    L4.resolve(pool)
    blocks = {k: {b.id: b for b in bs} for k, bs in pool}
    S = ev["stmt"]
    for k, ids in FROM.items():
        for bid in ids:
            b = blocks[k][bid]
            assert not b.refusals, f"{bid} is refused: {[r.code for r in b.refusals]}"
            S[bid] = file_statement(rec, b, M6.writer_of(k, bid), ev["src"][k]["digest"])
    ev["refused"] = {}
    for bid, b in blocks["set_m6b.l2"].items():
        if b.refusals:
            ev["refused"][bid] = rec.append("refusal", W_PARSER, {
                "block": bid, "parser": PARSER, "reader": b.reader, "refusals": L4._plain([r.as_dict() for r in b.refusals])},
                reads=[ev["src"]["set_m6b.l2"]["digest"]])
        else:
            S[bid] = file_statement(rec, b, W_SET, ev["src"]["set_m6b.l2"]["digest"])

    # sets (decision 6a) and stated worlds (decision 8a), before any cell
    fams = S["P6b"]["payload"]["content"]["families"]
    for name in ("S_GO", "S_ck", "S_OOb", "S_gl1"):
        ws = fams[name]
        ev["sets"][name] = inp(rec, "set_searched", {"name": name, "problem": "P6b", "family": name,
                                                     "worlds": [{"id": w, "statement": S[w]["digest"]} for w in ws],
                                                     "swept": True}, W_SETIN, [S["P6b"]["digest"]] + [S[w]["digest"] for w in ws])
    for tname, (pair, side, lst, worlds, left, why) in STATED.items():
        val = {"pair": pair, "side": side, "list": lst, "worlds": [{"id": w, "statement": S[w]["digest"]} for w in worlds],
               "left_out": [{"id": w, "statement": S[w]["digest"], "why": why} for w in left],
               "left_out_known_to_separate": bool(left)}
        ev["stated"][tname] = inp(rec, "stated_worlds", val, W_STATED, [S[w]["digest"] for w in worlds + left])

    ev["runner"] = {"x": inp(rec, "runner", RUNNER_X, {"name": "X008 (build session 6), M1's copy of its library", "as": "model"}),
                    "b": inp(rec, "runner", RUNNER_B, W_X008),
                    "6": inp(rec, "runner", RUNNER_6, W_SCRIPT)}
    ev["tolerance"] = inp(rec, "tolerance", TOLERANCE, M6.W_TOL)

    # runner cells (section 4)
    say("runner cells")
    set_lists = {n: set(fams[n]) for n in ev["sets"]}
    text1, text1b = ev["src"]["statements.l1"]["payload"]["text"], ev["src"]["statements_b.l1"]["payload"]["text"]
    worlds_of = {"G": F1 + fams["S_GO"], "O": F1 + fams["S_OOb"], "Ob": F1 + fams["S_OOb"],
                 "Gl": F1 + X9 + fams["S_gl1"], "Gh": F1 + X9 + fams["S_gl1"]}

    def set_reads(acc: str, w: str) -> list[str]:
        return [ev["sets"][n]["digest"] for n in CELL_SETS[acc] if w in set_lists[n]]

    for acc in ("G", "O"):
        claims = _l1_accounts(text1)[acc]["claims"]
        for i, c in enumerate(claims):
            name = c["kind"] if c["kind"] != "fades" else "fades-without-copying"
            for w in worlds_of[acc]:
                args = {"part": "A", "account": acc, "claim_index": i}
                r = run_x008(S[w]["payload"]["text"], text1, acc, i)
                ev["cells"].append(rec.append("runner_cell", W_RX, {
                    "part": "A", "key": f"{acc}/{name}/{w}", "account": acc, "claim": c["line"], "world": w, **r,
                    "runner": RUNNER_X, "runner_part": M3.runner_part(acc, c), "args": args},
                    reads=[S[w]["digest"], ev["src"]["statements.l1"]["digest"], ev["runner"]["x"]["digest"], *set_reads(acc, w)]))
    for w in worlds_of["Ob"]:
        args = {"part": "B", "account": "Ob", "claim_index": 0}
        r = run_lang1b(S[w]["payload"]["text"], text1b, "Ob", 0)
        ev["cells"].append(rec.append("runner_cell", W_RB, {
            "part": "B", "key": f"Ob/{w}", "account": "Ob", "world": w, **r, "runner": RUNNER_B,
            "runner_part": M3.runner_part("Ob", None), "args": args},
            reads=[S[w]["digest"], ev["src"]["statements_b.l1"]["digest"], ev["runner"]["b"]["digest"], *set_reads("Ob", w)]))
    for acc in ("Gl", "Gh"):
        a = S[acc]
        for w in worlds_of[acc]:
            out = R6.run_cell(S[w]["payload"]["content"], a["payload"]["content"], 0, TOLERANCE)
            ev["cells"].append(rec.append("runner_cell", W_R6, {
                "account": acc, "claim": a["payload"]["content"]["claims"][0], "world": w, "runner": RUNNER_6,
                "runner_part": out["runner_part"], "args": {"account": acc, "claim_index": 0}, **out["result"]},
                reads=[S[w]["digest"], a["digest"], ev["runner"]["6"]["digest"], ev["tolerance"]["digest"], *set_reads(acc, w)]))

    # checker inputs (section 5), M6's route with the judgment an input
    m2i = M3.M2_INPUTS
    ev["family"] = inp(rec, "family", {"members": [{"name": a, "event": S[a]["digest"]} for a in ("Gu", "O_anch")]},
                       W_SCRIPT, [S["Gu"]["digest"], S["O_anch"]["digest"]])
    ev["base"] = inp(rec, "base_world", {"id": "W0", "statement": S["W0"]["digest"]}, M3.W(m2i["base_world"]["writer"]),
                     [S["W0"]["digest"]])
    ev["target"] = inp(rec, "target", M3.M2_TARGET_UPDATE_INPUT, M3.W(m2i["target"]["writer"]))
    ev["prefixes"] = inp(rec, "prefixes", {"Gu": "G_", "O_anch": "O_"}, M3.W(m2i["prefixes"]["writer"]))
    ev["runs"] = inp(rec, "run", m2i["runs"]["values"], M3.W(m2i["runs"]["writer"]))
    ev["bounds"] = inp(rec, "bound_setting", {"values": m2i["bound_settings"]["values"]}, M3.W(m2i["bound_settings"]["writer"]))
    ev["exclusion"] = inp(rec, "scope_exclusion", M3.INPUTS["scope_exclusions"], M3.W(M3.INPUTS["scope_exclusions"]["writer"]))
    ev["query"] = inp(rec, "query", CM.QUERY, M3.W("the M2 specification, section 2.9 (compile_m2.QUERY)"))
    ev["provenance"] = inp(rec, "contract_provenance", "declared", M3.W("the M2 specification, section 2.9 (compile_m2.question)"))
    ev["judgment"] = inp(rec, "restatement_judgment", M3.INPUTS["restatement_judgment"],
                         {"name": M3.INPUTS["restatement_judgment"]["stated_by"], "as": "script"})
    if with_checks:
        checker = checker_provenance(REPO)
        ev["checker"] = checker
        common = [ev[k]["digest"] for k in ("target", "prefixes", "runs", "bounds", "judgment")]
        jobs = [(w, "P6b", "S_ck") for w in fams["S_ck"]] + [(w, "P1t", "F1t") for w in CK_JOBS]
        for n, (x, prob, fam) in enumerate(jobs):
            if n % 25 == 0:
                say(f"checker {n}/{len(jobs)}")
            jf = inp(rec, "job_family", {"problem": prob, "family": fam, "base": S["W0"]["digest"],
                                         "worlds": [{"id": x, "statement": S[x]["digest"]}]},
                     W_SCRIPT, [S[prob]["digest"], S["W0"]["digest"], S[x]["digest"]])
            js_reads = [jf["digest"], ev["exclusion"]["digest"], ev["query"]["digest"], ev["provenance"]["digest"],
                        ev["bounds"]["digest"], ev["runs"]["digest"]]
            extra = [ev["sets"]["S_ck"]["digest"]] if fam == "S_ck" else []
            for run, bound in CONFIGS:
                conf = f"{run}/{bound}"
                first = [rec.get(r) for r in [S["Gu"]["digest"], *common]]
                probe = M6.m6_spec({"run": run, "bound": bound, "job": x}, rec, first, [rec.get(r) for r in js_reads])[0]
                js = M3.job_set(rec, "one_target", probe["target_org"], [(x, probe["question"])], js_reads)
                ev["ck_js"][(x, conf)] = js
                for a in ("Gu", "O_anch"):
                    args = {"run": run, "bound": bound, "job": x}
                    reads = [js["digest"], S[a]["digest"], *common]
                    spec, prefix = M6.m6_spec(args, rec, [rec.get(r) for r in reads], [rec.get(r) for r in js_reads])
                    comp = file_compile(rec, spec, COMPILE, args, reads,
                                        update_component={"target": "Gen", "candidate": prefix + "Gen", "prefix": prefix})
                    call = call_record(comp["payload"]["loader_record"]["loaded"]["indices"], indices_passed=True)
                    ev["checks"][(x, conf, a)] = file_check(
                        rec, comp, call, checker, reads_extra=[ev["family"]["digest"], *extra],
                        judgment=M6.judgment_of(rec, run), form="one_target",
                        label={"variant": a, "job": x, "run": run, "bound": bound})
    return {"rec": rec, "ev": ev, "blocks": blocks}


# ------------------------------------------------------------------------------------------------ verdicts from the record

def runner_table(rec: Record) -> list[dict]:
    return RT.runner_cells_of(rec, rec.of_kind("runner_cell"))


def claim_keys(rec: Record, acc: str, claims: str) -> list[str] | None:
    """The claim keys the search names: None for every claim; for `follows`, the account's follows claims."""
    if claims != "follows":
        return None
    src = next(e for e in rec.of_kind("source") if e["payload"]["language"] == "L1")
    return [c["line"] for c in _l1_accounts(src["payload"]["text"])[acc]["claims"] if c["kind"] == "follows"]


def runner_cells_for(table: list[dict], acc: str, world: str, keys: list[str] | None) -> list[dict]:
    return [c for c in table if c["account"] == acc and c["world"] == world and (keys is None or c["claim"] in keys)]


def runner_verdicts(rec: Record, table: list[dict], pair: list[str], worlds: list[str], reading: str,
                    claims: str) -> dict[str, tuple]:
    keys = {a: claim_keys(rec, a, claims) for a in pair}
    return {w: tuple(SEP.runner_verdict(table, a, w, reading, keys[a]) for a in pair) for w in worlds}


def checker_index(rec: Record) -> dict:
    """Per (job, configuration): the cells of that world's job set by variant, read from the record one job set at a
    time (each world has its own target)."""
    by_js: dict[str, list[dict]] = {}
    for c in rec.of_kind("check"):
        js = derive.job_set_of(rec, c)
        by_js.setdefault(js["digest"], []).append(c)
    out = {}
    for d, checks in by_js.items():
        cells, meta = RT.checker_cells_of_checks(rec, checks, f"job set {d}", d)
        jobs = {c["job"] for c in cells}
        assert len(jobs) == 1, jobs
        out[(jobs.pop(), meta["configuration"])] = {c["variant"]: c for c in cells}
    return out


def checker_verdicts(index: dict, pair: list[str], worlds: list[str], conf: str) -> dict[str, tuple]:
    return {w: tuple(SEP.checker_verdict(index.get((w, conf), {}).get(a)) for a in pair) for w in worlds}


def stated_of(rec: Record, name: str) -> dict:
    e = next(x for x in rec.inputs("stated_worlds") if x["payload"]["value"]["list"] == STATED[name][2]
             and x["payload"]["value"]["pair"] == STATED[name][0])
    return e


def set_of(rec: Record, name: str) -> dict:
    return next(x for x in rec.inputs("set_searched") if x["payload"]["value"]["name"] == name)


def verdicts_for(rec: Record, s: dict, worlds: list[str], table=None, index=None) -> dict[str, tuple]:
    if s["side"] == "runner":
        return runner_verdicts(rec, table, s["pair"], worlds, s["reading"], s["claims"])
    return checker_verdicts(index, s["pair"], worlds, s["configuration"])


def tie_of(rec: Record, s: dict, table=None, index=None) -> dict:
    v = stated_of(rec, s["stated"])["payload"]["value"]
    worlds = [w["id"] for w in v["worlds"]]
    left = [w["id"] for w in v["left_out"]]
    return SEP.tie(verdicts_for(rec, s, worlds + left, table, index), worlds, left)


def searchable(tie: dict, control: bool) -> None:
    if tie["tie"] != "tied" and not control:
        raise RefusedSearch(f"the pair is {tie['tie']} on its stated worlds and is not searched")


# ------------------------------------------------------------------------------------------------ the searches

def account_events(rec: Record, pair: list[str]) -> list[dict]:
    """The events that file the two accounts: the account_block input for G, O and Ob (fix round 1, ruling 2), else
    the account statement."""
    out = []
    for a in pair:
        if a in BLOCK_OF:
            out.append(next(e for e in rec.inputs("account_block") if e["payload"]["value"]["account"] == a))
        else:
            out.append(next(e for e in rec.of_kind("statement") if e["payload"]["id"] == a
                            and e["payload"]["block_kind"] == "account"))
    return out


def file_bits(rec: Record, s: dict, table=None, index=None) -> tuple[dict, list[dict]]:
    """Step 1 of 6.2: the bits, one per position of the set, filed as an input reading the set and the cells."""
    st = set_of(rec, s["set"])
    order = [w["id"] for w in st["payload"]["value"]["worlds"]]
    vs = verdicts_for(rec, s, order, table, index)
    bits = [SEP.bit(*vs[w]) for w in order]
    if s["side"] == "runner":
        keys = {a: claim_keys(rec, a, s["claims"]) for a in s["pair"]}
        if s["reading"] == "i":
            other = runner_verdicts(rec, table, s["pair"], order, "ii", s["claims"])
            assert other == vs, f"{s['id']}: readings (i) and (ii) differ"
        cells = [c["event"] for w in order for a in s["pair"] for c in runner_cells_for(table, a, w, keys[a])]
    else:
        cells = [index[(w, s["configuration"])][a]["event"] for w in order for a in s["pair"]]
    val = {"search": s["id"], "pair": s["pair"], "side": s["side"], "claims": s.get("claims"),
           "reading": s.get("reading"), "configuration": s.get("configuration"), "set": st["digest"], "bits": bits}
    e = rec.append("input", W_BITS, input_payload("separation_bits", val), reads=[st["digest"], *cells], boundary=TAG)
    return e, [rec.get(c) for c in cells]


class GuardStopped(Exception):
    pass


def guarded_run(positions: list[int], bits: list[bool], search_path: str = SEARCH_PY, python: str | None = None) -> dict:
    """A sweep in the guarded process (guarded_sweep.py, `-I -B`): positions and bits on standard input, the hook in
    place before the search module is loaded, the process ended (exit 97) at the first event it does not allow."""
    req = {"search_path": search_path, "positions": positions, "bits": bits}
    res = subprocess.run([python or sys.executable, "-I", "-B", GUARD], input=json.dumps(req), capture_output=True,
                         text=True, timeout=300)
    events, stopped = [], None
    for line in res.stderr.splitlines():
        if line.startswith(("ok ", "STOPPED ")):
            st, ev_ = line.split(" ", 2)[:2]
            events.append([st, ev_])
            if st == "STOPPED":
                stopped = ev_
    result = json.loads(res.stdout)["result"] if res.returncode == 0 and res.stdout else None
    return {"returncode": res.returncode, "result": result, "events": events, "stopped": stopped,
            "stderr": res.stderr[-2000:]}


def run_search(rec: Record, s: dict, table=None, index=None) -> dict:
    """6.2: the tie (refused if not tied, but for a control), the bits input, the sweep handed positions and bits in
    the guarded process (fix round 1, ruling 1: what is filed is what that process returns), the search event and the
    found worlds. A sweep the guard stops is not filed."""
    t = tie_of(rec, s, table, index)
    searchable(t, s["control"])
    bits_ev, _ = file_bits(rec, s, table, index)
    st = set_of(rec, s["set"])
    worlds = st["payload"]["value"]["worlds"]
    bits = bits_ev["payload"]["value"]["bits"]
    positions = list(range(len(worlds)))
    g = guarded_run(positions, bits)
    if g["returncode"] != 0 or g["stopped"] or g["result"] is None:
        raise GuardStopped(f"{s['id']}: the guarded sweep ended with {g['returncode']} at {g['stopped']}: {g['stderr']}")
    res = g["result"]
    accs = account_events(rec, s["pair"])
    found = [{"position": p, "world": worlds[p]["id"], "statement": worlds[p]["statement"],
              "content_digest": rec.get(worlds[p]["statement"])["payload"]["content_digest"], "admission": None}
             for p in res["found"]]
    payload = {"search": s["id"], "pair": [{"name": a, "event": e["digest"]} for a, e in zip(s["pair"], accs)],
               "side": s["side"], "claims": s.get("claims"), "reading": s.get("reading"),
               "configuration": s.get("configuration"), "control": s["control"], "set": st["digest"],
               "bits": bits_ev["digest"], "swept": res["swept"], "positions": len(positions), "handed": res["handed"],
               "found": found, "first": found[0]["world"] if found else None,
               "code": {"file": rel(SEARCH_PY), "sha256": file_sha256(SEARCH_PY)},
               "guard": {"process": rel(GUARD), "sha256": file_sha256(GUARD), "flags": "-I -B",
                         "returncode": g["returncode"], "events": g["events"]}}
    reads = [bits_ev["digest"], st["digest"]] + [e["digest"] for e in accs]
    sev = rec.append("search", W_SEARCH(s["id"]), payload, reads=reads)
    filed = []
    for f in found:
        sp = rec.get(f["statement"])["payload"]
        p = {k: sp[k] for k in ("text", "language", "parser", "id", "name", "block_kind", "content", "content_digest")}
        p["found_by"] = sev["digest"]
        filed.append(rec.append("statement", W_SEARCH(s["id"]), p, reads=[sev["digest"], f["statement"]], boundary=TAG))
    return {"tie": t, "bits": bits_ev, "search": sev, "found": filed, "sweep": res, "guard": g,
            "handed_args": (positions, bits)}


def run_searches(rec: Record) -> dict:
    table = runner_table(rec)
    index = checker_index(rec) if rec.of_kind("check") else {}
    out = {}
    for s in SEARCHES:
        if s["side"] == "checker" and not index:
            continue
        out[s["id"]] = run_search(rec, s, table, index)
    return out


# ------------------------------------------------------------------------------------------------ replay

def run_replay(rec: Record) -> dict:
    rev, _ = replay(rec, REPO, parsers={"lang_m6": L4.parse_identity}, runners=RUNNERS,
                    only=lambda e: e["kind"] in ("statement", "runner_cell"),
                    left_out_kinds={k: f"M6b replays as M6 does: {v}" for k, v in M6.LEFT_OUT_KINDS.items()})
    return rev


# ------------------------------------------------------------------------------------------------ the report

def kinds_of(rec: Record, ids) -> dict[str, set]:
    by = {}
    for e in rec.of_kind("statement"):
        p = e["payload"]
        if p["block_kind"] == "world" and p["id"] in ids and "found_by" not in p:
            by[p["id"]] = K.kinds(p["content"])
    return by


def components_of(index: dict, worlds: list[str], conf: str, rec: Record) -> dict[str, set]:
    out = {}
    for w in worlds:
        cell = index[(w, conf)]["Gu"]
        comp = derive.compile_of(rec, rec.get(cell["event"]))["payload"]
        out[w] = set(comp["spec"]["target_org"]["components"])
    return out


def _refutation(cell: dict) -> dict:
    r = effective(cell["result"], cell.get("rerun"))
    ce = r.get("counterexample") or {}
    return {"kind": ce.get("kind"), "nc_failed_clause": r.get("nc_failed_clause"),
            "failed_conjuncts": sorted(k for k, v in (r.get("conjunct_status") or {}).items() if v == "false"),
            "pair": ce.get("pair") or "none"}


def report(rec: Record) -> dict:
    table = runner_table(rec)
    index = checker_index(rec) if rec.of_kind("check") else {}
    head = json.load(open(rec.head_path))
    sevs = {e["payload"]["search"]: e for e in rec.of_kind("search")}
    codes = sorted({e["payload"]["code"]["sha256"] for e in sevs.values()}) or [file_sha256(SEARCH_PY)]
    assert len(codes) == 1, f"the searches of one record ran different code: {codes}"
    out: dict = {"record": {"head": head}, "notice": not_shown(codes[0]), "ties": {}, "searches": {}, "gl_gh": {},
                 "not_searched": [], "read_through_rerun": []}
    for tname, (pair, side, lst, worlds, left, why) in STATED.items():
        v = stated_of(rec, tname)["payload"]["value"]
        out["ties"][tname] = {"pair": pair, "side": side, "list": lst, "worlds": [w["id"] for w in v["worlds"]],
                              "left_out": [{"id": w["id"], "why": w["why"]} for w in v["left_out"]],
                              "left_out_known_to_separate": v["left_out_known_to_separate"], "by": {}}
        if v["left_out"]:
            out["notice"].append(f"The tie of {pair[0]} and {pair[1]} on {lst} was made by leaving out "
                                 f"{', '.join(w['id'] for w in v['left_out'])}, which the writer knew to separate the pair.")
    out["notice"].append("X9's worlds are Gl and Gh's stated worlds: the tie at one-locus lines was broken by lines the "
                         "specification added (M4's two-locus worlds), not by the search.")
    for s in SEARCHES + [dict(n, side="runner", control=False) for n in NOT_SEARCHED] + [
            {"stated": "T_OOb", "tie_key": "one claim", "pair": ["O", "Ob"], "side": "runner", "reading": "i", "claims": "one claim"},
            {"stated": "T_gl2", "tie_key": "one claim", "pair": ["Gl", "Gh"], "side": "runner", "reading": "i", "claims": "one claim"}]:
        if s["side"] == "checker" and not index:
            continue
        out["ties"][s["stated"]]["by"][s["tie_key"]] = tie_of(rec, s, table, index)
    for n in NOT_SEARCHED:
        out["not_searched"].append({"pair": n["pair"], "claims": n["claims"], "reading": n["reading"],
                                    "why": f"{out['ties'][n['stated']]['by'][n['tie_key']]['tie']} on {n['stated']}"})
    for s in SEARCHES:
        if s["id"] not in sevs:
            continue
        sev = sevs[s["id"]]
        st = rec.get(sev["payload"]["set"])
        order = [w["id"] for w in st["payload"]["value"]["worlds"]]
        vs = verdicts_for(rec, s, order, table, index)
        found = [f["world"] for f in sev["payload"]["found"]]
        t = out["ties"][s["stated"]]["by"][s["tie_key"]]
        if s["side"] == "runner":
            bg_worlds = t["tie_worlds"] if t["tie_worlds"] else out["ties"][s["stated"]]["worlds"]
            kb = kinds_of(rec, set(bg_worlds) | set(found))
            background = set().union(*(kb[w] for w in bg_worlds))
            oc = SEP.outcome(found, {w: kb[w] for w in found}, background, K.L2)
            bgv = {"kinds": sorted(background)}
            transport = BASE_TRANSPORT["runner"][1]
        else:
            cb = components_of(index, list(dict.fromkeys(t["tie_worlds"] + found)), s["configuration"], rec)
            background = set().union(*(cb[w] for w in t["tie_worlds"]))
            oc = SEP.outcome(found, {w: cb[w] for w in found}, background, background)
            bgv = {"components": sorted(background)}
            transport = BASE_TRANSPORT["checker"][1]
        row = {"pair": s["pair"], "side": s["side"], "claims": s.get("claims"), "reading": s.get("reading"),
               "configuration": s.get("configuration"), "control": s["control"], "readings": READINGS_TEXT[s["id"]],
               "base": BASE_TRANSPORT[s["side"]][0], "transport": transport, "background": bgv,
               "language": "L2", "tie": t["tie"],
               "set": {"input": st["digest"], "name": s["set"], "size": len(order), "swept": sev["payload"]["swept"]},
               "bits": sev["payload"]["bits"], "found": found, "first": sev["payload"]["first"],
               "classes": SEP.classes(vs, order), **oc, "fixed_before_run": FIXED_BEFORE_RUN[s["id"]],
               "code": sev["payload"]["code"],
               "guard": {k: sev["payload"]["guard"][k] for k in ("process", "sha256", "flags", "returncode")}}
        if oc["outcome"] == "none_found_in_set":
            row["says"] = "none found in the set, swept; leaving (1) beyond it, (3) and (4) open"
        if s["side"] == "checker":
            ref = {}
            for w in order:
                for a in s["pair"]:
                    c = index[(w, s["configuration"])][a]
                    if RT.effective_status(c) == "refuted":
                        ref.setdefault(w, {})[a] = _refutation(c)
            row["refutations"] = ref
        out["searches"][s["id"]] = row
    # checker cells whose first call timed out, read through the re-run (fix round 1: the cells that can move
    # between runs are named; a cell that timed out twice has no verdict and is in classes.no_verdict)
    for (w, conf), cells in sorted(index.items()):
        for a, c in sorted(cells.items()):
            if RT.read_through_rerun(c):
                out["read_through_rerun"].append({"world": w, "configuration": conf, "variant": a,
                                                  "status": RT.effective_status(c)})
    # Gl and Gh by language (decision 19)
    l2 = out["ties"]["T_gl1"]["by"]["one claim"]
    l3 = out["ties"]["T_gl2"]["by"]["one claim"]
    kb = kinds_of(rec, set(F1) | set(X9))
    bg = set().union(*(kb[w] for w in F1))
    added = {w: sorted(kb[w] - bg) for w in l3["separating"]}
    out["gl_gh"] = {"by_language": {
        "L2": {"stated": "T_gl1", "tie": l2["tie"], "search": "R4",
               "outcome": out["searches"].get("R4", {}).get("outcome")},
        "L3": {"stated": "T_gl2", "tie": l3["tie"], "separating": l3["separating"], "kinds_added": added,
               "outside_L2": {w: sorted(set(k) - K.L2) for w, k in added.items()}}},
        "asserted": None, "note": "reported per language; no single outcome is asserted (decision 19)"}
    return out


# ------------------------------------------------------------------------------------------------ N1: the static check

N1_BANNED = ("open", "eval", "exec", "compile", "__import__", "globals", "locals", "vars", "getattr", "setattr",
             "delattr", "input", "breakpoint", "importlib", "sys", "os", "builtins", "subprocess", "socket", "pathlib",
             "io", "json", "pickle", "inspect", "gc", "modules", "record", "retention", "derive", "separation",
             "fable_harness",
             # fix round 1, ruling 1: frame, generator, coroutine and traceback attributes, and what reaches them
             "linecache", "traceback", "ctypes", "marshal", "types", "weakref", "getmembers", "currentframe",
             "exc_info", "f_back", "f_locals", "f_globals", "f_builtins", "f_code", "f_trace", "tb_frame", "tb_next",
             "gi_frame", "gi_code", "gi_yieldfrom", "cr_frame", "cr_code", "cr_await", "ag_frame", "ag_code",
             "ag_await")
N1_DUNDER_OK = ("__init__", "__call__", "__slots__")
N1_PRIVATE_OK = ("_bits",)      # Differ's one slot


def static_check(source: str) -> list[str]:
    """N1: findings in the search's code (empty when it passes)."""
    out = []

    def dunder(name: str, what: str, line: int) -> None:
        if name.startswith("__") and name not in N1_DUNDER_OK:
            out.append(f"line {line}: {what} {name}")
        elif name.startswith("_") and not name.startswith("__") and name not in N1_PRIVATE_OK:
            out.append(f"line {line}: {what} {name} (private)")

    for node in ast.walk(ast.parse(source)):
        ln = getattr(node, "lineno", 0)
        if isinstance(node, ast.Import):
            out += [f"line {ln}: import {a.name}" for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.module != "__future__" or node.level:
                out.append(f"line {ln}: from {node.module} import")
        elif isinstance(node, ast.Name):
            if node.id in N1_BANNED:
                out.append(f"line {ln}: name {node.id}")
            dunder(node.id, "name", ln)
        elif isinstance(node, ast.Attribute):
            if node.attr in N1_BANNED:
                out.append(f"line {ln}: attribute {node.attr}")
            dunder(node.attr, "attribute", ln)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            dunder(node.name, "definition", ln)
        elif isinstance(node, ast.arg):
            dunder(node.arg, "argument", ln)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value in N1_BANNED:
            out.append(f"line {ln}: string {node.value!r}")
    return out


__all__ = ["build_record", "run_searches", "run_search", "run_replay", "report", "static_check", "guarded_run",
           "run_x008", "run_lang1b", "RefusedSearch", "searchable", "tie_of"]
