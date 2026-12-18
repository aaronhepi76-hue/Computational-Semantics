"""The case of M9 of the constructor bridge (semantics/spec/06_constructor_bridge/13_m9_world_lines_specification.md,
"the M9 specification"): files the sources, statements, refusals and inputs (7.1), draws records from every world
(runner_m9) and from the generator at G1's, G2's and N2's parameters (generator_m9, in a process of its own), files
the comparisons (fable_constructor.draws), replays, recomputes the comparisons and the tolerances from the replay,
and writes the report, whose first lines are the specification's paragraph "What M9 does not show, first".

Fixture code for a test. Writer: the M9 build agent (LLM-assisted), 2026-12-18.
"""
from __future__ import annotations

import json
import os
import platform
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(FIX, "..", "..", ".."))
for p in (os.path.join(FIX, "m6"), os.path.join(FIX, "m4"), os.path.join(FIX, "m2"), HERE):
    if p not in sys.path:
        sys.path.insert(0, p)

import generator_m9 as G  # noqa: E402
import lang_m9 as L5  # noqa: E402
import runner_m9 as R  # noqa: E402

from fable_constructor import draws as DR  # noqa: E402
from fable_constructor.record import Record, content_digest, file_sha256, input_payload  # noqa: E402
from fable_constructor.replay import replay  # noqa: E402

TAG = "inside_beta"   # stated by the M9 build agent for every model event; not a judgment
DRIVER = os.path.abspath(__file__)
SPEC = os.path.join(REPO, "semantics", "spec", "06_constructor_bridge", "13_m9_world_lines_specification.md")
EXPECTED = os.path.join(HERE, "expected_m9.json")
X005 = os.path.join(FIX, "brought_in", "x005")
SRC = {"m9.l5": os.path.join(HERE, "m9.l5"), "ill_formed_m9.l5": os.path.join(HERE, "ill_formed_m9.l5")}
ORDER = ["m9.l5", "ill_formed_m9.l5"]

WORLDS = ["G1", "G2", "N1", "N2", "H1", "C1", "C2", "C3", "C4"]
DRAWN = ["G1", "G2", "N1", "N2", "C1", "C2", "C3", "C4"]
GEN_WORLDS = ["G1", "G2", "N2"]
CONTROLS = ["C1", "C2", "C3", "C4"]
TOL_OF = {"G1": "G1", "G2": "G2", "N2": "N2", "C1": "G1", "C2": "G1", "C3": "G1", "C4": "G1"}

W_M9 = {"name": "the M9 build agent", "as": "model"}
W_M9_SCRIPT = {"name": "the M9 build agent", "as": "script"}
W_DRIVER = {"name": "the M9 driver (m9_driver.py)", "as": "script"}
W_X005 = {"name": "X005 (build session 4)", "as": "model"}
W_PARSER = {"name": "lang_m9.parse", "as": "script"}
W_RUNNER = {"name": "runner_m9", "as": "runner"}
GEN_NAME = "X005 gen.py via generator_m9"
W_GEN = {"name": GEN_NAME, "as": "runner"}
W_CMP = {"name": "draws.py via the M9 driver", "as": "script"}


def rel(path: str) -> str:
    return os.path.relpath(path, REPO)


def ref(name: str, path: str, data: tuple = (), **extra) -> dict:
    out = {"name": name, "file": rel(path), "sha256": file_sha256(path), **extra}
    if data:
        out["data_files"] = [{"file": rel(p), "sha256": file_sha256(p)} for p in data]
    return out


LANG_FILES = (os.path.join(FIX, "m6", "lang_m6.py"), os.path.join(FIX, "m4", "lang_m4.py"), os.path.join(FIX, "m2", "lang_m2.py"))
PARSER = ref("lang_m9", os.path.join(HERE, "lang_m9.py"), data=LANG_FILES, version=L5.PARSER_VERSION)
RUNNER = ref("runner_m9", os.path.join(HERE, "runner_m9.py"), data=(os.path.join(HERE, "lang_m9.py"),) + LANG_FILES,
             arithmetic="exact draws, binary64 series")
GEN_RUNNER = ref(GEN_NAME, os.path.join(HERE, "generator_m9.py"),
                 data=(os.path.join(X005, "gen.py"), os.path.join(X005, "mech.py"), os.path.join(HERE, "lang_m9.py"))
                 + LANG_FILES,
                 python=platform.python_version())


def expected() -> dict:
    return json.load(open(EXPECTED))


def creature(w: str) -> tuple[str, str]:
    return tuple(expected()["rendering"]["creature"].get(w, [f"the creatures of world {w}", "creature"]))


def opening_paragraph() -> str:
    """The specification's paragraph "What M9 does not show, first", unwrapped."""
    text = open(SPEC, encoding="utf-8").read()
    m = re.search(r"\*\*What M9 does not show, first\.\*\*.*?(?=\n\n)", text, re.S)
    return " ".join(m.group(0).split())


def parse_sources() -> dict:
    pool = [(k, L5.parse(open(SRC[k], encoding="utf-8").read())) for k in ORDER]
    L5.resolve(pool)
    return {k: {b.id: b for b in bs} for k, bs in pool}


# ------------------------------------------------------------------------------------------------ filing

def file_statement(rec: Record, b, writer: dict, source_digest: str) -> dict:
    payload = {"text": b.text, "language": b.reader, "parser": PARSER, "id": b.id, "name": b.name,
               "block_kind": b.kind, "content": L5._plain(L5._content(b)), "content_digest": L5.identity(b),
               "source": source_digest}
    return rec.append("statement", writer, payload, reads=[source_digest], boundary=TAG)   # 15, 3.4


def inp(rec: Record, role: str, value, writer: dict, reads=()) -> dict:
    boundary = TAG if writer.get("as") not in ("script", "runner") else None
    return rec.append("input", writer, input_payload(role, value), reads=list(reads), boundary=boundary)


def world_draw_payload(p: dict, content_digest: str, design_digest: str, design: dict, seed: int, src_digest: str,
                       law=None, ser=None) -> dict:
    got = R.draw(p, design, seed, law, ser)
    out = {"side": "world", "world": content_digest, "seed": seed, "design": design_digest,
           "runner": RUNNER, "runner_part": "draw", "args": {"source": src_digest, "seed": seed, "side": "world"}}
    out.update({"record": got["record"]} if "record" in got else {"refused": got["refused"]})
    return out


def gen_draw_payload(g: dict, content_digest: str, design_digest: str, seed: int, src_digest: str, params_digest: str) -> dict:
    """`parameters` is the content digest of the generator parameters the draw was made at (fix round 1, ruling 13):
    on replay, the parameters derived again from the statement, so a reader that now derives others replays
    `different`."""
    out = {"side": "generator", "world": content_digest, "seed": seed, "design": design_digest, "parameters": params_digest,
           "runner": GEN_RUNNER, "runner_part": "draw", "args": {"source": src_digest, "seed": seed, "side": "generator"},
           "python": g["python"], "years_abs": "1e-12"}
    out.update({"record": g["record"]} if "record" in g else {"refused": g["refused"]})
    return out


def summaries_of(draw_events: list[dict], kinds: list[str], design: dict) -> dict:
    return DR.summaries([e["payload"]["record"] for e in draw_events], kinds, design)


def comparison_payload(label_a: str, label_b: str, tol_of: str, sa: dict, sb: dict, tol: dict, years_abs: float) -> dict:
    res = DR.compare(sa, sb, tol, years_abs)
    return {"a": label_a, "b": label_b, "tolerance_of": tol_of, "N": [sa["N"], sb["N"]],
            "Y_same_in_every_draw": [sa["Y_same_in_every_draw"], sb["Y_same_in_every_draw"]], **res}


def build_record(path: str, progress=None) -> dict:
    say = progress or (lambda *_: None)
    t0 = time.time()
    E = expected()
    design, seeds = E["design"], E["seeds"]
    rec = Record(path)
    ev: dict = {"src": {}, "stmt": {}, "refusal": {}, "gp": {}, "tol": {}, "draws": {}, "gen_draws": {}, "gen_text": {},
                "cmp": {}}

    # 1. sources, statements and refusals
    for k in ORDER:
        ev["src"][k] = rec.append("source", W_M9, {"file": rel(SRC[k]), "text": open(SRC[k], encoding="utf-8").read(),
                                                   "sha256": file_sha256(SRC[k]), "language": "L5"}, boundary=TAG)
    blocks = parse_sources()
    for bid in WORLDS:
        b = blocks["m9.l5"][bid]
        assert not b.refusals, (bid, [r.code for r in b.refusals])
        ev["stmt"][bid] = file_statement(rec, b, W_M9, ev["src"]["m9.l5"]["digest"])
    for bid, b in blocks["ill_formed_m9.l5"].items():
        ev["refusal"][bid] = rec.append("refusal", W_PARSER, {
            "block": bid, "parser": PARSER, "reader": b.reader, "refusals": L5._plain([r.as_dict() for r in b.refusals])},
            reads=[ev["src"]["ill_formed_m9.l5"]["digest"]])

    # 2. inputs
    ev["runner"] = inp(rec, "runner", RUNNER, W_M9_SCRIPT)
    ev["gen_runner"] = inp(rec, "runner", GEN_RUNNER, W_M9_SCRIPT)
    ev["design"] = inp(rec, "draw_design", design, W_X005)
    ev["seeds"] = inp(rec, "seeds", seeds, W_M9)
    summ = dict(E["summaries"])
    ev["summaries"] = inp(rec, "summaries", summ, W_M9)
    params, tol = {}, {}
    for w in GEN_WORLDS:
        params[w] = G.parameters(blocks["m9.l5"][w].parsed)
        ev["gp"][w] = inp(rec, "generator_parameters", params[w], W_DRIVER, [ev["stmt"][w]["digest"]])
    say("tolerances")
    for w in GEN_WORLDS:
        tol[w] = G.tolerance_table(params[w], design, seeds["spread"], summ["N"], summ["z"], summ["years_abs"])
        ev["tol"][w] = inp(rec, "tolerance", tol[w], W_DRIVER,
                           [ev["gp"][w]["digest"], ev["design"]["digest"], ev["seeds"]["digest"], ev["summaries"]["digest"]])
    ev["tol_value"] = tol

    # 3. draws: world side
    dd = ev["design"]["digest"]
    base_reads = [ev["design"]["digest"], ev["seeds"]["digest"]]
    for w in DRAWN:
        say(f"world draws {w}")
        p = blocks["m9.l5"][w].parsed
        law = R.Law(p)
        ser = R.series(p, law)
        sd = ev["stmt"][w]
        ev["draws"][w] = [rec.append("draw", W_RUNNER, world_draw_payload(p, sd["payload"]["content_digest"], dd, design, s,
                                                                          sd["digest"], law, ser),
                                     reads=[ev["runner"]["digest"], *base_reads, sd["digest"]])
                          for s in seeds["world"]]
    # generator side
    for w in GEN_WORLDS:
        say(f"generator draws {w}")
        got = G.draws(params[w], seeds["generator"], creature(w))
        gp = ev["gp"][w]
        ev["gen_text"][w] = {g["seed"]: g.get("text") for g in got}
        ev["gen_draws"][w] = [rec.append("draw", W_GEN, gen_draw_payload(g, ev["stmt"][w]["payload"]["content_digest"], dd,
                                                                         g["seed"], gp["digest"], gp["payload"]["content_digest"]),
                                         reads=[ev["gen_runner"]["digest"], *base_reads, gp["digest"]])
                              for g in got]

    # 4. comparisons
    say("comparisons")
    ev["summ"] = {}
    for w in DRAWN:
        ev["summ"][("world", w)] = summaries_of(ev["draws"][w], blocks["m9.l5"][w].parsed["kinds"], design)
    for w in GEN_WORLDS:
        ev["summ"][("generator", w)] = summaries_of(ev["gen_draws"][w], params[w]["kinds"], design)
    pairs = [(w, ("world", w), ("generator", TOL_OF[w])) for w in GEN_WORLDS + CONTROLS] + [("C1_C2", ("world", "C1"), ("world", "C2"))]
    for label, a, b in pairs:
        to = TOL_OF.get(label, "G1")
        da = ev["draws"][a[1]] if a[0] == "world" else ev["gen_draws"][a[1]]
        db = ev["draws"][b[1]] if b[0] == "world" else ev["gen_draws"][b[1]]
        pl = comparison_payload(f"{a[1]} {a[0]}", f"{b[1]} {b[0]}", to, ev["summ"][a], ev["summ"][b], tol[to],
                                summ["years_abs"])
        ev["cmp"][label] = rec.append("comparison", W_CMP, pl,
                                      reads=[e["digest"] for e in da + db] + [ev["summaries"]["digest"], ev["tol"][to]["digest"]])
    ev["secs_build"] = time.time() - t0
    return {"rec": rec, "ev": ev, "blocks": blocks, "params": params, "path": path}


# ------------------------------------------------------------------------------------------------ replay

def world_runner(args: dict, rec: Record, e: dict) -> dict:
    st = rec.get(args["source"])
    bs = L5.parse(st["payload"]["text"])
    design = next(r for r in (rec.get(d) for d in e["reads"]) if r["kind"] == "input" and r["payload"]["role"] == "draw_design")
    return world_draw_payload(bs[0].parsed, L5.identity(bs[0]), design["digest"], design["payload"]["value"], args["seed"],
                              args["source"])


def gen_runner(args: dict, rec: Record, e: dict) -> dict:
    """Replay of a generator-side draw: the parameters derived again from the statement the filed parameters read
    (their digest is compared, ruling 13), the generator run again in its own process at them."""
    gp = rec.get(args["source"])
    st = rec.get(gp["reads"][0])
    design = next(r for r in (rec.get(d) for d in e["reads"]) if r["kind"] == "input" and r["payload"]["role"] == "draw_design")
    bs = L5.parse(st["payload"]["text"])
    params = G.parameters(bs[0].parsed)
    g = G.draws(params, [args["seed"]], creature(bs[0].id))[0]
    return gen_draw_payload(g, L5.identity(bs[0]), design["digest"], args["seed"], args["source"],
                            content_digest("input", {"role": "generator_parameters", "value": params}))


def _role(e: dict) -> str | None:
    return e["payload"].get("role") if e["kind"] == "input" else None


def _read(rec: Record, e: dict, role: str) -> dict:
    return next(r for r in (rec.get(d) for d in e["reads"]) if _role(r) == role)


def run_replay(rec: Record, progress=None) -> dict:
    """Replay (7.3), then every tolerance recomputed from the record's own inputs (its generator parameters, design,
    seeds and summaries) and every comparison recomputed from the replayed draws and the record's inputs, each
    compared with the recorded one (fix round 1, ruling 6). Reads nothing but the record and the code it names."""
    say = progress or (lambda *_: None)
    say("replay")
    rev, results = replay(rec, REPO, parsers={"lang_m9": L5.parse_identity},
                          runners={"runner_m9": world_runner, GEN_NAME: gen_runner}, checker_now={})
    tol_rows = {}
    for t in rec.inputs("tolerance"):
        gp, dz, sd, sm = (_read(rec, t, r) for r in ("generator_parameters", "draw_design", "seeds", "summaries"))
        sv = sm["payload"]["value"]
        got = G.tolerance_table(gp["payload"]["value"], dz["payload"]["value"], sd["payload"]["value"]["spread"], sv["N"],
                                sv["z"], sv["years_abs"])
        tol_rows[rec.get(gp["reads"][0])["payload"]["id"]] = got == t["payload"]["value"]
    cmp_rows = {}
    for ce in rec.of_kind("comparison"):
        draws = [rec.get(d) for d in ce["reads"] if rec.get(d)["kind"] == "draw"]
        sets: dict = {}
        for d in draws:
            sets.setdefault((d["payload"]["side"], d["payload"]["world"]), []).append(d)
        tol, sm = _read(rec, ce, "tolerance"), _read(rec, ce, "summaries")
        design = _read(rec, draws[0], "draw_design")["payload"]["value"]
        summ = []
        for (side, _w), ds in sets.items():
            src = next(r for r in (rec.get(x) for x in ds[0]["reads"]) if r["kind"] == "statement" or _role(r) == "generator_parameters")
            kinds = src["payload"]["content"]["kinds"] if side == "world" else src["payload"]["value"]["kinds"]
            summ.append(DR.summaries([results[d["digest"]]["record"] for d in ds], kinds, design))
        pl = comparison_payload(ce["payload"]["a"], ce["payload"]["b"], ce["payload"]["tolerance_of"], summ[0], summ[1],
                                tol["payload"]["value"], sm["payload"]["value"]["years_abs"])
        cmp_rows[ce["payload"]["a"] + " / " + ce["payload"]["b"]] = pl == ce["payload"]
    return {"event": rev, "tolerance_same": tol_rows, "comparison_same": cmp_rows}


# ------------------------------------------------------------------------------------------------ the report

def outcome_rows(ev: dict) -> list[dict]:
    E = expected()["comparisons"]
    rows = []
    for label, ce in ev["cmp"].items():
        p, exp = ce["payload"], E[label]
        f = p["families"]
        missed = []
        if "match" in exp and p["match"] != exp["match"]:
            missed.append(f"match {p['match']}, expected {exp['match']}")
        if "B_outside_at_least" in exp and f["B"]["outside"] < exp["B_outside_at_least"]:
            missed.append(f"B outside {f['B']['outside']}, expected at least {exp['B_outside_at_least']}")
        if "Y_outside" in exp and (f["Y"]["outside"] > 0) != exp["Y_outside"]:
            missed.append(f"Y outside {f['Y']['outside']}, expected {'some' if exp['Y_outside'] else 'none'}")
        rows.append({"comparison": label, "a": p["a"], "b": p["b"], "match": p["match"], "missed": missed,
                     **{fam: f[fam] for fam in ("B", "V", "S", "Y")}})
    return rows


def write_report(built: dict, rep: dict | None, out_dir: str, extra: dict | None = None) -> dict:
    ev = built["ev"]
    rows = outcome_rows(ev)
    missed = [r for r in rows if r["missed"]]
    lines = [opening_paragraph(), ""]
    lines.append("Expectations missed (section 8.3), first: " + ("none" if not missed else ""))
    for r in missed:
        lines.append(f"  {r['comparison']}: " + "; ".join(r["missed"]))
    lines.append("")
    lines.append("Comparisons (section 8.3): per family, statistics outside tolerance / statistics, largest |difference|/t;"
                 " Y: values outside 1e-12 / values, largest difference.")
    for r in rows:
        lines.append(f"  {r['comparison']:<6} {r['a']:<12} vs {r['b']:<14} match {str(r['match']):<5} "
                     + "  ".join(f"{fam} {r[fam]['outside']}/{r[fam]['n']} ({r[fam]['outside_where_t_is_0']} at t=0) "
                                 f"max {r[fam]['largest_over_t']:.3f}t" for fam in ("B", "V", "S"))
                     + f"  Y {r['Y']['outside']}/{r['Y']['n']} max {r['Y']['largest_diff']:.3g} (3-decimal differ {r['Y']['rounded_differ']})")
    if rep is not None:
        lines.append("")
        lines.append(f"Replay: {rep['event']['payload']['summary']}; tolerances recomputed same: {rep['tolerance_same']};"
                     f" comparisons recomputed same: {rep['comparison_same']}")
    for k, v in (extra or {}).items():
        lines.append("")
        lines.append(f"{k}: {json.dumps(v, sort_keys=True)}")
    lines.append("")
    lines.append(f"Time to build the record: {ev['secs_build']:.1f} s")
    text = "\n".join(lines) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "report.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    data = {"opening": opening_paragraph(), "missed": missed, "comparisons": rows,
            "replay": None if rep is None else {"summary": rep["event"]["payload"]["summary"],
                                                "tolerance_same": rep["tolerance_same"],
                                                "comparison_same": rep["comparison_same"]},
            **(extra or {})}
    with open(os.path.join(out_dir, "report.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, sort_keys=True, default=str)
    return {"text": text, "data": data}
