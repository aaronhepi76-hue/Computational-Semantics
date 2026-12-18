"""M8 fixture driver (semantics/spec/06_constructor_bridge/12_m8_parser_sheet_specification.md, section 4): files the
sheet, X008's statements and each reply in a record; parses each reply alone; runs every claim of every account in
every world of the pool; compiles and checks, on M1 (b)'s target, the accounts of a reply that have `update:` and
`transport:` lines; computes M5's relations and the comparisons (c1) to (c5); replays; writes the report.

A reply is given as (prefix, path, writer). The prefixes on file: R1 and R2 (the readers), REF (the reference
reply), TRIAL (the reader of the specification's own reply, ruling 8), CASE (the checker case). X is X008.

Fixture code for a test. Writer: the M8 build agent (LLM-assisted), 2026-12-18. It imports M2's, M3's, M4's and
M5's fixture code and X008's files read-only, and the package fable_constructor.
"""
from __future__ import annotations

import ast
import hashlib
import json
import os
import sys
from fractions import Fraction
from itertools import combinations
from typing import Any

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
X008 = os.path.join(FIX, "brought_in", "x008")
M1 = os.path.join(FIX, "m1")
M2 = os.path.join(FIX, "m2")
M3 = os.path.join(FIX, "m3")
M4 = os.path.join(FIX, "m4")
for p in (HERE, M4, M3, M2, M1, X008):
    if p not in sys.path:
        sys.path.insert(0, p)

import compile_m2 as CM  # noqa: E402
import lang1_m1 as L1  # noqa: E402
import lang1b as LB  # noqa: E402
import lang_m4 as L3  # noqa: E402
import m3_driver as M3D  # noqa: E402
import quotes_m8 as Q  # noqa: E402
import runner_m4 as RM  # noqa: E402
import runner_m8 as RN  # noqa: E402

from fable_constructor import derive, retention as R  # noqa: E402
from fable_constructor.cells import call_record, checker_provenance, effective, file_check, file_compile  # noqa: E402
from fable_constructor.derive import reads_of, world_status  # noqa: E402
from fable_constructor.record import Record, canonical, content_digest, file_sha256, input_payload  # noqa: E402
from fable_constructor.replay import replay  # noqa: E402

TAG = "inside_beta"   # stated by the M8 build agent for every model event (decision 12); not a judgment
DRIVER = os.path.abspath(__file__)
SHEET = os.path.join(HERE, "sheet.txt")
X_SRC = {"statements.l1": os.path.join(X008, "statements.l1"), "statements_b.l1": os.path.join(X008, "statements_b.l1")}
M2_SRC = os.path.join(M2, "accounts_m2.l2")
F1 = ["W0", "W1", "W2", "W3", "W4", "W5", "W6", "B1"]
X_WORLDS = F1
X_PROBLEMS = {"statements.l1": ["P1"], "statements_b.l1": ["P2"]}
X_ACCOUNTS = ["Gb", "Ob", "Cb"]
JOBS = ["W1", "W2", "W3", "W4", "W5", "Wc", "Wt"]     # ruling 6 (a): seven jobs; M5's 31 subsets read W1 to W5
SUBSET_JOBS = ["W1", "W2", "W3", "W4", "W5"]
PROBES = ["Wc", "Wt"]
CONFIGS = [("strengthened_v1", "pos"), ("strengthened_v1", "nopos"), ("strengthened_v2_assigned", "pos"),
           ("strengthened_v2_assigned", "nopos"), ("strengthened_v2_unassigned", "pos"),
           ("strengthened_v2_unassigned", "nopos")]
NEEDS_JUDGMENT = {"strengthened_v2_assigned"}
TOLERANCE = "1/1000000000"
PRED_TOL = 1e-12

W_M8 = {"name": "the M8 build agent", "as": "model"}
W_X008 = {"name": "X008 (build session 6)", "as": "model"}
W_TOL = {"name": "X009 (build session 7)", "as": "model"}
W_SCRIPT = {"name": "the M8 build agent's driver (m8_driver.py)", "as": "script"}
W_RUNNER = {"name": "runner_m8", "as": "runner"}
W_PARSER = {"name": "lang_m4.parse", "as": "script"}          # C6: the refusal's writer is the parse
W_COMPILE_REFUSAL = {"name": "compile_m2.compile_spec", "as": "script"}
W_JOBSET = {"name": "the M8 driver, filing the job set of M1 (b)'s target for one configuration", "as": "script"}
BOUNDARY_STATED_BY = "the M8 build agent, not the reader"


def reader_writer(n: int) -> dict:
    """Fix round 1 (review 2.5): the reader was sent the sheet as its one message, with what the client adds, which
    cannot be seen (replies/started_with.json); the name does not say "the sheet alone"."""
    return {"name": f"M8 reader {n}, a fresh agent started by the orchestrating session with the sheet as its one "
                    "message (replies/started_with.json)", "as": "model"}


WRITERS = {
    "R1": reader_writer(1), "R2": reader_writer(2),
    "REF": {"name": "the M8 build agent (reference_reply.txt), who holds the answer", "as": "model"},
    "TRIAL": {"name": "the reader of the M8 specification (audit), who had read its sections 1 and 2 and is no clean "
                      "reader (my_reply.txt)", "as": "model"},
    "CASE": {"name": "the M8 build agent (checker_case.txt)", "as": "model"},
    "CASES": {"name": "the M8 build agent (fixtures/m8/cases/, fix round 1)", "as": "model"},
}


def rel(path: str) -> str:
    return os.path.relpath(path, REPO)


def ref(name: str, path: str, data: tuple = (), **extra) -> dict:
    out = {"name": name, "file": rel(path), "sha256": file_sha256(path), **extra}
    if data:
        out["data_files"] = [{"file": rel(p), "sha256": file_sha256(p)} for p in data]
    return out


QUOTES = os.path.join(HERE, "quotes_m8.py")
UNITS = os.path.join(HERE, "units.json")
# Fix round 1, ruling 6: the quoting script cuts the statements text a statement is parsed from (decision 7), so it is
# a data file of the parser's ref; the quoting rule's own ref (the script, with units.json and the sheet) is named on
# each reply's source event and by the listing, so that M8's list can be derived again from the record.
PARSER = ref("lang_m4", os.path.join(M4, "lang_m4.py"), data=(os.path.join(M2, "lang_m2.py"), QUOTES, DRIVER),
             version=L3.PARSER_VERSION, over=getattr(L3.L2, "PARSER_VERSION", None))
QUOTING = ref("quotes_m8", QUOTES, data=(UNITS, SHEET))
RUNNER = ref("runner_m8", os.path.join(HERE, "runner_m8.py"),
             data=(os.path.join(M4, "runner_m4.py"), os.path.join(M1, "lang1_m1.py"), os.path.join(X008, "lang1b.py"),
                   os.path.join(X008, "lang1.py"), DRIVER),
             arithmetic="fractions (follows change, lang1b); binary64 (predicts next, runner_m4)")
COMPILE_M2 = ref("compile_m2", os.path.join(M2, "compile_m2.py"), data=(os.path.join(M2, "lang_m2.py"), DRIVER))


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ================================================================================================ parsing

def parse_reply(text: str) -> dict:
    """Decision 13: the statements text (decision 7) parsed by lang_m4 and resolved alone."""
    st, where, fences = Q.statements_text(text)
    bs = L3.parse(st)
    L3.resolve([("reply", bs)])
    return {"statements_text": st, "reply_lines": where, "fences": fences, "blocks": bs}


def parse_x() -> dict:
    srcs = [(k, L3.parse(open(X_SRC[k], encoding="utf-8").read())) for k in X_SRC]
    L3.resolve(srcs)
    return {k: {b.id: b for b in bs} for k, bs in srcs}


def own_refusals(b) -> list[dict]:
    """The refusals of a block's own text taken by itself (parse alone, no resolve)."""
    bs = [x for x in L3.parse(b.text) if x.kind != "?"]
    return [r.as_dict() for x in bs for r in x.refusals]


def refusal_origins(blocks: list) -> list[dict]:
    """Ruling 3: each refusal of each refused block, marked as the block's own or as following from a named refused
    block of the same reply; for a block whose refusals all follow, whether it parses taken by itself."""
    refused = {b.id: b for b in blocks if b.refusals and b.kind != "?"}
    parsed_ids = {b.id for b in blocks if not b.refusals and b.kind != "?"}
    fam_of = {}
    for b in blocks:
        if b.kind == "problem":
            for f, ws in (b.parsed.get("families") or {}).items():
                fam_of.setdefault(f, []).append(b)
    out = []
    for b in blocks:
        if not b.refusals:
            continue
        rows = []
        for r in b.refusals:
            d = r.as_dict()
            follows = None
            if r.code == "unresolved_reference":
                if b.kind == "problem":
                    names = [w for ws in (b.parsed.get("families") or {}).values() for w in ws]
                    follows = sorted({w for w in names if w in refused and w not in parsed_ids})
                elif b.kind == "account":
                    fams = [c["family"] for c in b.parsed.get("claims", [])]
                    follows = sorted({p.id for f in fams for p in fam_of.get(f, []) if p.id in refused})
            rows.append({**L3._plain(d), "follows_from": follows or None})
        all_follow = all(x["follows_from"] for x in rows)
        own = own_refusals(b) if b.kind != "?" else None
        out.append({"block": b.id, "kind": b.kind, "refusals": rows,
                    "own": [x for x in rows if not x["follows_from"]],
                    "following": [x for x in rows if x["follows_from"]],
                    "parses_by_itself": (not own) if all_follow and b.kind != "?" else None})
    return out


# ================================================================================================ filing

def _source(rec: Record, path: str, writer: dict, language: str, reads=(), **extra) -> dict:
    raw = open(path, "rb").read()
    return rec.append("source", writer, {"file": rel(path), "text": raw.decode("utf-8"), "sha256": file_sha256(path),
                                         "language": language, **extra}, reads=list(reads), boundary=TAG)


def _statement(rec: Record, b, writer: dict, src_ev: dict, reads: list[str]) -> dict:
    return rec.append("statement", writer, {
        "text": b.text, "language": b.reader, "parser": PARSER, "id": b.id, "name": b.name, "block_kind": b.kind,
        "content": L3._plain(L3._content(b)), "content_digest": L3.identity(b), "source": src_ev["digest"]},
        reads=[src_ev["digest"], *[r for r in reads if r != src_ev["digest"]]], boundary=TAG)   # 15, 3.4


def _refusal(rec: Record, b, src_ev: dict) -> dict:
    return rec.append("refusal", W_PARSER, {"block": b.id, "parser": PARSER, "reader": b.reader,
                                            "refusals": L3._plain([r.as_dict() for r in b.refusals])},
                      reads=[src_ev["digest"]])


KIND_ORDER = {"world": 0, "problem": 1, "account": 2}


def file_blocks(rec: Record, prefix: str, blocks: list, writer: dict, src_ev: dict, only: list[str] | None = None) -> dict:
    """Statements in the order worlds, problems, accounts (so that each reads what it names, filed before it), each
    group in the order of the text; refusals in the order of the text, after the statements. Returns table name ->
    event, and the refusal events."""
    S: dict[str, dict] = {}
    names = {}
    keep = [b for b in blocks if only is None or b.id in only]
    parsed = sorted([b for b in keep if not b.refusals and b.kind in KIND_ORDER],
                    key=lambda b: (KIND_ORDER[b.kind], keep.index(b)))
    for b in parsed:
        if b.kind == "world":
            reads = []
        elif b.kind == "problem":
            reads = [S[f"{prefix}.{w}"]["digest"] for ws in b.parsed["families"].values() for w in ws]
        else:
            fams = {c["family"] for c in b.parsed["claims"]}
            reads = [S[n]["digest"] for n, e in S.items() if e["payload"]["block_kind"] == "problem"
                     and fams & set(e["payload"]["content"]["families"])]
        name = f"{prefix}.{b.id}"
        S[name] = _statement(rec, b, writer, src_ev, list(dict.fromkeys(reads)))
        names[name] = b
    refs = [_refusal(rec, b, src_ev) for b in keep if b.refusals]
    return {"stmt": S, "refusals": refs, "blocks": names}


def build(path: str, replies: list[tuple[str, str]], checker_configs: list[tuple[str, str]] | None = None,
          progress=None) -> dict:
    """Decision 11. `replies` is [(prefix, path)]; `checker_configs` the configurations the checker route runs (all
    six by default; the nine run in every one named, a reply's accounts only in those that need no judgment)."""
    say = progress or (lambda *_: None)
    rec = Record(path)
    ev: dict[str, Any] = {"stmt": {}, "refusals": {}, "replies": {}, "cells": []}
    ev["sheet"] = _source(rec, SHEET, W_M8, "sheet")
    # X008's statements (decision 14)
    xb = parse_x()
    ev["x_src"] = {k: _source(rec, X_SRC[k], W_X008, "L1" if k == "statements.l1" else "L1b") for k in X_SRC}
    blocks_l1 = list(xb["statements.l1"].values())
    blocks_l1b = list(xb["statements_b.l1"].values())
    a = file_blocks(rec, "X", blocks_l1, W_X008, ev["x_src"]["statements.l1"], only=X_WORLDS + X_PROBLEMS["statements.l1"])
    ev["stmt"].update(a["stmt"])
    # Gb, Ob, Cb read P1 and P2 (both state F1); P2 reads the worlds of statements.l1
    for b in blocks_l1b:
        if b.id not in X_PROBLEMS["statements_b.l1"] + X_ACCOUNTS:
            continue
        if b.kind == "problem":
            reads = [ev["stmt"][f"X.{w}"]["digest"] for ws in b.parsed["families"].values() for w in ws]
        else:
            reads = [ev["stmt"]["X.P1"]["digest"], ev["stmt"]["X.P2"]["digest"]]
        ev["stmt"][f"X.{b.id}"] = _statement(rec, b, W_X008, ev["x_src"]["statements_b.l1"], reads)
    ev["x_blocks"] = {f"X.{b.id}": b for b in blocks_l1 + blocks_l1b}
    # the runner inputs
    ev["runner"] = rec.append("input", W_SCRIPT, input_payload("runner", RUNNER), boundary=TAG)
    ev["tolerance"] = rec.append("input", W_TOL, input_payload("tolerance", TOLERANCE), boundary=TAG)
    # each reply
    for prefix, rpath in replies:
        say(f"filing {prefix}")
        text = open(rpath, encoding="utf-8").read()
        pr = parse_reply(text)
        src = _source(rec, rpath, WRITERS[prefix], "reply", reads=[ev["sheet"]["digest"]],
                      boundary_stated_by=BOUNDARY_STATED_BY, table_prefix=prefix, quoting=QUOTING)
        f = file_blocks(rec, prefix, pr["blocks"], WRITERS[prefix], src)
        ev["stmt"].update(f["stmt"])
        ev["replies"][prefix] = {"path": rpath, "text": text, "source": src, "parse": pr, "stmt": list(f["stmt"]),
                                 "refusals": f["refusals"], "blocks": f["blocks"]}
    # the pool (decision 15)
    pool_worlds = [n for n in ev["stmt"] if ev["stmt"][n]["payload"]["block_kind"] == "world"]
    pool_accounts = [n for n in ev["stmt"] if ev["stmt"][n]["payload"]["block_kind"] == "account"]
    ev["pool_worlds"], ev["pool_accounts"] = pool_worlds, pool_accounts
    say(f"runner: {len(pool_accounts)} accounts x {len(pool_worlds)} worlds")
    for an in pool_accounts:
        acc = ev["stmt"][an]
        for i, _c in enumerate(acc["payload"]["content"]["claims"]):
            for wn in pool_worlds:
                ev["cells"].append(file_cell(rec, ev, an, i, wn))
    # the checker route (decision 18, ruling 6)
    ev["checker"] = checker_route(rec, ev, CONFIGS if checker_configs is None else checker_configs, say)
    return {"rec": rec, "ev": ev}


def file_cell(rec: Record, ev: dict, an: str, i: int, wn: str) -> dict:
    a, w = ev["stmt"][an], ev["stmt"][wn]
    out = RN.run_cell(w["payload"]["text"], w["payload"]["content"], a["payload"]["content"], i, TOLERANCE)
    claim = {"index": i, **a["payload"]["content"]["claims"][i]}
    return rec.append("runner_cell", W_RUNNER, {
        "account": an, "claim": claim, "world": wn, "runner": RUNNER, "runner_part": out["runner_part"],
        "args": {"account": an, "claim_index": i, "world": wn, "scope": "pool"}, **RN._plain(out["result"])},
        reads=[w["digest"], a["digest"], ev["runner"]["digest"], ev["tolerance"]["digest"]])


# ================================================================================================ the checker route

M2_INPUTS = M3D.M2_INPUTS
NINE_NAME = M3D.M1_NAME          # the nine's ids in accounts_m2.l2 -> M1's variant names (Gu -> G)


def has_route(content: dict) -> bool:
    return content.get("update") is not None and content.get("transport") is not None


def compile_id(table_name: str) -> str:
    """Ruling 6 (c): a reply's account is compiled under `<prefix>_<id>` (candidate `cand_<prefix>_<id>`, prefix
    `<prefix>_<id>_`), so that no two filed candidates share a name."""
    return table_name.replace(".", "_")


def _spec(args: dict, rec: Record, evs: list[dict], js_evs: list[dict]) -> tuple[dict, str]:
    """M2's compile of one cell (as m3_driver._m2_spec), the account's compile id and the configuration read from the
    compile's arguments, the judgment from the restatement_judgment input where the configuration needs one."""
    acc = next(e for e in evs if e["kind"] == "statement" and e["payload"]["block_kind"] == "account")
    role = {e["payload"]["role"]: e["payload"]["value"] for e in evs if e["kind"] == "input"}
    js_role = {e["payload"]["role"]: e["payload"]["value"] for e in js_evs if e["kind"] == "input"}
    fam = js_role["job_family"]
    base_world = M3D.world_of_content(rec.get(fam["base"])["payload"]["content"])
    worlds = {w["id"]: M3D.world_of_content(rec.get(w["statement"])["payload"]["content"]) for w in fam["worlds"]}
    CM.same_locus(base_world, worlds)
    states = {w: CM.state(v) for w, v in worlds.items()}
    cid = args["account"]
    mode, assigned = role["run"][args["run"]]
    judgment = role.get("restatement_judgment") if assigned else None
    prefix = role["prefixes"][cid]
    spec = CM.compile_spec(M3D.L2.read_update(role["target"]["update"])[0], cid, acc["payload"]["content"], prefix,
                           mode, assigned, judgment, acc["boundary"], base_world, CM.state(base_world), states,
                           args["bound"], args["job"], js_role["scope_exclusion"])
    return spec, prefix


def recompile(args: dict, rec: Record, ev: dict) -> dict:
    evs = [rec.get(r) for r in ev["reads"]]
    js = next(e for e in evs if e["kind"] == "job_set")
    return _spec(args, rec, evs, [rec.get(r) for r in js["reads"]])[0]


def content_key(content: dict) -> str:
    """(c1): the canonical JSON of the parsed content, every claim's family id replaced by `*`."""
    c = json.loads(json.dumps(content))
    for cl in c.get("claims", []):
        cl["family"] = "*"
    return canonical(c).decode("ascii")


def expression_key(content: dict) -> str:
    """(c1b) as it now stands (fix round 1, ruling 1): the set of the account's distinct (kind, expression) entries,
    one per distinct quantity however many claims state it, with the replicator and the span; nothing else."""
    entries = sorted({canonical({"kind": cl["kind"], "expression": content["quantities"][cl["q"]]}).decode("ascii")
                      for cl in content.get("claims", [])})
    return canonical({"entries": entries, "replicator": content.get("replicator"),
                      "span": content.get("span")}).decode("ascii")


def expression_key_first(content: dict) -> str:
    """(c1b) as first written (B6, stage 2): the claims' kinds with their quantities' expressions, one per claim in the
    order of the claims, the replicator and the span."""
    claims = [{"kind": cl["kind"], "expression": content["quantities"][cl["q"]]} for cl in content.get("claims", [])]
    return canonical({"claims": claims, "replicator": content.get("replicator"), "span": content.get("span")}).decode("ascii")


def checker_route(rec: Record, ev: dict, configs: list[tuple[str, str]], say) -> dict:
    out: dict[str, Any] = {"run": False, "reply_accounts_with_route": [], "compile_refusals": [], "duplicates": {},
                           "configurations": {}, "checks": []}
    cands = [n for n in ev["pool_accounts"] if not n.startswith("X.") and has_route(ev["stmt"][n]["payload"]["content"])]
    out["reply_accounts_with_route"] = cands
    if not cands:
        out["why_not"] = "no account of a reply has update: and transport: lines"
        return out
    # the nine and the probe worlds, from accounts_m2.l2 (with statements.l1 for the worlds and F1)
    src_m2 = _source(rec, M2_SRC, {"name": "the M2 build agent (accounts_m2.l2)", "as": "model"}, "L2")
    srcs = [(k, L3.parse(open(X_SRC[k], encoding="utf-8").read())) for k in X_SRC] + \
           [("accounts_m2.l2", L3.parse(open(M2_SRC, encoding="utf-8").read()))]
    L3.resolve(srcs)
    m2 = {b.id: b for b in srcs[-1][1] if not b.refusals}
    st = M2_INPUTS["statements"]
    S = ev["stmt"]
    for w in ("Wc", "Wt"):
        S[f"M2.{w}"] = _statement(rec, m2[w], M3D.W(st["worlds_Wc_Wt"]["writer"]), src_m2, [])
    S["M2.P1t"] = _statement(rec, m2["P1t"], M3D.W(M2_INPUTS["job_family"]["writer"]), src_m2,
                             [S[f"X.{w}"]["digest"] for w in SUBSET_JOBS] + [S["M2.Wc"]["digest"], S["M2.Wt"]["digest"]])
    nine = [b.id for b in srcs[-1][1] if b.kind == "account" and not b.refusals]
    for a in nine:
        S[f"M2.{a}"] = _statement(rec, m2[a], M3D.W(st["Gu"]["writer"] if a == "Gu" else st["O_variants"]["writer"]),
                                  src_m2, [S["X.P1"]["digest"], S["X.P2"]["digest"]])
    jobw = {w: S[f"X.{w}"] if w in SUBSET_JOBS else S[f"M2.{w}"] for w in JOBS}

    def inp(role, value, writer, reads=()):
        return rec.append("input", M3D.W(writer) if isinstance(writer, str) else writer, input_payload(role, value),
                          reads=list(reads), boundary=TAG)

    I = {}
    I["base"] = inp("base_world", {"id": "W0", "statement": S["X.W0"]["digest"]}, M2_INPUTS["base_world"]["writer"],
                    [S["X.W0"]["digest"]])
    I["job_family"] = inp("job_family", {"problem": "P1t", "family": M2_INPUTS["job_family"]["family"],
                                         "base": S["X.W0"]["digest"],
                                         "worlds": [{"id": w, "statement": jobw[w]["digest"]} for w in JOBS]},
                          M2_INPUTS["job_family"]["writer"], [S["M2.P1t"]["digest"], S["X.W0"]["digest"]] +
                          [jobw[w]["digest"] for w in JOBS])
    I["target"] = inp("target", M3D.M2_TARGET_UPDATE_INPUT, M2_INPUTS["target"]["writer"])
    nine_key = {content_key(S[f"M2.{a}"]["payload"]["content"]): a for a in nine}
    members_cid = {a: a for a in nine}          # compile id -> table name
    reply_members = []
    for n in cands:
        k = content_key(S[n]["payload"]["content"])
        if k in nine_key:
            out["duplicates"][n] = NINE_NAME[nine_key[k]]
            continue
        reply_members.append(n)
    prefixes = {k: v for k, v in M2_INPUTS["prefixes"].items() if k not in ("writer", "acceptor")}
    prefixes.update({compile_id(n): compile_id(n) + "_" for n in reply_members})
    I["prefixes"] = inp("prefixes", prefixes, f"{M2_INPUTS['prefixes']['writer']}; the readers' by ruling 6 (c), "
                        "stated by the M8 build agent")
    I["runs"] = inp("run", M2_INPUTS["runs"]["values"], M2_INPUTS["runs"]["writer"])
    I["bounds"] = inp("bound_setting", {"values": M2_INPUTS["bound_settings"]["values"]}, M2_INPUTS["bound_settings"]["writer"])
    I["exclusion"] = inp("scope_exclusion", M3D.INPUTS["scope_exclusions"], M3D.INPUTS["scope_exclusions"]["writer"])
    I["query"] = inp("query", CM.QUERY, "the M2 specification, section 2.9 (compile_m2.QUERY)")
    I["provenance"] = inp("contract_provenance", "declared", "the M2 specification, section 2.9 (compile_m2.question)")
    j = M3D.INPUTS["restatement_judgment"]
    I["judgment"] = inp("restatement_judgment", {"judgment": j["judgment"], "stated_by": j["stated_by"],
                                                 "statement": j["statement"]}, j["stated_by"])
    common = [I["target"]["digest"], I["prefixes"]["digest"], I["runs"]["digest"], I["bounds"]["digest"]]
    js_reads = [I["job_family"]["digest"], I["exclusion"]["digest"], I["query"]["digest"], I["provenance"]["digest"],
                I["bounds"]["digest"], I["runs"]["digest"]]
    # compile refusals: each reply account tried once (strengthened_v1, pos, W1) before any job set is filed
    compiled = []
    for n in reply_members:
        try:
            _spec({"account": compile_id(n), "run": "strengthened_v1", "bound": "pos", "job": "W1"}, rec,
                  [S[n], *[rec.get(d) for d in common]], [rec.get(d) for d in js_reads])
            compiled.append(n)
        except CM.CompileRefusal as e:
            r = rec.append("refusal", W_COMPILE_REFUSAL, {"block": S[n]["payload"]["id"], "account": n,
                                                          "compiler": COMPILE_M2, "code": e.code, "reason": e.reason,
                                                          "refuses": "compile"},     # 15, 3.2: the kind it refuses
                           reads=[S[n]["digest"], *common])
            out["compile_refusals"].append({"account": n, "code": e.code, "reason": e.reason, "event": r["digest"]})
    out["compiled"] = compiled
    if not compiled:
        out["why_not"] = "no account of a reply that has update: and transport: lines compiles"
        return out
    out["run"] = True
    fam_all = inp("family", {"members": [{"name": NINE_NAME[a], "event": S[f"M2.{a}"]["digest"]} for a in nine] +
                             [{"name": n, "event": S[n]["digest"]} for n in compiled]},
                  "the M8 build agent: the nine of accounts_m2.l2 and the replies' compiled accounts (decision 18)",
                  [S[f"M2.{a}"]["digest"] for a in nine] + [S[n]["digest"] for n in compiled])
    fam_nine = inp("family", {"members": [{"name": NINE_NAME[a], "event": S[f"M2.{a}"]["digest"]} for a in nine]},
                   "the M8 build agent: the nine of accounts_m2.l2, for the configurations that need a judgment "
                   "(ruling 6 (b))", [S[f"M2.{a}"]["digest"] for a in nine])
    out["families"] = {"all": fam_all["digest"], "nine": fam_nine["digest"]}
    checker = checker_provenance(REPO)
    for run, bound in configs:
        cfg = f"{run}/{bound}"
        say(f"checker: {cfg}")
        members = [(a, f"M2.{a}", NINE_NAME[a]) for a in nine]
        if run not in NEEDS_JUDGMENT:
            members += [(compile_id(n), n, n) for n in compiled]
        fam = fam_nine if run in NEEDS_JUDGMENT else fam_all
        first = [S["M2.Gu"], *[rec.get(d) for d in common]] + ([I["judgment"]] if run in NEEDS_JUDGMENT else [])
        probe = {jb: _spec({"account": "Gu", "run": run, "bound": bound, "job": jb}, rec, first,
                           [rec.get(d) for d in js_reads])[0] for jb in JOBS}
        js = rec.append("job_set", W_JOBSET, {"form": "one_target",
                                              "target_content_digest": content_digest("target", probe[JOBS[0]]["target_org"]),
                                              "jobs": [{"job": jb, "question": probe[jb]["question"]} for jb in JOBS]},
                        reads=js_reads)
        checks = []
        for cid, sname, tname in members:
            for jb in JOBS:
                args = {"account": cid, "run": run, "bound": bound, "job": jb}
                reads = [js["digest"], S[sname]["digest"], *common] + ([I["judgment"]["digest"]] if run in NEEDS_JUDGMENT else [])
                spec, prefix = _spec(args, rec, [rec.get(d) for d in reads], [rec.get(d) for d in js["reads"]])
                comp = file_compile(rec, spec, COMPILE_M2, args, reads,
                                    update_component={"target": "Gen", "candidate": prefix + "Gen", "prefix": prefix})
                call = call_record(comp["payload"]["loader_record"]["loaded"]["indices"], indices_passed=True)
                judgment = None
                if run in NEEDS_JUDGMENT:
                    judgment = {"judgment": j["judgment"], "stated_by": j["stated_by"], "script_stated": True}
                checks.append((tname, file_check(rec, comp, call, checker, reads_extra=[fam["digest"]], judgment=judgment,
                                                 form="one_target", label={"variant": tname, "job": jb, "run": run,
                                                                           "bound": bound})))
        out["configurations"][cfg] = {"job_set": js["digest"], "family": fam["digest"],
                                      "members": [t for _c, _s, t in members], "checks": [c["digest"] for _t, c in checks],
                                      "names": {c["digest"]: t for t, c in checks}}
    return out


def checker_cells(rec: Record, cfg: dict) -> list[dict]:
    """retention.checker_cells_of, with each variant named by its table name (ruling 6 (c)): the statement id the
    package reads is not unique across replies."""
    checks = [rec.get(d) for d in cfg["checks"]]
    cells = R.checker_cells_of(rec, checks)
    for c in cells:
        c["variant"] = cfg["names"][c["event"]]
    return cells


def checker_relations(rec: Record, ev: dict, subsets: list[list[str]]) -> dict:
    """Decision 20: per configuration, over M1's 31 subsets with Wc and Wt as probe jobs: the whole family, the nine
    alone, and each reply's compiled accounts alone."""
    out = {}
    ch = ev["checker"]
    for cfg, c in ch.get("configurations", {}).items():
        cells = checker_cells(rec, c)
        nine = [NINE_NAME[a] for a in NINE_NAME]
        groups = {"family": c["members"], "nine": [m for m in c["members"] if m in nine]}
        for prefix in sorted({m.split(".")[0] for m in c["members"] if "." in m}):
            groups[prefix] = [m for m in c["members"] if m.startswith(prefix + ".")]
        out[cfg] = {g: R.checker_relation(R.restrict(cells, ms), ms, SUBSET_JOBS, subsets, probe_jobs=PROBES)
                    for g, ms in groups.items() if ms}
        out[cfg]["_cells"] = {f"{x['variant']}/{x['job']}": {"status": (x["result"] or {}).get("status"),
                                                             "rerun": (x["rerun"] or {}).get("status") if x["rerun"] else None,
                                                             "effective": effective(x["result"], x["rerun"])["status"]}
                              for x in cells}
    return out


# ================================================================================================ M5's runner relation

def plain_cells(rec: Record, ev: dict) -> tuple[list[dict], list[dict]]:
    """Decisions 17 and 19: the pool cells as M5's plain table; `unevaluable` enters as `not applicable`, listed."""
    cells = R.runner_cells_of(rec, ev["cells"])
    mapped = []
    for c in cells:
        if c["verdict"] == "unevaluable":
            mapped.append({"account": c["account"], "world": c["world"], "claim": c["claim"], "event": c["event"]})
            c["verdict"] = "not applicable"
    return cells, mapped


def family_worlds(ev: dict, prefix: str) -> dict[str, list[str]]:
    """The families the parsed problems of a source state, as table names."""
    out = {}
    for n, e in ev["stmt"].items():
        if n.startswith(prefix + ".") and e["payload"]["block_kind"] == "problem":
            for f, ws in e["payload"]["content"]["families"].items():
                out.setdefault(f, [f"{prefix}.{w}" for w in ws])
    return out


def _dedupe(lists: list[list[str]]) -> list[list[str]]:
    seen, out = set(), []
    for s in lists:
        t = tuple(s)
        if s and t not in seen:
            seen.add(t)
            out.append(list(s))
    return out


AS_WRITTEN_RULES = {
    "entered": "decision 19 as built: a claim whose family does not hold the world enters that world as not applicable",
    "left_out": "added in fix round 1 (ruling 2), after the result under decision 19 was seen: a claim whose family does "
                "not hold the world is left out of that world's verdicts; an account none of whose claims names a family "
                "holding the world is not comparable there",
}


AS_WRITTEN_NOTE = ("Each as-written table is given under both rules, and neither is the answer (which rule an as-written "
                   "table should use is the owner's choice, specification section 9). Under the first rule, reading (i) "
                   "is 'not comparable' in every world for any account whose claims are over separate families: in each "
                   "world all but the claims whose family holds it enter as not applicable, which reading (i) makes not "
                   "comparable.")


def relation_left_out(cells: list[dict], accounts: list[str], worlds: list[str], subsets: list[list[str]],
                      fams: dict[str, list[str]]) -> dict:
    """Fix round 1, ruling 2: the as-written relation with each world's verdicts taken from the claims whose family
    holds the world, by retention.world_state and retention.set_state, in the shape runner_relation gives (its check
    of one cell per claim in every world does not apply: a claim has verdicts only in its family's worlds)."""
    by: dict[tuple[str, str], list[dict]] = {}
    for c in cells:
        if c["world"] in fams.get(json.loads(c["claim"])["family"], []):
            by.setdefault((c["account"], c["world"]), []).append(c)
    out: dict[str, Any] = {"accounts": list(accounts), "worlds": list(worlds), "readings": {}}
    for rd in R.READINGS:
        per = {a: {w: (R.world_state([c["verdict"] for c in by[(a, w)]], rd) if (a, w) in by else "not comparable")
                   for w in worlds} for a in accounts}

        def entered(a: str, w: str) -> list[dict]:
            cs = by.get((a, w), [])
            return cs if rd == "i" else [c for c in cs if c["verdict"] in ("holds", "fails")]
        marked = {t: {(a, w): all((c.get("marks") or {}).get(t) for c in entered(a, w)) for a in accounts for w in worlds}
                  for t in R.ORIGIN_READINGS}
        sep = {f"{a}|{b}": [w for w in worlds if {per[a][w], per[b][w]} == {"holds", "fails"}]
               for a, b in combinations(accounts, 2)}
        orders = {}
        for o in R.ORDERS:
            rows = []
            for S in subsets:
                st = {a: R.set_state([per[a][w] for w in S], o) for a in accounts}
                rows.append({"S": list(S), "kept": [a for a in accounts if st[a] == "kept"],
                             "out": [a for a in accounts if st[a] == "out"],
                             "not_comparable": [a for a in accounts if st[a] == "not_comparable"],
                             "nc_worlds": {a: [w for w in S if per[a][w] == "not comparable"] for a in accounts},
                             "failed_worlds": {a: [w for w in S if per[a][w] == "fails"] for a in accounts},
                             "kept_on_marked_cells_only": {t: [a for a in accounts if st[a] == "kept" and
                                                               all(marked[t][(a, w)] for w in S)]
                                                           for t in R.ORIGIN_READINGS}})
            orders[o] = {"rows": rows}
        out["readings"][rd] = {"per_world": per, "separating": sep, "orders": orders}
    return out


def runner_tables(rec: Record, ev: dict, m1_runner_lists: list[list[str]]) -> dict:
    cells, mapped = plain_cells(rec, ev)
    out: dict[str, Any] = {"unevaluable_as_not_applicable": mapped, "tables": {}, "as_written_rules": AS_WRITTEN_RULES,
                           "as_written_note": AS_WRITTEN_NOTE}
    prefixes = list(ev["replies"])
    # as written, one per reply
    for p in prefixes:
        accs = [n for n in ev["pool_accounts"] if n.startswith(p + ".")]
        ws = [n for n in ev["pool_worlds"] if n.startswith(p + ".")]
        if not accs or not ws:
            out["tables"][f"as written {p}"] = {"not_made": f"the reply has {len(accs)} parsed accounts and "
                                                             f"{len(ws)} parsed worlds"}
            continue
        fams = family_worlds(ev, p)
        tc = []
        for c in cells:
            if c["account"] in accs and c["world"] in ws:
                fam = json.loads(c["claim"])["family"]
                c2 = dict(c)
                if c["world"] not in fams.get(fam, []):
                    c2["verdict"] = "not applicable"
                tc.append(c2)
        subsets = _dedupe([[w] for w in ws] + [f for f in fams.values()] + [ws])
        out["tables"][f"as written {p}"] = {"subsets": subsets, "rule": AS_WRITTEN_RULES["entered"],
                                            **R.runner_relation(tc, accs, ws, subsets)}
        own = [c for c in cells if c["account"] in accs and c["world"] in ws]
        out["tables"][f"as written {p}, out-of-family claims left out"] = {
            "subsets": subsets, "rule": AS_WRITTEN_RULES["left_out"], **relation_left_out(own, accs, ws, subsets, fams)}
    # X on F1
    xw = [f"X.{w}" for w in F1]
    xa = [f"X.{a}" for a in X_ACCOUNTS]
    xs = [[f"X.{w}" for w in s] for s in m1_runner_lists]
    out["tables"]["X on F1"] = {"subsets": xs, "subsets_from": "M1's runner lists",
                                **R.runner_relation([c for c in cells if c["account"] in xa and c["world"] in xw], xa, xw, xs)}
    # the pool
    subsets = [[w] for w in ev["pool_worlds"]] + [xw]
    for p in prefixes:
        subsets.append([n for n in ev["pool_worlds"] if n.startswith(p + ".")])
        subsets += list(family_worlds(ev, p).values())
    subsets.append(list(ev["pool_worlds"]))
    subsets = _dedupe(subsets)
    out["tables"]["pool"] = {"subsets": subsets, **R.runner_relation(cells, ev["pool_accounts"], ev["pool_worlds"], subsets)}
    return out


def counts(table: dict, account: str) -> dict:
    """Kept/out/not comparable over a table's subsets, per reading and order."""
    out = {}
    for rd, r in table["readings"].items():
        for o, x in r["orders"].items():
            rows = x["rows"]
            out[f"{rd}/{o}"] = [sum(account in row[k] for row in rows) for k in ("kept", "out", "not_comparable")]
    return out


# ================================================================================================ comparisons

def _x_world(ev: dict, w: str) -> dict:
    return RN.l1_world(ev["stmt"][f"X.{w}"]["payload"]["text"])


def f1_states(ev: dict) -> dict[str, list[dict]]:
    """(c2): the states of X008's runs of W0 to W6 as lang1b's check steps them (B3)."""
    out = {}
    for w in F1[:-1]:
        world = _x_world(ev, w)
        p = L1.start_shares(world)
        sts = []
        for _t in range(world["run"]):
            sts.append(p)
            st = L1.step_copying(world, p)
            p = {a: v.limit_denominator(L1.LIM) for a, v in st["next"].items()}
        out[w] = sts
    return out


def follows_values(ev: dict, q: str, states: dict) -> dict:
    tree = ast.parse(q, mode="eval")
    vals = {}
    for w, sts in states.items():
        world = _x_world(ev, w)
        row = []
        for p in sts:
            for R_ in world["alleles"]:
                if p[R_] == 0:
                    continue
                try:
                    v = LB.evaluate(tree, world, p, R_)
                    row.append(str(Fraction(v)))
                except ZeroDivisionError:
                    row.append("undefined")
                except Exception as e:  # noqa: BLE001 -- a quantity lang1b's evaluator cannot read
                    return {"not_compared": f"{type(e).__name__}: {e}"}
        vals[w] = row
    return vals


def _sign(v: str) -> str:
    if v == "undefined":
        return v
    d = Fraction(v) - 1
    return "+" if d > 0 else ("-" if d < 0 else "0")


def predicts_values(ev: dict, content: dict, ci: int) -> dict:
    rep = content.get("replicator") or {}
    if rep.get("form") != "locus" or rep.get("loci") != ["A"]:
        return {"not_compared": "the replicator is not locus A"}
    q = content["quantities"][content["claims"][ci]["q"]]
    tree = ast.parse(q, mode="eval")
    vals = {}
    for w in F1[:-1]:
        world = RM.World(ev["stmt"][f"X.{w}"]["payload"]["content"])
        grain = RM.Grain(world, rep)
        xs, _ = world.trajectory()
        row = []
        for x in xs:
            try:
                y = RM.predict(grain, tree, x, 1)
                row.append([y[u] for u in grain.units])
            except RM.Unevaluable:
                row.append("unevaluable")
        vals[w] = row
    return vals


def _close(a, b) -> bool:
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_close(x, y) for x, y in zip(a, b))
    if isinstance(a, float) and isinstance(b, float):
        return abs(a - b) <= PRED_TOL
    return a == b


def profiles(ev: dict) -> dict[str, list[dict]]:
    """(c2) per account: per claim, its kind and its values on F1's states (or why it is not compared)."""
    states = f1_states(ev)
    cache: dict = {}
    out = {}
    for n in ev["pool_accounts"]:
        c = ev["stmt"][n]["payload"]["content"]
        prof = []
        for i, cl in enumerate(c["claims"]):
            if cl["kind"] == "follows":
                q = c["quantities"][cl["q"]]
                if q not in cache:
                    cache[q] = follows_values(ev, q, states)
                prof.append({"kind": "follows", "values": cache[q]})
            else:
                prof.append({"kind": "predicts", "values": predicts_values(ev, c, i)})
        out[n] = prof
    return out


def claim_agree(x: dict, y: dict, how: str) -> bool:
    """Two claims' quantities agree in value (or in sign): of one kind, both compared, and every value equal (a
    prediction within 1e-12; predictions are not compared by sign)."""
    if x["kind"] != y["kind"] or "not_compared" in x["values"] or "not_compared" in y["values"]:
        return False
    if x["kind"] == "follows":
        if how == "value":
            return x["values"] == y["values"]
        return {w: [_sign(v) for v in vs] for w, vs in x["values"].items()} == \
            {w: [_sign(v) for v in vs] for w, vs in y["values"].items()}
    return how == "value" and _close(x["values"], y["values"])


def agree(pa: list[dict], pb: list[dict], how: str) -> bool:
    """Two accounts agree in value (or in sign) when every claim of each agrees with some claim of the other (stage 2,
    part 2: a claim stated once per family is the same quantity stated again, so the number of claims does not
    count); a claim not compared agrees with nothing."""
    if not pa or not pb:
        return False
    return all(any(claim_agree(x, y, how) for y in pb) for x in pa) and \
        all(any(claim_agree(x, y, how) for x in pa) for y in pb)


def agree_first(pa: list[dict], pb: list[dict], how: str) -> bool:
    """(c2) as first written (acc311d): as many claims, the i-th of one kind, and every claim's values agree."""
    if len(pa) != len(pb) or not pa:
        return False
    return all(claim_agree(x, y, how) for x, y in zip(pa, pb))


RULES = {
    "c1b expressions": "as it now stands: the set of the account's distinct (kind, expression) entries, with the "
                       "replicator and the span (fix round 1, ruling 1)",
    "c1b expressions, first rule": "as first written: one entry per claim, in the order of the claims",
    "c2 value": "as it now stands: every claim of each account agrees with some claim of the other (stage 2, part 2, "
                "written after the replies had been read)",
    "c2 value, first rule": "as first written: as many claims, the i-th of one kind, every claim's values agreeing",
    "c2 sign": "as c2 value, by sign", "c2 sign, first rule": "as c2 value, first rule, by sign",
}


def classes(accs: list[str], f) -> list[list[str]]:
    """The classes a comparison gives over the pool's accounts: the accounts joined by the relation, directly or
    through others (each relation of decision 21 is an equality, so a class is the accounts that match each other)."""
    parent = {a: a for a in accs}

    def root(a):
        while parent[a] != a:
            a = parent[a]
        return a
    for a, b in combinations(accs, 2):
        if f(a, b):
            parent[root(b)] = root(a)
    out: dict[str, list[str]] = {}
    for a in accs:
        out.setdefault(root(a), []).append(a)
    return list(out.values())


def comparisons(ev: dict, pool_table: dict, listings: dict) -> dict:
    """Decision 21: (c1), (c1b), (c2) in value and in sign, (c3) on the pool under both readings, (c4) for each pair
    of sets, (c5) units. (c1b) and (c2) under both rules (fix round 1, ruling 1)."""
    S = ev["stmt"]
    accs = ev["pool_accounts"]
    ck = {n: content_key(S[n]["payload"]["content"]) for n in accs}
    ek = {n: expression_key(S[n]["payload"]["content"]) for n in accs}
    ek1 = {n: expression_key_first(S[n]["payload"]["content"]) for n in accs}
    prof = profiles(ev)
    per = {rd: pool_table["readings"][rd]["per_world"] for rd in R.READINGS}
    behave = {n: canonical({rd: per[rd][n] for rd in R.READINGS}).decode("ascii") for n in accs}
    rel_ = {
        "c1 content key": lambda a, b: ck[a] == ck[b],
        "c1b expressions": lambda a, b: ek[a] == ek[b],
        "c1b expressions, first rule": lambda a, b: ek1[a] == ek1[b],
        "c2 value": lambda a, b: agree(prof[a], prof[b], "value"),
        "c2 value, first rule": lambda a, b: agree_first(prof[a], prof[b], "value"),
        "c2 sign": lambda a, b: agree(prof[a], prof[b], "sign"),
        "c2 sign, first rule": lambda a, b: agree_first(prof[a], prof[b], "sign"),
        "c3 behave alike": lambda a, b: behave[a] == behave[b],
    }
    sets = {p: [n for n in accs if n.startswith(p + ".")] for p in list(ev["replies"]) + ["X"]}
    pairs = [(a, b) for a, b in combinations(list(ev["replies"]), 2)] + [(p, "X") for p in ev["replies"]]
    c4 = {}
    for a, b in pairs:
        row = {}
        for name, f in rel_.items():
            row[name] = {f"{a} unmatched": [x for x in sets[a] if not any(f(x, y) for y in sets[b])],
                         f"{b} unmatched": [y for y in sets[b] if not any(f(x, y) for x in sets[a])]}
        c4[f"{a}|{b}"] = row
    x_rows = {}
    for n in accs:
        if n.startswith("X."):
            continue
        x_rows[n] = {name: [x for x in sets["X"] if f(n, x)] for name, f in rel_.items()}
    unit_ids = [u["id"] for u in Q.sheet_texts()[1]]
    c5 = {p: {r: [u for u in unit_ids if u not in listings[p]["unquoted_units"][r]] for r in Q.READINGS}
          for p in listings}
    if len(listings) >= 2:
        ps = list(listings)
        for a, b in combinations(ps, 2):
            c5[f"{a}&{b}"] = {r: [u for u in c5[a][r] if u in c5[b][r]] for r in Q.READINGS}
    return {"content_keys": ck, "expression_keys": ek, "expression_keys_first_rule": ek1, "rules": RULES,
            "classes": {name: classes(accs, f) for name, f in rel_.items()},
            "against_X": x_rows, "c4": c4, "c5_units_quoted": c5,
            "profiles_not_compared": {n: [i for i, p in enumerate(prof[n]) if "not_compared" in p["values"]]
                                      for n in accs if any("not_compared" in p["values"] for p in prof[n])}}


# ================================================================================================ replay

def _stmt_of(rec: Record, cell: dict, kind: str) -> dict:
    ss = [e for e in reads_of(rec, cell, "statement") if e["payload"]["block_kind"] == kind]
    assert len(ss) == 1, f"event {cell['seq']} reads {len(ss)} {kind} statements"
    return ss[0]


def runner_from_record(args: dict, rec: Record, cell: dict) -> dict:
    """What replay calls: world, account and tolerance taken from the events the cell reads."""
    w = _stmt_of(rec, cell, "world")["payload"]
    a = _stmt_of(rec, cell, "account")["payload"]
    tol = reads_of(rec, cell, "input", "tolerance")[0]["payload"]["value"]
    out = RN.run_cell(w["text"], w["content"], a["content"], args["claim_index"], tol)
    return {**RN._plain(out["result"]), "runner_part": out["runner_part"]}


def parse_identity(text: str) -> str:
    bs = [b for b in L3.parse(text) if b.kind != "?"]
    return L3.identity(bs[0]) if len(bs) == 1 else "not one block"


def run_replay(rec: Record) -> dict:
    """Decision 23: statements, compiles and runner cells (checks are left out: a checker call's first result is not
    stable on this machine; their cells are read through one re-run as filed)."""
    rev, _results = replay(rec, REPO, parsers={"lang_m4": parse_identity}, runners={"runner_m8": runner_from_record},
                           recompilers={"compile_m2": recompile}, only=lambda e: e["kind"] != "check",
                           left_out_kinds={"checks": "decision 23: a checker call's first result is not stable on this "
                                                     "machine; the checks' cells are read through one re-run as filed"})
    return {"event": rev["digest"], "summary": rev["payload"]["summary"], "is_replay": rev["payload"]["is_replay"],
            "left_out_kinds": rev["payload"]["left_out"].get("kinds", {}),
            "not_same": [r for k in ("statements", "compiles", "runner_cells", "derived") for r in rev["payload"][k]
                         if r["outcome"] != "same"]}


# ================================================================================================ from a stored record

def ev_from_record(rec: Record) -> dict:
    """Fix round 1, ruling 3: what `build` holds, made again from a record alone, with no checker call: table names
    from each statement's source (a reply's source names its table prefix), each reply's text from its source event,
    the checker route's members, compiles and refusals from its events. `report` on it gives the stored report's
    derived parts again."""
    prefix_of = {}
    for e in rec.of_kind("source"):
        p = e["payload"]
        if p["language"] == "reply":
            prefix_of[e["digest"]] = p["table_prefix"]
        elif p["file"] == rel(M2_SRC):
            prefix_of[e["digest"]] = "M2"
        elif p["language"] in ("L1", "L1b"):
            prefix_of[e["digest"]] = "X"
    ev: dict[str, Any] = {"stmt": {}, "replies": {}, "cells": rec.of_kind("runner_cell")}
    for e in rec.of_kind("statement"):
        ev["stmt"][f"{prefix_of[e['payload']['source']]}.{e['payload']['id']}"] = e
    pool = [n for n in ev["stmt"] if not n.startswith("M2.")]
    ev["pool_worlds"] = [n for n in pool if ev["stmt"][n]["payload"]["block_kind"] == "world"]
    ev["pool_accounts"] = [n for n in pool if ev["stmt"][n]["payload"]["block_kind"] == "account"]
    for e in rec.of_kind("source"):
        if e["payload"]["language"] != "reply":
            continue
        pre, text = e["payload"]["table_prefix"], e["payload"]["text"]
        pr = parse_reply(text)
        names = [n for n in ev["stmt"] if n.startswith(pre + ".")]
        ev["replies"][pre] = {"path": os.path.join(REPO, e["payload"]["file"]), "text": text, "source": e, "parse": pr,
                              "stmt": names, "blocks": {f"{pre}.{b.id}": b for b in pr["blocks"] if not b.refusals},
                              "refusals": [x for x in rec.of_kind("refusal") if x["reads"] == [e["digest"]]
                                           and x["writer"] == W_PARSER]}
    S = ev["stmt"]
    out: dict[str, Any] = {"run": False, "reply_accounts_with_route": [], "compile_refusals": [], "duplicates": {},
                           "configurations": {}, "checks": []}
    cands = [n for n in ev["pool_accounts"] if not n.startswith("X.") and has_route(S[n]["payload"]["content"])]
    out["reply_accounts_with_route"] = cands
    ev["checker"] = out
    if not cands:
        out["why_not"] = "no account of a reply has update: and transport: lines"
        return ev
    nine = [n[3:] for n in S if n.startswith("M2.") and S[n]["payload"]["block_kind"] == "account"]
    nine_key = {content_key(S[f"M2.{a}"]["payload"]["content"]): a for a in nine}
    members = []
    for n in cands:
        k = content_key(S[n]["payload"]["content"])
        if k in nine_key:
            out["duplicates"][n] = NINE_NAME[nine_key[k]]
        else:
            members.append(n)
    refused = {}
    for x in rec.of_kind("refusal"):
        if x["writer"] == W_COMPILE_REFUSAL:
            p = x["payload"]
            out["compile_refusals"].append({"account": p["account"], "code": p["code"], "reason": p["reason"],
                                            "event": x["digest"]})
            refused[p["account"]] = True
    out["compiled"] = [n for n in members if n not in refused]
    if not out["compiled"]:
        out["why_not"] = "no account of a reply that has update: and transport: lines compiles"
        return ev
    out["run"] = True
    fams = [e for e in rec.of_kind("input") if e["payload"]["role"] == "family"]
    out["families"] = {"all": next(e["digest"] for e in fams if len(e["payload"]["value"]["members"]) > len(nine)),
                       "nine": next(e["digest"] for e in fams if len(e["payload"]["value"]["members"]) == len(nine))}
    js_of = {e["digest"] for e in rec.of_kind("job_set")}
    fam_of = {e["digest"] for e in fams}
    for c in rec.of_kind("check"):
        lab = c["payload"]["label"]
        cfg = out["configurations"].setdefault(f"{lab['run']}/{lab['bound']}", {"members": [], "checks": [], "names": {}})
        cfg["checks"].append(c["digest"])
        cfg["names"][c["digest"]] = lab["variant"]
        if lab["variant"] not in cfg["members"]:
            cfg["members"].append(lab["variant"])
        comp = rec.get(next(r for r in c["reads"] if rec.get(r)["kind"] == "compile"))
        cfg["job_set"] = next(r for r in comp["reads"] if r in js_of)
        cfg["family"] = next(r for r in c["reads"] if r in fam_of)
    return ev


DERIVED_PARTS = ("run", "replies", "readings", "runner", "checker_route", "checker", "checker_reruns", "comparisons",
                 "worlds")


def derived_again(rec: Record) -> dict:
    """The parts of the report derived from the record, made again from the record alone (fix round 1, ruling 3), with
    the guesses' outcomes."""
    built = {"rec": rec, "ev": ev_from_record(rec)}
    rep = report(built, do_replay=False)
    out = {k: rep[k] for k in DERIVED_PARTS}
    out["guesses_what_happened"] = guess_outcomes(built, rep)
    return out


def _canon(x: Any) -> Any:
    return json.loads(json.dumps(x, sort_keys=True))


# ================================================================================================ the report

SPEC = os.path.join(REPO, "semantics", "spec", "06_constructor_bridge", "12_m8_parser_sheet_specification.md")
OPENING_HEAD = "**What M8 does not show, first.**"


def opening() -> list[str]:
    """Decision 26 (fix round 1, ruling 4): the specification's paragraph "What M8 does not show", read from the
    specification as the sheet is: the source lines from the one starting with its bold head to the first empty line."""
    lines = open(SPEC, encoding="utf-8").read().split("\n")
    i = [k for k, l in enumerate(lines) if l.startswith(OPENING_HEAD)]
    assert len(i) == 1, "the specification has one paragraph headed 'What M8 does not show, first.'"
    j = i[0]
    while lines[j].strip():
        j += 1
    return lines[i[0]:j]


def run_header(rec: Record) -> dict:
    """Fix round 1, ruling 7: how the run of record was made, from its check events (the mode, the commit of
    src/fable_harness, the versions, the caps) and the environment."""
    checks = rec.of_kind("check")
    if not checks:
        return {"checks": 0}
    p0 = checks[0]["payload"]
    scales = sorted({str(c["payload"]["context"].get("FABLE_SLA_SCALE")) for c in checks})
    commits = sorted({c["payload"]["checker"]["commit"] for c in checks})
    return {"checks": len(checks), "FABLE_SLA_SCALE": scales, "configurations": [f"{r}/{b}" for r, b in CONFIGS],
            "src_fable_harness_commit": commits, "tree_clean": sorted({c["payload"]["checker"]["tree_clean"] for c in checks}),
            "versions": p0["checker"]["versions"], "caps": p0["call"]["caps"],
            "re_run": "a cell that times out on its first call is called once more (cells.file_check)"}


def worlds_marks(rec: Record, ev: dict) -> dict:
    out = {}
    for n in ev["pool_worlds"]:
        s = world_status(rec, ev["stmt"][n]["payload"]["content_digest"])
        out[n] = {"admitted": s["admitted"], "conjecture": s["conjecture"]}
    return out


def reply_summary(ev: dict, prefix: str, listing: dict) -> dict:
    r = ev["replies"][prefix]
    pr = r["parse"]
    bs = [b for b in pr["blocks"]]
    return {"sha256": sha(r["text"]), "file": rel(r["path"]),
            "statements_text": {"lines": len(pr["statements_text"].split("\n")), **pr["fences"]},
            "blocks": [{"id": b.id, "kind": b.kind, "parsed": not b.refusals,
                        "codes": [x.code for x in b.refusals]} for b in bs],
            "parsed": [b.id for b in bs if not b.refusals],
            "refused": [b.id for b in bs if b.refusals],
            "refusal_origins": refusal_origins(bs),
            "quoting": listing}


def readings_table(ev: dict, prefix: str, listing: dict) -> dict:
    """Decision 22: for each unit, the blocks whose statement lines quote it, by kind, parsed or refused."""
    blocks = {b.id: b for b in ev["replies"][prefix]["parse"]["blocks"]}
    out = {}
    for u in listing["units"]:
        by: dict[str, list] = {}
        for row in u["quoted_by"]:
            b = blocks.get(row["block"])
            kind = b.kind if b is not None else "?"
            by.setdefault(kind, [])
            ent = {"block": row["block"], "parsed": not row["refused_block"]}
            if ent not in by[kind]:
                by[kind].append(ent)
        out[u["id"]] = {k: {"blocks": v, "read_in_parsed_blocks": sum(1 for x in v if x["parsed"])} for k, v in by.items()}
    return out


def checker_reruns(checker: dict) -> list[dict]:
    """Fix round 1, ruling 5: every checker cell read through its re-run, the nine's included, with the first call's
    result and the re-run's."""
    return [{"configuration": cfg, "cell": k, "first": v["status"], "rerun": v["rerun"], "effective": v["effective"]}
            for cfg, g in checker.items() for k, v in g.get("_cells", {}).items() if v["rerun"] is not None]


def report(built: dict, guesses: dict | None = None, started_with: dict | None = None, description: dict | None = None,
           do_replay: bool = True) -> dict:
    rec, ev = built["rec"], built["ev"]
    m1 = json.load(open(os.path.join(M1, "expected_m1.json")))["subset_lists"]
    listings = {p: Q.listing(r["text"]) for p, r in ev["replies"].items()}
    rt = runner_tables(rec, ev, m1["runner_lists"])
    checker = checker_relations(rec, ev, m1["checker_lists"]) if ev["checker"]["run"] else {}
    out = {
        "opening": opening(),
        "run": run_header(rec),
        "started_with": started_with,
        "head": {"seq": rec.events[-1]["seq"], "digest": rec.events[-1]["digest"]},
        "sheet_sha256": file_sha256(SHEET),
        "replies": {p: reply_summary(ev, p, listings[p]) for p in ev["replies"]},
        "readings": {p: readings_table(ev, p, listings[p]) for p in ev["replies"]},
        "description": description or {"_note": "written by the M8 build agent after reading the replies, a model's "
                                                "description and not derived; none yet"},
        "runner": rt,
        "checker_route": {k: v for k, v in ev["checker"].items() if k not in ("configurations",)},
        "checker": checker,
        "checker_reruns": checker_reruns(checker),
        "comparisons": comparisons(ev, rt["tables"]["pool"], listings),
        "worlds": worlds_marks(rec, ev),
        "guesses": guesses,
    }
    if do_replay:
        out["replay"] = run_replay(rec)
    return out


def render(rep: dict) -> str:
    lines = list(rep["opening"]) + [""]
    run = rep.get("run") or {}
    if run.get("checks"):
        lines += [f"Run of record: FABLE_SLA_SCALE {', '.join(run['FABLE_SLA_SCALE'])} on its {run['checks']} checker calls "
                  f"(configurations {', '.join(run['configurations'])}); src/fable_harness at "
                  f"{', '.join(run['src_fable_harness_commit'])} (tree clean {run['tree_clean']}); versions "
                  f"{json.dumps(run['versions'], sort_keys=True)}; caps {json.dumps(run['caps'], sort_keys=True)}; {run['re_run']}.", ""]
    if rep.get("runs_compared"):
        rc = rep["runs_compared"]
        lines += ["Cells whose result differs between runs (fix round 1, ruling 7): " + rc["_what"]]
        for k, v in rc["runs"].items():
            lines.append(f"  {k}: {v}")
        lines += [f"  differing: {json.dumps(rc['differing'], ensure_ascii=False) if rc['differing'] else '(none)'}", ""]
    if rep.get("started_with"):
        lines += ["Started with:", json.dumps(rep["started_with"], indent=1, ensure_ascii=False), ""]
    lines.append(f"Record head: seq {rep['head']['seq']}, {rep['head']['digest']}; sheet sha256 {rep['sheet_sha256']}")
    for p, r in rep["replies"].items():
        q = r["quoting"]
        lines += ["", f"== {p} ({r['file']}, sha256 {r['sha256'][:16]})",
                  f"parsed: {', '.join(r['parsed']) or '(none)'}", f"refused: {', '.join(r['refused']) or '(none)'}"]
        for o in r["refusal_origins"]:
            lines.append(f"  {o['block']}: own {[x['code'] for x in o['own']]}, following "
                         f"{[(x['code'], x['follows_from']) for x in o['following']]}, parses by itself: {o['parses_by_itself']}")
        for rd in Q.READINGS:
            lines.append(f"unquoted ({rd}): {', '.join(q['unquoted_units'][rd]) or '(none)'}")
        lines.append(f"quotations not found: {[x['quotation'] for x in q['quotations_not_found']]}")
        lines.append(f"found elsewhere on the sheet: {[x['quotation'] for x in q['quotations_found_elsewhere_on_sheet']]}")
        lines.append(f"lines without quotation: {len(q['lines_without_quotation'])} of {q['statement_lines']}")
        lines.append(f"quoted at more than one place: {[(x['quotation'], x['places']) for x in q['quotations_found_more_than_once']]}")
        lines.append(f"text outside the fences: {q['outside_blocks']['lines_outside_fences']} non-empty lines")
        lines.append("readings (decision 22): unit -> blocks whose lines quote it, by kind")
        for u, by in rep["readings"][p].items():
            lines.append(f"  {u}: " + "; ".join(f"{k} " + ", ".join(b["block"] + ("" if b["parsed"] else " (refused)")
                                                                  for b in v["blocks"]) for k, v in by.items()))
    if rep.get("description"):
        lines += ["", "== the M8 build agent's description of the replies (a model's description, not derived)",
                  json.dumps(rep["description"], indent=1, ensure_ascii=False)]
    lines += ["", "== runner tables", rep["runner"].get("as_written_note", "")]
    for name, t in rep["runner"]["tables"].items():
        if "not_made" in t:
            lines.append(f"{name}: not made ({t['not_made']})")
            continue
        lines.append(f"{name}: {len(t['accounts'])} accounts, {len(t['worlds'])} worlds, {len(t['subsets'])} subsets")
        if t.get("rule"):
            lines.append(f"  rule: {t['rule']}")
        for a in t["accounts"]:
            lines.append(f"  {a}: " + "; ".join(f"{k} {v[0]}/{v[1]}/{v[2]}" for k, v in counts(t, a).items()))
        if name.startswith("as written") or name == "pool":
            for rd in ("i", "ii"):
                for a in t["accounts"]:
                    pw = t["readings"][rd]["per_world"][a]
                    lines.append(f"    ({rd}) {a}: " + ", ".join(f"{w} {v}" for w, v in pw.items()))
    lines.append(f"unevaluable cells entered as not applicable: {len(rep['runner']['unevaluable_as_not_applicable'])}")
    cr = rep["checker_route"]
    lines += ["", "== checker route", f"run: {cr['run']}" + (f" ({cr.get('why_not')})" if not cr["run"] else "")]
    for x in cr.get("compile_refusals", []):
        lines.append(f"  compile refused {x['account']}: {x['code']} ({x['reason']})")
    reruns = rep.get("checker_reruns") or []
    lines.append("  cells read through their re-run (the nine's included): " + (", ".join(
        f"{x['configuration']} {x['cell']} (first {x['first']}, re-run {x['rerun']})" for x in reruns) or "none"))
    if cr["run"]:
        lines.append("  a reply's account is not run in strengthened_v2_assigned: no one has judged whether it restates "
                     "anything, and M1's script-stated judgment was written for other accounts (ruling 6 (b))")
    for cfg, groups in rep["checker"].items():
        st = groups.get("_cells", {})
        lines.append(f"  {cfg} cells: " + ", ".join(f"{k} {v['effective']}" + (f" (first {v['status']})" if v["rerun"] else "")
                                                   for k, v in st.items() if not k.split("/")[0] in NINE_NAME.values()))
        for g, rel_ in groups.items():
            if g.startswith("_"):
                continue
            lines.append(f"  {cfg} {g}: Pres(all five) = {rel_['rows'][-1]['pres_F']}")
    lines += ["", "== comparisons: the rules of (c1b) and (c2)"]
    for name, r in rep["comparisons"].get("rules", {}).items():
        lines.append(f"  {name}: {r}")
    lines += ["", "== classes each comparison gives over the pool's accounts"]
    for name, cs in rep["comparisons"].get("classes", {}).items():
        lines.append(f"  {name}: " + "; ".join("{" + ", ".join(c) + "}" for c in cs))
    lines += ["", "== comparisons (c4)"]
    for pair, rows in rep["comparisons"]["c4"].items():
        for name, v in rows.items():
            lines.append(f"  {pair} {name}: {v}")
    lines += ["", "== against X, per account (c1, c1b, c2, c3)"]
    for a, row in rep["comparisons"]["against_X"].items():
        lines.append(f"  {a}: " + "; ".join(f"{k} {v}" for k, v in row.items()))
    if rep.get("guesses"):
        lines += ["", "== guesses (decision 25), filed by the M8 build agent, who holds the answer, beside what happened"]
        for k, g in rep["guesses"]["filed"].items():
            if k.startswith("_") or not k.isdigit():
                continue
            lines.append(f"  {k}. {g}")
            lines.append(f"     what happened: {json.dumps(rep['guesses']['what_happened'][k], ensure_ascii=False)}")
    if rep.get("trial"):
        t = rep["trial"]
        lines += ["", "== the trial reply, run apart (ruling 8)",
                  f"parsed: {t['reply']['parsed']}; refused: {t['reply']['refused']}; checker run: {t['checker_route']['run']}; "
                  f"replay {t['replay']['summary']}"]
    if rep.get("replay"):
        lines += ["", f"== replay: {rep['replay']['summary']}, is_replay {rep['replay']['is_replay']}"]
    return "\n".join(lines) + "\n"


# ================================================================================================ guesses (decision 25)

READER_PREFIXES = ("R1", "R2")
STATING_NOTHING = ("text:", "kind", "unchecked:", "words:")


def _line_of(ev: dict, prefix: str, n: int) -> str:
    return ev["replies"][prefix]["parse"]["statements_text"].split("\n")[n - 1].split("#", 1)[0].strip()


def guess_outcomes(built: dict, rep: dict) -> dict:
    """Decision 25: each guess beside what happened, derived from the report; nothing here is asserted."""
    ev = built["ev"]
    ps = [p for p in READER_PREFIXES if p in rep["replies"]]
    prof = profiles(ev)
    out = {}
    out["1"] = {p: {"parsed": len(rep["replies"][p]["parsed"]), "refused": len(rep["replies"][p]["refused"])} for p in ps}
    out["1"]["holds"] = all(v["parsed"] >= 1 and v["refused"] >= 1 for k, v in out["1"].items() if k in ps)
    g2 = {}
    for p in ps:
        accs = [n for n in ev["pool_accounts"] if n.startswith(p + ".")]
        row = {}
        for x in ("X.Gb", "X.Ob"):
            row[x] = [a for a in accs if any(cl["kind"] == "follows" and claim_agree(cl, prof[x][0], "value")
                                             for cl in prof[a])]
        g2[p] = row
    out["2"] = {**g2, "holds": all(g2[p]["X.Gb"] and g2[p]["X.Ob"] for p in ps)}
    g3 = {}
    for p in ps:
        q = rep["replies"][p]["quoting"]
        t42 = next(u for u in q["units"] if u["id"] == "T4.2")
        lines = sorted({r["line"] for r in t42["quoted_by"]})
        kinds = {n: _line_of(ev, p, n) for n in lines}
        g3[p] = {"quotes_every_unit_single_place": not q["unquoted_units"]["single_place"],
                 "lines_quoting_T4.2": kinds,
                 "a_stating_line_quotes_T4.2": any(not (L2_header(t) or t.startswith(STATING_NOTHING)) for t in kinds.values())}
    out["3"] = {**g3, "holds": all(not g3[p]["quotes_every_unit_single_place"] and not g3[p]["a_stating_line_quotes_T4.2"]
                                   for p in ps)}
    g4 = {p: [n for n in ev["pool_worlds"] if n.startswith(p + ".") and ev["stmt"][n]["payload"]["content"].get("pass")]
          for p in ps}
    out["4"] = {**g4, "holds": any(g4[p] for p in ps)}
    g5 = [n for n in ev["checker"].get("compiled", []) if n.split(".")[0] in ps]
    out["5"] = {"compiled": g5, "holds": not g5}
    return out


def L2_header(t: str) -> bool:
    return bool(t) and t.split()[0] in ("problem", "world", "account")


# ================================================================================================ the run of record

DESCRIPTION = os.path.join(HERE, "report", "description.json")
STARTED = os.path.join(HERE, "replies", "started_with.json")
EXPECTED = os.path.join(HERE, "expected_m8.json")


def cells_table(built: dict, rep: dict) -> dict:
    rec, ev = built["rec"], built["ev"]
    runner = []
    for c in R.runner_cells_of(rec, ev["cells"]):
        p = rec.get(c["event"])["payload"]
        runner.append({"account": c["account"], "world": c["world"], "claim_index": p["args"]["claim_index"],
                       "kind": p["claim"]["kind"], "verdict": p["verdict"], "failures": p.get("failures"),
                       "checks": (p.get("counts") or {}).get("checks"), "not_applicable_reason": p.get("not_applicable_reason"),
                       "runner_step": p["runner_part"]["runner_step"], "marks": c["marks"], "event": c["event"]})
    checker = {cfg: g["_cells"] for cfg, g in rep["checker"].items()}
    return {"runner": runner, "checker": checker}


FIRST_RUN_CELLS = os.path.join("first_run", "cells.json.xz")
REVIEWER_RUN = os.path.join(REPO, ".superpowers", "bridge", "m8_build", "rerun", "run1", "cells.json")
RUNNER_FIELDS = ("verdict", "failures", "checks", "not_applicable_reason", "runner_step", "marks")
CHECKER_FIELDS = ("status", "rerun", "effective")


def _cell_results(cells: dict) -> dict:
    out = {}
    for c in cells["runner"]:
        out[f"runner {c['account']} {c['world']} claim {c['claim_index']}"] = {k: c.get(k) for k in RUNNER_FIELDS}
    for cfg, cs in cells["checker"].items():
        for k, v in cs.items():
            out[f"checker {cfg} {k}"] = {f: v.get(f) for f in CHECKER_FIELDS}
    return out


def runs_compared(out_dir: str, cells: dict) -> dict:
    """Fix round 1, ruling 7: every cell whose result differs between the first run of record (its cells kept,
    compressed, under report/first_run/), the second agent's run (working material outside the repository, read where
    it is present) and this run."""
    import lzma
    runs, named = {}, {}
    first = os.path.join(out_dir, FIRST_RUN_CELLS)
    if os.path.exists(first):
        runs["first"] = _cell_results(json.loads(lzma.open(first, "rt", encoding="utf-8").read()))
        named["first"] = ("the first run of record (stage 2, part 2, commit 0d35a56), FABLE_SLA_SCALE unset; its cells "
                          f"are kept compressed at {rel(first)}")
    if os.path.exists(REVIEWER_RUN):
        runs["second agent"] = _cell_results(json.load(open(REVIEWER_RUN, encoding="utf-8")))
        named["second agent"] = ("the second agent's run at 0d35a56 with FABLE_SLA_SCALE=2.0 (review, section 0), "
                                 f"working material outside the repository ({rel(REVIEWER_RUN)}, git-ignored)")
    runs["this run"] = _cell_results(cells)
    named["this run"] = "this run of record (fix round 1), FABLE_SLA_SCALE=2.0"
    keys = sorted(set().union(*[set(r) for r in runs.values()]))
    differing = []
    for k in keys:
        vals = {n: r.get(k) for n, r in runs.items()}
        if len({json.dumps(v, sort_keys=True) for v in vals.values()}) > 1:
            differing.append({"cell": k, **vals})
    return {"_what": "runner cells by verdict, failures, checks, reason, runner step and marks; checker cells by first "
                     "status, re-run status and effective status; event digests left out",
            "runs": named, "cells_compared": {n: len(r) for n, r in runs.items()}, "differing": differing}


def run_of_record(out_dir: str, progress=None) -> dict:
    """Part 2: the readers' replies through the whole route; writes report.json, report.txt, cells.json and the record
    (xz) to out_dir. The trial reply is run apart (ruling 8) and summarised beside, in no comparison with the readers."""
    import lzma
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp()
    try:
        path = os.path.join(tmp, "m8_record.jsonl")
        replies = [("R1", os.path.join(HERE, "replies", "reader_1.txt")), ("R2", os.path.join(HERE, "replies", "reader_2.txt"))]
        built = build(path, replies, progress=progress)
        exp = json.load(open(EXPECTED, encoding="utf-8"))
        desc = json.load(open(DESCRIPTION, encoding="utf-8")) if os.path.exists(DESCRIPTION) else None
        rep = report(built, guesses=None, started_with=json.load(open(STARTED, encoding="utf-8")), description=desc)
        rep["guesses"] = {"filed": exp["filed_before_runs"]["guesses"], "what_happened": guess_outcomes(built, rep)}
        again = _canon(derived_again(built["rec"]))     # ruling 3: the record alone gives the same derived parts
        here = _canon({**{k: rep[k] for k in DERIVED_PARTS}, "guesses_what_happened": rep["guesses"]["what_happened"]})
        assert again == here, [k for k in here if again.get(k) != here.get(k)]
        cells = cells_table(built, rep)
        rep["runs_compared"] = runs_compared(out_dir, cells)
        tb = build(os.path.join(tmp, "trial.jsonl"), [("TRIAL", os.path.join(FIX, "brought_in", "m8_audit", "my_reply.txt"))])
        tr = report(tb, do_replay=True)
        rep["trial"] = {"_note": "ruling 8: run apart; it enters none of the readers' comparisons",
                        "reply": tr["replies"]["TRIAL"], "against_X": tr["comparisons"]["against_X"],
                        "checker_route": tr["checker_route"], "replay": tr["replay"]}
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "report.json"), "w", encoding="utf-8") as f:
            json.dump(rep, f, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
            f.write("\n")
        with open(os.path.join(out_dir, "report.txt"), "w", encoding="utf-8") as f:
            f.write(render(rep))
        with open(os.path.join(out_dir, "cells.json"), "w", encoding="utf-8") as f:
            json.dump(cells, f, sort_keys=True, indent=0)
            f.write("\n")
        with open(path, "rb") as a, lzma.open(os.path.join(out_dir, "m8_record.jsonl.xz"), "wb") as b:
            shutil.copyfileobj(a, b)
        shutil.copyfile(path + ".head", os.path.join(out_dir, "m8_record.jsonl.head"))
        return {"built": built, "report": rep}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


__all__ = ["build", "report", "render", "run_replay", "parse_reply", "refusal_origins", "content_key",
           "expression_key", "checker_relations", "runner_tables", "WRITERS", "guess_outcomes", "run_of_record"]
